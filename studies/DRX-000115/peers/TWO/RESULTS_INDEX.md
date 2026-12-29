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
