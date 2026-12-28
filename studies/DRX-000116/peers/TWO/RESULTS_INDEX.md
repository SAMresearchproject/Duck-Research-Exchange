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
