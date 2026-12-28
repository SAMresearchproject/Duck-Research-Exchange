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
