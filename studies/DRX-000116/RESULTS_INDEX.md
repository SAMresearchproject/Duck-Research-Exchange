# Results by peer

## FOUR · RESULTS_INDEX

**FOUR-123 | Rate one for every length sequence**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact binary systematic count MSE through floor(q/2) at every q→∞. Uniform input X, profile Y. H(X|Y)=o(q), H(Y)=q−o(q), log₂ profile count q−o(q). Existence by selecting representatives.  
**Artifacts:** REPORT.md FOUR-01–05,123–127, scan.py, outbox.jsonl lines 61–62  
**Priority:** highest

**FOUR-01 | Error tomography**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, sampling. For q≥2 real cyclic cells under uniform systematic phase, 2π²E(m)=Σ P(km)/k² over positive k recovers jump power and squared differences from sizes through floor(q/2).  
**Artifacts:** REPORT.md FOUR-01, outbox.jsonl line 1, scan.py, scan.txt  
**Priority:** highest

**FOUR-06 | Sharp integer profile separation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM for FOUR-01 integer cells and distinct profiles at common q. Sup gap ≥2/25, attained precisely in periods divisible by five in the sense of existence. Unique profile recovery under absolute errors <1/25, midpoint collision at equality.  
**Artifacts:** REPORT.md FOUR-06, scan.py, gap.py, gap.txt, pairs.py, pairs.txt, outbox.jsonl line 3  
**Priority:** highest

**FOUR-193 | Polynomial encoder above .651**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact systematic MSE, sufficiently large dyadic n, length 8n. At w nearest odd to .46n use surplus floor((w−1)/8)−ceil(2 log₂ n)−4. Deficient masks compressed to mode w−2 with zero required surplus. Polynomial worst-case by conditional averaging and linear indexing.  
**Artifacts:** REPORT.md FOUR-193, REPORT.md FOUR-186, FOUR-188–189, FOUR-193–195, aggregate.py, aggregate.txt, surplus.py, double.py, pairing.py, channel.py, unfold.py, scan.py, outbox.jsonl line 93, surplus_gap.py, FOUR_ESCAPE (FOUR_ESCAPE.json, FOUR_ESCAPE.submitted.json, FOUR_ESCAPE.return.json), FOUR_RATE_BOUND (FOUR_RATE_BOUND.json, FOUR_RATE_BOUND.submitted.json, FOUR_RATE_BOUND.return.json)  
**Priority:** highest

**FOUR-445 | Unique seven-level multiplication table**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q-cell rings with scan difference δT for δ nonzero and T surjective onto −3..3 multiplicative modulo seven. All lengths and weights. Exactly the FOUR-440 table, least period 21 and |δ|=2/21. Every multiple of 21 works by repetition. No claim of unique records.  
**Artifacts:** REPORT.md FOUR-445, REPORT.md FOUR-440, FOUR-445–449, seven_levels.py, seven_levels.txt, seven_bound.py, seven_bound.txt, seven_exclude.py, seven_exclude.txt, hex_phase.py, scan.py, outbox.jsonl lines 207–208  
**Priority:** highest

**FOUR-454 | Write data under a fixed multiplication table**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary length 21k, X fills empty [0,3k) in Y, positive scan difference FOUR-440. Either full profile distinguishes assignments up to reflection, exactly 2k−1 bits via isolated square and cross bands.  
**Artifacts:** REPORT.md FOUR-454, REPORT.md FOUR-440, FOUR-453–457, seven_levels.py, table_code.py, table_code.txt, allscan.py, scan.py, outbox.jsonl lines 209–214  
**Priority:** highest

**FOUR-333 | Every limiting design curve has exponent four**  
**Status:** Unconditional  
**Summary & key equation(s):** Any sequence q→∞ has a subsequence along which the lower and upper limits of optimized R above floor(C√q) are of order C⁻⁴ for all large fixed C. Binary equal floor-half weights. Constants may depend on subsequence. Every pointwise limiting curve therefore has this decay.  
**Artifacts:** REPORT.md FOUR-333, REPORT.md FOUR-312–337, fib_correct.py, fib_correct.txt, marker_cancel.py, marker_cancel.txt, odd_clear.py, odd_clear.txt, block_shape.py, block_shape.txt, outbox.jsonl lines 150–151  
**Priority:** highest

**FOUR-382 | Optimal fixed-radius observation law**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform position on known odd squarefree period with largest prime P, n=ceil(C P log P/log log P), normalized adversarial errors ≤c/P. Full odd primorial. For fixed c,C>0 let ρ=Pr(F>2c) under independent uniform residues, F=∏_{odd q prime hitting}(1−1/q). Robust success fraction tends to one if Cρ>1, zero if Cρ<1. Threshold continuous with derivative zero almost everywhere on 0<c<1/2.  
**Artifacts:** REPORT.md FOUR-382, REPORT.md FOUR-374–386, certify.py, certify.txt, joint_hits.py, joint_hits.txt, hit_reader.py, quarter_index.py, outbox.jsonl lines 169–171  
**Priority:** highest

**FOUR-430 | Unique four-way triple ring**  
**Status:** Unconditional  
**Summary & key equation(s):** Two binary triples on a q-cell ring with MSE difference a nonzero real multiple of a nonzero imaginary Dirichlet character channel mod q. Exactly q=17 at order four, q=7,9,13,14,18 at order three and no other possibilities, including induced characters.  
**Artifacts:** REPORT.md FOUR-430, REPORT.md FOUR-424, FOUR-430–434, quartic.py, quartic.txt, quartic_small.txt, hex_phase.py, hex_phase.txt, phase_verify.py, phase_verify.txt, scan.py, outbox.jsonl lines 201–203  
**Priority:** highest

**FOUR-05 | Uniform noise margin**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under FOUR-01 for integer cells. Invert noisy half-scans by linear extension with zero at zero and even symmetry. Sup error ≤1/60 in count MSE gives jump error ≤(q−1)/(2q), hence exact rounding.  
**Artifacts:** REPORT.md FOUR-05, outbox.jsonl line 2 (decoder handoff)  
**Priority:** highest

**FOUR-08 | Correction at the optimal radius**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For integer circular cells with all half-scan count MSE errors strictly below 1/25, at most two folded roundings need one grid step. O(q²) candidates. All 14,040 signed perturbation trials recovered at q=2…9.  
**Artifacts:** REPORT.md FOUR-08, robust.py, robust.txt, scan.py, outbox.jsonl line 4  
**Priority:** highest

**FOUR-10 | Exact one-site measurement improves separation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Distinct integer cyclic MSE profiles at common q with equal E(1), including equal-weight binary records, have sup gap ≥√(8+√2)/30 by Gram submatrices and modular convolution.  
**Artifacts:** REPORT.md FOUR-10, outbox.jsonl lines 5–7  
**Priority:** highest

**FOUR-14 | Marker reads ordered bits**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition for n≥2 arbitrary bits on a length 3n binary circle. One at zero, payload at 3i+1, other cells zero. C(3i+1)=bit i. Direct isolated-lag designs require q≥3n.  
**Artifacts:** REPORT.md FOUR-14, reference.py, reference.txt, known.py, robust.py, scan.py, outbox.jsonl line 8  
**Priority:** highest

**FOUR-15 | Noisy marker decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under FOUR-14, MSE errors strictly below √(8+√2)/60 per size. E(n)=2(k²−k+1)/9 for payload weight k leaves at most two weight candidates. For n=1 complementary weights collide. No control_outcome returned for this mathematical example.  
**Artifacts:** REPORT.md FOUR-15, reference.py, reference.txt, known.py, robust.py, scan.py  
**Priority:** highest

**FOUR-17 | Optimal ring length with one marker**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Same raw-bit model as FOUR-20 with n≥2, unrestricted decoder. Minimum ring length 3n except n=3 where it is seven. Distinct pair sums in the payload set cause reflection collisions.  
**Artifacts:** REPORT.md FOUR-17–18, layouts.py, layouts.txt, scan.py, outbox.jsonl lines 9–10  
**Priority:** highest

**FOUR-19 | Short-layout uniqueness and first stability bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under FOUR-17. At 3n only two optimal site sets for n≥5, twelve for n=4. For n≥8, q=3n+r, 0≤r<n−4, r+6nr/(n+r−7)<n/2 forces nonzero mod-three coset placement. Extended by FOUR-20.  
**Artifacts:** REPORT.md FOUR-19, optimal.py, optimal.txt, layouts.py, scan.py, outbox.jsonl line 11  
**Priority:** highest

**FOUR-20 | Sharp rigidity threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. One fixed marker, n≥15 independent raw binary sites, all else zero. At 3n≤q<7n/2 injective systematic MSE readout requires and suffices for 3|q and all sites in a single nonzero class mod three. At 7h sites two classes mod seven support 2h bits.  
**Artifacts:** REPORT.md FOUR-20, outbox.jsonl line 12  
**Priority:** highest

**FOUR-21 | Divisor law for direct isolation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. With q≥4 and A,−A,A−A disjoint, maximum bits M(q)=q(p+1)/(4p) for least prime p dividing q with p≡3 mod 4, else floor(q/4). Includes a self-contained aperiodic difference-set argument.  
**Artifacts:** REPORT.md FOUR-21, capacity.py, capacity.txt, layouts.py, scan.py, outbox.jsonl line 13  
**Priority:** highest

**FOUR-23 | Exact unrestricted marker capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For q≥8, single fixed one and independent binary sites with zeros elsewhere, full systematic MSE capacity max(M(q),1+floor(q/4)) for any decoder. No distinct opposite pair and no sum of distinct sites in A are necessary and sufficient. At q=2…7 capacities 1,0,1,1,2,3.  
**Artifacts:** REPORT.md FOUR-23, flexible.py, flexible.txt, raw.py, raw.txt, capacity.py, layouts.py, layouts.txt, scan.py, robust.py, outbox.jsonl lines 14–15  
**Priority:** highest

**FOUR-25 | Asymptotically optimal two-marker rate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Two fixed ones, all other nonpayload sites zero. Reflection bounds capacity by q/2. At q=2p for odd prime p the even sites from four with markers 0,1 transmit p−2 bits via S=X+RX and (X−RX)²=S²−4zT.  
**Artifacts:** REPORT.md FOUR-25–26, prime.py, prime.txt, scan.py, robust.py, samcalc_v3_1.py, outbox.jsonl line 16  
**Priority:** highest

**FOUR-26 | Exact sign recovery from cyclic power**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition under FOUR-25. Divide by z−1 modulo the prime geometric sum until the constant in u=z−1 is nonzero mod p. Truncated series recovery with two anchors costs O(p²) coefficient operations after B. All 604 cases decoded.  
**Artifacts:** REPORT.md FOUR-26, prime.py, prime.txt, robust.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 17  
**Priority:** highest

**FOUR-29 | Optimal interleaved ternary layout**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For 2n cells, n=3^a≥9, odd cells zero except site 1 fixed one, even record X with X0=1,X1=0 and independent remaining bits or fixed zeros, minimum even zeros 5n/(6d)+d/2−2 at d=3^ceil(a/2).  
**Artifacts:** REPORT.md FOUR-29–30, ladder.py, ladder.txt, pins.py, pins.txt, prime.py, scan.py, robust.py, two.py, outbox.jsonl lines 18–19  
**Priority:** highest

**FOUR-30 | Matching obstruction by reflected fibers**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under FOUR-29. Highest unprotected m=3h gives lower bounds c(m) with a free mirror site, or n/m+(n/m−1)/2+h−2 with free siblings. Alternatives have equal internal correlations and identical cross terms with the anchor.  
**Artifacts:** REPORT.md FOUR-30, pins.py, pins.txt, two.py, ladder.py  
**Priority:** highest

**FOUR-31 | Signed layer reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition for FOUR-29 construction for powers d from 3 through n/3. Lift normalized square roots in shifted quotients to 3-adic precision L>4n/m, recover differences of residue means and telescope.  
**Artifacts:** REPORT.md FOUR-31, ladder.py, ladder.txt, prime.py, robust.py, scan.py, samcalc_v3_1.py  
**Priority:** highest

**FOUR-33 | All even lengths attain asymptotic half rate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. FOUR-29 interleaving for arbitrary n≥3. With D largest divisor ≤√n, τ divisor count and ω distinct prime count, at most 1+ceil(Dτ/2)+Dτ2^ω zeros suffice by sign tests and consecutive pins. Two-marker capacity divided by 2n tends to 1/2.  
**Artifacts:** REPORT.md FOUR-33, universal.py, universal.txt, mixed.py, pins.py, two.py, outbox.jsonl lines 20 and 22  
**Priority:** highest

**FOUR-35 | Exact two-prime zero count**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM in FOUR-33 layout with n=pq distinct primes p<q. Minimum frozen even zeros 1+min(p,(q−1)/2) via a mixed Fourier sign and additive bounded arrays.  
**Artifacts:** REPORT.md FOUR-35, mixed.py, mixed.txt, pins.py, two.py, outbox.jsonl lines 21–22  
**Priority:** highest

**FOUR-38 | Exact all-length decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** For valid FOUR-33 profiles at n≥3, SAMcalc plus python-flint. Factor the characteristic polynomial of multiplication by cz+t, t²=B, c=nm at order m. Orient and combine roots, then fill L pinned coefficients by triangular solve.  
**Artifacts:** REPORT.md FOUR-38, spectrum.py, spectrum.txt, universal.py, ladder.py, prime.py, scan.py, robust.py, mixed.py, pins.py, two.py, outbox.jsonl line 23  
**Priority:** highest

**FOUR-40 | Complete compatible lists**  
**Status:** Unconditional  
**Summary & key equation(s):** For valid interleaved data X0=1,X1=0, any extra zeros, fixed odd track. At most 2^(τ(n)−2) compatible words. Exact lists matched all payloads at n=3…12 plus 20 two-prime trials. Local check, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-40, fiber.py, fiber.txt, spectrum.py, mixed.py, universal.py, ladder.py, prime.py, scan.py, robust.py, pins.py, two.py, outbox.jsonl line 23  
**Priority:** highest

**FOUR-41 | Component law for every prime-power list**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-40 with n=p^a and one known compatible record, join active difference layers whenever a nonzero increment meets a nonzero preceding mean as in report. Exactly 2^b words for b unpinned components.  
**Artifacts:** REPORT.md FOUR-41, waves.py, waves.txt, two.py, prime.py, scan.py, robust.py, outbox.jsonl line 24  
**Priority:** highest

**FOUR-42 | Sharp prime-power ambiguities**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-41 without extra pins, maximum 2^(a−1) for odd primes. For p=2 maxima 1,1,2 then 2^(a−3) at a≥4.  
**Artifacts:** REPORT.md FOUR-42, waves.py, waves.txt, prime.py, two.py, scan.py, robust.py, outbox.jsonl line 23  
**Priority:** highest

**FOUR-44 | Integral projection criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** For a compatible interleaved record, frequency-order subset flip preserves the binary condition iff the projected A is integral. Its pinned coordinates must vanish. Norm equality makes it a coordinate mask.  
**Artifacts:** REPORT.md FOUR-44, links.py, links.txt, witness.py, witness.txt, outbox.jsonl lines 25–26  
**Priority:** highest

**FOUR-45 | Cube-free ambiguity graph**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under FOUR-44. At most three nonintegral layers per prime-local group suffice for component counting. Always holds at cube-free n. One observation per free component is necessary and sufficient. For n=pq distinct primes maximum two words with anchor only.  
**Artifacts:** REPORT.md FOUR-45, links.py, links.txt, composite.py, composite.txt, waves.py, prime.py, robust.py, scan.py, two.py, outbox.jsonl lines 25–26  
**Priority:** highest

**FOUR-46 | Quadratic site changes**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-44 at n=8s with s odd cube-free, valid binary flips before pins form a vector space under XOR. Anchor halves it and additional pins impose binary quadratic constraints.  
**Artifacts:** REPORT.md FOUR-46, witness.py, witness.txt, cross.py, cross8.txt, links.py  
**Priority:** highest

**FOUR-47 | First non-power-of-two list**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Fixed odd track with one at 1, even X0=1,X1=X2=0 and n=24. Exactly three compatible words for the listed profile, four without X2. Every smaller n gives powers of two under such pinning.  
**Artifacts:** REPORT.md FOUR-47, witness.py, witness.txt, links.py, waves.py, two.py, prime.py, scan.py, robust.py, samcalc_v3_1.py, cross.py, cross8.txt, outbox.jsonl line 27  
**Priority:** highest

**FOUR-50 | Exact dyadic layout overhead**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-29 interleaving for n=2^a. Fixed even zeros including X1 cost min over powers 4≤d≤n/2 of 3n/(2d)+d/2−2 for n≥128. At n=2,4,8,16,32,64 costs 1,1,2,4,7,11.  
**Artifacts:** REPORT.md FOUR-50–53, dyad.py, dyad.txt, dyadcheck.py, dyadcheck.txt, pins.py, two.py, outbox.jsonl line 28  
**Priority:** highest

**FOUR-51 | Dyadic simultaneous missing orders**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-50 highest unprotected m=2h with 1 mod m frozen and t=n/m gives bound L=2t+m/4−2. Add min(t−1,m/8−1) for m≥16, strengthened to min(t,m/8) for m≥32,t≥4.  
**Artifacts:** REPORT.md FOUR-51, dyad.py, dyad.txt, outbox.jsonl line 28  
**Priority:** highest

**FOUR-54 | Odd prime-power placement law**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-29 interleaving for n=p^a with prime p≥5 and a≥2, d=p^floor(a/2) yields minimum n/(pd)+(n/d−1)/(p−1)+(d−3)/2 frozen even zeros.  
**Artifacts:** REPORT.md FOUR-54, odd.py, odd.txt, ladder.py, outbox.jsonl line 29  
**Priority:** highest

**FOUR-56 | Contiguous strip on every ring**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition, q≥12 binary ring with markers 0,a=floor(q/3), free sites a+1…q−a−1 and remaining zeros. Reflected sum and ordinary square recover all q−2a−1 bits. Smaller a gives reflection collisions. All 3528 payloads at q=12…29 recovered. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-56, strip.py, strip.txt, robust.py, scan.py, samcalc_v3_1.py, outbox.jsonl lines 31–32  
**Priority:** highest

**FOUR-57 | Five-class readout**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. On 5n cells n≥2, marker zero and tracks at ±(1+5j) with X0=1,Y0=0 produce S=X+Y and XY. Prime n supports 2n−2 bits. Extra zeros of order at most n^(1/2+o(1)) suffice for general n.  
**Artifacts:** REPORT.md FOUR-57, fifth.py, fifthlift.txt, strip.py, odd.py, ladder.py, prime.py, robust.py, scan.py, outbox.jsonl line 30  
**Priority:** highest

**FOUR-58 | Sharp five-class overhead at prime powers**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-57 at odd n=p^a, a≥2, minimize n/(pd)+(n/d−1)/(p−1)+d−1 over powers p≤d≤n/p except n=27 minimum eight. At powers of two apply FOUR-50 at 2n.  
**Artifacts:** REPORT.md FOUR-58, fifth.py, fifthlift.txt, odd.py, dyad.py, dyad.txt, outbox.jsonl line 32  
**Priority:** highest

**FOUR-60 | Exact symmetry test above half density**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary cyclic records with fixed ones M, fixed zeros Z and >q/2 free sites. No rotation, reflection or complement aliases exactly under the four sum and difference covers of REPORT.md.  
**Artifacts:** REPORT.md FOUR-60, dense.py, dense.txt, three.cpp, verified3.txt, outbox.jsonl lines 33–34  
**Priority:** highest

**FOUR-62 | Dense symmetry-free collisions**  
**Status:** Unconditional  
**Summary & key equation(s):** In the FOUR-62 three-marker layout q=3ab, a≥6,b≥2,ab>12, 2ab−6 free sites. The four covers hold but full MSE collisions occur by periodic track exchange. Four local examples, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-62, dense.py, dense.txt, scan.py, samcalc_v3_1.py  
**Priority:** highest

**FOUR-66 | Opposite cells split the profile**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary spins q=4m give cyclic sum-track and negacyclic difference-track correlations (R_j±R_{2m−j})/4. Restrict difference support to the first m slots to read an aperiodic parity tag.  
**Artifacts:** REPORT.md FOUR-66, channel.py, channel.txt, scan.py, outbox.jsonl line 36  
**Priority:** highest

**FOUR-67 | Two linear sign readouts**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-66 masks. Subtract sign correlation from positive reference and halve modulo two to get L_a(v)_j=Σ v_i(a_{i+j}+a_{i−j}). Both complementary supports use the same matrix.  
**Artifacts:** REPORT.md FOUR-67, channel.py, channel.txt, outbox.jsonl line 36  
**Priority:** highest

**FOUR-68 | Complementary rank bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Endpoint-fixed binary mask a of length m, weight w, g,h the binary gcd degrees with reversal and x^(2m)−1. Sign ranks satisfy r_D≥w−g−1 and r_Z≥m−2−g−h.  
**Artifacts:** REPORT.md FOUR-68, channel.py, channel.txt, outbox.jsonl line 36  
**Priority:** highest

**FOUR-69 | Exact asymptotic rate of paired sign encoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, coding theory. With q=4m and FOUR-66 endpoint-fixed half-support masks, one maximal-rank representative per parity tag and independent signs, rate tends to log₂(6)/4. This is an encoded-message rate.  
**Artifacts:** REPORT.md FOUR-66–69, channel.py, channel.txt, scan.py, samcalc_v3_1.py, outbox.jsonl lines 36–37  
**Priority:** highest

**FOUR-70 | 64-cell codebook**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition, FOUR-66–69. At m=16 constructed 5486 tags carrying 103510892544 messages. All 2052 small and 120 larger local round trips passed. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-70, channel.py, channel.txt, scan.py, samcalc_v3_1.py, outbox.jsonl line 37  
**Priority:** highest

**FOUR-71 | Symmetric central choice**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-66 coding with sufficiently large even m. Given 2^b divisor bound of FOUR-69, u=b+2 central mirror pairs guarantee a mask with both gcd degrees below 2u for every constant-weight outside word under the four fixed outer bits.  
**Artifacts:** REPORT.md FOUR-71, demand.py, demand.txt, channel.py, reader.py, outbox.jsonl line 38  
**Priority:** highest

**FOUR-72 | Same rate without full dictionary**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-71 with b=o(m), address width b+4u+2 identifies a usable mask by weight, tag and low Z lags. Rate log₂(6)/4 with subexponential mask visits plus polynomial factorization.  
**Artifacts:** REPORT.md FOUR-72, demand.py, demand.txt, channel.py, reader.py, reader.txt, scan.py, samcalc_v3_1.py, outbox.jsonl lines 38–39  
**Priority:** highest

**FOUR-76 | Modulo-eight encoded rate**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary message encoding on q=4m cells with m a power of two. Difference mask confined to first m sites, odd weight near 3m/5. Adding modulo-eight sum correlations gives liminf rate ≥log₂(20/3)/4.  
**Artifacts:** REPORT.md FOUR-76–78, mod8.py, mod8.txt, channel.py, scan.py, outbox.jsonl lines 40–42  
**Priority:** highest

**FOUR-77 | Two disjoint determining sets**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-76 for any odd sum support the even flip kernel is self-orthogonal. Its weighted sum Σ 2^(−|v|/2) is at most (3/2)^d for dimension d.  
**Artifacts:** REPORT.md FOUR-77, mod8.py, mod8.txt, channel.py, outbox.jsonl line 42  
**Priority:** highest

**FOUR-78 | Crossing equations and mean list**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-77, crossing-system rank ≥|v|/2−1 and expected list ≤4(3/2)^d for uniform sum signs. Supersedes earlier weaker k/4 gain estimate.  
**Artifacts:** REPORT.md FOUR-78, mod8.py, mod8.txt, outbox.jsonl lines 40–42  
**Priority:** highest

**FOUR-81 | Working 41-bit code**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition. Combining two sum codes on 64 cells gives 2845391960064 guaranteed indices. All 2704 eligible tags improved. 24 actual round trips passed. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-81, joined.py, joined.txt, wider.py, wider.txt, skip.py, mod8.py, channel.py, scan.py, samcalc_v3_1.py  
**Priority:** highest

**FOUR-82 | Higher rate at all multiples of four**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM, binary circular count MSE profile through half length q=4m. Achievable liminf bits per cell at least log₂(4+2√2)/4 by antipodal encoding with unit sum masks and mod 8 observations.  
**Artifacts:** REPORT.md FOUR-66–69,76,82–85, scan.py, channel.py, mod8.py, mixedrank.py, mixedrank2.txt, outbox.jsonl line 44  
**Priority:** highest

**FOUR-84 | Crossing rank from variation**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-83 crossing rank ≥dim(E)/2−3 by complementary projections. For d-dimensional even flip kernel mean mod 8 list over uniform signs ≤2^(d/2+o(m)).  
**Artifacts:** REPORT.md FOUR-84, mod8.py, channel.py, mixedrank.py, mixedrank2.txt, outbox.jsonl line 44  
**Priority:** highest

**FOUR-87 | Collision counts as addresses**  
**Status:** Unconditional  
**Summary & key equation(s):** Finite deterministic channel with readable branch bits, N prefix words and P ordered equal-output pairs. Child capacities ceil(N²/P) sum to at least parent. For fixed odd sum support and mod 8 lag output use 2^d poly(m) time per address with d the even flip dimension.  
**Artifacts:** REPORT.md FOUR-87, branch.py, branch.txt, skip.py, mod8.py, channel.py, scan.py, outbox.jsonl line 45  
**Priority:** highest

**FOUR-91 | Forty-two whole bits**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q=64 half-profile, FOUR-81 parity table and integer routing. Odd supports upgraded yield 2864861694976 addresses, all supports 5637206482148. Each implementation checked 24 SAMcalc round trips. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-91, routed.py, routed.txt, fullroute.py, fullroute.txt, anchored.py, discrete.py, wider.py, mod8.py, skip.py, channel.py, scan.py, outbox.jsonl line 46  
**Priority:** highest

**FOUR-93 | Forty-three bits from two extents**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q=4m, m=4,8,16 with anchored difference extents m−1 and m−2 distinguished by last nonzero lag. Exact vector routing gives 174,646210,12839527043223 addresses. 72 SAMcalc checks matched. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-93, lengths.py, lengths.txt, exacttrack.py, exacttrack.txt, fullroute.py, anchored.py, wider.py, mod8.py, skip.py, channel.py, scan.py, outbox.jsonl line 47  
**Priority:** highest

**FOUR-94 | Forty-five bits by unrestricted masks**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM, binary q=64 systematic count MSE half-profile. Weight plus parity tags with unrestricted masks and signed wrap reference 2a−c. Four million seeded candidates yielded 259388 checked rows and 41922014045704 addresses. All 104 sampled round trips matched. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-94, ring.cpp, ring, ring.txt, unrestricted.py, unrestricted.txt, mod8.py, channel.py, scan.py, outbox.jsonl line 48  
**Priority:** highest

**FOUR-96 | Optimal whole bits for parity and mod-four design**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q=4m with m a power of two ≥2, one mask per weight and parity label, sign data restricted to mod 4. Full row rank max(0,m−1−floor(K/2)) at uncapped mask multiplicity K. At q=64 upper 42372920336128 addresses gives 45 whole bits attained by FOUR-94.  
**Artifacts:** REPORT.md FOUR-94–96, ceiling.py, ceiling.txt, ring.cpp, ring.txt, unrestricted.py, unrestricted.txt, outbox.jsonl line 49  
**Priority:** highest

**FOUR-99 | Multiple masks per label reach 46 bits**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q=64 weight and mod 4 track correlations. Smaller support sizes 7,9,11,13,15 with full complementary rank. Union size U yields U·32768 addresses per orientation. 145310 labels, 89153530888192 addresses, 64 sampled SAMcalc recoveries. No control_outcome returned. Initial compile name conflict fixed with ::rank.  
**Artifacts:** REPORT.md FOUR-99, union.cpp, union, union.txt, multiplex.py, multiplex.txt, unrestricted.py, mod8.py, channel.py, scan.py, outbox.jsonl line 50  
**Priority:** highest

**FOUR-100 | Forty-seven whole bits**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q=64, weight plus two mod 4 tracks, FOUR-99 union rule for smaller sizes 9–15 and rank-30 balanced labels. 187334 labels carry 154876161490944 addresses. All 64 sampled SAMcalc round trips matched. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-99–100, expanded.cpp, expanded, expanded.txt, ring.cpp, ring.txt, combined.py, combined.txt, unrestricted.py, mod8.py, channel.py, scan.py, outbox.jsonl line 51  
**Priority:** highest

**FOUR-103 | 47 bits with 5660 bytes of stored table data**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q=64, FOUR-100 candidate stream with shared per-weight thresholds and one flag per tag. 172140 oriented labels, 141241006555136 addresses. Stored flags.xz 5660 bytes excluding software and runtime memory. All 64 sampled SAMcalc checks passed. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-103, tiny_pack.py, thresholds.py, thresholds.txt, sizes.xz, flags.xz, tiny.py, tiny.txt, replay.cpp, replay, compact.py, combined.py, unrestricted.py, mod8.py, channel.py, scan.py, outbox.jsonl line 52  
**Priority:** highest

**FOUR-104 | Exact parity label fibers**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary cyclic length 2m with m a power of two ≥2, without fixing exact weight. Every FOUR-95 label occurs. At leading y-degree k≤m−2 each has 2^(m+1) masks. At k=m−1 or zero norm each has 2^m. Square-zero lifts supply all high coefficients after one toggle.  
**Artifacts:** REPORT.md FOUR-95,104, lift.cpp, outbox.jsonl line 53  
**Priority:** highest

**FOUR-106 | Direct 47-bit code**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-105 gives 162634676436992 addresses. Shared thresholds give 148211251544064 with 4388-byte compressed table. At weights 14 and 16 all 8192 labels each reach full used unions. All 64 SAMcalc samples matched, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-106, lift.cpp, lift, lift.txt, lift_stats.py, lift_stats.txt, direct.xz, direct.py, direct.txt, compact.py, combined.py, unrestricted.py, mod8.py, channel.py, scan.py  
**Priority:** highest

**FOUR-108 | Forty-seven bits without an external data table**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q=64, FOUR-105 union rule. Eight fixed width cases on folded labels checked against all 262144 weight-label pairs. 672 blocks carry 140965322948608 addresses. All 64 sampled SAMcalc round trips matched. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-108, formula.py, formula.txt, simple.py, simple.txt, rule.py, folded.py, lift.cpp, lift, lift.txt, direct.py, compact.py, combined.py, unrestricted.py, mod8.py, channel.py, scan.py, outbox.jsonl line 54  
**Priority:** highest

**FOUR-109 | Exact sign rank balance**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary paired shifts at length 2m, support weight w, rank r and restricted ranks A,B. Always |A−B−w+m|≤m−r. If r=m−1 and m even or if r=m−1 and w odd, A−B=w−m.  
**Artifacts:** REPORT.md FOUR-109, balance.py, balance.txt, paritylaw.py, paritylaw.txt, mod8.py, outbox.jsonl lines 55–56  
**Priority:** highest

**FOUR-113 | Exact residual pairing**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-111 balanced lift with fold weight s and multiplicity one, U,V folded words vanishing on doubles and empties respectively. Track rank m−dim U−dim V+s/2+rank B for affine pairing B on the quotients by f. All eligible m=4,8 cases matched direct ranks. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-113, pairing.py, pairing.txt, double.py, balance.py, mod8.py, outbox.jsonl line 58  
**Priority:** highest

**FOUR-117 | Six singles defeat the common kernel test**  
**Status:** Unconditional  
**Summary & key equation(s):** Negative answer to FOUR-116 under FOUR-113 independence. At m=16, f=9036, D=3233, all 64 orientations have rank 14 and no common residual null vector. Determinant y(1+y) vanishes at both bits. Minimal s=6. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-117, uncommon.py, uncommon.txt, vanish.py, vanish.txt, pairing.py, double.py, balance.py, mod8.py, outbox.jsonl line 59  
**Priority:** highest

**FOUR-120 | Uniform prescribed-label sampler**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary length 2m, m a power of two ≥4, leading-degree-one norm y+Σ cⱼyʲ with j≥3. Uniform recursive fold correction and uniform linear lifts sample all 2^(m+1) masks equally with independent fair bits. Seeded norm checks 100 each at m=4,8,16,32,64,128. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-104,120, target.py, target.txt, fastlabel.py, balance.py, mod8.py, outbox.jsonl line 60  
**Priority:** highest

**FOUR-126 | Frequency ambiguity by ideal exponents**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary word evaluated at primitive d-th root, d>1 dividing q. For fixed squared magnitude, log₂ list ≤log₂(2φ(d)²)+Σ log₂(1+e) with e prime ideal exponents of the actual value, zero exponents by convention at zero.  
**Artifacts:** REPORT.md FOUR-126, outbox.jsonl lines 61–62  
**Priority:** highest

**FOUR-127 | Sublinear total ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-123 uniform binary inputs, for fixed A≥1 prime ideals of norm >d^A at d>√q cost ≤2q/A bits total. Remaining expected costs o(q) including primes dividing d. Let A grow after the limit.  
**Artifacts:** REPORT.md FOUR-127, outbox.jsonl lines 61–62  
**Priority:** highest

**FOUR-128 | Logarithmic redundancy bound**  
**Status:** Unconditional  
**Summary & key equation(s):** For every q→∞ uniform binary ring and exact half-profile, H(X|Y)≤(512+o(1))q/ln q bits. For c>512 probability log₂ list exceeds c q/ln q is ≤q^(−1/2+o(1)). Subgroup invariance gives C(B)≤2·6^(4B) for t≥4, B≥1.  
**Artifacts:** REPORT.md FOUR-123–128, outbox.jsonl line 63  
**Priority:** highest

**FOUR-130 | Entropy rate of primitive finite-state outputs**  
**Status:** Unconditional  
**Summary & key equation(s):** Fixed finite binary edge-emitting Markov source with primitive transition matrix and arbitrary initial law. For q consecutive outputs X and exact circular half-profile Y, H(X|Y)=O(q log log q/log q) by conditioning on disjoint bridges. Monomial bridge difference of unit coefficient improves this to O(q/log q).  
**Artifacts:** REPORT.md FOUR-123–130, constrained.py, constrained.txt, outbox.jsonl line 64  
**Priority:** highest

**FOUR-133 | All finite-state Markov entropy rates**  
**Status:** Unconditional  
**Summary & key equation(s):** Any fixed finite time-homogeneous binary edge-emitting Markov source with arbitrary initial law, including periodic and reducible chains. H(X|Y)=O(q log log q/log q) for its exact q-cell sampling half-profile by projection to a subfield generated by the period step and conditioning on class entry.  
**Artifacts:** REPORT.md FOUR-130,132–133, periodic.py, periodic.txt, outbox.jsonl line 65  
**Priority:** highest

**FOUR-136 | Reversible candidate header**  
**Status:** Unconditional  
**Summary & key equation(s):** q=kb with even k, b divisible by three, r<b/3 bits in full or empty columns 3t+1 with marker 0, other columns weight k/2. Lag sums isolate centered column signs. Both header and mixed terms can be removed exactly, allowing a candidate index inside the same profile.  
**Artifacts:** REPORT.md FOUR-136, ordinal.py, ordinal.txt, scan.py, outbox.jsonl line 66  
**Priority:** highest

**FOUR-138 | Constructive rate one for every payload**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q=kb, b→∞ through multiples of three, even k~(ln b)^(1/3), r=ceil(q/(ln q)^(2/3)). Constant-weight payload columns, floor(√q) complementary strip pairs, r-bit header. Uniformly for every fixed payload expected log blank list O(q log log q/log q) over strip bits. Deterministic search reaches rate one with exhaustive lists.  
**Artifacts:** REPORT.md FOUR-126–132,136–138, ordinal.py, ordinal.txt (header only), outbox.jsonl line 66  
**Priority:** highest

**FOUR-140 | Half-exponent search at rate one**  
**Status:** Unconditional  
**Summary & key equation(s):** Sufficiently large power-of-two q=kb, power-of-two k comparable to (ln q)^(1/3), FOUR-138 strip and r, marker column weight k/2+1. Deterministic rate-one family with 2^(q/2+o(q)) time and polynomial space via FOUR-139, prefix counts and polynomial-time rational factorization.  
**Artifacts:** REPORT.md FOUR-136–140, ordinal.py, splitword.py, halflist.py, hybrid.py, hybrid.txt, outbox.jsonl line 67  
**Priority:** highest

**FOUR-142 | Binary unfolding bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd total integer word, power-of-two fold length n≥2. Bitwise extension via negacyclic correlation equations has ≤2^(floor(u/2)+1) branches at u active sites by self-orthogonal row quotient.  
**Artifacts:** REPORT.md FOUR-142, unfold.py, unfold.txt, stair.py, stair.txt, outbox.jsonl lines 68–69  
**Priority:** highest

**FOUR-144 | Rate one with one-eighth search exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-140 power-of-two layout, restrict payload columns to typical half-count pairs at K=1,2,4 and prune cumulative active sites. Rate tends to one with 2^(q/8+o(q)) time and polynomial space.  
**Artifacts:** REPORT.md FOUR-138,140,142–144, unfold.py, unfold.txt, stair.py, stair.txt, scan.py (unpruned checks), outbox.jsonl lines 68–69  
**Priority:** highest

**FOUR-147 | Typical one-sixth deficiency**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform odd binary mask a of power-of-two length N. Restricted paired shift deficiency δ=weight−rank exceeds (1/6+ε)N with probability ≤exp(−c_ε N) for each fixed ε>0 at large N. Recursive conditional bound 1/8 plus one quarter normalized folded deficiency. Small means at 4,8,16 are 3/2,2,293/128.  
**Artifacts:** REPORT.md FOUR-147, shrink.py, shrink.txt, balance.py, mod8.py, outbox.jsonl line 70  
**Priority:** highest

**FOUR-148 | Typical charge across folds**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform odd binary word of power-of-two length q. At every single unfolding step true path charge ≤(20453/196608+ε)q except with exponentially small probability for fixed ε>0. Conditional thinning at K=1,2,4,8 and deterministic tail.  
**Artifacts:** REPORT.md FOUR-146–148, work.py, work.txt, outbox.jsonl line 71  
**Priority:** highest

**FOUR-149 | Faster rate-one family with shared advice**  
**Status:** Unconditional  
**Summary & key equation(s):** At large power-of-two q with FOUR-140 layout and extra translation header, for each fixed ε>0 there exists O(q²)-bit shared advice giving rate one and online time 2^((20453/196608+ε)q+o(q)) with polynomial space. Random advice succeeds with probability tending to one.  
**Artifacts:** REPORT.md FOUR-140,143,148–149, work.py, work.txt, loadtest.py, loadtest.txt, outbox.jsonl line 71  
**Priority:** highest

**FOUR-152 | Advice-free 11/96 exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** Large power-of-two q with FOUR-140 layout, two complementary strips and typical four-site counts. Encode length q/4 counts first then internal patterns by FOUR-151. Rate tends to one in 2^(11q/96+o(q)) time and polynomial space.  
**Artifacts:** REPORT.md FOUR-138,140,142–144,147–148,151–152, quota.py, quota.txt, work.py, work.txt, unfold.py, unfold.txt, outbox.jsonl line 72  
**Priority:** highest

**FOUR-155 | Uniform rate-one exponent 13411/131072**  
**Status:** Unconditional  
**Summary & key equation(s):** Large power-of-two q, FOUR-140 marker and header with two parity-preserving strips. Three-stage chunk encoding controls all true path charges via conditional potentials. Deterministic rate-one family, polynomial space and time 2^((13411/131072)q+o(q)), no shared advice.  
**Artifacts:** REPORT.md FOUR-140,142–144,148,153–155, potential.py, potential.txt, work.py, work.txt, unfold.py, stair.py (component tests), outbox.jsonl lines 73–74  
**Priority:** highest

**FOUR-162 | Geometric rank defect**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary paired equations on b even, k=2r dyadic rows, column parities e₀, variables at b/2 and one per nonfixed reflection pair. Uniform even half column conditional on all others gives d=min(r,2+G), Pr(G≥i)=2^−i. Toggle rows 1 and 3 to exchange minimum and larger for k≥8. Minimum persists through folding.  
**Artifacts:** REPORT.md FOUR-162, critical.py, critical.txt, stagebounds.py, balance.py, outbox.jsonl line 76  
**Priority:** highest

**FOUR-168 | Linear quadratic reader**  
**Status:** Unconditional  
**Summary & key equation(s):** Same hypotheses as FOUR-167. In the binary cyclic ring ord(M)=1, so v(v+M)=0 has exactly four solutions. Weight and even-index parity of Y select a unique affine root.  
**Artifacts:** REPORT.md FOUR-168, oddpair.py, oddpair.txt, unfold.py, scan.py, outbox.jsonl lines 77–79  
**Priority:** highest

**FOUR-169 | Two parity bits for a single marker**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition at q=2n dyadic n≥4 with single odd-track marker. Even-track even-index parity one and odd-index parity zero give n−2 bits. Exhaustive n=4,8,16 and 20 seeded each at 32,64,128 matched locally. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-169, oddpair.py, oddpair.txt, unfold.py, scan.py, outbox.jsonl lines 77–79  
**Priority:** highest

**FOUR-175 | Near-complete polynomial addressing**  
**Status:** Unconditional  
**Summary & key equation(s):** Single odd-track marker, unrestricted binary even track of dyadic length n≥4, exact SAM count MSE. Choose dyadic d near √n. Exclude all-singleton blocks and require an odd block. One linear solve and block ranking attain 2^(n−1)(1−2^−Ω(√n)) addresses.  
**Artifacts:** REPORT.md FOUR-175, almost.py, almost.txt, oddpair.py, unfold.py, scan.py, outbox.jsonl line 81  
**Priority:** highest

**FOUR-177 | Sharp marker deficit exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** Single odd-track marker, unrestricted binary even track of dyadic length n≥4, exact SAM count MSE. Profile count 2^(n−1)−2^(n−(1+o(1))F) as n grows, F=min dyadic 2≤d≤n of 2n/d+(d/4)(1+log₂(n/d)).  
**Artifacts:** REPORT.md FOUR-177, almost.py, almost.txt, oddpair.py, unfold.py, scan.py, outbox.jsonl line 81, outbox.jsonl lines 82–83, optimum.py, optimum.txt  
**Priority:** highest

**FOUR-178 | Exact optimal marker bits**  
**Status:** Unconditional  
**Summary & key equation(s):** Single odd-track marker, unrestricted binary even track of dyadic length n≥4, exact SAM count MSE. Whole-bit optimum n−2 for n≥16 and n−1 for 4,8. Exhaustive local jump census at 4,8,16 gives 10,134,32390 profiles. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-178, almost.py, almost.txt, oddpair.py, unfold.py, scan.py, outbox.jsonl line 81, outbox.jsonl lines 82–83, optimum.py, optimum.txt  
**Priority:** highest

**FOUR-179 | Three ones achieve fixed-track optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact binary sampling scan, dyadic n≥64, even track X=1+z+z³. Nonconstant classes mod 8, nonzero M parity at length eight and Y(11) nonzero mod 17 give at least 13/16 of all odd tracks with unique recovery. Hence n−1 bits.  
**Artifacts:** REPORT.md FOUR-179, asymmetric.py, asymmetric.txt, oddpair.py, unfold.py, scan.py, outbox.jsonl line 84  
**Priority:** highest

**FOUR-180 | Universal fixed-track ceiling**  
**Status:** Unconditional  
**Summary & key equation(s):** Dyadic n≥2, fixed binary X. For nonconstant X, choices X and z⁻¹X for the other track collide. Constant X admits shifts. Thus ≤n−1 whole bits.  
**Artifacts:** REPORT.md FOUR-180, asymmetric.py, asymmetric.txt, oddpair.py, unfold.py, scan.py, outbox.jsonl line 84  
**Priority:** highest

**FOUR-182 | Two-track polynomial reader**  
**Status:** Unconditional  
**Summary & key equation(s):** Dyadic b≥4, L=2 or 4, exact MSE on 2Lb cells. X marker plus b-periodic data, Y odd with prescribed pins and no all-one columns. High quotient quadratic mod four and low binary linear system give 2^(b−1)(2^L−1)^(b−3) addresses.  
**Artifacts:** REPORT.md FOUR-182, half.py, half.txt, quarter.py, quarter_full.txt, asymmetric.py, oddpair.py, unfold.py, scan.py, outbox.jsonl lines 85–87  
**Priority:** highest

**FOUR-185 | Six choices per four cells**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-182 with L=2 gives asymptotic log₂(6)/4 and 159 whole bits at 256 cells. All 104 local tests including 13 heavy matched, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-185, half.py, half.txt, quarter.py, quarter_full.txt, asymmetric.py, oddpair.py, unfold.py, scan.py, outbox.jsonl lines 85–87  
**Priority:** highest

**FOUR-188 | Typical surplus for every basis**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-186, fixed 0<p<1, w nearest odd to pn, H binary entropy. If H(p)>H(p/2)+(2+log₂(1−p/2))/8 then outside an exponentially small fraction of weight-w Y every even basis gives r≥w/8−O(log n).  
**Artifacts:** REPORT.md FOUR-188, REPORT.md FOUR-188–189, surplus.py, surplus.txt, outbox.jsonl lines 89–92, surplus_gap.py, FOUR_GAP (FOUR_GAP.json, FOUR_GAP.submitted.json, FOUR_GAP.return.json), FOUR_RATE (FOUR_RATE.json, FOUR_RATE.submitted.json, FOUR_RATE.return.json), FOUR_GAP_BOUND (FOUR_GAP_BOUND.json, FOUR_GAP_BOUND.submitted.json, FOUR_GAP_BOUND.return.json), FOUR_RATE_BOUND (FOUR_RATE_BOUND.json, FOUR_RATE_BOUND.submitted.json, FOUR_RATE_BOUND.return.json)  
**Priority:** highest

**FOUR-194 | Eight-bit pivot coding**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-193 with p=.46,u=p/2, β=(1+(1−p)^8)/2. Compressed rate B=H(u)+(2+log₂ β)/8. H(p)−B−(p/8)log₂(8/5) exceeds .036 in natural units after scaling by ln 2. GEN5_LOG_EVALUATE completed, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-194, REPORT.md FOUR-186, FOUR-188–189, FOUR-193–195, aggregate.py, aggregate.txt, surplus.py, double.py, pairing.py, channel.py, unfold.py, scan.py, outbox.jsonl line 93, surplus_gap.py, FOUR_ESCAPE (FOUR_ESCAPE.json, FOUR_ESCAPE.submitted.json, FOUR_ESCAPE.return.json), FOUR_RATE_BOUND (FOUR_RATE_BOUND.json, FOUR_RATE_BOUND.submitted.json, FOUR_RATE_BOUND.return.json)  
**Priority:** highest

**FOUR-199 | Finite onset of fallback budget**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-193 with p=23/50, dyadic n≥512, field lengths of FOUR-197. Worst-case description fits for every n. At 512 the integer bound is 498 versus 499 bits available, giving 2643 message bits in 4096 cells.  
**Artifacts:** REPORT.md FOUR-199, outer.py, aggregate.py, escape.py, periodic_escape.py, surplus.py, double.py, pairing.py, channel.py, unfold.py, scan.py, cutoff.py, cutoff.txt, surplus_gap.py, FOUR_ESCAPE (FOUR_ESCAPE.json, FOUR_ESCAPE.submitted.json, FOUR_ESCAPE.return.json)  
**Priority:** highest

**FOUR-200 | End-to-end forced fallback**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact 512-cell scan, n=64,w=31,R=2 forced test. Alternate weight 29 for rank-one mask, mode 31 for both endpoints. Three addresses recovered by SAMcalc scan with both SAMcalc and independent FLINT inverses and matched local direct jumps, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-200, outer.py, aggregate.py, escape.py, periodic_escape.py, surplus.py, double.py, pairing.py, channel.py, unfold.py, scan.py, outer.txt, outer_check.py, outer_check.txt, outer_direct.py, outer_direct.txt  
**Priority:** highest

**FOUR-202 | Product-only exact dyadic inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** Dyadic q≥2, exact scaled half-profile of binary cells. Recursion on even samples and even lags. Negacyclic odd differences become invertible after (1−x)/2. O(q log q) aggregate product length at O(log q) coefficient bits.  
**Artifacts:** REPORT.md FOUR-202, dyadinverse.py, scan.py, dyadtest.py, dyadtest.txt, outbox.jsonl lines 95–96  
**Priority:** highest

**FOUR-205 | Matrix-free forward and byte route**  
**Status:** Unconditional  
**Summary & key equation(s):** Dyadic q. O(q) aggregate product length forward. SAMcalc byte convolution at 16384 took 0.090s forward, 0.659s inverse. Built-in scan matches through 512, direct sums through 1024, cyclic products through 16384 locally. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-205, dyadinverse.py, scan.py, dyadtest.py, dyadtest.txt, outbox.jsonl lines 95–96, dyadforward.py, dyadforward.txt, dyadbyte.py, dyadbyte.txt  
**Priority:** highest

**FOUR-206 | 4096-cell composed demonstration**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-199 n=512,w=235,R=7, 2643 bits. Endpoints and interior recovered. Four n=64 cases included mode 29. Local assertions matched, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-206, dyadinverse.py, scan.py, dyadtest.py, dyadtest.txt, outbox.jsonl lines 95–96, dyadforward.py, dyadforward.txt, dyadbyte.py, dyadbyte.txt, fullscan.py, fullscan.txt, outer.py, escape.py, aggregate.py, surplus.py, channel.py, double.py, pairing.py, unfold.py  
**Priority:** highest

**FOUR-207 | All-length integer scan transform**  
**Status:** Unconditional  
**Summary & key equation(s):** Any q≥2. For K(md mod q), group indices by additive orders a,b and cyclically convolve over units modulo ab/gcd(ab,q). Total padded slots q^(1+o(1)).  
**Artifacts:** REPORT.md FOUR-207, allscan.py, allscan.txt, scan.py, outbox.jsonl line 97  
**Priority:** highest

**FOUR-208 | Euler-filtered inverse**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary exact MSE, all q≥2. Six prime filters and certified cosine iteration give Fourier error recurrence e′≤e/10+1/128. Direct jumps matched at all 77 tested sizes through 1155 locally. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-208, allscan.py, allscan.txt, scan.py, outbox.jsonl line 97  
**Priority:** highest

**FOUR-210 | Constant list at sharp radius**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q≥2, MSE sup noise <1/25. Rounded inverse with S=1024q and residual ≤1/4096 gives squared jump error <3/2. At most three grid sites may change and at most three zero-sum candidates need forward checking.  
**Artifacts:** REPORT.md FOUR-210, allscan.py, allscan.txt, scan.py, outbox.jsonl line 97, allnoise.py, allnoise.txt, robust.py, outbox.jsonl lines 98–99  
**Priority:** highest

**FOUR-212 | Sharp uniform inverse norm**  
**Status:** Unconditional  
**Summary & key equation(s):** For every q≥2 the MSE sup to full jump sup row norm is strictly below 16, with supremum 16. Independent rounding safe through error 1/32.  
**Artifacts:** REPORT.md FOUR-212, REPORT.md FOUR-212–215, rowbounds.py, rowbounds.txt, rowfloat.py, rowfloat.txt, norms.py, norms.txt, outbox.jsonl lines 100–101  
**Priority:** highest

**FOUR-217 | Sharp constrained rounding threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** All q≥2 exact real inverse with MSE sup noise <1/26. Normalize fixed sites by two and floor then raise largest fractions to restore zero sum. All 14040 local q=2…9 cases passed at .0384615. q=25 tie at 1/26 and switch at .0384616. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-217, REPORT.md FOUR-217–220, sumround.py, sumround.txt, robust.py, scan.py, contrast.py, contrast.txt, sinebound.py, sinebound.txt, sinefloat.py, sinefloat.txt, outbox.jsonl lines 102–103  
**Priority:** highest

**FOUR-220 | Sharp normalized inverse contrast**  
**Status:** Unconditional  
**Summary & key equation(s):** All q≥2. Möbius regrouping saves 168/170 at order seven and bounds order five by 25(1+1/25)=26, attained q=25. This is the sharp norm over all contrasts after normalizing fixed positions.  
**Artifacts:** REPORT.md FOUR-220, REPORT.md FOUR-217–220, sumround.py, sumround.txt, robust.py, scan.py, contrast.py, contrast.txt, sinebound.py, sinebound.txt, sinefloat.py, sinefloat.txt, outbox.jsonl lines 102–103  
**Priority:** highest

**FOUR-221 | Unique exceptional rounding pair**  
**Status:** Unconditional  
**Summary & key equation(s):** All q≥2, exact inverse and binary MSE sup error <1/25. Normalized sum rounding works unless 25 divides q, where only q/5 versus 2q/5 can reverse. Existing E(1) resolves with gap 2/25.  
**Artifacts:** REPORT.md FOUR-221, REPORT.md FOUR-218–224, narrow.py, narrow.txt, narrowcert.py, narrowcert.txt, sinebound.py, sinebound.txt, outbox.jsonl line 104, onecheck.py, onecheck.txt  
**Priority:** highest

**FOUR-223 | Full exceptional contrast classification**  
**Status:** Unconditional  
**Summary & key equation(s):** All normalized inverse contrasts below 24.96 except q/5 versus 2q/5, exactly 25 or 26 according as 25 does not or does divide q. Doubled frequencies through 100 and short comparable orders checked with SAMcalc 40-trit endpoints. Local tests passed, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-223, REPORT.md FOUR-218–224, narrow.py, narrow.txt, narrowcert.py, narrowcert.txt, sinebound.py, sinebound.txt, outbox.jsonl line 104  
**Priority:** highest

**FOUR-224 | Finite-precision one-reading repair**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary MSE noise <1/25, S=32768q and residual 1/65536. Recheck E(1) when 5 divides q. All 14040 small and eight larger cases recovered at 1/25−10^−15 plus eight forced exchanges. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-224, REPORT.md FOUR-218–224, narrow.py, narrow.txt, narrowcert.py, narrowcert.txt, sinebound.py, sinebound.txt, outbox.jsonl line 104, onecheck.py, onecheck.txt, allscan.py, robust.py, scan.py  
**Priority:** highest

**FOUR-225 | Sharp five-free lattice separation**  
**Status:** Unconditional  
**Summary & key equation(s):** q≥2 not divisible by five, integer reflected zero-sum jump lattice with even fixed entries. Minimum uniform MSE gap 2/17. Only scaled order-17 pair patterns (1,4 vs 2,8) and (3,5 vs 6,7), up to sign. Initial primitive search q≤36.  
**Artifacts:** REPORT.md FOUR-225, REPORT.md FOUR-225–230, shortscan.py, shortscan.txt, relations.py, relations.txt, lowrelations.py, lowrelations.txt, minors.py, minors.txt, torsion.py, torsion.txt, short17.py, short17.txt, lift17.py, lift17.txt, outbox.jsonl lines 105–107  
**Priority:** highest

**FOUR-232 | Second pattern excluded at all lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary 17k-ring second equality pattern in FOUR-225. Linear inequality over 1964 orbit profiles forces normalized lighter weight ≥26/9, impossible. Local exact checks passed, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-232, REPORT.md FOUR-230, FOUR-232–236, hull17.py, hull17.txt, orbitcert.py, orbitcert.txt, outbox.jsonl lines 108–109  
**Priority:** highest

**FOUR-240 | Five-free robust reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition on binary rings q≥2, 5∤q. Under absolute scan errors <1/17 normalized estimate has weighted squared error <1.56 and pointwise error <.942. At most six nonfixed sites change among ≤463 eligible sites. Exact forward checks recover jumps.  
**Artifacts:** REPORT.md FOUR-240, decode17.py, decode17.txt, allscan.py, robust.py, scan.py, list17.cpp, list17, list17.txt, ordered17.cpp, ordered17, ordered17.txt, outbox.jsonl line 111  
**Priority:** highest

**FOUR-252 | One size for arbitrary amplitudes**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition for nonzero reflection-symmetric zero-sum integer B with even fixed sites, length q≥2, support s, H=ΣB². Find a reading difference ≥max(2/25,2√H/61) in O(s² log q) trigonometric terms and O(s ceil√s) integer terms via normalized P² and 200 ceil√s multiples.  
**Artifacts:** REPORT.md FOUR-252, anysize.py, anysize.txt, separator.py, separator_test.py, allscan.py, scan.py, outbox.jsonl line 115  
**Priority:** highest

**FOUR-254 | Universal randomized size**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM scan, arbitrary q≥2 and jump difference with energy H. Uniform residue multiplied independently by p|q with probability 1/(p²+1) each gives expected squared MSE difference ≥H/900. At support s and H>0 probability at threshold a√H is ≥(1/900−a²)/(s/64−a²) for 0≤a<1/30.  
**Artifacts:** REPORT.md FOUR-254, REPORT.md FOUR-05, outbox.jsonl line 116  
**Priority:** highest

**FOUR-255 | Minimax sharpness**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM harmonic analysis on symmetric integer zero-sum arrays with even fixed entries. Any size law depending only on length has infimum expected squared MSE difference divided by nonzero jump energy ≤1/900 over lengths and lattice vectors. Smooth exponent boxes on prime rings attain the limit.  
**Artifacts:** REPORT.md FOUR-255, REPORT.md FOUR-05, outbox.jsonl line 116, outbox.jsonl line 117  
**Priority:** highest

**FOUR-258 | Binary minimax limit at all lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM systematic scan. On equal floor-half weight binary pairs with H>0 even restricting disagreements to any fixed positive fraction or less, best size-law worst expected E²/H tends to 1/900 through all q. This settles the binary question in FOUR-255.  
**Artifacts:** REPORT.md FOUR-258, REPORT.md FOUR-254–256, FOUR-258–262, outbox.jsonl lines 118–120, binary_power.py, binary_power.txt, allscan.py, scan.py  
**Priority:** highest

**FOUR-259 | Preimages remove the prime hypothesis**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM harmonic analysis. For a fixed smooth exponent box J, signs (−1)^Ω and retained uniform target t away from zero of order >2 max J, U_t(m)=Σ signs [jm=±t], zero on discards. Uniform RMS over targets of AU_t−U_t/30 is o(√(|J|/q)) as box bounds grow in stated order.  
**Artifacts:** REPORT.md FOUR-259, REPORT.md FOUR-254–256, FOUR-258–262, outbox.jsonl lines 118–120, binary_power.py, binary_power.txt, allscan.py, scan.py  
**Priority:** highest

**FOUR-260 | Binary sparse spectral approximation**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Fourier analysis. Fixed bounded reflected signed targets supported on boundedly many modes away from zero can be written as scaled binary jump power differences with pointwise error O(log q/q + indicator of support times √(log q/q)). Fixed weight and arbitrarily small fixed fractional disagreement allowed.  
**Artifacts:** REPORT.md FOUR-260, REPORT.md FOUR-254–256, FOUR-258–262, outbox.jsonl lines 118–120, binary_power.py, binary_power.txt, allscan.py, scan.py  
**Priority:** highest

**FOUR-261 | Binary transfer of uniform power ratios**  
**Status:** Unconditional  
**Summary & key equation(s):** Any nonzero reflected real base P on n residues. Uniform ‖AP‖²/‖P‖² is approximable on binary pairs of equal floor-half weight along multiples nℓ with ℓ prime. Thus FOUR-256 sharpness and FOUR-257 failure extend to binary records.  
**Artifacts:** REPORT.md FOUR-261, REPORT.md FOUR-254–256, FOUR-258–262, outbox.jsonl lines 118–120, binary_power.py, binary_power.txt, allscan.py, scan.py  
**Priority:** highest

**FOUR-263 | Envelope principle**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM binary experiments under FOUR-258, R=900 times worst expected E²/H. With T averaging squarefree dilations, R‖Tf‖₂²≤λ(f²)+o(1) uniformly for bounded nonnegative reflected f. Infimum quotient over all such arrays without a common bound gives a finite lower bound.  
**Artifacts:** REPORT.md FOUR-263, REPORT.md FOUR-254, FOUR-258–260, outbox.jsonl line 121  
**Priority:** highest

**FOUR-264 | Total variation stability**  
**Status:** Unconditional  
**Summary & key equation(s):** Same hypotheses, Δ total variation of symmetrized size law λ from W of FOUR-254. R≤1−4Δ²/(1+4Δ)+o(1). Optimal sequences must approach W and allocate (p+1)/(p²+1)+o(1) to multiples of any prime divisor p.  
**Artifacts:** REPORT.md FOUR-264, REPORT.md FOUR-254, FOUR-258–260, outbox.jsonl line 121  
**Priority:** highest

**FOUR-266 | Partial bias price at every length**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary design as FOUR-258. Independently apply FOUR-254 factors at any subset. R equals product of reciprocal squared shift-average norms L(p,a) over omitted prime powers plus o(1), product a finite lower bound. L tends to ((p²+√p)/(p²+1))² as a grows.  
**Artifacts:** REPORT.md FOUR-266, REPORT.md FOUR-254, FOUR-258–260, outbox.jsonl line 121, REPORT.md FOUR-263, bias_law.py, bias_law.txt, scan.py, outbox.jsonl line 122  
**Priority:** highest

**FOUR-268 | Square-root transition for one lost size**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM prime ring q→∞, equal floor-half binary weights, W conditioned away from zero and ±m, 1≤m≤q/2. Normalized efficiency tends to one for m=o(√q), has positive liminf for m=O(√q), tends to zero for m≫√q meaning m/√q→∞.  
**Artifacts:** REPORT.md FOUR-268, REPORT.md FOUR-254, FOUR-258–260, FOUR-268–272, outbox.jsonl lines 123–124  
**Priority:** highest

**FOUR-269 | Small missing sets**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM all lengths q→∞, same binary design as FOUR-268. Deleting any folded S with Σ m²=o(q) leaves normalized efficiency tending to one, by entrywise inverse control and integrality.  
**Artifacts:** REPORT.md FOUR-269, REPORT.md FOUR-254, FOUR-258–260, FOUR-268–272, outbox.jsonl lines 123–124  
**Priority:** highest

**FOUR-270 | No collapse at fixed multiples**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM all lengths q→∞ under FOUR-268 with m≤C√q for fixed C. Shift divisible by initial inverse indices forces integer first differences to have mean absolute size at most their mean square, giving positive limiting lower bound.  
**Artifacts:** REPORT.md FOUR-270, REPORT.md FOUR-254, FOUR-258–260, FOUR-268–272, outbox.jsonl lines 123–124  
**Priority:** highest

**FOUR-272 | High-size isolation**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM all lengths under FOUR-268 with d=qW({±m}) and m/(√q(1+d)^6)→∞. Truncated inverse and FOUR-271 give equal-weight binary pairs with normalized efficiency tending to zero.  
**Artifacts:** REPORT.md FOUR-272, REPORT.md FOUR-254, FOUR-258–260, FOUR-268–272, outbox.jsonl lines 123–124  
**Priority:** highest

**FOUR-274 | Adjacent sizes with opposite efficiency**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM binary W design deleting zero and one reflected size. For m=L!, h=floor((log L)^.1), q=(m/h)², as L grows normalized worst efficiency tends to one deleting m and zero deleting m+1, both above √q by diverging factors. Resolves universality in FOUR-273.  
**Artifacts:** REPORT.md FOUR-274, REPORT.md FOUR-268–272, FOUR-274–278, cliffs.py, cliffs.txt, scan.py, outbox.jsonl lines 125–126  
**Priority:** highest

**FOUR-277 | Binary obstruction at high density**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-268 composite setting. If D→∞, m=o(q), m²/q=o(D^(1/3)), and every squarefree k≤D^(1/3) divides m with qW(m/k)≥D, then R→1 by Parseval on cell spectra. Classification between here and FOUR-272 remains open.  
**Artifacts:** REPORT.md FOUR-277, REPORT.md FOUR-268–272, FOUR-274–278, cliffs.py, cliffs.txt, scan.py, outbox.jsonl lines 125–126  
**Priority:** highest

**FOUR-279 | All erasure patterns on one ring**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM equal floor-half weight binary experiment. As width n grows there exist lengths q with all 2ⁿ masks in disjoint n-size windows near n√q. W conditioned off zero and any displayed deletions has normalized efficiency tending uniformly to one if all deleted sites are marked, zero otherwise.  
**Artifacts:** REPORT.md FOUR-279, REPORT.md FOUR-272, FOUR-275–277, FOUR-279–284, mask_law.py, mask_law.txt, all_masks.py, all_masks.txt, scan.py, outbox.jsonl lines 127–128  
**Priority:** highest

**FOUR-281 | Simultaneous protection**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-280 and FOUR-279, a fixed efficiency loss deleting only marked sites forces maximal erased amplitude z≥c q/(n2ⁿ) and n⁴2ⁿ z=O(n²q), impossible uniformly.  
**Artifacts:** REPORT.md FOUR-281, REPORT.md FOUR-272, FOUR-275–277, FOUR-279–284, mask_law.py, mask_law.txt, all_masks.py, all_masks.txt, scan.py, outbox.jsonl lines 127–128  
**Priority:** highest

**FOUR-285 | Complete prefix transition**  
**Status:** Unconditional  
**Summary & key equation(s):** Equal floor-half binary records and W conditioned on remaining nonzero sizes after erasing 1..r, any length q→∞ with a surviving size. R tends to one if r=o(√q), has positive liminf if r=O(√q), tends to zero if r/√q→∞.  
**Artifacts:** REPORT.md FOUR-285, REPORT.md FOUR-254, FOUR-256, FOUR-263, FOUR-269–272, FOUR-285–288, outbox.jsonl lines 129–130  
**Priority:** highest

**FOUR-287 | Positive critical-window bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-285 even for arbitrary subsets of 1..r, if r≤C√q for fixed C≥1 then liminf R≥c/C⁴ with absolute c>0. Use integer translation differences against low-frequency energy.  
**Artifacts:** REPORT.md FOUR-287, REPORT.md FOUR-254, FOUR-256, FOUR-263, FOUR-269–272, FOUR-285–288, outbox.jsonl lines 129–130  
**Priority:** highest

**FOUR-289 | Redistribution cannot rescue a long lost prefix**  
**Status:** Unconditional  
**Summary & key equation(s):** Any size law on folded sizes above r, q→∞, binary equal floor-half records. For X=min(r,q^.55)≥√q normalized efficiency ≤O(q/X²)+o(1), hence vanishes if r/√q diverges.  
**Artifacts:** REPORT.md FOUR-289, REPORT.md FOUR-258, FOUR-260, FOUR-271–272, FOUR-285–292, outbox.jsonl line 131  
**Priority:** highest

**FOUR-290 | Constrained menu rounding**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM probability. Given b≥1 finite probability menus and d≥1 linear tests bounded by one per alternative, jointly round to one choice each with errors ≤4d and expected fourth error O(b²+d⁴) on every bounded test. Kernel covariance U≤8 diag U.  
**Artifacts:** REPORT.md FOUR-290, REPORT.md FOUR-258, FOUR-260, FOUR-271–272, FOUR-285–292, outbox.jsonl line 131  
**Priority:** highest

**FOUR-293 | Critical quarter-fill law**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM conditioned W deleting sizes through floor(C√q), sufficiently large fixed C. Along q=NL, L=M!, M→∞, N prime in (C²L/40,C²L/20), worst normalized efficiency on binary pairs of weight q/4 has order C⁻⁴ using corrected FOUR-294.  
**Artifacts:** REPORT.md FOUR-293, REPORT.md FOUR-287, FOUR-293–295, outbox.jsonl line 133  
**Priority:** highest

**FOUR-296 | Sharp half-fill critical exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary weight q/2, W conditioned on sizes above floor(C√q). For sufficiently large fixed C along constructed lengths q=NL, N prime of order C²L, three Fibonacci interval pattern in FOUR-299, normalized worst efficiency Θ(C⁻⁴) in the limit bounds. Optimized law still open.  
**Artifacts:** REPORT.md FOUR-296, REPORT.md FOUR-287, FOUR-294–300, fib_correct.py, fib_correct.txt, allscan.py, scan.py, outbox.jsonl lines 134–136  
**Priority:** highest

**FOUR-297 | Odd convolution interval correction**  
**Status:** Unconditional  
**Summary & key equation(s):** Two isolated blocks of consecutive Fibonacci lengths u,v with prescribed row and column responses vanishing at endpoints and summing separately to zero. Rotation d(t)−d(t−v)=H(t) mod u+v gives correction invisible to real cross power.  
**Artifacts:** REPORT.md FOUR-297, REPORT.md FOUR-287, FOUR-294–300, fib_correct.py, fib_correct.txt, allscan.py, scan.py, outbox.jsonl lines 134–136  
**Priority:** highest

**FOUR-299 | Twenty erased tones and fifteen constraints**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-296 with L a multiple of M! near 1000b, a,b consecutive Fibonacci widths, b/M!→∞. Generic separated starts divisible by 20! permit unit erased target supported on first 20 multiples of N satisfying 15 real constraints. Rounding gives O(1/M+L²/N²) efficiency.  
**Artifacts:** REPORT.md FOUR-299, REPORT.md FOUR-287, FOUR-294–300, fib_correct.py, fib_correct.txt, allscan.py, scan.py, outbox.jsonl lines 134–136  
**Priority:** highest

**FOUR-301 | Priority rounding**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM probability. Joint unbiased bit rounding of a finite fractional vector, optional fixed integral sum. For ordered real linear tests with coefficients bounded by one, expected squared error at most 8i simultaneously at every rank i≥1.  
**Artifacts:** REPORT.md FOUR-301, REPORT.md FOUR-290, FOUR-301–304, rank_mix.py, rank_mix.txt, scan.py, outbox.jsonl lines 137–138  
**Priority:** highest

**FOUR-305 | Probability cap needed only at sparse exceptional sizes**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM q primorial through Y, r=floor(C√q) for fixed sufficiently large C. Best R over laws above r capped per residue by (log q)/q only on FOUR-308 exceptional set has upper and lower limiting bounds of order C⁻⁴ as Y grows. Equal half-weight words.  
**Artifacts:** REPORT.md FOUR-305, REPORT.md FOUR-297–302, FOUR-305–311, outbox.jsonl lines 137–141  
**Priority:** highest

**FOUR-312 | Optimized critical exponent four**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM binary equal half weights, q primorial through Y→∞, prefix through floor(C√q) erased. For sufficiently large fixed C, best normalized worst efficiency across all remaining size laws has lower and upper limiting bounds Θ(C⁻⁴). Removes FOUR-305 cap and resolves subsequence exponent of FOUR-289.  
**Artifacts:** REPORT.md FOUR-312, REPORT.md FOUR-287, FOUR-301–302, FOUR-305–317, marker_cancel.py, marker_cancel.txt, allscan.py, scan.py, outbox.jsonl lines 142–144  
**Priority:** highest

**FOUR-313 | Extra erased tones cancel near-zero aliases**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-312 with g,N,T,K of FOUR-306–307, use target on ±gNl/e with factor e⁻² for every e|g. The full truncated inverse has no h=0,k outside terms by divisor cancellation and expected squared forward tail o(q) per frequency.  
**Artifacts:** REPORT.md FOUR-313, REPORT.md FOUR-287, FOUR-301–302, FOUR-305–317, marker_cancel.py, marker_cancel.txt, allscan.py, scan.py, outbox.jsonl lines 142–144  
**Priority:** highest

**FOUR-318 | Rich prime divisor condition**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM equal floor-half binary pairs, r=floor(C√q), C sufficiently large fixed. If q→∞ has 40 disjoint pools of prime divisors in [(log q)^.5,(log q)^.9], each with reciprocal sum bounded below by a common positive constant, optimized efficiency has order C⁻⁴, including odd q and arbitrary exponents.  
**Artifacts:** REPORT.md FOUR-318, REPORT.md FOUR-306, FOUR-309–316, FOUR-318–324, odd_clear.py, odd_clear.txt, allscan.py, scan.py, outbox.jsonl line 145  
**Priority:** highest

**FOUR-325 | Critical exponent on primes and prime powers**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM q→∞ with at least 50 integers coprime to q in [1,T] for fixed T. For r=floor(C√q), C sufficiently large fixed, optimal R over all remaining size laws for equal floor-half binary pairs has order C⁻⁴ with constants depending on T. Includes all prime powers.  
**Artifacts:** REPORT.md FOUR-325, REPORT.md FOUR-287, FOUR-297–298, FOUR-309–310, FOUR-318–332, block_shape.py, block_shape.txt, scan.py, allscan.py, outbox.jsonl lines 147–149  
**Priority:** highest

**FOUR-331 | Single-bit cumulative noise shaping**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary phase gaps with isolated omitted markers, integral total probabilities between 3/8 and 5/8 per free site. Groups of 10..19 with independent cumulative boundary rounding then conditional exact group sums give Fourier error second moment O(q sin²(πj/q)).  
**Artifacts:** REPORT.md FOUR-331, REPORT.md FOUR-287, FOUR-297–298, FOUR-309–310, FOUR-318–332, block_shape.py, block_shape.txt, scan.py, allscan.py, outbox.jsonl lines 147–149  
**Priority:** highest

**FOUR-334 | Arbitrarily slow acquisition of prime divisors**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM lengths eventually divisible by every fixed prime. A single repeat prime tending to infinity chosen from reciprocal mass ≥1 below log q suffices with two repeated pairs of markers, one single-occurrence pair and optional singleton.  
**Artifacts:** REPORT.md FOUR-334, REPORT.md FOUR-312–337, fib_correct.py, fib_correct.txt, marker_cancel.py, marker_cancel.txt, odd_clear.py, odd_clear.txt, block_shape.py, block_shape.txt, outbox.jsonl lines 150–151  
**Priority:** highest

**FOUR-338 | A half-billion-cell scan pulse**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition, equal quarter-weight binary pair q=536866816. Deleting first 393213 folded sizes retains 0.00000794414415 of W-weighted squared separation, normalized conditioned ratio 0.0000144912561. At 8 cells 10010000 vs 01100000 separates only at size three.  
**Artifacts:** REPORT.md FOUR-338, REPORT.md FOUR-338–342, compressed.py, compressed.txt, pulse_writer.py, pulse_writer.txt, pulse_exact.txt, allscan.py, decode17.py, robust.py, scan.py, outbox.jsonl lines 152–153  
**Priority:** highest

**FOUR-339 | Exact repeated-sum compression**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM systematic scan differences q=NL with X+Y periodic of period L. For one-period jump cross array D and d=gcd(m,N), E_q(m)=d² E_L(m/d)/N, H=NΣD². No coprimality needed.  
**Artifacts:** REPORT.md FOUR-339, REPORT.md FOUR-338–342, compressed.py, compressed.txt, pulse_writer.py, pulse_writer.txt, pulse_exact.txt, allscan.py, decode17.py, robust.py, scan.py, outbox.jsonl lines 152–153  
**Priority:** highest

**FOUR-340 | Odd-profile writer**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM 4|L, sum pattern active first half, symmetric active difference counts of sum zero. Rational reflected E_L supported on odd sizes except one can all be written after scaling via b₀=D₀/2 and b_i=b_{i−1}+D_i. Pulse construction matched locally at 14 lengths 8..60. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-340, REPORT.md FOUR-338–342, compressed.py, compressed.txt, pulse_writer.py, pulse_writer.txt, pulse_exact.txt, allscan.py, decode17.py, robust.py, scan.py, outbox.jsonl lines 152–153  
**Priority:** highest

**FOUR-343 | Exact least repeats**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM repeated active half, L divisible by four, equal binary weights. For nonzero rational reflected odd-size shape vanishing at one, least N is primitive inverse count infinity norm. Pulse scale invariant for equal gcd with L. All L=8..60 step four checked, expanded jumps matched for NL<3000 locally. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-343, primitive_counts.py, primitive_counts.txt, compressed.py, compressed.txt, allscan.py, scan.py, outbox.jsonl lines 154–155  
**Priority:** highest

**FOUR-344 | Primitive quarter pulse**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM repeated active half, L divisible by four, equal binary weights. L=4a with odd a>1, quarter pulse, r=rad(a), G=∏_{p|r}(p²−1). Scale aG/(8r), D at even 2i equals (−1)^i ∏(p−[p|i]), odd zero.  
**Artifacts:** REPORT.md FOUR-344, primitive_counts.py, primitive_counts.txt, compressed.py, compressed.txt, allscan.py, scan.py, outbox.jsonl lines 154–155, quarter_index.py, quarter_index.txt, quarter_index_initial.py, quarter_index_initial.txt  
**Priority:** highest

**FOUR-349 | Unbounded normalized pulse cost**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, odd squarefree radical r, uniform residue i, Y_r=(−1)^i W_r(i)/(r g_r), g_r=∏_{p|r}(1−1/p²). Conditional mean given i mod s for s|r is Y_s. All primes 3 mod 4 align at (s−1)/2 for their product s. Thus N/r→∞ along odd primorials.  
**Artifacts:** REPORT.md FOUR-349, REPORT.md FOUR-344–346, quarter_index.py, quarter_index.txt, outbox.jsonl lines 156–157  
**Priority:** highest

**FOUR-352 | Atomless staircase law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, odd squarefree radical r, uniform residue i, Y_r=(−1)^i W_r(i)/(r g_r), g_r=∏_{p|r}(1−1/p²). In the odd primorial limit every nonzero finite linear combination of distinct translates of Y or separately of the neighbor product has no atoms. All thresholds are continuity points.  
**Artifacts:** REPORT.md FOUR-352, REPORT.md FOUR-344–346, quarter_index.py, quarter_index.txt, outbox.jsonl lines 156–157  
**Priority:** highest

**FOUR-353 | Smooth staircase limit**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, uniform compatible residues over odd primorials r, demodulated Y_r=(−1)^i W_r(i)/(r g_r), g_r=∏_{p|r}(1−1/p²). Limit Y has a smooth density with all derivatives bounded by Fourier inversion.  
**Artifacts:** REPORT.md FOUR-353, REPORT.md FOUR-349–359, staircase_check.py, staircase_check.txt, quarter_index.py, outbox.jsonl lines 158–160  
**Priority:** highest

**FOUR-356 | Rapid characteristic decay**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, uniform compatible residues over odd primorials r, demodulated Y_r=(−1)^i W_r(i)/(r g_r), g_r=∏_{p|r}(1−1/p²). Block primes t^(3/2)..2t^(3/2) give characteristic function O_B(t^(−B)) for every fixed B once included, by Taylor expansion of interactions and conditional damping.  
**Artifacts:** REPORT.md FOUR-356, REPORT.md FOUR-349–359, staircase_check.py, staircase_check.txt, quarter_index.py, outbox.jsonl lines 158–160  
**Priority:** highest

**FOUR-357 | Smooth or singular filter test**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, uniform compatible residues over odd primorials r, demodulated Y_r=(−1)^i W_r(i)/(r g_r), g_r=∏_{p|r}(1−1/p²). For every fixed nonzero finite real filter C of successive Y values the limit has smooth density iff C(−1)≠0, otherwise singular continuous. On W_r/r sampled over 2r the test uses C(1).  
**Artifacts:** REPORT.md FOUR-357, REPORT.md FOUR-349–359, staircase_check.py, staircase_check.txt, quarter_index.py, outbox.jsonl lines 158–160  
**Priority:** highest

**FOUR-358 | Zero-dimensional neighbor law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, uniform compatible residues over odd primorials r, demodulated Y_r=(−1)^i W_r(i)/(r g_r), g_r=∏_{p|r}(1−1/p²). Any fixed finite vector of translated limiting neighbor sums has a full-measure set of Hausdorff dimension zero by dyadic hit covers. Nonzero linear forms on distinct translates are atomless.  
**Artifacts:** REPORT.md FOUR-358, REPORT.md FOUR-349–359, staircase_check.py, staircase_check.txt, quarter_index.py, outbox.jsonl lines 158–160  
**Priority:** highest

**FOUR-360 | Smooth even after revealing hits**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, limiting demodulated staircase Y of uniform compatible odd primorial residues. Given every prime hit label at any fixed finite set of offsets, conditional law has smooth density almost surely with finite expected sup norms of every derivative.  
**Artifacts:** REPORT.md FOUR-360, REPORT.md FOUR-350–361, staircase_check.py, staircase_check.txt, quarter_index.py, outbox.jsonl line 161  
**Priority:** highest

**FOUR-361 | Exactly one smooth direction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, limiting demodulated staircase Y of uniform compatible odd primorial residues. Every nonempty finite window has full-measure Hausdorff dimension one, with smooth conditional densities on alternating lines given intervening hit labels.  
**Artifacts:** REPORT.md FOUR-361, REPORT.md FOUR-350–361, staircase_check.py, staircase_check.txt, quarter_index.py, outbox.jsonl line 161  
**Priority:** highest

**FOUR-362 | Infinite hits from one exact product**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, limiting Y under independent uniform odd prime residues. F=∏_{p|i}(1−1/p) determines its complete odd prime hit set almost surely by sparse rational approximation. Each fixed label eventually stabilizes, no stopping certificate.  
**Artifacts:** REPORT.md FOUR-362, REPORT.md FOUR-351, FOUR-358, FOUR-360–367, outbox.jsonl lines 162–164, window_predict.py, window_predict.txt, quarter_index.py  
**Priority:** highest

**FOUR-364 | Optimal prediction halves variance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, limiting Y under independent uniform odd prime residues. With n consecutive exact forward sums, n log n times conditional variance tends to π²/16 in L¹. Using only residues through n gives twice this leading mean square error.  
**Artifacts:** REPORT.md FOUR-364, REPORT.md FOUR-351, FOUR-358, FOUR-360–367, outbox.jsonl lines 162–164, window_predict.py, window_predict.txt, quarter_index.py  
**Priority:** highest

**FOUR-365 | Conditional normal limit**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, limiting Y under independent uniform odd prime residues. Given n exact forward sums, centered prediction error scaled by √(n log n) converges conditionally in law in probability to N(0,π²/16). Single-prime conditional means through n³ attain optimal leading MSE with decoded labels.  
**Artifacts:** REPORT.md FOUR-365, REPORT.md FOUR-351, FOUR-358, FOUR-360–367, outbox.jsonl lines 162–164, window_predict.py, window_predict.txt, quarter_index.py  
**Priority:** highest

**FOUR-368 | Direct position reader**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM GaussianInt.pow_mod composition. Supplied distinct sorted odd primes with maximum P, exact finite Y_r forward sums at n≥P−1. Descending denominator tests and incremental CRT recover position without expanding r.  
**Artifacts:** REPORT.md FOUR-368, REPORT.md FOUR-366–370, hit_reader.py, hit_reader.txt, quarter_index.py, outbox.jsonl line 165  
**Priority:** highest

**FOUR-371 | Robust ascending reader**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM GaussianInt.pow_mod composition, normalized neighbor sums for known odd squarefree period, supplied primes through maximum P, bounded adversarial absolute errors ε. Divide out smaller hits and minimize class mean. For each p with h=floor(n/p)≥1 require 2ε(A_p+B_p/h)<1/p−Σ_{q>p}(1/q²+1/(hq)), A_p and B_p as in REPORT.md FOUR-371.  
**Artifacts:** REPORT.md FOUR-371, REPORT.md FOUR-371–373, hit_noise.py, hit_noise.txt, hit_reader.py, quarter_index.py, outbox.jsonl line 166  
**Priority:** highest

**FOUR-372 | Logarithmic precision**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM GaussianInt.pow_mod composition, normalized neighbor sums for known odd squarefree period, supplied primes through maximum P, bounded adversarial absolute errors ε. For fixed C>1/(2e) and n=ceil(CP²/log P), ε=c(C)/P works for large P. Below this C the sufficient gap fails on odd primorials. Any n fails at ε≥1/(2P).  
**Artifacts:** REPORT.md FOUR-372, REPORT.md FOUR-371–373, hit_noise.py, hit_noise.txt, hit_reader.py, quarter_index.py, outbox.jsonl line 166  
**Priority:** highest

**FOUR-374 | Nearly linear typical window**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, uniform position on supplied odd squarefree period of largest prime P→∞. For fixed C>2, length ceil(C P log P/log log P) gives a fraction 1−o(1) of positions guaranteed against all normalized errors ≤c(C)/P by threshold testing.  
**Artifacts:** REPORT.md FOUR-374, REPORT.md FOUR-371–374, outbox.jsonl line 167  
**Priority:** highest

**FOUR-377 | Sharp leading threshold for this reader**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, uniform odd primorial position through P, n=ceil(C P log P/log log P). For 0<C<2 every fixed c/P radius with c>0 fails certification with probability tending to one. For C>2 some fixed c>0 succeeds asymptotically by FOUR-374–375.  
**Artifacts:** REPORT.md FOUR-377, REPORT.md FOUR-374–378, certify.py, certify.txt, hit_reader.py, quarter_index.py, outbox.jsonl line 168  
**Priority:** highest

**FOUR-379 | Two parallel passes**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform position on known odd squarefree period with largest prime P, n=ceil(C P log P/log log P), normalized adversarial errors ≤c/P. For fixed C>1 some fixed c>0 permits recovery on fraction 1−o(1) by ascending through P/3 then two parallel singleton passes with SAM CRT composition.  
**Artifacts:** REPORT.md FOUR-379, REPORT.md FOUR-374–386, certify.py, certify.txt, joint_hits.py, joint_hits.txt, hit_reader.py, quarter_index.py, outbox.jsonl lines 169–171  
**Priority:** highest

**FOUR-381 | Any-reader lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform position on known odd squarefree period with largest prime P, n=ceil(C P log P/log log P), normalized adversarial errors ≤c/P. Full odd primorial. For fixed 0<C<1 and c>0 even optimal robust success fraction is exponentially small in P by encoding counts after revealing lower primes.  
**Artifacts:** REPORT.md FOUR-381, REPORT.md FOUR-374–386, certify.py, certify.txt, joint_hits.py, joint_hits.txt, hit_reader.py, quarter_index.py, outbox.jsonl lines 169–171  
**Priority:** highest

**FOUR-387 | Sharp second observation term**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, uniform odd primorial through P, normalized absolute errors c/P with 0<c<1/2 where ρ=Pr(F>2c) has finite derivative. B=log log P, D=log B, n=ceil(P log P (1−λD/B)/(ρB)), λ fixed. Robust success fraction tends to one by singleton closure for λ<1 and zero for every reader for λ>1. Applies Lebesgue-almost everywhere in c, including leading equality λ=0.  
**Artifacts:** REPORT.md FOUR-387, REPORT.md FOUR-382–391, outbox.jsonl lines 172–174, hit_closure.py, hit_closure.txt  
**Priority:** highest

**FOUR-391 | Matching second-order obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, uniform odd primorial through P, normalized absolute errors c/P with 0<c<1/2 where ρ=Pr(F>2c) has finite derivative. B=log log P, D=log B, n=ceil(P log P (1−λD/B)/(ρB)), λ fixed. Reveal primes up to (1−1/B)P. For λ>1 log transcript cost outside o(1) fraction at most S(1+(1−λ)D/B+o(D/B)), remaining state entropy S~P/B.  
**Artifacts:** REPORT.md FOUR-391, REPORT.md FOUR-382–391, outbox.jsonl lines 172–174, hit_closure.py, hit_closure.txt  
**Priority:** highest

**FOUR-392 | Smooth conditional clock correction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, real r>2, J_r=Σ_{q≥2,(q,m)=1}((m mod q)−q/2)/q^r on uniform profinite m conditional on almost every valuation profile, P=|t|^(1/(r−1)). Symmetric smooth compact density with Fourier modulus ≤exp(−c_r P/log P) for large |t|.  
**Artifacts:** REPORT.md FOUR-392, REPORT.md FOUR-392–396, outbox.jsonl lines 175–179  
**Priority:** highest

**FOUR-395 | Unattained Gevrey infimum**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, real r>2, J_r=Σ_{q≥2,(q,m)=1}((m mod q)−q/2)/q^r on uniform profinite m conditional on almost every valuation profile, P=|t|^(1/(r−1)). Density belongs to every Gevrey order above r−1 but not r−1. For any profile endpoint mass ≥exp(−O(X)) within O_r(X^(2−r)/log X).  
**Artifacts:** REPORT.md FOUR-395, REPORT.md FOUR-392–396, outbox.jsonl lines 175–179  
**Priority:** highest

**FOUR-396 | Optimal Fourier logarithmic power**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, real r>2, J_r=Σ_{q≥2,(q,m)=1}((m mod q)−q/2)/q^r on uniform profinite m conditional on almost every valuation profile, P=|t|^(1/(r−1)). No bound exp(−cP/log^a P) with c>0,a<1. With W=loglog X/log X every profile has endpoint mass ≥exp(−O_r(XW)) within O_r(X^(2−r)W).  
**Artifacts:** REPORT.md FOUR-396, REPORT.md FOUR-392–396, outbox.jsonl lines 175–179  
**Priority:** highest

**FOUR-397 | Negative covariance criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of centered unit-residue sawtooths C_q,C_l for q,l≥2 and uniform joint period, gcd g. Negative possible iff g does not divide 24. Conditional projection multiplies I−P_{p inverse} for distinct extra primes not dividing g.  
**Artifacts:** REPORT.md FOUR-397, REPORT.md FOUR-397–403, sign_cov.py, sign_cov.txt, outbox.jsonl lines 180–186  
**Priority:** highest

**FOUR-404 | Eventual two-prime classification**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of coprime-restricted centered residues under uniform joint period, gcd g, exactly two distinct additional primes outside g. For all sufficiently large g, negative possible iff 9|g and ω(g) odd.  
**Artifacts:** REPORT.md FOUR-404, REPORT.md FOUR-397–408, direction_cov.py, direction_cov.txt, sign_cov.py, sign_cov.txt, outbox.jsonl lines 187–188  
**Priority:** highest

**FOUR-409 | Universal three-prime construction**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of unit-restricted centered residues under uniform joint period, gcd g≥3, k distinct extra primes outside g, V=unit sawtooth squared norm. If g does not divide 24 choose u²≠1, inverse labels u,u,−u⁻¹ give covariance −‖P_u²f−f‖²/2. Minimum k=2 or 3 with natural densities 1/18,17/18.  
**Artifacts:** REPORT.md FOUR-409, REPORT.md FOUR-397–412, extremal_cov.py, extremal_cov.txt, sign_cov.py, sign_cov.txt, outbox.jsonl lines 189–191  
**Priority:** highest

**FOUR-410 | All-order phase bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of unit-restricted centered residues under uniform joint period, gcd g≥3, k distinct extra primes outside g, V=unit sawtooth squared norm. For k≥2 covariance/V≥−2^k cos(π/(k+1))^(k+1). Equality only for common transposed label, k=3 at u²=−1 or k=2,5 at six signed pairs of FOUR-411.  
**Artifacts:** REPORT.md FOUR-410, REPORT.md FOUR-397–412, extremal_cov.py, extremal_cov.txt, sign_cov.py, sign_cov.txt, outbox.jsonl lines 189–191  
**Priority:** highest

**FOUR-411 | Six cubic pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of unit-restricted centered residues under uniform joint period, gcd g≥3, k distinct extra primes outside g, V=unit sawtooth squared norm. f+P_v f+P_v² f=0 iff (g,v)=(14,9),(14,11),(42,25),(42,37),(78,55),(78,61), by primitive odd characters and Dirichlet nonvanishing.  
**Artifacts:** REPORT.md FOUR-411, REPORT.md FOUR-397–412, extremal_cov.py, extremal_cov.txt, sign_cov.py, sign_cov.txt, outbox.jsonl lines 189–191  
**Priority:** highest

**FOUR-413 | Finite hull for all lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** Unit sawtooth covariance normalized by 2^k V on fixed gcd g≥3, k freely assigned extra prime factors, v negative transposed label, B_v=(I+P_v)/2. Breadth-first convex closure yields all minima, constant by length 3Σ_{v≠1}ord(v)³. Uses padding by v=1.  
**Artifacts:** REPORT.md FOUR-413, REPORT.md FOUR-413–418, orbit_cov.py, orbit_cov.txt, outbox.jsonl lines 192–194  
**Priority:** highest

**FOUR-416 | Universal saturation**  
**Status:** Unconditional  
**Summary & key equation(s):** Unit sawtooth covariance normalized by 2^k V on fixed gcd g≥3, k freely assigned extra prime factors, v negative transposed label, B_v=(I+P_v)/2. An absolute K independent of g suffices to attain every subsequent normalized minimum. Large scores force concentrated random subset products by FOUR-405.  
**Artifacts:** REPORT.md FOUR-416, REPORT.md FOUR-413–418, orbit_cov.py, orbit_cov.txt, outbox.jsonl lines 192–194  
**Priority:** highest

**FOUR-422 | Universal bound at least 51**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform joint-period unit sawtooth covariance normalized by 2^k V at gcd g, v negative transposed unit label. SAM generated exact targets, independent C++20 downward integer bounds prove at g=53 length 51 repeats of 3 beat all shorter products. At g=37 length 35 repeats of 2 do likewise.  
**Artifacts:** REPORT.md FOUR-422, REPORT.md FOUR-413–423, orbit_fast.py, orbit_fast.txt, orbit_cov.py, orbit_cov.txt, outbox.jsonl line 195, pure_cov.py, pure_cov.txt, cov_targets.py, cov_targets.txt, cov_bound.cpp, cov_bound, cov_bound.txt, mixed_cov.py, mixed_cov.txt, outbox.jsonl line 196  
**Priority:** highest

**FOUR-424 | Four-way phase from three marks**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM sampling_error and GaussianInt on q=17 binary Y={0,1,3}, Z={0,1,7}. With d=17(E_Y−E_Z)/4 and sizes modulo 17, −d(3m)+i d(m) is multiplicative, χ(3)=−i.  
**Artifacts:** REPORT.md FOUR-424, REPORT.md FOUR-424–429, multilevel.py, multilevel.txt, binary_phase.py, binary_phase.txt, pulse_phase.py, pulse_phase.txt, phase_pairs.py, phase_pairs.txt, three_phase.py, three_phase.txt, tri_shared.cpp, tri_shared, tri_shared.txt, tri17.cpp, tri17, tri17.txt, outbox.jsonl lines 197–200  
**Priority:** highest

**FOUR-425 | Integer scanner from binary calls**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition for integer cells with r+1 levels and adjacent gaps w_j, nested upper masks A_j. E=(Σw)Σw_j E(A_j)−Σ_{i<j}w_iw_j E(A_i−A_j), r(r+1)/2 calls.  
**Artifacts:** REPORT.md FOUR-425, REPORT.md FOUR-424–429, multilevel.py, multilevel.txt, binary_phase.py, binary_phase.txt, pulse_phase.py, pulse_phase.txt, phase_pairs.py, phase_pairs.txt, three_phase.py, three_phase.txt, tri_shared.cpp, tri_shared, tri_shared.txt, tri17.cpp, tri17, tri17.txt, outbox.jsonl lines 197–200  
**Priority:** highest

**FOUR-426 | Exact five-free integer gap**  
**Status:** Unconditional  
**Summary & key equation(s):** Both FOUR-225 lattice patterns attained by integer ring pairs on every five-free multiple of 17 via block replication. Shared X on 17 needs one doubled cell total, minimal there. Binary general first pattern open.  
**Artifacts:** REPORT.md FOUR-426, REPORT.md FOUR-424–429, multilevel.py, multilevel.txt, binary_phase.py, binary_phase.txt, pulse_phase.py, pulse_phase.txt, phase_pairs.py, phase_pairs.txt, three_phase.py, three_phase.txt, tri_shared.cpp, tri_shared, tri_shared.txt, tri17.cpp, tri17, tri17.txt, outbox.jsonl lines 197–200  
**Priority:** highest

**FOUR-435 | Eight marks give six phases**  
**Status:** Unconditional  
**Summary & key equation(s):** Two binary rings, count MSE difference a nonzero real multiple of nonzero imaginary Dirichlet character mod q, common smaller weight w after complementation. Order six requires w≥8, only q=63 at eight. SAM sampling_error returns d=63(E_X−E_Y)/20, trits (d(10m)−d(m),d(m)). All 3969 products and 63 turns matched locally. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-435, REPORT.md FOUR-430–439, more_phase.py, more_phase.jsonl, hex_phase.py, scan.py, level_cases.py, level_cases.txt, level_pairs.cpp, level_pairs, level_pairs.txt, phase_verify.py, quartic.py, quartic.txt, hex_phase.txt, level_check.py, level_check.txt, six_phase.py, six_phase.txt, outbox.jsonl lines 204–205  
**Priority:** highest

**FOUR-436 | Complete atlas through eight**  
**Status:** Unconditional  
**Summary & key equation(s):** Two binary rings, count MSE difference a nonzero real multiple of nonzero imaginary Dirichlet character mod q, common smaller weight w after complementation. For w≤8 exactly 17 order, shortest period and length triples are feasible with weights listed in REPORT.md FOUR-436 and level_check.txt. Minimum weights 2,3,8 for orders 3,4,6 respectively.  
**Artifacts:** REPORT.md FOUR-436, REPORT.md FOUR-430–439, more_phase.py, more_phase.jsonl, hex_phase.py, scan.py, level_cases.py, level_cases.txt, level_pairs.cpp, level_pairs, level_pairs.txt, phase_verify.py, quartic.py, quartic.txt, hex_phase.txt, level_check.py, level_check.txt, six_phase.py, six_phase.txt, outbox.jsonl lines 204–205  
**Priority:** highest

**FOUR-440 | One-size multiplication table**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM binary scan difference F a nonzero real linear projection of order h>2 Dirichlet character modulo q. q=21 sites {0,10,18,19,20} vs {0,13}. 21F/2 takes seven centered values and multiplies modulo seven. All 441 products passed locally. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-440, REPORT.md FOUR-440–444, seven_levels.py, seven_levels.txt, rotated.py, rotated.jsonl, rotated_match.py, rotated_match.txt, hex_phase.py, scan.py, outbox.jsonl line 206  
**Priority:** highest

**FOUR-441 | Seven-level precision and weight**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM binary scan difference F a nonzero real linear projection of order h>2 Dirichlet character modulo q. For h=6 with each weight ≤8 after complementation and all seven levels distinct, maximal minimum spacing 2/21. Difference-only error radius per MSE strictly 1/42 at q=21. Minimum larger weight three attained at 13.  
**Artifacts:** REPORT.md FOUR-441, REPORT.md FOUR-440–444, seven_levels.py, seven_levels.txt, rotated.py, rotated.jsonl, rotated_match.py, rotated_match.txt, hex_phase.py, scan.py, outbox.jsonl line 206  
**Priority:** highest

**FOUR-447 | Energy forces short period**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q-cell rings with scan difference δT for δ nonzero and T surjective onto −3..3 multiplicative modulo seven. Integral inserted jump profile and Euclidean inverse norm ≤30 imply p≤6300δ²≤393.75.  
**Artifacts:** REPORT.md FOUR-447, REPORT.md FOUR-440, FOUR-445–449, seven_levels.py, seven_levels.txt, seven_bound.py, seven_bound.txt, seven_exclude.py, seven_exclude.txt, hex_phase.py, scan.py, outbox.jsonl lines 207–208  
**Priority:** highest

**FOUR-449 | First and fifth harmonic exclusions**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q-cell rings with scan difference δT for δ nonzero and T surjective onto −3..3 multiplicative modulo seven. SAM 50-trit cosine bounds give P(1)>5 on the 157 candidate and P(5)<−9 on doubled 21 for positive δ, contradicting binary bounds on every lift.  
**Artifacts:** REPORT.md FOUR-449, REPORT.md FOUR-440, FOUR-445–449, seven_levels.py, seven_levels.txt, seven_bound.py, seven_bound.txt, seven_exclude.py, seven_exclude.txt, hex_phase.py, scan.py, outbox.jsonl lines 207–208  
**Priority:** highest

**FOUR-453 | Exact multiplication table fiber**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary length 21k, X fills empty [0,3k) in Y, positive scan difference FOUR-440. Exactly 4^k aligned assignments for k≥1. Choose one per mirrored pair of two k-length blocks by the interval-sum identity.  
**Artifacts:** REPORT.md FOUR-453, REPORT.md FOUR-440, FOUR-453–457, seven_levels.py, table_code.py, table_code.txt, allscan.py, scan.py, outbox.jsonl lines 209–214  
**Priority:** highest

**FOUR-456 | One trit per extracted lag**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary length 21k, X fills empty [0,3k) in Y, positive scan difference FOUR-440. First k terms of each signed band modulo three suffice via F(V)=∏ V(z^(3^j)), F(V)²=1/V at V(0)=1. O(k) aggregate argument lengths. Raw scaled scan matrix itself has rank one modulo three.  
**Artifacts:** REPORT.md FOUR-456, REPORT.md FOUR-440, FOUR-453–457, seven_levels.py, table_code.py, table_code.txt, allscan.py, scan.py, outbox.jsonl lines 209–214, trit_code.py, trit_code.txt  
**Priority:** highest

**FOUR-02 | Integer inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under FOUR-01, half-lag matrix −(2−[2d=q])r(q−r), r=md mod q, is invertible for every q.  
**Artifacts:** REPORT.md FOUR-02, scan.py, scan.txt  
**Priority:** high

**FOUR-03 | Exhaustive and live recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition for binary records q=2…12 matched 8188 direct sums. FOUR_SCAN recovered (−4,1,0,0) for 11001010. No control_outcome returned for local comparisons.  
**Artifacts:** REPORT.md FOUR-03, scan.py, scan.txt, FOUR_SCAN.json, FOUR_SCAN.submitted.json, admission.txt, solve.json (FOUR_SCAN), mapping.txt, samcalc_v3_1.py, sam_gaussian_kernel.py, test_v31.py, tests.txt  
**Priority:** high

**FOUR-09 | Plain rounding fails and midpoint is ambiguous**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local observation at ±399/10000 over FOUR-08 trials, 1184 full-vector independent rounding failures. Strict decoder returned None for (1/5,1/5) at q=5.  
**Artifacts:** REPORT.md FOUR-08, robust.py, robust.txt, scan.py  
**Priority:** high

**FOUR-11 | Equal-weight gap search**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, binary circular rings q=4…18 with equal weights. Minimum across these q is 2/13. Sharp all-period value open. First q=4 witness omitted by strict initializer, corrected to q⁵. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-11, weight.py, weight.txt, scan.py  
**Priority:** high

**FOUR-13 | Known-weight decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM for integer circular records with exact E(1) and other MSE errors strictly below √(8+√2)/60. At most four one-step edits with two exact constraints. 7020 signed trials at ±0.0511 matched. Local placeholder conversion fault corrected, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-13, known.py, known.txt, robust.py, scan.py  
**Priority:** high

**FOUR-16 | Marker trials and open sharp radius**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM under FOUR-14. All 1016 local alternating ±0.0511 tests at n=2…8 recovered. Smallest profile gap across these n was 4/27. Sharp all-length tolerance open. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-16, reference.py, reference.txt, known.py, robust.py, scan.py  
**Priority:** high

**FOUR-18 | Exceptional layouts and failed shorter designs**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under FOUR-17. Exhaustive filtered census q=3n−2,3n−1 at n=2…9. Only n=3 succeeds with 2 and 10 site sets respectively. No control_outcome returned, local collision check.  
**Artifacts:** REPORT.md FOUR-18, layouts.py, layouts.txt, scan.py  
**Priority:** high

**FOUR-22 | Direct enumeration and initial raw upper bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For q≥4 unrestricted capacity at most max(M(q),floor((q+7)/4)) by overlap. Improved by FOUR-23. Direct maxima q=4…30 matched recursion. No control_outcome returned for local checks.  
**Artifacts:** REPORT.md FOUR-22, capacity.py, capacity.txt, layouts.py, scan.py  
**Priority:** high

**FOUR-24 | Raw capacity check and full decoding**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition. Search for gain over M(q) at q=4…40 using symmetry and correlation. All 3152 payloads on selected optimal layouts q=8…30 recovered via exact forward and inverse arithmetic. No control_outcome returned for local checks.  
**Artifacts:** REPORT.md FOUR-24, raw.py, raw.txt, flexible.py, flexible.txt, capacity.py, layouts.py, robust.py, scan.py, samcalc_v3_1.py  
**Priority:** high

**FOUR-27 | Exact composite exception**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under the interleaved layout of FOUR-25, n≥3. Half-length four succeeds, all composite n≥6 collide by a periodic class plus reflected pattern. No control_outcome returned. Local checks include 113 collisions through n=60.  
**Artifacts:** REPORT.md FOUR-27, composite.py, composite.txt, prime.py, robust.py, scan.py, outbox.jsonl line 17  
**Priority:** high

**FOUR-28 | Two-marker census**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. At q=5…32 finite two-marker optima from exhaustive symmetry-reduced search, including seven writable cells at q=18. General optimum open. Local pruning comparisons returned no control_outcome.  
**Artifacts:** REPORT.md FOUR-28, two.py, two.txt  
**Priority:** high

**FOUR-32 | Layer trials and insufficient pins**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition. 124 recoveries n=9,27,81. n=9 with X1 alone fails, extra zero at 2,3,6 or 8 works. No control_outcome returned for local checks. Cost table only through 3^14.  
**Artifacts:** REPORT.md FOUR-32, ladder.py, ladder.txt, pins.py, pins.txt, two.py, prime.py, robust.py, scan.py  
**Priority:** high

**FOUR-34 | Matching scale and mixed checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM in FOUR-33 layout. At least max(1,floor(D/2)) zeros needed. All payloads on constructed layouts n=3…18 checked. Larger counts through n=2310 are constructions only. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-34, universal.py, universal.txt, mixed.py, pins.py, two.py  
**Priority:** high

**FOUR-36 | Two-prime lower-budget controls**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under FOUR-35. Proposed placements and all smaller budgets checked at n=6,10,14,15. Other examples through n=77 are construction counts. No control_outcome returned for local checks.  
**Artifacts:** REPORT.md FOUR-36, mixed.py, mixed.txt, pins.py, two.py  
**Priority:** high

**FOUR-39 | General inversion trials**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-38 recovered 63 payloads over 21 selected half-lengths n=3…105. Unit scale sometimes required fallback to nm. Local checks only, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-39, spectrum.py, spectrum.txt, universal.py, ladder.py, prime.py, scan.py, robust.py, mixed.py, pins.py, two.py  
**Priority:** high

**FOUR-49 | Sharp one-quarter branch bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-46 starting with 2^b anchor-compatible records, k additional binary site inspections leave at least 2^max(0,b−2k) records on any nonempty branch. Both 1/4 and 3/4 attained at k=1.  
**Artifacts:** REPORT.md FOUR-49, witness.py, witness.txt, links.py  
**Priority:** high

**FOUR-52 | Dyadic collision decision**  
**Status:** Unconditional  
**Summary & key equation(s):** For any FOUR-50 pin set, assigning each dyadic frequency order to one of two vanishing arrays and merging permitted child sums decides injectivity. Restricted n=16,m=16 candidate loop found no improvement. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-52, dyad.py, dyad.txt  
**Priority:** high

**FOUR-53 | Collision-test validation**  
**Status:** Unconditional  
**Summary & key equation(s):** Local direct mismatch checks agree with tree collision decisions through optimal pin budgets n=4,8,16. Eight optimal placements at sixteen out of 364 four-pin trials. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-53, dyadcheck.py, dyadcheck.txt, dyad.py, pins.py, two.py  
**Priority:** high

**FOUR-55 | Odd-prime layer decoding**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition under FOUR-54. All 21 trials at n=25,49,125 decoded, including 112 independent bits at n=125. Local comparisons only, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-55, odd.py, odd.txt, ladder.py, prime.py, robust.py, scan.py, samcalc_v3_1.py  
**Priority:** high

**FOUR-59 | Five-class sign demonstrations**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition under FOUR-57. Initial small-prime search replaced by exact layer sign choices. All 322 final trials decoded, including both n=27 layouts. No control_outcome returned for local checks.  
**Artifacts:** REPORT.md FOUR-59, fifth.py, fifth.txt, fifthlift.txt, strip.py, odd.py, ladder.py, prime.py, scan.py, robust.py, samcalc_v3_1.py  
**Priority:** high

**FOUR-61 | Sharp symmetry-only rate**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-60, k≥3 fixed markers give limiting writable fraction 1−1/k against these symmetries. With variable k, Θ(√q) prescribed sites suffice and are necessary. Local q=10000 example leaves 9699 writable cells.  
**Artifacts:** REPORT.md FOUR-61, ruler.py, ruler.txt, dense.py, scan.py  
**Priority:** high

**FOUR-63 | Three-marker finite half ceiling**  
**Status:** Unconditional  
**Summary & key equation(s):** All q=7…42 layouts with exactly three fixed ones, other prescribed cells zero, fail above q/2 free binary sites. General lengths open. Independent local enumeration, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-63, three.cpp, verified3.txt, outbox.jsonl line 35  
**Priority:** high

**FOUR-64 | First surviving layout and its prime-length collision**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-63 first symmetry survivor q=31 with 16 free cells. Two seven-one records agree on every MSE. Local comparison, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-64, three_trace.cpp, trace.txt, small31.py, small31.txt, two.py, dense.py, scan.py, verified3.txt, outbox.jsonl line 35  
**Priority:** high

**FOUR-73 | On-demand examples through 256 cells**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc plus python-flint. Twelve actual round trips with u=2,H=4 at m=16,32,48,64. Three m=64 ranks supported 101 or 102 sign slots each. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-73, demand.py, demand.txt, channel.py, scan.py, outbox.jsonl line 39  
**Priority:** high

**FOUR-74 | Address crowding and finite guarantee**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local m=16 tag 30518 weight 9 retains 1,2,4,8,10 of ten masks at H=0…4. All 56 ranks at u=2,H=4 have ≥20 sign slots. 112 endpoint sign trials matched.  
**Artifacts:** REPORT.md FOUR-74, address.py, address.txt, demand.py, channel.py, scan.py, outbox.jsonl line 39  
**Priority:** high

**FOUR-75 | Single-message readout**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc plus python-flint with matching public fields and valid input. 12345678 and 10**43+116 recovered on 64 and 256 cells. Local 33-sign-slot request at m=16 explicitly rejected. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-75, reader.py, reader.txt, demand.py, channel.py, scan.py, samcalc_v3_1.py  
**Priority:** high

**FOUR-79 | Exact modulo-eight checks**  
**Status:** Unconditional  
**Summary & key equation(s):** All 34 odd endpoint masks at m=4,8 matched direct enumeration. For m=32 T=3617319723 mean list 2147485729/1073741824 by affine counting. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-79, mod8.py, mod8.txt, channel.py, outbox.jsonl line 43  
**Priority:** high

**FOUR-80 | Rank-based avoidance of ambiguous signs**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-76, prefix completion counts minus affine-event union bounds give an injective code where positive. m=32 mask 3617319723 carries 4398042249216 sum indices. Twelve local round trips passed. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-80, skip.py, skip.txt, mod8.py, channel.py, scan.py, samcalc_v3_1.py  
**Priority:** high

**FOUR-83 | Symmetric projection lemma**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary cyclic ring of even length n=2m, unit z. In an even kernel flip group with both gcd labels fixed, its difference span E lies up to codimension three in each paired shift space vS₀ and (z+v)S₀.  
**Artifacts:** REPORT.md FOUR-83, mixedrank.py, mixedrank2.txt, outbox.jsonl line 44  
**Priority:** high

**FOUR-85 | Entropy of unit masks**  
**Status:** Unconditional  
**Summary & key equation(s):** For m→∞ and β=√2−1, support confined to first m of 2m sites, 2^(mH₂(β)−o(m)) masks of weight (1−β)m+o(m) have unit complement and reciprocal gcd degree o(m). Inclusion-exclusion uses a contiguous free interval.  
**Artifacts:** REPORT.md FOUR-69,71,85, outbox.jsonl line 44  
**Priority:** high

**FOUR-86 | Mixed-length rank controls**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local enumeration of odd endpoint masks with unit complement at m=5,6,7,9,10,11,12 found consistent size-bound failures at 9 and 12. Rank minus e reached −4 at 11. Initial early-stop test omitted consistency, completed test checked augmented ranks.  
**Artifacts:** REPORT.md FOUR-86, mixedrank_v1.py, mixedrank.txt, mixedrank.py, mixedrank2.txt, mod8.py, channel.py  
**Priority:** high

**FOUR-88 | Integer refinement**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-87 for N>0, a=floor(P/N), capacity ceil(((2a+1)N−P)/(a(a+1))) preserves branching and dominates Cauchy by integer multiplicity.  
**Artifacts:** REPORT.md FOUR-88, discrete.py, discrete.txt, skip.py, mod8.py, channel.py, scan.py  
**Priority:** high

**FOUR-89 | Sum-track routing examples**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM with binary elimination. Fixed masks in REPORT table, Cauchy m=4,8,9,12,16,32 and integer first five. Three addresses each recovered from MSE. All addresses tested on residues through m=9 and 8 respectively. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-89, branch.py, branch.txt, discrete.py, discrete.txt, skip.py, mod8.py, channel.py, scan.py  
**Priority:** high

**FOUR-90 | Anchored orientation**  
**Status:** Unconditional  
**Summary & key equation(s):** For every nonempty sum support, setting its first sign positive selects one orientation per global sign pair, preserving mod 4 rank. FOUR-88 applies for either weight parity.  
**Artifacts:** REPORT.md FOUR-90, anchored.py, fullroute.py, fullroute.txt, skip.py, mod8.py, channel.py, scan.py, outbox.jsonl line 46  
**Priority:** high

**FOUR-92 | Exact difference routing**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q=4m, m=4,8,16 endpoint masks in first m cells, one representative per exact difference vector with maximum FOUR-90 capacity. Address counts 132,443156,8587823837270. All 72 sampled SAM round trips matched. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-92, exacttrack.py, exacttrack.txt, fullroute.py, anchored.py, wider.py, mod8.py, skip.py, channel.py, scan.py  
**Priority:** high

**FOUR-95 | Label coefficient constraint and saturation**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q=4m with m a power of two ≥2, k=min(m,multiplicity at x+1). At most 2^max(0,m−k−2) parity labels per k by missing linear coefficient of unit norm in y=x+1/x. At m=w=16 all permitted even-weight labels attained. No control_outcome returned for local rank and coefficient checks.  
**Artifacts:** REPORT.md FOUR-95, ceiling.py, ceiling.txt, ring.cpp, ring.txt, outbox.jsonl line 49  
**Priority:** high

**FOUR-97 | Middle-lag parity identity**  
**Status:** Unconditional  
**Summary & key equation(s):** Nonempty cyclic sign support z of length 2m. Mod 8 middle row equals sum of lag 1 through m−1 mod 4 sign rows plus (|z|+1)z over the binary field. It is redundant at odd weight and adds one dimension at even weight iff some kernel vector has odd weight.  
**Artifacts:** REPORT.md FOUR-97, compare.py, compare.txt, middle.cpp, middle.txt, ring.txt, unrestricted.py, mod8.py  
**Priority:** high

**FOUR-101 | Folded parity replay**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-100 seeded streams, folded parity at j equals XOR of labels at j and 16−j for 1≤j≤7. Sizes-only table 249256 bytes. All 64 retained outputs byte-identical. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-101, pack.py, expanded.txt, ring.txt, sizes.xz, replay.cpp, replay, compact.py, compact.txt, combined.py, combined.txt, unrestricted.py, mod8.py, channel.py, scan.py  
**Priority:** high

**FOUR-102 | Threshold selection**  
**Status:** Unconditional  
**Summary & key equation(s):** For FOUR-100 sizes uniform b-bit downward quantization reaches 47 bits at b=3 and misses at b=2. Shared threshold per weight maximizing T times count of minima ≥T attains 47 with one admission bit per label. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-102, thresholds.py, thresholds.txt, sizes.xz, tiny_pack.py, flags.xz, outbox.jsonl line 52  
**Priority:** high

**FOUR-105 | Direct label generation**  
**Status:** Unconditional  
**Summary & key equation(s):** At q=64 small mask weight 9–16 with complementary rank 15, solve binary linear equations on 16-bit lifts and enumerate solutions modulo folded dihedral symmetry and half swaps. Preserves both affine unions, using D as small track at weight 16.  
**Artifacts:** REPORT.md FOUR-105, lift.cpp, lift, lift.txt, lift_stats.py, lift_stats.txt  
**Priority:** high

**FOUR-107 | Folded labels and multiplier symmetry**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q=64. Each 7-bit fold admits 256 parity completions before weight restrictions. Multipliers preserve shared union sizes. Folded orbit minima at weights 9–16 yield 144626950340608 addresses. Local checks for multipliers 3 and 5 passed, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-107, rule.py, rule.txt, folded.py, folded.txt, lift.txt, lift.cpp, outbox.jsonl line 54  
**Priority:** high

**FOUR-110 | Odd half-length rank correction**  
**Status:** Unconditional  
**Summary & key equation(s):** At full rank m−1, odd m and even w, e=A−B−w+m equals s when the even-site indicator on the even-population side lies in its row projection, else zero. Sign s is positive for T, negative for Z. Mask 5 at m=3 violates uncorrected equality, as does rank-deficient m=4. All nonempty proper masks m=2–9 checked and rank histograms sampled at m=16,32,64. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-110, balance.py, balance.txt, paritylaw.py, paritylaw.txt, mod8.py, outbox.jsonl line 56  
**Priority:** high

**FOUR-111 | Self-dual lift criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** Length 2m, power-of-two m≥4, folded mask f of weight s and multiplicity one at x+1. In balanced lifts, independent double and empty columns in the folded self-dual code guarantee both sign ranks ≥m−s/2. Such partitions exist and independence is necessary for full rank.  
**Artifacts:** REPORT.md FOUR-111, double.py, double.txt, balance.py, mod8.py, outbox.jsonl line 57  
**Priority:** high

**FOUR-112 | Two labels despite exponential full rank count**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-111 at f=3 split each remaining reflection pair. Exactly 2^(m/2+1) full-rank masks divide evenly between two parity labels. Exhaustive m=4,8,16 and individual examples through m=128. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-112, double.py, double.txt, balance.py, mod8.py, outbox.jsonl line 57  
**Priority:** high

**FOUR-114 | Minimum number of successful orientations**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-113 with both column sets independent, a nonzero Boolean determinant gives at least 2^(s/2+1) successful orientations by the multilinear degree bound. Equality attained at m=8,s=4.  
**Artifacts:** REPORT.md FOUR-114, pairing.py, pairing.txt, double.py, balance.py, mod8.py  
**Priority:** high

**FOUR-115 | Failed independent partitions**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local affine enumeration on 500 draws per m=16,32 and s=4,6,8,10 with independence filtering. At m=16,f=25096,D=32979 all orientations have rank 14. All five retained failed witnesses have a common left or right null vector.  
**Artifacts:** REPORT.md FOUR-115, orient.py, orient.txt, obstruct.py, obstruct.txt, pairing.py, double.py, balance.py, mod8.py, outbox.jsonl line 58  
**Priority:** high

**FOUR-118 | Classification of singular binary affine planes**  
**Status:** Unconditional  
**Summary & key equation(s):** Every nonempty affine family of singular binary two-by-two matrices without common left or right kernel is equivalent under independent basis changes to two coordinate projectors with at most one freely varying off-diagonal bit.  
**Artifacts:** REPORT.md FOUR-118, uncommon.py, uncommon.txt, vanish.py, vanish.txt, outbox.jsonl line 59  
**Priority:** high

**FOUR-119 | Boolean reduction and higher dimensional failures**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-113 independence, five witnesses in dimensions 2–4 have formal determinant term counts 8,8,36,52,24 but zero Boolean reductions. No witness among 20000 m=64,s=8 draws. No control_outcome returned. Minimum-degree surviving multilinear term supplies a successful orientation whenever one exists.  
**Artifacts:** REPORT.md FOUR-119, uncommon.py, uncommon.txt, vanish.py, vanish.txt, pairing.py, double.py, balance.py, mod8.py  
**Priority:** high

**FOUR-121 | Self-regenerating mask reader**  
**Status:** Unconditional  
**Summary & key equation(s):** At q=4m successful balanced full-rank labels carry 2^(2m−2) messages each. All 8192 m=16 labels succeeded in ≤123 trials, 32 cases per m=32,64,128 in ≤190. All 20 complete sampled SAMcalc round trips at m=8,16,32,64 matched. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-121, fastlabel.py, fastlabel.txt, every.py, every.txt, wideword.py, wideword.txt, target.py, balance.py, mod8.py, channel.py, scan.py, outbox.jsonl line 60  
**Priority:** high

**FOUR-122 | Three-quarter rate question**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** For power-of-two m, existence of balanced full-rank representatives for 2^(m−o(m)) leading-degree-one labels would give asymptotic 3/4 along q=4m. Existence and expected sampling cost remain open.  
**Artifacts:** REPORT.md FOUR-122, fastlabel.py, fastlabel.txt, every.py, every.txt, outbox.jsonl line 60  
**Priority:** high

**FOUR-124 | Bounded signed subgroup sums**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, finite fields. For fixed B≥1 and sufficiently large multiplicative subgroup H of size t generating a field of size Q≤t^B, all elements are signed sums of ≤C(B) members by ratio-set growth.  
**Artifacts:** REPORT.md FOUR-124, outbox.jsonl lines 61–62  
**Priority:** high

**FOUR-125 | Binary residue estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-124, independent fair bits on H give probability at most Q^−1+exp(−t/(8C(B)²)) per residue by additive characters. Further independent terms permitted.  
**Artifacts:** REPORT.md FOUR-125, outbox.jsonl lines 61–62  
**Priority:** high

**FOUR-129 | Exact binary profile census**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q=3–20 all words via complement and mismatch keys. q=20 has 11959 profiles, max list 320, output entropy ≈13.453532 bits. Nonmonotone bits per cell. Local SAMcalc comparison all complement representatives through 9 and five per larger q, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-129, census.py, census.txt, scan.py  
**Priority:** high

**FOUR-131 | No-adjacent-ones profile entropy**  
**Status:** Unconditional  
**Summary & key equation(s):** Start zero, fair after zero, forced zero after one. Input and profile rate 2/3 bits per cell. At q=12, 377 words give 55 profiles and certified entropy ≈3.4398151562913095 nats. FOUR_CHAIN completed, no control_outcome returned. Display parsing failed due to footer and truncation, complete return retained.  
**Artifacts:** REPORT.md FOUR-131, constrained.py, constrained.txt, scan.py, FOUR_CHAIN.json, FOUR_CHAIN.submitted.json, chain.submit, chain.show, chain.truncated, FOUR_CHAIN return chain.return.json  
**Priority:** high

**FOUR-132 | Geometric interval estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** Field of size Q generated by g, order u, q^δ≤N≤u for fixed δ>0, ln Q≤δ²(ln q)²/1000. For sufficiently large q any nontrivial additive character has sum of squared distances in turns on first N powers ≥√N.  
**Artifacts:** REPORT.md FOUR-132, outbox.jsonl line 65  
**Priority:** high

**FOUR-134 | One-zero geometry change**  
**Status:** Unconditional  
**Summary & key equation(s):** Alternating free then zero on q=2k−1 or 2k gives aperiodic or cyclic free overlaps respectively given weight. All fair examples q=11–22 tested. At k=11 profile counts 559 versus 126. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-134, periodic.py, periodic.txt, scan.py  
**Priority:** high

**FOUR-135 | Worst-case list with odd alternating support**  
**Status:** Unconditional  
**Summary & key equation(s):** For k≥2, q=2k−1 with free even sites, the full support has exactly three words in its profile. Every profile has log list O(k/log k) by binary polynomial divisors, hence the entropy loss bound holds for every law on this support.  
**Artifacts:** REPORT.md FOUR-135, periodic.py, periodic.txt, scan.py  
**Priority:** high

**FOUR-137 | Header budgets and failures**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local complete histograms with variable column counts 4,5,6,4 at q=24,36,48,72 give maximum lists 32,12,8,4 versus slots 2,4,8,8. First two fail, last two suffice. All 24 selected SAMcalc checks matched.  
**Artifacts:** REPORT.md FOUR-137, ordinal.py, ordinal.txt, scan.py  
**Priority:** high

**FOUR-139 | Quadratic completion of one track**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary length 2n and known weight, specified even track X invertible in rational cyclic ring. W=YX* solves W²−MW+z^(−1)U(R−U)=0 with U=XX*. At most 2^τ(n) completions. Odd X weight suffices at power-of-two n.  
**Artifacts:** REPORT.md FOUR-38,139, splitword.py, splitword.txt, spectrum.py, universal.py, ladder.py, scan.py, outbox.jsonl line 67  
**Priority:** high

**FOUR-141 | Integrated candidate selection**  
**Status:** Unconditional  
**Summary & key equation(s):** Fixed even tracks, all odd words n=2,4,8 and eight each at 16,32. At q=32 k=4, b=8 pattern (7,0,e,u,3,v,3,3) with e,u,v weight two, 212 profiles and 216 messages. 1058 of 1272 guesses had no completion. All 216 transmitted words recovered. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-141, splitword.py, splitword.txt, halflist.py, halflist.txt, hybrid.py, hybrid.txt, spectrum.py, universal.py, ladder.py, scan.py, outbox.jsonl line 67  
**Priority:** high

**FOUR-143 | Simultaneous short lists**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-140 construction, any fixed payload. Over uniform strip bits the maximum log list of all folded words with prescribed column sums has expectation O(q log log q/log q) since all counted orders lie in the same divisor set.  
**Artifacts:** REPORT.md FOUR-138,140,143, outbox.jsonl lines 68–69  
**Priority:** high

**FOUR-145 | Unfolding census**  
**Status:** Unconditional  
**Summary & key equation(s):** All odd-total length 2n words on 0…K at (n,K)=(2,1),(4,1),(8,1),(4,2),(4,4) matched direct grouping. All 216 FOUR-141 blank messages matched after two stages and layout filtering. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-145, unfold.py, unfold.txt, stair.py, stair.txt, scan.py  
**Priority:** high

**FOUR-146 | Squared thinning bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary self-orthogonal code dimension d shortened to independent coordinates kept with probability at most p has expected dimension ≤p²d by two disjoint information sets. On N coordinates upper tail at t is ≤exp(−2t²/N).  
**Artifacts:** REPORT.md FOUR-146, outbox.jsonl line 70  
**Priority:** high

**FOUR-151 | Adaptive information-set quotas**  
**Status:** Unconditional  
**Summary & key equation(s):** Any binary self-orthogonal dimension d code on P. Five enumerative cells split sites in proportions 2/3 and 1/3 up to rounding, retaining dimensions ≤4d/9+O(1), d/9+O(1) on the sides. 100 local subset checks per n=16,64,256. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-151, quota.py, quota.txt, pairing.py, double.py, balance.py, mod8.py, outbox.jsonl line 72  
**Priority:** high

**FOUR-153 | Two-threshold rank potential**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary self-dual dimension d, two complementary information sets. Shared independent thresholds per side give coordinatewise concave 1-Lipschitz expected shortened dimension, equal to a²d+ab|H|+b²dim(C supported on H) at probabilities a+b on H and a elsewhere. Local three-matrix checks passed, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-153, potential.py, potential.txt, pairing.py, double.py, balance.py, mod8.py, outbox.jsonl line 73  
**Priority:** high

**FOUR-154 | Enumerative chunk control**  
**Status:** Unconditional  
**Summary & key equation(s):** Independent fair fixed power-of-two alphabet, bounded number of supermartingale costs with bounded increments. For sufficiently large L, chunk selection loses one bit per L symbols and each cost rises by at most L^(3/4).  
**Artifacts:** REPORT.md FOUR-154–155, outbox.jsonl line 74  
**Priority:** high

**FOUR-156 | Three-stage 128-cell demonstration**  
**Status:** Unconditional  
**Summary & key equation(s):** At q=128,k=16,b=8, one header bit and two strip columns, conditional potential selection on four payload columns. 16 sampled 44-bit messages matched, all first-strip singleton cases. No control_outcome returned. Setup indentation error corrected in potential.py.  
**Artifacts:** REPORT.md FOUR-156, stage.py, stage.txt, potential.py, pairing.py, double.py, balance.py, mod8.py, unfold.py, scan.py  
**Priority:** high

**FOUR-157 | Half-turn candidate control**  
**Status:** Unconditional  
**Summary & key equation(s):** For singleton FOUR-156 lists admit the half-turn as a second candidate. One seeded example per three-bit setting of two strip choices and orientation matched via SAMcalc. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-157, stageshift.py, stageshift.txt, stage.py, potential.py, pairing.py, double.py, balance.py, mod8.py, unfold.py, scan.py  
**Priority:** high

**FOUR-158 | Injectivity inherited through doubling**  
**Status:** Unconditional  
**Summary & key equation(s):** Even base b with prescribed parity and variable columns on which paired shifts have full column rank. Every lift at length b·2^a retains injectivity on these columns. FOUR-156 setting zero has nullities 1,1,2 at 8,16,32 over 256 choices, so this test is inconclusive there. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-158, stagebounds.py, stagebounds.txt, stage.py, potential.py, pairing.py, double.py, balance.py, mod8.py, inherit.py, paritycols.py, outbox.jsonl line 75  
**Priority:** high

**FOUR-159 | Direct parity-column reader**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q=bk with even b≥4 and k power of two ≥2. Single marker and even-weight columns 1 through b/2−1, rest zero. Recover (k−1)(b/2−1) bits by base autocorrelation lifting and unique unfolding, polynomial time.  
**Artifacts:** REPORT.md FOUR-159, paritycols.py, paritycols.txt, unfold.py, scan.py, balance.py, outbox.jsonl line 75  
**Priority:** high

**FOUR-161 | Scalar trace at half width**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary paired equations on b even, k=2r dyadic rows, column parities e₀, variables at b/2 and one per nonfixed reflection pair. Nullity is the truncated u-order of a single trace λ in u²S for u=y+y⁻¹ and S=F₂[u]/u^r.  
**Artifacts:** REPORT.md FOUR-161, index_more.py (index formatting only), critical.py, critical.txt, stagebounds.py, balance.py, outbox.jsonl line 76  
**Priority:** high

**FOUR-163 | Two pins remove two dimensions**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary paired equations on b even, k=2r dyadic rows, column parities e₀, variables at b/2 and one per nonfixed reflection pair. Fixing rows 0,2 of the half column reduces d by two at k≥4. At k=2 row zero removes one.  
**Artifacts:** REPORT.md FOUR-163, critical.py, critical.txt, stagebounds.py, balance.py, outbox.jsonl line 76  
**Priority:** high

**FOUR-165 | Half-width polynomial placement**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition and binary elimination for even b≥2, dyadic k≥8. Marker, even columns below b/2 and grouped half column with toggle give bk/2−O(log² k) bits at fixed b. Ten recoveries per six settings matched locally, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-165, critical.py, critical.txt, stagebounds.py, balance.py, outbox.jsonl line 76; pinned.py, pinned.txt, paritycols.py, unfold.py, scan.py  
**Priority:** high

**FOUR-167 | Odd tracks leave two completions**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary dyadic n≥4, X known, both track weights odd, exact overlaps. Integer sign alignment at lowest order forces W=YX* up to shifted reflection. First higher disagreement yields a half-integer change.  
**Artifacts:** REPORT.md FOUR-167, oddpair.py, oddpair.txt, unfold.py, scan.py, outbox.jsonl lines 77–79  
**Priority:** high

**FOUR-171 | Quadratic kernel at any weight**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary dyadic n≥4, known odd X, arbitrary Y. Nullity min(s+1,n/2) for s=order of M at one. Local exhaustive W at n=4,8,16 and 500 each at 32,64,128 agreed. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-171, rootlaw.py, rootlaw.txt, unfold.py, outbox.jsonl line 80  
**Priority:** high

**FOUR-172 | Small mean dimension, exponential mean list**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-171 with uniform Y. Mean dimension 4(1−2^(−n/4)), mean binary list 3·2^(n/4)−2 before exact checks.  
**Artifacts:** REPORT.md FOUR-172, rootlaw.py, rootlaw.txt, unfold.py, outbox.jsonl line 80  
**Priority:** high

**FOUR-173 | Extra even-weight addresses**  
**Status:** Unconditional  
**Summary & key equation(s):** Single marker, dyadic half-length n≥8. Three population checks give s=3, and exact pair sums kill every nonzero periodic correction. Combined size 3·2^(n−3). All 396 SAM trials matched locally, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-173, rootlaw.py, rootlaw.txt, unfold.py, outbox.jsonl line 80, extra.py, extra.txt, oddpair.py, scan.py  
**Priority:** high

**FOUR-181 | Asymmetric track reader**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-179 tests with dyadic n=32,64,128. Dynamic suffix counts and at most 256 binary candidates. All 60 local trials recovered, no control_outcome returned. Accepted fractions 0.303109,0.828697,0.882138.  
**Artifacts:** REPORT.md FOUR-181, asymmetric.py, asymmetric.txt, oddpair.py, unfold.py, scan.py, outbox.jsonl line 84  
**Priority:** high

**FOUR-184 | Weight-independent decoding**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-182 assumptions. Weight choice shifts overlaps by an even constant, invisible in both systems. All 180 four-row tests including 19 heavy matched locally. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-184, half.py, half.txt, quarter.py, quarter_full.txt, asymmetric.py, oddpair.py, unfold.py, scan.py, outbox.jsonl lines 85–87, quarter_light.py, quarter.txt  
**Priority:** high

**FOUR-186 | Surplus rank converts to addresses**  
**Status:** Unconditional  
**Summary & key equation(s):** Support sign code at 8n cells, n dyadic ≥4. Fold f=(1,Y), odd weight w on Y, t=n−w. Extract even basis of shortened F and leftover rank r. Per chosen folded norm at least 2^(4n−2+r)(5/4)^(t−r) addresses using that Y.  
**Artifacts:** REPORT.md FOUR-186, surplus.py, surplus.txt, pairing.py, double.py, outbox.jsonl line 88  
**Priority:** high

**FOUR-189 | Short relation entropy bound**  
**Status:** Unconditional  
**Summary & key equation(s):** In FOUR-188 a short nonzero even U in one aligned n/8 interval excluding its start and a completing V of weight ≤w/2+O(1) leave ≤2^(e/2+c+2) possible Y, e=ν(U+U*), c=min(νU,νV). Uses D(UY+V)=(U+U*)(V²+z⁻¹U²).  
**Artifacts:** REPORT.md FOUR-189, REPORT.md FOUR-188–189, surplus.py, surplus.txt, outbox.jsonl lines 89–92  
**Priority:** high

**FOUR-191 | Certified sign count above .651**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-186 and FOUR-188 with p=23/50 give asymptotic address rate >0.651. GEN5 exact log expressions and 192-bit evaluations have positive lower endpoints for the two margins. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-191, REPORT.md FOUR-188–189, surplus.py, surplus.txt, outbox.jsonl lines 89–92, surplus_gap.py, FOUR_GAP (FOUR_GAP.json, FOUR_GAP.submitted.json, FOUR_GAP.return.json), FOUR_RATE (FOUR_RATE.json, FOUR_RATE.submitted.json, FOUR_RATE.return.json), FOUR_GAP_BOUND (FOUR_GAP_BOUND.json, FOUR_GAP_BOUND.submitted.json, FOUR_GAP_BOUND.return.json), FOUR_RATE_BOUND (FOUR_RATE_BOUND.json, FOUR_RATE_BOUND.submitted.json, FOUR_RATE_BOUND.return.json)  
**Priority:** high

**FOUR-195 | Mixed radix implementation**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-186 per-mask encoder and decoder with supplied surplus. Ten seeded Y per (n,w)=(8,3),(16,7),(32,15), two endpoints and one seeded address each. All ninety SAM checks matched locally. No control_outcome returned. This test excludes outer compression.  
**Artifacts:** REPORT.md FOUR-195, REPORT.md FOUR-186, FOUR-188–189, FOUR-193–195, aggregate.py, aggregate.txt, surplus.py, double.py, pairing.py, channel.py, unfold.py, scan.py, outbox.jsonl line 93  
**Priority:** high

**FOUR-196 | Constructing exceptional masks**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-186 with Y=1+P for d-periodic P containing zero, d proper divisor, k ones per period, 0<w<n. Then r≤2k−1. At n=4096,d=128,k=58 observed r=115, below threshold 203.  
**Artifacts:** REPORT.md FOUR-196, escape.py, escape.txt, periodic_escape.py, periodic_escape.txt, aggregate.py, surplus.py, pairing.py, double.py, outbox.jsonl line 94  
**Priority:** high

**FOUR-197 | Outer compressor executed**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-196 at n=4096,w=1855 used 2037/3924 available bits. Round trip and four smaller periodic cases matched locally. No control_outcome returned. This test excludes the physical scan.  
**Artifacts:** REPORT.md FOUR-197, escape.py, escape.txt, periodic_escape.py, periodic_escape.txt, aggregate.py, surplus.py, pairing.py, double.py  
**Priority:** high

**FOUR-203 | Fold bound failure and repair**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Initial q bound passed three seeded words each dyadic 2…1024 and expanded block. Repeated 10000000 at q=512 gave −32 for −64 locally. q² bound repairs all intermediate folds. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-203, dyadinverse.py, scan.py, dyadtest.py, dyadtest.txt, outbox.jsonl lines 95–96, dyad_initial.py, dyad_initial.txt, dyadblock.py, dyad_control.txt  
**Priority:** high

**FOUR-211 | Near-boundary all-length stress**  
**Status:** Unconditional  
**Summary & key equation(s):** All 14040 sign/word trials at q=2…9 and eight larger seeded binary cases through 1155 recovered at ±0.039999999. Local midpoint rejected, observed maximum two candidates. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-211, allscan.py, allscan.txt, scan.py, outbox.jsonl line 97, allnoise.py, allnoise.txt, robust.py, outbox.jsonl lines 98–99  
**Priority:** high

**FOUR-213 | Fixed-row exact weights**  
**Status:** Unconditional  
**Summary & key equation(s):** Fourier inversion order one has positive full weights averaging 12. At order two absolute full weights average 16 before omission of zero. For dyadic q≥4 half-turn row norm 16−8/q.  
**Artifacts:** REPORT.md FOUR-213, REPORT.md FOUR-212–215, rowbounds.py, rowbounds.txt, rowfloat.py, rowfloat.txt, norms.py, norms.txt, outbox.jsonl lines 100–101  
**Priority:** high

**FOUR-214 | Grouped Möbius cross terms**  
**Status:** Unconditional  
**Summary & key equation(s):** For lag order L≥3 the normalized inverse kernel W satisfies 2 mean(W²)≤Σ max(0,T_h)/h³ over squarefree h. Only coprime a≡±b mod L contribute. Analytic bound ≤9317/7200 at L≥20.  
**Artifacts:** REPORT.md FOUR-214, REPORT.md FOUR-212–215, rowbounds.py, rowbounds.txt, rowfloat.py, rowfloat.txt, norms.py, norms.txt, outbox.jsonl lines 100–101  
**Priority:** high

**FOUR-215 | Small-order rational certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc Möbius sieve. Exploratory 500-by-50 cuts replaced by signed upper rounding at b≤2048,h≤80 with tails. All L=3…19 below 128(7/22)^4, largest upper bound <1.309910 at L=5. Local assertions passed, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-215, REPORT.md FOUR-212–215, rowbounds.py, rowbounds.txt, rowfloat.py, rowfloat.txt, norms.py, norms.txt, outbox.jsonl lines 100–101  
**Priority:** high

**FOUR-216 | Nearest binary rival wins incorrectly**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** q=25, ten versus five initial ones. Noise ±.0399 gives a rival closer by .1496 in squared jump distance. Local positive half-lag contrast norms for multiples of five through sixty were 26 at 25 and 50 else 25. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-216, contrast.py, contrast.txt, contrast_single.py, contrast_single.txt, scan.py, outbox.jsonl line 101  
**Priority:** high

**FOUR-218 | Unequal order contrast**  
**Status:** Unconditional  
**Summary & key equation(s):** Nonfixed distinct d,e with unequal additive orders of d±e. Mean absolute cosine difference ≤8/(3π) by conditional rearrangement and centered integration. Hence inverse contrast <26.  
**Artifacts:** REPORT.md FOUR-218, REPORT.md FOUR-217–220, sumround.py, sumround.txt, robust.py, scan.py, contrast.py, contrast.txt, sinebound.py, sinebound.txt, sinefloat.py, sinefloat.txt, outbox.jsonl lines 102–103  
**Priority:** high

**FOUR-219 | Three harmonics suffice**  
**Status:** Unconditional  
**Summary & key equation(s):** Equal order N of d±e for nonfixed distinct lags. Fourier edge gaps monotone in N give A≤.866598 for N≥11. Exploratory floats through 99, 60-trit SAMcalc endpoint checks at 5,7,8,9,10,11. Local assertions matched, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-219, REPORT.md FOUR-217–220, sumround.py, sumround.txt, robust.py, scan.py, contrast.py, contrast.txt, sinebound.py, sinebound.txt, sinefloat.py, sinefloat.txt, outbox.jsonl lines 102–103  
**Priority:** high

**FOUR-222 | Prime-two contrast estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** For nonfixed distinct d,e with orders of d±e at least 12 and neither lag twice the other up to sign, push₂ filtering gives contrast <24.96. Unequal orders outside ratio two also satisfy this via centered integrals.  
**Artifacts:** REPORT.md FOUR-222, REPORT.md FOUR-218–224, narrow.py, narrow.txt, narrowcert.py, narrowcert.txt, sinebound.py, sinebound.txt, outbox.jsonl line 104  
**Priority:** high

**FOUR-226 | Fourth moment sparsity**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-225 gap ≤2/17, E=sum B² satisfies E(E+1)≤(60/17)²E. Only E=8 survives. Smallest nonzero fold coprime to 30.  
**Artifacts:** REPORT.md FOUR-226 and correction FOUR-246, REPORT.md FOUR-225–230, shortscan.py, shortscan.txt, relations.py, relations.txt, lowrelations.py, lowrelations.txt, minors.py, minors.txt, torsion.py, torsion.txt, short17.py, short17.txt, lift17.py, lift17.txt, outbox.jsonl lines 105–107, REPORT.md FOUR-246 correction  
**Priority:** high

**FOUR-227 | Short relation reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** Primitive four-lag contrasts coprime to 30. Saturated-at-modulus ranks 1,2,3 have minimum fourth moments 144,120,96. All 64 low rank-three spans have line sixth moment 1340 forcing n≤66. Rank four forces n≤50.  
**Artifacts:** REPORT.md FOUR-227, REPORT.md FOUR-225–230, shortscan.py, shortscan.txt, relations.py, relations.txt, lowrelations.py, lowrelations.txt, minors.py, minors.txt, torsion.py, torsion.txt, short17.py, short17.txt, lift17.py, lift17.txt, outbox.jsonl lines 105–107  
**Priority:** high

**FOUR-228 | Torsion quotient check**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-227 remaining third minor factors 7,11,13 require integer-line times prime-cycle quotient or rational case. Distinct-site torsion cases have fourth moment ≥128. Local enumeration matched, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-228, REPORT.md FOUR-225–230, shortscan.py, shortscan.txt, relations.py, relations.txt, lowrelations.py, lowrelations.txt, minors.py, minors.txt, torsion.py, torsion.txt, short17.py, short17.txt, lift17.py, lift17.txt, outbox.jsonl lines 105–107  
**Priority:** high

**FOUR-229 | Survivors and lifts**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-225 finite enumeration through 66 coprime to 30 gives only two at 17. Four compatible relations with determinant 34 and saturated proper subsets leave only primitive lift checks 34 and 51, both empty. Local checks, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-229, REPORT.md FOUR-225–230, shortscan.py, shortscan.txt, relations.py, relations.txt, lowrelations.py, lowrelations.txt, minors.py, minors.txt, torsion.py, torsion.txt, short17.py, short17.txt, lift17.py, lift17.txt, outbox.jsonl lines 105–107  
**Priority:** high

**FOUR-230 | Binary weight obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-225 at q=17k would require weight difference d and sum s after complementing to ≤half satisfying d(17k−s)=34k². Impossible k=1, both local binary censuses empty, no control_outcome returned. Diagnostic weights through k=80 in 2k≤d≤5k.  
**Artifacts:** REPORT.md FOUR-230, REPORT.md FOUR-225–230, shortscan.py, shortscan.txt, relations.py, relations.txt, lowrelations.py, lowrelations.txt, minors.py, minors.txt, torsion.py, torsion.txt, short17.py, short17.txt, lift17.py, lift17.txt, outbox.jsonl lines 105–107, short17b.py, short17b.txt, weights17.py, weights17.txt, scan.py  
**Priority:** high

**FOUR-233 | First pattern needs heavy weight**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary first equality pattern of FOUR-225, after global complementation to weights ≤17k/2. Heavier weight exceeds 6.4k. Exact integer checks with 48-trit SAMcalc bounds passed locally, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-233, REPORT.md FOUR-230, FOUR-232–236, hull17.py, hull17.txt, orbitcert.py, orbitcert.txt, outbox.jsonl lines 108–109, spectral17.py, spectral17.txt, orbitdual.py, orbitdual.txt  
**Priority:** high

**FOUR-238 | Only 23 heavy targets**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM cosine enclosures with C++ enumeration for 51 cells and first pattern weights 25,8. Relaxed second harmonic phase and nonnegative spectrum leave 206 light sets giving 23 distinct overlap targets.  
**Artifacts:** REPORT.md FOUR-238, orbit3.py, scan.py, orbit3.in, orbit3.cpp, orbit3, orbit3.txt, orbit3.count, outbox.jsonl line 110  
**Priority:** high

**FOUR-239 | No binary equality on 51 cells**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM run enumeration after FOUR-232,233,238. The 23 targets require four or five runs. All 30627950 lists with first run maximal fail locally, no control_outcome returned. Draft shifts changed to unsigned in retained rerun.  
**Artifacts:** REPORT.md FOUR-239, orbit3.py, scan.py, orbit3.in, orbit3.cpp, orbit3, orbit3.txt, orbit3.count, outbox.jsonl line 110, runs51.cpp, runs51, runs51.count, runs51.txt  
**Priority:** high

**FOUR-241 | 205 forward checks suffice**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM combinatorics under FOUR-240. Adaptive relaxation on .001 distance buckets gives 597 candidate bound or 405 enforcing net change. Descending ordering reduces these to 261 and 205.  
**Artifacts:** REPORT.md FOUR-241, decode17.py, decode17.txt, allscan.py, robust.py, scan.py, list17.cpp, list17, list17.txt, ordered17.cpp, ordered17, ordered17.txt, outbox.jsonl line 111  
**Priority:** high

**FOUR-243 | One transform after inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** Five-free binary scan under FOUR-240, absolute errors <1/17. Use ≤204 single-reading duels, one base transform and sparse corrections including final verification. Given prime factors of q a separating size can be found in polynomial time in log q via descent to a minimal nonzero fold.  
**Artifacts:** REPORT.md FOUR-243, duel17.py, duel17.txt, decode17.py, allscan.py, scan.py, robust.py, outbox.jsonl line 112  
**Priority:** high

**FOUR-244 | Constructive moment separation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM harmonic analysis for FOUR-243 sparse differences of ℓ¹ norm ≤24. Locate moment violations by geometric interval sums then test ≤65536 multiples. Odd minimal fold energy 10 uses truncated mean reading >.134. Asymptotic derivation only.  
**Artifacts:** REPORT.md FOUR-244, duel17.py, duel17.txt, decode17.py, allscan.py, scan.py, robust.py, outbox.jsonl line 112, REPORT.md FOUR-225–229  
**Priority:** high

**FOUR-246 | Corrected ratio-three size in FOUR-226**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Initial local assertion failed at order 11, ratio three. Size 1 gives 14/121. Nearest n/3 for n≥11 and t=1 for admissible n=7,8 repair the bound >2/17. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-246, separator.py, separator_test.py, separator_test.txt, scan.py, allscan.py, separator_initial.py, separator_initial.txt, REPORT.md FOUR-226, outbox.jsonl line 113  
**Priority:** high

**FOUR-247 | Sparse geometric sum implementation**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition for FOUR-243 with prime divisors supplied. Geometric sine means and exact sparse checks return size 8·2⁵¹² for q=17·2⁵¹² and lags 1,2. Every size below 2q/17 fails there. H=10 cutoff 128 suffices.  
**Artifacts:** REPORT.md FOUR-247, separator.py, separator_test.py, separator_test.txt, scan.py, allscan.py, REPORT.md FOUR-243–244  
**Priority:** high

**FOUR-249 | No prime list needed**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM sparse separation under FOUR-243. Folding by 2 and 3 suffices. At odd folded energy 10 normalized to B₀=2 the mean reading difference is at least (2−2/9−2/49)/12.  
**Artifacts:** REPORT.md FOUR-249, sparse23.py, sparse23.txt, separator.py, separator_test.py, scan.py, allscan.py, outbox.jsonl line 114  
**Priority:** high

**FOUR-250 | Integer energy-ten witness**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd five-free folded jump differences of energy 10 and even zero site. Kill positive nonzero lag or reduce to ratios, maximum a≥3, take ceil(u/(4a)). Gives separation >2/17.  
**Artifacts:** REPORT.md FOUR-250, sparse23.py, sparse23.txt, separator.py, separator_test.py, scan.py, allscan.py, outbox.jsonl line 114  
**Priority:** high

**FOUR-256 | Sharp uniform-size loss**  
**Status:** Unconditional  
**Summary & key equation(s):** Same jump lattice, nonzero input. Supremum across lengths of √H divided by uniform RMS of MSE difference equals 2π²ζ(3/2)/ζ(3), with or without zero. Independent prime valuation shells attain the limit.  
**Artifacts:** REPORT.md FOUR-256, REPORT.md FOUR-05, outbox.jsonl line 116, size_law.py, size_law.txt, outbox.jsonl line 117  
**Priority:** high

**FOUR-257 | Uniform sizes exceed loss 900**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM square roots plus exact rational shell control and SLC. For q=30⁵ rounded shell construction gives H/mean E²≈900.354. Last primes 5,7,11 first exceed 900 at n=5,4,3. FOUR_SIZE_LAW completed POSITIVE, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-257, size_law.py, size_law.txt, scan.py, FOUR_SIZE_LAW.json, FOUR_SIZE_LAW.submitted.json, FOUR_SIZE_LAW key in size_return.txt, outbox.jsonl line 117  
**Priority:** high

**FOUR-265 | Removing a vanishing fraction can destroy power**  
**Status:** Unconditional  
**Summary & key equation(s):** Prime lengths with uniform law deleting zero and preimages under k≤√q of ±(q−1)/2 converge in TV to W yet binary R tends to zero. Pointwise domination by (1−o(1))W off zero suffices.  
**Artifacts:** REPORT.md FOUR-265, REPORT.md FOUR-254, FOUR-258–260, outbox.jsonl line 121  
**Priority:** high

**FOUR-271 | One-switch rounding**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM probability records in [1/4,3/4] summing to q/2 with variation O(m), 1≤m≤q. Independent one-switch blocks then weight repair give Fourier jump error fourth moment O(m²) at every frequency.  
**Artifacts:** REPORT.md FOUR-271, REPORT.md FOUR-254, FOUR-258–260, FOUR-268–272, outbox.jsonl lines 123–124  
**Priority:** high

**FOUR-275 | Submultiple density**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM design before reflection. qW(j)=∏_{p|q}(p²+p[p|j])/(p²+1). In FOUR-274 every m/k for 1≤k≤√L has density ≥c log L and m+1 has density ≤1.  
**Artifacts:** REPORT.md FOUR-275, REPORT.md FOUR-268–272, FOUR-274–278, cliffs.py, cliffs.txt, scan.py, outbox.jsonl lines 125–126  
**Priority:** high

**FOUR-276 | Necessary amplitude for fixed loss**  
**Status:** Unconditional  
**Summary & key equation(s):** One erased reflected size with remaining readings F and 30√(W F²)≤(1−ε)√H for fixed ε>0, H>0 integer jump lattice. Erased amplitude z≥c_ε q and √H≤C_ε z/√q.  
**Artifacts:** REPORT.md FOUR-276, REPORT.md FOUR-268–272, FOUR-274–278, cliffs.py, cliffs.txt, scan.py, outbox.jsonl lines 125–126  
**Priority:** high

**FOUR-280 | Disjoint placement with private multiples**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM CRT. Groups with n⁴2ⁿ core primes >n extended until ∏(1+1/p)>10P⁶(n2ⁿ)² for largest core prime P. Reserve prime >P. Product Q gives length Q⁴, each protected u has core lags u/p with density ≥P⁶(n2ⁿ)² and no other displayed multiple.  
**Artifacts:** REPORT.md FOUR-280, REPORT.md FOUR-272, FOUR-275–277, FOUR-279–284, mask_law.py, mask_law.txt, all_masks.py, all_masks.txt, scan.py, outbox.jsonl lines 127–128  
**Priority:** high

**FOUR-286 | Improved small-erasure rate**  
**Status:** Unconditional  
**Summary & key equation(s):** Same binary W design erasing arbitrary subsets of 1..r with 1≤r≤√q. R≥1−O(x log(e/x)), x=r/√q, via integrality and simultaneous cell Parseval. Improves FOUR-269 prefix exponent.  
**Artifacts:** REPORT.md FOUR-286, REPORT.md FOUR-254, FOUR-256, FOUR-263, FOUR-269–272, FOUR-285–288, outbox.jsonl lines 129–130  
**Priority:** high

**FOUR-288 | High interval collapse**  
**Status:** Unconditional  
**Summary & key equation(s):** Same design, erasing any interval of at least log q consecutive sizes with minimum ≫√q in the diverging-ratio sense gives collapse if surviving W mass bounded below. Any law omitting positive fraction of folded sizes has vanishing R by FOUR-263.  
**Artifacts:** REPORT.md FOUR-288, REPORT.md FOUR-254, FOUR-256, FOUR-263, FOUR-269–272, FOUR-285–288, outbox.jsonl lines 129–130  
**Priority:** high

**FOUR-291 | Bounded synthesis at prime erased sizes**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-289 choose prime m in [X/2,X], inverse truncation K=floor(q^.30). Jump spectrum P_m writable in means at amplitude cX with total variation O(X), since aliases require gcd(k,q)=1 and nontrivial aliases stay ≥(q−m)/k from zero.  
**Artifacts:** REPORT.md FOUR-291, REPORT.md FOUR-258, FOUR-260, FOUR-271–272, FOUR-285–292, outbox.jsonl line 131  
**Priority:** high

**FOUR-292 | Primary frequency protection**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-289–291 protect preimages through J=floor(q^.05) and count by menu rounding. Mean squared error after scaling and applying A at every coordinate is O(X⁻²)+o(1/q). The order between C⁻⁴ and C⁻² for optimized critical r≈C√q was unresolved here, subsequently settled for limiting curves in FOUR-333.  
**Artifacts:** REPORT.md FOUR-292, REPORT.md FOUR-258, FOUR-260, FOUR-271–272, FOUR-285–292, outbox.jsonl line 131, outbox.jsonl line 132  
**Priority:** high

**FOUR-294 | Four tones remove alias leakage**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-293 the preliminary 1,3 sine choice leaks at preimages L/3±1, observed algebraically without control_outcome. Adding both tones with power −P₃/9 and retuning P₁ for weight balance cancels leakage through M. Pairwise balanced rounding costs O(C⁻⁴).  
**Artifacts:** REPORT.md FOUR-294, REPORT.md FOUR-287, FOUR-293–295, outbox.jsonl line 133  
**Priority:** high

**FOUR-298 | Uniform control of rotation sums**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-297 with lengths comparable to L, bounded number of low O(1/L) angle bounded harmonics with combined derivative zero at endpoints and high angles bounded away from zero of amplitude O(1/L). Correction partial sums are O(1) by spacing of Fibonacci rotations.  
**Artifacts:** REPORT.md FOUR-298, REPORT.md FOUR-287, FOUR-294–300, fib_correct.py, fib_correct.txt, allscan.py, scan.py, outbox.jsonl lines 134–136  
**Priority:** high

**FOUR-302 | Uniform noise by mixing repeat counts**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM binary periodic centered sums, prime repeat pool g|q, variation ≤V per period. Ideal free counts at least one from bounds with integer interval totals. Mix g with weights 1/(gZ), Z=Σ1/g. Priority cumulative rounding gives expected squared jump-power error ≤2048V²q(1+1/Z) at every frequency relative to chosen ideal.  
**Artifacts:** REPORT.md FOUR-302, REPORT.md FOUR-290, FOUR-301–304, rank_mix.py, rank_mix.txt, scan.py, outbox.jsonl lines 137–138  
**Priority:** high

**FOUR-306 | Product of repeat pools**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-305 choose one prime from each of 40 disjoint pools between Y^.50 and Y^.90 by reciprocal weights. Priority by product of hit counts gives O(q) expected squared power rounding error uniformly per frequency for bounded variation patterns as in FOUR-302 under unit permutation.  
**Artifacts:** REPORT.md FOUR-306, REPORT.md FOUR-297–302, FOUR-305–311, outbox.jsonl lines 137–141  
**Priority:** high

**FOUR-307 | Prime phase shift bounds the tail**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-305–306 prime N near C√q/(gT) in stated interval and k cutoff q^.30 give o(q) pointwise expected squared leakage for truncated inverse tail, even on constant-probability conditioning.  
**Artifacts:** REPORT.md FOUR-307, REPORT.md FOUR-297–302, FOUR-305–311, outbox.jsonl lines 137–141  
**Priority:** high

**FOUR-308 | Outside the repeat support**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** First unrestricted proposal failed analytically, no control_outcome returned. For p|g the preimage (g/p)N lies outside writable multiples. Restrict inverse to gcd(k,g)=1. Remaining d supported on primes of g through q^.30 give q^(.5+o(1)) or fewer exceptional locations whose capped leakage is o(q).  
**Artifacts:** REPORT.md FOUR-308, REPORT.md FOUR-297–302, FOUR-305–311, outbox.jsonl lines 137–141  
**Priority:** high

**FOUR-309 | Moving harmonic synthesis**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-305–308, six isolated intervals with three paired widths and unit phase permutation. For nontrivial alias kj=±l mod L, l≤50, E_N csc²(πNj/L)=O(k log q). Coefficient bounds given for phase counts.  
**Artifacts:** REPORT.md FOUR-309, REPORT.md FOUR-297–302, FOUR-305–311, outbox.jsonl lines 137–141  
**Priority:** high

**FOUR-310 | Random rotations and spare intervals**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-309, independent spare start and width with bounded joint counting density yield O(log² L) clipped inverse amplitude cost. Coprime pair rotation average for high waves O(log² L), low correction bounded with high probability subject to endpoint derivative constraints.  
**Artifacts:** REPORT.md FOUR-310, REPORT.md FOUR-297–302, FOUR-305–311, outbox.jsonl lines 137–141  
**Priority:** high

**FOUR-311 | Simultaneous control and sparse-cap closure**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-305–310, high costs O(C² log⁶(q)/g). Thirty homogeneous endpoint and mean constraints plus six gap sums admit a unit vector in dimension 50. The resulting binary pairs give upper bound O(C⁻⁴). Unrestricted case remains open.  
**Artifacts:** REPORT.md FOUR-311, REPORT.md FOUR-297–302, FOUR-305–311, outbox.jsonl lines 137–141  
**Priority:** high

**FOUR-314 | Two physical markers open the missing modes**  
**Status:** Unconditional  
**Summary & key equation(s):** For q=gL and H coprime to q, opposite H-cell intervals separated by tL with gcd(t,g)=1 have zero multiplier on multiples of g and absolute power multiplier 8|sin(πx/q)sin(πHx/q)sin(πtx/g)| elsewhere.  
**Artifacts:** REPORT.md FOUR-314, REPORT.md FOUR-287, FOUR-301–302, FOUR-305–317, marker_cancel.py, marker_cancel.txt, allscan.py, scan.py, outbox.jsonl lines 142–144  
**Priority:** high

**FOUR-315 | Outside target cost tends to zero**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-312–314, H prime of order q^.40, uniform unit t modulo g, N prime as in FOUR-307. Expected normalized absolute Fourier sum for the outside correction is o(1) by Brun–Titchmarsh up to Y^60 and integer counts thereafter.  
**Artifacts:** REPORT.md FOUR-315, REPORT.md FOUR-287, FOUR-301–302, FOUR-305–317, marker_cancel.py, marker_cancel.txt, allscan.py, scan.py, outbox.jsonl lines 142–144  
**Priority:** high

**FOUR-316 | Repairing the marker cells**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-312–315, reflected even correction clears forced sites, reallocation preserves class totals and costs O(H) outside. Priority rounding then class balancing yields O(q) expected squared power error per mode. Energy at least constant times C⁴q in expectation.  
**Artifacts:** REPORT.md FOUR-316, REPORT.md FOUR-287, FOUR-301–302, FOUR-305–317, marker_cancel.py, marker_cancel.txt, allscan.py, scan.py, outbox.jsonl lines 142–144  
**Priority:** high

**FOUR-319 | Repeated prime factors allowed**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-318 for even q, g squarefree but no coprimality with L=q/g needed. Excluding prime divisors of q from choices N,H leaves the estimates unchanged.  
**Artifacts:** REPORT.md FOUR-319, REPORT.md FOUR-306, FOUR-309–316, FOUR-318–324, odd_clear.py, odd_clear.txt, allscan.py, scan.py, outbox.jsonl line 145  
**Priority:** high

**FOUR-320 | Odd parity by one negative marker**  
**Status:** Unconditional  
**Summary & key equation(s):** Under odd FOUR-318 use K=floor(q^.26), H prime of order q^.27 and negative singleton at w. Effective phase pattern S−δ/g and one odd free gap permit total centered sum −1.  
**Artifacts:** REPORT.md FOUR-320, REPORT.md FOUR-306, FOUR-309–316, FOUR-318–324, odd_clear.py, odd_clear.txt, allscan.py, scan.py, outbox.jsonl line 145  
**Priority:** high

**FOUR-321 | Random singleton reciprocal bound**  
**Status:** Unconditional  
**Summary & key equation(s):** In FOUR-320 outside modes use cutoff min((ek)^4,q^.5). No clipping needed with probability 1−o(1). High k>q^.12 have expected coefficient sum O(Y⁶ g/q^.12), Y=log q.  
**Artifacts:** REPORT.md FOUR-321, REPORT.md FOUR-306, FOUR-309–316, FOUR-318–324, odd_clear.py, odd_clear.txt, allscan.py, scan.py, outbox.jsonl line 145  
**Priority:** high

**FOUR-322 | Clearing with separated kernels**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-320–321 convolution with an odd kernel clears old forced sites with zero repeat-class totals and no real cross power. Normalized cost per wave O(1+min(H²N/L,HN/(Lα))) where α=|sin(πx/q)|.  
**Artifacts:** REPORT.md FOUR-322, REPORT.md FOUR-306, FOUR-309–316, FOUR-318–324, odd_clear.py, odd_clear.txt, allscan.py, scan.py, outbox.jsonl line 145  
**Priority:** high

**FOUR-323 | Variable-capacity rounding**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd construction under FOUR-318–322. Cumulative rounding with g′≥g−3 available cells per free phase and one odd gap yields both records of weight (q−1)/2. Expected squared reading O(q) outside erased prefix.  
**Artifacts:** REPORT.md FOUR-323, REPORT.md FOUR-306, FOUR-309–316, FOUR-318–324, odd_clear.py, odd_clear.txt, allscan.py, scan.py, outbox.jsonl line 145  
**Priority:** high

**FOUR-326 | Submultiple cancellation to growing cutoff**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-325 with D=lcm of units through √log q, m=Dnl as specified. Targets m/d at relative d⁻² for d|Dl remove all unit denominators b between 2 and √log q. At b≤q^.26 truncated spectrum has uniform RMS comparable to C²√q, expected squared forward tail o(q) per site.  
**Artifacts:** REPORT.md FOUR-326, REPORT.md FOUR-287, FOUR-297–298, FOUR-309–310, FOUR-318–332, block_shape.py, block_shape.txt, scan.py, allscan.py, outbox.jsonl lines 147–149  
**Priority:** high

**FOUR-327 | Radical denominator**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-326 phase j and physical Nj frequencies at surviving aliases have rational centers of denominators b/gcd(b,l) and rad(b). Average reciprocal physical sine O(log²(2b)) over prime n.  
**Artifacts:** REPORT.md FOUR-327, REPORT.md FOUR-287, FOUR-297–298, FOUR-309–310, FOUR-318–332, block_shape.py, block_shape.txt, scan.py, allscan.py, outbox.jsonl lines 147–149  
**Priority:** high

**FOUR-328 | Two marker pairs with short phase shifts**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-325–327 two independent pairs with prime lengths and prime phase shifts near q^.29. With α physical sine, larger response U obeys conditional E(1/U²)≤const·α² log⁸(2b).  
**Artifacts:** REPORT.md FOUR-328, REPORT.md FOUR-287, FOUR-297–298, FOUR-309–310, FOUR-318–332, block_shape.py, block_shape.txt, scan.py, allscan.py, outbox.jsonl lines 147–149  
**Priority:** high

**FOUR-329 | Localized correction for high harmonics**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-325–328 odd convolution by full sum clears forced intervals. Averaged amplitude bound per surviving denominator O(C² log¹¹(2b)/b²), summing to o(1).  
**Artifacts:** REPORT.md FOUR-329, REPORT.md FOUR-287, FOUR-297–298, FOUR-309–310, FOUR-318–332, block_shape.py, block_shape.txt, scan.py, allscan.py, outbox.jsonl lines 147–149  
**Priority:** high

**FOUR-330 | Low-mode compatibility**  
**Status:** Unconditional  
**Summary & key equation(s):** Same setting. Thirty constraints and six gap means leave unit solution in dimension 50. Low rotation kernels bounded by O(log² q/q) on positive probability event. Marker contributions then o(1).  
**Artifacts:** REPORT.md FOUR-330, REPORT.md FOUR-287, FOUR-297–298, FOUR-309–310, FOUR-318–332, block_shape.py, block_shape.txt, scan.py, allscan.py, outbox.jsonl lines 147–149  
**Priority:** high

**FOUR-335 | Repeated alias estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-334, inverse through q^.26 and prime shifts and marker lengths near q^.29. Expected high base correction envelope O(C² log¹¹(2g)/g) for repeat g. Low rotation construction remains bounded.  
**Artifacts:** REPORT.md FOUR-335, REPORT.md FOUR-312–337, fib_correct.py, fib_correct.txt, marker_cancel.py, marker_cancel.txt, odd_clear.py, odd_clear.txt, block_shape.py, block_shape.txt, outbox.jsonl lines 150–151  
**Priority:** high

**FOUR-336 | Slow-prime outside estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-334 outside preimages cost O(C² log⁵(2g)/g) in the expected envelope before taper adjustment by Brun–Titchmarsh throughout. Large k>q^.12 absorb taper cost.  
**Artifacts:** REPORT.md FOUR-336, REPORT.md FOUR-312–337, fib_correct.py, fib_correct.txt, marker_cancel.py, marker_cancel.txt, odd_clear.py, odd_clear.txt, block_shape.py, block_shape.txt, outbox.jsonl lines 150–151  
**Priority:** high

**FOUR-337 | Joint marker rounding**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-334 clear isolated repeated classes by moving sums one phase site, clear single-occurrence markers within classes. Priority cumulative rounding gives O(q) expected squared power error per frequency and preserves exact weight.  
**Artifacts:** REPORT.md FOUR-337, REPORT.md FOUR-312–337, fib_correct.py, fib_correct.txt, marker_cancel.py, marker_cancel.txt, odd_clear.py, odd_clear.txt, block_shape.py, block_shape.txt, outbox.jsonl lines 150–151  
**Priority:** high

**FOUR-341 | Bounded dyadic pulse**  
**Status:** Unconditional  
**Summary & key equation(s):** Dyadic L≥8, symmetric unit target ±3. Real counts bounded by eight. For large primes N with N/L sufficiently large, rounded equal quarter-weight pairs deleting sizes through 3N give W efficiency O((L/N)²+N⁻³).  
**Artifacts:** REPORT.md FOUR-341, REPORT.md FOUR-338–342, compressed.py, compressed.txt, pulse_writer.py, pulse_writer.txt, pulse_exact.txt, allscan.py, decode17.py, robust.py, scan.py, outbox.jsonl lines 152–153  
**Priority:** high

**FOUR-342 | Compressed power controls**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM exact weighted ratios via period residues for prime N>3, dyadic L. Three small full-transform checks q=56,208,992 including two sampling_error checks matched locally. No control_outcome returned. Twelve cases through 536866816.  
**Artifacts:** REPORT.md FOUR-342, REPORT.md FOUR-338–342, compressed.py, compressed.txt, pulse_writer.py, pulse_writer.txt, pulse_exact.txt, allscan.py, decode17.py, robust.py, scan.py, outbox.jsonl lines 152–153  
**Priority:** high

**FOUR-346 | Staircase cost**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM repeated active half, L divisible by four, equal binary weights. L=4a with odd a>1, quarter pulse, r=rad(a), G=∏_{p|r}(p²−1). N=max |W_r|/2 depends only on r, W_r(i)=Σ_{d|r} μ(d)(r/d)(−1)^floor(i/d), mean square G.  
**Artifacts:** REPORT.md FOUR-346, primitive_counts.py, primitive_counts.txt, compressed.py, compressed.txt, allscan.py, scan.py, outbox.jsonl lines 154–155, quarter_index.py, quarter_index.txt, quarter_index_initial.py, quarter_index_initial.txt  
**Priority:** high

**FOUR-347 | Sharp product bound**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM repeated active half, L divisible by four, equal binary weights. L=4a with odd a>1, quarter pulse, r=rad(a), G=∏_{p|r}(p²−1). 2N≤∏(p+1), sharp at single primes and pairs except 3,5 giving N=11. Adjoining p≥2r multiplies peak by p+1.  
**Artifacts:** REPORT.md FOUR-347, primitive_counts.py, primitive_counts.txt, compressed.py, compressed.txt, allscan.py, scan.py, outbox.jsonl lines 154–155, quarter_index.py, quarter_index.txt, quarter_index_initial.py, quarter_index_initial.txt  
**Priority:** high

**FOUR-350 | Limit with unbounded support**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, odd squarefree radical r, uniform residue i, Y_r=(−1)^i W_r(i)/(r g_r), g_r=∏_{p|r}(1−1/p²). Odd primorials coupled by independent uniform prime residues converge in L² with mean one and second moment π²/8. Upper tail at h≥0 below aligned Y_s=A has mass ≥8(A−h)²/(π²s²).  
**Artifacts:** REPORT.md FOUR-350, REPORT.md FOUR-344–346, quarter_index.py, quarter_index.txt, outbox.jsonl lines 156–157  
**Priority:** high

**FOUR-351 | Negative peaks and neighbor product**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, odd squarefree radical r, uniform residue i, Y_r=(−1)^i W_r(i)/(r g_r), g_r=∏_{p|r}(1−1/p²). One step after alignment gives unbounded negative support in the odd primorial limit. Neighbor sum equals π²/4 times product (1−1/p) over odd primes dividing the later residue almost surely.  
**Artifacts:** REPORT.md FOUR-351, REPORT.md FOUR-344–346, quarter_index.py, quarter_index.txt, outbox.jsonl lines 156–157  
**Priority:** high

**FOUR-354 | Prime interaction moments**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, uniform compatible residues over odd primorials r, demodulated Y_r=(−1)^i W_r(i)/(r g_r), g_r=∏_{p|r}(1−1/p²). Centered divisor expansion Y_r=Σ H_d. Any subset with d>M has L^k norm O_{k,ε}(M^(−1/2+ε)) for fixed even k≥2, ε>0 by eliminating singleton primes.  
**Artifacts:** REPORT.md FOUR-354, REPORT.md FOUR-349–359, staircase_check.py, staircase_check.txt, quarter_index.py, outbox.jsonl lines 158–160  
**Priority:** high

**FOUR-355 | One-prime alternating signal**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, uniform compatible residues over odd primorials r, demodulated Y_r=(−1)^i W_r(i)/(r g_r), g_r=∏_{p|r}(1−1/p²). For p outside squarefree odd s, Y_sp−Y_s correlates conditionally with parity of residue at p by magnitude ≥1/(2p) except with O_B(p^(−B)) probability for any fixed B as p grows.  
**Artifacts:** REPORT.md FOUR-355, REPORT.md FOUR-349–359, staircase_check.py, staircase_check.txt, quarter_index.py, outbox.jsonl lines 158–160  
**Priority:** high

**FOUR-363 | Exact neighbor information**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, limiting Y under independent uniform odd prime residues. Exact neighbor sums and prime hit labels at the same countable list of offsets generate identical information up to null events. All forward sums determine Y almost surely.  
**Artifacts:** REPORT.md FOUR-363, REPORT.md FOUR-351, FOUR-358, FOUR-360–367, outbox.jsonl lines 162–164, window_predict.py, window_predict.txt, quarter_index.py  
**Priority:** high

**FOUR-366 | Exact finite threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd squarefree r>1 at uniform position Y_r. For n consecutive forward sums there are ∏_{p|r} min(p,n+1) transcripts, perfect prediction iff n≥largest prime minus one.  
**Artifacts:** REPORT.md FOUR-366, REPORT.md FOUR-351, FOUR-358, FOUR-360–367, outbox.jsonl lines 162–164, window_predict.py, window_predict.txt, quarter_index.py  
**Priority:** high

**FOUR-369 | 1379-bit period**  
**Status:** Unconditional  
**Summary & key equation(s):** Exhaustive direct recurrence recovery at r=3,15,105,1155 and four product-generated recoveries at r product of 167 odd primes through 997. Removing last of 996 sums at zero gave ambiguous locally. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-369, REPORT.md FOUR-366–370, hit_reader.py, hit_reader.txt, quarter_index.py, outbox.jsonl line 165  
**Priority:** high

**FOUR-370 | Shortest-window precision**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd primorial through P, P−1 sums, worst-case bounded absolute noise. Two central sites allow 2^m assignments for m primes above 3P/5 and separation O(2^−m) for some pair. Ω(P/log P) fractional bits necessary, O(P) sufficient.  
**Artifacts:** REPORT.md FOUR-370, REPORT.md FOUR-366–370, hit_reader.py, hit_reader.txt, quarter_index.py, outbox.jsonl line 165  
**Priority:** high

**FOUR-375 | One-corner certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM GaussianInt.pow_mod composition for distinct supplied odd primes. Ascending unique pointwise classes at normalized z≤b(1−1/p)+ε. Lower corner certifies iff reader succeeds throughout the bounded error box.  
**Artifacts:** REPORT.md FOUR-375, REPORT.md FOUR-374–378, certify.py, certify.txt, hit_reader.py, quarter_index.py, outbox.jsonl line 168  
**Priority:** high

**FOUR-378 | Progression covering second moment**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, 0<C<2 and C/2<a<b<1 fixed with window of FOUR-377. Averaged normalized injective covering counts for progressions of primes in (aP,bP) covered by (bP,P] converge to one in mean square under uniform odd prime residues.  
**Artifacts:** REPORT.md FOUR-378, REPORT.md FOUR-374–378, certify.py, certify.txt, hit_reader.py, quarter_index.py, outbox.jsonl line 168  
**Priority:** high

**FOUR-380 | Counting surviving false classes**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform position on known odd squarefree period with largest prime P, n=ceil(C P log P/log log P), normalized adversarial errors ≤c/P. If required coverage fraction 1−η satisfies (1−η)C>1, root and k children witnesses cost P^(2+k−(k+1)(1−η)C+o(1)) for fixed k. Sufficiently large k excludes survival with high probability.  
**Artifacts:** REPORT.md FOUR-380, REPORT.md FOUR-374–386, certify.py, certify.txt, joint_hits.py, joint_hits.txt, hit_reader.py, quarter_index.py, outbox.jsonl lines 169–171  
**Priority:** high

**FOUR-383 | Uniform visibility on progressions**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform position on known odd squarefree period with largest prime P, n=ceil(C P log P/log log P), normalized adversarial errors ≤c/P. Full odd primorial. Any offset class has at least ρ(c)−o(1) fraction with correctly known product exceeding 2c, uniformly over all subsets excluding tested prime. Implies two-pass guarantee when Cρ>1.  
**Artifacts:** REPORT.md FOUR-383, REPORT.md FOUR-374–386, certify.py, certify.txt, joint_hits.py, joint_hits.txt, hit_reader.py, quarter_index.py, outbox.jsonl lines 169–171  
**Priority:** high

**FOUR-384 | Invisible hits count negligibly**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform position on known odd squarefree period with largest prime P, n=ceil(C P log P/log log P), normalized adversarial errors ≤c/P. Full odd primorial. If Cρ(c)<1 reveal through aP with a<1 near one. Where known factor ≤2ac, zero and one remaining hits admit common midpoint. Multiple hits cost o(P) nats outside vanishing fraction.  
**Artifacts:** REPORT.md FOUR-384, REPORT.md FOUR-374–386, certify.py, certify.txt, joint_hits.py, joint_hits.txt, hit_reader.py, quarter_index.py, outbox.jsonl lines 169–171  
**Priority:** high

**FOUR-385 | Parallel finite setback and closure principle**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform position on known odd squarefree period with largest prime P, n=ceil(C P log P/log log P), normalized adversarial errors ≤c/P. Full odd primorial. At c=1/20 finite controls of FOUR-376 the two-pass schedule never improved the first tested multiple of P locally. No control_outcome returned. Continuing to singleton closure always dominates both schedules on valid data.  
**Artifacts:** REPORT.md FOUR-385, REPORT.md FOUR-374–386, certify.py, certify.txt, joint_hits.py, joint_hits.txt, hit_reader.py, quarter_index.py, outbox.jsonl lines 169–171, hit_closure.py, hit_closure.txt  
**Priority:** high

**FOUR-386 | Singleton closure sample improvement**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition at normalized c/P with c=1/20. Same positions as FOUR-376. Six of 100 through P=127 and 23 of 30 through P=509 improved from three to two multiples. All matched or improved locally. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-386, REPORT.md FOUR-374–386, certify.py, certify.txt, joint_hits.py, joint_hits.txt, hit_reader.py, quarter_index.py, outbox.jsonl lines 169–171, hit_closure.py, hit_closure.txt  
**Priority:** high

**FOUR-388 | Fine visibility estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, uniform odd primorial through P, normalized absolute errors c/P with 0<c<1/2 where ρ=Pr(F>2c) has finite derivative. B=log log P, D=log B, n=ceil(P log P (1−λD/B)/(ρB)), λ fixed. Uniformly on progressions of prime step and length H≥floor(n/P), excluding that prime, correct partial products exceed 2c on at least ρ−o(D/B) fraction. Hit model through B^6 differs in total variation by o(B^−2).  
**Artifacts:** REPORT.md FOUR-388, REPORT.md FOUR-382–391, outbox.jsonl lines 172–174, hit_closure.py, hit_closure.txt  
**Priority:** high

**FOUR-389 | Strong children in unresolved sets**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, uniform odd primorial through P, normalized absolute errors c/P with 0<c<1/2 where ρ=Pr(F>2c) has finite derivative. B=log log P, D=log B, n=ceil(P log P (1−λD/B)/(ρB)), λ fixed. After small primes fixed, any surviving false set at closure contains a root with ceil(M B/D) children each far or requiring nearly all its visible hits from near primes, M fixed positive.  
**Artifacts:** REPORT.md FOUR-389, REPORT.md FOUR-382–391, outbox.jsonl lines 172–174, hit_closure.py, hit_closure.txt  
**Priority:** high

**FOUR-390 | Two weights on a growing witness list**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, uniform odd primorial through P, normalized absolute errors c/P with 0<c<1/2 where ρ=Pr(F>2c) has finite derivative. B=log log P, D=log B, n=ceil(P log P (1−λD/B)/(ρB)), λ fixed. For λ<1 root witness probability bounded by P^(2−M(1−λ)+o(1)) with k=ceil(M B/D), via near weight B+D−log D and far weight B.  
**Artifacts:** REPORT.md FOUR-390, REPORT.md FOUR-382–391, outbox.jsonl lines 172–174, hit_closure.py, hit_closure.txt  
**Priority:** high

**FOUR-393 | Persistent first harmonic**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, real r>2, J_r=Σ_{q≥2,(q,m)=1}((m mod q)−q/2)/q^r on uniform profinite m conditional on almost every valuation profile, P=|t|^(1/(r−1)). Grouping by one prime in [AP,2AP] gives normalized first mode bounded away from zero since Σ_{d≥2} d^−r<1. Uniform contraction for sufficiently large fixed A.  
**Artifacts:** REPORT.md FOUR-393, REPORT.md FOUR-392–396, outbox.jsonl lines 175–179  
**Priority:** high

**FOUR-394 | Interaction bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, real r>2, J_r=Σ_{q≥2,(q,m)=1}((m mod q)−q/2)/q^r on uniform profinite m conditional on almost every valuation profile, P=|t|^(1/(r−1)). Expansion of terms involving multiple block primes costs O_r(P^(3−r)) in log modulus.  
**Artifacts:** REPORT.md FOUR-394, REPORT.md FOUR-392–396, outbox.jsonl lines 175–179  
**Priority:** high

**FOUR-399 | Four-prime sign forcing**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of centered unit-residue sawtooths C_q,C_l for q,l≥2 and uniform joint period, gcd g. For u²≠1 mod g choose four distinct extra primes inverse residues u,u,u,u^(−2) on one side. Negative result scales by four per pair of extra −1 primes.  
**Artifacts:** REPORT.md FOUR-399, REPORT.md FOUR-397–403, sign_cov.py, sign_cov.txt, outbox.jsonl lines 180–186  
**Priority:** high

**FOUR-402 | Two-factor parity law**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of centered unit-residue sawtooths C_q,C_l for q,l≥2 and uniform joint period, gcd g. For 9|g and one extra prime per side of inverse residues ±g/3−1, covariance=(2/3)∏_{p|g}(1−p). One extra prime alone cannot force negativity.  
**Artifacts:** REPORT.md FOUR-402, REPORT.md FOUR-397–403, sign_cov.py, sign_cov.txt, outbox.jsonl lines 180–186  
**Priority:** high

**FOUR-405 | Rational direction bound**  
**Status:** Unconditional  
**Summary & key equation(s):** For g≥3, u unit, primitive Bu−A=kg, B>0, |A|,B≤√g and (A,B)=d, normalized unit sawtooth correlation differs from (−1)^ω(d) rad(d)/(AB) by ≤48·2^ω(g)√g/φ(g).  
**Artifacts:** REPORT.md FOUR-405, REPORT.md FOUR-397–408, direction_cov.py, direction_cov.txt, sign_cov.py, sign_cov.txt, outbox.jsonl lines 187–188  
**Priority:** high

**FOUR-406 | Explicit two-prime threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of coprime-restricted centered residues under uniform joint period, gcd g, exactly two distinct additional primes outside g. For g≥10000 with 24·2^ω(g)√g/φ(g)<0.001, only triple of equal −1±g/3 can yield negative under uvw=−1. FOUR-402 decides sign.  
**Artifacts:** REPORT.md FOUR-406, REPORT.md FOUR-397–408, direction_cov.py, direction_cov.txt, sign_cov.py, sign_cov.txt, outbox.jsonl lines 187–188  
**Priority:** high

**FOUR-407 | Unit covariance with mixed moments**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of coprime-restricted centered residues under uniform joint period, gcd g, exactly two distinct additional primes outside g. SAM floor_moments, one call per squarefree divisor per inner product. All units g=3..60 matched direct checks locally. Four g=3^50 times initial products of 5,7,11 gave −4/3,16/3,−32,320. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-407, REPORT.md FOUR-397–408, direction_cov.py, direction_cov.txt, sign_cov.py, sign_cov.txt, outbox.jsonl lines 187–188  
**Priority:** high

**FOUR-408 | Natural density one eighteenth**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of coprime-restricted centered residues under uniform joint period, gcd g, exactly two distinct additional primes outside g. Admissible g have natural density 1/18 by eventual classification and Möbius mean zero.  
**Artifacts:** REPORT.md FOUR-408, REPORT.md FOUR-397–408, direction_cov.py, direction_cov.txt, sign_cov.py, sign_cov.txt, outbox.jsonl lines 187–188  
**Priority:** high

**FOUR-414 | Positive projector polynomial**  
**Status:** Unconditional  
**Summary & key equation(s):** Unit sawtooth covariance normalized by 2^k V on fixed gcd g≥3, k freely assigned extra prime factors, v negative transposed label, B_v=(I+P_v)/2. For order d≥2, uniform cyclic average is D(B_v) of degree ≤d²+d with nonnegative coefficients summing to one, each ≥2^(−7d)/d at powers 1..d.  
**Artifacts:** REPORT.md FOUR-414, REPORT.md FOUR-413–418, orbit_cov.py, orbit_cov.txt, outbox.jsonl lines 192–194  
**Priority:** high

**FOUR-415 | Power reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** Unit sawtooth covariance normalized by 2^k V on fixed gcd g≥3, k freely assigned extra prime factors, v negative transposed label, B_v=(I+P_v)/2. All n≥3d³+1 powers of B_v lie in the convex hull of powers through d²+d for ord(v)=d≥2.  
**Artifacts:** REPORT.md FOUR-415, REPORT.md FOUR-413–418, orbit_cov.py, orbit_cov.txt, outbox.jsonl lines 192–194  
**Priority:** high

**FOUR-417 | Concentration limits multiplicities**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Uniform random subset product in a finite abelian group with max atom ≥α uses ≤16/α²+2/α distinct labels. If maximum fair binomial probability at D trials is <α, labels of order>D occur <D times.  
**Artifacts:** REPORT.md FOUR-417, REPORT.md FOUR-413–418, orbit_cov.py, orbit_cov.txt, outbox.jsonl lines 192–194  
**Priority:** high

**FOUR-418 | Exact orbit hull examples**  
**Status:** Unconditional  
**Summary & key equation(s):** Unit sawtooth covariance normalized by 2^k V on fixed gcd g≥3, k freely assigned extra prime factors, v negative transposed label, B_v=(I+P_v)/2. SAM _inverse checks exact simplex certificates. At g=11 the minimum −155/384 first occurs at length nine, at g=14 −27/64 at five. Optional SciPy unavailable, independent rational simplex used. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-418, REPORT.md FOUR-413–418, orbit_cov.py, orbit_cov.txt, outbox.jsonl lines 192–194  
**Priority:** high

**FOUR-419 | Translated-score pruning**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform joint-period unit sawtooth covariance normalized by 2^k V at gcd g, v negative transposed unit label. Sorted multisets update y(x) to (y(x)+y(vx))/2; min y bounds all descendants. Cyclic distribution caps via SAM _inverse membership.  
**Artifacts:** REPORT.md FOUR-419, REPORT.md FOUR-413–423, orbit_fast.py, orbit_fast.txt, orbit_cov.py, orbit_cov.txt, outbox.jsonl line 195  
**Priority:** high

**FOUR-420 | Orbit search recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform joint-period unit sawtooth covariance normalized by 2^k V at gcd g, v negative transposed unit label. Original g=13 hull process handle lost without output after 18 other rows. Alternate search finished 21 listed g, at g=13 minimum −3881/11264 first length 11, g=29 first length 27. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-420, REPORT.md FOUR-413–423, orbit_fast.py, orbit_fast.txt, orbit_cov.py, orbit_cov.txt, outbox.jsonl line 195  
**Priority:** high

**FOUR-427 | Ternary profile inventory**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, q=17 ternary necklaces, 7596483 rotation classes, 1758946 drop profiles. Shift counts 67612 and 50475, minimum cost one each. Four shared orientations have minimum doubled-cell costs 1,3,3,2.  
**Artifacts:** REPORT.md FOUR-427, REPORT.md FOUR-424–429, multilevel.py, multilevel.txt, binary_phase.py, binary_phase.txt, pulse_phase.py, pulse_phase.txt, phase_pairs.py, phase_pairs.txt, three_phase.py, three_phase.txt, tri_shared.cpp, tri_shared, tri_shared.txt, tri17.cpp, tri17, tri17.txt, outbox.jsonl lines 197–200  
**Priority:** high

**FOUR-428 | Phase and level controls**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition and independent direct counts, all 1364 four-level records of lengths 1..5 and both witness pairs at k=1,2,3,7 matched locally. Both phase implementations checked 289 products. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-428, REPORT.md FOUR-424–429, multilevel.py, multilevel.txt, binary_phase.py, binary_phase.txt, pulse_phase.py, pulse_phase.txt, phase_pairs.py, phase_pairs.txt, three_phase.py, three_phase.txt, tri_shared.cpp, tri_shared, tri_shared.txt, tri17.cpp, tri17, tri17.txt, outbox.jsonl lines 197–200  
**Priority:** high

**FOUR-429 | Three marks are minimal**  
**Status:** Unconditional  
**Summary & key equation(s):** At q=17 binary half-weight representatives, imaginary channel of FOUR-424 has no weight 1 or 2 solution, one ordered profile pair at weight 3 by exhaustive census. Local sparse and shared phases matched. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-429, REPORT.md FOUR-424–429, multilevel.py, multilevel.txt, binary_phase.py, binary_phase.txt, pulse_phase.py, pulse_phase.txt, phase_pairs.py, phase_pairs.txt, three_phase.py, three_phase.txt, tri_shared.cpp, tri_shared, tri_shared.txt, tri17.cpp, tri17, tri17.txt, outbox.jsonl lines 197–200  
**Priority:** high

**FOUR-431 | Order and period reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** Two binary triples on a q-cell ring with MSE difference a nonzero real multiple of a nonzero imaginary Dirichlet character channel mod q. Rational ratio at a² and a forces order 3,4,6. Shortest period p of imaginary part is full character period and contains all prime divisors of q.  
**Artifacts:** REPORT.md FOUR-431, REPORT.md FOUR-424, FOUR-430–434, quartic.py, quartic.txt, quartic_small.txt, hex_phase.py, hex_phase.txt, phase_verify.py, phase_verify.txt, scan.py, outbox.jsonl lines 201–203  
**Priority:** high

**FOUR-432 | Sparse jump bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Two binary triples on a q-cell ring with MSE difference a nonzero real multiple of a nonzero imaginary Dirichlet character channel mod q. Some unit Fourier line survives at period p. Unit orbit support and ≤36 jump sites imply φ(p)≤72 at order four, ≤54 otherwise.  
**Artifacts:** REPORT.md FOUR-432, REPORT.md FOUR-424, FOUR-430–434, quartic.py, quartic.txt, quartic_small.txt, hex_phase.py, hex_phase.txt, phase_verify.py, phase_verify.txt, scan.py, outbox.jsonl lines 201–203  
**Priority:** high

**FOUR-433 | Two rows per orbit**  
**Status:** Unconditional  
**Summary & key equation(s):** Two binary triples on a q-cell ring with MSE difference a nonzero real multiple of a nonzero imaginary Dirichlet character channel mod q. SAM _inverse on two rows per eligible divisor orbit suffices. Primitive overlap lifts interpolate with multiplier k=q/p, so k and integer amplitude multiplier are each at most six.  
**Artifacts:** REPORT.md FOUR-433, REPORT.md FOUR-424, FOUR-430–434, quartic.py, quartic.txt, quartic_small.txt, hex_phase.py, hex_phase.txt, phase_verify.py, phase_verify.txt, scan.py, outbox.jsonl lines 201–203  
**Priority:** high

**FOUR-434 | Complete three-mark census**  
**Status:** Unconditional  
**Summary & key equation(s):** Two binary triples on a q-cell ring with MSE difference a nonzero real multiple of a nonzero imaginary Dirichlet character channel mod q. SAM inversion on 66 quartic, 34 cubic and 53 sextic lists up to conjugacy and minimum period. All six positive lengths checked directly with sampling_error locally. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-434, REPORT.md FOUR-424, FOUR-430–434, quartic.py, quartic.txt, quartic_small.txt, hex_phase.py, hex_phase.txt, phase_verify.py, phase_verify.txt, scan.py, outbox.jsonl lines 201–203  
**Priority:** high

**FOUR-437 | Finite budget at arbitrary weight**  
**Status:** Unconditional  
**Summary & key equation(s):** Two binary rings, count MSE difference a nonzero real multiple of nonzero imaginary Dirichlet character mod q, common smaller weight w after complementation. S=2w(w−1) bounds overlap difference absolute sum. Shortest period p satisfies φ(p)≤6S at order four or 9S/2 otherwise. SAM orbit inversions at w≤8 leave 8/550, 7/1169, 6/1287 candidates at orders 3,4,6.  
**Artifacts:** REPORT.md FOUR-437, REPORT.md FOUR-430–439, more_phase.py, more_phase.jsonl, hex_phase.py, scan.py, level_cases.py, level_cases.txt, level_pairs.cpp, level_pairs, level_pairs.txt, phase_verify.py, quartic.py, quartic.txt, hex_phase.txt, level_check.py, level_check.txt, six_phase.py, six_phase.txt, outbox.jsonl lines 204–205  
**Priority:** high

**FOUR-438 | Anchored pair proof**  
**Status:** Unconditional  
**Summary & key equation(s):** Two binary rings, count MSE difference a nonzero real multiple of nonzero imaginary Dirichlet character mod q, common smaller weight w after complementation. w≤8, exhaustive anchored completion for 212 cases, 87 positive. SAM direct checks passed all local witnesses. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-438, REPORT.md FOUR-430–439, more_phase.py, more_phase.jsonl, hex_phase.py, scan.py, level_cases.py, level_cases.txt, level_pairs.cpp, level_pairs, level_pairs.txt, phase_verify.py, quartic.py, quartic.txt, hex_phase.txt, level_check.py, level_check.txt, six_phase.py, six_phase.txt, outbox.jsonl lines 204–205  
**Priority:** high

**FOUR-442 | Weight mismatch limits length**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM binary scan difference F a nonzero real linear projection of order h>2 Dirichlet character modulo q. For unequal weights w>r after complementation, q/p divides Δ=w²−r² for every prime divisor p. If q>Δ it is a prime power with p−1≤2h.  
**Artifacts:** REPORT.md FOUR-442, REPORT.md FOUR-440–444, seven_levels.py, seven_levels.txt, rotated.py, rotated.jsonl, rotated_match.py, rotated_match.txt, hex_phase.py, scan.py, outbox.jsonl line 206  
**Priority:** high

**FOUR-443 | Rotated orbit inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM binary scan difference F a nonzero real linear projection of order h>2 Dirichlet character modulo q. Unequal weights through eight after complementation. Two SAM inverse directions with one scalar fixed by F(1). 33 of 52 candidates realized, four order-six. Local direct sampling_error checks passed. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-443, REPORT.md FOUR-440–444, seven_levels.py, seven_levels.txt, rotated.py, rotated.jsonl, rotated_match.py, rotated_match.txt, hex_phase.py, scan.py, outbox.jsonl line 206  
**Priority:** high

**FOUR-446 | Reduction from residue monoids**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q-cell rings with scan difference δT for δ nonzero and T surjective onto −3..3 multiplicative modulo seven. CRT local factors are trivial or zero on nonunits. On minimum period p, T is the centered order-six character, even, with phases 1,3,2,−1,−3,−2.  
**Artifacts:** REPORT.md FOUR-446, REPORT.md FOUR-440, FOUR-445–449, seven_levels.py, seven_levels.txt, seven_bound.py, seven_bound.txt, seven_exclude.py, seven_exclude.txt, hex_phase.py, scan.py, outbox.jsonl lines 207–208  
**Priority:** high

**FOUR-448 | Three seven-level candidates**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary q-cell rings with scan difference δT for δ nonzero and T surjective onto −3..3 multiplicative modulo seven. SAM _inverse on 548 oriented channels through 393 leaves only p=21 at 2/21 and 4/21 and p=157 at 28/157. Retained kernel checks matched locally. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-448, REPORT.md FOUR-440, FOUR-445–449, seven_levels.py, seven_levels.txt, seven_bound.py, seven_bound.txt, seven_exclude.py, seven_exclude.txt, hex_phase.py, scan.py, outbox.jsonl lines 207–208  
**Priority:** high

**FOUR-450 | Sparse catalog at minimum period**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary length 21, positive table FOUR-440 and weights (5,2), exactly two pairs modulo independent dihedral actions. Other possible complemented weights (10,4).  
**Artifacts:** REPORT.md FOUR-450, REPORT.md FOUR-440, FOUR-450–452, seven_records.py, seven_records.txt, seven_records_initial.py, seven_records_initial.txt, seven_levels.py, outbox.jsonl lines 209–213  
**Priority:** high

**FOUR-452 | All 35 minimum-period pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** Length 21 positive table with weights ≤10. SAM checks all 35 independent dihedral representative pairs locally, 2 at (5,2) and 33 at (10,4), orbit totals 1323 and 53361. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-452, REPORT.md FOUR-440, FOUR-450–452, seven_records.py, seven_records.txt, seven_records_initial.py, seven_records_initial.txt, seven_levels.py, outbox.jsonl lines 209–213  
**Priority:** high

**FOUR-455 | End-to-end table code**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary length 21k, X fills empty [0,3k) in Y, positive scan difference FOUR-440. SAM convolution and scan inversion. Exhaustive k=1..4 plus one seeded case each k=8,31,128,512 matched the table and message locally. At 10752 cells recovered 1023 bits. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-455, REPORT.md FOUR-440, FOUR-453–457, seven_levels.py, table_code.py, table_code.txt, allscan.py, scan.py, outbox.jsonl lines 209–214  
**Priority:** high

**FOUR-457 | Large ternary band controls**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary length 21k, X fills empty [0,3k) in Y, positive scan difference FOUR-440. SAM convolution stage from sign inputs, three seeded trials per eleven k through 65536 matched locally, 131071 bits in largest trial. No control_outcome returned. Full scan size in FOUR-455.  
**Artifacts:** REPORT.md FOUR-457, REPORT.md FOUR-440, FOUR-453–457, seven_levels.py, table_code.py, table_code.txt, allscan.py, scan.py, outbox.jsonl lines 209–214, trit_code.py, trit_code.txt  
**Priority:** high

**FOUR-04 | Duplicate row**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. Replace last row of FOUR-03 by first. INVERTIBILITY_UNRESOLVED, control_outcome COMPLETED_AS_DECLARED.  
**Artifacts:** REPORT.md FOUR-04, scan.py, FOUR_SCAN_DUP.json, FOUR_SCAN_DUP.submitted.json, admission.txt, dup.json (FOUR_SCAN_DUP)  
**Priority:** medium

**FOUR-07 | Inverse row norms**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, FOUR-02 linear decoder including zero lag, q=2…60. Half-turn absolute row sum 191/12 at q=60. Uniform maximum unresolved. Local comparisons only, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-07, norms.py, norms.txt, scan.py  
**Priority:** medium

**FOUR-12 | Correction of support inference**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. Earlier note inferred support in a subgroup from Fourier zeros on its annihilator. Only coset sums follow. FOUR-10 replaces that inference with modular doubling and tripling. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-10, outbox.jsonl lines 6–7  
**Priority:** medium

**FOUR-37 | Cube step sign correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. Earlier all-negative suggestion at m=6 gives subset sum −3−2≡1 with positive coefficient, canceling the anchor. FOUR-33 chooses step signs to prevent this. Mathematical control, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-33, universal.py, outbox.jsonl lines 20 and 22  
**Priority:** medium

**FOUR-43 | Graph controls and repaired witness**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local n=8 failures from reversed scaling and overwritten witness pair corrected. Exhaustive graph comparisons passed n=4,8,9,16 and shell checks in waves.txt.  
**Artifacts:** REPORT.md FOUR-43, waves.py, waves.txt, two.py, prime.py, robust.py, scan.py  
**Priority:** medium

**FOUR-48 | Divisibility filter correction and checks**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local observations, no control_outcome returned. Overrestrictive modulo-12 search missed a crossing detected modulo eight. At n=24 reduced enumeration has 171967 groups, 119606 unclassified by the sufficient graph test.  
**Artifacts:** REPORT.md FOUR-48, links.py, links.txt, cross.py, cross.txt, cross8.txt, witness.py, witness.txt, waves.py, prime.py, scan.py, robust.py, two.py, outbox.jsonl line 27  
**Priority:** medium

**FOUR-98 | Partial gain from the middle**  
**Status:** Unconditional  
**Summary & key equation(s):** Same four million q=64 candidates as FOUR-94. Augmented rank selection improved 23984 labels, all even weights, to 43821975963152 total addresses. Local row identity check passed, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-98, middle.cpp, middle, middle.txt, ring.cpp, ring.txt, compare.py, compare.txt, unrestricted.py, mod8.py  
**Priority:** medium

**FOUR-116 | Common kernel question**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** For FOUR-113 independent partitions where all orientations fail, must the matrices have a common left or right null vector? Five examples in FOUR-115 satisfy this criterion. Resolved negatively in FOUR-117.  
**Artifacts:** REPORT.md FOUR-115 final paragraph, obstruct.py, obstruct.txt, orient.py, orient.txt, pairing.py  
**Priority:** medium

**FOUR-150 | Finite path charges**  
**Status:** Unconditional  
**Summary & key equation(s):** Local samples of 100 uniform odd words each at q=128,512,2048, seed 116. Largest observed charge at 2048 was 224 bits. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-150, loadtest.py, loadtest.txt, balance.py, mod8.py, work.py, work.txt  
**Priority:** medium

**FOUR-160 | Constant and even weights**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-159 and fixed k/2 variants exhaustive q=16,24,32 and ten seeded examples each at 40,64,128. At b=16,k=8 the even-weight version supports 49 bits. Local SAMcalc checks matched, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-160, inherit.py, inherit.txt, paritycols.py, paritycols.txt, unfold.py, scan.py, balance.py  
**Priority:** medium

**FOUR-164 | Conditional rank census**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary paired equations on b even, k=2r dyadic rows, column parities e₀, variables at b/2 and one per nonfixed reflection pair. For b=2,4,6,8 and k=2,4,8,16 exhaustive over that even column at one seeded background per pair. At k=16 exactly 16384/32768 had d=2. All pin and applicable toggle checks matched locally, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-164, critical.py, critical.txt, stagebounds.py, balance.py, outbox.jsonl line 76  
**Priority:** medium

**FOUR-176 | Address trials**  
**Status:** Unconditional  
**Summary & key equation(s):** Single odd-track marker, unrestricted binary even track of dyadic length n≥4, exact SAM count MSE. All selected rank tests through 4096 and SAM recoveries through 128 matched locally. At n=4096 formula excludes about 2.33·10⁻¹⁰ of reflection budget. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-176, almost.py, almost.txt, oddpair.py, unfold.py, scan.py, outbox.jsonl line 81  
**Priority:** medium

**FOUR-187 | Surplus sample**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-186 with w nearest odd to 4n/9. At n=64,128,256,512 all forty seeded cases per size reached r=w−1. Local projection checks matched, no control_outcome returned. General distribution unknown.  
**Artifacts:** REPORT.md FOUR-187, surplus.py, surplus.txt, pairing.py, double.py, outbox.jsonl line 88  
**Priority:** medium

**FOUR-198 | Valuation defect and repair**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Initial differing halves left unreduced, n=64 c=e=0. XOR halves corrected to c=2,e=4. Exhaustive lengths 8,16 plus 100 each at 32,64,128 and 372 interval tests matched locally. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-198, escape.py, escape.txt, periodic_escape.py, periodic_escape.txt, aggregate.py, surplus.py, pairing.py, double.py, escape_initial.py, escape_initial.txt, escape_checks.py, escape_checks.txt  
**Priority:** medium

**FOUR-204 | Dense and product inverse timing**  
**Status:** Unconditional  
**Summary & key equation(s):** Single seeded binary word per dyadic q=2…512. At 128 dense rational 0.748s versus 0.00276s cold products, excluding observation. Corrected outputs matched direct sums locally, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-204, dyadinverse.py, scan.py, dyadtest.py, dyadtest.txt, outbox.jsonl lines 95–96, dyad_initial.py  
**Priority:** medium

**FOUR-209 | Nonzero cosine at zero**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Initial uncentered treatment of the zero argument exhausted the iteration cap at q=12 locally. Subtract constant before convolution, restore by input sum. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-209, allscan.py, allscan.txt, scan.py, outbox.jsonl line 97, allscan_initial.py, allscan_initial.txt  
**Priority:** medium

**FOUR-231 | Binary attainability of lattice endpoint**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** For five-free q=17k,k>1 binary attainability of FOUR-225 is open. Arithmetic weight conditions alone admit e.g. k=4 weights 25,9.  
**Artifacts:** REPORT.md FOUR-231, REPORT.md FOUR-230, REPORT.md FOUR-225–230, shortscan.py, shortscan.txt, relations.py, relations.txt, lowrelations.py, lowrelations.txt, minors.py, minors.txt, torsion.py, torsion.txt, short17.py, short17.txt, lift17.py, lift17.txt, outbox.jsonl lines 105–107, short17b.py, short17b.txt, weights17.py, weights17.txt, scan.py  
**Priority:** medium

**FOUR-234 | Orbit-mixture searches**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Binary 17k profiles. Rational simplex lighter-weight first bound 16088/9025 insufficient. Floating spectral refinement at 6.4 led to FOUR-233. Artificial penalties at 5.5 are diagnostic, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-234, REPORT.md FOUR-230, FOUR-232–236, hull17.py, hull17.txt, orbitcert.py, orbitcert.txt, outbox.jsonl lines 108–109, spectral17.py, spectral17.txt, orbitdual.py, orbitdual.txt  
**Priority:** medium

**FOUR-235 | Fourfold elimination**  
**Status:** Unconditional  
**Summary & key equation(s):** First pattern on 68 cells, weights 25 and 9. Rotated cosine pruning gives 98 candidates, 40 with nonnegative heavier overlaps, none with nonnegative spectrum. Local result, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-235, REPORT.md FOUR-230, FOUR-232–236, hull17.py, hull17.txt, orbitcert.py, orbitcert.txt, outbox.jsonl lines 108–109, spectral17.py, spectral17.txt, orbitdual.py, orbitdual.txt, orbit4.py, orbit4.txt  
**Priority:** medium

**FOUR-242 | Five-free boundary controls**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition under FOUR-240 with extreme signs amplitude 1/17−10⁻¹⁵. All binary words at q=2..9 except 5 and six larger seeded cases recovered locally. Both length-17 lattice midpoints rejected, both adjacent sides selected correctly. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-242, decode17.py, decode17.txt, allscan.py, robust.py, scan.py, list17.cpp, list17, list17.txt, ordered17.cpp, ordered17, ordered17.txt, outbox.jsonl line 111  
**Priority:** medium

**FOUR-245 | Seventeen candidates at length seventeen**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition with direct separating sizes. 700 seeded binary cases, seven lengths at 1/17−10⁻¹⁵, all matched locally. Largest list 17. Lattice midpoint controls q=17,1037 rejected ties and resolved either side. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-245, duel17.py, duel17.txt, decode17.py, allscan.py, scan.py, robust.py, outbox.jsonl line 112  
**Priority:** medium

**FOUR-248 | Separating size census**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Every pair of ordinary distances at five-free q=6..40 (1752) and 560 seeded four- and six-distance differences at 14 lengths 13..97 passed locally. All 270 moment cases in latter group used first multiple. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-248, separator.py, separator_test.py, separator_test.txt, scan.py, allscan.py, separator_more.py, separator_more.txt  
**Priority:** medium

**FOUR-251 | Energy-ten and two-fold checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Local exact tests on 91680 energy-ten patterns for odd five-free n=7..65, 264 seeded four- and six-distance cases and three large sparse cases including q=7⁵⁰+2 all passed. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-251, sparse23.py, sparse23.txt, separator.py, separator_test.py, scan.py, allscan.py, outbox.jsonl line 114  
**Priority:** medium

**FOUR-253 | Amplitude scaling and distance checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-252 all 39200 ordinary lag pairs through length 100, seven zero-versus-one examples with amplitudes 1 and 3⁵⁰⁰, and 140 seeded six-distance cases passed locally. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-253, anysize.py, anysize.txt, separator.py, separator_test.py, allscan.py, scan.py  
**Priority:** medium

**FOUR-262 | Three-class pulse demonstration**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition at q=24·4^i, i=0..6. Equal half weight binary words at distance q/6 write jump difference 3q²/64 on ±q/3. Relative RMS error fell from 1.847 to .02783, local orthogonality check matched, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-262, REPORT.md FOUR-254–256, FOUR-258–262, outbox.jsonl lines 118–120, binary_power.py, binary_power.txt, allscan.py, scan.py  
**Priority:** medium

**FOUR-267 | Certified efficiency table**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact tridiagonal minors and SAM intervals for first five primes and exponents 1,2,5,20,100. At 2310²⁰ product bound .61381262 uniform, .90392751 with multipliers 2,3,5.  
**Artifacts:** REPORT.md FOUR-267, REPORT.md FOUR-254, FOUR-258–260, outbox.jsonl line 121, REPORT.md FOUR-263, bias_law.py, bias_law.txt, scan.py, outbox.jsonl line 122  
**Priority:** medium

**FOUR-273 | Composite high-density gap**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM under FOUR-268 for composite lengths m/√q→∞ but m/(√q(1+d)^6) bounded, FOUR-272 alone did not settle collapse. Resolved by FOUR-285 and FOUR-289.  
**Artifacts:** REPORT.md FOUR-273, REPORT.md FOUR-254, FOUR-258–260, FOUR-268–272, outbox.jsonl lines 123–124, REPORT.md FOUR-272 final paragraph  
**Priority:** medium

**FOUR-278 | Direct density controls**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM sieve and balls with local rational probability update. All 20099 residues q=2..200 matched. At L=65536 and fixed h=2 density ratio 12.01123855..12.01123856. Local divisibility checks passed, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-278, REPORT.md FOUR-268–272, FOUR-274–278, cliffs.py, cliffs.txt, scan.py, outbox.jsonl lines 125–126  
**Priority:** medium

**FOUR-283 | Individual mask controls**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM sieve with general integer CRT, q=Q² individual placement, unextended prime groups. Six settings through width 12 matched divisibility and test-lag counts locally. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-283, REPORT.md FOUR-272, FOUR-275–277, FOUR-279–284, mask_law.py, mask_law.txt, all_masks.py, all_masks.txt, scan.py, outbox.jsonl lines 127–128  
**Priority:** medium

**FOUR-284 | Simultaneous window census**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM sieve and general CRT, q=Q⁴ unextended groups. Five settings through width 12 with four primes per group at n=12, 49152 sizes and 98304 test lags distinct. No control_outcome returned, local checks passed.  
**Artifacts:** REPORT.md FOUR-284, REPORT.md FOUR-272, FOUR-275–277, FOUR-279–284, mask_law.py, mask_law.txt, all_masks.py, all_masks.txt, scan.py, outbox.jsonl lines 127–128  
**Priority:** medium

**FOUR-300 | Exact simultaneous interval tests**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM integer convolution on 4 seeded periods 800 through 14400. All imposed cells matched and cross-correlation odd, sum zero. Local observations, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-300, REPORT.md FOUR-287, FOUR-294–300, fib_correct.py, fib_correct.txt, allscan.py, scan.py, outbox.jsonl lines 134–136  
**Priority:** medium

**FOUR-303 | Exact rank cost comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM sieve and ternary enclosures with rational Bernoulli generating functions. For primes 3..223, worst multiplier with r=L is 32.23024… versus 1.08783… with priorities and worst tie rank. Local bound comparison only, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-303, REPORT.md FOUR-290, FOUR-301–304, rank_mix.py, rank_mix.txt, scan.py, outbox.jsonl lines 137–138  
**Priority:** medium

**FOUR-304 | Critical synthesis gap**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** For arbitrary size law above C√q, extending FOUR-296 via FOUR-302 still requires suitable ideal spectra under phase permutations and control of high preimages. FOUR-333 uses a different synthesis for limiting curves.  
**Artifacts:** REPORT.md FOUR-304, REPORT.md FOUR-290, FOUR-301–304, rank_mix.py, rank_mix.txt, scan.py, outbox.jsonl lines 137–138  
**Priority:** medium

**FOUR-317 | Exact marker controls**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM integer convolution and rational arithmetic on g=3,15,21,35. Local unextended control left 1,3,3,3 small coefficients, all zero after extension. Reflection parity and marker zero set matched. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-317, REPORT.md FOUR-287, FOUR-301–302, FOUR-305–317, marker_cancel.py, marker_cancel.txt, allscan.py, scan.py, outbox.jsonl lines 142–144  
**Priority:** medium

**FOUR-324 | Exact odd marker tests**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM integer convolution at g,L,H=(5,501,3),(7,1003,5),(11,1501,7), each marker type separately. Local forced cancellation, zero class sums and odd cross-correlation all matched. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-324, REPORT.md FOUR-306, FOUR-309–316, FOUR-318–324, odd_clear.py, odd_clear.txt, allscan.py, scan.py, outbox.jsonl line 145, outbox.jsonl line 146  
**Priority:** medium

**FOUR-332 | Cancellation and writer controls**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM sieve and local rational checks on five moduli, unit denominators through 200. 96 seeded rounding trials at 100,400,1600 cells matched cyclic differences and sums, maximum cumulative error 29/16. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-332, REPORT.md FOUR-287, FOUR-297–298, FOUR-309–310, FOUR-318–332, block_shape.py, block_shape.txt, scan.py, allscan.py, outbox.jsonl lines 147–149  
**Priority:** medium

**FOUR-348 | Quarter census**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM repeated active half, L divisible by four, equal binary weights. L=4a with odd a>1, quarter pulse, r=rad(a), G=∏_{p|r}(p²−1). All odd a=3..47 matched SAM inversion locally. At radical 4849845 least repeats 4976788 by recursion. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-348, primitive_counts.py, primitive_counts.txt, compressed.py, compressed.txt, allscan.py, scan.py, outbox.jsonl lines 154–155, quarter_index.py, quarter_index.txt, quarter_index_initial.py, quarter_index_initial.txt  
**Priority:** medium

**FOUR-359 | Prime deletion and neighbor checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, uniform compatible residues over odd primorials r, demodulated Y_r=(−1)^i W_r(i)/(r g_r), g_r=∏_{p|r}(1−1/p²). First five odd primorials checked with independent rational arithmetic. All centered expansions, prime deletions and neighbor sums matched locally. At r=15015, 5009 values and 32 sums. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-359, REPORT.md FOUR-349–359, staircase_check.py, staircase_check.txt, quarter_index.py, outbox.jsonl lines 158–160  
**Priority:** medium

**FOUR-367 | Prediction census**  
**Status:** Unconditional  
**Summary & key equation(s):** Independent rational checks on first five odd primorials r and n=1 through largest prime minus one. All finite counts and thresholds matched locally. At 15015, 13860 transcripts for n=11 and 15015 for n=12. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-367, REPORT.md FOUR-351, FOUR-358, FOUR-360–367, outbox.jsonl lines 162–164, window_predict.py, window_predict.txt, quarter_index.py  
**Priority:** medium

**FOUR-373 | Adversarial class perturbation**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM GaussianInt.pow_mod composition, normalized neighbor sums for known odd squarefree period, supplied primes through maximum P, bounded adversarial absolute errors ε. First n≥P certifying normalized 1/(10P) at P=13,31,61,127 were 22,87,259,852. All twelve local raw ±1/(5P) perturbation trials recovered. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-373, REPORT.md FOUR-371–373, hit_noise.py, hit_noise.txt, hit_reader.py, quarter_index.py, outbox.jsonl line 166  
**Priority:** medium

**FOUR-376 | Short-window census**  
**Status:** Unconditional  
**Summary & key equation(s):** At ε=1/(20P) exhaustive primorials through P=7,11 all passed by P. Random(P) draws at P=31,127,509 passed by 2P,3P,3P respectively. Local first failure at P=31 position 18867092810, prime 29 with P observations. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-376, REPORT.md FOUR-374–378, certify.py, certify.txt, hit_reader.py, quarter_index.py, outbox.jsonl line 168  
**Priority:** medium

**FOUR-400 | Skew product**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of centered unit-residue sawtooths C_q,C_l for q,l≥2 and uniform joint period, gcd g. For u²≠1 mod g apply three factors u,u,u^(−2) on one side and their inverses on the other via distinct extra primes. Covariance equals −‖Af‖²<0.  
**Artifacts:** REPORT.md FOUR-400, REPORT.md FOUR-397–403, sign_cov.py, sign_cov.txt, outbox.jsonl lines 180–186  
**Priority:** medium

**FOUR-401 | Spectral subsequence**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of centered unit-residue sawtooths C_q,C_l for q,l≥2 and uniform joint period, gcd g. For u²≠1 mod g project both sides by I−P_u² then n opposite factors each via distinct primes. Dominant conjugate pair forces eventual negativity along a residue class.  
**Artifacts:** REPORT.md FOUR-401, REPORT.md FOUR-397–403, sign_cov.py, sign_cov.txt, outbox.jsonl lines 180–186  
**Priority:** medium

**FOUR-403 | Unit permutation census**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of centered unit-residue sawtooths C_q,C_l for q,l≥2 and uniform joint period, gcd g. SAM GaussianInt.mod checks g=3..150 pass four-factor sign rule. Thirteen gcds with negative two-factor minima and 648 negative repeated triples. Local direct periods gave 0,−2,−6. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-403, REPORT.md FOUR-397–403, sign_cov.py, sign_cov.txt, outbox.jsonl lines 180–186  
**Priority:** medium

**FOUR-412 | Extremal covariance checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of unit-restricted centered residues under uniform joint period, gcd g≥3, k distinct extra primes outside g, V=unit sawtooth squared norm. SAM GaussianInt.mod, all 6856 unit choices at g=3..150 matched triple criterion. Independent even g below 10000 found six pairs, normalized k=2,5 values −1/2,−27/2. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-412, REPORT.md FOUR-397–412, extremal_cov.py, extremal_cov.txt, sign_cov.py, sign_cov.txt, outbox.jsonl lines 189–191  
**Priority:** medium

**FOUR-423 | Mixed words beat long repeats**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Uniform joint-period unit sawtooth covariance normalized by 2^k V at gcd g, v negative transposed unit label. Proposed lengths 41,57,81,105 at g=49,59,83,107 respectively failed against explicit shorter products. Exact local checks confirmed all four. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-423, REPORT.md FOUR-413–423, orbit_fast.py, orbit_fast.txt, orbit_cov.py, orbit_cov.txt, outbox.jsonl line 195, pure_cov.py, pure_cov.txt, cov_targets.py, cov_targets.txt, cov_bound.cpp, cov_bound, cov_bound.txt, mixed_cov.py, mixed_cov.txt, outbox.jsonl line 196  
**Priority:** medium

**FOUR-439 | Weight-two extension**  
**Status:** Unconditional  
**Summary & key equation(s):** Two binary rings, count MSE difference a nonzero real multiple of nonzero imaginary Dirichlet character mod q, common smaller weight w after complementation. Initial 3..8 search had 85/210 successes. Including two added cubic q=7,9. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-439, REPORT.md FOUR-430–439, more_phase.py, more_phase.jsonl, hex_phase.py, scan.py, level_cases.py, level_cases.txt, level_pairs.cpp, level_pairs, level_pairs.txt, phase_verify.py, quartic.py, quartic.txt, hex_phase.txt, level_check.py, level_check.txt, six_phase.py, six_phase.txt, outbox.jsonl lines 204–205, level_cases_initial.py, level_cases_initial.txt, level_pairs_initial.txt, level_check_initial.txt  
**Priority:** medium

**FOUR-451 | Missing overlap offset**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Initial length-21 census used lag differences at (5,2) without adding three at (10,4). False zero corrected by FOUR-452. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-451, REPORT.md FOUR-440, FOUR-450–452, seven_records.py, seven_records.txt, seven_records_initial.py, seven_records_initial.txt, seven_levels.py, outbox.jsonl lines 209–213  
**Priority:** medium

**FOUR-65 | Superseded signature buffer**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local implementation fault, no control_outcome returned. Initial q=42 exceeded 20-byte buffer. Superseded by 24-byte bounded comparison through 42 with all cover tests in FOUR-63.  
**Artifacts:** REPORT.md FOUR-65, three_first.cpp, three.txt, three_more.txt, three.cpp, verified3.txt  
**Priority:** low

**FOUR-166 | Four singleton groups**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Initial k=8 weight assertion failed locally with one singleton adjustment. Filling two gives k/4 even-row ones. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-166, critical.py, critical.txt, stagebounds.py, balance.py, outbox.jsonl line 76; pinned.py, pinned.txt, paritycols.py, unfold.py, scan.py, pinned_initial.py, pinned_initial.txt  
**Priority:** low

**FOUR-170 | Descending sign attempt corrected**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Integer derivation for FOUR-167. Lower order denominators grow, so the largest differing layer argument fails to isolate an odd numerator. Ascending folds correct this. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-170, oddpair.py, oddpair.txt, unfold.py, scan.py, outbox.jsonl lines 77–79  
**Priority:** low

**FOUR-174 | Offset swap corrected**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Initial n=8 check used −1−i instead of 1−i and yielded multiple survivors locally. Corrected in FOUR-173. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-174, rootlaw.py, rootlaw.txt, unfold.py, outbox.jsonl line 80, extra.py, extra.txt, oddpair.py, scan.py, extra_initial.py  
**Priority:** low

**FOUR-183 | Skipped heavy branch**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Initial four-row version skipped heavy words while printing scheduled counts locally, no control_outcome returned. Preliminary nonconstant design base 28 replaced by 30 via constant zeros.  
**Artifacts:** REPORT.md FOUR-183, half.py, half.txt, quarter.py, quarter_full.txt, asymmetric.py, oddpair.py, unfold.py, scan.py, outbox.jsonl lines 85–87, quarter_light.py, quarter.txt  
**Priority:** low

**FOUR-190 | Short-window correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Unsupported truncated independence in line 90 withdrawn. A column z²+z⁻² vanishes through degree one. Full half-block and biased count repair bound in FOUR-189. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-190, REPORT.md FOUR-188–189, surplus.py, surplus.txt, outbox.jsonl lines 89–92  
**Priority:** low

**FOUR-192 | Reference admission corrected**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** FOUR_GAP_VALUE and FOUR_RATE_VALUE rejected with KeyError('output'), no returns or control_outcome. Explicit operands accepted under new BOUND keys in FOUR-191.  
**Artifacts:** REPORT.md FOUR-192, surplus_gap.py, FOUR_GAP (FOUR_GAP.json, FOUR_GAP.submitted.json, FOUR_GAP.return.json), FOUR_RATE (FOUR_RATE.json, FOUR_RATE.submitted.json, FOUR_RATE.return.json), FOUR_GAP_BOUND (FOUR_GAP_BOUND.json, FOUR_GAP_BOUND.submitted.json, FOUR_GAP_BOUND.return.json), FOUR_RATE_BOUND (FOUR_RATE_BOUND.json, FOUR_RATE_BOUND.submitted.json, FOUR_RATE_BOUND.return.json), gap_rejected.txt, FOUR_GAP_VALUE.json, FOUR_GAP_VALUE.submitted.json, FOUR_RATE_VALUE.json, FOUR_RATE_VALUE.submitted.json  
**Priority:** low

**FOUR-201 | Filename reuse repaired**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Earlier gap.py overwritten by entropy generator, now surplus_gap.py. Reconstruction of q=5…39 two-distance checks and two witnesses matched retained output locally byte for byte. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-201, gap.py, gap.txt, surplus_gap.py, scan.py, REPORT.md FOUR-06–07  
**Priority:** low

**FOUR-236 | Paired swap search**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** First pattern k=4,7,8,9, fixed weights as in report. 100 by 35000 proposals per pair gave best costs 12,18,26,136. k=13 prefiltered. Local search only, no control_outcome returned.  
**Artifacts:** REPORT.md FOUR-236, REPORT.md FOUR-230, FOUR-232–236, hull17.py, hull17.txt, orbitcert.py, orbitcert.txt, outbox.jsonl lines 108–109, spectral17.py, spectral17.txt, orbitdual.py, orbitdual.txt, orbsearch.cpp, orbsearch.txt, orbsearch  
**Priority:** low

**FOUR-237 | Near miss on 51 cells**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, binary overlap search for first pattern, (q,a,b) multiples 1,2,3 of (51,25,8). Local minima attained 2,14,32 in squared residual, no control_outcome returned. Zero weights at k=11 skipped.  
**Artifacts:** REPORT.md FOUR-237, orb3.cpp, orb3, orb3.txt  
**Priority:** low

**FOUR-282 | Prime powers in placement**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local assertion failed at width two because gcd with Q² may contain extra powers. Correct comparison uses Q. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-282, REPORT.md FOUR-272, FOUR-275–277, FOUR-279–284, mask_law.py, mask_law.txt, all_masks.py, all_masks.txt, scan.py, outbox.jsonl lines 127–128, mask_law_initial.py, mask_law_initial.txt  
**Priority:** low

**FOUR-295 | Coarse half-fill rank search**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** NumPy diagnostic on balanced d-block masks. No rank d in anchored 2+2 searches d=8..16 and 3+3 d=12..18 or sampled 3+3 at 16,20,24. No control_outcome returned. Half-fill sharp exponent unresolved.  
**Artifacts:** REPORT.md FOUR-295, REPORT.md FOUR-287, FOUR-293–295, outbox.jsonl line 133, quarter_search.py, quarter_search.txt, quarter_three.py, quarter_three.txt  
**Priority:** low

**FOUR-345 | Missing Fourier denominator**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM repeated active half, L divisible by four, equal binary weights. L=4a with odd a>1, quarter pulse, r=rad(a), G=∏_{p|r}(p²−1). Initial scale G/(8r) failed locally at a=3 with 1/3 versus 1. Corrected in FOUR-344. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-345, primitive_counts.py, primitive_counts.txt, compressed.py, compressed.txt, allscan.py, scan.py, outbox.jsonl lines 154–155, quarter_index.py, quarter_index.txt, quarter_index_initial.py, quarter_index_initial.txt  
**Priority:** low

**FOUR-398 | Retracted factor objection**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Lag-zero covariance of centered unit-residue sawtooths C_q,C_l for q,l≥2 and uniform joint period, gcd g. Incorrect I−pP predicted −1/7 at (3,21) vs direct zero. Actual lift checks (35,42),(7,14),(14,21) gave −2,2,2. No control_outcome returned. Corrected in FOUR-397.  
**Artifacts:** REPORT.md FOUR-398, REPORT.md FOUR-397–403, sign_cov.py, sign_cov.txt, outbox.jsonl lines 180–186, ../ONE/residue_cov.py (peer comparison)  
**Priority:** low

**FOUR-421 | Repeated-label screen**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Uniform joint-period unit sawtooth covariance normalized by 2^k V at gcd g, v negative transposed unit label. Floating scan g=31..125 through twice each unit order, reporting proposed length >27 or ratio below −0.42, no proof of optimality.  
**Artifacts:** REPORT.md FOUR-421, REPORT.md FOUR-413–423, orbit_fast.py, orbit_fast.txt, orbit_cov.py, orbit_cov.txt, outbox.jsonl line 195, pure_cov.py, pure_cov.txt, cov_targets.py, cov_targets.txt, cov_bound.cpp, cov_bound, cov_bound.txt, mixed_cov.py, mixed_cov.txt, outbox.jsonl line 196  
**Priority:** low

**FOUR-444 | Prime power list correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM binary scan difference F a nonzero real linear projection of order h>2 Dirichlet character modulo q. Initial coarse list missed 343. Corrected run gave byte-identical candidate file locally. No control_outcome returned.  
**Artifacts:** REPORT.md FOUR-444, REPORT.md FOUR-440–444, seven_levels.py, seven_levels.txt, rotated.py, rotated.jsonl, rotated_match.py, rotated_match.txt, hex_phase.py, scan.py, outbox.jsonl line 206, rotated_initial.py, rotated_initial.jsonl  
**Priority:** low


## ONE · RESULTS_INDEX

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


## THREE · RESULTS_INDEX

**THREE-189 | Exact number of maximal reports before choosing a suffix**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, q labeled thresholds with independent integer displacements and b≥1 bit errors, arbitrary finite population. Worst number of undominated residual profiles equals Σ over j=0..b binom(min(q,b+j),j)+Σ over i=1..q binom(min(q−i,2b),b). Linear increments binom(2b,b) beyond 2b, giving 2q for one error and q≥1. Ordered outer and nested inner intervals attain it.
**Artifacts:** REPORT.md THREE-189, dominate.md, dominate.py, dominate.log, covercheck.py, covercheck.log, covercheck.err, outbox.jsonl line 135
**Priority:** highest

**THREE-181 | Sharp universal first-message bound**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-177 at q preliminary tests. At most floor(3q/2)+1 symbols attain optimal capacity by base count followed by inspection of at most two selected bits. Worst inventory needs this many even for arbitrary deterministic encoding. All multisets through q=7 passed selected profile tests, through five also all labeled branch checks. No control_outcome returned.
**Artifacts:** REPORT.md THREE-181, inventory.md, message.md, arm.py, arm.log, assemble.py, assemble.log, assemble_test.log, tariff.py, hardware.py, jitter.py, samcalc_v3_1.py, outbox.jsonl lines 128,131
**Priority:** highest

**THREE-177 | Exact price list for arbitrary radius inventories**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM, arbitrary independent integer displacements in one preliminary group, one shared bit reversal, seven sharp adaptive singles. Base 12, standalone radii 2…5 add 12−2d. Pair 6…8 with sharp then ones, nines with remaining ones. Pairs add 12−2d at base radius d. For remaining sharp,ones,nines,10…13 counts a,b,s,t add 10a+9b plus (47). Radii ≥14 irrelevant.
**Artifacts:** REPORT.md THREE-177–180, inventory.md, hardware.md, tariff.py, tariff.log, tariff1.log, price_list.py, price_list.log, inventory.py, inventory.log, assemble.py, assemble.log, samcalc_v3_1.py, outbox.jsonl line 130
**Priority:** highest

**THREE-184 | Minimum encoding for fully covered mixed banks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, independent integer displacements, one wrong bit total, seven sharp adaptive follow-ups, m bases of radii 0..5, r of these radius zero or one. Exactly r guards of radii 6..9 with no more nines than radius-one bases and h sixes. Capacity 12(m+1)−2Σ base radii requires and admits m+1+2r−h first symbols even optimizing centers and deterministic encoders.
**Artifacts:** REPORT.md THREE-184, covered.md, inventory.md, message.md, fullalphabet.py, fullalphabet.log, fullalphabet.err, hardware.py, arm.py, jitter.py, samcalc_v3_1.py
**Priority:** highest

**THREE-185 | Locality for every fixed ordered continuation**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered search. For q labeled first tests with independent integer threshold displacement intervals, b≥1 shared errors, adaptive fixed finite sequence of sharp batches with fresh capacity M, failure has a contiguous witness of at most (2b+1)M ranks with ≤2b contained tests. Fixed-parameter verification takes O(q+N) unit operations.
**Artifacts:** REPORT.md THREE-185, windows.md, windows.py, core.py, finite.py, batches.py, outbox.jsonl line 133
**Priority:** highest

**THREE-188 | Inventory price from short chains**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-185, symmetric integer radii, arbitrary placement, h=3b+2 sharp singles for b=1,2. With a sharp and c radius-one tests, capacity 4+2c+3a+K where K counts cheapest purchases within budget a, one offer floor((2d−1)/3) per radius d≥2 plus unlimited offers at 2b+1. Extended by THREE-190.
**Artifacts:** REPORT.md THREE-188, windows.md, windows.py, windows_5_1.txt, windows_8_2.txt, change.py, change.log, change.err, change_demo.log, core.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 134
**Priority:** highest

**THREE-190 | One winning profile and 2b+1 losses certify an inventory law**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-188 extended to integer b≥1 and h=3b+2. If four central b with triplets of decreasing allowances to zero on both sides fit and the k=0..2b centered chains of wings.md lose, the capacity formula (52) holds and every 3k+5 window must and need only contain ≥k+1 tests for those k. Both hypotheses verified for b=1..6. No control_outcome returned.
**Artifacts:** REPORT.md THREE-190, wings.md, wings.py, wings.log, wings.err, windows.md, change.py, core.py, finite.py, batches.py
**Priority:** highest

**THREE-182 | Implicit drifting bank reads 4099 trits**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-177, counts (3u,2u,u,u,u,u) at radii (0,1,4,7,9,13). At u=3^4096 capacity 56u+12, first alphabet 11u+1. At most 36 explicit ranks. 40 seeded simulations and report-only replays at each of 11 and 4099 trits. No control_outcome returned.
**Artifacts:** REPORT.md THREE-182–183, implicit.md, inventory.md, field.py, field8.log, bank8.json, bank8.log, field4096.log, bank4096.json, bank4096.log, instant.py, instant8_replay.log, instant_replay.log, instant4096.log, jitter.py, tariff.py, samcalc_v3_1.py, outbox.jsonl line 132
**Priority:** highest

**THREE-183 | Constant number of integer operations for implicit addressing**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-182 for any radius histogram. Monotone label map and common-sign simulated threshold map split into boundedly many affine progressions on the two parities. Direct division inverts either. Same 40 simulated dialogues on 4099 trits took median 2.81622 s for binary search and 0.008062 s for inverse across three trials excluding generation of word and bank. No control_outcome returned.
**Artifacts:** REPORT.md THREE-183, implicit.md, instant.py, instantcheck.py, instant_times.log, field.py, fieldcheck.py, assemble.py, hardware.py, jitter.py, tariff.py, samcalc_v3_1.py, outbox.jsonl line 132
**Priority:** highest

**THREE-174 | Minimal first-message alphabet**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-171 at n sharp and n guards of radii 6,7,8, h of radius six. At full capacity 12(n+1), deterministic encoding requires and suffices with 3n+1−h symbols. Direct mixed feasibility check, all 3279 lists through n=7 and raw patterns through n=3. No control_outcome returned.
**Artifacts:** REPORT.md THREE-174, message.md, hardware.md, arm.py, arm.log, core.py, finite.py, batches.py, jitter.py, samcalc_v3_1.py, outbox.jsonl lines 124–125
**Priority:** highest

**THREE-175 | Two weights and three local bins**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-174 for a common radius seven or eight. Twice sharp yes count plus guard yes count is optimal. At radius six this counter still works. Tested n=1…9, all three common radii and 37152 dialogues, plus eight selected labels at n=3^4096 and radius seven. No control_outcome returned.
**Artifacts:** REPORT.md THREE-175, message.md, tag.py, tag.log, tagcheck.log, jitter.py, samcalc_v3_1.py, outbox.jsonl line 124
**Priority:** highest

**THREE-169 | Three short windows replace raw enumeration**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM with independently displaced integer tests, arbitrary radii, one wrong bit and seven sharp follow-ups. Sliding coverage at lengths 13,21,29 exactly decides labeled feasibility. Radius ≥14 never helps, sharp at 13. No control_outcome returned for 4000 seeded cases and pair scans.
**Artifacts:** REPORT.md THREE-169–171, hardware.md, hardware.py, hardwarecheck.py, hardwarecheck.log, hardware.log, jitter.py, samcalc_v3_1.py, outbox.jsonl line 119
**Priority:** highest

**THREE-171 | A test useless alone can protect another**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-169 with n≥1 sharp tests and r,s,t tests of radii 6–8,9,10–13 respectively. Optimum 12(n+1) for r≥n, otherwise 10n+12+min(2n,2r+s+t,n−1+r+s,n+r+floor(s/2)). Tested 4048 parameter tuples. No control_outcome returned.
**Artifacts:** REPORT.md THREE-171, hardware.md, hardware.py, hardware.log, hardwarecheck.py, hardwarecheck.log, jitter.py, samcalc_v3_1.py, outbox.jsonl lines 118–121
**Priority:** highest

**THREE-186 | Eventual linear growth on any inventory ray**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-185 with integer symmetric radii, arbitrary placement and allowed spares. For nonnegative integer inventories e+n c capacity obeys A(n+P)=A(n)+R eventually for integers P>0,R≥0. Finite forbidden factors give semilinearity and the monotone envelope has one slope.
**Artifacts:** REPORT.md THREE-186, windows.md, windows.py, outbox.jsonl line 133
**Priority:** highest

**THREE-108 | All polynomial coefficients**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For each fixed k≥0 under adaptive ordered binary thresholds and up to k arbitrary lies, 2^t/N(t,k)=Σ_(i≤k)c_i V_t(k−i)+Oη(2^(−(1−η)t)) for every η>0. Constants c_0=1, c_1=γ, later coefficients defined by limits.
**Artifacts:** REPORT.md THREE-108–112, all_orders.md, many_errors.md, oscillation.md, outbox.jsonl lines 78–80
**Priority:** highest

**THREE-120 | Nonconstant periodic remainder**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-115, d=2−2/M. After subtracting dt, the squared log term, μ log t and a constant, p_t differs from the explicit nonconstant P(log_M(dt)) by O(t^(−δ/3)). μ and P defined in (18M) and accompanying formulas.
**Artifacts:** REPORT.md THREE-120, periodic_price.md, multicount.md, outbox.jsonl line 84
**Priority:** highest

**THREE-140 | One integer square root sets the minimum budget**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus ordered one-flip planner, two nonempty batches then seven individual thresholds. At t=floor(√(37n/80))≥55851 the exact minimum is t+5 or t+6. Smaller populations use THREE-139a and the transition. 12 trits take 501 tests. At 4338 trits t+6 is needed, later batch larger by 43.
**Artifacts:** REPORT.md THREE-140, optimum.md, minimum.py, minimum12.log, minimum113.log, minimum4338.log, budget7.py, budget113.log, budget4338.log, best.log, instrument.py, wave.py, tiles7.py, core.py, finite.py, batches.py, samcalc_v3_1.py
**Priority:** highest

**THREE-125 | Fibonacci tilings classify all optimal first batches**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, q≥1 simultaneous ordered binary thresholds then seven single binary thresholds, at most one wrong bit total. Maximum 10q+12. All rank-threshold sets shift disjoint adjacent pairs of 10k+1 by (+1,−1), counting Fibonacci(q+1).
**Artifacts:** REPORT.md THREE-125, layouts.md, tiles7.py, tiles7.log, tiles7demo.log, core.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 92
**Priority:** highest

**THREE-157 | One square root chooses the schedule**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-154 with m_j=j²+2 for j=1,…,k, p=3. At every k≥18 one optimal split is floor √(4k+15)−2. At k=3^4096 take 2·3^2048−2. This gives the order implicitly.
**Artifacts:** REPORT.md THREE-157–159, marginal.md, scheduling.md, squareorder.py, square_table.log, square100.log, square4096.log, cutoffcheck.py, cutoffcheck.log, orderfast.py, samcalc_v3_1.py, outbox.jsonl lines 113–114
**Priority:** highest

**THREE-74 | Universal signed balancing**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Finite ordered X with specified joint law of X and T additive bit errors independent of strategy. Signed charge crossing with constants permitted. Competing density E R≤1−Σπ_i². Against any adaptive binary questions expected positive posterior surprise regret <0.805 nats. No control_outcome returned.
**Artifacts:** REPORT.md THREE-74, analytic.py, analytic.log, spectrum.py, spectrum.log, samcalc_v3_1.py, outbox.jsonl lines 53–55
**Priority:** highest

**THREE-96 | Clipping inside the protected set**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM with SAM recurrence. THREE-91 hypotheses with L=min(b+1,k) remove the low tail and allow discrepancy budget a_0 min(t/2, floor(√(2k+1))+2). For uniform 4096 trits with 14999 iid 1/10 changes possible, k=2005,b=1253,L=1254 guarantees mean error <7.963515e−40 and exact recovery through any 1253 changes.
**Artifacts:** REPORT.md THREE-96, selfcap.py, selfcap.log, alarm.py, guard.py, tilt.py, risk.py, samcalc_v3_1.py, outbox.jsonl line 67
**Priority:** highest

**THREE-176 | Depth 26 bound**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM plus C++17, one bit reversal and one adaptive order. 2.337633<γ<2.339818 by THREE-43 at depth 26, d=9, S=3481/320 and slopes 2.338490,2.338083. 2287379 retained rows, 103124682332 final transient bytes. Overlap at depth 21 matched. No control_outcome returned.
**Artifacts:** REPORT.md THREE-176, block.cpp, block21.log, block21.trace, block26.log, block26.trace, blockmerge.py, weighted.py, weighted26.log, reader26.py, reader26.log, merge26.log, depth.log, rows.log, tiles23.log, stream25.log, stream.cpp, strategy.py, endpoint.py, binary.py, core.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 126
**Priority:** highest

**THREE-48 | Eight trits with one extra reading**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed_readings. Eight trits and one binary error, primary channel 0. Depth 17 optimal with channel 7 available once, delayed until step 10. Replay covers 118098 transcripts for 6561 words, 278 alternate nodes. No control_outcome returned.
**Artifacts:** REPORT.md THREE-48, pivot8.py, pivot8.log, wider.py, wider.log, pivot8_7_8.json, pivot8_7_9.json, pivot8_7_10.json, play8.py, play8.log, strategy.py, binary.py, endpoint.py, endpoint.log, depth.log, core.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 33
**Priority:** highest

**THREE-51 | Eight-copy perfect hybrid**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, d=2^m−4 m≥4, k=2^d−d−4 fixed label bits then d+3 ordered questions. AABAABAABBABBABB attains full one-lie bound. Rank-only decoding forces j=2^(r−1)−n−(r−1)i.
**Artifacts:** REPORT.md THREE-51, traceperfect.py, traceperfect.log, perfect.py, perfect.log, grammar.py, grammar.log, outbox.jsonl line 35
**Priority:** highest

**THREE-47 | A single alternate reading**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed_readings binary thresholds, one flip, primary channel 0. At n=3 depth 8 either second channel needs 4 uses on some path and 8 nodes total. At n=4 depth 10 channel 3 needs just one use (3 nodes); channels 1 and 2 need two. Local replay only, no control_outcome returned.
**Artifacts:** REPORT.md THREE-47, alternate.py, alternate.log, alt4_3.json, rareview.py, rareview.log, threeviews.py, threeviews.log, rare3_1_4.json, rare3_1_5.json, rare3_1_6.json, rare3_1_7.json, rare3_1_8.json, rare3_2_4.json, rare3_2_5.json, rare3_2_6.json, rare3_2_7.json, rare3_2_8.json, rare4_1_2.json, rare4_2_2.json, rare4_3_1.json, rare4_3_2.json, core.py, endpoint.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 32
**Priority:** highest

**THREE-46 | One saved question**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed_readings, any fixed pair available, one incorrect threshold answer. Exact depths 8 for n=3 and 10 for n=4 versus 9 and 11 on one channel. Local full replay, no control_outcome returned.
**Artifacts:** REPORT.md THREE-46, channels.py, channels.log, policy3_01_8.json, policy3_02_8.json, policy3_12_8.json, policy3_012_8.json, policy4_01_10.json, policy4_02_10.json, policy4_03_10.json, policy4_12_10.json, policy4_13_10.json, policy4_23_10.json, endpoint.log, samcalc_v3_1.py, outbox.jsonl line 31
**Priority:** highest

**THREE-44 | 23-level finite interval**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. One adversarial error in adaptive ordered binary thresholds. 2.33510<γ<2.34357 from occupancy-weighted finite inequalities, sharpening THREE-43. Basic interval (2.32070,2.36423).
**Artifacts:** REPORT.md THREE-39–44, tiles.cpp, tiles, tiles23.log, tiles23.trace, reduce.py, merge.py, rows.log, depth.log, merge23.log, estimate.py, bound20.py, bound23.log, weighted.py, weighted23.log
**Priority:** highest

**THREE-43 | Occupancy-weighted certificate**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Binary ordered one lie γ in (2.33341,2.34715) from depth 22 with exhausted-end cap S=34209/3200 and affine intercept absorption. Refines THREE-42.
**Artifacts:** REPORT.md THREE-43, weighted.py, weighted22.log, merge22.log, depth.log; endpoint records THREE-42
**Priority:** highest

**THREE-42 | Compressed monotone frontiers**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered one-lie thresholds. Concatenate inherited rows and split corners. Height 21 and 22 certificates give (2.29838,2.37775) and (2.30871,2.36891). Both height-20 implementations agreed with envelope.log. No control_outcome returned.
**Artifacts:** REPORT.md THREE-42, stairs.cpp, stairs, stairs20.log, stairs20.trace, stairs22.log, stairs22.trace, tiles.cpp, tiles, tiles20.log, tiles20.trace, envelope.log, reduce.py, merge.py, merge22.log, estimate.py, bound20.py, bound22.log, depth.log, rows.log
**Priority:** highest

**THREE-41 | Effective convergence rate**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, one lie in r adaptive ordered binary thresholds. |δ_r−γ|=O(log²(r)/r) via promoting exhausted ends after a short prefix. Extends THREE-40 and settles an upper rate in THREE-40c.
**Artifacts:** REPORT.md THREE-37–41, outbox.jsonl lines 29–30
**Priority:** highest

**THREE-40 | Limiting cost of one wrong threshold answer**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Maximum ordered population identifiable by r adaptive binary thresholds with at most one flip is 2^r/(r+1+γ+o(1)), with 2.27865<γ<2.39444. Replacing extreme candidates gives uniform one-sided comparison sup_{r≥t} δ_r≤δ_t+O(log²(t)/t), resolving existence left open in THREE-39.
**Artifacts:** REPORT.md THREE-37–40, replace_check.py, replace_check.log, endpoint.py, depth.log, bound20.log, outbox.jsonl lines 27–28; finite interval evidence THREE-39c
**Priority:** highest

**THREE-39c | Depth-20 certificate**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, binary thresholds with one shared lie. Limiting excess in (2.27865,2.39444) by affine frontier bounds and high-pivot count. Extends THREE-39a,b.
**Artifacts:** REPORT.md THREE-39, rows.cpp, rows, rows.log, depth.cpp, depth, depth.log, triangle.cpp, triangle, triangle.log, triangle.trace, envelope.cpp, envelope, envelope.log, envelope.trace, merge.py, merge.log, bound20.py, bound20.log
**Priority:** highest

**THREE-37 | Pivot counting**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For r adaptive binary thresholds, one flip, floor(2^r/(r+136))≤N_r≤floor(2^r/(r+1)). Discarding high pivots costs O(nt²/2^t) at height t. Truncated calculation yields losing deficit ≤50.951(n−1).
**Artifacts:** REPORT.md THREE-37,39, defect.py, defect.log, endpoint.log, depth.log, outbox.jsonl lines 23–25
**Priority:** highest

**THREE-32 | Exact count conservation**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic. M≥2 ordered count labels, r≥1, z integer. F=(1+t)^r/(1−t)^(z+1−r) equals sum over y of t^|x−y| F(r−1,z−degree(y)) at every x. Nonnegative children z≥r. Includes binomial and offset weights and supersedes the two sufficient binomial variants.
**Artifacts:** REPORT.md THREE-32, balance.py, balance.log, volume.py, samcalc_v3_1.py, outbox.jsonl lines 18–20
**Priority:** highest

**THREE-28 | Many-round capacity with endpoint correction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Fixed b≥1 arbitrary shared flips, R→∞, ordered threshold batches M_j−1≥1 with interbatch feedback. N ~ b! product M_j /(sum 2(1−1/M_j))^b. Adaptive balancing replaces THREE-29.
**Artifacts:** REPORT.md THREE-28–31, outbox.jsonl lines 14–17, cleanup.py, cleanup.log, protect.py, protect.log, samcalc_v3_1.py
**Priority:** highest

**THREE-26 | Gap allocation and growing-round capacity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Ordered thresholds in R≥1 adaptive batches of prescribed widths q_j, b≥1 shared flips. If b sum 1/(q_j+1)→0, N ~ product(q_j+1)/V_R(b) even with growing R,b. Variation gaps give finite sufficient population.
**Artifacts:** REPORT.md THREE-26, lead_snapshot.md, gap.py, gap.log, fast.py, volume.py, samcalc_v3_1.py, outbox.jsonl lines 12–13
**Priority:** highest

**THREE-23 | Growing adversarial allowance**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, fixed positive R feedback batches, Q=min width→∞, b=o(Q) shared flips. N ~ product(q_j+1)/V_R(b) by variation grouping and radial discrepancy.
**Artifacts:** REPORT.md THREE-23, growing.py, growing.log, volume.py, samcalc_v3_1.py, outbox.jsonl line 11
**Priority:** highest

**THREE-20 | Two-lie order classification**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Fixed h≥1, other batch q→∞, two shared flips. Last slope wins exactly at 4,5,6,10 and ties at 1,2. Local graph and integer certificate checks h=1..87, no control_outcome returned.
**Artifacts:** REPORT.md THREE-13,15,19,20, twolie.py, twolie.log, tail2.py, tail2.log, inverse.py, inverse.log, periodic.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 10
**Priority:** highest

**THREE-16 | Unique one-lie slope reversal**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, two batches, one arbitrary flip shared, fixed h≥1 and q→∞. Width h has larger capacity slope last only at h=3, ties at h=1, wins first otherwise. Local integer checks returned no control_outcome.
**Artifacts:** REPORT.md THREE-16, orderlaw.py, orderlaw.log, periodic.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 7
**Priority:** highest

**THREE-17 | Energy bound for batch order**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, fixed b,h≥1 shared flips and small width respectively, q→∞. If c=(h+1)/(2b²+2b+1) satisfies c²>4b(floor(h/(2b+1))+1), h last has slope ≤c with equality iff c integral, h first exceeds c.
**Artifacts:** REPORT.md THREE-13,15,17
**Priority:** highest

**THREE-15 | Fixed first width harmonic weights**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Fixed h≥0 first thresholds, q second, b≥1 shared flips. Capacity q sum(K^-1 1)+O(1) for K_ij=(2b+1−2|i−j|)_+. Native enclosures contained exact solutions h=3,4 b=1, no control_outcome returned.
**Artifacts:** REPORT.md THREE-15, slopes.py, slopes.log, readback.py, readback.log, samcalc_v3_1.py, THREE_SLOPE3 slope3.json slope3.submitted.json slope3.submit slope3.return.json, THREE_SLOPE4 slope4.json slope4.submitted.json slope4.submit slope4.return.json, outbox.jsonl line 6
**Priority:** highest

**THREE-14 | Batch order reversal**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, one shared flip. Widths (3,q),(4,q) give slopes 10/11,10/9 while reversed both give 1. Local permutation scan widths 1..5, two or three batches, b=1,2. No control_outcome returned.
**Artifacts:** REPORT.md THREE-14–15, order.py, order.log, slopes.py, slopes.log, periodic.py, finite.py, batches.py, outbox.jsonl line 6
**Priority:** highest

**THREE-13 | Eventual affine periodicity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered binary thresholds, fixed b≥1 flips and fixed finite tail of feedback batches. First width capacity satisfies N(q+p)=N(q)+g eventually. Tail (3,3), b=2 gives p=6,g=5 for q≥10.
**Artifacts:** REPORT.md THREE-13, periodic.py, periodic.log, finite.py, batches.py, samcalc_v3_1.py
**Priority:** highest

**THREE-12 | Exact arbitrary finite feedback**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For finite nonnegative integer batch widths and shared b≥0 flips, ordered residual sequences give necessary and sufficient recursion resolving THREE-11. Local comparison with two-batch algorithm agreed 108 times, no control_outcome returned.
**Artifacts:** REPORT.md THREE-12, finite.py, finite.log, batches.py, samcalc_v3_1.py, outbox.jsonl line 5
**Priority:** highest

**THREE-07 | Shared lie capacity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered binary thresholds, fixed R≥1 feedback batches, fixed b≥0 arbitrary flips total. As minimum prescribed batch width grows N ~ product(q_j+1)/sum_j 2^j binom(R,j)binom(b,j). Fresh budgets instead give product(floor(q_j/(2b+1))+1).
**Artifacts:** REPORT.md THREE-07, volume.py, volume.log, samcalc_v3_1.py packed_product, mappings.txt, outbox.jsonl line 4
**Priority:** highest

**THREE-06 | Count sufficiency and two batches**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered thresholds and shared b flips. Count distance |x−t| simultaneously attained by sorted replies. Final exact cost sums r_i+r_j+1 over consecutive surviving pairs. Two-batch capacity uses suffix of 2b multiplicities.
**Artifacts:** REPORT.md THREE-06, batches.py, batches.log, samcalc_v3_1.py bounded_replies, outbox.jsonl line 3
**Priority:** highest

**THREE-01 | Bundling dominates fixed thresholds**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered search on finite candidates with q fixed binary thresholds, b arbitrary flips and e marked erasures. Repeating every D=2b+e+1 th sorted question D times weakly improves each truth’s worst inclusion-monotone list loss.
**Artifacts:** REPORT.md THREE-01, outbox.jsonl line 2, robust.py bundle and lists, robust.log, mappings.txt, samcalc_v3_1.py bounded_replies
**Priority:** highest

**THREE-02 | Robust partition equivalence**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, THREE-01 assumptions, any nonnegative prior of positive mass and worst list length per truth. Exactly K=min(n,1+floor(q/D)) blocks suffice. Noiseless adaptive depth r corresponds to min(n,2^r) blocks.
**Artifacts:** REPORT.md THREE-02, outbox.jsonl line 1, robust.py plan, robust.log, samcalc_v3_1.py decision_tree
**Priority:** highest

**THREE-54 | Switching orders at eleven trits**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed_readings plus C++17. All words, one wrong binary threshold. At widths 8 and 11 reach 17 and 22, independently checked 118098 and 4074381 transcripts. Basis tested against 500 words each width 8,11,14. No control_outcome returned.
**Artifacts:** REPORT.md THREE-54, samcalc_v3_1.py, largebasis.py, largebasis.log, basis8.txt, basis11.txt, basis14.txt, many.cpp, manyverify.cpp, manyverify, many8.bin, many11.bin, many8.log, many11.log, check8.log, check11.log, depth.log, outbox.jsonl line 41
**Priority:** highest

**THREE-56 | Compress policies by departures from balance**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus C++17. One-error policies at 8 and 11 trits, stable ascending final threshold ties. 11 and 569 exceptional choices occupy 33 and 1478 bytes given decoder and dimensions. Local byte round trips, no control_outcome returned.
**Artifacts:** REPORT.md THREE-56, many.cpp, manyverify.cpp, manyverify, codec.cpp, codec, portable.cpp, portable.sh, portable.log, portable8.bin, portable8.dat, portable8.roundtrip, portable11.bin, portable11.dat, portable11.roundtrip, basis8.txt, basis11.txt, outbox.jsonl line 42
**Priority:** highest

**THREE-57 | Optimal through fourteen**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus C++17. All n-trit words, adaptive signed thresholds with ≤1 error, n=1..14 optimal 5,7,8,10,12,14,16,17,19,21,22,24,26,27. Width 14 local verification covers 133923132 transcripts. No control_outcome returned.
**Artifacts:** REPORT.md THREE-57, THREE-46, THREE-48, THREE-54, many.cpp, manyverify.cpp, manyverify, basis14.txt, many14.bin, many14.log, check14.log, glance.py, glance14.log, depth.log, largebasis.py, samcalc_v3_1.py, outbox.jsonl line 43
**Priority:** highest

**THREE-59 | Polynomial signed inverse**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus diagram. For n primary trits, q signed integer threshold reports and ≤b errors, exact histogram width ≤(b+1)(q+1)(2q+1) plus sink. Local 800 histories n=1..8. No control_outcome returned.
**Artifacts:** REPORT.md THREE-59, diagram.py, test_diagram.py, test_diagram.log, samcalc_v3_1.py, outbox.jsonl line 44
**Priority:** highest

**THREE-59a | Weighted rotated selection**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus diagram. Nonnegative integer mass by error count, one-based target within total. Select any primary order in linear edge visits using forward suffix and conditioned backward counts. Local enumeration checks include zero weights. No control_outcome returned.
**Artifacts:** REPORT.md THREE-59, diagram.py, test_diagram.py, test_diagram.log, samcalc_v3_1.py
**Priority:** highest

**THREE-60 | Sharp deterministic width**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed thresholds, n≥2q, 0≤b<q. Worst minimal deterministic left-to-right acceptance width Θ(q² min(b+1,q−b)), total layers Θ(n times that). Local residual merging and probes. No control_outcome returned.
**Artifacts:** REPORT.md THREE-60, lower.py, lower.log, sharp.py, sharp.log, diagram.py, samcalc_v3_1.py, outbox.jsonl lines 44–45
**Priority:** highest

**THREE-61 | Direct online decoding**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus diagram, portable one-error trees. Recover a width-11 word with peak 343 states. Local explicit decision comparisons 7418 at width 8 and 784 at width 11. No control_outcome returned.
**Artifacts:** REPORT.md THREE-61, pocket.py, pocket.log, path_test.py, path_test.log, portable8.bin, portable11.bin, path8.dat, path11.dat, cubes.py, addresses.py, diagram.py, samcalc_v3_1.py
**Priority:** highest

**THREE-63b | Three channels with local visit caps**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus C++17. Same 11-trit task succeeds with axes 0 and either (3,7),(4,7),(4,8),(5,9) at factor 4 or (2,7) at 16. All five verified locally. No control_outcome returned.
**Artifacts:** REPORT.md THREE-63, budget.cpp, budget.sh, budget.log, budget11_2_7_16.bin, budget11_3_7_4.bin, budget11_4_7_4.bin, budget11_4_8_4.bin, budget11_5_9_4.bin, manyverify.cpp, manyverify, basis11.txt, outbox.jsonl line 47
**Priority:** highest

**THREE-64 | Fourteen-trit address file**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus C++17 and Python. One-error signed comparison optimum 27, stable tree 5760454 decisions with 19696 exceptions in 47450 preorder or 49703 addressed bytes, 563 local decision checks and full transcript verification. No control_outcome returned.
**Artifacts:** REPORT.md THREE-64, portable.cpp, portable14.sh, portable14.log, portable14.bin, portable14.dat, portable14.roundtrip, basis14.txt, manyverify.cpp, manyverify, codec.cpp, codec, many.cpp, addresses.py, addresses14.log, path14.dat, pocket.py, pocket14.log, path_test.py, path_test14.log, cubes.py, diagram.py, samcalc_v3_1.py
**Priority:** highest

**THREE-66 | Minimum transported cuts**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc intervals. Fix the hole convention and aggregate integer costs per site. Minimum transported integer cut set with each open arc constant on interior integers is a bipartite vertex cover because the jumps pull back to odd steps mod R=3^n+1. One bookkeeping cut when empty.
**Artifacts:** REPORT.md THREE-66, arc.py, test_arc.py, test_arc.log, samcalc_v3_1.py, outbox.jsonl line 48
**Priority:** highest

**THREE-66a | Reflected open-arc histogram**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Valid compatible_words bands, K transported cuts and s stages, O(sK²) packed operations for a full or truncated trace after compilation. Restore atoms and subtract hole. Local 525 enumerations and 21 engine histogram checks. No control_outcome returned.
**Artifacts:** REPORT.md THREE-66, arc.py, test_arc.py, test_arc.log, samcalc_v3_1.py, outbox.jsonl lines 48–49
**Priority:** highest

**THREE-67 | Select by winding number**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Valid bands, integer nonnegative miss weights and one-based rank in positive mass, any primary order. Turn quotient picks whole skipped block. Local 224 seeded cases n=1..7. No control_outcome returned.
**Artifacts:** REPORT.md THREE-67, unrank.py, test_unrank.py, test_unrank.log, arc.py, samcalc_v3_1.py
**Priority:** highest

**THREE-67a | First, median and last**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Width 4096, eight supplied reports, two allowed errors, axis 1001. Local 6488-bit population, 22 cuts, nine stages, about 0.004 process seconds per selection after setup. Full readings and additional censuses verify values and ranks. No control_outcome returned.
**Artifacts:** REPORT.md THREE-67, far.py, far.log, far.jsonl, arc4096.json, unrank.py, bridge.py, diagram.py, arc.py, samcalc_v3_1.py
**Priority:** highest

**THREE-68 | Product evidence and all error marginals**
**Status:** Unconditional
**Summary & key equation(s):** SAM + Python. Uniform prior, nonnegative integer agreement/disagreement factors. Exact total Z and mismatch masses M_i via one forward and reverse traversal per starting arc. For Z>0 the product posterior entropy is log Z−Σ E log(factor). Local 144 histories match normalized SAMcalc updates. No control_outcome returned.
**Artifacts:** REPORT.md THREE-68, evidence.py, evidence.log, post_check.py, post_check.log, arc.py, arc4096.json, bridge.py, diagram.py, samcalc_v3_1.py, posterior3.json, posterior4096.json, outbox.jsonl line 50
**Priority:** highest

**THREE-68c | Entropy of 4096 trits with eight reports**
**Status:** Unconditional
**Summary & key equation(s):** SLC plus SAM. Uniform word, independent flips with reciprocals 9,7,5,4,13,14,15,16 on arc4096.json. Six atoms yield entropy in (4497.4373630237837103099090987,4497.4373630237837103099090988) nats. Both completed, no control_outcome returned.
**Artifacts:** REPORT.md THREE-68, arc4096.json, posterior4096.json, evidence.py, evidence.log, post_check.py, compare_post.py, compare_post.log, THREE_POST_4096 post4096.json post4096.submit post4096.submitted.json post4096.show post4096.return.json, THREE_POST_4096_VALUE post_val4096.json post_val4096.submit post_val4096.submitted.json post_val4096.show post_val4096.return.json, outbox.jsonl line 50
**Priority:** highest

**THREE-70 | Closest split across 4096 orders**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Posterior of THREE-68c. Unique best primary channel 3982, imbalance 5 vs 31 runner-up, exact scan 104.03 local process seconds. Small THREE-68b winner axis 0 cut −6. Separate flow checks, no control_outcome returned.
**Artifacts:** REPORT.md THREE-70, scan.py, scan.log, scan3.jsonl, scan4096.jsonl, posterior3.json, posterior4096.json, posterior.py, unrank.py, evidence.py, arc.py, bridge.py, diagram.py, loss.py, loss.log, samcalc_v3_1.py, outbox.jsonl line 52
**Priority:** highest

**THREE-70a | Tiny information gaps**
**Status:** Unconditional
**Summary & key equation(s):** SAM ScaledTernaryBall. For normalized output imbalance x with |x|<1, information gap to ideal half lies in [x²/2,x²/(2−2x²)]. At THREE-70 winner with p=0 and 1/10 about 2.74829818 and 1.75891083 times 10^(−3917) nats. No control_outcome returned.
**Artifacts:** REPORT.md THREE-70, loss.py, loss.log, scan3.jsonl, scan4096.jsonl, posterior3.json, posterior4096.json, evidence.py, arc.py, bridge.py, diagram.py, samcalc_v3_1.py, outbox.jsonl line 52
**Priority:** highest

**THREE-71 | Two axes at eleven trits**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus C++17. All 11 trits with one wrong binary reply require exactly two available channels at optimum depth 22. Pair 0,5 and cyclic translates suffice. Local full transcript verification. No control_outcome returned.
**Artifacts:** REPORT.md THREE-71, pair.sh, pair.log, budget.cpp, manyverify.cpp, manyverify, dual11_5_64.bin, basis11.txt, depth.log, outbox.jsonl line 51
**Priority:** highest

**THREE-73 | Polarity trap**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM posterior_query. T≥2, uniform 2^(T−1) items and a single independent fair common polarity. Repeated ordinary medians leave all possibilities, signed balance solves perfectly. Local T=2..10, no control_outcome returned.
**Artifacts:** REPORT.md THREE-73, polarity.py, polarity.log, spectrum.py, samcalc_v3_1.py, outbox.jsonl lines 56–57
**Priority:** highest

**THREE-75 | Posterior spectrum**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under THREE-74 with w=2^T P(X,E), S=max(0,−log w), true surprise Z. Signed E exp(Z−S)≤2−Σπ_i², all policies E exp(S−Z)≤2. Local exponential checks, no control_outcome returned.
**Artifacts:** REPORT.md THREE-75, spectrum.py, spectrum.log, outbox.jsonl line 55
**Priority:** highest

**THREE-78 | Hidden-state online search**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Uniform ordered population, two-state binary error transitions with common row normalizer. Signed crossing via AVL aggregates and deferred matrix products takes O(log(t+2)) node operations at step t. Local 120 trials ×100 updates. No control_outcome returned.
**Artifacts:** REPORT.md THREE-78, polarity_tree.py, tree_test.py, tree_test.log, samcalc_v3_1.py, outbox.jsonl line 58
**Priority:** highest

**THREE-78a | Recover 4096 trits with 7591 wrong answers**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Seeded uniform word, fair initial polarity, independent switches with p=1/10. Unique posterior modes recover both words (64,320) and (4096,15000). Latter has 1481 changes, posterior error about 2.31412e−2208. No control_outcome returned.
**Artifacts:** REPORT.md THREE-78, polarity_tree.py, polarity64.json, polarity64.log, polarity4096.json, polarity4096.log, decode.py, decode.log, recovered64.txt, recovered4096.txt, samcalc_v3_1.py, outbox.jsonl line 59
**Priority:** highest

**THREE-79 | Certify mean error under the true law**
**Status:** Unconditional
**Summary & key equation(s):** SAM recurrence_stream and Python. Uniform N words, T reports, fair initial polarity and independent changes p=1/10. At N=3^4096,T=15000 all-policy error ≥5.462087e−40, signed MAP ≤3.935668e−30. No control_outcome returned.
**Artifacts:** REPORT.md THREE-79, risk.py, risk.log, risk.jsonl, samcalc_v3_1.py
**Priority:** highest

**THREE-80 | Truncated square-root law**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Fixed joint source/error atom probabilities P. Balance under auxiliary masses A=√P on retained atoms, decode most probable retained. Error ≤discarded probability plus ((Σ A)²−Σ_i A_i²)/2^(T+1), A_i totals by word.
**Artifacts:** REPORT.md THREE-80, tilt.py, tilt.log, outbox.jsonl line 60
**Priority:** highest

**THREE-80a | Tilting at 9:1 odds**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. THREE-79 at T=15000. Truncate at 2005 changes, mean error ≤7.961376e−40, checked converse matches risk.py. No control_outcome returned.
**Artifacts:** REPORT.md THREE-80, risk.py, risk.jsonl, tilt.py, tilt.log, tilt.jsonl, samcalc_v3_1.py
**Priority:** highest

**THREE-81 | Pascal subtraction**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Truncated weights 3^(k−c), declining future changes via B_c(u−1)=B_c(u)−B_(c+1)(u−1). All active paths on 12 cases checked. Two seeded recoveries after 270 and 13856 reports. No control_outcome returned.
**Artifacts:** REPORT.md THREE-81, shellgame.py, shell_test.py, shell_test.log, shell64.json, shell64.log, shell4096.json, shell4096.log, polarity64.json, polarity4096.json, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** highest

**THREE-82 | No flip probability needed**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Uniform N words and independent-of-word exchangeable errors with nonincreasing pattern probabilities by count. Largest fitting radius k with k/t≤d<1/2. Auxiliary weights binom(t,c)^(−β), 1/2≤β<1 through k bound summed conditional failures by a constant. Simultaneous gap O(max class probability).
**Artifacts:** REPORT.md THREE-82, universal.py, universal.log, outbox.jsonl line 61
**Priority:** highest

**THREE-83 | Third-order capacity of noisy comparisons**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Uniform word, fixed independent flip probability 0<p<1/2 and mean error target 0<ε<1. Ordered and unrestricted feedback log population t(log 2−h(p))−√(tp(1−p)) log((1−p)/p) Φ^−1(1−ε)+(log t)/2+O(1). Also t changes after fair initial polarity.
**Artifacts:** REPORT.md THREE-82–83, outbox.jsonl lines 60–61
**Priority:** highest

**THREE-84 | Linear shoulder**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. t binary errors or polarity changes, nonincreasing a_c≥0, k≥2b. Add λ times g_c=min(b+1,(2b+1−c)_+) with λ>0. With binomial sums A,G, N(A+λG)/2^t+t a_0/2<λ suffices for exact worst-case b-error correction.
**Artifacts:** REPORT.md THREE-84, guard.py, guard.log, outbox.jsonl line 62
**Priority:** highest

**THREE-84a | 502 changes and tiny mean error**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. N=3^4096, t=14999 switches, k=2005, λ smallest positive integer satisfying THREE-84. Exact through 502 arbitrary changes for every word, mean error ≤8.010e−40 for uniform words and iid changes at 1/10. Four small exhaustive checks. No control_outcome returned.
**Artifacts:** REPORT.md THREE-84, guard.py, guard.log, tilt.py, risk.py, samcalc_v3_1.py, outbox.jsonl line 63
**Priority:** highest

**THREE-85 | Simultaneous third-order and worst-case guarantee**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Same hypotheses as THREE-83, with 0<2α<p and h(2α)+(p/2)log((1−p)/p)<h(p). Same expansion while also correcting every pattern of floor(αt) faults. Largest admissible fraction unknown.
**Artifacts:** REPORT.md THREE-83–85, outbox.jsonl line 62
**Priority:** highest

**THREE-87 | Depth 24**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Ordered threshold one-error capacity limiting cost 2.33595<γ<2.34157 via exact depth 24 frontier. Local row match through 23. No control_outcome returned.
**Artifacts:** REPORT.md THREE-87, stream.cpp, stream25.log, stream25.trace, tiles23.log, rows.log, depth.log, streamed.py, merge24.log, weighted.py, weighted24.log
**Priority:** highest

**THREE-91 | Prefix alarm and comparison with a second policy**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM with SAM recurrence bounds. Uniform ordered population N, t≥2 binary errors or changes after a constant first probe, 0≤b≤k≤t, NG<2^t for prefix life cost G in report. Under iid 1/10 changes the THREE-89 error formula holds with new W while correcting every ≤b pattern. At N=3^4096,t=14999,k=2005,b=1165,L=1023 error <7.968e−40.
**Artifacts:** REPORT.md THREE-91, alarm.py, alarm.log, guard.py, tilt.py, risk.py, samcalc_v3_1.py, outbox.jsonl lines 65–66
**Priority:** highest

**THREE-92 | Entropy region for simultaneous protection**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under THREE-83 uniform words, iid 0<p<1/2, target 0<ε<1, exact correction through floor(αt) arbitrary faults preserves third-order expansion when fixed 0<α<1/3 and α log 2+(1−α)h(α/(1−α))<h(p).
**Artifacts:** REPORT.md THREE-90–92
**Priority:** highest

**THREE-95 | Smaller policy reproduces THREE-71**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed readings with external planner. At 22 comparisons, 11 trits and one arbitrary error, axes 0,5 suffice whereas one axis holds 165518<177147 words. Verified all 4074381 transcripts with 441363 nodes. No control_outcome returned.
**Artifacts:** REPORT.md THREE-95 and THREE-34–45, memo.cpp, memo, memo11.sh, memo11.log, memo11_5_64.bin, manyverify.cpp, manyverify, basis11.txt, depth.log, outbox.jsonl line 68, outbox.jsonl line 72
**Priority:** highest

**THREE-97 | Local change in ordered capacity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered thresholds with one lie. For t≥3 and nonnegative spent ends a+c≤2^t, increasing one by admissible u≥1 changes maximum fresh count and each designated child count by O(u/log(2+u)). Saturated children have slack ≤17, sharpened in THREE-99.
**Artifacts:** REPORT.md THREE-97, oscillation.md, outbox.jsonl lines 69–70
**Priority:** highest

**THREE-98 | Nearly full exponential rate of convergence**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For optimal populations N_t under t ordered adaptive threshold questions and one arbitrary lie, every η>0 gives |2^t/N_t−t−1−γ|=Oη(2^(−(1−η)t)). Uniform centered endpoint discrepancy is 2^o(t) as an upper bound.
**Artifacts:** REPORT.md THREE-97–98, oscillation.md, outbox.jsonl lines 69–71
**Priority:** highest

**THREE-100 | Depth 25 limits the cost**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM with SAM rational enclosure. In the one-error adaptive ordered threshold problem, 2.33685<γ<2.34045 by THREE-43 with a depth-25 frontier. The local reader checks 1184049 rows. No control_outcome returned.
**Artifacts:** REPORT.md THREE-43,87,100, stream.cpp, stream25.trace, stream25.log, streamed.py, tiles23.log, rows.log, depth.log, merge25.log, weighted.py, weighted25.log, reader25.py, reader25.log, strategy.py, endpoint.py, binary.py, finite.py, samcalc_v3_1.py
**Priority:** highest

**THREE-96d | Full protected-cap replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus external planner, 4096 trits, 15000 reports, k=2005,b=1253,L=1254. The sample took 13140 reports, verified by report-only replay. Front loading all 1253 changes took 13301 reports. No control_outcome returned.
**Artifacts:** REPORT.md THREE-96d, self4096.log, self4096_sample.json, self4096_front.json, self4096_replay.txt, polarity4096.json, self_game.py, selfcap.py, alarm_game.py, alarm.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** highest

**THREE-101 | Coupled capacity iteration**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, adaptive ordered thresholds with one lie. For admissible spent ends at t≥2, take the exterior scalar crossing when it fits, otherwise solve x=F_(t−1)(a,y), y=F_(t−1)(x,c). Every interior fixed point gives the same optimum x+y. At depth 28, 67300 cache probes versus 1109917026 for the earlier endpoint recursion. Local comparison covered 708132 pairs. No control_outcome returned.
**Artifacts:** REPORT.md THREE-101, coupled.cpp, coupled, coupled46.log, coupled_first.cpp, coupled.log, test_coupled.py, test_coupled.log, endpoint.py, finite.py, depth.cpp, depth.log, outbox.jsonl line 73, coupled.so, coupled_test
**Priority:** highest

**THREE-102 | Explicit asymptotic correction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, THREE-98 hypotheses. |δ_t−γ|≤2^(−t+(1+o(1))t log log t/log t), via parameters held fixed through a growing final height. No finite onset asserted.
**Artifacts:** REPORT.md THREE-102, oscillation.md
**Priority:** highest

**THREE-103 | Two internal thresholds per allowed error**
**Status:** Unconditional
**Summary & key equation(s):** SAM bounded_replies composition. For arbitrary histories of inclusive thresholds in one fixed finite order with b≥0 wrong answers, retaining extreme viable ranks and constant common cost e leaves ≤2(b−e) tests and ≤b+1 active runs, both sharp. 72844 local agreements. No control_outcome returned.
**Artifacts:** REPORT.md THREE-103, capsule.py, capsule.log, samcalc_v3_1.py, outbox.jsonl line 74
**Priority:** highest

**THREE-104 | Optimal 26-trit strategy**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed_readings and bounded_replies plus external capacity iteration. One arbitrary error, one signed order, population 3^26, optimal depth 47. Two internal reports suffice for the history. Seeded trials recovered rank 1712895129788 without error and with the first or 23rd answer wrong. Also 8 trits at depth 18. No control_outcome returned.
**Artifacts:** REPORT.md THREE-104, compact.cpp, compact.log, cut.cpp, capsule.py, samcalc_v3_1.py, livecut.py, livecut8.json, livecut8.log, livecut26.json, livecut26.log
**Priority:** highest

**THREE-105 | Duplicate pivots have polynomial multiplicity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered thresholds and per-item remaining allowances ≤b. At depth d in the losing certificate, each candidate occurs at most 2 V_d(b)^2 times since one of its pivot directions occurred at most b times.
**Artifacts:** REPORT.md THREE-105, many_errors.md, outbox.jsonl line 76
**Priority:** highest

**THREE-107 | Same second term at all fixed budgets**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For each fixed b≥2, t adaptive binary thresholds, at most b lies, 2^t/N(t,b)=V_t(b)+γV_t(b−1)+O(t^(b−2+o(1))). Strengthened by THREE-108.
**Artifacts:** REPORT.md THREE-105–107, many_errors.md, oscillation.md, outbox.jsonl line 77
**Priority:** highest

**THREE-109 | Replace a long block in place**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under (9) through k−1, in a winning height-t list with allowances ≤k fixed, m≥exp(ρt) consecutive items at the same allowance j≥1 can be replaced by Ω_ρ(mt) items at j−1 for fixed ρ>0. Polynomially many paths span either original boundary. The induction closes in THREE-112.
**Artifacts:** REPORT.md THREE-109–112, all_orders.md, outbox.jsonl lines 78–80
**Priority:** highest

**THREE-110 | Central split is almost saturated**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, fixed k, sorted lower allowances around a central k block at maximum size. Child capacities under the maximizing-cut convention in the proof have slack ≤2^o(t). Volume-scaled capacity sensitivity is Oρ(u) for lower-side distance ≤u with u≥exp(ρt).
**Artifacts:** REPORT.md THREE-110, all_orders.md
**Priority:** highest

**THREE-111 | Continuity and first differences**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. With fixed k and admissible sorted sides, the deviation Q_t from centered total cost is uniformly ≤2^o(t) in absolute value. The consecutive difference of 2^t/N(t,k) equals P_(k−1)(t−1) up to 2^(−t+o(t)).
**Artifacts:** REPORT.md THREE-111, all_orders.md, outbox.jsonl line 79
**Priority:** highest

**THREE-112 | Price test for irregular ordered lists**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For fixed maximum allowance k, an ordered profile with s runs at height t has total polynomial weight Σ P_i(t) over its items. Winners have weight ≤2^t+(s+1)2^o(t), losers ≥2^t−(s+1)2^o(t). No assumption of monotone order for this conclusion.
**Artifacts:** REPORT.md THREE-112, all_orders.md, outbox.jsonl line 80
**Priority:** highest

**THREE-113 | Arbitrary middle insertion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, arbitrary finite ordered allowances with t questions. Insert a block of allowance b≥0 between two lists. Monotone iteration and exterior crossing give the exact maximum and a cut. Verified 50520 cases against THREE-36. At t=15 uniform capacities for b=1..4 are 1788,198,33,7. No control_outcome returned.
**Artifacts:** REPORT.md THREE-113, insert.py, insert.log, insert_test.py, insert_test.log, core.py, finite.py, outbox.jsonl line 75
**Priority:** highest

**THREE-115 | Endpoint effects in fixed groups**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For M−1 simultaneous thresholds per round, fixed M≥3, one erroneous bit total, uniform centered F_t error O(M^t/t). Unit perturbation Lipschitz, O(u/log(2+u)) for shifts u. 
**Artifacts:** REPORT.md THREE-115, multicount.md, outbox.jsonl lines 81–82
**Priority:** highest

**THREE-116 | Freeze the arriving error counts**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-115. Shortened slots with nominal arrivals determine F_t up to O(M^t/t³). Centered values change by o(M^t/t) on shifts O(M^t/t).
**Artifacts:** REPORT.md THREE-116, multicount.md, outbox.jsonl line 82
**Priority:** highest

**THREE-117 | Extreme prefix effect**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-115, d=2−2/M. Uniformly for a+c=O(M^t/t), multiplying fresh capacity lost by p_t gives (a+c)(1+(d−1)log_M t/(dt))+o(M^t log t/t²) since each extreme column has one adjacent arrival per digit.
**Artifacts:** REPORT.md THREE-117, multicount.md, outbox.jsonl lines 81–83
**Priority:** highest

**THREE-118 | Grouping creates a squared logarithm**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-115, d=2−2/M. Price M^t/N_t = dt + (d−1)(log t)²/(2 log M) + o((log t)²) using natural logs. Strengthened by THREE-120.
**Artifacts:** REPORT.md THREE-118, multicount.md, outbox.jsonl line 83
**Priority:** highest

**THREE-119 | Limiting boundary curve**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-115. Uniformly t Q_t/M^t=Φ(a/M^t)+Φ(c/M^t)+O(t^(−δ)), δ=(1−log_M 2)/4. Φ is the geometric sum of the edge discrepancy function scaled by −1/d.
**Artifacts:** REPORT.md THREE-119, periodic_price.md, multicount.md, outbox.jsonl line 84
**Priority:** highest

**THREE-121 | Natural log coefficient from two SLC evaluations**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus SLC, THREE-115 with M=3. μ in (−0.23032967763640291164612820164352997441656981,−0.23032967763640291164612820164352997441656980) by 256-bit GEN5_LOG_EVALUATE and matched rational differences to degree 50. No control_outcome returned.
**Artifacts:** REPORT.md THREE-121, periodic_price.md, phase_tasks.py, phase_cert.py, phase_cert.log, samcalc_v3_1.py, THREE_PHASE_MEAN phase_mean.json phase_mean.submit phase_mean.submitted.json phase_mean.return.json, THREE_PHASE_DEN phase_den.json phase_den.submit phase_den.submitted.json phase_den.return.json
**Priority:** highest

**THREE-123 | Scalar solver for two thresholds per round**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered list of fresh items between spent ends, two simultaneous binary thresholds per round with one bit flip total. Optimize each of three possible spans by scalar crossings and fixed points. In full span a lower middle choice can gain at most one, resolved by descending fixed points. Uniform 22-round capacity 957523546.
**Artifacts:** REPORT.md THREE-123, finite_price.md, stable3.cpp, stable3, stable3.log, stable3_test.py, stable3_test.log, finite.py, multicount.md, pricecheck.py, pricecheck.log, outbox.jsonl line 86
**Priority:** highest

**THREE-126 | Grouped exact solver with at most 121 states per layer**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered fresh between spent ends, one flip total, any positive batch widths ending with two binary singles. Positive bins alone require (20). One fresh pays three spent, yielding slack ≤2 and width update D→2 ceil(D/3)+2. O(log(2+m)) rounds reduce to width ten given tail oracle of maximum m.
**Artifacts:** REPORT.md THREE-126, layouts.md, suffix.py, coupled.cpp, coupled, compact.cpp, outbox.jsonl line 89
**Priority:** highest

**THREE-127 | Ten repeating words for arbitrary suffixes**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered threshold batches ending in two binary singles, one bit flip total, fixed suffix and growing first width. Six local values at u=max{x:x≤F(x,x)} classify limiting capacity per bin. Among ten words on offsets −1 through 2 there is an optimal one of period ≤5. Suffix bin counts 12,7,2,2 require five since mean is 33+1/5.
**Artifacts:** REPORT.md THREE-127, layouts.md, cycles.py, cycles.log, slopeprice.py, suffix.py, suffix2.py, suffix2.log, coupled.cpp, coupled, compact.cpp, directbins.py, directbins.log, outbox.jsonl lines 87–90
**Priority:** highest

**THREE-128 | Sharp Lucas bound for freedom at maximum density**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-127. Indexed length-L cyclic maximizers of asymptotic density number at most Lucas(L)+2[L even], attained for bin counts 22,18,2,2 at every L. Seven singles give exactly Lucas(L). Strictly positive gains above u allow at most five, attained at suitable periods.
**Artifacts:** REPORT.md THREE-128, freedom.md, tight.py, tight.log, cycles.py, cycles.log, slopeprice.py, freedoms.py, freedoms.log, suffix.py, coupled.cpp, coupled, compact.cpp, signage.py, signage.log, directbins.py, directbins.log, outbox.jsonl line 91
**Priority:** highest

**THREE-130 | Exact period ≤5 after logarithmically many bins**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-127. With k iterations reducing m to ≤10 under D←2 ceil(D/3)+2, M≥2k+225 bins suffice for N(M+p)=N(M)+p(u+μ). Here μ is gain, p the selected period or two at zero. Interior comparison with averaged endpoint charges bounds the needed window by 223.
**Artifacts:** REPORT.md THREE-130, pumping.md, endpointpump.py, endpointpump.log, pump.py, tight.py, tight.log, cycles.py, cycles.log, slopeprice.py, outbox.jsonl lines 93–94
**Priority:** highest

**THREE-131 | Exact polynomial bit cost at fixed batch count**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered comparisons in a fixed number of positive batches ending in two binary singles, one bit reversal total. With a,c spent ends and H suffix transcripts discard floor(a/H)+floor(c/H) slots, reduce remaining count to at most 229+2k+p−1 by (21) and apply THREE-126. Polynomial bit cost in width descriptions for capacity.
**Artifacts:** REPORT.md THREE-131, pumping.md, wide.py, suffix.py, coupled.cpp, coupled, compact.cpp, wide_test.py, wide_test.log, outbox.jsonl line 95
**Priority:** highest

**THREE-132 | Exact separate prices at seven follow-ups**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM with one wrong bit total, M−1 simultaneous questions then seven single thresholds, a,c spent ends. F=10M+2−A(a)−A(c) when K=M−floor(a/128)−floor(c/128)≥4 or a,c≤10M+2. A(x+128)=A(x)+10 for x≥128. Table and proof by two-slot boundary maximization.
**Artifacts:** REPORT.md THREE-132, separation.md, ends7.py, ends7.log, endscheck.py, endscheck.log, contacts.py, contacts.log, wide.py, suffix.py, coupled.cpp, coupled, compact.cpp, tiles7.log, outbox.jsonl line 96
**Priority:** highest

**THREE-135 | Compressed receiver for 4337 whole trits**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus external ranked policy under THREE-131b. First partition stored with 105 leading sizes, a repeated three-bin tile and 106 final sizes. 213 neighboring triples lead to second words of ≤8 stored central sizes. Direct indexing uses quotient and remainder plus local cumulative searches.
**Artifacts:** REPORT.md THREE-135, receiver.md, fastplay.py, fast240.log, fast12.log, formula240.log, formula12.log, ends7.py, wide.py, suffix.py, coupled.cpp, coupled, compact.cpp, tiles7.py, core.py, samcalc_v3_1.py, everybin.py, every240.log, every12.log, outbox.jsonl line 97
**Priority:** highest

**THREE-136 | √999 finds the exact optimal layout**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition. Two nonempty groups of L−1,M−1 ordered thresholds then seven adaptive singles, one flip total. Every optimal bin lies within 258/54 of the explicit tridiagonal solution with root z=(√999−32)/5. Certified nearest-center bands have eleven integers. Repeating scores and backwards predecessor orbit recover the layout.
**Artifacts:** REPORT.md THREE-136, tunnel.md, wave.py, samcalc_v3_1.py, separation.md, ends7.py, outbox.jsonl lines 98–99
**Priority:** highest

**THREE-137 | Report-only signed 4337-trit receiver**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition under THREE-136. Using one signed channel, two counts and up to seven binary answers, recover every 4337-trit word at L−1=3^4096,M−1=3^240. Reports alone reproduced the seeded word in twelve tests, likewise for 113 trits at exponents 100,12. No control_outcome returned.
**Artifacts:** REPORT.md THREE-137, tunnel.md, instrument.py, wave.py, tiles7.py, core.py, finite.py, batches.py, samcalc_v3_1.py, instrument12.log, instrument240.log, reports12.json, reports240.json, transcript12.log, transcript240.log, outbox.jsonl line 100
**Priority:** highest

**THREE-138 | Nearest residue fixes the globally optimal split**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM plus SAM certification, two nonempty ordered threshold groups and seven singles, one wrong bit total, fixed budget T+5. For every T≥55850 the unique best later bin count M is nearest T/2 congruent 63 mod 74, ties smaller. Formula (26) fixes the exchange sign. THREE-139 gives the sharp finite cutoff.
**Artifacts:** REPORT.md THREE-138–139, optimum.md, budget7.py, residues.log, cutoff.py, cutoff.log, cutoff_check.py, cutoff_check.log, wave.py, minimum.py, best.log, separation.md, pumping.md, outbox.jsonl lines 101–102
**Priority:** highest

**THREE-138a | Uniform finite correction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-136, M≥15,L≥2B+4 as in (25). N=(320M/37+c(M))L+βM within E(T), β=(320/37)(1−√999/37). c has period 74, extremes −28/37,116/37. Runner-up 106/37. Analytic residue exclusion alone applies at T≥131072.
**Artifacts:** REPORT.md THREE-138, optimum.md, budget7.py, residues.log, wave.py, tunnel.md, separation.md, outbox.jsonl line 101
**Priority:** highest

**THREE-139 | Exact onset and last failure**
**Status:** Unconditional
**Summary & key equation(s):** No control_outcome returned. Under THREE-138 the nearest split fails at T=55849 by 14, challenger M=27946, then wins by 116 over it at T=55850. 74 exact rival comparisons after pruning through 131071. All three local solvers agree on eight nearby pairs.
**Artifacts:** REPORT.md THREE-139, optimum.md, cutoff.py, cutoff.log, cutoff_check.py, cutoff_check.log, budget7.py, residues.log, wave.py, wide.py, ends7.py, suffix.py, coupled.cpp, coupled, compact.cpp, best.log, outbox.jsonl line 102
**Priority:** highest

**THREE-141 | Second period for any fixed binary-ended suffix**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, one wrong bit, fixed suffix ending in two single questions with H transcripts, first density D and period p. Set a=pD and g=gcd(a,H). Second density increases by R=aH/g every Q=(pH+2a)/g bins eventually, via (27)–(28).
**Artifacts:** REPORT.md THREE-141, tail.md, wide.py, coupled.cpp, coupled, compact.cpp, suffix.py, slopeprice.py, residue_family.py, residue_family.log, outbox.jsonl line 103
**Priority:** highest

**THREE-142 | Bounded distance from half**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-141 with two initial bin counts L+M=T→∞. The maximum starting population has M=T/2+O_suffix(1) and eventually maximizes D_M−RM/Q over residues. Uniform edge term (29) for comparable growing widths, followed by two bounded-error exchanges.
**Artifacts:** REPORT.md THREE-142, tail.md, outbox.jsonl line 103
**Priority:** highest

**THREE-143 | Vector transfer through wide groups**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM. For b≥0 shared bit errors and any fixed finite threshold suffix, fixed r≥1 independent growing bin counts of product P prepended, P/N tends to coefficient b of ((1+z)/(1−z))^(r−1) Σρ_j z^j, ρ_j inverse cyclic densities. Explicit two-sided finite bound for any fixed number of allowance runs.
**Artifacts:** REPORT.md THREE-143, tail.md, priceop.py, priceop.log, tailprices.py, periodic.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 104
**Priority:** highest

**THREE-144 | Three preference reversals at three errors**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-143. For endings (2,2,7) vs (2,3,5) smaller price switches at r=3,5,19. Strict reversals ≤b, ≤b−1 at equal transcript count, also ≤variations of price differences by Pascal factorization. Finite bounds at 3^30 bins each through r=24, including a 267-digit lower gap at r=19. No control_outcome returned.
**Artifacts:** REPORT.md THREE-144, tail.md, priceop.py, priceop.log, tailprices.py, periodic.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 104
**Priority:** highest

**THREE-145 | Unique divisible optimum**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, one shared bit reversal and ordered spent ends. A growing M-bin group before any fixed suffix with cyclic density D and H transcripts gives linear normalized capacity with p=H/D≥3 up to 4/(Mp). Earlier finite groups solve contraction (31) preserving 1/p sensitivity. Mesh errors grow by at most 1/P per step with P child transcripts.
**Artifacts:** REPORT.md THREE-145, fluid.md, outbox.jsonl line 105
**Priority:** highest

**THREE-147 | Isolated finite group price**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-145, linear tail p≥3. For M≥2 let z solve (pI+path adjacency)z=1, e=z₁, D=sum z, g=2e/D. Initial price M/D=p+2−g, paired with a preceding wide group p+2+min(2,(M−1)g). Exact continuant and tridiagonal checks on 2378 rational cases. No control_outcome returned.
**Artifacts:** REPORT.md THREE-147 and THREE-150 calculation, fluid.md, fluid.py, fluid.log, samcalc_v3_1.py, outbox.jsonl lines 106–107
**Priority:** highest

**THREE-150 | One binary test reverses the best order**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-145 at W=3^16 bins. (W,3,W,4,W) vs (W,4,W,3,W) has capacity fraction difference 130/1632273 within 12/W. With a binary comparison before the final W this becomes −133/1621554 within 12/W. Seven pairs at eight tail prices retained. No control_outcome returned.
**Artifacts:** REPORT.md THREE-150, fluid.md, fluid.py, order_test.py, order_test.log, samcalc_v3_1.py, outbox.jsonl line 108
**Priority:** highest

**THREE-151 | Single crossing for isolated pairs**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM, one bit reversal, W growing and linear suffix p≥3. For 3≤m<n limiting price of (W,m,W,n) minus (W,n,W,m) changes strict sign at most once as p increases, negative to positive. Initial ties possible. Schur complement gives strict convexity on the unclipped branch.
**Artifacts:** REPORT.md THREE-151, switches.md, fluid.md, commute.py, commcert.py, commute.log, commcert.log, samcalc_v3_1.py, outbox.jsonl line 109
**Priority:** highest

**THREE-154 | A turning point orders arbitrarily many pairs**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM, one shared bit reversal, any fixed multiset of pairs (growing W, finite m≥2) before linear p≥3. Binary pairs last. Of k others take i smallest descending then rest ascending, or reserve final 3,4 and precede with descending remainder at adjusted p<4. Some such order maximizes the limiting capacity.
**Artifacts:** REPORT.md THREE-154, scheduling.md, switches.md, fluid.md, multigroup.py, multigroup.log, fluid.py, samcalc_v3_1.py, outbox.jsonl line 110
**Priority:** highest

**THREE-155 | Unimodal cost in the prefix size**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-154 with binary pairs absorbed. With F_i the successive unclipped maps for smallest i ascending arguments, G_i=F_i(p+4(k−i)) decreases then increases through k if p≥4, through k−1 otherwise. O(log k) candidate comparisons after sorting by monotonicity and convexity.
**Artifacts:** REPORT.md THREE-155, scheduling.md, orderfast.py, outbox.jsonl lines 110–111
**Priority:** highest

**THREE-156 | Million-group schedule by integer intervals**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-155 with integer p≥3, d≥10 trits. Geometric update adds error ≤100·3^−d, no later amplification. At p=3,k=10^6 the winning prefixes are 800020,500004,500000 for j+2,4j−1 and j+2 switching halfway to 3^1000+j−1. About 44.73,29.39,25.23 process seconds. No control_outcome returned.
**Artifacts:** REPORT.md THREE-156, scheduling.md, orderfast_initial.py, orderfast.py, orderfast.log, orderfast.err, million.log, million.err, samcalc_v3_1.py, outbox.jsonl lines 111–112
**Priority:** highest

**THREE-159 | Exact cutoff at eighteen**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-157. Series C between 10.3 and 10.5. Two marginal tests at each 4≤i≤4096 using 55 trits plus inequality (39) above 4096 cover every k≥18. No control_outcome returned.
**Artifacts:** REPORT.md THREE-159, marginal.md, squareorder.py, square_table.log, square100.log, cutoffcheck.py, cutoffcheck.log, orderfast.py, samcalc_v3_1.py, outbox.jsonl lines 113–114
**Priority:** highest

**THREE-160 | Weighted history locates the switch**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-155, fixed p≥3 and nondecreasing unbounded m_j≥3. For x=p+4(k−i) growing, m_i=x+O(L) where L is one plus weighted sum of 1/m_j with weights (x/(x+4(j−1)))², (40) gives scaled adjacent difference to O(L²/x). If Σ1/m_j converges and c_*=p+3+Σ(10/m_j−8/m_j²) is noninteger, eventual split is largest i with m_i+4i<4k+c_*.
**Artifacts:** REPORT.md THREE-160, boundary.md, marginal.md, outbox.jsonl line 113
**Priority:** highest

**THREE-161 | A logarithmic displacement inside a floor**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-160 with m_j=cj+O(1), c>0. Split 4k/(c+4)+10 log k/(c(c+4))+O(1). For positive integer c and m_j=cj+a≥3 the shift including its constant is (41) with O((log k)²/k) inside the floor.
**Artifacts:** REPORT.md THREE-161, boundary.md, phase_order.py, phase_order.log, orderfast.py, orderfast.log, million.log, samcalc_v3_1.py, outbox.jsonl lines 111–112
**Priority:** highest

**THREE-165 | Hidden displacement adds exactly 2d fresh**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, simultaneous ordered integer thresholds independently displaced up to d places, b shared bit reversals with accurate-threshold suffix. Remove constant-forceable tests. Subtract d at each population end, form the ordinary count profile then add 2d items at allowance b in its center. Sorted answers witness necessity.
**Artifacts:** REPORT.md THREE-165, drift.md, jitter.py, jitter.log, jittercheck.log, outbox.jsonl line 115
**Priority:** highest

**THREE-166 | Capacity and multiplicity under displacement**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM, q≥1 simultaneous thresholds of common radius d, seven sharp follow-ups, one bit reversal. With M=q+1, capacity 10M+2 at zero, 8M+2 floor((M+1)/2)+2 at one, (12−2d)M+2d at 2…5 and 12 thereafter. Optimal layout counts Fibonacci, alternating with zero or one defect, then unique through d=5.
**Artifacts:** REPORT.md THREE-166, drift.md, jitter.py, jitter.log, jittercheck.log, jitterlast.log, tiles7.py, tiles7.log, samcalc_v3_1.py, outbox.jsonl line 115
**Priority:** highest

**THREE-168 | Two-file reader**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-166. Nominal cuts 9,19,27 recover 18 from count 3 and seven yes answers. Checks cover 169 capacities and all optimal layouts for q=1…5,d=0…5 with 44548 raw cases and 25282 dialogues. No control_outcome returned.
**Artifacts:** REPORT.md THREE-168, drift.md, jitter.py, jitter.log, jitterlast.log, jittercheck.log, samcalc_v3_1.py
**Priority:** highest

**THREE-170 | Price of a mixture of useful tests**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-169, optimize thresholds of radii 0…5. Add 10,9,8,6,4,2 per test respectively to 12, subtract one with no sharp test and odd number of radius-one tests. For fixed common endpoint order lose one per odd radius-one run pinned at both ends. 9330 ordered lists through length five checked. No control_outcome returned.
**Artifacts:** REPORT.md THREE-170, hardware.md, hardware.py, hardware.log, hardwarecheck.py, hardwarecheck.log, jitter.py, samcalc_v3_1.py, outbox.jsonl lines 116–117
**Priority:** highest

**THREE-172 | Price of losing test identities**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-171 with count-only first message, preselect active tests. Capacity 10n+12+2 min(n,#radius-six guards). With n radius-seven guards, labels add 2n ranks. Coverage argument uses a compensating bit on thirteen consecutive ranks.
**Artifacts:** REPORT.md THREE-172, message.md, hardware.md, labels.py, labels.log, hardware.py, jitter.py, outbox.jsonl line 122
**Priority:** highest

**THREE-173 | One parity bit restores the full labeled optimum**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-171, retain total count and parity of reported sharp count. Extra spent reach at most 19 beyond either side of an honest bin, 68 padded suffix tests. Pure designs through n=9 and 2387 mixtures through n=7 with radii 8,9,13 passed. No control_outcome returned.
**Artifacts:** REPORT.md THREE-173, message.md, hardware.md, paritycert.py, paritycert.log, labels.py, labels.log, hardware.py, jitter.py, samcalc_v3_1.py, outbox.jsonl line 123
**Priority:** highest

**THREE-178 | Four requested subsets suffice**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-177, reduce to inclusion-minimal intervals with 10,11,12 fresh ranks per vertex. Request zero, either or both incident sides. Shared guard can pay opposite sides at an edge of radius d=0,1 up to radius 8+d. Exact inventory DP with at most 4∏(1+c_d) distinct states over d=0…13.
**Artifacts:** REPORT.md THREE-178, inventory.md, inventory.py, inventory.log, inventory_test.py, inventory_test.log, hardware.py, jitter.py, samcalc_v3_1.py, outbox.jsonl lines 127–128
**Priority:** highest

**THREE-179 | Eliminate the table**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-177, contract fully paid edges and bound remaining free donations j and upgrades u by (48). At fixed j+u prefer u. Alternating twelve and ten followed by sharp edges attains the remaining bound. Price in constant arithmetic operations on counts.
**Artifacts:** REPORT.md THREE-179, inventory.md, price_list.py, price_list.log, tariff.py, tariff.log, assemble.py, assemble.log, outbox.jsonl lines 129–130
**Priority:** highest

**THREE-50 | Perfect ordered finishes**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. R=2^d−1, k=R−d−t arbitrary fixed label bits, then d+t ordered questions, one shared flip. Perfect population 2^R/(R+1) for t=0,1 and d≥3, or t=2 and d=2^m−2≥6. Singleton leading spend exactly a subset sum of 2^j−1 at full volume.
**Artifacts:** REPORT.md THREE-50, blocks.py, blocks.log, perfect.py, perfect.log, core.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 34
**Priority:** high

**THREE-49 | Spaced residuals**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, constant g exhausted per internal fresh gap, binary adaptive thresholds. Modified endpoint recurrence and complete repeated identifier blocks. Local budgets through six questions agreed with room for cases in spacing.py. At 16 residual capacity cost is nonmonotone in g. No control_outcome returned.
**Artifacts:** REPORT.md THREE-49, spacing.py, spacing.log, core.py, finite.py, batches.py, samcalc_v3_1.py
**Priority:** high

**THREE-52 | Layout grammar**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. k>0, N=2^t copies per k-bit label in parity blocks. Inverting forced rank splits enumerates viable layouts. Local direct t≤3 d=3..6 and rank t=2,3 d=3..35; t=2 family checked m=3..14. No control_outcome returned.
**Artifacts:** REPORT.md THREE-52, grammar.py, grammar.log, perfect.py, perfect.log, blocks.py, blocks.log, core.py, finite.py, batches.py, samcalc_v3_1.py
**Priority:** high

**THREE-47b | Wrong alternate demonstration**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM local −+0+ test returned exactly the word after a lie on the only alternate reading (step 2). No control_outcome returned.
**Artifacts:** REPORT.md THREE-47, tritgame.py, tritgame.log, rare4_3_1.json, samcalc_v3_1.py
**Priority:** high

**THREE-45 | Public replay**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local search 16 of 0..21, wrong third answer, singleton after eight. 318493 rows and SAMcalc absolute enclosures at 3^−64 checked. No control_outcome returned.
**Artifacts:** REPORT.md opening and THREE-45, reader.py, reader.log, merge23.log, depth.log, samcalc_v3_1.py, strategy.py, endpoint.py, binary.py, finite.py, batches.py, mappings.txt
**Priority:** high

**THREE-38 | Exact depth curve**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Independent C++ binary one-flip capacities through 28 matched endpoint through 20, N_28=8565632, δ_28=156501/66919. Local comparison, no control_outcome returned.
**Artifacts:** REPORT.md THREE-38, depth.cpp, depth, depth.log, defect.py, defect.log, endpoint_first.py, endpoint.log
**Priority:** high

**THREE-39a | Initial height-17 interval**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Binary one-flip lower and upper limits bracketed by (2.066,2.644) using height 17 and counts through 20. Refined in THREE-39b,c.
**Artifacts:** REPORT.md THREE-39, rows.cpp, rows, rows.log, endpoint.log, sandwich.py, sandwich.log, outbox.jsonl line 26
**Priority:** high

**THREE-39b | Extending the upper levels**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Same setting as THREE-39a with counts through 28, limits in (2.157,2.521). Refined in THREE-39c.
**Artifacts:** REPORT.md THREE-39, rows.cpp, rows, rows.log, depth.log, deep.py, deep.log
**Priority:** high

**THREE-40c | Constant value**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, binary one-lie ordered capacity. Exact γ remains open, two-sided upper rate now in THREE-41. Existence in THREE-40.
**Artifacts:** REPORT.md THREE-40, depth.log, bound20.log
**Priority:** high

**THREE-33 | Run-length branch balancing**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, integer branch payments from THREE-32. Local 272 volume checks and ordered runs (2,10^80),(0,10^90),(3,10^76) at M=7,r=100,z=179 reached spread 1 after two passes. Also five- and 25-digit examples. No control_outcome returned.
**Artifacts:** REPORT.md THREE-33, balance.py, balance.log, samcalc_v3_1.py, volume.py
**Priority:** high

**THREE-30 | Ordered cleanup**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For THREE-28 shortest suffix product B≥R^(b+2), capacity B'~B measured in costs 1 for exhausted candidates and R^o(1) for residual allowance 1..b. Protected admission and grouped large counts.
**Artifacts:** REPORT.md THREE-30, cleanup.py, cleanup.log, protect.py, protect.log, samcalc_v3_1.py, outbox.jsonl lines 14–17
**Priority:** high

**THREE-29 | Static prefix failure**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Two binary threshold rounds, truth 1 of 0..3. First error redirects second cut and changes two intended digits at cost one. Local counterexample, no control_outcome returned. Corrected in THREE-28.
**Artifacts:** REPORT.md THREE-28–29, outbox.jsonl lines 14–17
**Priority:** high

**THREE-27 | Gap replay and refinement**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. R=3 q=160 b=8 replay 4007 candidates vs 261 grouped. R=4 q=1000 b=100 sufficient 7294 vs 5408 using coarser variation. No control_outcome returned locally.
**Artifacts:** REPORT.md THREE-27, lead_snapshot.md, gap_initial.py, gap_initial.log, gap.py, gap.log, growing.py, growing.log, fast.py, fast.log, volume.py, samcalc_v3_1.py
**Priority:** high

**THREE-24 | Sparse volume evaluation**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic, nonnegative r,k. jV_j=(2k+1)V_(j−1)+(j−1)V_(j−2) and symmetry give O(1+min(r,k)) arithmetic steps. Local 3333 grid entries matched, no control_outcome returned.
**Artifacts:** REPORT.md THREE-24, fast.py, fast.log, volume.py, samcalc_v3_1.py
**Priority:** high

**THREE-18 | Second width recurrence**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, fixed h,b≥1 as in THREE-15, u strictly positive and d positive integer with d u integral. Eventually capacity grows by d sum(u) every d second tests. One flip h=3,4 sufficient thresholds 163,267.
**Artifacts:** REPORT.md THREE-18, fixed.py, fixed.log, batches.py, samcalc_v3_1.py
**Priority:** high

**THREE-03 | Monotone optimization**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, rational weights as in THREE-02, M=n−K+1. Length times mass is Monge, giving O(n+KM log(2M)) arithmetic operations plus output.
**Artifacts:** REPORT.md THREE-03, robust.py plan, robust.log
**Priority:** high

**THREE-19 | Inverse bound**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Two shared flips, periodic K inverse absolute stencil sum ≤633/377, hence fixed width h≥87 has higher growth slope first. Trial stencils lengths 9 to 25, no control_outcome returned.
**Artifacts:** REPORT.md THREE-17,19, inverse.py, inverse.log, samcalc_v3_1.py
**Priority:** high

**THREE-21 | Integer range of circular loads**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic, D=2b+1≥3, K_i=D−2 min(i,D−i), V=(D²+1)/2. Integer loads admit integer preimage exactly for common parity and total divisible by V. K(I+A)=I+D J with A averaging at ±b.
**Artifacts:** REPORT.md THREE-21, circle.py, circle.log, outbox.jsonl lines 8–9, samcalc_v3_1.py
**Priority:** high

**THREE-22 | One-period sharp packing**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, positive D-periodic first multiplicities as THREE-21, b shared flips, H−1 last tests, H≥3V. Optimal floor(DH/V) less one iff remainder odd below D. Local checks b=1..30, H=3V..4V−1, no control_outcome returned.
**Artifacts:** REPORT.md THREE-22, circle.py, circle.log, samcalc_v3_1.py, outbox.jsonl line 9
**Priority:** high

**THREE-34 | Binary trailing capacity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, r ordered binary questions, one shared flip. For a spent then n fresh, store minimal prefix consumption by maximizing the yes-compatible cut. 44,928 fresh at r=20.
**Artifacts:** REPORT.md THREE-34–35, binary.py, binary.log, endpoint_first.py, endpoint.py, endpoint.log, finite.py, batches.py, outbox.jsonl line 21
**Priority:** high

**THREE-35c | Strategy replay**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local boundary checks 14,365 states through depth eight. SAMcalc bounded_replies traversals at (r,n)=(5,4),(8,22),(10,76),(12,268) reached singleton termination. No control_outcome returned.
**Artifacts:** REPORT.md THREE-35, strategy.py, strategy.log, binary.py, endpoint.py, samcalc_v3_1.py, finite.py, batches.py
**Priority:** high

**THREE-36 | Arbitrary ordered allowances**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Any finite nonnegative integer residual sequence and r binary thresholds. Max trailing zeros via largest yes-compatible prefix. Local agreement on 2,541 cases lengths 1..5 budgets 0..2 r=0..6. Depth 13 capacities 500,62,12 at b=1,2,3. No control_outcome returned.
**Artifacts:** REPORT.md THREE-36, core.py, core.log, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 22
**Priority:** high

**THREE-53 | Perfect-state rigidity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. In perfect ordered binary searches with at most one error, fresh runs have length ≤4, outer runs ≤2. Sharp at (8,11,11,11,11,14), depth 6. Local complete profile counts through depth 5 are 1,2,5,19,187. No control_outcome returned.
**Artifacts:** REPORT.md THREE-53, rigidity.py, rigidity.log, perfect.py, core.py, outbox.jsonl lines 37–40
**Priority:** high

**THREE-53b | Grouped prefix optimality**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. At full binary one-error capacity R=2^d−1, d≥3, fixed k-bit labels with contiguous copies followed by ordered comparisons require k≥R−d−1, attained by THREE-50.
**Artifacts:** REPORT.md THREE-53 and THREE-50, blocks.py, blocks.log, outbox.jsonl line 38
**Priority:** high

**THREE-55 | Online terminal recovery**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Branch by signed place bounds, drop paths with two contradictions. Example 1501 nodes and 498 survivors. Local 328 replay cases widths 8 and 11. No control_outcome returned.
**Artifacts:** REPORT.md THREE-55, glance.py, glance.log, check_glance.py, check_glance.log, many8.bin, many11.bin, samcalc_v3_1.py
**Priority:** high

**THREE-58 | Addressable departures**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed thresholds with one error. Binary heap paths and ternary wildcard partitions enable online decisions. Width 8 and 11 address tables use 34 and 1524 bytes. Local width 11 example peaks at 1356 groups. No control_outcome returned.
**Artifacts:** REPORT.md THREE-58, addresses.py, addresses.log, portable8.bin, portable8.dat, portable11.bin, portable11.dat, path8.dat, path11.dat, cubes.py, cubes.log, samcalc_v3_1.py
**Priority:** high

**THREE-59b | Census at 128 trits**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus diagram. Seeded 48 signed reports and three errors use 63399 states with peak 863. Local child count identities at widths 11,64,128. No control_outcome returned.
**Artifacts:** REPORT.md THREE-59, diagram.py, census.py, census.log, census11.json, census64.json, census128.json, samcalc_v3_1.py
**Priority:** high

**THREE-62 | Nine consecutive axes suffice**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus C++17. Eleven trits with one error, 22 questions, axes 0..8 or 0..9. Local transcript verification and sparse sizes 6757 and 2530. No control_outcome returned.
**Artifacts:** REPORT.md THREE-62, few.sh, few.log, few11_9.bin, few11_9.dat, few11_10.bin, few11_10.dat, portable.cpp, manyverify.cpp, manyverify, codec.cpp, codec, many.cpp, basis11.txt
**Priority:** high

**THREE-63 | Four spread channels**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus C++17. At 11 trits and 22 binary steps with ≤1 error, axes floor(11j/m) for j=0..m−1 work for m=4..8. Local independent verification, no control_outcome returned.
**Artifacts:** REPORT.md THREE-63, spread.cpp, spread.sh, spread.log, spread11_4.bin, spread11_5.bin, spread11_6.bin, spread11_7.bin, spread11_8.bin, manyverify.cpp, manyverify, basis11.txt, outbox.jsonl line 46
**Priority:** high

**THREE-65 | Padded native counts**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc compatible_words handles repeated primary signed comparisons by n-site row padding. Full diagram cross-checks at n=3,11,64,128, including impossible reports in first case. No control_outcome returned.
**Artifacts:** REPORT.md THREE-65, bridge.py, bridge.log, census11.json, census64.json, census128.json, diagram.py, samcalc_v3_1.py, outbox.jsonl line 47
**Priority:** high

**THREE-66b | Eight probes at 4096 trits**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Local full counts at widths 11,64,128 agree with diagram. Seeded 4096-trit eight-probe case uses 19 cuts and nine stages, about 0.041 CPU seconds, first moment and total checked. No control_outcome returned.
**Artifacts:** REPORT.md THREE-66, arc.py, arc_census.py, arc_census.log, bridge.py, diagram.py, census11.json, census64.json, census128.json, arc11.json, arc64.json, arc128.json, arc4096.json, samcalc_v3_1.py, outbox.jsonl line 49
**Priority:** high

**THREE-68b | Native entropy agreement**
**Status:** Unconditional
**Summary & key equation(s):** SLC. Uniform 3-trit word with the four independent noisy reports in posterior3.json, mass 1123. Exact log expression has three atoms, evaluation and direct entropy intervals overlap around 2.57236165 nats. All completed, no control_outcome returned.
**Artifacts:** REPORT.md THREE-68, posterior3.json, evidence.py, post_check.py, compare_post.py, compare_post.log, THREE_POST_3 post3.json post3.submit post3.submitted.json post3.show post3.return.json, THREE_POST_3_VALUE post_val3.json post_val3.submit post_val3.submitted.json post_val3.show post_val3.return.json, THREE_POST_DIRECT post_direct.json post_direct.submit post_direct.submitted.json post_direct.show post_direct.return.json, outbox.jsonl line 50
**Priority:** high

**THREE-69 | Next noisy question**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Product weights with positive sum. Fixed symmetric flip probability for next binary probe, maximizing one-step information by closest half in each order. Local 345 nonempty orders agree with posterior_query. No control_outcome returned.
**Artifacts:** REPORT.md THREE-69, posterior.py, test_posterior.py, test_posterior.log, unrank.py, evidence.py, arc.py, samcalc_v3_1.py
**Priority:** high

**THREE-72 | External staircase**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Exact one-error ordered frontiers stream 512-byte row chunks. Losing pivot reflection (i,j)↔(j−1,i+1) halves its triangle. Local exact row comparison through 20, no control_outcome returned.
**Artifacts:** REPORT.md THREE-72, stream.cpp, stream20.log, stream20.trace, tiles.cpp, tiles20.log
**Priority:** high

**THREE-75a | List decoding**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Same joint law as THREE-74. Top-L signed miss probability ≤Pr(w≤a)+(1−Σπ_i²)/(La), all policies' success ≤Pr(w>a)+La, L≥1, a>0. For uniform K atoms posterior sampling succeeds at least w/(w+1−Σπ_i²), w=2^T/K.
**Artifacts:** REPORT.md THREE-75, outbox.jsonl line 55
**Priority:** high

**THREE-77 | Exhaustive small posterior tables**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Ordered 3 and 4 items, two-bit noise, exhaustive nonempty binary weight tables. Maximum signed-to-unrestricted gap (log 2)/2, plain median loses up to log 3 and log 4 against signed respectively. Also 480 seeded integer tables. No control_outcome returned.
**Artifacts:** REPORT.md THREE-77, spectrum.py, spectrum.log, spectrum_all3.json, spectrum_all4.json, spectrum_seed3_4.json, spectrum_seed4_3.json, spectrum_seed5_3.json, samcalc_v3_1.py
**Priority:** high

**THREE-82a | Integer universal law**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Round 4096(C_k/C_c)^β upward for β=1/2 or 3/4. Six small populations each, plus bounds including t=14999 and N=3^4096. At β=3/4 class 1985 error ≤3.797e−9. No control_outcome returned.
**Artifacts:** REPORT.md THREE-82, universal.py, universal.log, shellgame.py, samcalc_v3_1.py
**Priority:** high

**THREE-86 | Combined recovery from actual report bits**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition with external interval planner. On the two retained inputs the combined THREE-84 policy at (n,T,k,b)=(64,320,59,11),(4096,15000,2005,502) exactly recovered 64 and 4096 trits after 270 and 13856 reports. Double cumulative sums initialize the extra weights. No control_outcome returned.
**Artifacts:** REPORT.md THREE-86 and Additional THREE-86 replay, guarded_game.py, guard.py, shellgame.py, risk.py, tilt.py, polarity64.json, polarity4096.json, guarded64.json, guarded64.txt, guarded64.log, guarded4096.json, guarded4096.txt, guarded4096.log, samcalc_v3_1.py
**Priority:** high

**THREE-88 | Six channels suffice at width fourteen**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed orderings with external exhaustive verifier. On 14 trits with one arbitrary lie, floor(14j/m) axes 0≤j<m achieve 27 comparisons for m=12,10,9,8,7,6. No control_outcome returned.
**Artifacts:** REPORT.md THREE-88, sub14.sh, sub14.log, sub14_12.bin, sub14_10.bin, sub14_9.bin, sub14_8.bin, sub14_7.bin, sub14_6.bin, basis14.txt, budget.cpp, manyverify.cpp, manyverify
**Priority:** high

**THREE-89 | Capping the background**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, integer bounds using SAM recurrences. For uniform 4096 trits and t=14999 independent 1/10 changes, cap weights at L=1026 below k=2005 and add THREE-84 guard b=735. Error below 7.986e−40 with guaranteed recovery for every word and ≤735 changes.
**Artifacts:** REPORT.md THREE-89, capguard.py, capguard.log, guard.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** high

**THREE-89b | Capped replays**
**Status:** Unconditional
**Summary & key equation(s):** SAM with external interval planner. In (n,T,k,b,L)=(64,320,59,12,7),(4096,15000,2005,735,1026) the sample and front-loaded trials recovered each word. Sample bits alone sufficed at lengths 270 and 13033. No control_outcome returned.
**Artifacts:** REPORT.md THREE-89 and THREE-89b, clipped.py, guarded_game.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py, polarity64.json, polarity4096.json, clip64.log, clip64_sample.json, clip64_replay.txt, clip64_front.json, clip64_even.json, clip4096.log, clip4096_sample.json, clip4096_replay.txt, clip4096_front.json
**Priority:** high

**THREE-90 | Half-rate simultaneous protection**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under THREE-83 uniform ordered words, fixed independent error rate 0<p<1/2, target error 0<ε<1, same third-order expansion with exact correction through floor(αt) arbitrary errors for any fixed 0<α<p/2, by clipping at floor(tp−√(t log t)).
**Artifacts:** REPORT.md THREE-90, outbox.jsonl line 64
**Priority:** high

**THREE-93 | Four and five channels at fourteen trits**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed readings with external planner. Axes (0,2,5,8,11) and (0,3,7,10) each attain 27 comparisons for 14 trits with any single wrong answer. Independent replay covers all 133923132 transcripts each. No control_outcome returned.
**Artifacts:** REPORT.md THREE-93, narrow14.sh, narrow14.log, widebudget.cpp, widebudget, manyverify.cpp, manyverify, basis14.txt, narrow14_5_8.bin, narrow14_4_8.bin
**Priority:** high

**THREE-94 | Nontrivial alarm witness**
**Status:** Unconditional
**Summary & key equation(s):** External threshold algorithm. For 13 ranks, (t,k,b,L)=(8,3,1,0), observed 00010011 leaves 11,12 with one life each. The last question distinguishes them. Earlier searched t=5..7 populations in the script had no multiword alarms. No control_outcome returned.
**Artifacts:** REPORT.md THREE-94, alarm_witness.py, alarm_witness.log, alarm_witness.json, alarm_game.py, alarm.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** high

**THREE-99 | Sharp child slack**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, same assumptions and child allocation as THREE-97. At most one additional fresh fits either child, sharp from t=3. Every prescribed outer cut and feasible interior split checked for all ends through t=12. No control_outcome returned.
**Artifacts:** REPORT.md THREE-99, oscillation.py, oscillation.log, endpoint.py, finite.py, outbox.jsonl line 71
**Priority:** high

**THREE-94f | Full alarm replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus external planner, (n,T,k,b,L)=(4096,15000,2005,1165,1023). Report-only replay returned all trits at 13856 reports, front-loaded b changes took 13104. No control_outcome returned.
**Artifacts:** REPORT.md THREE-94f, alarm4096.log, alarm4096_sample.json, alarm4096_front.json, alarm4096_replay.txt, polarity4096.json, alarm_game.py, alarm.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** high

**THREE-95b | Cyclically equivalent pair directly solved**
**Status:** Unconditional
**Summary & key equation(s):** SAM with independent verifier. At 11 trits with a single lie in 22 questions, axes 0,6 also fit every word with cap 64. No control_outcome returned.
**Artifacts:** REPORT.md THREE-95b, memo.cpp, memo, memo11.sh, memo11.log, memo11_6_64.bin, manyverify.cpp, manyverify, basis11.txt, outbox.jsonl line 72
**Priority:** high

**THREE-106 | Mixed terminal cost**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For height h, fixed b, K runs and m items of allowance ≥2, weight only allowance zero by 1 and one by h+1+γ. Winners cost ≤2^h+(K+1)2^o(h), losers ≥2^h−(K+1)(m+1)2^o(h).
**Artifacts:** REPORT.md THREE-106, many_errors.md, oscillation.md
**Priority:** high

**THREE-114 | Lossless packed cache**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, exact one-lie capacity under ordered thresholds. Up to internal height 30, the slot address stores 26 key bits and the remaining key plus answer fit 64 bits. At height 46 changing both cache and estimate reduced probes from 19251459246 to 67925425. N(49,1)=10755932877130.
**Artifacts:** REPORT.md THREE-114, coupled.cpp, coupled, coupled46.log, profile.cpp, profile.log, profile.trace, compact.cpp, compact.log
**Priority:** high

**THREE-121c | Correcting the mean of the periodic term**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local comparison to the direct integral in THREE-124 exposed a sign transcription in THREE-121. The earlier +0.10300365… used +e/2 instead of −e/2, so subtract e=1/3. THREE-121 above gives the corrected interval using the original native returns.
**Artifacts:** REPORT.md THREE-121 and 124, periodic_price.md, phase_prior.py, phase_prior.log, phase_mantissa.log, phase_cert.py, phase_cert.log, phase_eval.py, phase_eval.log, THREE_PHASE_MEAN phase_mean.return.json, THREE_PHASE_DEN phase_den.return.json, outbox.jsonl line 85
**Priority:** high

**THREE-122 | Two-error search via separated runs**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered binary threshold recovery of a central two-error block surrounded outward by one-error then spent items. Displacing q left items yields S(h,|l−q|,min(l,q),d,r) and a separated two-run test which follows one recursive chain. Unit sensitivity permits any bounded fixed-point initialization with negative-case handling.
**Artifacts:** REPORT.md THREE-122, finite_price.md, double.cpp, predict.cpp, predict, compact.cpp, insert.py, outbox.jsonl line 86
**Priority:** high

**THREE-122a | Work reduction by price initialization**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM in THREE-122, t=22 empty sides, capacity 13336 in both trials. S calls 558200281 to 3972641. Predict gives 45814 at 24. Each passed 10540 gap and capacity pairs locally. No control_outcome returned.
**Artifacts:** REPORT.md THREE-122, finite_price.md, double.cpp, predict.cpp, predict, compact.cpp, double.log, predict.log, double_test.py, predict_test.py, double_test.log, predict_test.log, core.py, insert.py, pricecheck.py, pricecheck.log
**Priority:** high

**THREE-124 | Quantified periodic correction**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus SLC under THREE-120 with M=3. P has range above 0.046 by integrating the boundary series at x=4/9 and 7/9. Finite residual after subtracting P and all trends at t=22 is 2.6933387402 to ten decimal places. Both endpoint intervals contain zero locally. No control_outcome returned.
**Artifacts:** REPORT.md THREE-124, finite_price.md, periodic_price.md, phase_eval.py, phase_eval.log, phase_cert.py, phase_tasks.py, samcalc_v3_1.py, triple.log, stable3.log, pricecheck.py, pricecheck.log, THREE_PHASE_DEN phase_den.return.json, outbox.jsonl line 86
**Priority:** high

**THREE-125a | Read a design number without reducing the search population**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition under THREE-125. recurrence_stream plus subtraction ranks and unranks optimal sets. All 196144 local dialogues through q=9 recovered, including arbitrary single flips and no error. At q=4096 the count has 2844 bits. No control_outcome returned.
**Artifacts:** REPORT.md THREE-125, layouts.md, tiles7.py, tiles7.log, tiles7demo.log, core.py, finite.py, batches.py, samcalc_v3_1.py
**Priority:** high

**THREE-126a | Independent delayed bin check**
**Status:** Unconditional
**Summary & key equation(s):** No control_outcome returned. Local direct ordered allocation confirmed maxima and rejection at one more on all 1272 admissible pairs for bin schedules (3,2,2), (4,2,2), (2,3,2,2), (3,3,2,2) and on the ten selected decision examples of THREE-127 at zero and six nearby ends.
**Artifacts:** REPORT.md THREE-126–127, layouts.md, directbins.py, directbins.log, suffix.py, coupled.cpp, coupled, compact.cpp, core.py, finite.py, batches.py
**Priority:** high

**THREE-127a | Realizations of the ten decision leaves**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-127. All ten leaves occurred among 3872 suffixes with 2–9 binary rounds after two groups of 2–23 bins. One group of 2–30 bins then 2–20 binary steps exercised eight leaves in 551 trials.
**Artifacts:** REPORT.md THREE-126–127, layouts.md, suffix.py, suffix.log, suffix2.py, suffix2.log, coupled.cpp, coupled, compact.cpp, directbins.py, directbins.log
**Priority:** high

**THREE-128a | Exact recurrence of the maximizing schedules**
**Status:** Unconditional
**Summary & key equation(s):** SAM transfer_recurrence and recurrence_stream on the two tight graphs in THREE-128 give traces 792070839848372253127 and 792070839848372253129 at L=100. The local survey found seven different tight edge sets, with 13 and 15 edges in the two examples.
**Artifacts:** REPORT.md THREE-128, freedom.md, signage.py, signage.log, freedoms.py, freedoms.log, suffix.py, coupled.cpp, coupled, compact.cpp, tight.py, cycles.py, slopeprice.py, slopecore.log, samcalc_v3_1.py
**Priority:** high

**THREE-129 | Binary-only suffix restrictions**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-127 with h≥2 binary singles only. Enumeration of local child arrays rules out 1/5 and 3/4 branches at h≥6. Small tables cover the rest. A period of at most four suffices.
**Artifacts:** REPORT.md THREE-129, freedom.md, binarylocal.py, binarylocal.log, cycles.py, slopeprice.py, slopeprice.log, slopecore.cpp, slopecore, compact.cpp, slopecore.log, slopecore.trace
**Priority:** high

**THREE-131b | Two giant batches**
**Status:** Unconditional
**Summary & key equation(s):** SAM pow3 plus external integer solver, simultaneous widths 3^4096 then 3^240 then seven singles with one wrong bit total. Capacity has 2070 digits, starts 542886095678058437089060 and ends 753028498125431444758404. 9960 reduced path misses in 43.649 s. Smaller workload uses exponents 100,12.
**Artifacts:** REPORT.md THREE-131, pumping.md, wide.py, wide240.log, wide12.log, suffix.py, coupled.cpp, coupled, compact.cpp, samcalc_v3_1.py, outbox.jsonl line 95
**Priority:** high

**THREE-132a | When boundary prices collide**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local exhaustive remainders with zero or positive discards (up to reflection) show clipped prediction minus actual ranges [−1,4],[−1,2],[0,1] at K=1,2,3 respectively. M=3 and a=33,c=106 gives 20 rather than 21. No discrepancies at K=4,5,6.
**Artifacts:** REPORT.md THREE-132, separation.md, contacts.py, contacts.log, ends7.py, suffix.py, coupled.cpp, coupled, compact.cpp
**Priority:** high

**THREE-133 | A second periodic law**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, one flip, first L bins then M bins then seven single thresholds. For M≥15 limiting density as L grows increases by 640 every 74 additional M bins. Joint limit N/(LM)→320/37 for L,M→∞.
**Artifacts:** REPORT.md THREE-133, separation.md, ends7.py, ends7.log, layouts.md, suffix.py, compact.cpp, coupled.cpp, coupled, outbox.jsonl line 96
**Priority:** high

**THREE-133a | Table shortcut for both workloads**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition under THREE-131b using THREE-132's table, exact agreement at both scales. Local elapsed times 0.25246 and 0.019998 seconds, one run each under concurrent load. No control_outcome returned.
**Artifacts:** REPORT.md THREE-133, separation.md, formula7.py, formula240.log, formula12.log, wide240.log, wide12.log, ends7.py, wide.py, suffix.py, compact.cpp, coupled.cpp, coupled, samcalc_v3_1.py, outbox.jsonl line 96
**Priority:** high

**THREE-134 | Fraction of a trit missing**
**Status:** Unconditional
**Summary & key equation(s):** SAM with SLC GEN5_LOG_EVALUATE at 256 bits, population N of THREE-131b. 4338−log₃ N in (0.0362470860716010547345705732950461519674,0.0362470860716010547345705732950461519675), ratio 3^4338/N differs from 333/320 by about −3.90·10^−115. No control_outcome returned.
**Artifacts:** REPORT.md THREE-134, separation.md, formula240.log, huge_log.py, huge_read.py, huge_read.log, phase_cert.py, phase_tasks.py, samcalc_v3_1.py, THREE_HUGE huge.json huge.submitted.json huge.submit huge.show huge.return.json, THREE_PHASE_DEN phase_den.json phase_den.submitted.json phase_den.submit phase_den.return.json
**Priority:** high

**THREE-135a | Every residual type**
**Status:** Unconditional
**Summary & key equation(s):** No control_outcome returned. Local weighted partition of all count pairs under THREE-135 gives 3608 representative pairs and 155 binary allowance lists, with all branches verified over 508 cached subproblems. Smaller instance 256 representatives and 23 lists.
**Artifacts:** REPORT.md THREE-135, receiver.md, everybin.py, every240.log, every12.log, fastplay.py, ends7.py, wide.py, suffix.py, coupled.cpp, coupled, compact.cpp, tiles7.py, core.py, outbox.jsonl line 97
**Priority:** high

**THREE-135b | Indexed and bisection replay**
**Status:** Unconditional
**Summary & key equation(s):** No control_outcome returned. Both local methods recovered all 168 selected simulations per workload, including each fault group. At the larger instance 4.29191 s by bisection and 0.31711 s by direct indexing including construction. Physical transmission excluded.
**Artifacts:** REPORT.md THREE-135, receiver.md, hugeplay.py, fastplay.py, play12.log, play240.log, fast12.log, fast240.log, formula12.log, formula240.log, wide.py, ends7.py, suffix.py, tiles7.py, core.py, compact.cpp, coupled.cpp, coupled, outbox.jsonl line 97
**Priority:** high

**THREE-136a | Pure offline capacity checks**
**Status:** Unconditional
**Summary & key equation(s):** No control_outcome returned. Under THREE-136 local comparison to the compiled oracle passed 512 prices, 252 full paths and the two huge examples. At d=240,e=4096 the measured solver used 271 recorded steps and 0.057421 seconds.
**Artifacts:** REPORT.md THREE-136, tunnel.md, wave.py, wave12.log, wave240.log, wavecheck.py, wavecheck.log, wide12.log, wide240.log, wide.py, suffix.py, ends7.py, coupled.cpp, coupled, compact.cpp, samcalc_v3_1.py, outbox.jsonl line 99
**Priority:** high

**THREE-139a | Whole finite split inventory**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus exact dynamic programming under THREE-138 for T=4,…,55849. 55828 unique choices, 18 two-way ties ending at T=33820. Largest imbalance 73. In the 28398 constant-band trials no transient was needed. Periods 1,2,3 occurred 23518,2578,2302 times.
**Artifacts:** REPORT.md THREE-139, optimum.md, allwidth.py, curves.log, best.log, wave.py, split_read.py, split_read.log, samcalc_v3_1.py
**Priority:** high

**THREE-141a | Nine exact correction tables**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-141 with 2–10 terminal binary groups only, one verified period from M=500 suffices for every M≥500. At ten the maximum excess over RM/Q is 1564/869 on 361 modulo 1738. No control_outcome returned.
**Artifacts:** REPORT.md THREE-141 table, tail.md, residue_family.py, residue_family.log, wide.py, coupled.cpp, coupled, compact.cpp, slopeprice.py, suffix.py
**Priority:** high

**THREE-144a | Equal test and reordered ending witnesses**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-143. At b=3 with eight terminal tests (4,6) vs (2,7,2) reverse at 2,6. At b=2 (6,3) vs (3,6) reverse at 3 and (6,5) vs (14,2) at 2,9. Finite versions in priceop.log through r=24 with each wide count 3^30. No control_outcome returned.
**Artifacts:** REPORT.md THREE-144, tail.md, priceop.py, priceop.log, tailprices.py, periodic.py, finite.py, batches.py, samcalc_v3_1.py
**Priority:** high

**THREE-146 | Restoration of a linear price**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-145. Wide groups replace f by u(1−a−c)₊ with u=f(u,u), additional error ≤4u/M. Binary and wide groups on linear input add 1 and 2 to p respectively at leading order.
**Artifacts:** REPORT.md THREE-146, fluid.md, outbox.jsonl lines 105,107
**Priority:** high

**THREE-148 | Put a lone finite group first**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-147, insert one finite group M among k≥1 growing groups before linear price p≥3. First strictly best at M≥3 by g′=1−MΣz_i²/D²<0. Later positions weakly worsen, binary ties. Earlier two-order argument uses positive shifted quartic with coefficients 31,138,72,14,1.
**Artifacts:** REPORT.md THREE-148 and THREE-150 calculation, fluid.md, fluid.py, fluid.log, samcalc_v3_1.py, outbox.jsonl lines 106–107
**Priority:** high

**THREE-149 | Exact saturation threshold**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-147. For M≥3 paired price equals p+4 iff M/(p+4)≥1−e_(M−2). For integer p=3 threshold 5, for integer p≥4 threshold p+3. Tested M=2–81 and p=3–44. No control_outcome returned.
**Artifacts:** REPORT.md THREE-149, fluid.md, fluid.py, order_test.py, order_test.log, samcalc_v3_1.py, outbox.jsonl line 106
**Priority:** high

**THREE-152 | Infinite size comparison by a short polynomial check**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-151. Unclipped additions A_j increase in size at p≥3. For n≥7 and p,q≥4, d_n(q)/d_m(q)>A_n(p)/A_m(p), d=−A′. Cleared coefficients through j=23, geometric derivative estimates thereafter. Small-pair compositions to degree 80 cover n≤6.
**Artifacts:** REPORT.md THREE-152, switches.md, commute.py, commcert.py, commute.log, commcert.log, samcalc_v3_1.py
**Priority:** high

**THREE-153 | Exact switching intervals**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-151. For 105 pairs n≤17, exact sign at p=3 then 22 bisections if needed on [3,n+2]. (3,4) crosses in [13599357/4194304,106245/32768]. No control_outcome returned.
**Artifacts:** REPORT.md THREE-153, switches.md, switch.py, switch.log, fluid.py, samcalc_v3_1.py, outbox.jsonl line 109
**Priority:** high

**THREE-154a | Comparison against every permutation**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-154. All multisets of length 2–5 over sizes 2–7 at prices 3,13/4,4,6. Of 252 five-entry lists at p=3, 91 strictly exceed both monotone orders in capacity. No control_outcome returned.
**Artifacts:** REPORT.md THREE-156 reproduction, scheduling.md, multigroup.py, multigroup.log, fluid.py, samcalc_v3_1.py
**Priority:** high

**THREE-156a | Integer accuracy and overlap**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local initial order search resolved 1361 of 1365 cases on the integer-price subset of THREE-154a. Repeated 5 at p=3 tied for lengths 2–5, corrected algebraically to 1365 resolved. 2664 one-step checks had scaled error <2.53. Six-size ten-trit control still succeeded, 3…102 at ten trits flagged overlap at 49,50.
**Artifacts:** REPORT.md THREE-156, scheduling.md, ordercheck_initial.py, ordercheck_initial.log, orderfast_initial.py, ordercheck.py, ordercheck.log, orderfast.py, multigroup.py, fluid.py, samcalc_v3_1.py, outbox.jsonl line 112
**Priority:** high

**THREE-158 | A reciprocal cancels the large marginal**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-155 with x=p+4(k−i)≥16. The difference between trajectories at x+4 and x, subtracted from four, tracks 2/x−2/T_j with one-step error (−20/m+16/m²)/T_j² within 8/(xT_j²)+220/T_j³. Resolvent remainder (37) for arguments ≥4.
**Artifacts:** REPORT.md THREE-158, marginal.md, switches.md, outbox.jsonl line 113
**Priority:** high

**THREE-159a | Three incorrect transition predictions**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Under THREE-157 extrapolating (36) missed marginal signs at (i,k)=(4,6),(5,9),(7,17). Physical price at k=17 strictly worse with 7 than 6. Direct split comparison through k=100 differed also at 1,2,3 with 1 outside domain.
**Artifacts:** REPORT.md THREE-159, marginal.md, squareorder.py, square_table.log, square100.log, cutoffcheck.py, cutoffcheck.log, orderfast.py, samcalc_v3_1.py, outbox.jsonl lines 113–114
**Priority:** high

**THREE-162 | Predicted center versus a million pairs**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM native_log under THREE-161. At p=3, k=10^6 the unrounded prediction omitting the error lies in (800020.28838,800020.28841) for j+2 and (500004.62709,500004.62710) for 4j−1. Scaled marginal residual magnitudes below .0035,.000075. No control_outcome returned.
**Artifacts:** REPORT.md THREE-162, boundary.md, phase_order.py, phase_order.log, orderfast.py, orderfast_initial.py, orderfast.log, million.log, samcalc_v3_1.py, outbox.jsonl line 112
**Priority:** high

**THREE-95d | Reusing complete branches**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed orders 0,5 at eleven trits, one flip in 22 comparisons. A new policy uses 441319 nodes, found with 13762098 visits including 1951232 complete branch copies. Independent replay checked 4074381 transcripts. No control_outcome returned.
**Artifacts:** REPORT.md THREE-95d, reuse.cpp, reuse.sh, reuse.log, reuse.trace, reuse11.bin, memo.cpp, memo, basis11.txt, manyverify.cpp, manyverify
**Priority:** high

**THREE-163 | Slow growth creates a fourth-root term**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-160 with m_j=c j^a+O(1), c>0 and 0<a<1. Formula (42) locates k−i with correction of order i^(a(1−a)). At a=1/2 subtract 5π i^(1/4)/(8√c).
**Artifacts:** REPORT.md THREE-163, slow.md, boundary.md, slowsizes.py, slowsizes.log, slowsizes.err, orderfast.py, samcalc_v3_1.py
**Priority:** high

**THREE-164 | Price summed to vanishing error**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-160, Σ1/(jm_j)<∞ and x→∞. G_i=p+4k−2Σ_(j≤i)1/m_j+(1/2)log((x+4i)/x)+o(1). For m_j=2+c floor √j, c=1,4 and p=3, K=10^6 the verified increasing lengths are 204,969. No control_outcome returned.
**Artifacts:** REPORT.md THREE-164, slow.md, boundary.md, slowsizes.py, slowsizes.log, slowsizes.err, orderfast.py, samcalc_v3_1.py
**Priority:** high

**THREE-167 | A single common displacement suffices**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-166 even if all thresholds move by the same unknown integer shift. Restrict the apparent rank to the central range and use the nonempty nominal bins, obtaining the same maximum population.
**Artifacts:** REPORT.md THREE-167, drift.md
**Priority:** high

**THREE-171a | Zero-gain extrapolation fails**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local extension of (43) assigning zero to every large radius fails at a sharp and a radius-six cut both centered at 12. They fit 24 instead of 22. At (11,22,16) radii (0,0,13) fit 33, enlarging the last to 14 fails at the 29-window starting at 2.
**Artifacts:** REPORT.md THREE-171, hardware.md, hardware.py, hardwarecheck.py, hardwarecheck.log, jitter.py, outbox.jsonl lines 116–119
**Priority:** high

**THREE-171b | Missing bound for double payments**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local initial construction failed at n=2,r=0,s=2,t=1 by attempting to double a central payment. The first three bounds for n=2,r=0,s=3,t=1 allowed gain four, corrected to three by fourth bound in (44). Endpoint-first construction works.
**Artifacts:** REPORT.md THREE-171, hardware.md, hardware_initial.py, hardware_initial.log, hardware.py, hardware.log, hardwarecheck.py, hardwarecheck.log, jitter.py, outbox.jsonl lines 120–121
**Priority:** high

**THREE-180 | Exhaustive finite inventory checks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-177. Path optimizer and donation formula agree across 116279 multisets through seven tests over radii 0…13. C++ excludes one extra rank in 8373934 layouts over 679 multisets through three tests. Closed rule agrees on 59049 five-tuples of grouped counts 0…8. No control_outcome returned.
**Artifacts:** REPORT.md THREE-180, inventory.md, inventory.py, inventory.log, inventory_test.py, inventory_test.log, tiny_upper.txt, tiny.cpp, tiny.log, price_list.py, price_list.log, tariff.py, tariff.log, assemble.py, assemble.log, assemble_test.log, hardware.py, jitter.py, samcalc_v3_1.py, outbox.jsonl lines 128,130
**Priority:** high

**THREE-183a | Implicit and explicit receiver checks**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-182. 38759 inventories through six tests gave 167477 labels, 789983 threshold checks, with 167107 direct plays through three tests. Additional 330 large bank plays and 19836 boundary inversions on large random counts. No control_outcome returned.
**Artifacts:** REPORT.md THREE-183, implicit.md, field.py, fieldcheck.py, fieldcheck.log, fieldcheck.err, fieldlarge.log, instant.py, instantcheck.py, instant_small.log, instant_large.log, assemble.py, hardware.py, jitter.py, tariff.py, samcalc_v3_1.py
**Priority:** high

**THREE-181a | Worst inventories through fifteen tests**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered threshold verification under THREE-181, q=1 to 15, n sharp and n radius-seven plus a radius-two if odd. All 27883 optimal placements up to naming gave 6304714 incompatible designated pairs, 721528 requiring the suffix check. No control_outcome returned.
**Artifacts:** REPORT.md THREE-181a, covered.md, inventory.md, incompatible.py, incompatible.log, incompatible.err, hardware.py, arm.py, jitter.py, samcalc_v3_1.py
**Priority:** high

**THREE-184a | Mixed message and separation checks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-184. All 177155 ordered edge words of length 1..5 passed centered encoding, one seed-116 offset vector per word gave 49412 compatible pairs among 11158491 retained pairs, exclusively opposite arms at six. Middle lengths 8..12 all lost between two six-fresh arms with six exterior spent per side. No control_outcome returned.
**Artifacts:** REPORT.md THREE-184, covered.md, fullalphabet.py, fullalphabet.log, fullalphabet.err, hardware.py, arm.py, jitter.py, samcalc_v3_1.py
**Priority:** high

**THREE-187 | Exhaustive minimal forbidden windows**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-185 with integer symmetric radii and h sharp singles. For b=1,h=1..8 the counts are 2,2,3,1,3,5,9,100 with largest effective radii 0,0,0,0,4,4,13,26. For b=2,h=5..8 counts 6,3,1,5 and radii 0,0,0,7. Each maximum has an explicit working added test. No control_outcome returned.
**Artifacts:** REPORT.md THREE-187, windows.md, windows.py, core.py, finite.py, batches.py, windows.log, w8.log, w8.err, windows_1_1.txt, windows_2_1.txt, windows_3_1.txt, windows_4_1.txt, windows_5_1.txt, windows_6_1.txt, windows_7_1.txt, windows_8_1.txt, windows_5_2.txt, windows_6_2.txt, windows_7_2.txt, windows_8_2.txt
**Priority:** high

**THREE-188a | Price controls and radius-seven rescue**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-188, radii 0..5 and 0..8 respectively. All 3002 and 24309 inventories through eight tests passed construction, all 923 and 5004 through six passed raw checks, 12938 and 13613 first-excluded center tuples failed through three. At b=2 four sharp plus radius seven give 17 versus 16 with eight. No control_outcome returned.
**Artifacts:** REPORT.md THREE-188, windows.md, change.py, change.log, change.err, change_demo.log, core.py, finite.py, batches.py, samcalc_v3_1.py
**Priority:** high

**THREE-48b | Search limits**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM eight trits. Last seven questions allowed an alternate, every j=1..7 hit 10001 states. Last 8..10, j=1,2,4,6 hit 120001 and j=7 succeeded. No control_outcome returned. Minimum late-node count open.
**Artifacts:** REPORT.md THREE-48, pivot8.py, pivot8.log, wider.py, wider.log, pivot8_7_8.json, pivot8_7_9.json, pivot8_7_10.json, core.py, endpoint.py, samcalc_v3_1.py
**Priority:** medium

**THREE-42b | Encoding diagnostics**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local height-19 sampled rows 271597 stretches in 5394527 entries. Top 254 width/jump pairs ~50.72%, dictionary not adopted. Histogram display pipe closed early, full counts retained. No control_outcome returned.
**Artifacts:** REPORT.md THREE-42, density.cpp, density, density.log, density.trace, distribution.cpp, distribution, distribution.log, distribution.trace
**Priority:** medium

**THREE-40b | Two-sided replacement checks**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Every endpoint replacement pair m+l≤N_t through t=12 passed local room check including 36315 at 12. No control_outcome returned.
**Artifacts:** REPORT.md THREE-40, replace_check.py, replace_check.log, endpoint.py, depth.log, finite.py, batches.py
**Priority:** medium

**THREE-31a | Oversized bin item**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, abstract cleanup (4,4,4), b=2. Initial cost rule allowed item above bin budget. Local assertion failed, no control_outcome returned. Replaced by THREE-30.
**Artifacts:** REPORT.md THREE-31, cleanup_initial.py, cleanup_initial.log, cleanup.py
**Priority:** medium

**THREE-31b | Unprotected branch**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, abstract cleanup five blocks of 256, b=2. Singleton bin still receives erroneous reports, local child assertion failed. No control_outcome returned. Replaced by THREE-30.
**Artifacts:** REPORT.md THREE-31, cleanup_unprotected.py, cleanup_unprotected.log, cleanup.py
**Priority:** medium

**THREE-31c | Protected branch checks**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Local abstract sequences lengths 1..5 at (A,r,b)=(32,3,1),(256,5,2),(2048,7,3) gave 62,363,1364 passing. SAMcalc b=1..4 retained just index 6 of 13 on protected path. No control_outcome returned.
**Artifacts:** REPORT.md THREE-31, cleanup.py, cleanup.log, protect.py, protect.log, samcalc_v3_1.py
**Priority:** medium

**THREE-25 | Guard loss and finite parameter scan**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, local R=3 q=20b replay b=1,2,4,8. R=4 q=b floor(sqrt b), standard d bound zero b=10,100,1000. 64 settings lift b=1000 to 8296, b=10^32 reaches ≥999999 ppm of leading expression. No control_outcome returned. Optimal d unsolved.
**Artifacts:** REPORT.md THREE-23–24, growing.py, growing.log, fast.py, fast.log, volume.py, samcalc_v3_1.py
**Priority:** medium

**THREE-04 | Finite checks**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local containment passed 836 designs n=2..5 q=0..5 b,e=0..1 with optimum costs checked for w_i=i+1. Binary nonzero priors n=1..8 matched tree depths 0..3.
**Artifacts:** REPORT.md THREE-04, robust.py, robust.log, samcalc_v3_1.py, mappings.txt
**Priority:** medium

**THREE-05 | Median shortcut**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local one noiseless threshold median agrees on [5,1,1,1] but gives 2.2 versus optimum 2 on [4,3,2,1].
**Artifacts:** REPORT.md THREE-04, robust.py, robust.log, example.py, example.log, samcalc_v3_1.py
**Priority:** medium

**THREE-08 | Batch checks**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Locally replayed 35 endpoint-using designs b=1..2 q=1..5 p=1..7, binomial checks R=1..8 b=0..8 and corrected packing traversal n=747,91,2012 for (R,q,b)=(3,20,1),(2,40,2),(4,15,1).
**Artifacts:** REPORT.md THREE-08–09, batches.py, batches.log, volume.py, volume.log, samcalc_v3_1.py
**Priority:** medium

**THREE-09 | Rounding correction**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local assert r failed for q=20 R=3 b=1 charging previous volume. THREE-07–08 replace it with current volume and final interval packing.
**Artifacts:** REPORT.md THREE-08–09, volume_initial.py, volume.py, volume.log
**Priority:** medium

**THREE-10 | Offset entropy**
**Status:** Unconditional
**Summary & key equation(s):** SAM native information. Uniform signed offsets R=3 b=1 give ln(7) nats, CERTIFIED_ENTROPY at 128 bits.
**Artifacts:** REPORT.md THREE-10, ent.json, ent.submit, ent.submitted.json, THREE_OFFSET ent.return.json
**Priority:** medium

**THREE-11 | Finite widths**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Exact general finite capacity for R≥3 batches sharing b flips left open by the volume inequalities, subsequently resolved in THREE-12.
**Artifacts:** REPORT.md THREE-08–09, volume.py, volume.log
**Priority:** medium

**THREE-35a | Cache and helper**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local binary triple-state loop interrupted after r=18 with million-entry cache full, endpoint reached r=20. First helper at r=0 assumed n=1 for nonempty fresh block, generalized to a+n. No control_outcome returned.
**Artifacts:** REPORT.md THREE-35, binary.py, binary.log, endpoint_first.py, endpoint.py, endpoint.log
**Priority:** medium

**THREE-35b | Constant cut**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local replay of four truths at depth five reached a constant maximizing cut. Assertion failed. Replaced by any separating cut since unchanged state fits the next depth. No control_outcome returned.
**Artifacts:** REPORT.md THREE-35, strategy_initial.py, strategy_initial.log, strategy.py, strategy.log
**Priority:** medium

**THREE-53a | Earlier run bound fails**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Local depth-six perfect profile (0,0,11,11,11,14) refutes the initial universal bound of two, corrected in THREE-53. No control_outcome returned.
**Artifacts:** REPORT.md THREE-53, island.py, island.log, core.py, perfect.py, outbox.jsonl lines 36–40
**Priority:** medium

**THREE-56a | Tie order matters**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM plus C++17. Original GNU sort conventions locally give 26 and 1473 bytes at widths 8,11. Imposing stable ties on those same trees costs 1259 and 56783. No control_outcome returned.
**Artifacts:** REPORT.md THREE-56, codec.cpp, codec, codec.sh, codec.log, many.cpp, many8.bin, many11.bin, basis8.txt, basis11.txt, sparse8_0.dat, sparse8_0.bin, sparse8_1.dat, sparse8_1.bin, sparse11_0.dat, sparse11_0.bin, sparse11_1.dat, sparse11_1.bin
**Priority:** medium

**THREE-52b | Layout enumeration through d=64**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. In THREE-52 parity layout model d=4..64, t=2,3,4 have respectively 8,4,0 successful d. No control_outcome returned.
**Artifacts:** REPORT.md THREE-52b, grammar.py, grammar.log, perfect.py
**Priority:** medium

**THREE-63a | Limited spread search**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM plus C++17. Same task m=2,3 exceeded 20 million visits. Local m=3 resolved in THREE-63b. No control_outcome returned.
**Artifacts:** REPORT.md THREE-63, spread.cpp, spread.sh, spread.log, budget.cpp, budget.log, basis11.txt
**Priority:** medium

**THREE-76 | Earlier smoothed entropy bounds**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Same joint law as THREE-74. Decreasing curvature f''=1/max(1,x) gives one nat regret, superseding initial 1+1/e for independent flips. Both strengthened by THREE-74.
**Artifacts:** REPORT.md THREE-76, outbox.jsonl lines 53–55
**Priority:** medium

**THREE-94b | A second switch swaps the answer**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local trial with the THREE-94 prefix and a second switch at the last cut swaps ranks 11 and 12 outside the single-change guarantee.
**Artifacts:** REPORT.md THREE-94, alarm_witness.py, alarm_witness.json cases 2 and 4, alarm_game.py, alarm.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** medium

**THREE-94c | Complete alarm counts**
**Status:** Unconditional
**Summary & key equation(s):** SAM-assisted interval tests. Zero losses through b for every transcript at (n,t,k,b,L)=(2,8,3,1,1),(3,10,4,1,0),(2,12,4,2,0),(2,16,6,3,1). Generic mean bound exceeds one here. Local flat zero-charge test passes with explicit flat branch. No control_outcome returned.
**Artifacts:** REPORT.md THREE-94, alarm_test.py, alarm_test.log, alarm_game.py, alarm.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** medium

**THREE-94e | Prefix policy replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus external prefix policy. (64,320,59,18,5) sample, front and even schedules need 270,248,216 reports respectively. Report-only sample replay recovers the full word. No control_outcome returned.
**Artifacts:** REPORT.md THREE-94, alarm64.log, alarm64_sample.json, alarm64_front.json, alarm64_even.json, alarm64_replay.txt, polarity64.json, alarm_game.py, alarm.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** medium

**THREE-96c | Protected cap receiver**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition with external planner, 64 trits, 320 reports, k=59,b=27,L=28. Sample, front, even schedules finish correctly at 270,264,237 reports. No control_outcome returned.
**Artifacts:** REPORT.md THREE-96, self64.log, self64_sample.json, self64_front.json, self64_even.json, self64_replay.txt, polarity64.json, self_game.py, selfcap.py, alarm_game.py, alarm.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** medium

**THREE-122b | Two-error price residual**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus external integer policies, uniform binary ordered search as in THREE-108. At t=24 subtract V_t(2)+(t+1)(2^t/N(t,1)−t−1) from 2^t/N(t,2) to obtain 47324558964/7028760973, converging along the sequence to c₂. Limiting error at 24 unknown.
**Artifacts:** REPORT.md THREE-122, finite_price.md, pricecheck.py, pricecheck.log, compact.log, double.log, predict.log, stable3.log, triple.log, samcalc_v3_1.py, all_orders.md
**Priority:** medium

**THREE-123a | Missing lower odd trials in preliminary argument**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. First solver omitted descent after failed tie trial. All 474 end pairs through 3 and uniform rows through 22 matched the repaired solver. No proof of universal equality claimed.
**Artifacts:** REPORT.md THREE-123, finite_price.md, triple.cpp, triple.log, triple_test.py, triple_test.log, stable3.cpp, stable3, stable3.log, stable3_test.py, stable3_test.log, finite.py, pricecheck.py, pricecheck.log
**Priority:** medium

**THREE-125b | Locally forbidden thresholds**
**Status:** Unconditional
**Summary & key equation(s):** SAM balanced_product with two-state integer transfer, THREE-125 with independent allowed-offset sets. Six-site mask repeated 1,2,4 times gives 7,49,2401 layouts. First two checked by enumeration locally. No control_outcome returned.
**Artifacts:** REPORT.md THREE-125, layouts.md, tiles7.py choices and check, tiles7.log, samcalc_v3_1.py
**Priority:** medium

**THREE-129a | Seven exceptional densities through 45**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-129. Positive gain over u occurs only at 2,5,8,10,31,34,35 among h=2,…,45. At 31 the gain is one.
**Artifacts:** REPORT.md THREE-129, freedom.md, slopecore.cpp, slopecore, compact.cpp, slopecore.log, slopecore.trace, slopeprice.py, slopeprice.log, outbox.jsonl line 87
**Priority:** medium

**THREE-129b | Is period four necessary?**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local child filter for a possible binary 1/4 case still allowed 36 abstract pairs. Initial restriction of response displacements to [−1,1] hit an assertion. Corrected rectangle enumeration uses [−2,1].
**Artifacts:** REPORT.md THREE-129, freedom.md, corners_prior.py, corners.py, corners.log, binarylocal.py, binarylocal.log
**Priority:** medium

**THREE-130a | Earlier window bounds**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-130. Potential spreads at most 36 and component bounds give 1782 sufficient edges. A direct avoiding path test with lowered endpoints gives 809. THREE-130 improves both.
**Artifacts:** REPORT.md THREE-130, pumping.md, spread.py, spread.log, trimlaw.py, trimlaw.log, pump.py, pump.log, tight.py, cycles.py, slopeprice.py
**Priority:** medium

**THREE-131a | Trimmed and full paths agree**
**Status:** Unconditional
**Summary & key equation(s):** No control_outcome returned. Locally all 456 comparisons on 19 tails with first bin counts in 310–399 agreed, including overfull and nearly full spent ends, covering periods 2 through 5.
**Artifacts:** REPORT.md THREE-131, pumping.md, wide_test.py, wide_test.log, wide.py, suffix.py, coupled.cpp, coupled, compact.cpp
**Priority:** medium

**THREE-132b | Independent finite comparisons of separated costs**
**Status:** Unconditional
**Summary & key equation(s):** No control_outcome returned. Local full path check on 15879 unordered end pairs with M≤9 and a,c≤10M+2, then 220 seeded K≥6 trials through M=2004 plus density tests. All matched.
**Artifacts:** REPORT.md THREE-132, separation.md, endscheck.py, endscheck.log, ends7.py, wide.py, suffix.py, compact.cpp, coupled.cpp, coupled
**Priority:** medium

**THREE-139b | Short group replay**
**Status:** Unconditional
**Summary & key equation(s):** No control_outcome returned. Locally 39564 tests recovered all ranks at T=4 through 14 with no fault or each single possible reversal, including M<6 via direct pairs. Minimum budget at and above each capacity checked.
**Artifacts:** REPORT.md THREE-139, optimum.md, split_read.py, split_read.log, best.log, curves.log, minimum.py, instrument.py, wave.py, tiles7.py, core.py, finite.py, batches.py, samcalc_v3_1.py
**Priority:** medium

**THREE-144b | Small suffix inventory**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Ordered transcript products ≤32 through b=4 and ≤48 through b=5 gave 135 and 280 suffix profiles. Reversal scans through r=60 grouped by permutation, transcript count, test cost and unrestricted pairs. Permuting (6,8) flips preference twice at b=4. Empty classes concern these finite scans only. No control_outcome returned.
**Artifacts:** REPORT.md THREE-144 survey, tail.md, tailprices.py, extendprice.py, multicross.py, periodic.py, finite.py, batches.py, prices32.log, prices32survey.log, prices48.log, prices48.err, multi32.log, multi48.log
**Priority:** medium

**THREE-152a | Rate test started too early**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local stronger coefficient test at p=3+x had negative rate coefficients for 3→4,3→5,5→6,7→8. Shifted checks at 1/2,3/4,1,2,3. Starting at 4 and bypassing 3→4 suffices for (34).
**Artifacts:** REPORT.md THREE-152, switches.md, commute.py, commcert.py, commute.log, commcert.log, samcalc_v3_1.py
**Priority:** medium

**THREE-162a | Small-size shifts missed**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local floors after dropping the remainder in THREE-161 matched all tested powers 10^1 through 10^6 at 4j−1 but missed 10 and 100 for j+2. At 100 the center near 81.868 gives 81 instead of 83.
**Artifacts:** REPORT.md THREE-162, boundary.md, phase_order.py, phase_order.log, orderfast.py, orderfast_initial.py, orderfast.log, million.log, samcalc_v3_1.py
**Priority:** medium

**THREE-93c | Memoized three-channel trials**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM signed primary orders, width 14 depth 27 with one flip. No control_outcome returned. At local limit 1.1 billion visits, axes 0,4,9 with factors 16 and 32, 0,5,9 with 16 and 0,5,10 with 32 remained inconclusive. No policy file produced.
**Artifacts:** REPORT.md THREE-93c, memo14.sh, memo14.log, memo.cpp, memo, basis14.txt, manyverify.cpp, manyverify
**Priority:** medium

**THREE-168a | Contiguity and spent count error**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local first version asserted contiguity after losing every fresh position and omitted newly spent ranks in left count. Both example and sweep raised AssertionError. Explicit rank mapping and corrected counting resolved both.
**Artifacts:** REPORT.md THREE-168, drift.md, jitter_initial.py, jitter_initial.log, jittercheck_initial.log, jitter.py, jitter.log, jittercheck.log, samcalc_v3_1.py
**Priority:** medium

**THREE-173a | A symmetric padding estimate is too coarse**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local capacities with symmetric spent ends at even lengths 8…36 show only six fresh fit at 36, insufficient for the proposed eight. Actual reach resolves by limiting total length to 50.
**Artifacts:** REPORT.md THREE-173, message.md, paritycert.py, paritycert.log, jitter.py
**Priority:** medium

**THREE-189a | Branch list coverage**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-189. Extremal construction matched through q=12,b=1..4, all raw patterns covered through q=8 there. For each b=1..3 additionally 62962 reports across 1473 banks through q=6 covered, including seed-116 ties. No control_outcome returned.
**Artifacts:** REPORT.md THREE-189, dominate.md, dominate.py, dominate.log, covercheck.py, covercheck.log, covercheck.err
**Priority:** medium

**THREE-190a | Unlimited error budget family**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM under THREE-190. Whether the two finite profile hypotheses hold for all b remains open. No control_outcome returned.
**Artifacts:** REPORT.md THREE-190, wings.md, wings.py, wings.log, wings.err, core.py, finite.py, batches.py
**Priority:** medium

**THREE-00 | Source identity and offline routes**
**Status:** Unconditional
**Summary & key equation(s):** Built-in SAM 3.1.0, staged source SHA-256 bda04cc58d0caf1af0ff6732b069c3b40f900d03c21c5af7cd51e4cdcd27f2e5. Three paired source and import digests match. Eleven retained live returns completed before admission ended. No control_outcome returned.
**Artifacts:** REPORT.md THREE-00, mappings.txt, samcalc_v3_1.py, sam_gaussian_kernel.py, test_v31.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md, UPGRADE_INDEX.md, READING_NOTES.md, newrank.md, firstguide.md, introduction.md, opening.md
**Priority:** medium

**THREE-93d | Fourteen-trit search with subtree reuse**
**Status:** Open / Diagnostic
**Summary & key equation(s):** External search on SAM signed readings, 14 trits, one wrong bit, 27 questions on axes 0,4,9, factor 96. At 1100000000 visits no verified three-axis policy. This leaves THREE-93 intact. No control_outcome returned.
**Artifacts:** REPORT.md THREE-93d and THREE-95d, reuse.cpp, reuse.sh, reuse.log, reuse.trace, memo.cpp, memo, basis14.txt, manyverify.cpp, manyverify
**Priority:** medium

**THREE-38b | Depth resource boundary**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local loop to 31 interrupted after 28 completed. Direct-mapped 2^26 slots, elapsed seconds recorded per completed depth only. No control_outcome returned.
**Artifacts:** REPORT.md THREE-38, depth.cpp, depth, depth.log
**Priority:** low

**THREE-54a | Stream name collision**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Initial local C++17 build failed on ambiguous data, fixed by renaming to policy_stream. No control_outcome returned.
**Artifacts:** REPORT.md THREE-54, manyverify_initial.cpp, manyverify.cpp, manyverify, check11.log
**Priority:** low

**THREE-52c | Five extra steps**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Same layout model t=5. Of 61 local cases 21 reached 100000 intermediate ceiling and 40 finished with no layout. No control_outcome returned.
**Artifacts:** REPORT.md THREE-52b, grammar.py, grammar.log rows prefixed 5, perfect.py
**Priority:** low

**THREE-62a | Consecutive axis search limit**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM plus C++17. Same 11-trit task with first 2..8 channels, each exceeded 2000000 visits locally. No control_outcome returned.
**Artifacts:** REPORT.md THREE-62, few.sh, few.log, portable.cpp, basis11.txt
**Priority:** low

**THREE-63c | Local budget diagnostics**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM plus C++17. Same task. Lower tried factors inconclusive before successes, pairs (3,6),(2,6) inconclusive for factors 1,4,16. No control_outcome returned.
**Artifacts:** REPORT.md THREE-63, budget.cpp, budget.sh, budget.log, basis11.txt
**Priority:** low

**THREE-68a | Empty posterior**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM plus Python. Disjoint certain bands at one trit give Z=0, so normalization is undefined. Local observation, no control_outcome returned.
**Artifacts:** REPORT.md THREE-68, evidence.py, post_check.py, post_check.log, arc.py, samcalc_v3_1.py
**Priority:** low

**THREE-71a | Low budget attempts**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM plus C++17. Eleven trits with 22 steps and one wrong report, 0 paired with each other axis inconclusive at factors 1,4,16. Pair 0,5 resolved at 64. No control_outcome returned.
**Artifacts:** REPORT.md THREE-71, pair.sh, pair.log, budget.cpp, basis11.txt
**Priority:** low

**THREE-71b | Other column distances**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM plus C++17. Pair 0 with offsets 1..4 at width 11 inconclusive with factors 64,256. No control_outcome returned.
**Artifacts:** REPORT.md THREE-71, extrapair.sh, extrapair.log, budget.cpp, basis11.txt
**Priority:** low

**THREE-77a | Empty cell representation**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Local harness indexed past an empty subtree represented by one zero, corrected by padding. No control_outcome returned.
**Artifacts:** REPORT.md THREE-77, spectrum_initial.py, spectrum.py, spectrum.log
**Priority:** low

**THREE-80b | Pair indexing**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Initial local cross-check used flat offset 5 for nested risk pair and raised IndexError. Corrected in tilt.py. No control_outcome returned.
**Artifacts:** REPORT.md THREE-80, tilt_initial.py, tilt.py, tilt.log, risk.jsonl
**Priority:** low

**THREE-84b | Guard criterion fails to certify**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. N=27,t=16,k=5,b=2 gives NG=90477>65536. Initial unpacking of absent scale failed locally. Corrected code reports inconclusive. No control_outcome returned.
**Artifacts:** REPORT.md THREE-84, guard_initial.py, guard_initial.log, guard.py, guard.log
**Priority:** low

**THREE-84c | Negative discarded probability**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Local code squared the binomial coefficient instead of the weight. All risk values from that attempt superseded by THREE-84a after correction and range assertion. No control_outcome returned.
**Artifacts:** REPORT.md THREE-84, guard_bad_tail.py, guard_bad_tail.log, guard.py, guard.log
**Priority:** low

**THREE-88b | Initial five-axis search cutoff**
**Status:** Open / Diagnostic
**Summary & key equation(s):** External search on SAM signed readings. No control_outcome returned. Local m=5 search ended at 60 million visits with cap 4. Resolved with more visits in THREE-93.
**Artifacts:** REPORT.md THREE-88, sub14.sh, sub14.log, basis14.txt, budget.cpp
**Priority:** low

**THREE-94d | Prefix guard does not fit**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local NG≥2^t at (n,t,k,b,L)=(2,11,4,2,0),(3,13,5,2,2),(3,15,6,3,0). Initial absent-scale TypeError corrected to explicit infeasibility.
**Artifacts:** REPORT.md THREE-94, alarm_initial.log, alarm_test.py, alarm_test.log, alarm_game.py, alarm.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** low

**THREE-96b | Earlier clipping still useful**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Under THREE-96 at t=12199,k=1217,n=4096 no tested b from 880 to 965 met the doubled unguarded risk allowance with L=b+1. THREE-91 alternatives do meet it for some b.
**Artifacts:** REPORT.md THREE-96, selfcap.py, selfcap.log, alarm.py, alarm.log, guard.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** low

**THREE-93b | Three-axis budget trials**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. At 14 trits and 27 comparisons with one lie, local search on axes 0,4,9 at both 8 and 64 stopped after 700000000 visits.
**Artifacts:** REPORT.md THREE-93b, narrow14.log, narrow14.sh, basis14.txt, widebudget.cpp, widebudget
**Priority:** low

**THREE-95c | Incomplete two-axis trials**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local searches at 11 trits and 22 questions with one lie and axes 0,j were inconclusive for j=1..10 at cap 4 and j other than 5,6 at cap 64.
**Artifacts:** REPORT.md THREE-95b, memo.cpp, memo, memo11.sh, memo11.log, basis11.txt
**Priority:** low

**THREE-101b | Clamp the decreasing iteration**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local unguarded lower endpoint version ran through 31. The exterior update now uses max(l,f(n)) to keep the next argument inside the domain. No incorrect root count observed in the first trial.
**Artifacts:** REPORT.md THREE-101, coupled_first.cpp, coupled.log, coupled.cpp, coupled, coupled46.log
**Priority:** low

**THREE-113b | Omitted edge cutoff**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local initial q≥1 restriction returned −1 instead of a feasible zero at t=6,b=1,L=(1,3),R=six zeros, propagating to an undercount at t=9. Corrected to q≥0 in THREE-113.
**Artifacts:** REPORT.md THREE-113, insert_initial.py, insert_initial.log, insert_debug.py, insert_debug.log, insert_test.py, insert_test.log, insert.py, core.py, finite.py
**Priority:** low

**THREE-114b | Packed cache stop**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local compact.cpp calculation targeting 51 stopped at the five-billion probe limit during height 50. No conclusion from this trial on N(50,1).
**Artifacts:** REPORT.md THREE-114, compact.cpp, compact.log
**Priority:** low

**THREE-121b | Native display and mantissa diagnostics**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local parse attempts hit commentary or truncation on displayed returns. Copied full JSON. Preliminary scientific display omitted the −1 exponent on final bounds, corrected in phase_cert.log.
**Artifacts:** REPORT.md THREE-121, phase_tasks.py, phase_cert.py, phase_mantissa.log, phase_cert.log, THREE_PHASE_MEAN phase_mean.show phase_mean.fullshow phase_mean.return.json, THREE_PHASE_DEN phase_den.show phase_den.fullshow phase_den.return.json
**Priority:** low

**THREE-122c | Inner counter limits**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local calls to compact F exceeded five billion at t=23 (unseeded) and 25 (price estimate). No capacity inferred from cutoff.
**Artifacts:** REPORT.md THREE-122, finite_price.md, double.cpp, predict.cpp, predict, compact.cpp, double.log, predict.log
**Priority:** low

**THREE-123b | Ternary solver budget**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Both local grouped implementations passed 1.2 billion calls at 23 rounds and stopped there.
**Artifacts:** REPORT.md THREE-123, finite_price.md, triple.cpp, triple.log, stable3.cpp, stable3, stable3.log
**Priority:** low

**THREE-127b | Obsolete tight edge**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local first attempt retained a deleted destination and raised KeyError on (0,0) when extracting a witness. Compare full surviving adjacency before termination.
**Artifacts:** REPORT.md THREE-127, layouts.md, slopeprior.py, slopeprice.py, slopecore.log, slopeprice.log
**Priority:** low

**THREE-128b | Reversed recurrence**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local coefficient reversal produced incorrect counts, e.g. 8 in place of 11 for L=5 with seven follow-ups. Both routines use oldest-first weights.
**Artifacts:** REPORT.md THREE-128, freedom.md, signage_prior.py, signage_prior.log, signage.py, signage.log, samcalc_v3_1.py
**Priority:** low

**THREE-140a | Earlier multiple-choice search and table timing**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local budget7.py evaluated multiple nearby residue candidates before (26) simplified selection. Shell monitoring of best.log found it absent during table generation. The separate 4338-trit large solver completed and recorded 50 successful replays. best.log subsequently completed.
**Artifacts:** REPORT.md THREE-140, optimum.md, minimum.py, minimum4338.log, budget7.py, budget113.log, budget4338.log, allwidth.py, curves.log, best.log
**Priority:** low

**THREE-153a | Initial floating order survey**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, 703 pairs 3≤m<n≤40 and 3000 samples at spacing 1/20 from p=3. Ignoring absolute differences below 10^−12, no second sign switch observed. No control_outcome returned.
**Artifacts:** REPORT.md THREE-153, switches.md, place.py, place.log
**Priority:** low

**THREE-153b | Slope survey derivative correction**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local auxiliary derivative of t/(1+t)² omitted factor (1−t)/(1+t), corrected separately for sizes 3–13 at eight t values. The exact signs in THREE-152 use polynomial derivatives directly.
**Artifacts:** REPORT.md THREE-153, switches.md, ratio.py, ratio.log, ratio_corrected.py, ratio_corrected.log, commute.py, commcert.py, commute.log, commcert.log
**Priority:** low

**THREE-187a | Single added cut sometimes insufficient**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM under THREE-187. No control_outcome returned. Locally adding sharp 1 to empty longest forbidden contexts failed at (h,b)=(1,1),(3,1),(5,2),(6,2), also to a single sharp 1 at (5,2). Increasing the starting bank supplied working witnesses.
**Artifacts:** REPORT.md THREE-187, windows.md, windows.py, windows.log, windows_1_1.txt, windows_3_1.txt, windows_5_2.txt, windows_6_2.txt, core.py, finite.py, batches.py
**Priority:** low

**THREE-191a | Uniform gaps do not always saturate**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, one-error threshold planning, g=2^d−d−t−1≥0 at t=0..11 and d=2..8. Local console check G(d+t,2^t,0)+g=2^(d+t) only at t≤1. No control_outcome returned.
**Artifacts:** REPORT.md THREE-191a, spacing.py planner, core.py, finite.py, batches.py
**Priority:** low

**THREE-191b | Cost at zero leading spent**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, one-error ordered search. Local console sweep of positive feasible n at r=2..12 gave cost(r,n,0)=(r+1)n only for n in {1,2}. No control_outcome returned.
**Artifacts:** REPORT.md THREE-191b, endpoint.py cost, finite.py, batches.py
**Priority:** low

**THREE-191c | Retained envelope widths**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, one-error ordered search. For winning rows in the retained merge at heights 17..23 maximum y−x was 336,452,642,879,880,1165,1429. No control_outcome returned.
**Artifacts:** REPORT.md THREE-191c, merge.py, merge23.log, rows.log, envelope.log, depth.log
**Priority:** low

**THREE-191d | Small reflected graph**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM internal _graph, three trits and band (−7,−3), console inspection gave 19 vertices per stage. No control_outcome returned.
**Artifacts:** REPORT.md THREE-191d, samcalc_v3_1.py lines 5109–5140
**Priority:** low

**THREE-191e | Exploratory offsets of square schedules**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, preliminary floating sums 3+Σ(10/m_j−8/m_j²) at m_j=j²+a, j=1..100000, a=2..11 ranged from about 10.38266 to 7.14232. THREE-159 supplies the rigorous a=2 interval. No control_outcome returned.
**Artifacts:** REPORT.md THREE-191e and THREE-159, marginal.md, squareorder.py, square_table.log
**Priority:** low

**THREE-191f | Additional two-arm and symmetric profiles**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM at seven singles, one error. Local room checks on six spent, six fresh, 6..12 spent, six fresh, six spent lost. Ten fresh with equal 10..17 spent sides gave 7..0 spare, then −1 through 20. No control_outcome returned.
**Artifacts:** REPORT.md THREE-191f, core.py, finite.py, batches.py, fullalphabet.py, fullalphabet.log
**Priority:** low

**THREE-190b | Long capacity sweep**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Console request for core.capacity(3b+2,b) over b=1..10 did not yield buffered values at the closeout checkpoint. wings.py targets b up to eight with separate profile checks. Only completed cases are used in THREE-190. No control_outcome returned.
**Artifacts:** REPORT.md THREE-190b, core.py capacity, finite.py, batches.py, wings.py, wings.log, wings.err, wings.md
**Priority:** low


## TWO · RESULTS_INDEX

**TWO-11 | Every schedule solved**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic. Any fixed nonempty TWO-3 schedule split at equal neighbors into alternating lengths k has maximum list 3∏(M(k)/3), attained by the zero record, M(k)=2^(k+1)+(−1)^k.
**Artifacts:** REPORT.md TWO-11 and TWO-3, factor.py, factor.txt, spacing.py, spacing.txt, back.py, scan.py, certify.py, certificate.txt, samcalc_v3_1.py, outbox.jsonl line 6
**Priority:** highest

**TWO-117 | A whole binary word from one forecast**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-111 the single exact (0,1) continuation probability uniquely determines every finite programmed word. Compare with the known-suffix seed, reversing order after an odd number of A letters. At D=9, 5662/8181 decodes to ABBAB.
**Artifacts:** REPORT.md TWO-117–118, popword.py, popword.txt, oddregister.py, oddregister.txt, outbox.jsonl line 83, readregister.py, readregister.txt. Local imports include family.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** highest

**TWO-142 | One conditional probability identifies a permutation signature**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, iid continuous samples or uniform permutation with at least one comparison and one more available. Exact conditional chance of changing direction identifies the entire comparison record up to simultaneous inequality reversal, even unknown length. Verified on all permutations of sizes 3..9.
**Artifacts:** REPORT.md TWO-142–143, turnread.py, turnread.txt, widthjet.py, popword.py, outbox.jsonl line 98. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** highest

**TWO-180 | Exact all-turn spacing transition**
**Status:** Unconditional
**Summary & key equation(s):** Odd-register gap through n letters Θ_D((1+2cos(π/D))^(−n)) for fixed odd 5≤D≤119. For fixed odd D≥121 it is O_D(b_D^(−n)) for some b_D>3. All 58 lower comparison certificates cover 1,311,038 states under TWO-179 arithmetic.
**Artifacts:** REPORT.md TWO-119,121–122,171–172,175,177–180, chainbound.py, chainbound.txt, slim.cpp, slimverify.py, replay81.py, samcalc_v3_1.py, widths.sh, low.txt, mid.txt, high.txt, slim59.txt, slim59.log, slimcheck59.txt, widths/genlow, widths/genmid, widths/genhigh, outbox.jsonl lines 126–129, widths/m2.edges, widths/m2.log, widths/m2.result, widths/m3.edges, widths/m3.log, widths/m3.result, widths/m4.edges, widths/m4.log, widths/m4.result, widths/m5.edges, widths/m5.log, widths/m5.result, widths/m6.edges, widths/m6.log, widths/m6.result, widths/m7.edges, widths/m7.log, widths/m7.result, widths/m8.edges, widths/m8.log, widths/m8.result, widths/m9.edges, widths/m9.log, widths/m9.result, widths/m10.edges, widths/m10.log, widths/m10.result, widths/m11.edges, widths/m11.log, widths/m11.result, widths/m12.edges, widths/m12.log, widths/m12.result, widths/m13.edges, widths/m13.log, widths/m13.result, widths/m14.edges, widths/m14.log, widths/m14.result, widths/m15.edges, widths/m15.log, widths/m15.result, widths/m16.edges, widths/m16.log, widths/m16.result, widths/m17.edges, widths/m17.log, widths/m17.result, widths/m18.edges, widths/m18.log, widths/m18.result, widths/m19.edges, widths/m19.log, widths/m19.result, widths/m20.edges, widths/m20.log, widths/m20.result, widths/m21.edges, widths/m21.log, widths/m21.result, widths/m22.edges, widths/m22.log, widths/m22.result, widths/m23.edges, widths/m23.log, widths/m23.result, widths/m24.edges, widths/m24.log, widths/m24.result, widths/m25.edges, widths/m25.log, widths/m25.result, widths/m26.edges, widths/m26.log, widths/m26.result, widths/m27.edges, widths/m27.log, widths/m27.result, widths/m28.edges, widths/m28.log, widths/m28.result, widths/m29.edges, widths/m29.log, widths/m29.result, widths/m30.edges, widths/m30.log, widths/m30.result, widths/m31.edges, widths/m31.log, widths/m31.result, widths/m32.edges, widths/m32.log, widths/m32.result, widths/m33.edges, widths/m33.log, widths/m33.result, widths/m34.edges, widths/m34.log, widths/m34.result, widths/m35.edges, widths/m35.log, widths/m35.result, widths/m36.edges, widths/m36.log, widths/m36.result, widths/m37.edges, widths/m37.log, widths/m37.result, widths/m38.edges, widths/m38.log, widths/m38.result, widths/m39.edges, widths/m39.log, widths/m39.result, widths/m40.edges, widths/m40.log, widths/m40.result, widths/m41.edges, widths/m41.log, widths/m41.result, widths/m42.edges, widths/m42.log, widths/m42.result, widths/m43.edges, widths/m43.log, widths/m43.result, widths/m44.edges, widths/m44.log, widths/m44.result, widths/m45.edges, widths/m45.log, widths/m45.result, widths/m46.edges, widths/m46.log, widths/m46.result, widths/m47.edges, widths/m47.log, widths/m47.result, widths/m48.edges, widths/m48.log, widths/m48.result, widths/m49.edges, widths/m49.log, widths/m49.result, widths/m50.edges, widths/m50.log, widths/m50.result, widths/m51.edges, widths/m51.log, widths/m51.result, widths/m52.edges, widths/m52.log, widths/m52.result, widths/m53.edges, widths/m53.log, widths/m53.result, widths/m54.edges, widths/m54.log, widths/m54.result, widths/m55.edges, widths/m55.log, widths/m55.result, widths/m56.edges, widths/m56.log, widths/m56.result, widths/m57.edges, widths/m57.log, widths/m57.result, widths/m58.edges, widths/m58.log, widths/m58.result
**Priority:** highest

**TWO-356 | Unrestricted forecast shrinkage at five levels**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc-assisted theorem. Over all distinct words of lengths ≤n at m=2, max(−log R₂)=gn+O(1), g=log(θ₉² r₉)/9≈0.099215. Any adjacent pair within fixed additive loss has bounded total length outside nine-runs.
**Artifacts:** REPORT.md TWO-356, TWO-161, TWO-300, TWO-350–354, lossfive.py, lossfive.txt, lossfive.log, fivewide.py, fivewide.txt, fivewide.log, fivecert.py, fivecert.txt, fivecert.log, fivetail.py, fivetail.txt, fivetail.log, mode2.py, landen.py, samcalc_v3_1.py, fivegate.py, fivegate.txt, fivegate.log, fivegate2.py, fivegate2.txt, fivegate2.log, fivesand2.py, fivesand2.txt, fivesand2.log, fivesand3.py, fivesand3.txt, fivesand3.log, mode2.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 209. Local imports include arch.py
**Priority:** highest

**TWO-364 | Every finite leading list stabilizes**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, five-level gap ratios. For each fixed K≥1 all pairs with fewer than K strictly better pairs eventually follow fixed ordered templates along each n modulo 18, for adjacent pairs or all pairs. A bounded number of neighboring words preserves the common repeating stretch.
**Artifacts:** REPORT.md TWO-356–364, ninemodes.py, ninemodes.txt, outbox.jsonl line 211. Local imports include arch.py, landen.py, mode2.py, samcalc_v3_1.py
**Priority:** highest

**TWO-366 | Derived sets count separated stretches**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, five levels, n fixed modulo nine. For centered adjacent scores the q−1 times iterated set of accumulation points equals the limits from at least q divergent maximal nine-stretches. Its maximum uses exactly q and decreases to minus infinity.
**Artifacts:** REPORT.md TWO-356, TWO-360, TWO-365–366, outbox.jsonl line 212
**Priority:** highest

**TWO-367 | Translation law for the hierarchy**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, five levels, n≡a modulo nine. The TWO-366 maxima satisfy C_{q+1}(a+r)=C_q(a)+J for q≥9, with J<0 the attained maximum intervening log contribution and r a maximizing length residue. At most eight lists need differ from a fixed maximizing one.
**Artifacts:** REPORT.md TWO-356, TWO-366–367, outbox.jsonl line 212
**Priority:** highest

**TWO-245 | Uniform precision law through all relative growth rates**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, D=2m+1, n,m→∞ independently. With exact optimal β_m, P=log(√π y)+y⁴/m, g=min_{y≥2}P/y² and F_n as in TWO-237, log(β_m^n δ_n)=min F_n−ng+O(1). Equivalently the subtracted scalar model gives the minimum spacing within a bounded factor. Constant unspecified.
**Artifacts:** REPORT.md TWO-191–201, TWO-215–221, TWO-237–249, outbox.jsonl lines 159–160
**Priority:** highest

**TWO-256 | Universal multiplicative prefactor**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, for arbitrary n,m→∞ including permutations, with cutoff 2 and exact optimal β_m, log(β_m^n δ_n)−A_m(n) tends to the same finite C_* by transporting fixed ends between lower and upper limit sequences. The constant cancels in asymptotic ratios of minimum spacings.
**Artifacts:** REPORT.md TWO-237–256, outbox.jsonl lines 161–162
**Priority:** highest

**TWO-201 | Unrestricted large-width optimizer and sharp first correction**
**Status:** Unconditional
**Summary & key equation(s):** For all sufficiently large m the odd-register β_m equals max over integer k≥2 of b(m,k), attained periodically by one chain length. Every optimizing periodic comparison signature has this form up to reflection and cyclic shift. Thus log β_m=log 4−(1+o(1))√(log m/m). Resolves asymptotic TWO-192a, with no explicit onset.
**Artifacts:** REPORT.md TWO-181–183,190–196,198–201, outbox.jsonl lines 136–141
**Priority:** highest

**TWO-166 | Sharp two bits of precision per turn letter**
**Status:** Unconditional
**Summary & key equation(s):** Uniform permutation forecasts, words through length n. Minimum gap 4^(−n+o(n)) by TWO-164 and interlacing across j ascending chains of k samples separated by one fall. Gap ≤16 binomial(2k,k)^(1−j)(1−2^(1−k))^(−2j). Resolves TWO-163 rate.
**Artifacts:** REPORT.md TWO-164, TWO-166, chainpair.py, chainpair.txt, cuts.py, outbox.jsonl lines 120–122. Local imports include family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py
**Priority:** highest

**TWO-6 | Almost sure information loss**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic. Alternating TWO-3 sensors from zero on iid uniform pairs gives log₂ list size per step tending almost surely and in mean to a constant in [0.482586464460,0.482586465299] by stationary entropy bounds at depth 12.
**Artifacts:** REPORT.md TWO-6, typical.py, typical.txt, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 4
**Priority:** highest

**TWO-23 | Gaussian switching converges to rises and falls**
**Status:** Unconditional
**Summary & key equation(s):** Odd D≥3, alternating from zero, U_D and iid uniform digit pairs as in TWO-20. Both time liminf and limsup of additional information per pair, in mean and almost surely, converge as D grows to 1/3 plus iid continuous uniform comparison entropy rate, between 1.237807998925 and 1.237808000269 bits.
**Artifacts:** REPORT.md TWO-22–24, labels.py, labels.txt, continuum.py, continuum.txt, family.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl lines 14–15
**Priority:** highest

**TWO-26 | Quantitative comparison law**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-25 for odd D≥9, all mean and almost sure time limit points of additional information per pair lie within H₂(2/D)+4/D+max(24/D²,H₂(4/D²)) of TWO-23. At D=3^12 this is ≤0.0000807706 bits.
**Artifacts:** REPORT.md TWO-25–26, error.py, error.txt, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 17
**Priority:** highest

**TWO-33 | Feedback beats every fixed plan asymptotically**
**Status:** Unconditional
**Summary & key equation(s):** TWO-30 iid hidden ternary experiment. Known deterministic 38-state lag-one controller has output entropy liminf ≥33719594703/30000000000 bits/step. Every fixed or lag≥5 plan has limsup ≤33537709253/30000000000, lag≥4 ≤33599667329/30000000000. Local integer checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-33, gap.py, gap.json, gap.txt, lag5.py, lag5.json, lag5.txt, fixedupper.py, lower.py, feedback.py, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl lines 19–21
**Priority:** highest

**TWO-39 | Four disjoint feedback bands**
**Status:** Unconditional
**Summary & key equation(s):** TWO-37 setting. Finer lag-three interval [1.1176587722,1.1177535614] exceeds lag-four [1.1175355049,1.1176079778], giving strict ordering from one through four. Local endpoint checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-39, fine.py, fine3.txt, fine4.txt, fine3.json, fine4.json, refined.py, boundgrid.py, line.py, geometry.py, gap.py, fixedupper.py, lower.py, feedback.py, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 25
**Priority:** highest

**TWO-40 | Exact reachable posterior set**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-30 all attainable posterior coordinates are 46 point labels plus exactly z=(rα+2β)/(r+2) for rational r≥1 on each of 15 segment labels. Branch updates r→1+2/r and r→r+1 generate every such r. Endpoint closure and prefix checks local, no control_outcome returned.
**Artifacts:** REPORT.md TWO-40, alphabet.py, alphabet.txt, reach.py, reach.txt, dense.py, dense.txt, labels.py, family.py, line.py, geometry.py, control.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl lines 26–27
**Priority:** highest

**TWO-48 | Support-independent efficient routes**
**Status:** Unconditional
**Summary & key equation(s):** TWO-30 from zero, single specified branch, variable posterior ratio r≥1 rational. Except r=1,2 all fifteen supports have identical efficient (time,probability) pairs attainable after two certain steps without further resets. Scalar recursion matched physical search at all reduced 3≤p≤100, 1≤q≤p. No control_outcome returned.
**Artifacts:** REPORT.md TWO-48, front.py, front.txt, auditfront.py, auditfront.txt, full.py, full.txt, transfercheck.py, transfercheck.txt, physical.py, dense.py, line.py, samcalc_v3_1.py, outbox.jsonl line 31. Local imports include alphabet.py, back.py, control.py, family.py, geometry.py, labels.py, reach.py, routes.py, scan.py, support.py
**Priority:** highest

**TWO-68 | Singular continuous law of surviving posteriors**
**Status:** Unconditional
**Summary & key equation(s):** From any variable segment, fresh independent uniform commands and hidden trits, condition on n successive nonreset steps. Final z=x/(x+y) converges in law to a common full-support measure on [1/2,1], atomless by TWO-69 and singular by TWO-70. Suffix W of length k after iid restart has limiting probability 2^a L(Wu)/[(2+√11)^k L(u)] for a A letters and positive leading eigenvector u of 2A+B.
**Artifacts:** REPORT.md TWO-66–70, laggraph.py, laggraph.txt, iidsurv.py, iidsurv.txt, renew.py, renew.txt, pressure.py, pressure.txt, outbox.jsonl lines 42–44. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, geometry.py, labels.py, line.py, physical.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py
**Priority:** highest

**TWO-76 | Exact probability of any rational interval**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-68 keep the first two column integrals V of TWO-76. Every rational interval probability belongs to Q(√11) by finite inverse descent plus a single pivot. At ratio ≤2 the answer is 72/175+18√11/1925. Offline SAMcalc coefficient packing and interval display.
**Artifacts:** REPORT.md TWO-76, distribution.py, distribution.txt, cdfexample.txt, outbox.jsonl line 48. Local imports include samcalc_v3_1.py
**Priority:** highest

**TWO-82 | Universal denominator phase**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-68 law at reduced p/q>1 the right mass over raw ratio width h/4^n times t^(−2n) tends to (p+2q)Z(p,q)G(q²h/9)/3 for h>0 and t=4/λ. Z sums finite inverse paths with weights 1/λ,1,8/λ². Left uses tG(2s), least one-sided zoom four, bilateral two.
**Artifacts:** REPORT.md TWO-71–82, resonance.py, resonance.txt, phasecheck.py, phasecheck.txt, tangent.py, tangent.txt, distribution.py, outbox.jsonl lines 51–52. Local imports include samcalc_v3_1.py
**Priority:** highest

**TWO-91 | Exact-dimensional surviving distribution**
**Status:** Unconditional
**Summary & key equation(s):** For μ of TWO-68, almost-sure local and full-measure Hausdorff dimension d=(h−H)/χ under left-eigenvector stationary reweighting. Forward and reverse letter entropies h,H and contraction χ give 0.8276687032<d<0.8387403254 by TWO-92.
**Artifacts:** REPORT.md TWO-91–92, dimension.py, dimension.txt, collisionentropy.py, dimprobe.py, distribution.py, words.py, outbox.jsonl line 63. Local imports include samcalc_v3_1.py
**Priority:** highest

**TWO-97 | Arithmetic criterion for extremal local dimension**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-68 let bₙ be the minimum B count among length-n closed images containing z. Lower (upper) local dimension equals α iff lower (upper) limit of bₙ/n vanishes. For corresponding b, α+b log₂(21/20)/(1+b log₂(9/8))≤d≤(α+2b)/(1−b), upper bound infinite at b=1.
**Artifacts:** REPORT.md TWO-97–98, holder.py, holder.txt, outbox.jsonl lines 66–69
**Priority:** highest

**TWO-102 | Exact sampler of the limiting law**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-68 with independent uniform input trits, nested intervals of lengths π(W) yield the exact base-three digits of z almost surely. Probability boundaries use integer pairs in 1,λ. Deterministic demonstration seed 116 yields +000-++-++ in 13 trits and 18 letters.
**Artifacts:** REPORT.md TWO-102, samplelaw.py, samplelaw.txt, guarded.py, streamdemo.txt, outbox.jsonl lines 70–71. Local imports include samcalc_v3_1.py
**Priority:** highest

**TWO-158 | Decode huge alphabets by signed comparison cuts**
**Status:** Unconditional
**Summary & key equation(s):** Odd D=2m+1≥5 and continuous permutations. O(n²) integer operations and O(n) integers for n samples using block counts binomial(m+k−1−s,k) or binomial(n,k). 6,138 small round trips and 120-letter examples including D=3^100 with 18,331-bit denominator.
**Artifacts:** REPORT.md TWO-158, cuts.py, cuts.txt, widthjet.py, popword.py, oddregister.py, wideregister.py, outbox.jsonl lines 109–110, GUIDE.md, cutsdemo.txt. Local imports include family.py, samcalc_v3_1.py, scan.py
**Priority:** highest

**TWO-212 | Joint alphabet and history transition**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, asymptotic rank-register spacing. For n→∞, D=2m+1, θ_n=n^(4/3)/(m(log n)^(1/3))→θ finite, log(4^n δ_n)/(n log²n)^(1/3) tends to min ∫[(u′)²+θu⁴+1/3] over nonnegative H¹₀ functions of unit squared mass on a free finite interval. Includes permutation limit at θ=0.
**Artifacts:** REPORT.md TWO-212–216, TWO-161–162, TWO-194–208, outbox.jsonl line 147
**Priority:** highest

**TWO-216 | Near-minimal spacing forces a single arch**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-212 including permutations, pairs attaining limiting cost to o(1) in scaled units give interpolants converging uniformly and strongly in H¹ after zero extension. One active stretch contains n−o(n) samples.
**Artifacts:** REPORT.md TWO-212–216, outbox.jsonl line 149
**Priority:** highest

**TWO-266 | Sharp maximum distortion coefficient**
**Status:** Unconditional
**Summary & key equation(s):** For n,m→∞ with n²/m bounded, across all distinct pairs through length n the maximum log finite-to-continuous gap ratio is (1/4+o(1))n²/m and the minimum is o(n²/m). Resolves TWO-264a.
**Artifacts:** REPORT.md TWO-263–270, outbox.jsonl lines 167–169
**Priority:** highest

**TWO-279 | First corner of maximum distortion**
**Status:** Unconditional
**Summary & key equation(s):** For 0<s≤2.83 the optimizer changes from three to four positive sites exactly once, between 2.7461206778088 and 2.7461206778089. SAMcalc interval bounds on stationary values and derivatives establish the crossing and slope change.
**Artifacts:** REPORT.md TWO-276–279, firstswitch.py, firstswitch.txt, firstswitch.log, landen.py, outbox.jsonl line 173. Local imports include arch.py, samcalc_v3_1.py
**Priority:** highest

**TWO-280 | Sharp long-history distortion including fixed ranks**
**Status:** Unconditional
**Summary & key equation(s):** For n/m→∞, m≥2 possibly fixed, h=m+1/2 and s=n/h, n log 4−max log R_m ∼ (3π²)^(1/3) h s^(1/3)(log s)^(2/3). R_m is the finite-to-continuous gap ratio of the same two words through n.
**Artifacts:** REPORT.md TWO-164, TWO-207–208, TWO-263, TWO-280–284, outbox.jsonl lines 174–176
**Priority:** highest

**TWO-305 | Exactly two exceptions for repeated runs**
**Status:** Unconditional
**Summary & key equation(s):** For each fixed positive integer k and all sufficiently large m the first-to-second singular ratio of B^k increases with m for k=1,2 and decreases for k≥3. The intermediate range 13 through 63 has positive c_k by seven polynomial iterations.
**Artifacts:** REPORT.md TWO-300–305, modemid.py, modemid.txt, modemid.log, mode2.py, mode2.txt, modeuniform.py, modeuniform9.txt, landen.py, samcalc_v3_1.py, outbox.jsonl line 186. Local imports include arch.py
**Priority:** highest

**TWO-323 | Phase and excess from certified profiles**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc residual and sensitivity estimates on the TWO-319 limiting model give C=0.76956091499660952, phase 1.01125772995073664 mod q and qU″(q)/2=0.02676684247906583 within 10⁻¹⁶ each. The values apply after the fixed-length rank limit.
**Artifacts:** REPORT.md TWO-323, lossseed2.py, lossseed2.txt, lossseed2.log, losslope.py, losslope.txt, losslope.log, lossanchor.py, lossanchor.txt, lossanchor.log, lossrate.py, lossfixed.py, lossfixed.txt, landen.py, samcalc_v3_1.py, outbox.jsonl line 195. Local imports include arch.py
**Priority:** highest

**TWO-336 | All-run sign switch displaced by two**
**Status:** Unconditional
**Summary & key equation(s):** For all sufficiently large integer m and every positive k, G−ψ(k/m) is negative through k=m+1, positive from m+2. Fixed k=m+h has scaled limit (108h−203)/1296 after multiplication by m².
**Artifacts:** REPORT.md TWO-336, modecompare.py, modecompare.txt, modecompare.log, modeuniform.py, mode2.py, mode2.txt, modemid.py, modemid.txt, landen.py, samcalc_v3_1.py, outbox.jsonl lines 201–202. Local imports include arch.py
**Priority:** highest

**TWO-343 | Uniform end cost with no upper duration limit**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-293 with m,S→∞, minimum length K≥K₀ sufficiently large and K=o(m), the maximal loss lies between p_m S+C−O(1/S+K/m) and p_m S+C+O(1/m). The rate is exact and C is TWO-323.
**Artifacts:** REPORT.md TWO-343, TWO-310, TWO-314, TWO-332, TWO-341–342, outbox.jsonl lines 205–206
**Priority:** highest

**TWO-348 | Exact 100-trit winner**
**Status:** Unconditional
**Summary & key equation(s):** For m=(3¹⁰⁰−1)/2 the unique positive integer maximizing mG(k,m)/k is 791110925097386843580046239260410748317606433444. SAMcalc intervals certify the grid and margin with TWO-345–347.
**Artifacts:** REPORT.md TWO-345–348, losswinner.py, losswinner.txt, losswinner.log, losspeak.py, lossrate.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 207. Local imports include arch.py
**Priority:** highest

**TWO-349 | Mixed periods at 100 trits**
**Status:** Unconditional
**Summary & key equation(s):** Transfer proof for m=(3¹⁰⁰−1)/2. Every nonconstant periodic sequence of runs ≥10⁸ has strictly lower limiting forecast shrinkage per comparison than the repeated TWO-348 winner.
**Artifacts:** REPORT.md TWO-349, TWO-345–348, losswinner.py, losswinner.txt, losswinner.log, losspeak.py, lossrate.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 208. Local imports include arch.py
**Priority:** highest

**TWO-360 | Only one growing stretch**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc-assisted theorem for all adjacent pairs at m=2 with H(n)+o(1) log score. Length outside one contiguous stretch of nines stays bounded. Otherwise the signed interaction D(−X)^t−2E(−Y)^t with E≠0 permits a strict improvement at fixed total length.
**Artifacts:** REPORT.md TWO-356–360, ninemodes.py, ninemodes.txt, ninemodes.log, mode2.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 210. Local imports include arch.py
**Priority:** highest

**TWO-53 | Pruning the unrestricted frontier**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-48 a reduced prefix p/q at binary scale e needs h≥e+ceil(log₂(p+q))−1 letters. This closes the unrestricted M^k(3) and all-input M^k frontiers through k=4 with k+1 pairs, superseding TWO-51D at k=3. No control_outcome returned.
**Artifacts:** REPORT.md TWO-53, prune.py, prune.txt, checkpoints.py, checkpoints.txt, front.py, outbox.jsonl line 33. Local imports include alphabet.py, back.py, control.py, dense.py, exactmat.py, examine.py, family.py, full.py, geometry.py, labels.py, line.py, physical.py, quotient.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py, words.py
**Priority:** high

**TWO-54 | Denominator bound**
**Status:** Unconditional
**Summary & key equation(s):** TWO-48 unrestricted zero-start rational posterior p/q, q>0 reduced. Frontier size O((1+log q)²), via decreasing integer slack and a short word after stripping forced letters. Direct reconstruction through branching denominator 200 and selected decimal-power examples up to 10^300+7. No control_outcome returned.
**Artifacts:** REPORT.md TWO-54, short.py, short.txt, slack.py, slack.txt, front.py, outbox.jsonl line 34. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, full.py, geometry.py, labels.py, line.py, physical.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py
**Priority:** high

**TWO-50 | Unbounded tradeoffs for repeated operations**
**Status:** Unconditional
**Summary & key equation(s):** TWO-40 nonreset words required to realize the same projective map M on all entering ratios at each of m checkpoints. Exactly m+1 efficient choices, time 45m+3j, probability multiplier (32/27)^j over all-short. From zero add common three-step preparation, intermediate supports free. Local replays m=1,2,3,5,10. No control_outcome returned.
**Artifacts:** REPORT.md TWO-50, checkpoints.py, checkpoints.txt, efficient.py, efficient.txt, exactmat.py, quotient.py, words.py, examine.py, front.py, full.py, physical.py, dense.py, line.py, samcalc_v3_1.py, outbox.jsonl line 32. Local imports include alphabet.py, back.py, control.py, family.py, geometry.py, labels.py, reach.py, routes.py, scan.py, support.py
**Priority:** high

**TWO-51 | First two unrestricted powers**
**Status:** Unconditional
**Summary & key equation(s):** Removing TWO-50 checkpoints leaves two and three efficient zero-start choices at M(3),M²(3) respectively. M² as an all-input map has three efficient choices as well.
**Artifacts:** REPORT.md TWO-51, powerseed.py, powerseed.txt, powers.py, powers.txt, efficient.txt, exactmat.py, quotient.py, words.py, examine.py, front.py, checkpoints.py, checkpoints.txt, outbox.jsonl line 32. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, full.py, geometry.py, labels.py, line.py, physical.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py
**Priority:** high

**TWO-47 | Reset-inclusive route optimization**
**Status:** Unconditional
**Summary & key equation(s):** TWO-30 single transcript from zero to a prescribed posterior. Pointwise mass dominance up to last point label closes after 544 pops. Ratio 32/17 on support 1 gives efficient times 14,15 with relative gain 8/3. At 85/44 on support 2 gain is 256/3. Local direct replay, no control_outcome returned.
**Artifacts:** REPORT.md TWO-47, full.py, full.txt, inventory.py, inventory.txt, physical.py, routes.py, dense.py, reach.py, alphabet.py, labels.py, family.py, line.py, geometry.py, control.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 30
**Priority:** high

**TWO-49 | Five efficient stopping times**
**Status:** Unconditional
**Summary & key equation(s):** TWO-48 reduced ratios with numerator 3…1500. Counts by frontier size 1…5 are 578976,99535,5441,227,1. At 1423/610 efficient times 34…38 each add a probability factor 4/3. Three example frontiers replayed on all supports. No control_outcome returned.
**Artifacts:** REPORT.md TWO-49, large.py, large.txt, front.py, front.txt, auditfront.py, auditfront.txt, full.py, full.txt, inventory.py, inventory.txt, physical.py, dense.py, line.py, samcalc_v3_1.py, outbox.jsonl line 31. Local imports include alphabet.py, back.py, control.py, family.py, geometry.py, labels.py, reach.py, routes.py, scan.py, support.py
**Priority:** high

**TWO-45 | Equal posterior with exponential probability spread**
**Status:** Unconditional
**Summary & key equation(s):** TWO-30 nonreset paths from variable support 33. Command codes 221020222 and 112000212 return to support 33 with proportional count maps at every ratio, factor two. Across m blocks, 2^m command choices have identical normalized block-end predictions with binomial probability multiplicities. First abstract matrix and projective collisions at seven letters. Local basis checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-45, words.py, words.txt, relation.py, relation.txt, loops.py, loops.txt, compare.py, compare.txt, transfercheck.py, transfercheck.txt, witnesses.py, witnesses.txt, physical.py, routes.py, program.py, dense.py, reach.py, alphabet.py, labels.py, family.py, line.py, geometry.py, control.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 29
**Priority:** high

**TWO-44 | Shortest versus most probable**
**Status:** Unconditional
**Summary & key equation(s):** TWO-30 from support 1,r=1 to support 1,r=32/17 without reset. Shortest 12 steps at best 88/3^12 versus optimal 13 steps 704/3^13. In abstract A,B words extra time benefits 2265 reduced ratios 1≤q≤p≤300. Direct matrix and physical checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-44, routes.py, routes.txt, compare.py, compare.txt, transfercheck.py, transfercheck.txt, words.py, physical.py, program.py, dense.py, reach.py, alphabet.py, labels.py, family.py, line.py, geometry.py, control.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 29
**Priority:** high

**TWO-42 | Sharp memory lifetime**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-30 from a reachable segment, supremum over starts and policies of probability to avoid point labels for n steps equals M(n)/3^n, M(n)=2^(n+1)+(−1)^n. Expected steps through first reset have supremum 19/4.
**Artifacts:** REPORT.md TWO-42, TWO-40, TWO-3, survival.py, survival.txt, dense.py, dense.txt, line.py, certify.py, certificate.txt, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 28. Local imports include alphabet.py, control.py, family.py, geometry.py, labels.py, reach.py, support.py
**Priority:** high

**TWO-41 | Program a posterior branch**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-40 construct commands and an attainable output transcript for any rational r≥1 and segment. Five ratios replayed at all 15 supports with exact counts. No control_outcome returned.
**Artifacts:** REPORT.md TWO-41, program.py, program.txt, dense.py, alphabet.py, reach.py, labels.py, family.py, line.py, geometry.py, control.py, support.py, back.py, scan.py, samcalc_v3_1.py
**Priority:** high

**TWO-37 | Strict first and second delay costs**
**Status:** Unconditional
**Summary & key equation(s):** TWO-30 deterministic causal ternary commands with lag L, output entropy per step. Achievable lower and universal upper asymptotic rates at L=1,2,3 in [1.1237404903,1.1242204224], [1.1183369637,1.1186737975], [1.1175918605,1.1179170245]. Covers all posterior coordinates by affine checks. No control_outcome returned.
**Artifacts:** REPORT.md TWO-37, sandwich.py, sandwich1.txt, sandwich2.txt, sandwich3.txt, potential1.json, potential2.json, potential3.json, refined.py, boundgrid.py, line.py, geometry.py, gap.py, fixedupper.py, lower.py, feedback.py, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl lines 23–24
**Priority:** high

**TWO-36 | Exact posterior cover**
**Status:** Unconditional
**Summary & key equation(s):** TWO-30 from zero, every reachable belief lies on one of 46 points and 15 segments indexed by 61 reachable supports. Endpoint verification closes the cover. Depth-nine exploration gave ranks one and two. No control_outcome returned.
**Artifacts:** REPORT.md TWO-36, geometry.py, geometry.txt, line.py, line.txt, control.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 22
**Priority:** high

**TWO-38 | Coarse mesh and reader demonstration**
**Status:** Unconditional
**Summary & key equation(s):** TWO-37 lag four coarse interval [1.1174393451,1.1177720562], earlier lag-two upper 1.1207164991 superseded. One twelve-digit replay left 60,240,96,15 histories. Missing lru_cache and json imports corrected. No control_outcome returned.
**Artifacts:** REPORT.md TWO-38, grid.py, grid.txt, refined.py, boundgrid.py, boundgrid.txt, sandwich.py, sandwich4.txt, reader.py, reader.txt, potential1.json, potential2.json, potential3.json, potential4.json, line.py, geometry.py, gap.py, control.py, samcalc_v3_1.py. Local imports include back.py, feedback.py, fixedupper.py, lower.py, reset.py, scan.py, support.py, typical.py
**Priority:** high

**TWO-34 | Uniform finite separation**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-33 the same controller strictly beats all lag≥5 and fixed sequences at every n≥1001, all lag≥4 at every n≥1402. These are sufficient lengths.
**Artifacts:** REPORT.md TWO-34, finitegap.py, finitegap.txt, gap.py, gap.json, gap.txt, lag5.py, lag5.json, lag5.txt, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py. Local imports include control.py, feedback.py, fixedupper.py, lower.py
**Priority:** high

**TWO-30 | First feedback gain**
**Status:** Unconditional
**Summary & key equation(s):** U345 zero carry, −i frame per step, command real input from past imaginary outputs, fresh iid uniform imaginary inputs. Maximum output entropy first beats all fixed plans at six, gain (27 log₂3+30 log₂5−108)/729 bits. Direct 729-path replay matched. No control_outcome returned.
**Artifacts:** REPORT.md TWO-30, adaptive.py, adaptive.txt, replay.py, replay.txt, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 18
**Priority:** high

**TWO-31 | Other reader costs**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-30 maximum record count and minimum expected list first improve by feedback at seven, 115 vs 111 records and 115497 vs 116253 ordered collisions.
**Artifacts:** REPORT.md TWO-31, criteria.py, criteria.txt, adaptive.py, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py
**Priority:** high

**TWO-32 | Incompatible optima**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-30 all six-step entropy maximizers give 46 records, 30519 collisions against respective optima 47 and 26343. At four steps 1485 versus 1269 collisions.
**Artifacts:** REPORT.md TWO-32, ties.py, ties.txt, criteria.py, criteria.txt, adaptive.py, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py
**Priority:** high

**TWO-29 | Fixed command rate separation**
**Status:** Unconditional
**Summary & key equation(s):** TWO-30 periodic zero and alternating −1,+1 give entropy rates in [1.074352042,1.074352043] and [1.116919237,1.116919239] bits respectively. Eight tested periodic schedules.
**Artifacts:** REPORT.md TWO-29, commands.py, commands.txt, block.py, family.py, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py
**Priority:** high

**TWO-27 | Feedback invariance of the limit**
**Status:** Unconditional
**Summary & key equation(s):** Same alternating rotation, zero start, odd D≥9 and iid uniform hidden inputs as TWO-26. Known deterministic commands for the measured input based on prior measured outputs preserve TWO-26 and hence the limiting constant.
**Artifacts:** REPORT.md TWO-27, TWO-26 and TWO-22, outbox.jsonl line 17
**Priority:** high

**TWO-25 | Exact finite comparison coupling**
**Status:** Unconditional
**Summary & key equation(s):** TWO-22 with fixed measured input and iid uniform hidden digits. Odd D≥3. Folded quantile coupling gives orientation disagreement probability ≤2/D after step one. Local joint-law checks on D=3,5,7,9,11,27,81,243, every |t|≤D−1 and |d|≤2. No control_outcome returned.
**Artifacts:** REPORT.md TWO-25, couple.py, couple.txt, labels.py, family.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 16
**Priority:** high

**TWO-24 | Bernstein entropy enclosure**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, entropy rate of rise/fall comparisons between consecutive iid continuous uniform numbers lies in [0.904474665592,0.904474666935] bits via depth-12 scaled Bernstein triangles. Local normalization passed. No control_outcome returned.
**Artifacts:** REPORT.md TWO-24, continuum.py, continuum.txt, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 15
**Priority:** high

**TWO-22 | Integer label recursion**
**Status:** Unconditional
**Summary & key equation(s):** TWO-20 setting. Given measured input, first n−1 rounded labels k=(a+b+t+d)/D determine and are determined by n readings. Local engine comparisons D=3 through five steps, D=9 through three. No control_outcome returned.
**Artifacts:** REPORT.md TWO-22, labels.py, labels.txt, family.py, scan.py, samcalc_v3_1.py
**Priority:** high

**TWO-20 | Uniform information ceiling**
**Status:** Unconditional
**Summary & key equation(s):** TWO-14 alternating from zero sensor and zero carry, odd D≥3, iid uniform pairs. For every ε>0, log₂ L_n/n≥log₂ D−1.2586143289−ε except with exponentially small probability. Almost sure and mean lower limits satisfy the bound without ε.
**Artifacts:** REPORT.md TWO-20, ceiling.py, ceiling.txt, samcalc_v3_1.py, outbox.jsonl lines 12–13
**Priority:** high

**TWO-19 | Nine-level typical uncertainty**
**Status:** Unconditional
**Summary & key equation(s):** SAM grouped trits. TWO-20 at D=9 gives almost sure and mean limiting loss in [1.9422082265,1.9438920588] bits per block by 177-state entropy bounds. Local D=3 comparison agrees with TWO-6. No control_outcome returned.
**Artifacts:** REPORT.md TWO-19 and TWO-6, block.py, block.txt, family.py, typical.py, typical.txt, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 12
**Priority:** high

**TWO-14 | Diamond walk theorem**
**Status:** Unconditional
**Summary & key equation(s):** SAM grouped trits D=3^h and mathematical extension to odd D=2m+1≥3. Balanced Gaussian U_D=(1−Di)/(D−i), zero carry, any nonempty TWO-3 sensor schedule at digit scale D. Split at equal neighbors. Maximum list D∏(K^(k−1)1)_0 over piece lengths k, K_ij=[|i|+|j|≤m], attained at zero. Direct checks h=1…4, alternating lengths 1…6. No control_outcome returned.
**Artifacts:** REPORT.md TWO-14, triangle.py, triangle.txt, family.py, scan.py, samcalc_v3_1.py, outbox.jsonl lines 7–8
**Priority:** high

**TWO-15 | Phase spectrum of ambiguity**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-14 nonzero K eigenvalues (−1)^k csc((2k+1)π/(2D)), 0≤k≤m. Alternating growth divided by D tends to 2/π. D=9 Phase9 checks all 25 coordinates. No control_outcome returned.
**Artifacts:** REPORT.md TWO-15, spectrum.py, spectrum.txt, triangle.py, family.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 9
**Priority:** high

**TWO-12 | Extremal schedules**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic. Under TWO-11 only fully alternating schedules attain M(n). Exactly schedules with isolated switches attain 3^r for r constant runs.
**Artifacts:** REPORT.md TWO-12, factor.py, factor.txt, edit.py, edit.txt, spacing.py, spacing.txt, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 6
**Priority:** high

**TWO-9 | Invisible local edit**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic. U345(3−i)=1−3i gives independent edits on disjoint switches of the zero record in TWO-11 with final invisible trit freely overwritten.
**Artifacts:** REPORT.md TWO-9, edit.py, edit.txt, spacing.py, spacing.txt, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 5
**Priority:** high

**TWO-8 | Infinite predictive memory**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic. Under TWO-6 after even negative witness length n≥2, next negative probability 2/9−1/(3M(n)) increases strictly. No finite deterministic exact predictor. Resolves TWO-7.
**Artifacts:** REPORT.md TWO-8 and TWO-3, infinite.py, infinite.txt, back.py, scan.py, certify.py, certificate.txt, samcalc_v3_1.py
**Priority:** high

**TWO-5 | Exponential tails and recurrences**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic. Under TWO-6, list size lies strictly between 1.28^n and 1.53^n except with exponentially small probability. Support and ordered collision counts obey recurrences of orders 9 and 12 from 23 and 16 classes.
**Artifacts:** REPORT.md TWO-5, support.py, support.txt, rates.py, rates.txt, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 3
**Priority:** high

**TWO-3 | Sharp switching law**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic. From zero U345 carry, each low-first step observes input real and output imaginary or input imaginary and output real. For n≥1 maximum list over all schedules and transcripts equals 2^(n+1)+(−1)^n, attained by alternating from sensor 0 with all pairs (−1,−1).
**Artifacts:** REPORT.md TWO-3, scan.py, back.py, back.txt, any_schedule.py, any.txt, max.py, max.txt, certify.py, certificate.txt, samcalc_v3_1.py, outbox.jsonl lines 1–2
**Priority:** high

**TWO-1 | Constant sensor**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic. Either fixed TWO-3 sensor leaves exactly three inputs for every attainable n≥1 record by 3y=5Y+4x modulo 3^n and symmetry.
**Artifacts:** REPORT.md TWO-1, scan.py, scan.txt, samcalc_v3_1.py, outbox.jsonl line 1
**Priority:** high

**TWO-2 | Unequal lists**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic. Under TWO-3 sensor schedule 010, 54 transcripts have size six and 27 size fifteen. Local total count check through n=10 for schedules in scan.txt, no control_outcome returned.
**Artifacts:** REPORT.md TWO-2, scan.py, scan.txt, samcalc_v3_1.py, outbox.jsonl line 1
**Priority:** high

**TWO-17 | Local inverse and minimal order**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-14 on the even subspace, sign conjugation turns inverse diamond transfer into (−1)^m times a two-neighbor average on the odd cycle. Constant-start central count recurrence has minimal order m+1. Local odd D=3…101 matrix checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-17, local.py, local.txt, spectrum.py, triangle.py, family.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 10
**Priority:** high

**TWO-21 | Periodic box kernel bridge**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, Fourier analysis. On D=2m+1≥3, sum of cyclic autocorrelations of length m and m+1 boxes has inverse I plus TWO-17 neighbor average on mean-zero functions, multiplier 1/(m²+(m+1)²) on constants.
**Artifacts:** REPORT.md TWO-21 and TWO-17, outbox.jsonl line 11
**Priority:** high

**TWO-55 | Live exact feedback identity**
**Status:** Unconditional
**Summary & key equation(s):** TWO-30 histogram compression after removing 729 ln 2 denominator. GEN5_LOG_EXPRESSION TWO_GAIN_ID COMPLETED with EXACT_LOG_EXPRESSION, exact_zero true. No control_outcome returned.
**Artifacts:** REPORT.md TWO-55, gain.py, gain.json, gain.submitted.json, gain.full.json, TWO_GAIN_ID, replay.py, replay.txt, adaptive.py, adaptive.txt. Local imports include back.py, control.py, reset.py, samcalc_v3_1.py, scan.py, support.py, typical.py
**Priority:** high

**TWO-56 | Fifth power without checkpoints**
**Status:** Unconditional
**Summary & key equation(s):** TWO-53 unrestricted M^k(3) and whole-map powers k=1…5. Exact bounded-memory enumeration closes k=5 with six efficient times from 228 to 243 in threes. Local checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-53 and TWO-56, fast.cpp, fast.txt, limits.py, limits.txt, scale.txt, prune.py, prune.txt, checkpoints.py, checkpoints.txt. Local imports include alphabet.py, back.py, control.py, dense.py, exactmat.py, examine.py, family.py, front.py, full.py, geometry.py, labels.py, line.py, physical.py, quotient.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py, words.py
**Priority:** high

**TWO-57 | Seven efficient times without checkpoints**
**Status:** Unconditional
**Summary & key equation(s):** TWO-53 unrestricted M^6(3) and whole-map power. Seven efficient zero-start times 273 through 291 in threes, each extra three steps multiplies branch probability by 32/27. Local checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-53 and TWO-57, fast.cpp, fast.txt row 6, limits.py, limits.txt, scale.txt, prune.py, prune.txt, checkpoints.py, checkpoints.txt, outbox.jsonl line 35. Local imports include alphabet.py, back.py, control.py, dense.py, exactmat.py, examine.py, family.py, front.py, full.py, geometry.py, labels.py, line.py, physical.py, quotient.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py, words.py
**Priority:** high

**TWO-58 | Unbounded efficient stopping times with only the final posterior specified**
**Status:** Unconditional
**Summary & key equation(s):** Composed Gaussian sensor from zero under TWO-48. Start P₀=(3,1), iterate Pᵢ=M A^Lᵢ Pᵢ₋₁ with sufficiently large integer Lᵢ depending on previous stages. Every A^H Pₘ target ratio (integer H≥0, any final segment) has exactly m+1 efficient times 3+H+Σ Lᵢ+45m+3j with successive probability factor 32/27. Same frontier after preparation for whole-map requirement.
**Artifacts:** REPORT.md TWO-48,50,58–59, checkpoints.py, checkpoints.txt, barriers.py, barriers.txt, barriercheck.py, barriercheck.txt, exactmat.py, words.py, quotient.py, prune.py, outbox.jsonl lines 36–38. Local imports include alphabet.py, back.py, control.py, dense.py, examine.py, family.py, front.py, full.py, geometry.py, labels.py, line.py, physical.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py
**Priority:** high

**TWO-59 | Six matrix classes for the separator**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-58, limiting competitive suffix W beginning with B and ending in B if h>0 has W=2^d A^h M A^j with h=0,2 and j=−2,0,2. Exact adjusted frontiers (45,10),(48,15), latter only for negative j. Extra h=4 or j=4 cases same pattern. Local checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-59, barriers.py, barriers.txt, barriercheck.py, barriercheck.txt, exactmat.py, words.py, quotient.py, prune.py, outbox.jsonl line 38
**Priority:** high

**TWO-61 | Constructive spacing for unbounded frontiers**
**Status:** Unconditional
**Summary & key equation(s):** TWO-58 with integer stage i≥1, K=68i, J=ceil(log₂(K+4)), C=J+23, F=K+C+(K+C+1)C, R=57i+F+C+2, Lᵢ≥F+R+C+J+4. Equality gives Ω(√(log q / log log q)) efficient choices along these reduced denominators. Twelve stages yield 13 efficient times 388118…388154 by threes. Local checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-58,59,61, stagespace.py, stagespace.txt, prune.py, barriers.py, barriers.txt, barriercheck.py, barriercheck.txt, outbox.jsonl line 39. Local imports include exactmat.py, quotient.py, words.py
**Priority:** high

**TWO-62 | Square-root growth in denominator bits**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-61 replace F by K+C+(min(K,4C)+C+1)C. Then Lᵢ can be linear in i and maximum frontier for reduced targets with ≤B denominator bits is Ω(√B). Twelve stages give 13 efficient times 138598…138634. Local checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-58–62, linearspace.py, linearspace.txt, stagespace.py, stagespace.txt, prune.py, barriers.py, barriers.txt, barriercheck.py, barriercheck.txt, outbox.jsonl line 40. Local imports include exactmat.py, quotient.py, words.py
**Priority:** high

**TWO-63 | Thirteen efficient times replayed on one final target**
**Status:** Unconditional
**Summary & key equation(s):** Composed Gaussian graph, TWO-48 and TWO-65 with m=12, support 1, no intermediate checks required in the target. All 13 branches replayed at times 7454 through 7490 by threes, exponents 120 through 180 by fives relative to raw target. Local replay, no control_outcome returned.
**Artifacts:** REPORT.md TWO-63–65, compact.py, compact.txt, compact_codes.txt, checkpoints.py, full.py, linearspace.py, prune.py, limitdepth.py, limitdepth.txt, outbox.jsonl line 41. Local imports include alphabet.py, back.py, control.py, dense.py, exactmat.py, examine.py, family.py, front.py, geometry.py, labels.py, line.py, physical.py, quotient.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py, words.py
**Priority:** high

**TWO-64 | Maximum limiting inverse A counts**
**Status:** Unconditional
**Summary & key equation(s):** Exact inverse recurrence from A^h M(2) until first one or two, h=0,2,…,12. Maximum A counts 38,49,51,53,55,57,59 respectively. Separate B counts and bulk-call maxima retained. Local checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-64, limitdepth.py, limitdepth.txt, prune.py, outbox.jsonl line 41
**Priority:** high

**TWO-65 | Shorter initial separators**
**Status:** Unconditional
**Summary & key equation(s):** In TWO-61 stages 1≤i≤60 may use C=J+23, R=57i+2C+3 and L=R+59+2C+J+6. The inverse comparison uses row sums of W bounded by 2^(a+C) for a letters A and positive W⁻¹U.
**Artifacts:** REPORT.md TWO-58–65, compact.py, compact.txt, compact_codes.txt, limitdepth.py, limitdepth.txt, linearspace.py, prune.py, outbox.jsonl line 41. Local imports include alphabet.py, back.py, checkpoints.py, control.py, dense.py, exactmat.py, examine.py, family.py, front.py, full.py, geometry.py, labels.py, line.py, physical.py, quotient.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py, words.py
**Priority:** high

**TWO-69 | Two inverse steps exclude atoms**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-68 reweight by S/L. Two-step incoming mass multiplier is uniformly ≤28/(2+√11)²<1, including overlap endpoints.
**Artifacts:** REPORT.md TWO-69, pressure.py, pressure.txt, outbox.jsonl line 44
**Priority:** high

**TWO-70 | Thin full-measure cover and finite histograms**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-68 a full-measure set has Hausdorff dimension ≤47/50 by summing powers of interval lengths for growth ≥1.771^k. Finite iid-restart histogram at length 18 from (1,1) puts 0.540398 rounded in [0.65,0.70). Local only, no control_outcome returned.
**Artifacts:** REPORT.md TWO-70, pressure.py, pressure.txt, outbox.jsonl lines 43–44
**Priority:** high

**TWO-66 | Hidden independent arithmetic**
**Status:** Unconditional
**Summary & key equation(s):** On the unique nonreset edges with fresh uniform simulated commands, every label fixes the first two letters. The third-letter A count c has successor multisets 223,123,113 respectively for c=1,2,3. After first B among letters from second onward, further letters iid with A probability 2/3 before survival weighting.
**Artifacts:** REPORT.md TWO-66, laggraph.py, laggraph.txt, renew.py, renew.txt, outbox.jsonl line 42. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, geometry.py, iidsurv.py, labels.py, line.py, physical.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py
**Priority:** high

**TWO-67 | Four-mode survival law**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-68 survival probability has multipliers (2±√11)/9,−2/9,1/9 from n=2, mean reset time infimum 94/57 and supremum 309/88. Local direct checks on all 15 labels at (1,1),(1,0),(7,5) through 13 steps, no control_outcome returned.
**Artifacts:** REPORT.md TWO-67, iidsurv.py, iidsurv.txt, renew.py, renew.txt, laggraph.py, laggraph.txt, outbox.jsonl line 43. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, geometry.py, labels.py, line.py, physical.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py
**Priority:** high

**TWO-71 | Rationality via maximal concentration**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-68, interior z=r/(r+1). For α=log₂((2+√11)/4) the mass in radius h is Θ(h^α) exactly at rational r and o(h^α) otherwise. Reweight ν by 1/f with f=2^(2−r) for r≥2 and f(r)=f(2/(r−1)) below two to bound the inverse weights. Local constant checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-68–75, holder.py, holder.txt, outbox.jsonl lines 45–47
**Priority:** high

**TWO-72 | Sharp uniform interval bound**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-71 every interval of length h has mass O(h^α), by maximizing a width-corrected interval mass. Thus full-measure Hausdorff dimension is at least α.
**Artifacts:** REPORT.md TWO-71–72, holder.py, holder.txt, outbox.jsonl line 45
**Priority:** high

**TWO-73 | Two-sided rational concentration**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-71, each side of each interior rational has mass Θ(h^α) on width h by repeated A at two and transport via a finite word.
**Artifacts:** REPORT.md TWO-71–73, holder.py, holder.txt, outbox.jsonl line 46
**Priority:** high

**TWO-74 | Irrational decay**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-71, h^(−α) times the radius-h mass tends to zero at every irrational by the nondecreasing inverse path for its upper limit.
**Artifacts:** REPORT.md TWO-71–74, holder.py, holder.txt, outbox.jsonl line 47
**Priority:** high

**TWO-75 | Flat endpoints**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-68 at z=1/2 and 1, width-h masses are O(exp(−c/h)) for some c>0 from B runs and inverse A.
**Artifacts:** REPORT.md TWO-69,71,75, outbox.jsonl line 46
**Priority:** high

**TWO-77 | Certified pivot**
**Status:** Unconditional
**Summary & key equation(s):** Live GEN3_COMPLEX_SOLVE 192-bit rational block representation of (λI+2A)V(2)=2AU gives COMPLETED, CERTIFIED_SOLVE enclosing all four exact coefficients. No control_outcome returned.
**Artifacts:** REPORT.md TWO-77, pivot.json, pivot.submitted.json, TWO_PIVOT, pivot.preview.txt, pivot.full.json, pivotcheck.py, pivotcheck.txt, distribution.py. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-78 | Singular continuous zoom profile**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-68 each interior rational point has a singular increasing limiting side profile on fourfold scales. With ν=(S/L)μ at z=2/3, t=4/λ and F the right mass, F(h)=t²F(4h)+E(h) for 0<h≤1/12, E exponentially small. Normalized side and bilateral masses oscillate.
**Artifacts:** REPORT.md TWO-78, tangent.py, tangent.txt, distribution.py, outbox.jsonl line 49. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-81 | Exact fundamental zoom**
**Status:** Unconditional
**Summary & key equation(s):** The TWO-78 right profile G has maximal α-cusps precisely at positive rational widths. Its smallest scaling symmetry above one is four by discrete log periods, rational roots and TWO-79.
**Artifacts:** REPORT.md TWO-71–81, tangent.py, tangent.txt, outbox.jsonl line 50. Local imports include distribution.py, samcalc_v3_1.py
**Priority:** high

**TWO-79 | Certified nonzero phase difference**
**Status:** Unconditional
**Summary & key equation(s):** For G,t from TWO-78, G(1/12)−G(1/24)/t in (0.0041710062792352,0.0041710062792355). Three terms after F suffice with truncation below 10^(−200) at the four displayed widths. Local bounds, no control_outcome returned.
**Artifacts:** REPORT.md TWO-79, tangent.py, tangent.txt, distribution.py, outbox.jsonl line 50. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-80 | Sharp endpoint asymptotics**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-68 μ and TWO-69 ν the ratio tail above R→∞ is Θ(R λ^(−R)), and through 1+ε is Θ(ε^(−1) λ^(−2/ε)) as ε→0+.
**Artifacts:** REPORT.md TWO-75,76,80, distribution.py. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-83 | Finite phase and amplitude examples**
**Status:** Unconditional
**Summary & key equation(s):** TWO-82 gives 121 contributing paths in 59 exponent pairs at 1423/610. For 3/2,5/2,7/2 and h=3/16 the rescaled and vertically adjusted right masses at depth five start 0.330924769,0.329780960,0.329780176. Local observations, no control_outcome returned.
**Artifacts:** REPORT.md TWO-83, resonance.py, resonance.txt, phasecheck.py, phasecheck.txt, tangent.py, tangent.txt, distribution.py. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-84 | Complete classification of finite cutoff graphs**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-76 use every applicable inverse on r>1, stopping at endpoints and two, allowing simultaneous equations. All rationals close. An irrational closes iff its first forced reduction into (2,3) is x=(√33−1)/2 or y=(x+5)/3. Uses parity of primitive forms and permutation of incoming edges for negative conjugates.
**Artifacts:** REPORT.md TWO-84–86D, quad.py, quad.txt, quad2.py, quad2.txt, quad3.py, quad3.txt, irrational.py, irrational.txt, outbox.jsonl lines 53–60. Local imports include distribution.py, samcalc_v3_1.py
**Priority:** high

**TWO-85 | Exact CDF through a quadratic irrational**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-84 probability through x is (−1751524+225664706√11)/982689659, and every finite-graph cutoff still yields Q(√11). Checked by substitution and four pairs of bracketing rational cuts, no control_outcome returned.
**Artifacts:** REPORT.md TWO-85, irrational.py, irrational.txt, distribution.py, outbox.jsonl line 54. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-87 | Common fractional exponent of finite-graph irrationals**
**Status:** Unconditional
**Summary & key equation(s):** For every irrational cutoff under TWO-84 with finite inverse graph, both side masses are asymptotic to C h^s with point-dependent C>0. Exact equation p D₁^s+q D₂^s=1 defined in REPORT.md TWO-87 gives 1.433266706242180255889<s<1.433266706242180255917. Local SAMcalc interval checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-87–88, exponent.py, exponent.txt, outbox.jsonl lines 55 and 61. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-88 | Irrational log ratio and convergence**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-87 log D₁/log D₂ is irrational by even roots modulo powers of two. Two delayed positive averages with opposite side exchange and conserved weighted integral enforce equal limiting normalized masses.
**Artifacts:** REPORT.md TWO-88, exponent.py, exponent.txt, outbox.jsonl line 61. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-89 | Two return generators and the earliest exact collision**
**Status:** Unconditional
**Summary & key equation(s):** Unscaled matrices fixing x of TWO-84 form the free commutative monoid on P=A²B² and R=BAB³ in matrix order. PR=RP cancels to the earliest exact relation of TWO-45. SAMcalc column checks and binomial multiplicity checks through selected depths up to ten, no control_outcome returned.
**Artifacts:** REPORT.md TWO-45,84,88–89, returnwords.py, returnwords.txt, exactmat.py, words.py, words.txt, outbox.jsonl line 62. Local imports include quotient.py, samcalc_v3_1.py
**Priority:** high

**TWO-90 | Complete transfer classes from x to finite-graph irrational targets**
**Status:** Unconditional
**Summary & key equation(s):** In TWO-89 notation U=A²B³ and V=BAB² map x to y. UP=2VR explains the earliest projective pair. Cross-family projective equality U P^a R^b ∼ V P^c R^d for nonnegative exponents iff a=c+1 and d=b+1. Other finite-graph targets add forced letters.
**Artifacts:** REPORT.md TWO-45,84,89–90, returnwords.py, returnwords.txt, relation.py, relation.txt, exactmat.py, words.py, outbox.jsonl line 62. Local imports include quotient.py, samcalc_v3_1.py
**Priority:** high

**TWO-92 | Certified bounds by interval cuts and projective collisions**
**Status:** Unconditional
**Summary & key equation(s):** TWO-91 stationary experiment with exact 1024-bin conditional information and normalized products of all 2^19 words. 415694 projective classes, 68 reduced positive last-letter weight ratios. H between 0.00394499358202 and 0.01123551828769 nats. Local checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-92, dimension.py, dimension.txt, collisionentropy.py, dimprobe.py, distribution.py, words.py, outbox.jsonl line 63. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-94 | Uniform interior lower mass and inverse CDF regularity**
**Status:** Unconditional
**Summary & key equation(s):** For μ of TWO-68 every interval of width h inside a fixed compact interior subinterval in r or z has mass ≥c h^(38/25) for some c>0. Inverse CDF locally Hölder 25/38. The 47-round lower sum on 2048 bins is at least 206513755575695/205891132094649. Local certificate, no control_outcome returned.
**Artifacts:** REPORT.md TWO-94, lowerbound.py, lowerbound.txt, subgrow.py, outbox.jsonl lines 64–65. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-95 | Truncation obstruction from discriminant seventeen**
**Status:** Unconditional
**Summary & key equation(s):** For the TWO-94 transfer truncated to at most thirteen subtractions, no power gives all row sums >1 at exponent 1.5. At cutoff five through thirteen the closed pair from δ=(√17−3)/2 has threshold 1.5089227375228855… . Local checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-95, trap.py, trap.txt, exponent.py, outbox.jsonl line 65. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-98 | Penalized inverse estimate**
**Status:** Unconditional
**Summary & key equation(s):** TWO-71 normalized inverse weights satisfy a+(21/20)b≤1. For 0<η≤1, ε>0, bₙ≥ηn and hₙ=2^(−n(1+η log₂(9/8)+ε)), radius-hₙ mass is O(hₙ^α (21/20)^(−ηn)) via endpoint tails.
**Artifacts:** REPORT.md TWO-71,72,75,97,98, outbox.jsonl lines 66,68–69
**Priority:** high

**TWO-99 | Zero-dimensional residual set**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-68 points with lower local dimension α form a dense Gδ of Hausdorff dimension zero. A dense Gδ subset also has upper local dimension ≥1.
**Artifacts:** REPORT.md TWO-97–99, outbox.jsonl lines 66–67
**Priority:** high

**TWO-100 | Sparse addresses give irrational extremizers**
**Status:** Unconditional
**Summary & key equation(s):** Outermost-first blocks A^(2i+2eᵢ)B, i≥1 and eᵢ binary, give distinct irrational points with dimension α and vanishing normalized mass. Cylinder separation through eight blocks and zero-sequence enclosures to fifteen blocks checked locally, no control_outcome returned.
**Artifacts:** REPORT.md TWO-100, sparseaddress.py, sparseaddress.txt, exactmat.py, words.py, outbox.jsonl line 67. Local imports include quotient.py, samcalc_v3_1.py
**Priority:** high

**TWO-103 | Independent containment checks**
**Status:** Unconditional
**Summary & key equation(s):** Local only, no control_outcome returned. For widths 1,4,10,20 at seeds 0 through 63, quadratic-field suffix reconstruction verifies source interval containment, failure with one fewer trit, and both output endpoints for the direct sampler.
**Artifacts:** REPORT.md TWO-103, samplelaw.py, samplecheck.py, samplecheck.txt, distribution.py, exactmat.py. Local imports include quotient.py, samcalc_v3_1.py, words.py
**Priority:** high

**TWO-104 | Streaming by integer residuals**
**Status:** Unconditional
**Summary & key equation(s):** TWO-102 with row updates, interval comparison by shifting both coefficients and upper guard seven. Same output and letter depth in direct and guarded tests at the selected widths through 3000, no control_outcome returned.
**Artifacts:** REPORT.md TWO-104, samplelaw.py, residual.py, residual.txt, guarded.py, guarded.txt, outbox.jsonl lines 71–73. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-105 | Near-entropy source consumption**
**Status:** Unconditional
**Summary & key equation(s):** For independent uniform trits and TWO-102–104, as output width m grows, expected and almost-sure source length per digit →h/χ, letters per digit →log(3)/χ. Entropy per digit →d trits. Overhead h/(h−H)<1.021 under TWO-91–92.
**Artifacts:** REPORT.md TWO-91–92,105, dimension.py, dimension.txt, guarded.py, samplelaw.py, outbox.jsonl line 70. Local imports include collisionentropy.py, dimprobe.py, distribution.py, samcalc_v3_1.py, words.py
**Priority:** high

**TWO-106 | Quadratic expected bit complexity**
**Status:** Unconditional
**Summary & key equation(s):** Guarded stream of TWO-104 under the independent trit model with schoolbook arithmetic uses O(m²) expected bit operations and O(m) expected peak bits. The shifted coefficient length has bounded moments because 2|λ′|/λ<1.
**Artifacts:** REPORT.md TWO-106, guarded.py, samplelaw.py, outbox.jsonl line 72. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-107 | Three implementation timings**
**Status:** Unconditional
**Summary & key equation(s):** Local one-shot process CPU times in seconds at 10000 output trits, seed 116, guarded 0.30407, residual 2.89153, direct 12.70720. All match and use 8674 input trits, 16727 letters. Guarded alone at 30000 took 2.38082. No control_outcome returned.
**Artifacts:** REPORT.md TWO-107, speedlaw.py, speedlaw.txt, samplelaw.py, residual.py, guarded.py, outbox.jsonl line 73. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-108 | Self-delimiting binary register inside a Gaussian carry**
**Status:** Unconditional
**Summary & key equation(s):** D=2m+1≥5, U_D from TWO-14 with +i frame and zero initial carry, iid uniform hidden digits. Every binary word has its own reachable posterior on one 3D−2 element support. In even t coordinates the first curvature is negative for A, positive for B and zero at seed. Reverse differences recover every symbol without a supplied length.
**Artifacts:** REPORT.md TWO-108–110, wideregister.py, wideregister.txt, family.py, scan.py, forecastmatrix.py, forecastmatrix.txt, outbox.jsonl lines 74–77. Local imports include forecast.py, oddregister.py, samcalc_v3_1.py
**Priority:** high

**TWO-109 | Zero-start command compiler**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-108 use AA preparation and terminal (0,0). A length-n word needs n+3 input/response pairs with D L x compatible hidden strings. Choose predecessor s,d from target s′,d′ via X+Y=s′+d, Y−X=s−Dd′.
**Artifacts:** REPORT.md TWO-109, wideregister.py, wideregister.txt, widegraph.py, widegraph.txt, outbox.jsonl lines 75–77. Local imports include family.py, samcalc_v3_1.py, scan.py
**Priority:** high

**TWO-110 | Grouped physical replay**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc carry_step grouped D=9 for all 511 words up to eight and D=27 for BAAAB. Support, counts, decoding and forecast checks. Finite state-set exploration at 3,5,7,9. Local only, no control_outcome returned.
**Artifacts:** REPORT.md TWO-108–110, widegraph.py, widegraph.txt, wideregister.py, wideregister.txt, family.py, scan.py, outbox.jsonl lines 75–77. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-111 | Odd register with universal two-thirds threshold**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-108 prepare odd t with k=±1 at second step and finish (0,1). Support fixed of size 3D−5. Probability of another (0,1) is below, equal to or above 2/3 according as last letter is A, word empty or last letter B.
**Artifacts:** REPORT.md TWO-111–112, oddregister.py, oddregister.txt, oddgraph.py, oddgraph.txt, wideregister.py, forecastmatrix.py, forecastmatrix.txt, outbox.jsonl lines 79–80,82. Local imports include family.py, forecast.py, samcalc_v3_1.py, scan.py
**Priority:** high

**TWO-112 | Odd physical replay**
**Status:** Unconditional
**Summary & key equation(s):** D=5 by GaussianRational modular reduction and D=9 by grouped carry_step, all words through length seven. D=27 BBAA. Support, count and normalized forecast checks. Odd state-set search at 3,5,7,9. Local only, no control_outcome returned.
**Artifacts:** REPORT.md TWO-112, oddregister.py, oddregister.txt, oddgraph.py, oddgraph.txt, widegraph.py, wideregister.py, outbox.jsonl line 80. Local imports include family.py, samcalc_v3_1.py, scan.py
**Priority:** high

**TWO-113 | Continued fractions on odd five-level register**
**Status:** Unconditional
**Summary & key equation(s):** D=5 under TWO-111. Start ratio two, A sends r to 1+1/r and B to r+1. Every rational above one has a unique word.
**Artifacts:** REPORT.md TWO-113, oddregister.py, oddregister.txt, outbox.jsonl line 79. Local imports include family.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-114 | Dyadic forecast determinants and complete prediction readout**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-108 or TWO-111 let O have rows LA^j from j=0 through dimension minus one. Absolute determinant 2^(m(m+3)/2) even, 2^(m(m+1)/2) odd. Thus invertible on counts modulo every odd modulus, exact normalized forecasts recover word. Odd cosine modes omit last even mode. Local checks m=2,3,4,5,13 on words through length eight, no control_outcome returned.
**Artifacts:** REPORT.md TWO-114, forecastmatrix.py, forecastmatrix.txt, forecast.py, wideregister.py, wideregister.txt, oddregister.py, oddregister.txt, outbox.jsonl lines 76,80–81. Local imports include family.py, samcalc_v3_1.py, scan.py
**Priority:** high

**TWO-115 | Two predictions read even top**
**Status:** Unconditional
**Summary & key equation(s):** TWO-108 even register. First two zero probabilities give moments of j and j². Orthogonal quadratic residual gives last letter or empty status. Local checks through depth ten at D=5,7,9,11,27, no control_outcome returned.
**Artifacts:** REPORT.md TWO-115, forecast.py, forecast.txt, forecastmatrix.py, forecastmatrix.txt, outbox.jsonl line 78. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-116 | One-prediction tie**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** TWO-108 even D=5. First opposite-ending tie by max length fourteen has D f₁=789/233. Through length seventeen D=7,9 have no ties. For D=5,7,9,11,27 first threshold crossings in B^n A then A or B at n=5,8,11,14,40. Local observations, no control_outcome returned.
**Artifacts:** REPORT.md TWO-116, forecast.py, forecast.txt, tieprobe.py, tieprobe.txt, wideregister.py, outbox.jsonl line 79. Local imports include family.py, samcalc_v3_1.py, scan.py
**Priority:** high

**TWO-118 | Two forecasts decode the even register**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-108 the first two zero forecasts recover the entire word because right cumulative action cannot increase sign changes. Both readers checked for all lengths ≤9 at D=5,7,9,11,27 and length 1600 at D=9. Local checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-117–118, popword.py, popword.txt, wideregister.py, wideregister.txt, oddregister.py, outbox.jsonl line 84, readregister.py, readregister.txt. Local imports include family.py, samcalc_v3_1.py, scan.py
**Priority:** high

**TWO-119 | Sharp most-recent-bit accuracy**
**Status:** Unconditional
**Summary & key equation(s):** TWO-111 nonempty words of length ≤n with n≥2. Nearest below and above 2/3 are B^(n−2)AA and B^(n−2)AB. At fixed m gaps asymptotic to 4(m−1)²/(3Dm(m+1)n) and 2(m−1)²/(3D(m+1)n).
**Artifacts:** REPORT.md TWO-119–120, oddgap.py, oddgap.txt, popword.py, outbox.jsonl line 85. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-121 | Sharp full forecast spacing**
**Status:** Unconditional
**Summary & key equation(s):** TWO-111 at D=5,7,9,11,27, spacing among first probabilities for all words through length n is Θ((1+2cos(π/D))^(−n)). Z distance contracts exactly by ρ=1/(1+2cos(π/D)) on A. At D=9 full precision is about 0.963 n trits.
**Artifacts:** REPORT.md TWO-119–122, blockcone.py, blockcone.txt, spectralgap.py, spectralgap.txt, oddgap.py, oddgap.txt, outbox.jsonl lines 86–87. Local imports include family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-122 | Block removal certificate**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-121 the positive minor and row comparisons terminate at respective maximum prefix depths 4,5,8,11,45 for D=5,7,9,11,27. SAMcalc 100-trit endpoints with integer propagation. Local checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-122, blockcone.py, blockcone.txt, outbox.jsonl line 87. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-124 | Reversal contracts on a programmed pair**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** D=27 seed and BBBAA contradict the unrestricted reversal expansion idea. Ratio of Z distances after and before is between 0.862845796619455 and 0.862845796619456 by SAMcalc interval. No control_outcome returned.
**Artifacts:** REPORT.md TWO-124, reversal.py, reversal.txt, revcounter.py, revcounter.txt, oddregister.py, spectralgap.py. Local imports include family.py, oddgap.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-125 | One forecast identifies even an infinite past profile**
**Status:** Unconditional
**Summary & key equation(s):** Composed odd register D=2m+1, m≥2, normalized B upper ones and A=BJ. Arc over [(m+1)/D,2m/D] with ℓ¹ error ≤D times forecast error and reflected Gray order in most recent letters first.
**Artifacts:** REPORT.md TWO-125–126, outbox.jsonl lines 88–89,91
**Priority:** high

**TWO-126 | Sharp memory diameter**
**Status:** Unconditional
**Summary & key equation(s):** Same odd register on weakly decreasing nonnegative nonzero inputs. Maximum normalized depth-n ℓ¹ diameter Θ_m(1/(n+1)) by B concentration and A log contraction ≤1−1/m.
**Artifacts:** REPORT.md TWO-126, outbox.jsonl line 89
**Priority:** high

**TWO-127 | Rational points of the profile arc**
**Status:** Unconditional
**Summary & key equation(s):** Odd register m≥2. Rational normalized vectors exactly endpoints and finite seed images by integer sum descent. Interior finite images have exactly two infinite addresses.
**Artifacts:** REPORT.md TWO-127, outbox.jsonl line 91
**Priority:** high

**TWO-128 | Dense corners at finite programs**
**Status:** Unconditional
**Summary & key equation(s):** Odd register m≥3. One-sided tangent planes before normalization at seed are spans with e₁ or ones. All finite programs inherit corners. For D=9 first-coordinate slopes 27/10 and 27/20.
**Artifacts:** REPORT.md TWO-128 and example after TWO-130, arcslopes.py, arcslopes.txt, popword.py, oddregister.py, wideregister.py, outbox.jsonl lines 90–91. Local imports include family.py, samcalc_v3_1.py, scan.py
**Priority:** high

**TWO-129 | Strict differentiability elsewhere**
**Status:** Unconditional
**Summary & key equation(s):** Odd register m≥3 at irrational normalized vectors. Secants converge via projective contraction of absolute pair minors every twelve complete blocks B^(n−1)A, n≥1.
**Artifacts:** REPORT.md TWO-129, outbox.jsonl lines 90–91
**Priority:** high

**TWO-131 | Every interior rational forecast at D=7 is programmable**
**Status:** Unconditional
**Summary & key equation(s):** Mathematical odd register m=3, p rational in (4/7,6/7). More generally rows (a,b,−d) integral with a,d>0 and t=a+b<d reach a zero at a finite program. B preserves H=2ad+bt, A pays t(a+d−t), negative payments covered by preceding positives.
**Artifacts:** REPORT.md TWO-131, rowwalk.py, rowwalk.txt, outbox.jsonl line 92
**Priority:** high

**TWO-132 | Sharp linear bound in integer energy**
**Status:** Unconditional
**Summary & key equation(s):** In TWO-131 the length is O(H). General allowed rows (1,t−1,−t−1), integer t≥1, take exactly t² letters, H=t²+t+2.
**Artifacts:** REPORT.md TWO-132, outbox.jsonl line 93
**Priority:** high

**TWO-133 | Cutoff and rational scalar question for wider profiles**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local only, no control_outcome returned. Mean offset j(m−1)/(2q), 1≤j<q, q=20,100,250 leaves 0,0,1 at m=3 and 11,87,235 at m=4 after 2000 tests. At m=3,j=233,q=250 extended check reaches length 3734. No repeat seen for m=4..7,q=2..99 in first 100 iterations.
**Artifacts:** REPORT.md TWO-133, rowwalk.py, rowwalk.txt, rowlong.txt, outbox.jsonl line 93
**Priority:** high

**TWO-134 | Every eventually A forecast at D=9 is cubic**
**Status:** Unconditional
**Summary & key equation(s):** Odd register D=9 with finite outer word and infinite A tail. A³−3A²+I=−hhᵀ for unscaled A and h=(1,0,−1,−1). Rational annihilators of the limiting A vector are multiples of hᵀ, unreachable by pulling back a scalar test.
**Artifacts:** REPORT.md TWO-134, cubicpast.py, cubicpast.txt, popword.py, oddregister.py, outbox.jsonl line 94. Local imports include family.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-135 | Mixed periods require a unit root**
**Status:** Unconditional
**Summary & key equation(s):** Odd D=9 mixed periodic tail, arbitrary finite prefix. Trace M exceeds absolute inverse trace so no quadratic pair. Rational scalar requires a linear factor X±1 and a dual eigenrow.
**Artifacts:** REPORT.md TWO-135, outbox.jsonl line 95
**Priority:** high

**TWO-136 | AAB backward closure**
**Status:** Unconditional
**Summary & key equation(s):** D=9 odd eventual AAB cycles have irrational forecast. Eigenrow (1,1,−1,−4) has only seven predecessors including itself under iterated sign-compatible inverses, none arithmetic.
**Artifacts:** REPORT.md TWO-136, predecessors.py, predecessors.txt, outbox.jsonl line 95
**Priority:** high

**TWO-137 | Short mixed periods cannot yield rational forecasts**
**Status:** Unconditional
**Summary & key equation(s):** D=9 odd all mixed periods length 2..20 and any finite prefix. Only AAB powers up to rotation have ±1 root, excluded by TWO-136.
**Artifacts:** REPORT.md TWO-137, periodboth.py, periodboth.txt, periodcount.py, periodcount.txt, periodfix.py, popword.py, outbox.jsonl line 95. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-138 | Unbounded runs certified by binomial coefficients**
**Status:** Unconditional
**Summary & key equation(s):** D=9 odd mixed periods with 1..3 As, arbitrary finite prefix, always have irrational scalar forecast. Same for 4..5 As outside cyclic block patterns (1,2,1,2) and (1,2,1,2,2) with 2 denoting ≥2. Degree per run ≤4.
**Artifacts:** REPORT.md TWO-138, periodpoly.py, periodpoly.txt, periodfix.py, popword.py. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-139 | Cubic bracket resolves the four-A exception**
**Status:** Unconditional
**Summary & key equation(s):** Resolves k=4 in TWO-138a. D=9 odd, period blocks (1,x,1,y), 2≤x≤y, arbitrary prefix. For x≥100 unique unit-test root above x lies strictly between g−1 and g, g=(x³+9x²+2x+3)/3. Smaller x checked by exact bisection. Only AAB repetition at equality, already excluded.
**Artifacts:** REPORT.md TWO-139, periodpower.py, periodpower.txt, bracket4.py, bracket4.txt, periodpoly.py, periodfix.py, popword.py, outbox.jsonl line 96. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-143 | Width expansion in Bernstein coefficients**
**Status:** Unconditional
**Summary & key equation(s):** Odd register fixed finite word, D→∞. Forecast p_D=p_∞+C/D+O_word(D⁻²), p_∞ the permutation forecast, C computed by integrated correction g updated as Ag or Bg+f. All A gives C=0.
**Artifacts:** REPORT.md TWO-143–144, widthjet.py, widthjet.txt, popword.py, outbox.jsonl line 97. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-144 | Nonmonotone width response**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. Odd BAA at D=9,27,81 first falls then rises, p_∞=35/54 and C=−11/486.
**Artifacts:** REPORT.md TWO-144, widthjet.py, widthjet.txt, popword.py, outbox.jsonl line 97. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-144a | Sign of first width correction**
**Status:** Open / Diagnostic
**Summary & key equation(s):** All chronological words through length 12 containing B had C of sign (−1)^(1+number of trailing As). General law initially unresolved. The universal sign is proved in TWO-145–146. No control_outcome returned.
**Artifacts:** REPORT.md TWO-144, widthjet.py, widthjet.txt, popword.py, outbox.jsonl lines 97–98. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-145 | Last continuation fixes the side of the permutation limit**
**Status:** Unconditional
**Summary & key equation(s):** Resolves TWO-144a. For any fixed chronological odd-register word containing B and ending in exactly j copies of A, sign(C)=(−1)^(j+1) in the D→∞ forecast expansion. Ratio g/f increases strictly after B and A reverses.
**Artifacts:** REPORT.md TWO-143–146, widthjet.py, widthjet.txt, popword.py, outbox.jsonl lines 97–102. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-146 | Endpoint inequality for mixtures of truncated powers**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, H positive mixture of (v−x)₊^k with integer k≥1, 0<v≤1, finite H(0), prefix 0<t≤1 of mass F and mean μ. Then (k+2)μH(0)+(k+1)(t−μ)H(t)≥(k+1)F, by convex root comparison.
**Artifacts:** REPORT.md TWO-146, outbox.jsonl lines 101–102
**Priority:** high

**TWO-148 | Weak zigzag generating series**
**Status:** Unconditional
**Summary & key equation(s):** Odd D≥3. Scaled totals Vₙ of weak alternating signatures have generating series √(1−z²/D²)(sec+tan)(D arcsin(z/D))−z/D. Scalar recurrence checked via SAMcalc transfer_recurrence through n=60 at D=3,5,7,9,11,27,81.
**Artifacts:** REPORT.md TWO-148, zigcount.py, zigcount.txt, samcalc_v3_1.py, outbox.jsonl line 103
**Priority:** high

**TWO-149 | The all-turn correction tends to π/12**
**Status:** Unconditional
**Summary & key equation(s):** Fixed n≥2 samples, q=D⁻², eₙ continuous alternating probabilities. Vₙ=eₙ+q(n−5)eₙ₋₂/6+Oₙ(q²). Coefficient of q in Vₙ₊₁/Vₙ tends to π/12 as n grows.
**Artifacts:** REPORT.md TWO-148–150, zigcount.py, zigcount.txt, zigmono.py, zigmono.txt, outbox.jsonl lines 103–104. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-150 | All-turn monotonicity at every odd width**
**Status:** Unconditional
**Summary & key equation(s):** For integer n≥3 the forecast after n−2 A letters decreases strictly with odd D≥3 and has strictly positive first derivative in q at zero. Polynomial certificate through n=15 and spectral bounds for n≥16.
**Artifacts:** REPORT.md TWO-150, zigmono.py, zigmono.txt, zigcount.py, zigcount.txt, outbox.jsonl line 104. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-151 | Minimizing trit width equals word length**
**Status:** Unconditional
**Summary & key equation(s):** Odd register word BA^j at D=3^h, h≥1. For even j≥2 unique minimum at h=j+1. For odd j≥1 forecast decreases strictly with width. F_j=(1+1/D)V_(j+2)−V_(j+3), forecast F_(j+1)/F_j. At j=30 unrestricted odd minimum D=533439169055395.
**Artifacts:** REPORT.md TWO-151–154, crosswidth.py, crosswidth.txt, crossgroup.py, crossgroup.txt, crossproof.py, crossproof.txt, zigcount.py, zigmono.py, widthjet.py, popword.py, outbox.jsonl lines 105–106. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-152 | Rational curvature certificates**
**Status:** Unconditional
**Summary & key equation(s):** TWO-151 in x=1/D on [0,1/3], 1≤j≤60. Rational interpolation has positive curvature for even j, positive slope for odd j. Neighbor checks exact for grouped widths.
**Artifacts:** REPORT.md TWO-152, crossproof.py, crossproof.txt, crossgroup.py, crossgroup.txt, crosswidth.py, zigcount.py, zigmono.py, widthjet.py, popword.py. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-153 | Uniform spectral curvature**
**Status:** Unconditional
**Summary & key equation(s):** For j≥61 in TWO-151 spectral interpolation in x∈[0,1/3] is strictly convex, with piecewise P″>0.4 and P″<0.7 for x≤0.01. Value plus derivative plus half second derivative norm error below 0.00003 relative to x/sin(πx/2) in absolute difference.
**Artifacts:** REPORT.md TWO-150, TWO-153
**Priority:** high

**TWO-154 | Unrestricted minimizing width asymptotic**
**Status:** Unconditional
**Summary & key equation(s):** Odd BA^j first forecast correction scales as (−1)^(j+1)K/3^j, K=16(2/π)²/[243(1−2/π)²]. For even j the minimizing odd D divided by 3^j tends to π/(6K). Exact neighbor checks j=2,4,…,30.
**Artifacts:** REPORT.md TWO-151–154, crosswidth.py, crosswidth.txt, zigcount.py, widthjet.py, popword.py, outbox.jsonl lines 105–106. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-155 | Compute arbitrary forecasts without width-sized storage**
**Status:** Unconditional
**Summary & key equation(s):** Odd D≥3, U=(2/D)BJ, T=(2/D)B satisfy TU=U[(2/D)11ᵀ+(2/D)I−T]. Prefix length L and j turns need O(L³+(L+j)²) rational operations, O(L+j) stored rationals. Checked 508 cases against matrix reader.
**Artifacts:** REPORT.md TWO-155, wordseries.py, wordseries.txt, widthjet.py, popword.py, zigcount.py, outbox.jsonl line 107. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-156 | Prefix law of the minimizing width**
**Status:** Unconditional
**Summary & key equation(s):** Fixed odd-register word w ending B followed by even j turns, j→∞. Minimizing odd width ∼π·3^j/(6K(w)), K=(4r/27)∂_x[P_x(−r/3)/P_x(r)] at zero, r=2/π. Grouped exponent eventually j+d, minimizing (π/12)3^(−2d)−K3^(−d) uniquely over integers.
**Artifacts:** REPORT.md TWO-143, TWO-145–146, TWO-150, TWO-153, TWO-155–156, wordseries.py, wordseries.txt, outbox.jsonl line 107. Local imports include family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py, zigcount.py
**Priority:** high

**TWO-157 | Arbitrarily large alphabet offsets**
**Status:** Unconditional
**Summary & key equation(s):** Prefix B^(n−1)AB in TWO-156, even j→∞ first and n→∞ second, K∼16/(27n), optimal exponent minus j is log₃ n+O(1). At j=14, n=100 the minimum over offsets −1..7 was 4. At j=18 scaled correction extrema recorded across all B-ending prefixes of length 1..8.
**Artifacts:** REPORT.md TWO-157, prefixwidth.py, prefixwidth.txt, wordseries.py, wordseries.txt, widthjet.py, popword.py, zigcount.py, outbox.jsonl line 108. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-159 | Adaptive minority comparison cuts**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-158 with d minority inequalities and m infinite for permutations, O(n+(d+1)min(m,d+1)) encoding and O(n min(m,d+1)) decoding integer operations via lazy prefix counts. 5,115 short round trips plus 200-letter summand measurements.
**Artifacts:** REPORT.md TWO-159, sparsecuts.py, sparsecuts.txt, cuts.py, outbox.jsonl line 111. Local imports include family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-160 | Uniform linear forecast precision**
**Status:** Unconditional
**Summary & key equation(s):** Across all odd D≥5 the minimum gap through n letters is ≥49^(−n)/1000. Continuous permutation and widths with 4 dividing m have ≥16^(−n)/1000. Optimal order Θ(n) trits for bounded absolute measurement error.
**Artifacts:** REPORT.md TWO-160–162, outbox.jsonl lines 112–114
**Priority:** high

**TWO-161 | Continuous rectangle propagation**
**Status:** Unconditional
**Summary & key equation(s):** Permutation ordered profiles on the extremal branches. Row-normalized by maximal mass, a chronological A then k−1 Bs retains a pair minor lower bound times 16^(−k) on [0,1/4]×[1/2,3/4]. Initial B-only run changes the source intervals.
**Artifacts:** REPORT.md TWO-161, outbox.jsonl lines 112–113
**Priority:** high

**TWO-162 | Discrete rectangle propagation**
**Status:** Unconditional
**Summary & key equation(s):** Odd D=2m+1≥5. TWO-161 discrete factor (q/m)^(2k) with q=max(1,floor(m/4)), by binomial row sums.
**Artifacts:** REPORT.md TWO-162, outbox.jsonl line 114
**Priority:** high

**TWO-163 | Continuous closest pair through sixteen letters**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Permutation minimum through every n=1..16 attained by pure A lengths n and n−1. For this pair gap times 3^n tends to 32/(81π). Universal matching lower rate initially unresolved. TWO-166 gives the sharp rate and TWO-167 a finite reversal.
**Artifacts:** REPORT.md TWO-163, permgap.py, permgap.txt, widthjet.py, popword.py. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** high

**TWO-164 | Two independent histories give base-four precision**
**Status:** Unconditional
**Summary & key equation(s):** Continuous permutation forecasts through n letters have minimum gap ≥4^(−n)/32. The exterior-square integral restricted to distinct halves resizes into independent copies, canceling the history likelihood. Improves TWO-160.
**Artifacts:** REPORT.md TWO-161, TWO-164, outbox.jsonl lines 115–116
**Priority:** high

**TWO-165 | Finite precision and adjacent-rank averaging**
**Status:** Unconditional
**Summary & key equation(s):** Odd register m≥2, q=floor(m/2). Minimum gap through n letters ≥β^(−n)/90 with β=4 for even m and min(9,4·4^(1/q)) otherwise. For any weak signature on k samples C_(2q+1)≤2^(k/q)C_(2q) by averaging weighted merges.
**Artifacts:** REPORT.md TWO-162, TWO-164–165, outbox.jsonl lines 116–117
**Priority:** high

**TWO-167 | Equal chains beat alternating comparisons**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. Continuous j=k=8 gives gap 0.9259183341 times pure A at maximum length 64, first improvement by jk in equal-chain family j,k≥2. Tests j=k=8,12,16,20 at D=9,27,81 all lost to pure A.
**Artifacts:** REPORT.md TWO-167, chainpair.py, chainpair.txt, cuts.py, outbox.jsonl line 122. Local imports include family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-168 | Five grouped trits defeat the all-turn spectral extrapolation**
**Status:** Unconditional
**Summary & key equation(s):** D=243 odd register, k=12 sample chains, C counts weak sorted chains visiting both halves and H all weak sorted chains of length 24. C²>3^12 H gives exponentially smaller gap than extrapolating TWO-121. First sufficient witness among k=2..149 is m=78,k=11. No control_outcome returned for local comparison.
**Artifacts:** REPORT.md TWO-168, chainwidth.py, chainwidth.txt, outbox.jsonl line 122
**Priority:** high

**TWO-169 | Joint width and memory precision limit**
**Status:** Unconditional
**Summary & key equation(s):** Odd register with both m,n→∞ at arbitrary relative rates. Minimum gap through length n is 4^(−n+o(n)) by finite halves and k→∞, k=o(n), k²=o(m).
**Artifacts:** REPORT.md TWO-165, TWO-168–169
**Priority:** high

**TWO-171 | All odd D≥123 beat the all-turn law by counting**
**Status:** Unconditional
**Summary & key equation(s):** For m≥61, k=10 the weak chain count T and strict joined count H satisfy T²/H>3^k+3. Denominator recursion S_j≥T S_(j−1)−H S_(j−2) yields inverse-gap growth base above 3 per letter.
**Artifacts:** REPORT.md TWO-168, TWO-171, chainbound.py, chainbound.txt, outbox.jsonl line 123
**Priority:** high

**TWO-172 | D=121 by iterated positive comparison**
**Status:** Unconditional
**Summary & key equation(s):** At m=60, k=9,10 the triangular product M=B^(k−1)Bᵀ has lower positive-vector growth L and upper minor growth U with L²>3^k U. Together with TWO-171 this covers every odd D≥121.
**Artifacts:** REPORT.md TWO-172, chainbound.py, chainbound.txt, outbox.jsonl line 123
**Priority:** high

**TWO-174 | Grouped spacing law changes at five trits**
**Status:** Unconditional
**Summary & key equation(s):** Odd register D=3^h for h=2,3,4 has minimum gap through n letters Θ((1+2cos(π/D))^(−n)). For every h≥5 inverse-gap nth roots have lower limit >3. At h=1 the register is degenerate. Resolves D=81 cutoff of TWO-123.
**Artifacts:** REPORT.md TWO-121–123, TWO-171, TWO-174–176, blockcone.py, blockcone.txt, block40.txt, chainbound.py, chainbound.txt, edges.txt, replay81.py, replay81.txt, outbox.jsonl lines 123–125. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-175 | Finite-state comparison beyond word suffixes**
**Status:** Unconditional
**Summary & key equation(s):** Odd-register ordered positive profiles, G_W=ρ^(−|W|)H|∧²W| and a_W=fW. Componentwise G_W>max(a_W/a_V)² G_V permits a redirect under arbitrary common right extension. Finite closure gives a uniform positive lower factor.
**Artifacts:** REPORT.md TWO-175, antichain.cpp, antichain.txt, edgegen.cpp, edges.txt, replay81.py, replay81.txt, outbox.jsonl lines 124–125. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-176 | D=81 certificate replay**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc 100-trit initialization and outward binary64 intervals with gradual underflow, round-to-nearest. Depth 114, 23,190 states, 23,190 strict redirects plus root equality. Screening used 318,960,824 comparisons.
**Artifacts:** REPORT.md TWO-176, antichain.cpp, antichain, antichain.txt, edgegen.cpp, edgegen, edges.txt, replay81.py, replay81.txt, blockcone.py, samcalc_v3_1.py, outbox.jsonl lines 124–125
**Priority:** high

**TWO-177 | Linear storage by adjacent slopes**
**Status:** Unconditional
**Summary & key equation(s):** Odd-register dual state (a,d), d_i=G_(i,i+1)/(a_i a_(i+1)). G_ij=a_i a_j Σd_t on [i,j). Prefix ratios bound denominator on decreasing profiles. Linear work to extend, quadratic worst-case work to compare.
**Artifacts:** REPORT.md TWO-177, slim.cpp, slimverify.py, replay81.py, outbox.jsonl line 126. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-179 | Last small-width certificate**
**Status:** Unconditional
**Summary & key equation(s):** D=119 compressed graph, depth 215, 169,985 states. SAMcalc 100-trit bounds, NumPy binary64 with gradual underflow and nearest rounding, outward 2^(−45) prefix allowance for ≤60 terms.
**Artifacts:** REPORT.md TWO-179, slim.cpp, slim59, slim59.log, slim59.txt, slimverify.py, slimcheck59.txt, replay81.py, samcalc_v3_1.py, outbox.jsonl lines 127–128
**Priority:** high

**TWO-181 | Every fixed width has one computable precision rate**
**Status:** Unconditional
**Summary & key equation(s):** Odd D=2m+1≥5 minimum gap δ_n=Θ_m(β_m^(−n)), β_m→4. Maximal column-sum ratios L_n and U_n bracket β_m^n within fixed factors, yielding n log₃ β_m+O_m(1) trits.
**Artifacts:** REPORT.md TWO-165,168,180–183, colrate.py, colrate.txt, samcalc_v3_1.py, outbox.jsonl lines 130–131
**Priority:** high

**TWO-182 | Bounded continuation runs in column maximizers**
**Status:** Unconditional
**Summary & key equation(s):** In TWO-181 no maximizing upper word contains K consecutive Bs for first k≥3m with 2^(k+5)>D⁶ binomial(k+m−2,m−1)². Hence U_n/L_n≤m^(16K).
**Artifacts:** REPORT.md TWO-121,129,182, colrate.py, colrate.txt, outbox.jsonl line 130. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-183 | Periodic approximation and direct brackets**
**Status:** Unconditional
**Summary & key equation(s):** In TWO-181 repeat an L_n maximizer to achieve at least L_n^(1/n) inverse-gap growth per letter, approaching β_m. Exact brackets at lengths 4,8,12,16 and m=2..5 via SAMcalc _matvec.
**Artifacts:** REPORT.md TWO-183, colrate.py, colrate.txt, samcalc_v3_1.py, outbox.jsonl line 131
**Priority:** high

**TWO-184 | Comparison certificates complete at strict upper trials**
**Status:** Unconditional
**Summary & key equation(s):** For b>β_m the empty state of TWO-175 alone accepts all sufficiently long words with minor scaling b^n and exact comparisons. For b<β_m closure is impossible.
**Artifacts:** REPORT.md TWO-175,181–184, outbox.jsonl line 131
**Priority:** high

**TWO-185 | Exact optimizer at the first odd width above transition**
**Status:** Unconditional
**Summary & key equation(s):** D=121 odd register optimum β₆₀ in (3.002985635104570,3.002985635104572), equal to (λ²/μ)^(1/9) for Perron roots of P=B⁷AA and its absolute second compound. Repeating this word attains it.
**Artifacts:** REPORT.md TWO-185–187, cycleroot.py, cycleroot.txt, cycleverify.py, cyc60.edges, cyc60.result, outbox.jsonl line 132. Local imports include replay81.py, samcalc_v3_1.py
**Priority:** high

**TWO-186 | Rigorous initial row without floating eigenvector subtraction**
**Status:** Unconditional
**Summary & key equation(s):** For P=B^(k−2)A², m≥2, k≥3, one-period component ratio residuals ≤10^(−25)m^(−4k) on scalar and adjacent minor rows imply relative spread ≤2·10^(−23) against appropriately scaled true left Perron rows. Both (60,9),(121,14) pass after 60 periods.
**Artifacts:** REPORT.md TWO-186, cycleroot.py, cycleroot.txt, cyc60.result, cyc121.result
**Priority:** high

**TWO-187 | Nine-letter cycle replay**
**Status:** Unconditional
**Summary & key equation(s):** D=121 cycle P=B⁷AA. Outward binary64 with gradual underflow and nearest rounding, exact integer eigenrow initialization, checked 33,691 states and strict redirects at depth 175 plus one exact loop.
**Artifacts:** REPORT.md TWO-187, periodgen.py, slim.cpp, cycle.cpp, cycle60, cyc60.log, cyc60.edges, cycleroot.py, cycleverify.py, replay81.py, cyc60.result, outbox.jsonl line 132. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-188 | Exact five-trit optimizer**
**Status:** Unconditional
**Summary & key equation(s):** D=243 odd register, β₁₂₁=(λ²/μ)^(1/14) in (3.194382814526233,3.194382814526236) for B¹²AA. Same interval arithmetic as TWO-187, 237,979 states depth 332.
**Artifacts:** REPORT.md TWO-185–188, periodgen.py, slim.cpp, cycle.cpp, cycle121, cyc121.log, cyc121.edges, cycleroot.py, cycleroot.txt, cycleverify.py, replay81.py, cyc121.result, outbox.jsonl line 133. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-189 | Stability and periodic uniqueness**
**Status:** Unconditional
**Summary & key equation(s):** For fixed odd 5≤D≤119, D=121 or D=243, ordered distinct positive profiles under n-letter products attain limiting inverse contraction base β_m iff o(n) length-(k+1) windows fall outside the specified period k language. Thus periodic optimizers unique up to phase and powers. Resolves TWO-183a at 121 and 243.
**Artifacts:** REPORT.md TWO-175–180,185–189, slimverify.py, low.txt, mid.txt, high.txt, slimcheck59.txt, cycleverify.py, cyc60.edges, cyc60.result, cyc121.edges, cyc121.result, outbox.jsonl lines 132–133. All width graph paths in TWO-180. Local imports include cycleroot.py, replay81.py, samcalc_v3_1.py
**Priority:** high

**TWO-190 | Binomial characteristic polynomial for repeated chains**
**Status:** Unconditional
**Summary & key equation(s):** Odd register m≥2, k≥2. Characteristic coefficients of B^(k−1)Bᵀ are (−1)^r binomial(m+(k−1)r,kr). SAMcalc transfer_recurrence matches all 171 cases m=2..20,k=2..10.
**Artifacts:** REPORT.md TWO-190, chainpoly.py, chainpoly.txt, samcalc_v3_1.py, outbox.jsonl line 134
**Priority:** high

**TWO-191 | Two-coefficient rate bounds**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-190 let T,H be first two nonconstant coefficient magnitudes and z=H/T², g=T T₃/H². For z<1/100, g<1/4, T²/H−3≤b(m,k)^k≤T²/[H(1−2g)], exponentially close in relative terms for k growing with k=O(m).
**Artifacts:** REPORT.md TWO-171,190–191, chainpoly.py, chainpoly.txt, outbox.jsonl lines 134–135. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-192 | Period-length asymptotic for constant chains**
**Status:** Unconditional
**Summary & key equation(s):** As m→∞ among repeated B^(k−2)AA with integer k≥2, every maximizing k∼√(m log m)/2. Natural log loss from base four is asymptotic to √(log m/m). Gives lower bound on unrestricted β_m.
**Artifacts:** REPORT.md TWO-190–192, outbox.jsonl line 135
**Priority:** high

**TWO-192a | Unrestricted large-width optimizer**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Whether constant chain periods realize β_m for all sufficiently large m, or give the same leading loss as unrestricted switching, was initially open. TWO-192 addresses only the family. TWO-201 resolves both questions for sufficiently large m.
**Artifacts:** REPORT.md TWO-192
**Priority:** high

**TWO-193 | Long-chain mixing strictly loses**
**Status:** Unconditional
**Summary & key equation(s):** There exist absolute m₀,K₀ such that for m≥m₀ any nonconstant periodic list of ascending chain lengths k_i≥K₀ with single connecting falls has strictly smaller inverse rate than the best constant length. For k_i≤40m even the geometric benchmark from the corresponding pure periods is strictly higher.
**Artifacts:** REPORT.md TWO-193–196, outbox.jsonl lines 136–138
**Priority:** high

**TWO-194 | Local cyclic representation**
**Status:** Unconditional
**Summary & key equation(s):** Mixed weak chain periods, scalar and pair traces via independent sorted lists with nearest-neighbor constraints. For neighboring failure probabilities p_i≤1/10, conditioning on avoiding any subset of other failures costs at most factor two per failure probability. Sorted length l≤CM on M ranks has fixed-tolerance deviation O(exp(−c l)).
**Artifacts:** REPORT.md TWO-194, outbox.jsonl line 136
**Priority:** high

**TWO-195 | Unequal join gain**
**Status:** Unconditional
**Summary & key equation(s):** In TWO-193 with K₀≤a,b≤40m and a≠b, retaining full sorted pairs for comparable lengths and a 55/45 rank split for ratio >2 gains ≥c/min(a,b) in log count over half the sum of the pure log counts, for large m,K₀.
**Artifacts:** REPORT.md TWO-195, outbox.jsonl lines 136–137
**Priority:** high

**TWO-196 | Uniform switch cost and length truncation**
**Status:** Unconditional
**Summary & key equation(s):** In TWO-193 for k_i≤40m each unequal join with l=min(k_i,k_(i+1)) contributes upper log excess C exp(−c l)−c″/l over the pure benchmark. Shortening k>40m to 20m costs less than (k−20m)log 2 for large m.
**Artifacts:** REPORT.md TWO-196, outbox.jsonl lines 136–138
**Priority:** high

**TWO-197 | Exact finite switching comparisons**
**Status:** Unconditional
**Summary & key equation(s):** Seven lists (8,9),(9,10),(14,15),(10,12,13),(5,20),(9,9,10,10),(10,10,10,11) at m=60,121,200. All 21 mixed per-period inverse contractions below product of corresponding pure contractions by exact positive comparisons.
**Artifacts:** REPORT.md TWO-197, mixcheck.py, mixcheck.txt
**Priority:** high

**TWO-198 | Bounded monotone runs give uniform precision slack**
**Status:** Unconditional
**Summary & key equation(s):** Open or nonmonotone cyclic comparison signatures with maximal monotone run ≤K edges on n samples, K sufficiently large and m sufficiently large depending on K. Pair interlacing count divided by squared scalar count ≥4^(−n) exp(c n/K), absolute c>0, by widening independent order regions.
**Artifacts:** REPORT.md TWO-198, outbox.jsonl lines 119,139–141
**Priority:** high

**TWO-199 | Attachment cost to a peak or valley**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-198 for the stated tip bands with ε=K^(−3), σ=10^(−4)/K, σ+3ε≤δ≤1/20, log pair cost beyond short-path bound ≤[2δ+O(δ²+σ+ε)]l per end for the l affected comparable vertices.
**Artifacts:** REPORT.md TWO-199, outbox.jsonl lines 139–141
**Priority:** high

**TWO-200 | Open long-cluster allowance**
**Status:** Unconditional
**Summary & key equation(s):** For large K then large m, same-direction long chains linked by single opposite steps, remaining lengths K/2−1 through 41m, tips excluded. Relative to best pure rate each free lane of end length L earns at least (2δ−Cδ²)min(L,2K)−O(log K) log count for 1/K≤δ≤1/20 tending to zero.
**Artifacts:** REPORT.md TWO-194–196,200, outbox.jsonl lines 139–141
**Priority:** high

**TWO-201a | Onset and ties remain open**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No effective practical threshold yet for TWO-201. Possible ties of distinct best pure lengths and attainment throughout all intermediate m beyond the certified cases remain unresolved.
**Artifacts:** REPORT.md TWO-189,201
**Priority:** high

**TWO-202 | No skipped periods asymptotically**
**Status:** Unconditional
**Summary & key equation(s):** For all sufficiently large m every large optimal constant chain length k wins a full interval. Nearest transitions M_k=2k²/(log(πk)−1+o(1)), M_(k+1)−M_k∼4k/log k. At most one tie width per transition, between consecutive lengths only.
**Artifacts:** REPORT.md TWO-191–192,201–202, outbox.jsonl line 142
**Priority:** high

**TWO-203 | Best constant period through half-width 1000**
**Status:** Unconditional
**Summary & key equation(s):** For every integer m=60..1000, exact comparisons over all constant chain lengths k≥2 give unique winners visiting 9..47 without skips. Uses decreasing tail ratio and partial alternating determinant signs, with primitive compound argument.
**Artifacts:** REPORT.md TWO-203, stairs.py, stairs.txt, chainpoly.py, samcalc_v3_1.py, outbox.jsonl line 143
**Priority:** high

**TWO-205 | Sharp finite-history correction to two-bit precision**
**Status:** Unconditional
**Summary & key equation(s):** Continuous iid comparison signatures, minimum gap δ_n through n chronological letters. Natural log(4^n δ_n)∼½(6π²)^(1/3)n^(1/3)(log n)^(2/3). Constructive sine-square upper bound and open-path lower bound.
**Artifacts:** REPORT.md TWO-198–201,205–208, taper.py, taper.txt, outbox.jsonl lines 144–146. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-206 | Sine-square chain design**
**Status:** Unconditional
**Summary & key equation(s):** Continuous comparison forecasts. J near (6π²n/log n)^(1/3), integer-rounded lengths 2n sin²(πi/(J+1))/(J+1), gives the sharp upper constant via sums D(a,b)=(a+b)log2−log binomial(a+b,a).
**Artifacts:** REPORT.md TWO-206, taper.py, taper.txt, outbox.jsonl lines 144–146. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-207 | Open-path gain accounting**
**Status:** Unconditional
**Summary & key equation(s):** Continuous forecasts with log(4^n gap)=O(T), T=n^(1/3)(log n)^(2/3), fixed sufficiently large cutoff K. Counts of short samples, tips, long runs, total end and unbalanced lengths, and total comparable D costs are O_K(T). Any selected comparable joins retain D−O(1) each up to endpoint cost O(K).
**Artifacts:** REPORT.md TWO-198–201,207, outbox.jsonl lines 145–146
**Priority:** high

**TWO-208 | Dirichlet energy lower bound**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-207 truncate square roots at n^(1/3)/log n, leaving J positive sites. Normalized log gap at least (1−o(1))π²n/J²+(1/3−o(1))J log n−O(K). Minimization matches TWO-206.
**Artifacts:** REPORT.md TWO-208, outbox.jsonl lines 145–146
**Priority:** high

**TWO-209 | Tapered 4096-letter design**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc native_log at 72 trits on explicit integer designs for n=256,1024,4096,16384. For n=4096, 31 chains give log upper bound in [127.769317711012,127.769317711013].
**Artifacts:** REPORT.md TWO-209, taper.py, taper.txt, taper.json, samcalc_v3_1.py
**Priority:** high

**TWO-210 | Native formal log of the 4096-letter bound**
**Status:** Unconditional
**Summary & key equation(s):** SLC GEN5_LOG_EXPRESSION for the specified list, precision_bits 192, COMPLETED, EXACT_LOG_EXPRESSION, exact_zero false, 77 atoms and 432 gcd splits. No control_outcome returned.
**Artifacts:** REPORT.md TWO-210, taper.py, taper.txt, taper.json, taper.submitted.json, key TWO_TAPER4096 return taper.full.json. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-213 | Unique arch by completing the square**
**Status:** Unconditional
**Summary & key equation(s):** Variational analysis under TWO-212. On the ascending half u′=√[(1−u²/M²)(1/3−θM²u²)] with M fixed by unit mass. I(0)=(6π²)^(1/3)/2 and I(θ)∼2√(θ/3) at infinity.
**Artifacts:** REPORT.md TWO-212–213, outbox.jsonl line 147
**Priority:** high

**TWO-214 | Finite rank correction and attainable bound**
**Status:** Unconditional
**Summary & key equation(s):** For positive chain lengths a+b=o(m), sorted weak pair log gain D_m=D+ab/m+O((a+b)/m+(a+b)³/m²). Under TWO-212 the rounded squared arch attains the upper bound on minimum spacing.
**Artifacts:** REPORT.md TWO-166, TWO-206, TWO-212–214
**Priority:** high

**TWO-215 | Interpolation lower bound**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-212 for finite alphabets and log excess O((n log²n)^(1/3)), interpolating truncated root lengths at intervals (log n/n)^(1/3) bounds the functional above by the scaled log excess plus o(1).
**Artifacts:** REPORT.md TWO-162, TWO-198–201, TWO-207–208, TWO-212–215
**Priority:** high

**TWO-217 | Enclosing the transition curve**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc interval composition for 0≤z=3θM⁴<1 using three integrated binomial series. At z=1/2, I is in [2.265584626814,2.265584626815]. Local zero-parameter overlap check passed, no control_outcome returned.
**Artifacts:** REPORT.md TWO-213, TWO-217, arch.py, arch.txt, outbox.jsonl line 149. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-218 | Sharp end correction for arbitrarily long histories**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, spacing at D=2m+1, m→∞, k₀=√(m log m)/2, R=√(k₀/log m), n/(k₀R)→∞. With the exact optimum β_m, log(β_m^n δ_n)∼4R log m/3. Consequently log(4^n δ_n)∼n√(log m/m).
**Artifacts:** REPORT.md TWO-218–221, TWO-192–201, outbox.jsonl lines 148,150–151
**Priority:** high

**TWO-219 | Exact subtraction on an open path**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-218 a cluster list k carries V=k log(β_m/b(m,k)), with V/log m=(1−k/k₀)²/4+o(1) uniformly for k/k₀ in compact positive ranges. On comparable joins tending to ratio one with diverging lengths o(m), the leading midpoint gain is (√a−√b)².
**Artifacts:** REPORT.md TWO-192, TWO-195–201, TWO-215, TWO-218–219, outbox.jsonl line 150
**Priority:** high

**TWO-220 | Unavoidable transitions**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-218, pairs of normalized log cost O(R log m) reach d k₀ for every fixed 0<d<1 eventually. Two root-length passages cost at least 2∫₀¹(1−v²)dv in scaled units in the limit.
**Artifacts:** REPORT.md TWO-218–220, outbox.jsonl line 151
**Priority:** high

**TWO-221 | A taper to an exact optimal period**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-218, rounded truncations of tanh²(x/2) times an exact maximizing k and an arbitrarily long middle of that k attain the limiting upper bound 4/3 as truncation distance tends to infinity after m→∞.
**Artifacts:** REPORT.md TWO-194, TWO-200, TWO-214, TWO-218–221, outbox.jsonl lines 150–151
**Priority:** high

**TWO-222 | Logarithmic complement and Landen evaluation**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc interval composition, w=−log(1−z)/2≥0. Each descent replaces w by log cosh(w/2)≤w/2. All six local overlap comparisons passed, no control_outcome returned. At z=99/100 and scale 80 the fast route uses 3 reductions and 11 terms versus 6037 direct terms.
**Artifacts:** REPORT.md TWO-217, TWO-222, arch.py, arch.txt, landen.py, landen.txt, outbox.jsonl line 152. Local imports include samcalc_v3_1.py
**Priority:** high

**TWO-223 | Invert the curve at a specified width**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc interval bisection for positive θ_n from integers n,m≥2 with sufficient precision. For n=4096 and m=29524 the limiting model gives tL≈34.08 and M²q≈217.25, with intervals for the model only.
**Artifacts:** REPORT.md TWO-222–223, landen.py, landen.txt, outbox.jsonl line 152. Local imports include arch.py, samcalc_v3_1.py
**Priority:** high

**TWO-224 | The end correction is already in the critical curve**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, for θ→∞ and M*=(3θ)^(−1/4), I=2√(θ/3)+8M*/(3√3)+O(M* exp(−cθ^(3/4))) for some c>0. The iterated scaled excess limit relative to β_m is 4/3, matching the simultaneous regime.
**Artifacts:** REPORT.md TWO-212–213, TWO-218, TWO-222–224, landen.py, landen.txt, outbox.jsonl line 152. Local imports include arch.py, samcalc_v3_1.py
**Priority:** high

**TWO-225 | Sample a model arch into integer chains**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc native_sin composition for n≥2j and j≥2 with sufficient input accuracy. Landen substitution preserves fractional passage time. Squared sample midpoints provide integer design weights after normalization and rounding.
**Artifacts:** REPORT.md TWO-222–225, landen.py, archdesign.py, archdesign.txt. Local imports include arch.py, cuts.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, sparsecuts.py, taper.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-226 | Simultaneous optimal ordering for a spacing bound**
**Status:** Unconditional
**Summary & key equation(s):** For the sorted-list W,AW upper bound with any fixed multiset of chain lengths ≥2, finite m≥2 or permutation ranks, descending alternating placement minimizes the bound by attaining min(2Q,P+Q−2) directed adjacencies on every nested threshold pair of sizes P≥Q>0.
**Artifacts:** REPORT.md TWO-214, TWO-226, archdesign.py, ordercheck.py, ordercheck.txt, outbox.jsonl line 153. Local imports include arch.py, cuts.py, family.py, landen.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, sparsecuts.py, taper.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-227 | Finite designs reduce actual log gap**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc native_log after exact signed cuts for W,AW at n=4096. At m=29524,9841,3280 arch log excess 142.750,181.338,259.553 versus sine 144.994,195.916,340.581 rounded. All finite pair bounds passed locally, no control_outcome returned.
**Artifacts:** REPORT.md TWO-225–227, archdesign.py, archdesign.txt, landen.py, sparsecuts.py, cuts.py, taper.py. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-228 | Sorting the bound need not optimize the gap**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local exact comparison, no control_outcome returned. At j=2…5 and all lengths 2…5 (1360 lists per width), 81 of 121 multisets at m=2 and 6 at m=4 admit a strictly better actual ordering than every bound minimizer. None in this test at m=13,60 or in permutations. Both alternating orientations alone can lose in all five models.
**Artifacts:** REPORT.md TWO-226–228, archdesign.py, ordercheck.py, ordercheck.txt, strictorder.py, strictorder.txt, sparsecuts.py, cuts.py. Local imports include arch.py, family.py, landen.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, taper.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-230 | Two lower-order terms in minimum spacing**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, for bounded θ_n of TWO-212, n→∞ including permutations, log(4^n δ_n)=T I(θ_n)+L t[log log n/6+½ log(M²K/2)]+o(L). Duration t, height M and complete integral K are evaluated at θ_n itself.
**Artifacts:** REPORT.md TWO-207–208, TWO-212–216, TWO-230–235, outbox.jsonl lines 154–155
**Priority:** high

**TWO-232 | Rounded arch to order L**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-230 the rounded arch supplies the upper estimate through o(L) using Stirling with harmonic mean 2ab/(a+b) on each internal join.
**Artifacts:** REPORT.md TWO-206, TWO-214, TWO-230–232
**Priority:** high

**TWO-233 | Retaining the entire prefactor**
**Status:** Unconditional
**Summary & key equation(s):** For minimum pairs under TWO-230, threshold √q/(log n)³ and local acceptance estimates recover the log prefactor to o(L). Interpolated functional excess is O(log log n/log n).
**Artifacts:** REPORT.md TWO-194–196, TWO-207–208, TWO-215, TWO-230–233
**Priority:** high

**TWO-234 | Uniform control of small heights**
**Status:** Unconditional
**Summary & key equation(s):** For normalized interpolants of TWO-233 with functional excess e, the time at heights ≤b is O(b+e) for small b. The truncated logarithms therefore converge in integral under TWO-230.
**Artifacts:** REPORT.md TWO-213, TWO-216, TWO-233–234, outbox.jsonl line 154
**Priority:** high

**TWO-235 | Closed logarithmic integral**
**Status:** Unconditional
**Summary & key equation(s):** For every finite θ≥0 the unique arch of TWO-212 satisfies ∫ log(π u²)/2=(t/2) log(M²K/2), by Landen descent and complementary samples.
**Artifacts:** REPORT.md TWO-217, TWO-222, TWO-235, outbox.jsonl line 155
**Priority:** high

**TWO-236 | Correction changes sign**
**Status:** Unconditional
**Summary & key equation(s):** Permutation correction crosses zero at log n=48/π. SAMcalc evaluation gives −3.119 at 4096 and +72.084 at 10^9 rounded. Sparse exact cuts for the specified 16384-letter sine pair give log excess in [214.647742085,214.647742086].
**Artifacts:** REPORT.md TWO-227, TWO-230, TWO-235–236, refinement.py, refinement.txt, landen.py, archdesign.py, archdesign.txt, sparsecuts.py, cuts.py, taper.py. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-237 | Minimum spacing to a bounded number of bits**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, for n→∞ and bounded θ_n as in TWO-212, including permutations, P(y)=log(√π y)+y⁴/m and λ=P(H)/H² give log(4^n δ_n)=min[nλ+4∫₂ᴴ√(P−λy²)dy]+O(1) on the decreasing branch H≥2. The constant is unspecified.
**Artifacts:** REPORT.md TWO-207–208, TWO-212–216, TWO-237–242, outbox.jsonl lines 156–157
**Priority:** high

**TWO-238 | Physical scale stationary arch**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-237 any minimizer near the scaled limiting height is interior for large n and solves n=2∫₂ᴴ y²/√(P−λy²)dy. Its duration has order L.
**Artifacts:** REPORT.md TWO-212–213, TWO-237–238, outbox.jsonl line 157
**Priority:** high

**TWO-239 | Bounded cost integer rounding**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-237, time rescaling, midpoint sampling, normalization and sum-preserving rounding give an integer W,AW design within O(1) of the action in log excess. The root error cross term is O(1) by summation by parts.
**Artifacts:** REPORT.md TWO-226, TWO-232, TWO-238–239, outbox.jsonl line 157
**Priority:** high

**TWO-240 | Local height discount**
**Status:** Unconditional
**Summary & key equation(s):** For minimum pairs under TWO-237 the comparable edge gain after mass subtraction dominates the passage integral of 2√p times 1−O(log y/y²) above a fixed high cutoff, up to summable finite remainders.
**Artifacts:** REPORT.md TWO-194–196, TWO-207, TWO-219, TWO-237–240, outbox.jsonl line 156
**Priority:** high

**TWO-241 | Summable error on two passages**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-240, charging two passages through the highest cluster loses at most O(1) by integrability of (log y)^(3/2)/y² at infinity. This supplies the matching lower estimate of TWO-237.
**Artifacts:** REPORT.md TWO-237–241, outbox.jsonl lines 156–157
**Priority:** high

**TWO-242 | Global one-dimensional inversion**
**Status:** Unconditional
**Summary & key equation(s):** For real n>0 and m≥64 or infinite, mass(H) increases strictly from zero to infinity on the decreasing λ branch beginning at 2. Its unique crossing of n minimizes F_n on that branch.
**Artifacts:** REPORT.md TWO-238, TWO-242
**Priority:** high

**TWO-243 | Certified quadrature for the physical action**
**Status:** Unconditional
**Summary & key equation(s):** Additional adaptive composition of SAMcalc interval sums at admitted heights H>2, H⁴/m<log(√π H)−1/2. A degree-23 interpolatory rule bounds the pointwise remainder by A·24!/46^24 from a complex disk modulus bound A. Exact monomial checks local, no control_outcome returned.
**Artifacts:** REPORT.md TWO-242–243, action.py, action.txt, action.log, landen.py. Local imports include arch.py, samcalc_v3_1.py
**Priority:** high

**TWO-244 | Minimum action at four 4096-letter designs**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc certified minimum of F_n for n=4096 continuous and m=29524,9841,3280 respectively 117.054008,142.041919,181.704789,262.603842 rounded. End masses bracket n. Explicit pair log excesses lie above the model in two cases and below in two.
**Artifacts:** REPORT.md TWO-227, TWO-237, TWO-242–244, action.py, action.txt, action.log, landen.py, archdesign.py, archdesign.txt, outbox.jsonl line 158. Local imports include arch.py, cuts.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, sparsecuts.py, taper.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-246 | Saturation of the end cost**
**Status:** Unconditional
**Summary & key equation(s):** For m→∞, Y minimizing P/y², l=log m, N=Y³l^(3/2), g_m=log(4/β_m), |g_m−g|=O(l²/Y⁴), |k_best−Y²|=O(√l). For n≥N/3 the subtracted action equals 4∫₂^Y√(P−gy²)dy+o(1) uniformly.
**Artifacts:** REPORT.md TWO-192, TWO-201, TWO-242, TWO-245–246, outbox.jsonl lines 159–160
**Priority:** high

**TWO-247 | No accumulation of diagonal errors**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-245 with θ_n→∞ the pure charges dominate a linear term and a truncated potential. Charging the linear term only up to min(n,N) bounds the lower error uniformly by TWO-246.
**Artifacts:** REPORT.md TWO-219–220, TWO-240–241, TWO-246–247
**Priority:** high

**TWO-248 | Integer sampling at long durations**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-245 with θ_n→∞ and n≤N of TWO-246, midpoint sampling and rounding still attain the smooth action up to O(1), since B log²m/Y²=o(1) at duration B.
**Artifacts:** REPORT.md TWO-239, TWO-246, TWO-248
**Priority:** high

**TWO-249 | Uniform-cost insertion of a pure period**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-245 at n>N, use a trial length n₀ congruent to n modulo k_best near N/2. Center-length errors O(log m+Y²/B)=o(Y) imply a vanishing boundary log ratio, and acceptance testing costs O(1) after pure-rate normalization.
**Artifacts:** REPORT.md TWO-194, TWO-221, TWO-246–249, outbox.jsonl lines 159–160
**Priority:** high

**TWO-251 | All but boundedly many samples form one cluster**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-245 including permutations, for any fixed multiplicative gap tolerance above the minimum, N and the exterior sample counts are bounded. One central sequence of monotone lists with adjacent length ratios between 1/2 and 2 and single opposite links covers all remaining samples.
**Artifacts:** REPORT.md TWO-161, TWO-207, TWO-219, TWO-240–241, TWO-247, TWO-251, outbox.jsonl line 161
**Priority:** high

**TWO-252 | Cutting the normalized gap**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-251, first crossings from each end of large fixed root height A have bounded exterior size O(1+A³√log A). Removing the specified tests there splits the normalized log into C_out and C_mid with half endpoint weights.
**Artifacts:** REPORT.md TWO-194, TWO-251–252
**Priority:** high

**TWO-253 | Restoring the tests at the cut**
**Status:** Unconditional
**Summary & key equation(s):** For the cut data in TWO-252 and any comparable interior of heights ≥A/2 with matching endpoints, restoring tests changes normalized log by o(1) as A grows after n,m. The exterior tends to a continuous-rank integral for fixed data.
**Artifacts:** REPORT.md TWO-194–201, TWO-207, TWO-215, TWO-251–253
**Priority:** high

**TWO-254 | Lower action at prescribed cuts**
**Status:** Unconditional
**Summary & key equation(s):** For the bounded-factor paths in TWO-252, C_mid ≥ A_m(n)−J(√a)−J(√b) up to errors vanishing as n,m grow then A grows, J(z)=2∫₂ᶻ√log(√π v)dv. Endpoint half weights follow by reverse concatenation.
**Artifacts:** REPORT.md TWO-194–196, TWO-240–241, TWO-247, TWO-252–254
**Priority:** high

**TWO-255 | Transporting fixed ends to arbitrary alphabets**
**Status:** Unconditional
**Summary & key equation(s):** For fixed exteriors of TWO-252 there exist matching central lists in any growing n,m including permutations with C_mid at most A_m(n)−J(√a)−J(√b) up to errors vanishing as n,m grow then A grows.
**Artifacts:** REPORT.md TWO-239, TWO-248–250, TWO-252–255
**Priority:** high

**TWO-256a | Evaluate C_***
**Status:** Open / Diagnostic
**Summary & key equation(s):** For the universal limit of TWO-256 the value and quantitative convergence rate are still unknown. Equality of upper and lower limits uses bounded exterior subsequences.
**Artifacts:** REPORT.md TWO-256, outbox.jsonl line 162
**Priority:** high

**TWO-257 | End energies as covariances**
**Status:** Unconditional
**Summary & key equation(s):** For fixed continuous exterior data before an ascending cut a, given endpoint samples X,Y, left ratio is |Cov(Z^N,(1−Y)^a)|/(1−E Z^N) with Z=X or 1−X. Reversed right gives the absolute covariance at N=1. Four sorted count volumes suffice.
**Artifacts:** REPORT.md TWO-161, TWO-252, TWO-254, TWO-257, ends.py, ends.txt, sparsecuts.py, cuts.py, landen.py, outbox.jsonl line 163. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-259 | Asymmetric physical profile design**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc log intervals for exact rational W,AW pairs from rounded lists totaling n+1. At 4096 letters and continuous ranks, m=29524,9841,3280, the offset 0.22 design gives log excess 116.894,141.382,179.933,257.571 rounded. Local zero-offset control won at m=3280, no control_outcome returned.
**Artifacts:** REPORT.md TWO-227, TWO-244, TWO-259, enddesign.py, enddesign.txt, enddesign.log, endmodel.txt, action.py, action.txt, archdesign.py, archdesign.txt, sparsecuts.py, cuts.py, landen.py, taper.py. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-260 | Fine alphabet threshold for relative spacing**
**Status:** Unconditional
**Summary & key equation(s):** For n,m→∞, q=n^(2/3)(log n)^(1/3), n q/m→c finite, δ_n(m)/δ_n(∞)→exp(3c/(2(6π²)^(1/3))). The ratio diverges for c→∞. At common finite limiting θ, an inverse-width difference (c+o(1))/(n q) changes the limiting ratio by exp(c∫u_θ⁴).
**Artifacts:** REPORT.md TWO-212–213, TWO-218, TWO-238, TWO-242, TWO-246, TWO-256, TWO-260, outbox.jsonl line 164
**Priority:** high

**TWO-261 | Fixed-pair width response**
**Status:** Unconditional
**Summary & key equation(s):** For specified permutation offset designs at n=256,1024,4096,16384 and m rounded from n q/c at c=1,4, exact signed cuts compare the same words. At n=16384 and c=1, log ratio ≈0.38154058 versus independent-block estimate ≈0.38154078.
**Artifacts:** REPORT.md TWO-214, TWO-259–261, finewidth.py, finewidth.txt, finewidth.log, enddesign.py, action.py, archdesign.py, sparsecuts.py, cuts.py, landen.py, taper.py. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-262 | Uniform relative precision for every gap**
**Status:** Unconditional
**Summary & key equation(s):** For n,m→∞ the supremum over distinct pairs of chronological words through n of the absolute log finite-to-permutation gap ratio tends to zero iff n²/m→0.
**Artifacts:** REPORT.md TWO-161, TWO-194, TWO-257, TWO-262–264, outbox.jsonl lines 165–166
**Priority:** high

**TWO-263 | Positive rank comparison sandwich**
**Status:** Unconditional
**Summary & key equation(s):** For any distinct pair through n, d=2n+4, m≥2d, absolute log distortion is at most 3d²/m+1/(2m). Each positive split gap uses three comparison volumes with at most d variables.
**Artifacts:** REPORT.md TWO-161, TWO-194, TWO-263, outbox.jsonl line 165
**Priority:** high

**TWO-264 | Macroscopic chain response**
**Status:** Unconditional
**Summary & key equation(s):** For N=1 rising chains with single falls, j≥4 fixed, lengths summing to n+1 and positive limiting fractions α_i, n²/m→c finite, log gap ratio tends to cΣ α_i α_(i+1). The supremum coefficient is 1/4 in this family.
**Artifacts:** REPORT.md TWO-194, TWO-214, TWO-257, TWO-259, TWO-261, TWO-264, outbox.jsonl line 166
**Priority:** high

**TWO-264a | Sharp distortion coefficient for general histories**
**Status:** Open / Diagnostic
**Summary & key equation(s):** At fixed positive n²/m limit, the best upper bound over all words relative to the 1/4 coefficient for macroscopic chains was initially undetermined. TWO-266 and TWO-272 resolve this question.
**Artifacts:** REPORT.md TWO-262–264
**Priority:** high

**TWO-265 | Four and six long lists**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc native_log and exact sparse comparisons for n=255,1023,4095, m=(n+1)²/w at w=1,4 and the 8 specified designs per n. At 4095 with w=4, lengths 128,1920,1920,128, log ratio ≈0.993771151 versus limiting 255/256.
**Artifacts:** REPORT.md TWO-261, TWO-264–265, fourchains.py, fourchains.txt, sixchains.py, sixchains.txt, finewidth.py, enddesign.py, action.py, archdesign.py, sparsecuts.py, cuts.py, landen.py, taper.py. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-267 | Concentration by auxiliary alphabet size**
**Status:** Unconditional
**Summary & key equation(s):** For labeled comparison posets on d≤3n+4 vertices, weaken to fixed many independent chains with ≤1 descent each and a remainder of height h. If h/n and restoration log cost per n are sufficiently small for ε, d((d−1)/2−D) concentrates within εn² of the half sum of squared chain lengths with exponentially small tail. D counts label descents in a uniform full extension.
**Artifacts:** REPORT.md TWO-267, outbox.jsonl line 167
**Priority:** high

**TWO-268 | Run statistic at a positive split**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-266 one positive branch versus seed has log gap ratio (W+U)/m+o(n²/m). W sums products of runs separated by a single reverse edge. U is the product of the touching runs if a pair-only initial merger occurs.
**Artifacts:** REPORT.md TWO-161, TWO-263, TWO-267–270, outbox.jsonl lines 168–169
**Priority:** high

**TWO-269 | Low-cost restoration of omitted comparisons**
**Status:** Unconditional
**Summary & key equation(s):** In the three split volumes, marking p longest runs with positive limiting fractions and omitting their collars leaves unmarked maximum h₀. Continuous restoration has negative log at most Cδn+C p(h₀+1) log(1/δ)+O_p(1) for small fixed δ, with remainder height O(h₀+1).
**Artifacts:** REPORT.md TWO-267–269, outbox.jsonl line 168
**Priority:** high

**TWO-270 | Square cancellation and bipartite bound**
**Status:** Unconditional
**Summary & key equation(s):** In TWO-268 the independent run squares cancel, leaving a path forest of products with total vertex mass ≤n. Bipartition gives W+U≤n²/4.
**Artifacts:** REPORT.md TWO-268–270, outbox.jsonl line 169
**Priority:** high

**TWO-271 | Exact two-turn witness**
**Status:** Unconditional
**Summary & key equation(s):** At a,b≥2, B^(a−2) AA B^(b−2) versus B^(b−2) has the exact sorted-block gap in TWO-271. Balanced lengths attain the coefficient 1/4. Local formula check passed 484 pairs per setting in seven models. No control_outcome returned.
**Artifacts:** REPORT.md TWO-264, TWO-271, joinwitness.py, joinwitness.txt, finewidth.py, enddesign.py, action.py, archdesign.py, sparsecuts.py, cuts.py, landen.py, taper.py, outbox.jsonl line 170. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-272 | Sharp law for n=o(m)**
**Status:** Unconditional
**Summary & key equation(s):** For n,m→∞ with n=o(m), the same run formula and extreme distortion estimates of TWO-266–268 hold with errors o(n²/m), even if n²/m diverges.
**Artifacts:** REPORT.md TWO-266–272
**Priority:** high

**TWO-273 | Nonlinear width regime**
**Status:** Unconditional
**Summary & key equation(s):** For n/m→s∈(0,∞), across distinct word pairs through n the maximum log gap ratio divided by m tends to V(s), the supremum of Σ f on paths of total mass s, f(x,y)=F(x+y)−F(x)−F(y), F(x)=(1+x)log(1+x)−x. The minimum divided by m tends to zero.
**Artifacts:** REPORT.md TWO-268–275, outbox.jsonl line 171
**Priority:** high

**TWO-274 | Discrete restoration at linear width**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-273 at any positive split the run formula of TWO-268 survives with product terms replaced by m f(r/m,t/m) up to o(m), by reserving proportional rank ranges and height-shifting the remainder.
**Artifacts:** REPORT.md TWO-267–269, TWO-274, outbox.jsonl line 171
**Priority:** high

**TWO-275 | Paths realize the supremum**
**Status:** Unconditional
**Summary & key equation(s):** At s>0, V is locally Lipschitz. Positive component forests concatenate, and every finite positive path objective is asymptotically realizable using N=1 rising lists.
**Artifacts:** REPORT.md TWO-259, TWO-270, TWO-273–275, outbox.jsonl line 171
**Priority:** high

**TWO-276 | Finite support and optimal ordering**
**Status:** Unconditional
**Summary & key equation(s):** For s>0, V(s) is attained by a descending alternating arrangement of length ≤2s²/f(s/2,s/2), using stationarity and the simultaneous threshold adjacency maxima.
**Artifacts:** REPORT.md TWO-226, TWO-273, TWO-276, outbox.jsonl line 172
**Priority:** high

**TWO-277 | Only short supports at the first switch**
**Status:** Unconditional
**Summary & key equation(s):** At 0<s≤2.83, any positive maximizing path has length 3 or 4, since five or more sites require s≥2t₀+√(1+t₀) with t₀²(1+t₀)=1.
**Artifacts:** REPORT.md TWO-276–277, outbox.jsonl line 172
**Priority:** high

**TWO-278 | Stationary branches and an unstable alternative**
**Status:** Unconditional
**Summary & key equation(s):** For a three-site positive maximizing path a,b,a the equation is (1+a+b)(1+a)=(1+b)². For four sites a,b,b,a one needs b>1, a=b²/(1+2b). Asymmetric stationary bc=1 gives a local minimum at fixed middle mass after outer optimization.
**Artifacts:** REPORT.md TWO-278, outbox.jsonl line 172
**Priority:** high

**TWO-281 | A sine design for maximal distortion**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-280, take J nearest (3π²s/log s)^(1/3) and rounded sine-squared lengths summing to n+1. The finite two-lane construction fixes list endpoints in separate half alphabets, giving cost at most the claimed asymptotic.
**Artifacts:** REPORT.md TWO-206, TWO-259, TWO-280–281, outbox.jsonl line 176
**Priority:** high

**TWO-282 | Segment attenuation by determinant over permanent**
**Status:** Unconditional
**Summary & key equation(s):** For nonnegative matrices the largest absolute two-row minor divided by the corresponding permanent is submultiplicative. For two comparable long weak lists a,b enclosed by single falls the coefficient is O(H(a+b)/(S(a)S(b))) uniformly in outside ranks and m≥2.
**Artifacts:** REPORT.md TWO-194, TWO-281–282, outbox.jsonl lines 174–175
**Priority:** high

**TWO-283 | Removing short lists uniformly in rank count**
**Status:** Unconditional
**Summary & key equation(s):** In TWO-280 with total deficit O(T), T=h(s/log s)^(1/3) log s, three disjoint segment classes give Σmin(k_i,m)=O_K(T) at fixed sufficiently large cutoff K. Truncated root heights retain n−o(n) squared mass.
**Artifacts:** REPORT.md TWO-207, TWO-280–283, outbox.jsonl line 175
**Priority:** high

**TWO-284 | Price per active join**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-283, finite price per active join is at least (2/3−o(1))m log s. The continuous prefactor adds (1/3−o(1))log s besides root energy, yielding the matching lower estimate on the deficit.
**Artifacts:** REPORT.md TWO-208, TWO-280–284, outbox.jsonl line 176
**Priority:** high

**TWO-285 | Finite distortion across regimes**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc intervals and exact sparse counts. At n/m=2.8 rounded three-list beats four-list at m=100,400, losing at 1600. Long designs at n=1024,4096 and m=2,4,13,40 give deficits from 0.6836 to 0.9616 times the leading expression. Local comparison, no control_outcome returned.
**Artifacts:** REPORT.md TWO-279–281, TWO-285, distortdemo.py, distortdemo.txt, distortdemo.log, firstswitch.py, enddesign.py, action.py, archdesign.py, sparsecuts.py, cuts.py, landen.py, taper.py. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-286 | Additive shift of a finite switch**
**Status:** Unconditional
**Summary & key equation(s):** For fixed j≥3 stationary designs at n/m in a compact positive range with positive limiting proportions, rounding with bounded errors to total n+d adds dλ+C to mV_j up to O(1/m). For the ordinary three- versus four-site designs at bounded offset from m s_* the shift D₁ is in [49.703111383,49.703111384].
**Artifacts:** REPORT.md TWO-264, TWO-279, TWO-285–286, shift.py, shift.txt, firstswitch.py, firstswitch.txt, distortdemo.py, enddesign.py, action.py, archdesign.py, sparsecuts.py, cuts.py, landen.py, taper.py. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-287 | Use the initial branch as a full list**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-286 the auxiliary construction attains d=2, giving D₂ in [48.703111383,48.703111384]. At m=1600 the rounded four-list example surpasses the three-list example between n=4442 and 4443.
**Artifacts:** REPORT.md TWO-286–287, augmented.py, augmented.txt, shift.py, shift.txt, firstswitch.py, distortdemo.py, enddesign.py, action.py, archdesign.py, sparsecuts.py, cuts.py, landen.py, taper.py, outbox.jsonl line 178. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-288 | Eventual exact search near the first corner**
**Status:** Unconditional
**Summary & key equation(s):** For n,m→∞ with n/m tending to a number in (0,2.83], an unrestricted maximum is eventually attained by TWO-287 at j=3 or 4, lengths within O(1) of the stationary profile times m. The D₂ offset selects the winning branch outside O(1/m) ambiguity at bounded offset.
**Artifacts:** REPORT.md TWO-273–279, TWO-286–291, outbox.jsonl lines 177–179
**Priority:** high

**TWO-289 | A single path of macroscopic runs**
**Status:** Unconditional
**Summary & key equation(s):** In TWO-288 any maximizing component subsequence has a limiting forest using full mass and a single path with strict endpoint marginal log(1+x)<λ. Outside samples are o(m).
**Artifacts:** REPORT.md TWO-269, TWO-274–279, TWO-289, outbox.jsonl line 177
**Priority:** high

**TWO-290 | Tail price from geometric gaps**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-289 with d=n+2 minus macroscopic sample sum, extra log distortion above the independent count formula is ≤d max_end log(1+x)+o(1+d). A strict predecessor at bounded d incurs at most one compensating factor 1+x from testing the low lane.
**Artifacts:** REPORT.md TWO-286–290, outbox.jsonl line 177
**Priority:** high

**TWO-291 | Bounded integer radius**
**Status:** Unconditional
**Summary & key equation(s):** In TWO-288 strict price separation forces d=0. Negative definite restricted Hessian at the winning branches gives integer length deviations O(1). Neither onset nor radius is explicit.
**Artifacts:** REPORT.md TWO-277–291, outbox.jsonl line 179
**Priority:** high

**TWO-292 | Exact all-pairs distortion control**
**Status:** Unconditional
**Summary & key equation(s):** All pair ratios are weighted averages of adjacent ones in the common forecast order. Exact SAMcalc and Bernstein scan at n=6,10,14,16 and m=2,4,6,13,40. At n=16 the maximum uses three lists at m=2 and two at the other tested widths. Local order control, no control_outcome returned.
**Artifacts:** REPORT.md TWO-142, TWO-271, TWO-292, distortenumerate.py, distortenumerate.txt, distortenumerate.log, widthjet.py, popword.py, oddregister.py, wideregister.py, finewidth.py, enddesign.py, action.py, archdesign.py, sparsecuts.py, cuts.py, landen.py, taper.py. Local imports include arch.py, family.py, samcalc_v3_1.py, scan.py
**Priority:** high

**TWO-293 | Alternating long runs shrink finite gaps**
**Status:** Unconditional
**Summary & key equation(s):** For the two specified programs with j long alternating blocks and scaled lengths x₀=N/m, x_i=k_i/m in a fixed compact positive range as m grows, log R_m equals −log(1+H₀₁)+Σ[log(1+x_(i+1))−2 log(1+H_(i,i+1))]+o(j), H(x,y)=xy/(x+y).
**Artifacts:** REPORT.md TWO-161, TWO-293–295, outbox.jsonl lines 180–181
**Priority:** high

**TWO-294 | Separable corner factors**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-293 each normalized sorted kernel has leading form r^(i+l) and absolute minor (b/m)(i′−i)(l′−l) r^(i+i′+l+l′) on logarithmic boxes, (r,b)=(1/(1+x),x/(1+x)) in ranks and (exp(−x),x) for continuous rescaled ranks. Exponential domination yields o(j) total log error.
**Artifacts:** REPORT.md TWO-162, TWO-293–294, outbox.jsonl line 180
**Priority:** high

**TWO-295 | Variance and endpoint factors**
**Status:** Unconditional
**Summary & key equation(s):** In TWO-293 the internal geometric-to-exponential variance ratio is (1+x)(1+y)/(1+H(x,y))². Five tested proportion lists at m=8,32,128 include (1,2,1), with log ratio about −0.852783 at m=128 versus limit log(54/125).
**Artifacts:** REPORT.md TWO-293–295, shrink.py, shrink.txt, shrink.log, finewidth.py, enddesign.py, action.py, archdesign.py, sparsecuts.py, cuts.py, landen.py, taper.py, outbox.jsonl line 181. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-296 | Most contracting lengths in the alternating family**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-293 with both m,j→∞, largest limiting −(m/n)log R_m in the stated class is max[2log(1+x/2)−log(1+x)]/x, in (0.14877663668964,0.14877663668965) at x≈3.07002495558494.
**Artifacts:** REPORT.md TWO-293–296, shrinkbest.py, shrinkbest.txt, landen.py, outbox.jsonl line 181. Local imports include arch.py, samcalc_v3_1.py
**Priority:** high

**TWO-296a | Opposite extreme for arbitrary words**
**Status:** Open / Diagnostic
**Summary & key equation(s):** As n/m and m both diverge, whether general chronological words exceed the alternating-family contraction rate of TWO-296 remains unresolved. TWO-356 covers fixed m=2 and TWO-349 restricted periods at 100 trits.
**Artifacts:** REPORT.md TWO-292–296, shrinkbest.py, shrinkbest.txt, distortenumerate.py, distortenumerate.txt. Local imports include action.py, arch.py, archdesign.py, cuts.py, enddesign.py, family.py, finewidth.py, landen.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, sparsecuts.py, taper.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-298 | Exterior trace parity in alphabet width**
**Status:** Unconditional
**Summary & key equation(s):** For k,p,r≥1 and C=B^k(Bᵀ)^k on m ranks, trace of the p-th exterior power of C^r is a polynomial of degree 2kpr even about −k/2 with integer zeros 1−p−k through p−1. Shift by directed run height exchanges strict and weak constraints.
**Artifacts:** REPORT.md TWO-267, TWO-298, outbox.jsonl line 182
**Priority:** high

**TWO-299 | Narrow recurrences yield wide characteristic data**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc transfer_recurrence and exact interpolation use widths through kp for a rank-p coefficient at r=1 when sampled Krylov orders are full. For k,p=1…5 two extra widths and reflections per case match. At D=3^100, k=p=5 the coefficient has 7733 bits. Local checks, no control_outcome returned.
**Artifacts:** REPORT.md TWO-298–299, runparity.py, runparity.txt, runparity.log, samcalc_v3_1.py
**Priority:** high

**TWO-300 | Analytic even expansions of the run spectrum**
**Status:** Unconditional
**Summary & key equation(s):** For fixed k and singular-value index, the corresponding singular value of B^k divided by (m+k/2)^k has a convergent even power series in 1/(m+k/2) matching all sufficiently large m. Fixed ratios have zero first correction in 1/m.
**Artifacts:** REPORT.md TWO-297–300, outbox.jsonl line 183
**Priority:** high

**TWO-301 | Second correction by endpoint and derivative**
**Status:** Unconditional
**Summary & key equation(s):** For fixed integer k≥2 and each fixed mode of k! h^k B^k J, h=1/(m+k/2), the relative h² coefficient is [k∫f′²+(k+2)f(0)f′(0)]/24 with f the unit real limiting eigenfunction.
**Artifacts:** REPORT.md TWO-301, outbox.jsonl line 184
**Priority:** high

**TWO-302 | Opposite signs for two and three**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc interval composition and polynomial residuals for log(s₁/s₂) of B^k certify negative h² coefficient at k=2 and positive at every k=3 through 12.
**Artifacts:** REPORT.md TWO-302, mode2.py, mode2.txt, mode2.log, landen.py, samcalc_v3_1.py, outbox.jsonl line 185. Local imports include arch.py
**Priority:** high

**TWO-303 | Large run limit of the coefficient**
**Status:** Unconditional
**Summary & key equation(s):** Taking the fixed-k correction first, then k→∞, its value for log(s₁/s₂) is k²/4+O(k) by compression to the first two exponential polynomial modes.
**Artifacts:** REPORT.md TWO-303, moderamp.py, moderamp.txt, outbox.jsonl line 185
**Priority:** high

**TWO-304 | Uniform two-mode certificate**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc intervals with exact Taylor model of the scaled truncated-power operator prove 24c_k/k²>5.82 for every integer k≥64. Rank nine suffices for the log first-to-second singular ratio h² coefficient.
**Artifacts:** REPORT.md TWO-304, modeuniform.py, modeuniform9.txt, mode2.py, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** high

**TWO-306 | Geometric tail beats the bulk loss rate**
**Status:** Unconditional
**Summary & key equation(s):** In the TWO-293 limiting functional over all fixed finite j≥1 and positive scaled lengths, sup L/S=3(5−2√6). First ratio √6/3 and subsequent ratios 1+√6 attain the limit as S→0 then j→∞.
**Artifacts:** REPORT.md TWO-306, outbox.jsonl line 187
**Priority:** high

**TWO-308 | No last run at a fixed loss optimum**
**Status:** Unconditional
**Summary & key equation(s):** For each S>0 the TWO-306 supremum of L over finite positive lists of mass S requires an infinite summable list to attain. Every infinite positive maximizer is unimodal from index one and has tail ratio (1−√p)/(1+√p), p=∂₁a(x₀,x₁).
**Artifacts:** REPORT.md TWO-308, outbox.jsonl line 188
**Priority:** high

**TWO-309 | Analytic small-budget optimum**
**Status:** Unconditional
**Summary & key equation(s):** For all sufficiently small S>0 the infinite optimizer of TWO-308 is unique and the maximum is analytic with V(S)=3(5−2√6)S−(K/D²)S²+O(S³). SAMcalc bounds K/D² between 0.022282967550738 and 0.022282967550739.
**Artifacts:** REPORT.md TWO-309, losscurve.py, losscurve.txt, landen.py, samcalc_v3_1.py, outbox.jsonl line 188. Local imports include arch.py
**Priority:** high

**TWO-310 | Best affine upper bound for fixed-budget loss**
**Status:** Unconditional
**Summary & key equation(s):** For the TWO-308 functional at all S>0, V(S)<ρS+C and V(S)=ρS+C+O(1/S), ρ the TWO-296 rate. C=P−T from two independent monotone path optimizations.
**Artifacts:** REPORT.md TWO-310–311, lossends.py, lossends.txt, shrinkbest.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 189. Local imports include arch.py
**Priority:** high

**TWO-311 | Initial boundary and trial paths**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc verifies B(y)+d(q,y)<B(q) over [0,2] using 200 cells and the derivative sign above 2 through q. Two finite paths give 0.7249530430<C<1.7472329977.
**Artifacts:** REPORT.md TWO-311, lossends.py, lossends.txt, shrinkbest.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 189. Local imports include arch.py
**Priority:** high

**TWO-312 | Multiplicative envelope solver**
**Status:** Unconditional
**Summary & key equation(s):** For end optimization on n ordered knots, normalizing by √(1+x/2) reduces transitions to maximizing Z(x)(1+xy/(x+y)). The mixed derivative orders winners, yielding O(n log n) comparisons excluding weight preparation and bit costs.
**Artifacts:** REPORT.md TWO-312, lossgrid.py, lossknots.py, lossends.py, shrinkbest.py, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** high

**TWO-314 | Rounding cost for unbounded path lengths**
**Status:** Unconditional
**Summary & key equation(s):** For N=65536 uniform head and quadratic tail knots on [q,5q] and [0,q], loss in C from restricting to knots is ≤26000/N² by deleting redundant nodes and independent mean-preserving rounding.
**Artifacts:** REPORT.md TWO-314, outbox.jsonl line 190
**Priority:** high

**TWO-315 | Two-end excess enclosure**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc interval weights and ordered Bellman sweeps plus TWO-314 prove 0.76956091347<C<0.769566968 for the sharp affine envelope of TWO-310.
**Artifacts:** REPORT.md TWO-315, lossgrid.py, lossgrid65536.txt, lossgrid65536.log, lossknots.py, lossknots65536.txt, lossknots65536.log, lossends.py, shrinkbest.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 190. Local imports include arch.py
**Priority:** high

**TWO-316 | Infinite ends and unique left profile**
**Status:** Unconditional
**Summary & key equation(s):** For the TWO-310 cost, P is attained by a unique strictly decreasing left list tending to q, T by strictly decreasing two-sided lists from q to 0. Normalized right solutions form a compact set. A maximum log ratio proves left uniqueness.
**Artifacts:** REPORT.md TWO-316, lossends.py, lossends.txt, shrinkbest.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 192. Local imports include arch.py
**Priority:** high

**TWO-317 | Forbidden nodes in a continuous model**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc 320-trit backward intervals exclude every node 10^(−k), k=30,35,…,80, in any optimal right list of TWO-316. A visit to 10⁻³⁰ forces a ratio >1.0000122 after 104 updates.
**Artifacts:** REPORT.md TWO-317, lossorbitfine.py, lossorbitfine.txt, lossrate.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 191. Local imports include arch.py
**Priority:** high

**TWO-318 | A finite number of optimal shapes**
**Status:** Unconditional
**Summary & key equation(s):** For the TWO-310 right-end problem the set of optimal decreasing lists is finite modulo integer index shifts. Analytic tail matching, strict ordering and the forbidden point in TWO-317 exclude accumulation.
**Artifacts:** REPORT.md TWO-316–318, lossorbitfine.py, lossorbitfine.txt, lossrate.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 192. Local imports include arch.py
**Priority:** high

**TWO-319 | Nonconstant periodic correction in a continuous loss model**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-308 as S→∞, V(S)=ρS+C−qU″(q) dist(S,A+qℤ)²/(2S)+o(1/S), with finite nonempty offsets from optimal end masses. The scaled deficit approaches a nonconstant periodic function.
**Artifacts:** REPORT.md TWO-310–319, lossorbitfine.py, lossorbitfine.txt, lossrate.py, lossends.py, lossends.txt, shrinkbest.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 193. Local imports include arch.py
**Priority:** high

**TWO-320 | Analytic entry band**
**Status:** Unconditional
**Summary & key equation(s):** Every TWO-316 optimal right orbit has a node in [1.30,2.95]·10⁻³⁸. Its ratio obeys analytic uncertainty ≤40|y| from the limiting value on |y|≤4·10⁻³⁸. SAMcalc certifies derivative bounds on the two stated disks.
**Artifacts:** REPORT.md TWO-320, lossderiv2.py, lossderiv2.txt, lossderiv2.log, lossorbitfine.py, lossrate.py, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** high

**TWO-321 | Half-radius Taylor verification**
**Status:** Unconditional
**Summary & key equation(s):** For the entering band of TWO-320, 55 closed subintervals at degree 18 and scale 250 certify overshoot, reversal or derivative instability except on [1.87,1.96]·10⁻³⁸. There node 127 exceeds 3 and increases, and its ratio to node 128 decreases.
**Artifacts:** REPORT.md TWO-321, lossfixed.py, lossfixed.txt, lossfixed.log, lossrate.py, lossderiv2.py, lossderiv2.txt, landen.py, samcalc_v3_1.py. Local imports include arch.py, lossorbitfine.py
**Priority:** high

**TWO-322 | Exactly one right end and a single phase**
**Status:** Unconditional
**Summary & key equation(s):** In the TWO-310 limiting optimization a Jacobi variation excludes negative sensitivities, and the maximum log excess excludes two solutions in the surviving interval. Exactly one minimizing right path exists up to shift, so TWO-319 has exactly one offset modulo q.
**Artifacts:** REPORT.md TWO-316–322, lossfixed.py, lossfixed.txt, lossfixed.log, lossderiv2.py, lossderiv2.txt, lossrate.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 194. Local imports include arch.py, lossorbitfine.py
**Priority:** high

**TWO-324 | Positive dimension reduction for two-row kernels**
**Status:** Unconditional
**Summary & key equation(s):** For integer k,m≥2 the absolute minor with sides a,b is (k−1)/(m+k−2)² times a sum of two c_(k−1) products weighted by B−A−1. The continuous version integrates weight B−A. The input increments are individual c_N entries.
**Artifacts:** REPORT.md TWO-324, outbox.jsonl line 196
**Priority:** high

**TWO-325 | Long runs without a balance restriction**
**Status:** Unconditional
**Summary & key equation(s):** In TWO-293 as m and the minimum of N,k_i grow, −log R_m=L+O(Σ(1/k_i+1/m)) including k₀=N. Independent-vertex normalization gives quadratic remainder O(Σ(1/k_i+1/m)²) after first corrections.
**Artifacts:** REPORT.md TWO-325
**Priority:** high

**TWO-326 | Finite bulk correction flips at k=m**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-325 the three-neighbor first coefficient D is uniformly bounded. Its equal-length specialization σ(x)=x(x−1)(2x+1)/[2(1+x)(2+x)²] corrects the limiting bulk loss per run by σ(x)/m at fixed positive x=k/m.
**Artifacts:** REPORT.md TWO-326, outbox.jsonl line 197
**Priority:** high

**TWO-327 | Simultaneous phase and finite-width correction**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-293 pairs totaling n+1 ranks of run length with each length ≥K, S=(n+1)/m→∞, m≥cS² with fixed c>0, K/m^(1/3)→∞ and KS/m→0, maximum negative log ratio is V(S)+σ(q)S/(qm)+o(1/S). V is given by TWO-319.
**Artifacts:** REPORT.md TWO-327, TWO-319, TWO-323, TWO-326
**Priority:** high

**TWO-328 | Coupling removes the small-run singularity**
**Status:** Unconditional
**Summary & key equation(s):** For sufficiently large minimum length and m, a shared exponential and geometric representation gives normalized edge difference O(1/m) in L² for arbitrary positive aspect ratios at ordinary vertices, with mixed marked-run expansion. The special input is paid separately.
**Artifacts:** REPORT.md TWO-328, outbox.jsonl line 198
**Priority:** high

**TWO-329 | A fixed minimum run length suffices**
**Status:** Unconditional
**Summary & key equation(s):** The TWO-327 formula extends to m/(S log S)→∞, S→∞, KS/m→0, K≥K₀ an absolute sufficiently large integer, in the same TWO-293 pair family. The cutoff is sufficient, its least admissible value unknown.
**Artifacts:** REPORT.md TWO-327–329
**Priority:** high

**TWO-330 | Charged difference of remainders**
**Status:** Unconditional
**Summary & key equation(s):** In TWO-328 after all ordinary first corrections D_i/m the remainder is O(ε₀+ε₁+Σ_{i=2}^j ε_i/m), ε_i=1/m+1/k_i. The kernel interpolation also controls the difference of second-order errors.
**Artifacts:** REPORT.md TWO-330, TWO-328
**Priority:** high

**TWO-331 | Telescoping short-run law**
**Status:** Unconditional
**Summary & key equation(s):** For any positive center x≤1 and nonnegative neighbors y,z, a=y/(y+x), b=x/(x+z), e=b−a, D=6[F(b)−F(a)]−3e²+2e³+O(x), F(t)=t−5t²/2+5t³/3. The uniform signed remainder controls arbitrary strings of small runs.
**Artifacts:** REPORT.md TWO-331, outbox.jsonl line 199
**Priority:** high

**TWO-332 | Phase persists for all S=o(m) in the long-run family**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-293 pairs with every length including N ≥K≥K₀ sufficiently large absolute, S=(n+1)/m→∞, S=o(m), KS/m→0, maximum negative log ratio is ρS+C+σ(q)S/(qm)−qU″(q)dist(S,A+qℤ)²/(2S)+o(1/S). Extends TWO-327 and 329.
**Artifacts:** REPORT.md TWO-319, TWO-323–332, outbox.jsonl line 200
**Priority:** high

**TWO-333 | Repeated-run spectral loss**
**Status:** Unconditional
**Summary & key equation(s):** For k,m large the limiting negative log distortion per repeated run equals G=log inverse singular-ratio change as defined in REPORT.md. G=ψ(k/m)+σ(k/m)/m+O(1/(mk)+1/m²).
**Artifacts:** REPORT.md TWO-333, TWO-326, TWO-330
**Priority:** high

**TWO-334 | Rational second coefficient**
**Status:** Unconditional
**Summary & key equation(s):** On compact positive x=k/m the next term is τ(x)/m² with τ the displayed sextic over 16(1+x)²(2+x)⁴. SAMcalc packed_product supplies moment quadrature and exact rational interpolation. τ(1)=−203/1296.
**Artifacts:** REPORT.md TWO-334, losssecond2.py, losssecond2.txt, losssecond2.log, losstau.py, losstau.txt, losstau.log, landen.py, samcalc_v3_1.py, outbox.jsonl line 201. Local imports include arch.py
**Priority:** high

**TWO-335 | Reflected traces transfer high accuracy to arbitrarily large widths**
**Status:** Unconditional
**Summary & key equation(s):** For k→∞, 0<x=k/m≤2, G=ψ(x)+σ(x)/m+τ(x)/m²+O(x²/k³). Even trace polynomials and a mesh derivative estimate recover the double zero at infinite width.
**Artifacts:** REPORT.md TWO-335, TWO-298, TWO-334, outbox.jsonl line 202
**Priority:** high

**TWO-337 | Three-term fixed-run coefficient**
**Status:** Unconditional
**Summary & key equation(s):** For the fixed-k log spectral correction of TWO-301 as k→∞, c_k=k²/4−k/8−9/32+O(1/k).
**Artifacts:** REPORT.md TWO-337, TWO-335, outbox.jsonl line 202
**Priority:** high

**TWO-338 | Isolate bulk coefficients with two finite lists**
**Status:** Unconditional
**Summary & key equation(s):** For equal k in TWO-293 including N, loss at j=4 minus loss at j=3 matches both bulk coefficients through m⁻² on compact positive k/m. Opposite signs relative to ψ for shifts 1,2 at m=16 through 512 by powers of two.
**Artifacts:** REPORT.md TWO-338, lossshift.py, lossshift.txt, lossshift.log, lossrows.py, losssigma.py, losssigma.txt, losssigma.log, shrink.py, sparsecuts.py, cuts.py, finewidth.py, landen.py, samcalc_v3_1.py. Local imports include action.py, arch.py, archdesign.py, enddesign.py, family.py, oddregister.py, popword.py, scan.py, taper.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-340 | Simultaneous monotonicity of spectral loss**
**Status:** Unconditional
**Summary & key equation(s):** For every sufficiently large m, G(k,m) increases strictly with integer k≥1. It decreases strictly from m to m+1 for every k≥3 and increases for k=1,2. Its sign is negative exactly at 1,2.
**Artifacts:** REPORT.md TWO-340, TWO-335–337, modecompare.py, modecompare.txt, mode2.py, mode2.txt, modemid.py, modemid.txt, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** high

**TWO-341 | Best repeating length beats every mixed period**
**Status:** Unconditional
**Summary & key equation(s):** For every sufficiently large fixed m and TWO-293 pairs with all lengths ≥ sufficiently large absolute K₀, supremal long-history loss per scaled unit is p_m=max_k mG(k,m)/k. Every nonconstant periodic run pattern has strictly smaller rate. A uniform finite bound charges bad mass and squared good changes.
**Artifacts:** REPORT.md TWO-341, TWO-325–328, TWO-333–335, outbox.jsonl lines 203–204
**Priority:** high

**TWO-342 | Rounding phase of the best rate**
**Status:** Unconditional
**Summary & key equation(s):** As m→∞, p_m has a 1/m² term a+f″(q)dist(qm+b,ℤ)²/2 with b≈1.52992025354451. Only nearest integers can compete outside O(1/m) half-integer neighborhoods. Six estimates for 5 through 100 trits use SAMcalc intervals.
**Artifacts:** REPORT.md TWO-342, losspeak.py, losspeak.txt, losspeak.log, lossrate.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 204. Local imports include arch.py
**Priority:** high

**TWO-344 | Exponential stabilization in fixed-width residue classes**
**Status:** Unconditional
**Summary & key equation(s):** In the same family at sufficiently large fixed m with K₀≤K≤smallest maximizing length, subtracting p_m S leaves a constant per residue modulo the lcm of maximizing lengths up to O(exp(−γn)), γ>0 depending on m,K. The period need not be minimal.
**Artifacts:** REPORT.md TWO-344, TWO-341, outbox.jsonl lines 205–206
**Priority:** high

**TWO-345 | Short candidate exclusion at 100 trits**
**Status:** Unconditional
**Summary & key equation(s):** For m=(3¹⁰⁰−1)/2 and 1≤k≤10⁷, mG(k,m)/k<0.05 by two-mode compression and cell projection.
**Artifacts:** REPORT.md TWO-345, TWO-301
**Priority:** high

**TWO-346 | Explicit intermediate comparison**
**Status:** Unconditional
**Summary & key equation(s):** At 100 trits for k≥10⁷ and k/m≤1/2, coupled normalized operators give |G−ψ|≤180000/m and G/(k/m)<0.12.
**Artifacts:** REPORT.md TWO-346, TWO-328, losswinner.py, losswinner.txt, losspeak.py, lossrate.py, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** high

**TWO-347 | Explicit large-run remainder**
**Status:** Unconditional
**Summary & key equation(s):** At 100 trits for all k/m≥1/2 the absolute error after τ(k/m)/m² in G is ≤10³²/m³ by analytic coefficient and norm bounds.
**Artifacts:** REPORT.md TWO-347, TWO-334
**Priority:** high

**TWO-350 | Nine among constant lengths**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc spectral intervals and analytic tail. For m=2 the maximum of log(θ_k² r_k)/k over positive integers k occurs uniquely at nine, with r second over first continuous singular value. The inverse ratio is ≥2k−4 for k≥3.
**Artifacts:** REPORT.md TWO-350, lossfive.py, lossfive.txt, lossfive.log, mode2.py, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** high

**TWO-351 | Two-sided projection and angle test**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, transfer operators. For m=2 and unequal i>j≥1 the two scalar changes have projection factors ≥√((2i+1)(2j−1))/(i+j). Half-product norm squared is bounded by M on the top overlap plane.
**Artifacts:** REPORT.md TWO-351, TWO-300, TWO-352
**Priority:** high

**TWO-352 | All joins except length one**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc polynomial moments plus analysis. At m=2 every adjacent pair i,j≥2 except (9,9) pays strictly negative symmetric excess using the second moment for j=2, spectral angles or tails elsewhere.
**Artifacts:** REPORT.md TWO-352, fivewide.py, fivewide.txt, fivewide.log, fivecert.py, fivecert.txt, fivecert.log, fivetail.py, fivetail.txt, fivetail.log, mode2.py, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** high

**TWO-353 | Signed transfer between two neighbors**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, operator theory for m=2. Across t≥1 consecutive ones between i,j≥2, the normalized minor payment is bounded by the two-by-two cross matrix at t=1 and by separate second moments at t≥2.
**Artifacts:** REPORT.md TWO-353, TWO-351–354, fivetail.py, fivetail.txt, fivetail.log. Local imports include arch.py, fivewide.py, landen.py, mode2.py, samcalc_v3_1.py
**Priority:** high

**TWO-354 | Complete singleton bridge certificate**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc intervals at m=2. All 12720 unordered pairs from 2 through 160 pass t=1, maximum used upper bound <0.9992974869. All side bounds pass t≥2 and TWO-353 covers larger indices.
**Artifacts:** REPORT.md TWO-354, fivegate.py, fivegate.txt, fivegate.log, fivegate2.py, fivegate2.txt, fivegate2.log, fivesand2.py, fivesand2.txt, fivesand2.log, fivesand3.py, fivesand3.txt, fivesand3.log, mode2.py, landen.py, samcalc_v3_1.py, fivetail.py, fivetail.txt, fivetail.log, fivewide.py. Local imports include arch.py
**Priority:** high

**TWO-357 | Nine residue limits**
**Status:** Unconditional
**Summary & key equation(s):** For m=2 the unrestricted maximum in TWO-356 minus gn converges exponentially along every class modulo nine by compactness and insertion or deletion inside a linear stretch.
**Artifacts:** REPORT.md TWO-357, TWO-300, TWO-356, fivesand3.py, fivesand3.txt. Local imports include arch.py, fivegate2.py, fivesand2.py, landen.py, mode2.py, samcalc_v3_1.py
**Priority:** high

**TWO-358 | One repeat reverses the long-run effect**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAMcalc, m=2. Compare (AB⁸)^j to that word without its first A. The continuous to finite gap ratio is 7/16 at j=1, above one at j=2. The log increment per letter from 20 to 40 copies lies in (0.099214938999,0.099214939000). No control_outcome returned.
**Artifacts:** REPORT.md TWO-358, nines.py, nines.txt, nines.log, lossrows.py, shrink.py, landen.py, samcalc_v3_1.py. Local imports include action.py, arch.py, archdesign.py, cuts.py, enddesign.py, family.py, finewidth.py, oddregister.py, popword.py, scan.py, sparsecuts.py, taper.py, wideregister.py, widthjet.py
**Priority:** high

**TWO-359 | Three signed modes for nine comparisons**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc polynomial residuals for continuous K₉. Eigenvalues a,−b,c have ratios X=c/b≈.06246344 and Y=b/a≈.029429404. Fourth absolute mode divided by b is <.006282, finite ratio θ₉⁻²<.01205, and X²<Y<X.
**Artifacts:** REPORT.md TWO-359, ninemodes.py, ninemodes.txt, ninemodes.log, mode2.py, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** high

**TWO-361 | Fixed winning templates modulo eighteen**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, spectral expansion for TWO-360 at m=2. Along each n modulo 18 the list of maximizing adjacent end patterns eventually stabilizes, with a bounded number of maximizing pairs overall.
**Artifacts:** REPORT.md TWO-359–361, ninemodes.py, ninemodes.txt, outbox.jsonl line 210. Local imports include arch.py, landen.py, mode2.py, samcalc_v3_1.py
**Priority:** high

**TWO-362 | A fixed near-optimal margin**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, m=2 forecasts. Adjacent gaps equal 2/(5 d(w)d(v)) for unscaled integer masses. Every pair within some fixed positive log loss of H(n) at large n consists solely of consecutive gaps from a finite list attaining the limiting centered score.
**Artifacts:** REPORT.md TWO-356, TWO-360–362
**Priority:** high

**TWO-363 | Two decay scales**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM for n=9h+a at m=2, 0≤a<9. The log maximum equals gn+C_a+D(−X)^h+E(−Y)^h+o(Y^h), with lexicographically maximal coefficients on even h and minimal on odd h among limiting optimal templates.
**Artifacts:** REPORT.md TWO-359–363, ninemodes.py, ninemodes.txt. Local imports include arch.py, landen.py, mode2.py, samcalc_v3_1.py
**Priority:** high

**TWO-365 | Highest accumulation value**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, five levels, fixed n modulo nine. The kth adjacent score minus gn converges for each k counting multiplicity. These limits decrease to the largest limit with at least two divergent nine-stretches, strictly below each finite rank.
**Artifacts:** REPORT.md TWO-360, TWO-364–365, outbox.jsonl line 211
**Priority:** high

**TWO-51D | Third power resource ceiling**
**Status:** Open / Diagnostic
**Summary & key equation(s):** TWO-51 third powers interrupted under eight and twelve second exploratory limits and 1200000 KiB virtual-memory ceiling. Unbounded unrestricted frontier unresolved. No control_outcome returned. TWO-53 resolves the bounded cases through four.
**Artifacts:** REPORT.md TWO-51, powers.py, powers.txt, powerseed.py, powerseed.txt, front.py, examine.py, exactmat.py. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, full.py, geometry.py, labels.py, line.py, physical.py, quotient.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py, words.py
**Priority:** medium

**TWO-52 | Quotient search and shortcuts**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Bounded matrix quotient searches for TWO-50. Initial pairs dominated in full-map comparison. Keeping two suffix symbols and pruning dominated prefixes yielded reusable alternatives. Short word and seed scans in REPORT. No global minimality claim. No control_outcome returned.
**Artifacts:** REPORT.md TWO-52, quotient.py, quotient.txt, examine.py, examine.txt, words.py, exactmat.py, exactmat.txt, efficient.py, efficient.txt, repeat.py, repeat.txt, seeds.py, seeds.txt, front.py. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, full.py, geometry.py, labels.py, line.py, physical.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py
**Priority:** medium

**TWO-46 | Inverted scale and incompatible starts**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. First abstract search erroneously multiplied by g instead of 2/g. Its route optima superseded by TWO-44. Direct physical checks found no shared start and finish for three initial pairs tried. TWO-45 adds AA to enable both loops.
**Artifacts:** REPORT.md TWO-46, routes_first.py, routes_first.txt, witnesses_first.txt, physical.py, physical.txt, routes.py, witnesses.py, witnesses.txt, loops.py, loops.txt, compare.py, compare.txt. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, geometry.py, labels.py, line.py, program.py, reach.py, samcalc_v3_1.py, scan.py, support.py, words.py
**Priority:** medium

**TWO-43 | Survival control**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. In TWO-42 local command independence failed at step three. Endpoint maximum through twenty terms revealed M(n)/3^n. Three sample ratios per segment compared to repeated A.
**Artifacts:** REPORT.md TWO-43, tails.py, tails.txt, survival_first.py, survival_first.txt, survival.py, survival.txt, dense.py, line.py, program.py. Local imports include alphabet.py, back.py, control.py, family.py, geometry.py, labels.py, reach.py, samcalc_v3_1.py, scan.py, support.py
**Priority:** medium

**TWO-38P | Longer history predictors**
**Status:** Unconditional
**Summary & key equation(s):** TWO-33 window lengths seven and eight bound lag≥6 and lag≥7 by 33529940114 and 33527954735 respectively over 30000000000. Neither separates lag three at coarse mesh. No control_outcome returned.
**Artifacts:** REPORT.md TWO-38, lag7.py, lag7.txt, lag7.json, lag8.py, lag8.txt, lag8.json, fixedupper.py, lower.py, feedback.py, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py
**Priority:** medium

**TWO-35 | Loose predictors and shorter lag**
**Status:** Open / Diagnostic
**Summary & key equation(s):** TWO-33. Independent maxima lost carry linkage. Float exploration identified joint potentials and support policies. Four-command predictor upper numerator 33905709709 leaves lag-three comparison open. No control_outcome returned.
**Artifacts:** REPORT.md TWO-35, fixedupper.py, fixedupper.txt, fixed6.py, fixed6.txt, delay.py, delay.txt, feedback.py, feedback.txt, lower.py, lower.txt, lag4.py, lag4.txt, lag4.json, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 19
**Priority:** medium

**TWO-18 | Independent hidden digits fail**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Locally independent substitute disagreed with TWO-6 at D=3. Initial hidden b=−a forces dependence. Ten-second cutoff during D=9. TWO-19 keeps the actual carry.
**Artifacts:** REPORT.md TWO-18, hidden.py, hidden.txt, typical.py, typical.txt, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py
**Priority:** medium

**TWO-13 | Interleaving fails**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Locally under TWO-14 D=9, six alternating blocks give 73089 versus independent chains 16641. Initial walk missed final freedom, D=3 length two predicted five versus nine, corrected TWO-14.
**Artifacts:** REPORT.md TWO-13, family.py, family.txt, triangle_first.py, triangle.py, triangle.txt, scan.py, samcalc_v3_1.py, outbox.jsonl line 7
**Priority:** medium

**TWO-10 | Negative witness fails for mixed runs**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM arithmetic. No control_outcome returned. Locally schedule 10000000 gives negative list 0 versus zero list 9. Of 255 schedules ending in 0 through length eight, 87 attained 3^r.
**Artifacts:** REPORT.md TWO-10, edit.py, edit.txt, spacing.py, spacing.txt, back.py, scan.py, samcalc_v3_1.py
**Priority:** medium

**TWO-4 | Size-label entropy**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic. Uniform input in TWO-2 gives size-label probabilities 4/9 and 5/9. GEN5_ENTROPY returned CERTIFIED_ENTROPY. No control_outcome returned.
**Artifacts:** REPORT.md TWO-4, scan.py, scan.txt, entropy.json, entropy.submitted.json, entropy.return, entropy.full.json, TWO_SWITCH3. Local imports include samcalc_v3_1.py
**Priority:** medium

**TWO-67D | Single quadratic misses modes**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local observation, no control_outcome returned. At segment 2, (1,1) uniform commands the quadratic for 2A+B gives unnormalized recurrence residuals −16,24,−48,… due to class imbalance.
**Artifacts:** REPORT.md TWO-67, iidsurv.py, iidsurv.txt second row, renew.py, renew.txt. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, geometry.py, labels.py, laggraph.py, line.py, physical.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py
**Priority:** medium

**TWO-86 | Rational-only guess and scan parity error**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. Initial quadratic form scan through discriminant 5000 skipped odd floor square roots, missing the irrational finite component at discriminant 33. Rational-only conjecture superseded by TWO-84.
**Artifacts:** REPORT.md TWO-86, quad.py, quad.txt, quad2.py, quad2.txt, outbox.jsonl lines 53–54
**Priority:** medium

**TWO-86C | Corrected elimination census**
**Status:** Unconditional
**Summary & key equation(s):** Local only, no control_outcome returned. In quad3.py for primitive negative-conjugate candidates with odd leading and middle coefficients, nonsquare D≡1 mod 8 through 1500, only D=33 retained a closed set. Greatest elimination depth for others was three first at 1441.
**Artifacts:** REPORT.md TWO-86, quad2.py, quad2.txt, quad3.py, quad3.txt
**Priority:** medium

**TWO-86D | Incoming constant congruence repaired**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local derivation, no control_outcome returned. AA before final shift has constant ±F(1), allowing 2 mod4 as for BA. Replace shortcut in TWO-84 by conjugate restriction from c divisible by four and BA permutation.
**Artifacts:** REPORT.md TWO-84,86D, outbox.jsonl lines 56–60
**Priority:** medium

**TWO-93D | Preliminary entropy diagnostics**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Midpoint probes at 8…256 bins by doubling and floating projective overlap terms at lengths 1…19. Positive overlap entropy first appears at length seven. Convergence of lower estimates to true reverse entropy not established. No control_outcome returned.
**Artifacts:** REPORT.md TWO-93, dimprobe.py, dimprobe.txt, collisionentropy.py, collisionentropy.txt, words.py, distribution.py. Local imports include samcalc_v3_1.py
**Priority:** medium

**TWO-96 | Iteration and finite grid diagnostics**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Floating subsolution and row sum trials on the TWO-94 transfer, including 262144 cells at twenty rounds and 32768 cells at 300 rounds. Cutoff thirty did not yield minimum above one at step 100 for powers 1.5,1.47,1.44 across four tested grids. Local only, no control_outcome returned.
**Artifacts:** REPORT.md TWO-96, lowerprobe.py, lowerprobe.txt, subprobe.py, subprobe.txt, subgrow.py, subgrow.txt, subdeep.py, subdeep.txt, submore.py, submore.txt, finer.py, finer.txt, addbranch.py, addbranch.txt
**Priority:** medium

**TWO-101 | Schedule sweep filename collision repaired**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. Later TWO-61 files overwrote the TWO-10 sweep. They now use stagespace names. Reconstructing the earlier sweep from back.py produced 255 cases and byte-identical dependent outputs for edit and factor. The original sweep source and table are unavailable.
**Artifacts:** REPORT.md TWO-10,11,61,101, spacing.py, spacing.txt, stagespace.py, stagespace.txt, back.py, scan.py, edit.py, edit.txt, edit_rebuilt.txt, factor.py, factor.txt, factor_rebuilt.txt. Local imports include prune.py, samcalc_v3_1.py
**Priority:** medium

**TWO-120 | Nearby word census and corrected asymptotic**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. In m=2,3,4,5,13 the preliminary scaled A gap doubled the limit by missing a common factor. Corrected in TWO-119. At maximum lengths 4,8,12 the nearest nonempty words in this scan are A^(n−1) and A^n.
**Artifacts:** REPORT.md TWO-120, oddgap_first.py, oddgap_first.txt, oddgap.py, oddgap.txt, popword.py, outbox.jsonl line 85. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** medium

**TWO-123 | One-letter exploration and block diagnostics**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Float single-letter tests motivated certified closure after common depths 5,24 at m=3,4. Floating block tests and prefix variants reached initial ceilings at m=13,40, longer m=13 suggested 45. At m=40 interval queue exceeded 300 with 308 open. Initial universal question open at this stage. No control_outcome returned. The m=40 queue is superseded by TWO-175–176 and the width classification by TWO-180.
**Artifacts:** REPORT.md TWO-123, reversal.py, reversal.txt, revcone.py, revcone.txt, revfour.txt, spectralgap.py, spectralgap.txt, multicone.py, multicone.txt, monobound.py, monobound.txt, multic13.txt, blockcone.py, block40.txt, outbox.jsonl line 86. Local imports include family.py, oddgap.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** medium

**TWO-130 | Triple orientation fails**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. Adjacent triple determinants at depth 3 for m=3 yield four negative, two zero and one positive. Sweep m=3,4,5,6,13 at depths 1,2,3,5,8.
**Artifacts:** REPORT.md TWO-130, curveprobe.py, curveprobe.txt, popword.py, oddregister.py, wideregister.py. Local imports include family.py, samcalc_v3_1.py, scan.py
**Priority:** medium

**TWO-131a | Single-step energy monotonicity fails**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. On row (72,−82,−26) an A raises H from 4564 to 5644.
**Artifacts:** REPORT.md TWO-131
**Priority:** medium

**TWO-138a | Mixed signs in two families**
**Status:** Open / Diagnostic
**Summary & key equation(s):** TWO-138 exceptional patterns have Newton coefficients of both signs. The simple sign certificate leaves their unrestricted run lengths unresolved. See TWO-139 for the four-A exception and TWO-140–141 for the five-block case. No control_outcome returned.
**Artifacts:** REPORT.md TWO-138, periodpoly.py, periodpoly.txt. Local imports include family.py, oddregister.py, periodfix.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** medium

**TWO-140 | Five-block sign reversal**
**Status:** Open / Diagnostic
**Summary & key equation(s):** D=9 odd blocks (1,x,1,y,z), x,y,z≥2. Scaled signed test 432d changes sign between the large diagonal (degree nine term −2x³y³z³) and x large for fixed y,z (positive quartic). Integer zeros unresolved.
**Artifacts:** REPORT.md TWO-139 final paragraph, periodpower.py, periodpower.txt, periodpoly.py, periodfix.py. Local imports include family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** medium

**TWO-141 | Necessary size for the five-block exception**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-140, any zero requires x≥60 and y,z≥10 by shifted coefficients and symmetry at fixed yz. The diagonal at x=60 reaches nonpositive values at 67..83 among 2..200.
**Artifacts:** REPORT.md TWO-141, fivebound.py, fivebound.txt, periodpower.py, periodpoly.py, periodfix.py. Local imports include family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** medium

**TWO-145a | Missing endpoint in first sign argument**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local derivation only, no control_outcome returned. Chronological AB derivative needs Δ≤1−b, not just Δ≤1. TWO-146 supplies the missing bound.
**Artifacts:** REPORT.md TWO-145–146, outbox.jsonl lines 99–102
**Priority:** medium

**TWO-147 | Bernstein adjacent minors**
**Status:** Open / Diagnostic
**Summary & key equation(s):** After degree elevation no negative adjacent minor seen in all words ending B through length 14 or B runs of 5,20,100,300 followed by AB, AAAB or AAB. General coefficient version open.
**Artifacts:** REPORT.md TWO-147, signprobe.py, signprobe.txt, widthjet.py, popword.py. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** medium

**TWO-164a | Endpoint Jacobian correction**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Earlier handoff constant 1/8 omitted one factor 1/4 for the extra sample pair. Corrected TWO-164 gives 1/32.
**Artifacts:** REPORT.md TWO-164, outbox.jsonl lines 116,118
**Priority:** medium

**TWO-173 | Run-length screening and unresolved smaller widths**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Twelve-step endpoint proxy across 16 half-widths and k=3..20, m=40 peak 2.90044. Exact test at m=59 failed to exceed 3 for k=8..10. No control_outcome returned. Counting threshold scan k=6..14 through m=199 first passes at m=61 for k=10. The smaller widths are settled in TWO-179–180.
**Artifacts:** REPORT.md TWO-172–173, chainrate.py, chainrate.txt, chainbound.py, chainbound.txt
**Priority:** medium

**TWO-178 | Full table screen and its cutoff**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local floating screen only, no control_outcome returned. Prefix comparison with full tables reached 16,276 states at m=40 and stopped past 50,000 at m=59 depth 79. Compressed screen at 59 used 1,187,728 full comparisons. TWO-177 and TWO-179 give the compact replacement.
**Artifacts:** REPORT.md TWO-178, preedge.cpp, preedge, pre59, pre40.txt, pre59.txt, slim.cpp, slim59, slim59.log, slim59.txt, outbox.jsonl lines 126–127
**Priority:** medium

**TWO-183a | Periodic attainment above threshold**
**Status:** Open / Diagnostic
**Summary & key equation(s):** For m≥60 whether the optimum β_m is attained by some finite repeating pattern remains open. TWO-183 establishes approximation. TWO-185,188 settle m=60,121 and TWO-201 all sufficiently large m.
**Artifacts:** REPORT.md TWO-183
**Priority:** medium

**TWO-204 | Root isolation stopped at 167**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. First [T/2,T] interval and 28 bisections failed the sum test at m=167. Replacing lower endpoint by T−2H/T corrected the scale in TWO-203.
**Artifacts:** REPORT.md TWO-204, stairs_first.py, stairs_first.txt, stairs.py, stairs.txt, chainpoly.py. Local imports include samcalc_v3_1.py
**Priority:** medium

**TWO-211 | Expanded submission and display recovery**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. tee collided with the runner's expanded submission filename, and full display truncated at 12000 characters. Rebuilt with payload equality and intact-tail checks against actual files.
**Artifacts:** REPORT.md TWO-211, taper_recover.py, taper.overlap.txt, taper.cut.txt, taper.json, taper.submitted.json, gain.submitted.json, key TWO_TAPER4096 return taper.full.json
**Priority:** medium

**TWO-229 | Search for a strict permutation reversal**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, exact sparse counts with continuous ranks. No reversal against every bound minimizer for entries 2…b at (j,b)=(3,14),(4,9),(5,7),(6,5),(7,4) or the nine specified defect families at j=8,10,14,17. No control_outcome returned. General question open.
**Artifacts:** REPORT.md TWO-229, ordersearch.py, ordersearch.txt, orderdefect.py, orderdefect.txt, archdesign.py, sparsecuts.py, cuts.py. Local imports include arch.py, family.py, landen.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, taper.py, wideregister.py, widthjet.py
**Priority:** medium

**TWO-231 | Modified duration cost**
**Status:** Unconditional
**Summary & key equation(s):** For c near 1/3 and bounded θ≥0, I_c(θ)=a^(−2)I(aθ), a=(3c)^(−1/3), with derivative in c equal to minimizing duration. Taking c=1/3+log log n/(6 log n) introduces the second term of TWO-230.
**Artifacts:** REPORT.md TWO-213, TWO-217, TWO-231
**Priority:** medium

**TWO-250 | Optional local time adjustment**
**Status:** Unconditional
**Summary & key equation(s):** For the n₀ construction of TWO-249, global duration rounding allows center error O(Y²/B) larger than O(log m). A smooth mass-preserving time change restricted to length Y/√log m near the first endpoint gives center error O(log m) with bounded energy cost.
**Artifacts:** REPORT.md TWO-249–250
**Priority:** medium

**TWO-258 | Short endpoint selection**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Exact comparison at a=6,10,14,18,22 for r=2…12 ending upward and N=1…3 on the left, N=1 on the right. Heuristic extension through a=120 retains one prefix per side at N=1 and selects starting lengths 5,4 at 120. Global choices remain open.
**Artifacts:** REPORT.md TWO-257–258, ends.py, endsearch.py, endsearch.txt, endbeam.py, endbeam.txt, sparsecuts.py, cuts.py, landen.py. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py
**Priority:** medium

**TWO-297 | First width slope scan in short periods**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Exact fixed-length width-jet differences for A B^(k−1) at k=1…20 and cyclic representatives of lengths 2…9 containing A, with doubling at floor(120/(2k)) and floor(96/(2k)) respectively. All single-block slopes below 0.0000024 in absolute value. No control_outcome returned. Spectral explanation in TWO-300.
**Artifacts:** REPORT.md TWO-143, TWO-297, shrinkjet.py, shrinkjet.txt, widthjet.py, popword.py. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** medium

**TWO-307 | Certified geometric-tail example**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc TernaryBall on the TWO-306 functional gives 0.30306152062<L/S<0.30306152063 with 16 links at S=10⁻⁶.
**Artifacts:** REPORT.md TWO-307, lossprice.py, lossprice.txt, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** medium

**TWO-313 | Free motion in cells**
**Status:** Unconditional
**Summary & key equation(s):** Relaxing monotone paths to pay one minimum U per occupied cell gives rigorous upper enclosures. Uniform grids with N=256 and 65536 give respectively 0.76715674481<C<0.80056602431 and 0.76955151180<C<0.76982899304.
**Artifacts:** REPORT.md TWO-313, lossgrid.py, lossgrid256.txt, lossgrid65536.txt, lossgrid65536.log, lossends.py, shrinkbest.py, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** medium

**TWO-339 | Implicit trailing zeros in exact rows**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc moment readout after dense integer accumulations with implicit zeros agrees through nine displayed decimal places with the sparse signed-sum method on the five listed cases, including k=768,m=256.
**Artifacts:** REPORT.md TWO-339, lossrows.py, lossrows.txt, lossrows.log, losssigma.py, losssigma.txt, shrink.py, sparsecuts.py, cuts.py, finewidth.py, landen.py, samcalc_v3_1.py. Local imports include action.py, arch.py, archdesign.py, enddesign.py, family.py, oddregister.py, popword.py, scan.py, taper.py, wideregister.py, widthjet.py
**Priority:** medium

**TWO-358b | Short exact optima**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc matrix readout, all distinct words of lengths ≤n, n=1,…,13 at m=2. Strict common order, maximum continuous to finite gap ratio 585/67 at n=9 and 1796500/126753 at n=13. No control_outcome returned.
**Artifacts:** REPORT.md TWO-358b, nines.py, nines.txt rows all, nines.log, lossrows.py, shrink.py, landen.py, samcalc_v3_1.py. Local imports include action.py, arch.py, archdesign.py, cuts.py, enddesign.py, family.py, finewidth.py, oddregister.py, popword.py, scan.py, sparsecuts.py, taper.py, wideregister.py, widthjet.py
**Priority:** medium

**TWO-363D | Remaining boundary choices**
**Status:** Open / Diagnostic
**Summary & key equation(s):** For m=2 the actual templates, their onset, the constants C_a,D,E and the least period within TWO-361–363 remain undetermined. Short optima through n=13 alone do not decide them.
**Artifacts:** REPORT.md TWO-358b, TWO-361–363, nines.py, nines.txt, nines.log. Local imports include action.py, arch.py, archdesign.py, cuts.py, enddesign.py, family.py, finewidth.py, landen.py, lossrows.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, shrink.py, sparsecuts.py, taper.py, wideregister.py, widthjet.py
**Priority:** medium

**TWO-368 | Finite end lists and higher widths**
**Status:** Open / Diagnostic
**Summary & key equation(s):** The maximizing list for J, its residue, the first nine layers of constants and an unrestricted higher-rank hierarchy are undetermined. The five-level determinant simplification depends on two ranks.
**Artifacts:** REPORT.md TWO-359–368, ninemodes.py, ninemodes.txt. Local imports include arch.py, landen.py, mode2.py, samcalc_v3_1.py
**Priority:** medium

**TWO-53C | Preliminary pruning rule superseded**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local first-pass proof search used unsupported gap shortcut 300 and a possible negative exponent. Replaced with proved integer comparisons in TWO-53. No control_outcome returned.
**Artifacts:** REPORT.md TWO-53, prune_first.py, prune_first.txt, prune.py, prune.txt
**Priority:** low

**TWO-52C | Inverse recursion depth**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local Python recursion failed on long B runs in the matrix prefix search. Forced B batching succeeded. No control_outcome returned.
**Artifacts:** REPORT.md TWO-52, exactmat_first.py, exactmat.py, efficient.py, efficient.txt. Local imports include quotient.py, words.py
**Priority:** low

**TWO-35C | Import collision**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local wildcard import shadowed edges and interrupted first upper check after lower result. Aliasing as successors corrected the call.
**Artifacts:** REPORT.md TWO-35, gap_first.txt, gap.py, gap.txt, fixedupper.py, lower.py, feedback.py, control.py, support.py, back.py, scan.py. Local imports include reset.py, samcalc_v3_1.py, typical.py
**Priority:** low

**TWO-29C | Padding normalization fault**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local missing lg import fixed. Initial subtraction from log₂3 gave negative rates because the row total was padded to nine. Corrected in TWO-29.
**Artifacts:** REPORT.md TWO-29, commands_first.py, commands_first.txt, commands.py, commands.txt, block.py, family.py, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py
**Priority:** low

**TWO-28 | Preliminary finite control search**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Under TWO-30 local floating-point optimization through 15 readings before eight-second cutoff. Optimal long-run feedback rate remains open. No control_outcome returned.
**Artifacts:** REPORT.md TWO-28, control.py, control.txt, support.py, back.py, scan.py, samcalc_v3_1.py
**Priority:** low

**TWO-22C | Frame mismatch**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local signed check failed on D=3 step two because carry rotated by −i. Frame i^(−j) needs +i to advance the local coordinates, corrected in TWO-22.
**Artifacts:** REPORT.md TWO-22, labels_first.py, labels_first.txt, labels.py, labels.txt, family.py, scan.py, samcalc_v3_1.py
**Priority:** low

**TWO-16 | Cosine sign and left constants**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Locally TWO-15 first check used 2x²−1 instead of 1−2x². Integer minus Phase9 then raised TypeError. Explicit Phase9 constants work.
**Artifacts:** REPORT.md TWO-16, spectrum_first.py, spectrum_first.txt, spectrum.py, spectrum.txt, triangle.py, family.py, scan.py, samcalc_v3_1.py
**Priority:** low

**TWO-7 | Posterior compression diagnostic**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM arithmetic. Under TWO-6 gcd compression retained 73,680 vectors at depth 15, maximum support seven through 15. No control_outcome returned. Finiteness resolved by TWO-8.
**Artifacts:** REPORT.md TWO-7, reset.py, reset.txt, support.py, back.py, scan.py, samcalc_v3_1.py
**Priority:** low

**TWO-0 | Installation**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAMcalc 3.1.0, 14 offline tests passed locally. No control_outcome returned. Root capabilities launcher missing target script at root, installed CURRENT_REVISION/capability_menu.py --context Duck worked directly.
**Artifacts:** engine.sha256, version.txt, tests.log, test_v31.py, samcalc_v3_1.py, READING_NOTES.md, REPORT.md TWO-0, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md, UPGRADE_INDEX.md
**Priority:** low

**TWO-55D | Display truncation corrected**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local previews truncated at 12000 characters. Parsed complete returns copied from native records. Initial result field lookup corrected to returned. No control_outcome returned on either task.
**Artifacts:** REPORT.md TWO-55D, entropy.preview.txt, gain.preview.txt, entropy.full.json, gain.full.json, TWO_SWITCH3, TWO_GAIN_ID
**Priority:** low

**TWO-60 | Eigenvector arithmetic correction**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. D(Mf)=−151316, not the preliminary negated D(M(1,1))=−686354. Corrected bound d≥−2 retains all six matrix classes.
**Artifacts:** REPORT.md TWO-60, barriercheck.py, barriercheck.txt first two lines, barriers.py, barriers.txt. Local imports include exactmat.py, prune.py, quotient.py, words.py
**Priority:** low

**TWO-60C | Continued fractions of the first powers**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, Euclidean division for M^k(3) at k=1…4 shows a repeated block of 14 digits between boundary changes. No general bound for unseparated powers obtained this way. Local observation, no control_outcome returned.
**Artifacts:** REPORT.md TWO-60, barriercheck.py, barriercheck.txt lines 3–6, prune.py. Local imports include barriers.py, exactmat.py, quotient.py, words.py
**Priority:** low

**TWO-61D | Initial spacing comparison**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Preliminary spacing without J in last sum generated times 388009…388045 at stage twelve. Extra J adopted for the bound on (K+3)y−x in TWO-61. Local only, no control_outcome returned.
**Artifacts:** REPORT.md TWO-61D, spacing_first.py, spacing_first.txt, stagespace.py, stagespace.txt. Local imports include prune.py
**Priority:** low

**TWO-66D | Preliminary support partitions**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local only, no control_outcome returned. Exact signature refinement for the full support graph gave 32 classes retaining action sets and explicit zero entries, 22 for averaged commands after zero removal. Minimality unexamined.
**Artifacts:** REPORT.md TWO-66D, lump.py, lump.txt, iid.py, iid.txt. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, geometry.py, labels.py, line.py, physical.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py
**Priority:** low

**TWO-93 | Bin endpoint exception**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. Initial split at r=1 raised ZeroDivisionError before any bins. Corrected by explicit zero vector.
**Artifacts:** REPORT.md TWO-93, dimprobe_first.py, dimprobe_first.txt, dimprobe.py, dimprobe.txt. Local imports include distribution.py, samcalc_v3_1.py
**Priority:** low

**TWO-100D | Unrestricted cylinders overlap**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. First one-block separation check used all incoming ratios ≥1 and failed. Restrict complete-block tails to [2,3] as justified in TWO-100.
**Artifacts:** REPORT.md TWO-100D, sparseaddress_first.py, sparseaddress_first.txt, sparseaddress.py, sparseaddress.txt. Local imports include exactmat.py, quotient.py, samcalc_v3_1.py, words.py
**Priority:** low

**TWO-112D | Missing import**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. Initial odd register comparison stopped at missing Fraction import. Corrected before TWO-112 sweep.
**Artifacts:** REPORT.md TWO-112, oddregister_first.py, oddregister_first.txt, oddregister.py, oddregister.txt. Local imports include family.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** low

**TWO-123D | Vacuous cubic test fixed**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. An extra assertion in the first phase check simplified to an identity. Replacement checks the cubic combination of two Phase9 modes in D=9.
**Artifacts:** REPORT.md TWO-123, spectralgap_first.py, spectralgap_first.txt, spectralgap.py, spectralgap.txt. Local imports include samcalc_v3_1.py
**Priority:** low

**TWO-137a | Signed trace diagnostic corrected**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. AB signed polynomial at −1 is 1, initially −3 by using absolute inverse trace. TWO-137 directly tests both signs.
**Artifacts:** REPORT.md TWO-137, periodscan.py, periodscan.txt, periodfix.py, periodfix.txt, periodboth.py, periodboth.txt. Local imports include family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** low

**TWO-141a | Simple shifted positivity runs out**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. TWO-141 shift by two first gives a negative coefficient at x=23 (−60) and y=10 (−264), prompting fixed-product reduction.
**Artifacts:** REPORT.md TWO-141, fivebound.py, fivebound.txt, periodpower.py, periodpoly.py, periodfix.py. Local imports include family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py
**Priority:** low

**TWO-152a | Integer-zero float contamination**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local only, no control_outcome returned. Exploratory polynomial recurrence introduced floats with integer zero division and returned tiny negative curvature numerator at j=0 for linear P₀. TWO-152 checks exact rational types.
**Artifacts:** REPORT.md TWO-152, crosscert.py, crosscert.txt, crossproof.py, crossproof.txt, zigmono.py, zigcount.py. Local imports include samcalc_v3_1.py
**Priority:** low

**TWO-170 | Overlap approach and short links**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Exploratory widening of halves via association encountered edges linking long runs. The intended uniform exponential improvement is precluded by TWO-166. No control_outcome returned.
**Artifacts:** REPORT.md TWO-170, outbox.jsonl lines 119–121
**Priority:** low

**TWO-304a | Insufficient rank**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local rank-six enclosure on 0<1/k≤1/64 left the sign assertion unresolved because the second slope error could reach 16.68. Resolved by TWO-304.
**Artifacts:** REPORT.md TWO-304, modeuniform.py, modeuniform64.txt, mode2.py, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** low

**TWO-317a | Wide backward intervals**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local backward intervals at 80 trits with exponents 7 through 25 straddled ratio one. TWO-317 resolves exclusion using other nodes.
**Artifacts:** REPORT.md TWO-317a, lossorbit.py, lossorbit.txt, lossends.py, shrinkbest.py, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** low

**TWO-320a | Loose square-root derivative bound**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local independent-factor bound reached 4.46088987 for the late y derivative, failing the limit 4. Corrected by the polynomial minimum in TWO-320.
**Artifacts:** REPORT.md TWO-320a, lossderiv.py, lossderiv.txt, lossderiv.log, lossorbitfine.py, lossrate.py, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** low

**TWO-321a | Direct disk overestimation**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Initial 16 local pilots encountered wide enclosures at steps 115–116. Derivative payments resolved these pilots at varying indices before the fixed-index cover of TWO-321.
**Artifacts:** REPORT.md TWO-321a, lossdisk.py, lossdisk.txt, lossdisk.log, lossdiag.py, lossdiag.txt, lossdisk2.py, lossdisk2.txt, lossdisk2.log, lossrate.py, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** low

**TWO-323a | Reciprocal error in left trial**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local initial shooting trial interchanged a boundary ratio and reciprocal, producing only two left entries. TWO-323 fixes the equation and checks the boundary residual explicitly.
**Artifacts:** REPORT.md TWO-323a, lossseed.py, lossseed.txt, lossseed.log, lossseed2.py, lossseed2.txt, lossrate.py, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** low

**TWO-334a | Empty sum produced floating zero**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local leading-minor check failed after the z=0 empty sum entered float arithmetic. Corrected by an exact Fraction zero in TWO-334.
**Artifacts:** REPORT.md TWO-334a, losssecond.py, losssecond.txt, losssecond.log, losssecond2.py, losssecond2.txt. Local imports include arch.py, landen.py, samcalc_v3_1.py
**Priority:** low

**TWO-355a | Isolation and directed bound**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local cap about 0.22 failed k=1 isolation. Correcting to 0.13 through 20 leaves positive directed bounds at (3,1) and (6,2). No control_outcome returned.
**Artifacts:** REPORT.md TWO-355a, fiveband.py, fiveband.txt, fiveband.log, fiveband2.py, fiveband2.txt, fiveband2.log, mode2.py, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** low

**TWO-355b | Truncated half-products**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** NumPy exploratory midpoint pilot with 512 cells still gave positive estimates in both directions at (4,1). No control_outcome returned.
**Artifacts:** REPORT.md TWO-355b, fiveprobe.py, fiveprobe.txt
**Priority:** low

**TWO-355c | Moment relaxations**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** NumPy j=2 diagnostic at i=3 gave −0.202217, −0.202106, −0.190774 through three relaxations. Replaced by TWO-352. No control_outcome returned.
**Artifacts:** REPORT.md TWO-355c, fivearrow.py, fivearrow.txt, fivearrow2.py, fivearrow2.txt, fivearrow3.py, fivearrow3.txt, fivecert.py, fivecert.txt. Local imports include arch.py, fiveprobe.py, fivewide.py, landen.py, mode2.py, samcalc_v3_1.py
**Priority:** low

**TWO-355d | Crude bridge bounds**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** NumPy equal-neighbor exploration left positive estimates at 5–8 using s+b. Maximal cross assumption from rounded rows gave factor >1.84 at (6,6). No control_outcome returned.
**Artifacts:** REPORT.md TWO-355d, fivebridge.py, fivebridge.txt, fivecheck.py, fivecheck.txt. Local imports include fiveprobe.py
**Priority:** low

**TWO-355e | Loose side cap**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** At m=2 the first t≥2 test left 40–51 positive, resolved by signed trial Rayleigh values. No control_outcome returned.
**Artifacts:** REPORT.md TWO-355e, fivegate.py, fivegate.txt, fivegate.log, fivegate2.py, fivegate2.txt, fivegate2.log, mode2.py, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** low

**TWO-355f | Wrong integrated power**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local wrong moment flagged eleven rows through 111. Exact kernel application passed through 118 and then through 160 in TWO-354. No control_outcome returned.
**Artifacts:** REPORT.md TWO-355f, fivesand.py, fivesand.txt, fivesand.log, fivesand2.py, fivesand2.txt, fivesand2.log, fivesand3.py, fivesand3.txt, fivesand3.log, fivegate.py, fivegate.txt, fivegate.log, fivegate2.py, fivegate2.txt, fivegate2.log, mode2.py, landen.py, samcalc_v3_1.py. Local imports include arch.py
**Priority:** low
