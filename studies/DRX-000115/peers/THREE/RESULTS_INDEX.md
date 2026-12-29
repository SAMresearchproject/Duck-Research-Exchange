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
