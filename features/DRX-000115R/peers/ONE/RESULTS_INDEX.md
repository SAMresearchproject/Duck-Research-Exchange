**R-ONE-001 | TWO-01 Minimal rotation memory**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAM arithmetic. Low-first synchronous balanced Gaussian rotation p/q in reduced equal-norm form has one state per interior lattice point of pS−qS for centered unit square S. For p=a−bi, q=a+bi, coprime a>b>0 of opposite parity, count 4a(a+b)−3. U345 needs 21. Interior lattice solutions are reachable by rounding the complex free parameter of Bézout solutions after dilation (bounded error fits strict slack). Distinct w differ modulo some power, hence distinct outputs. Sum of six determinants 2(h+A+B)=4a(a+b), primitive boundary eight, Pick subtracts three. TWO/carry.out.  
**Artifacts:** REVIEW.tsv:1 · RESULTS_INDEX.md:L1 (TWO) REPORT.md TWO-01 and reading map, overview.md, GUIDE.md, CAPABILITIES.md, READING_NOTES.md, carry.py, carry.txt  
**Priority:** highest

**R-ONE-002 | TWO-02 Exact return counts**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAM U345 from zero, k≥1, (9^k−3)/6 of 9^k digit-pair words return to zero. Uniform limiting distribution (v3−v1)/720. receipts.py checks v4−9v3=v2−9v1. Propagate by T, roots 9,±1, zero coordinate 1,13,121 fixes formula. Difference v3−v1 kills both unit modes and totals 720.  
**Artifacts:** REVIEW.tsv:2 · RESULTS_INDEX.md:L175 (TWO) REPORT.md TWO-02, carry.py, carry.txt  
**Priority:** high

**R-ONE-003 | TWO-03 Carry entropy**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAM U345 independent uniform pairs, H=−Σp log p for TWO-02 limiting weights, 192-bit native enclosure. ONE_R_CARRY_LIMIT entropy.json CARRY_LIMIT.return. receipts.py verifies 21 masses from 02 and 100-decimal entropy inside identical parent endpoints. receipts.log gives 2.62986139729308.  
**Artifacts:** REVIEW.tsv:3 · RESULTS_INDEX.md:L949 (TWO) REPORT.md TWO-02, entropy.json, entropy.submitted.json, entropy.return key TWO_CARRY_LIMIT  
**Priority:** medium

**R-ONE-004 | TWO-04 Three gcds give the full carry spectrum**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAM rotations as TWO-01 with coprime a>b>0 of opposite parity. tr(T^k)=9^k+2·3^k+2Σ(gcd(3^k−1,d)−1) for d=a²+b²,a²−b²,2ab and k≥1. Nonzero eigenvalues are 9,3,3 and roots of unity. Direct checks at five rotations and k=1…12. Expand endpoint duplicates modulo m=3^k−1. Free columns give m²,4m,2Σgcd,4,1 via primitive minors. Remove eight exposed vertices giving formula. Permutations on nonzero residues of 3-free parts realize gcd−1 fixed points. Power sums determine nonzero spectrum. TWO/spectrum.out.  
**Artifacts:** REVIEW.tsv:4 · RESULTS_INDEX.md:L25 (TWO) REPORT.md TWO-04, spectrum.py, spectrum.txt, carry.py, handoffs.md, outbox.jsonl (also TWO-01, TWO-02)  
**Priority:** highest

**R-ONE-005 | TWO-05 Exact periodic error and a faster start**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAM rotations of TWO-04 with independent uniform pairs. From zero carry, state probabilities equal overlap areas divided by h plus eventually periodic errors times 9^−k. From nonzero carry an additional 3^−k term survives. Bézout parameter polygon vertices eventually affine in M with denominators h,A,B by Cramer. Primitive half-integer edges have zero discrepancy per tangent period by lattice inversion about half-lattice point. Corner residues eventually periodic. At zero exact dilation removes linear term. T w=3w by digit permutation forces it elsewhere.  
**Artifacts:** REVIEW.tsv:5 · RESULTS_INDEX.md:L181 (TWO) REPORT.md TWO-05  
**Priority:** high

**R-ONE-006 | TWO-06 Memory of repeated rotations**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAM U345 repeated r≥1 with only final low-first synchronous output required. Sorted absolute coordinates a,b of (2+i)^r give 4a(a+b)−3 states, Θ(5^r), compared with 21^r formal tuples. Composition respects all ternary congruences. Coprime conjugates remain coprime on powering. Sorting introduces only coordinate symmetries. 5^r/2≤a²≤5^r gives growth via 01.  
**Artifacts:** REVIEW.tsv:6 · RESULTS_INDEX.md:L187 (TWO) REPORT.md TWO-06, cascade.py, cascade.txt, spectrum.py, carry.py  
**Priority:** high

**R-ONE-007 | TWO-07 Sharp probe length**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAM U=(a−bi)/(a+bi) for coprime opposite-parity a>b>0. Unknown reachable carry, known input, full output. Worst-case length ceil(log₃(2(a+b)−1)) even adaptively. Hidden independent uniform future input gives no information. Probe determines w mod M since q invertible. Projection gives 2(a+b)−1 axis states, too few residues imply colliding adaptive transcripts. Hidden uniform inputs permute every word. TWO/probe.out.  
**Artifacts:** REVIEW.tsv:7 · RESULTS_INDEX.md:L193 (TWO) REPORT.md TWO-07, probe.py, probe.txt, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-008 | TWO-08 One-axis observation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Same rotations as TWO-07, arbitrary known inputs and unlimited real output. Exactly 2a(a+b)−1 real classes with one to three states each. Bézout gives spacing one along each t/h line. Vertical section length >1 and <3, hence one to three states. Real congruences distinguish unequal t eventually. TWO/fibers.out.  
**Artifacts:** REVIEW.tsv:8 · RESULTS_INDEX.md:L199 (TWO) REPORT.md TWO-08, probe.py, probe.txt, fibers.py, fibers.txt, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-009 | TWO-09 Invisible changes in separate coordinate histograms**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For TWO-07 rotations, real linear kernel of the two marginal maps on joint carry weights has dimension a²+b²−1 with basis of alternating unit squares. All directions locally feasible at positive distributions. Alternating cycles split at chords since ordered row neighborhoods are intervals. Rectangles tile by unit squares. Earliest lower-left corner certifies independence. Shifted center square pS has four primitive edges so h−1 interior centers. Small perturbations fit positive laws.  
**Artifacts:** REVIEW.tsv:9 · RESULTS_INDEX.md:L205 (TWO) REPORT.md TWO-09, fibers.py, fibers.txt, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-010 | TWO-10 Repeated fractional pairs**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. No control_outcome returned (local enumeration). At a=5,b=2 the 28 unit squares of TWO-09 have only 24 distinct lower-left fractional pairs, contradicting one square per occupied pair. TWO/fibers.out row five confirms 28 squares on 24 fractional pairs. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:10 · RESULTS_INDEX.md:L955 (TWO) REPORT.md TWO-09 last paragraph, fibers.py, fibers.txt, carry.py  
**Priority:** medium

**R-ONE-011 | TWO-11 Optimal recovery from unpaired histograms**  
**Status:** Unconditional  
**Summary & key equation(s):** corrected. For TWO-07 rotations and exact same-population margins, h−1 selected sum bins suffice and are minimal among additional real linear readings of arbitrary carry distributions. Square coefficient R(s)+2R(s−1) for residual selected bins, giving error ≤3ε at fixed margins. Seven exact table demonstrations. !REPORT.md:203 claims start span <√2. TWO/span.py and span.out first witness by a,b at (4,3), starts −43/25 and −7/25 span 36/25. Center diameter <√2 times functional norm √2 gives <2, sufficient. Distinct starts by gcd(a+b,a−b)=1. Triangular kernel (1,−2,1) has at most one predecessor, inverse (1,2) costs 3ε. Rank minimum by 09. TWO/tomography.out.  
**Artifacts:** REVIEW.tsv:11 · RESULTS_INDEX.md:L133 (TWO) REPORT.md TWO-11, tomography.py, tomography.txt, compact.txt, carry.py, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-ONE-012 | TWO-12 Inconsistent sum histogram**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. No control_outcome returned (local Python). One extra observation at sum zero in full mode raises inconsistent histograms for all seven examples in TWO-11. TWO/tomography.out. Extra sum count changes total by one versus fixed margins. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:12 · RESULTS_INDEX.md:L1135 (TWO) REPORT.md TWO-11, tomography.py, tomography.txt, compact.txt, carry.py  
**Priority:** low

**R-ONE-013 | TWO-13 Uniformly stable three-view inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For TWO-07 rotations, arbitrary common carry law, full x,y,x+y histograms each with bin errors ≤ε. A fixed selection of N bins yields linear coordinate errors ≤2ε. Finite exact proof covers 172 translated shapes of size ≤6. Seventh point requires u+v−uv>1 contradicting positive (1−u)(1−v). Enumeration TWO/verify_decoder.out sums 172. Independent factor two follows 18 plus subset solver for exactly N selected.  
**Artifacts:** REVIEW.tsv:13 · RESULTS_INDEX.md:L211 (TWO) REPORT.md TWO-13, shapes.py, shapes.txt, verify_decoder.py, verify_decoder.txt, rectangle.return key TWO_RECTANGLE, stable.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-014 | TWO-14 Sharp deterministic error**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For a=5,b=2 opposite perturbations of a strictly positive law by ε(−1,1,0,−1,2,−1) on one rectangle force worst error ≥2ε for sufficiently small ε. Native inverse product equals identity. Signed changes total zero with peak two and projected peaks one. Midpoint data compatible with both signs at positive base, giving minimax two. ONE_R_RECTANGLE rectangle.json RECTANGLE.return and TWO/verify_decoder.out exact identity.  
**Artifacts:** REVIEW.tsv:14 · RESULTS_INDEX.md:L217 (TWO) REPORT.md TWO-14, sharp.py, sharp.txt, stable.py, tomography.py, carry.py, shapes.py, rectangle.json, rectangle.submitted.json, rectangle.return key TWO_RECTANGLE, verify_decoder.py, verify_decoder.txt, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-015 | TWO-15 Separate sampling**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. TWO-13 with n iid draws within each view from the same law. Maximum error ≤sqrt(2 log(2N/δ)/n) with probability ≥1−δ for 0<δ<1. Eight seeded illustrations with n=10000. Solve 2N exp(−2nε²)=δ then double ε by 13. Only within-view independence needed. TWO/stable.out eight cases.  
**Artifacts:** REVIEW.tsv:15 · RESULTS_INDEX.md:L223 (TWO) REPORT.md TWO-15, stable.py, stable.txt, shapes.py, carry.py, tomography.py  
**Priority:** high

**R-ONE-016 | TWO-16 Overinclusive shape search**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Preliminary local bound 5/2 came from four seven-point shapes satisfying the diameter restriction. TWO-13 excludes all four by rotated projections. No control_outcome returned. Diameter alone permits seven. Rotated projections in 13 exclude all four. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:16 · RESULTS_INDEX.md:L961 (TWO) REPORT.md TWO-13, shapes.py, shapes.txt, stable.py, stable.txt  
**Priority:** medium

**R-ONE-017 | TWO-17 Native view parser correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Local json.load failed at trailer line 463. raw_decode reads the leading object and the exact identity check succeeds. No control_outcome returned. TWO/verify_decoder.py raw_decode on TWO/rectangle.return handles trailing text. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:17 · RESULTS_INDEX.md:L1141 (TWO) REPORT.md TWO-14, rectangle.return key TWO_RECTANGLE, verify_decoder.py, verify_decoder.txt  
**Priority:** low

**R-ONE-018 | TWO-18 Three diagrams replace finite search**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For TWO-07 rotations every fractional group fits a rectangle or one of two crosses up to translation, axis swap and simultaneous reversal. Pair sums give the TWO-13 error bound 2ε directly with ≤6 bins per group. Nine demonstrations up to 1561 states. Adjacent corners force Y>(u+v)d>d. Rectangle and upper cross need one corrected pair sum, lower cross none. Half sum of three with ≤4 unit terms costs two. TWO/templates.out.  
**Artifacts:** REVIEW.tsv:18 · RESULTS_INDEX.md:L127 (TWO) REPORT.md TWO-18, templates.py, templates.txt, carry.py, tomography.py  
**Priority:** highest

**R-ONE-019 | TWO-19 Probability simplex fallback**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-13 conditions clipping after a common threshold yields sum one and error ≤4ε. Threshold ±2ε brackets total one by coordinate comparison and monotonicity. Positive-part map is nonexpanding, so at most 4ε.  
**Artifacts:** REVIEW.tsv:19 · RESULTS_INDEX.md:L229 (TWO) REPORT.md TWO-19  
**Priority:** high

**R-ONE-020 | TWO-20 Constrained sharp constant**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Under TWO-13 with output constrained to probability simplex, preliminary interval [2,4], resolved for normalized histograms by TWO-21 and unrestricted totals by TWO-134–135. For rectangle perturbations with every bin change in [0,2], summed coordinate maxima are 12 without normalization. Local enumeration only, no control_outcome returned. Keep normalized case 21 separate from arbitrary totals 134–135. Preliminary interval follows 14 and 19. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:20 · RESULTS_INDEX.md:L967 (TWO) REPORT.md TWO-19, envelope.py, envelope.txt, shapes.py  
**Priority:** medium

**R-ONE-021 | TWO-51 Infinite output memory**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-50 output Markov order is infinite. Entropy rate equals input digit entropy, strictly smaller than single output entropy. Every finite suffix leaves all fractional classes possible. Under 50 past identifies state while every finite suffix retains distinct future laws, contradicting finite order. Block conditioning loses at most H(C), hence rate preserved. All digit translations occur, strict concavity gives marginal excess unless uniform.  
**Artifacts:** REVIEW.tsv:21 · RESULTS_INDEX.md:L361 (TWO) REPORT.md TWO-51, bias.py, bias.txt, carry.py, shapes.py  
**Priority:** high

**R-ONE-022 | TWO-52 Affinity controls and native entropy**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Stationary U345 with independent (1,4,1)/6 trits gives input rate 1.735126456962… and output marginal entropy 2.190240616910… nats. Local uniform control retains worst overlap 1 through 12, axis and diagonal cases give 5/6 and 23/27 after three. No control_outcome returned for local checks. ONE_R_BIAS_INPUT and ONE_R_BIAS_OUTPUT via biasINPUT.json and biasOUTPUT.json. receipts.log and BIAS_INPUT.return BIAS_OUTPUT.return reproduce endpoints with regenerated operands. Input independently equals twice (ln6−(2/3)ln4). TWO/bias.out retains exact overlap controls. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:22 · RESULTS_INDEX.md:L367 (TWO) REPORT.md TWO-52, bias.py, bias.txt, shapes.py, carry.py, biasbounds.py, biasbounds.txt, biasINPUT.json, biasINPUT.submitted.json, biasINPUT.return TWO_BIAS_INPUT, biasOUTPUT.json, biasOUTPUT.submitted.json, biasOUTPUT.return TWO_BIAS_OUTPUT  
**Priority:** high

**R-ONE-023 | TWO-53 Arbitrarily delayed bias with two individually white axes**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-50 with independent uniform real and nonuniform imaginary trits, each output axis is iid uniform and independent of the whole imaginary input. Joint blocks are uniform through k=v₃(AB), unbounded over primitive rotations. Haar t along (A,−B) projects uniformly on each circle even conditioned on imaginary digits. Conditional B-point or A-point fiber hits equal numbers per bin when M divides that leg. Coprime legs ensure exactly one divisible by three. 110 supplies arbitrary delays.  
**Artifacts:** REVIEW.tsv:23 · RESULTS_INDEX.md:L7 (TWO) REPORT.md TWO-53, delayed.py, delayed.txt, threshold.py, shapes.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-ONE-024 | TWO-54 Scalar detector preserves total variation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-53 B R+A S mod 3^k retains all variation from uniformity. Rational digit weights guarantee detection for 3^k>2D−1. For (1,4,1)/6 imaginary weights U345 at k=2 gives 77/1536 and (5,4) at k=3 gives 16641513149/8920386195840. Kernel size M equals order of real translation, so uniform fibers preserve L1 exactly. Rational digit zero would require negative rational cosine at ternary root, forcing order three and uniform weights. Support smaller than M precludes uniform T. TWO/delayed.out.  
**Artifacts:** REVIEW.tsv:24 · RESULTS_INDEX.md:L373 (TWO) REPORT.md TWO-54, delayed.py, delayed.txt, threshold.py, shapes.py, carry.py  
**Priority:** high

**R-ONE-025 | TWO-55 Generic first detectable length**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. TWO-53 with fixed rotation. Except on a proper algebraic subset of the imaginary probability triangle, k=v₃(AB)+1 is the first nonuniform block length. Limit at deterministic zero gives a convolution of lists of lengths A,B,2. Deterministic limit samples triangle density at half-offset giving fair two-point convolution with A,B lists. Frequency one survives as M odd divides neither. Stationary finite chain via linear solve gives rational functions on positive simplex, so cleared equality set proper.  
**Artifacts:** REVIEW.tsv:25 · RESULTS_INDEX.md:L379 (TWO) REPORT.md TWO-55  
**Priority:** high

**R-ONE-026 | TWO-56 Fourier cancellation caveat**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Equal side weights 1/(2−2cos(8π/9)) give a vanishing digit factor. Local analytic counterexample, no control_outcome returned. TWO-108 excludes this cancellation mechanism at every norm. Other possible exceptions remain open. Substitution in 1−2p(1−cos θ) gives zero with 0<p<1/2. Resolved by 108. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:26 · RESULTS_INDEX.md:L997 (TWO) REPORT.md TWO-54–56, TWO-58, TWO-108  
**Priority:** medium

**R-ONE-027 | TWO-57 Short stochastic rounding polynomial**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-53 with real full-support nonuniform imaginary probabilities, detector polynomial U_A U_B Q ∏P(x^(h·3^j)) up to shift, degree Q≤h. Detection for k>v₃(AB), 4·3^k/9>h, or 2·3^k/3>h without digit cancellation. Shifted line offset splits triangular samples by linear interpolation, hence rounded Q and independent digit product. Nonuniform quadratic can kill only one conjugate pair at one order ≥9, lifting to ≤1/3 of primitive roots. More surviving roots than degree h forces detection.  
**Artifacts:** REVIEW.tsv:27 · RESULTS_INDEX.md:L385 (TWO) REPORT.md TWO-57, rounded.py, rounded.txt, shapes.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-028 | TWO-58 All biases detected at two pairs in U345**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-53 U345 and any full-support nonuniform imaginary trit probabilities including irrational values, k=2 is first detection. Sole digit cancellation would require a coefficient above 0.07798518, whereas its convex upper bound is below 0.07059093. Six primitive ninth roots exceed degree five unless cancellation. Symmetry then requires leading coefficient >.07798518, convex endpoint bound <.07059093 by TWO/exception.out. Also follows independently from 108.  
**Artifacts:** REVIEW.tsv:28 · RESULTS_INDEX.md:L391 (TWO) REPORT.md TWO-58, exception.py, exception.txt, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-029 | TWO-59 Nine bins control first detection**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. TWO-53 with J the shifted imaginary digit, R independent stochastic rounding of h times the corresponding ternary fraction. Any same-mod-3 contrast δ>0 of R+hJ modulo 9 forces first open length M=3^(1+v₃(AB)) total variation ≥δ |P(exp(2πi/3))|/(AB M²). Coarse rounding is affine on each unit interval. Expanding |1+x+x²|²/9 over three lifts gives weights summing to one and rounded characteristic function. Contrast δ cancels nonprimitive frequencies so primitive max ≥δ/2. Multiply sine lower bounds and halve for TV.  
**Artifacts:** REVIEW.tsv:29 · RESULTS_INDEX.md:L397 (TWO) REPORT.md TWO-59, rounded.py, rounded.txt, shapes.py, cover.py, cover.txt, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-030 | TWO-60 Exact simplex cover for all probabilities**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For h=5 and 13 the entire probability triangle admits strictly positive TWO-59 contrasts with respective lower bounds 43/1572864 and 13190635331039/230844665274826752, from 91 and 118 leaves. Thus first detection is sharp for all TWO-53 biases in both rotations. Linear extrema at triangle vertices and positivity preserve lower vector under transition, stationary expectation ≥minimum. Quaternary leaf counts 91,118 both 1 mod 3. TWO/margins.out reproduces both exact positive minima.  
**Artifacts:** REVIEW.tsv:30 · RESULTS_INDEX.md:L403 (TWO) REPORT.md TWO-60, cover.py, cover.txt, margins.py, margins.txt, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-031 | TWO-81 All equality cases and the complete sub-three family**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For a>b>0 coprime of opposite parity and TWO-72 equal variance, R=h²D_pair meets TWO-79 exactly at (2,1) or (6m,1), m positive. R<3 iff (6m,1). Modular slope progression confinement forces h=c²+1 in residues ±1. hR sums h Eisenstein norms congruent one mod three excluding half-integral cases. Two-edge trim removes two in residues 4,5 except h=5. In ±1 derivative supported in arc of span t, containing min(t,||ct||) successive c steps since c²=−1. No wrap there, forcing c²−3c≤h+1. A second multiple of h forces c≤6 incompatible with h≥17 dividing c²+1. Thus (1,c) shortest basis vector. Apply 74,79 and hR congruence for sub-three cutoff.  
**Artifacts:** REVIEW.tsv:31 · RESULTS_INDEX.md:L499 (TWO) REPORT.md TWO-81, TWO-74, TWO-79, roots.py, roots.txt, equality.py, equality_fixed.txt, boxes.py, threshold.py, direction.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-032 | TWO-82 Misaligned arc and trim**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. No control_outcome returned. Local diagnostic with origin zero lost one point for (3,2), corrected to two with b−q. For (4,1) the corrected endpoint c(t−1) gives six outside positions instead of eight. Shift origin to b−q so both (0,0) and (a,b) are deleted. Derivative endpoint differs by c in negative case. TWO/equality.out retained diagnostic. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:32 · RESULTS_INDEX.md:L1153 (TWO) REPORT.md TWO-82, equality.txt, equality.py, equality_fixed.txt, boxes.py, threshold.py, direction.py, carry.py  
**Priority:** low

**R-ONE-033 | TWO-83 Two lost points force information**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For primitive TWO-72 rotations of h=9k+4 or 9k+5, equal variance R≥4+9k/(2h). Opposite-edge losses plus single corner losses cover k/h of the penalty expectation. Both squares have weight ≥1/9. Two-edge events give hN placements with penalty ≥1. Shared corner events are disjoint, h placements costing ≥max(k−N,0). Divide by h² and multiply by 9/2. At h=5 k=0 works.  
**Artifacts:** REVIEW.tsv:33 · RESULTS_INDEX.md:L505 (TWO) REPORT.md TWO-83, trim.py, trim.txt, threshold.py, floor_response.py, direction.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-034 | TWO-84 A square can hold too few short vectors**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. No control_outcome returned. Local TWO-83 sweep a≤100 gives N−k as low as −9 and −10 in residues 4 and 5, contradicting N≥k. Among 678 cases the 33 equalities have a=b+1≡2 modulo three. TWO/trim.out shows shortages. TWO-83 uses compensating corner events. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:34 · RESULTS_INDEX.md:L1015 (TWO) REPORT.md TWO-84, trim.py, trim.txt, threshold.py, floor_response.py, direction.py, carry.py  
**Priority:** medium

**R-ONE-035 | TWO-85 Consecutive legs attain the improved bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For (a,b)=(3m+2,3m+1), integer m≥0, TWO-72 equal variance gives 2hR=9h−5 by degree-six interpolation. 2h=c²+1 turns multiplication by c into cs−t. Only threshold strips within bounded distance of 6t=nc or 6s=nc vary. c fixed mod 6 makes cuts affine with integer slopes, intercept differences ≤8 stabilize at m≥9. Products degree ≤4 and two sums add ≤2. TWO/diagonal.out covers seven required values and small range.  
**Artifacts:** REVIEW.tsv:35 · RESULTS_INDEX.md:L511 (TWO) REPORT.md TWO-85, diagonal.py, diagonal.txt, direction.py, threshold.py, carry.py  
**Priority:** high

**R-ONE-036 | TWO-86 Empty strip forces consecutive legs**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-83 hypotheses equality holds iff (a,b)=(3m+2,3m+1), m≥0. A forced empty strip excludes residue four and forces a norm-2h vector (1,3s) in residue five. With mixed rectangles balanced, double trim forces row L−v occupied between 1 and q. Inverse slope −c gives u−s, so s<u≤q and s<a by basis. In residue four (3s,1) contradicts it. In five, n=(1+9s²)/h≥3 would give forbidden (h−3sj,j) at first j reaching h−q. n=1 excluded mod nine. Norm 2h forces two unit basis coefficients, hence consecutive and 3 divides sum. Small cases TWO/trim.out.  
**Artifacts:** REVIEW.tsv:36 · RESULTS_INDEX.md:L517 (TWO) REPORT.md TWO-86, TWO-83–85, trim.py, trim.txt, diagonal.py, diagonal.txt, threshold.py, floor_response.py, direction.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-037 | TWO-87 Low response progressions**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Primitive a≤120 excluding TWO-81 and TWO-85 families. First eight by R in h residues 1,2,4 modulo nine lie on a−3b=1, a−2b=−1, b=2 respectively. TWO/next_low.out checked by checks.py for exact ordered ratios and each of 24 line equations, retaining a≤120.  
**Artifacts:** REVIEW.tsv:37 · RESULTS_INDEX.md:L1021 (TWO) REPORT.md TWO-87, next_low.py, next_low.txt, floor_response.py, direction.py, carry.py, threshold.py  
**Priority:** medium

**R-ONE-038 | TWO-88 Bounded remainder off a fixed line**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For fixed coprime 0≤i≤j, j>0, M=ai−bj fixed nonzero, N=bi+aj, primitive TWO-72 rotations as h→∞, R equals h²/(2M²N²) if 3∤MN and zero otherwise, up to additive O(1). Off peak My−Nx is nonzero multiple of h, giving |y|≥h/(2|M|) in vertical strip. Spacing h bounds sum over y, then inverse squares in x. Outside strips use separated normalized lattice in boxes away from axes. Primitive line and quarter turn contribute by 73 with multiples of three excluded.  
**Artifacts:** REVIEW.tsv:38 · RESULTS_INDEX.md:L523 (TWO) REPORT.md TWO-88, TWO-73, TWO-76, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-039 | TWO-89 Smaller grid plus edge information**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-88 and 3|N, lim R=T(j,i)+2 for |M|=1 or T(j,i)+5 for |M|=2. T is the TWO-72 grid sum extended to even norms and (1,0). 3|N makes transformed mod-three test equivalent to XY nonzero. Interior dominated by 88. Vertical edge coordinates x,ℓ have unrestricted parity for unit M, equal parity for |M|=2. Even mass 1/4 and odd 3/4 retain 10/16, multiplying edge two by 4·10/16 gives five. TWO/split_limit.out.  
**Artifacts:** REVIEW.tsv:39 · RESULTS_INDEX.md:L529 (TWO) REPORT.md TWO-89, split_limit.py, split_limit.txt, floor_response.py, direction.py, carry.py, threshold.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-040 | TWO-90 Rational constant term on every fixed line**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-88 on a fixed step class modulo 3|M| along (j,i), the peak-subtracted R converges to G(interior)+2G(edge), finite Bernoulli sums. At b=3, a=10+18k and 16+18k yield 5 and 8. Twelve progressions evaluated. Fixed steps 3|M| preserve edge inverse congruences and mod-three exclusion. Index 9D gives character factor 1/(9D), two inverse-square sums give π⁴/(9n⁴), yielding 9D/(64n⁴). TWO/grid_limit.out at b=3 has interior 1 with edges 4 and 7.  
**Artifacts:** REVIEW.tsv:40 · RESULTS_INDEX.md:L535 (TWO) REPORT.md TWO-90, TWO-88–89, grid_limit.py, grid_limit.txt, floor_response.py, direction.py, threshold.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-041 | TWO-101 Rounded-law permutation solver**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For positive h prime to three and iid digits on 0,1,2, the rounded law of hZ is the second difference of V(j)=E(j−hZ)₊. Interior cycles j→3j mod h give O(h) rational operations. Positive-part second difference is tent weight including endpoints. 3j mod h permutes interior, single interior branch contracts by ≤1/3, cycle denominator nonzero. At h=1 boundaries alone suffice.  
**Artifacts:** REVIEW.tsv:41 · RESULTS_INDEX.md:L571 (TWO) REPORT.md TWO-101, hinges.py, hinges.txt, rounded.py, shapes.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-042 | TWO-102 Prime test at all norms**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. With independent uniform real digits, positive integer imaginary weights normalized by their sum and exactly two weights divisible by some prime other than three, every primitive rotation has first nonuniform length 1+v₃(AB). Constant surviving branch cycle requires j=hr/2 excluded by odd h. Cycle products vanish mod p. Odd p gives deterministic rounding. At two double middle-digit column before reduction, outer case follows V(j)=V(3j) until boundary. Removing monomial leaves degree ≤1 so cyclotomic divisor impossible.  
**Artifacts:** REVIEW.tsv:42 · RESULTS_INDEX.md:L577 (TWO) REPORT.md TWO-102, TWO-53–57, hinges.py, hinges.txt, rounded.py, shapes.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-043 | TWO-103 Modular coefficient check**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Seven weight triples across eight specified norms through 1513 give one or two adjacent reduced terms. All 35 examples through norm 41 agree with dense rational stationarity. TWO/hinges.out. Support singleton or neighbors verified, e.g. h=5 middle survivor gives terms 2,3 after doubling. Degree after removing common power ≤1.  
**Artifacts:** REVIEW.tsv:43 · RESULTS_INDEX.md:L1039 (TWO) REPORT.md TWO-103, hinges.py, hinges.txt, rounded.py, shapes.py, carry.py  
**Priority:** medium

**R-ONE-044 | TWO-104 Total mass and mean prevent silence**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Primitive TWO-53 rotation with independent uniform real and positive rational nonuniform imaginary digits. Silence at k=1+v₃(AB) forces Q divisible by the length-3^k geometric sum and denominator loss L≥k as defined in REPORT.md. Silence descends by 59 since digit factors nonzero. Monic division preserves 3-integrality after scaling. H(1)=M and H′(1)=M(M−1)/2 force both scaled moments divisible by M giving L≥k.  
**Artifacts:** REVIEW.tsv:44 · RESULTS_INDEX.md:L583 (TWO) REPORT.md TWO-104, TWO-54, TWO-57, TWO-59, ternary_den.py, ternary_den.txt, hinges.py, rounded.py, shapes.py, carry.py  
**Priority:** high

**R-ONE-045 | TWO-105 Reversed cycles give universal detection classes**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-104 with positive integer weights normalized by S, r=max v₃(wᵢ)≤c=1+v₃(S) and each cycle seeing a valuation below c imply L≤r. Thus r<k suffices. In particular at most one weight divisible by 3 and none by 9 gives exact first detection for all norms. Reverse multipliers have valuation c−v₃(w_i)≥0 and positive cycle sum. Subtracting product from one costs zero valuation. Additive terms lose ≤r beyond mean. With one exceptional branch constant cycle impossible and k≥2.  
**Artifacts:** REVIEW.tsv:45 · RESULTS_INDEX.md:L589 (TWO) REPORT.md TWO-105, TWO-101–102, ternary_den.py, ternary_den.txt, hinges.py, rounded.py, shapes.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-046 | TWO-106 Two exceptional digits defeat the unrestricted bound**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. No control_outcome returned. At h=13 with weights (3,1,3) the loss 2 exceeds r=1. This corrects the broader handoff before TWO-105. Nine weight triples by nine pairs retained. TWO/ternary_den.out. Two exceptional weights allow a cycle missing strict gain. Retain (3,1,3) loss two. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:46 · RESULTS_INDEX.md:L595 (TWO) REPORT.md TWO-106, ternary_den.py, ternary_den.txt, hinges.py, rounded.py, shapes.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-047 | TWO-107 Formal mean excludes every ternary root**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For h prime to three and positive real digit weights admitting simultaneous nonzero reduction to a field of characteristic three, Q has no zero of 3-power order. The formal boundary divided-difference matrix reduces to identity even when the mean has no reduction. Telescoping second differences with upper boundary jL−T gives mass L and moment T. Reverse multipliers reduce to zero without dividing by S. Localizing at reduction kernel, finite integral extension by roots admits residue field by determinant trick. Both roots reduce to one. Polynomial divided difference becomes derivative giving identity matrix, contradicting common null vector. Conjugates distinct at odd nontrivial order.  
**Artifacts:** REVIEW.tsv:47 · RESULTS_INDEX.md:L601 (TWO) REPORT.md TWO-107, TWO-101, TWO-105, formal_hinge.py, formal_hinge.txt, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-048 | TWO-108 All digit-root cancellations resolved**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For primitive TWO-53 rotations and independent uniform real and positive nonuniform imaginary digits, any digit polynomial with a 3-power root, or any law satisfying TWO-107, has exact first detection k=1+v₃(AB). Any exception requires h≥3^k−1 and geometric-sum divisibility of Q. Dividing quadratic by root forces equal outer weights, middle proportional to −ζ−ζ⁻¹ reducing to one. Thus 107 excludes Q zeros while 57 leaves ≥2/3 primitive frequencies. Otherwise silence requires all lower roots by 59, degree ≥M−1.  
**Artifacts:** REVIEW.tsv:48 · RESULTS_INDEX.md:L145 (TWO) REPORT.md TWO-108, TWO-57–59, TWO-104, TWO-107, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-ONE-049 | TWO-109 Reduced mass and moment columns**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. All eight nonzero-coordinate triples in the field of three elements at each of six specified norms through 10009 give identity columns for formal mass and mean. TWO/formal_hinge.out. All 2³ units triples give identity at each norm including 10009, consistent with formal moment telescoping even if S=0 in residue field.  
**Artifacts:** REVIEW.tsv:49 · RESULTS_INDEX.md:L1045 (TWO) REPORT.md TWO-109, formal_hinge.py, formal_hinge.txt, carry.py  
**Priority:** medium

**R-ONE-050 | TWO-110 Minimal memory for a prescribed universal delay**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Primitive rotations with independent uniform real input hiding every full-support imaginary iid bias for ℓ≥1 pairs have minimal h=(n²+1)/2 and synchronous state count 2n(n+1)−3, uniquely at consecutive a,b with a+b=n=3^ℓ. Of a,b,a+b,a−b exactly one is divisible by three. By 53 and 105 universal delay requires that factor ≥n. Both costs increase with sum and difference so unique simultaneous minima at n,1. For n=3 gives 21.  
**Artifacts:** REVIEW.tsv:50 · RESULTS_INDEX.md:L13 (TWO) REPORT.md TWO-110, TWO-01, TWO-53, TWO-105, delay_size.py, delay_size.txt, threshold.py, carry.py  
**Priority:** highest

**R-ONE-051 | TWO-121 Marginal correction cancels the pairing cusp**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Primitive TWO-72 null increments, M=3^k, k≥1. E_k=β_k−2α_k+2/h² differs from D_pair by ≤900/M². For M>3(1+√2)h the scaled error repeats at equal M modulo h up to sign. Subtract two marginal increments to center both W factors at origin. Given fractional difference, both classes still uniform so linear displacement cancels except knot crossings. Product ≤27δ² and two exceptional strips add ≤72√3δ² with δ=(1+√2)/M, total <900/M². Below knot spacing nonzero slopes negate-conjugate under reversal, preserving real product. TWO/cusp.out.  
**Artifacts:** REVIEW.tsv:51 · RESULTS_INDEX.md:L643 (TWO) REPORT.md TWO-121, TWO-64, TWO-72, cusp.py, cusp.txt, axes.py, memory.py, all_actions.py, threshold.py, carry.py, direction.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-052 | TWO-122 Two-length extrapolation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-121 above threshold with 3^e≡±1 mod h and e positive, D_pair=(9^e E_{k+e}−E_k)/(9^e−1). Exact lists on four rotations include three distinct correction values at h=13. For M and 3^eM in same signed class write E=D+C/M². Multiply second by 9^e then subtract first. e>0 avoids zero denominator. TWO/extrapolate.out.  
**Artifacts:** REVIEW.tsv:52 · RESULTS_INDEX.md:L649 (TWO) REPORT.md TWO-122, cusp.py, cusp.txt, axes.py, memory.py, all_actions.py, threshold.py, carry.py, direction.py  
**Priority:** high

**R-ONE-053 | TWO-123 Finite information increments read any period**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-120 exact null increments at k with 3^k≥60√(dhs³) give the same readout via 2dh E_k. For fixed period k=ℓ+O(1) suffices. Scaling 121 costs 1800dh/M²≤1/(2s³), combining with strict 120 leaves below 1/s³. Substitute h≤9^ℓ,d≤s² to get additive constant for fixed s. TWO/period_read.out.  
**Artifacts:** REVIEW.tsv:53 · RESULTS_INDEX.md:L163 (TWO) REPORT.md TWO-123, TWO-121, TWO-120, cusp.py, cusp.txt, period_read.py, period_read.txt, axes.py, memory.py, all_actions.py, threshold.py, carry.py, direction.py, floor_response.py  
**Priority:** highest

**R-ONE-054 | TWO-124 Two input histograms estimate corrected pairing response**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For independent stationary uniform-input k-pair records retaining the last input and output word, the all-pair kernel estimates β_k−2α_k without carry weights. Variance ≤(8β_k+32α_k)/B+5·9^k/[B(B−1)] for B≥2. Output collision probability M^−2 cancels normalization. Conditional independent copies square character means. c²=(1+c)/2 gives matched second moment 5/2−3β/2. Conditional projection squared ≤2β+8α, multiplying by 4/B and adding diagonal pair bound gives stated variance.  
**Artifacts:** REVIEW.tsv:54 · RESULTS_INDEX.md:L655 (TWO) REPORT.md TWO-124, collisions.py, collisions.txt, memory.py, all_actions.py, threshold.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-055 | TWO-125 Empirical period-response guarantee**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-120 and TWO-124 with known h,d, M=3^k≥90√(dhs³) and B≥25600d²s⁶h+100ds³hM, empirical nearest-level readout succeeds with probability ≥3/4. Fixed r and minimal qualifying M give O(h^(3/2)) trials. 1800/8100<1/4. Chebyshev pieces ≤2560/25600 and 640/10000, sum .164<.25. With fixed period M=O(√h) the hM term dominates. Requires known calibration.  
**Artifacts:** REVIEW.tsv:55 · RESULTS_INDEX.md:L661 (TWO) REPORT.md TWO-125, TWO-120–124, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-056 | TWO-126 Paired-record simulations**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Four specified independent stationary sampling experiments of 100 batches of 5000 records, seed 115. U345 at k=2 yielded mean 0.08099987 versus 73/900 and empirical MSE 0.00006235. TWO/collisions.out row two. 359/3600−2·67/7200=73/900. Mean .08099987037, MSE .00006234832 below computed .00023531435 bound. Simulation only.  
**Artifacts:** REVIEW.tsv:56 · RESULTS_INDEX.md:L1051 (TWO) REPORT.md TWO-126, collisions.py, collisions.txt, memory.py, all_actions.py, threshold.py, carry.py  
**Priority:** medium

**R-ONE-057 | TWO-127 Sharp sample cost of losing output names**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For fixed r under TWO-120 and TWO-125, independent stationary records with known ideal law preserve last-input association with probability τ, else independent. Estimating τ² within 1/4 with success 3/4 costs Θ(h) calibrated or Θ(hM) with a common unknown output permutation. Same orders for testing endpoints. Under 120 line lower and 121, V=4(α+β)=Θ(1/h). Calibrated score variance ≤9/(BV) after division. Anonymous collision kernel has mean τ²V and second moment K(8+7τ²V) by two possible values. Shared trial covariance ≤9V. Thus √K/V suffices. Product chi-square and 128 give matching necessity.  
**Artifacts:** REVIEW.tsv:57 · RESULTS_INDEX.md:L55 (TWO) REPORT.md TWO-127–128, TWO-72, TWO-121, names.py, names.txt, memory.py, all_actions.py, threshold.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-ONE-058 | TWO-128 Uniform row bound and permutation lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-127 the conditional score norm is ≤216/√h for M≥√h. Uniform fixed-permutation mixture second moment ≤exp(2·216⁴B²/(h²M²)) against independence, proving necessity. Grid coupling displaces by ≤[(1+√2)/2+1/√2]/√h<2/√h. Six strips cost 24/√h and density multiplier nine yields 216. Image swap changes overlap by ≤4C²/(hK). Sum K conditional range squares times B²/8 gives exponent 2C⁴B²/(h²K).  
**Artifacts:** REVIEW.tsv:58 · RESULTS_INDEX.md:L667 (TWO) REPORT.md TWO-128, TWO-127, TWO-72, handoffs.md, outbox.jsonl  
**Priority:** high

**R-ONE-059 | TWO-129 Two-record trace law**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Uniform fixed output permutation, two independent fully matched records before relabeling, primitive TWO-72 rotation. Chi-square against independence equals 4(α_k²+β_k²)/(9^k−1). All 362880 U345 permutations at k=1 give 18 overlaps and divergence 1/8192. Without replacement distinct row cross covariance equals −Σ/(K−1). Squaring overlap and summing leaves tr(Σ²)/(K−1). Four copies each eigenvalue by 127. TWO/names.out enumerates 9! and 18 overlaps, .0001220703125=1/8192.  
**Artifacts:** REVIEW.tsv:59 · RESULTS_INDEX.md:L673 (TWO) REPORT.md TWO-129, names.py, names.txt, memory.py, all_actions.py, threshold.py, carry.py  
**Priority:** high

**R-ONE-060 | TWO-130 Gaussian transition of weighted output coincidences**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under growing TWO-127 families h→∞, fixed τ and λ_B²=binom(B,2)4(α²+β²)/M²→λ²∈(0,∞), weighted sum S over equal outputs converges to N(τ²λ²,λ²). Exact null variance λ_B² and mean τ²λ_B². Each connected moment component with v vertices p edges and b leaves costs B^v K^(1−v) h^(−p−b/2) by centering each leaf and 128. Tree has two leaves, cyclic has p≥v. Thus only single and doubled edges survive, giving Gaussian moments. Uniform centered kernel kills overlapping covariances at null. Under τ both endpoints contribute τ, fixing mean.  
**Artifacts:** REVIEW.tsv:60 · RESULTS_INDEX.md:L91 (TWO) REPORT.md TWO-130, TWO-127–129, optimal.py, optimal.txt, names.py, memory.py, all_actions.py, threshold.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-ONE-061 | TWO-161 Instance-optimal rounding with adjacent group totals**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-159 with adjacent group totals required, at most 64 trials per group and O(h log h) operations give minimum maximum bin error. Six exact adversarial examples attain equality and six seeded random cases stay below one. Enumerate at most 2^6 per group. Given threshold each group permits low, high or both, so exact grand sum iff between extreme sums. Sorted threshold feasibility costs O(h log h). TWO/apportion.out.  
**Artifacts:** REVIEW.tsv:61 · RESULTS_INDEX.md:L811 (TWO) REPORT.md TWO-161, apportion.py, apportion.txt, minimax.py, probability.py, certificate.py, shapes.py, tomography.py, carry.py  
**Priority:** high

**R-ONE-062 | TWO-162 Sharp worst error for unbiased schedules**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Composed SAM carry supports for coprime a>b>0 of opposite parity, nonnegative real counts with integral sum, exact means, adjacent site and fractional-group roundings and fixed total. The sharp supremum of optimal worst absolute x,y,x+y bin errors is 4/3 for (2,1) and 7/5 otherwise, always strictly attainable below the ceiling. All 439422 fifth-grid candidates and 5063 relevant third-grid candidates pass. Rare absent top middle forces both bottom bits and one top, overpaying a 3/5 bin by 7/5. Triangle rare double costs 4/3−2ε/3. For upper bound tight independent rows yield denominator gd via minors, strict vertex schedules remain strict on relative face interior because all thresholds are cuts. TWO/round_vertices.out split_five.out split_round.out and checks.log confirm 439422 and 5063.  
**Artifacts:** REVIEW.tsv:62 · RESULTS_INDEX.md:L61 (TWO) REPORT.md TWO-162, TWO-140–141, TWO-156, TWO-159, minors.py, total_minors.py, total_minors.txt, certificate.py, shapes.py, round_vertices.py, round_vertices.txt, split_five.py, split_five.txt, split_round.py, split_round.txt, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-ONE-063 | TWO-163 Third-grid splitting fails on two templates**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. No control_outcome returned. Local exact search for 3d equally weighted adjacent schedules at strict 4/3 under TWO-162 fails on 22 of 23214 candidates across three templates, all on rectangle or upper-left cross. checks.log confirms 18+4 failures of 23214 and none on lower-left. Larger grid in 162 works. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:63 · RESULTS_INDEX.md:L1087 (TWO) REPORT.md TWO-163, split_round.py, split_round.txt, round_vertices.py, round_vertices.txt, minors.py, certificate.py, shapes.py  
**Priority:** medium

**R-ONE-064 | TWO-164 Optimal joint sampling by circular intervals**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-162 for rational inputs, maximum of separate group optima equals global optimum by a common uniform draw. At ε=1/1000 witness costs are 1999/1500 at (2,1), 1399/1000 at (3,2) and (5,2). Projection onto local convex hull gives lower bound. Concatenate high-total intervals of lengths equal fractional totals, winding integral times. Common draw preserves each distribution and exact total, so maximum local optimum attained. TWO/unbiased.out.  
**Artifacts:** REVIEW.tsv:64 · RESULTS_INDEX.md:L817 (TWO) REPORT.md TWO-162 and TWO-164, unbiased.py, unbiased.txt, apportion.py, minimax.py, probability.py, certificate.py, shapes.py, tomography.py, carry.py  
**Priority:** high

**R-ONE-065 | TWO-165 Corrected parity in rectangle exclusion**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. In TWO-140 at b=1, a even, midpoint X odd and Y even, aX−Y is even so |aX−Y|<2 forces zero. Supersedes earlier odd-parity step with the same exclusion. Parent parity repair confirmed. Even a and even Y imply aX−Y even so strict interval (−2,2) contains only zero among permitted values. Exclusion retained.  
**Artifacts:** REVIEW.tsv:65 · RESULTS_INDEX.md:L1093 (TWO) REPORT.md TWO-140 and TWO-165  
**Priority:** medium

**R-ONE-066 | TWO-166 Sharp joint schedule support**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-164, N joint schedules suffice, or N−h+1 for integral group totals. Generic targets in the open unit cube at fixed interior integral grand sum or fixed interior integral group sums respectively require that many, even without bin constraints. Affine basis at most n+1 local vertices or n at fixed sum. Shared transition cuts telescope with final return to zero giving N or N−h+1 intervals. Lower bound by finite union of lower-dimensional affine hulls on interior sections.  
**Artifacts:** REVIEW.tsv:66 · RESULTS_INDEX.md:L823 (TWO) REPORT.md TWO-166, unbiased.py, unbiased.txt, certificate.py  
**Priority:** high

**R-ONE-067 | TWO-167 Universal rational cycle and short batches**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-164 with Q clearing all counts, 840Q equally weighted draws realize the optimum exactly by determinant bound D≤8. In any M equally spaced draws on the common circle, cumulative site and group errors are strictly below three and one respectively. Pad seventh bit to row weight k. Gram trace 7k and top eigenvalue ≥k² leave determinant ≤k²[k(7−k)/6]^6. Divide square root by k, get ≤8. LCM 840 clears local weights. Seven vertices support at most three runs, group one.  
**Artifacts:** REVIEW.tsv:67 · RESULTS_INDEX.md:L829 (TWO) REPORT.md TWO-167, TWO-166, unbiased.py, certificate.py  
**Priority:** high

**R-ONE-068 | TWO-168 Is the multiplier needed?**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Initial diagnostic under TWO-167 asked whether Q equal draws suffice at the instance-optimal bin error. Resolved affirmatively in TWO-169. Multiplier question resolved by index-one triangulations in 169. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:68 · RESULTS_INDEX.md:L1099 (TWO) REPORT.md TWO-167 and TWO-169, unbiased.py  
**Priority:** medium

**R-ONE-069 | TWO-169 Shortest possible cycle realizes optimal accuracy**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-162 with rational targets of least common denominator Q, exact optimal means and errors require and admit a cycle of length Q. Even arbitrary feasible individual bin intervals suffice. All 31586 template sets counted with template multiplicity have index-one triangulations, resolving TWO-168 and sharpening TWO-167. TWO/boxsets.out totals 12112+6998+12476=31586. TWO/placing.out and reorder.out yield index one with 012543 for upper cross. Each maximal minor times Q times barycentric coordinates integral by Cramer, hence gcd one suffices even in deficient dimension. Common draw on Q grid, minimal by denominators.  
**Artifacts:** REVIEW.tsv:69 · RESULTS_INDEX.md:L19 (TWO) REPORT.md TWO-169, TWO-162, TWO-166, boxsets.py, boxsets.txt, placing.py, placing.txt, reorder.py, reorder.txt, minors.py, certificate.py, shapes.py, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-ONE-070 | TWO-170 Lexicographic ordering obstruction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. No control_outcome returned. Local placing on upper-left cross under TWO-169 in original bit order gives 20 index-two occurrences in 20 sets, four distinct simplices. Swapping bits three and five removes them. TWO/placing.out 20 index-two occurrences on four simplices. TWO/reorder.out removes all at 012543. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:70 · RESULTS_INDEX.md:L1105 (TWO) REPORT.md TWO-170, placing.py, placing.txt, reorder.py, reorder.txt, boxsets.py, boxsets.txt, minors.py, certificate.py  
**Priority:** medium

**R-ONE-071 | TWO-171 Compressed shortest cycle**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For rational inputs of TWO-164 the simplex sampler achieves the same nine optima as unbiased.py while enforcing multiples of 1/Q. At (5,2) with seed 115 the 75576 draws use 137 intervals. TWO/cycle.out last row cost 44977/37788 with 137 intervals and Q=75576. Q weights integral by 169. Comparison against TWO/unbiased.out.  
**Artifacts:** REVIEW.tsv:71 · RESULTS_INDEX.md:L835 (TWO) REPORT.md TWO-171, cycle.py, cycle.txt, unbiased.py, unbiased.txt, apportion.py, minimax.py, probability.py, certificate.py, shapes.py, tomography.py, carry.py, placing.py, boxsets.py, minors.py  
**Priority:** high

**R-ONE-072 | TWO-172 Two runs suffice on a shortest cycle**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-169 even with arbitrary feasible bin intervals, there is a shortest cycle with site, bin and group positive variations ≤2,3,1. Sampling M equally spaced phases for any positive M gives strictly smaller cumulative errors than these respective bounds. Checked 50609 distinct simplices across templates. TWO/runs.out counts 21548+12618+16443=50609. Sorting totals into consecutive blocks leaves one group rise. Removing zero-weight vertices cannot increase positive variation by subadditivity. Layer sets decompose each integer column into intervals, each systematic count error strictly below one.  
**Artifacts:** REVIEW.tsv:72 · RESULTS_INDEX.md:L139 (TWO) REPORT.md TWO-172, runs.py, runs.txt, reorder.py, placing.py, boxsets.py, minors.py, certificate.py  
**Priority:** highest

**R-ONE-073 | TWO-173 Three forced neighbors on a four-draw cycle**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under arbitrary feasible intervals of TWO-169, (8,3) upper-left cross at (13/73,−14/73) with equal mixture of ef,bf,bef,acd and one complementary site forces two runs and possible unit error in two evenly spaced draws on every shortest cycle. Local control_outcome was not returned. If f zero, acd forced. Otherwise ef,bf,bef exhaust choices. Means fix frequencies, and bef needs neighbors ef,bf,acd for e,b,completion complement. Four-cycle degree two forces opposite slots for some half-site. TWO/run_witness.out.  
**Artifacts:** REVIEW.tsv:73 · RESULTS_INDEX.md:L841 (TWO) REPORT.md TWO-173, run_witness.py, run_witness.txt, runs.py, reorder.py, placing.py, boxsets.py, minors.py, certificate.py, apportion.py, minimax.py, carry.py  
**Priority:** high

**R-ONE-074 | TWO-174 Aggregate systematic batches by two ceilings**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under TWO-172 with optimal common tolerance, interval [l,r) contributes ceil(M(r−s))−ceil(M(l−s)) at phase s for integer M≥1. All 297 batches over nine targets including M=10^20+1 meet the three bounds. Count integers in [M(l−s),M(r−s)) by upper minus lower ceilings including left endpoint. TWO/batch.out and checks.log verify maxima for 9·11·3 trials.  
**Artifacts:** REVIEW.tsv:74 · RESULTS_INDEX.md:L847 (TWO) REPORT.md TWO-174, batch.py, batch.txt, cycle.py, runs.py, reorder.py, placing.py, boxsets.py, minors.py, unbiased.py, apportion.py, certificate.py, shapes.py, minimax.py, probability.py, carry.py  
**Priority:** high

**R-ONE-075 | TWO-175 Optimal common tolerance still forces two runs**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. On the TWO-173 (8,3) cross use equal mixture cd,bef,ac,acd and complementary site of target 1/2. Optimum 3/4 forces two runs for some site in every shortest cycle. Three simplex examples found, one per template. b target 1/4 forces 3/4. At tolerance d=0 forces bef, d=1 excludes e,f and forces a or c, hence b=0. Means fix four labels. acd would need cd,ac,bef as neighbors. TWO/forced.out.  
**Artifacts:** REVIEW.tsv:75 · RESULTS_INDEX.md:L853 (TWO) REPORT.md TWO-175, forced.py, forced.txt, run_witness.txt, runs.py, reorder.py, placing.py, boxsets.py, minors.py, certificate.py  
**Priority:** high

**R-ONE-076 | TWO-176 Sharp bin variation and batch ceiling**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under arbitrary feasible intervals of TWO-169 on a full rectangle constrain five consecutive pair sums to one. Alternating choices of probabilities 1/Q and 1−1/Q for Q≥2 force bin variation at least three and possible one-draw error 3−3/Q. Five complementary pair constraints on connected path force alternating bits. Row ace therefore 0 or 3, variation ≥3, rare draw error 3(1−1/Q). Q=2 already forces movement.  
**Artifacts:** REVIEW.tsv:76 · RESULTS_INDEX.md:L859 (TWO) REPORT.md TWO-176, TWO-140, runs.txt, certificate.py  
**Priority:** high

**R-ONE-077 | TWO-177 Batch import ordering fault**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. No control_outcome returned. Local initial batch import failed with NameError for F in the default argument before execution. Corrected in TWO-174 by importing Fraction first. Default evaluated on definition, Fraction must be imported first. TWO/batch.py replay completed. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:77 · RESULTS_INDEX.md:L1189 (TWO) REPORT.md TWO-174, batch_head, batch.py, batch.txt  
**Priority:** low

**R-ONE-078 | TWO-178 Systematic sampling detects every extra run**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For a binary Q-cycle all equally spaced batches and phases have absolute error <1 iff occupied slots form a circular interval. Mean square over uniform M=1…Q and uniform phase is Σ J₂(d)R_d/(12Q²) over d dividing Q, with R_d squared residue jump norm. Each extra run costs at least J₂(Q)/(6Q²) above the one-arc mean square. Average centered sawtooth autocorrelation at rational shifts over M gives gcd(i−j,Q)²/(12Q²) by retaining Fourier harmonics divisible by Q/gcd. Expand gcd² by Jordan divisor identity. If d does not divide occupancy, residue counts nonconstant so jump norm ≥2. Extra runs increase Q term. Strict subunit errors force adjacent integers, minimal variance at every M, impossible with extra runs.  
**Artifacts:** REVIEW.tsv:78 · RESULTS_INDEX.md:L43 (TWO) REPORT.md TWO-178, TWO-174, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-ONE-079 | TWO-179 Exhaustive small-cycle survey**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, binary circular sampling. All subsets of size a=1…floor(Q/2), Q=2…17, yield exactly Q successes per size for strict subunit systematic discrepancy, all intervals. TWO/arc.out and checks.log all 72 (Q,a) pairs have Q successes and no noninterval, exactly the distinct rotations since a is positive and <Q.  
**Artifacts:** REVIEW.tsv:79 · RESULTS_INDEX.md:L1111 (TWO) REPORT.md TWO-179, arc.py, arc.txt  
**Priority:** medium

**R-ONE-080 | TWO-180 One block order optimizes every batch size**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For the four labels A,B,C,D of TWO-175 with positive multiplicities summing to Q, uniform phase and equally spaced size M, minimum summed site variance is Σ v_M(n_i)+v_M(n_A+n_D)+3v_M(n_B), v_M(t)={Mt/Q}(1−{Mt/Q}). Simultaneous optimizers use contiguous blocks with A touching D. Zero-sum label errors make sum of three complementary partition squares equal sum of four singleton squares by expansion. Remaining sites give A+D and three B terms. Integer rounding minimizes each, simultaneous equality forces every singleton and union A+D contiguous by 178.  
**Artifacts:** REVIEW.tsv:80 · RESULTS_INDEX.md:L865 (TWO) REPORT.md TWO-180, TWO-175, TWO-178, batch_opt.py, batch_opt.txt  
**Priority:** high

**R-ONE-081 | THREE-11 Sharp entropy gap through bounded additive error**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, cyclic probability under THREE-01. Supremal Shannon entropy difference in trits among continuation-equivalent histories is a−½ log₃ a+O(1) as a→∞. Projection plus Fourier concentration matches the separated-support construction. Local checks n=1…8 had no control_outcome returned. Projection loses ≤a−b trits so near-maximal entropy forces Ω(a) active rows visible at b. Equal continuation fixes this count. Hölder over Fourier factors bounds peak by O(1/√a) as order is exponential. Separated recursive weights give disjoint translates while repeated steps have variance O(a). THREE/hidden.out.  
**Artifacts:** REVIEW.tsv:81 · RESULTS_INDEX.md:L691 (THREE) REPORT.md THREE-11, hidden.py, hidden.log, samcalc_v3_0.py, outbox.jsonl line 7.  
**Priority:** medium

**R-ONE-082 | THREE-12 Exact asymptotic hidden entropy**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, independent uniform integer triples as in THREE-01, Shannon entropy in trits. The supremum over continuation-equivalent pairs is a−½log₃(4πe a/9)+o(1). Resolves the additive constant left in THREE-11 by random row design and THREE-13. Choose n=a+ceil√a. Expected collision excess ≤(m−1)3^−n by independent phases above order three and squared factor 1/3 at order three. Jensen gives vanishing deficit. Repeated bias variance 2n/9 plus jitter 1/12 yields stated constant. Conversely project away ceil√a levels, retain a−o(a) high-order rows, condition on mixture into biased pairs and apply 13 by entropy concavity.  
**Artifacts:** REVIEW.tsv:82 · RESULTS_INDEX.md:L133 (THREE) REPORT.md THREE-12–14, near.py, near.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 8.  
**Priority:** highest

**R-ONE-083 | THREE-13 Uniform entropy bound on cyclic groups**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, probability. N independent two-point jumps of bias 1/3 on any finite cyclic group with each difference of additive order ≥N³ have sum entropy ≥½ln(4πeN/9)−o(1) uniformly. Uses discrete entropy gain and real-line interpolation. After εN steps peak Oε(N^−1/2) by Fourier Hölder. Large entropy increments suffice directly. At G=O(1/N), square root jumps O(N^−1/2) are negligible against cutoff N^−3/8. Taylor Jensen coefficient 2v follows from f''=1/u. Each cycle has zero after truncation. On P>N^−5/8 relative loss O(N^−1/16), lighter mass O(1/log N) by bounded entropy excess. Interpolated normalized entropy ≤H+o(1) by residual peak and mixture bound. Gaussian quantile transport gives Fisher ≥2πe exp(−2h) by Jensen and integration by parts. Thus entropy power increases ≥2πev−o(1), then let ε decrease.  
**Artifacts:** REVIEW.tsv:83 · RESULTS_INDEX.md:L571 (THREE) REPORT.md THREE-13 and Fourier estimate THREE-11, outbox.jsonl line 8.  
**Priority:** high

**R-ONE-084 | THREE-14 Collision witnesses and missed draws**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Local SAMcalc 3.0, seed 115, n=a+3 random rows (0,3U,1+3V) under THREE-12. At a=2…7 the first draw met m∑P²−1≤(m−1)3^(−n). At a=8 draws 1–3 missed, draw 4 met it. No control_outcome returned. THREE/near.out row 8 first success draw four. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:84 · RESULTS_INDEX.md:L697 (THREE) REPORT.md THREE-14, near.py, near.log, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-ONE-085 | THREE-15 Deterministic circulant designer**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAMcalc composition for m=3^a, a≥1. One autocorrelation and two coset scans choose a level-zero double reducing m∑P²−1 to at most one third. At depths 1–8 and n=a+3 every step matched the identity and contraction, final counts agreed with exact_walk. No control_outcome returned. Expand squared sum of three translates. First coset min plus twice second mean ≤3/m since C even and totals one. Subtract uniform term to obtain contraction 1/3. THREE/circulant_design.out is reconstructed per 15a.  
**Artifacts:** REVIEW.tsv:85 · RESULTS_INDEX.md:L703 (THREE) REPORT.md THREE-15, circulant_design.py, circulant_design.log, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-ONE-086 | THREE-15a Reconstructed circulant demonstration**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Local filename collision, no control_outcome returned. THREE-139 reused the earlier script and output names. Reconstructed THREE-15 from its retained derivation under distinct names, taking smallest tied shifts. All stated checks succeeded. Original script and log bytes are unavailable. THREE/circulant_design.out reproduces the contraction using reconstructed source. Original overwritten bytes remain unavailable. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:86 · RESULTS_INDEX.md:L961 (THREE) REPORT.md THREE-15, initial-body.md THREE-15 (earlier derivation with superseded filenames), circulant_design.py, circulant_design.log, observe.py, samcalc_v3_0.py, choose.py and choose.log (current THREE-139 only), CAPABILITIES.md.  
**Priority:** low

**R-ONE-087 | THREE-16 Direct near-uniform list**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, integer t≥1 and depth a≥1. Rows (0,3^i,2·3^i+1) for 1≤i<a plus t copies (0,0,1) give collision excess O(1/t) uniformly in a by a carry estimate and a second difference expansion. Displacement mean vanishes by cyclic translation. Carry beyond log₃(|r|+1) places needs successive extreme digits giving geometric tail. Cubic Taylor errors over √t log t sites cost O(t^−3/2 log⁴t). Distinct primitive digit frequencies eliminate cross terms. Split d at √t, sum Gaussian tail below and O(1/(d√t)) above. Both O(1/t).  
**Artifacts:** REVIEW.tsv:87 · RESULTS_INDEX.md:L577 (THREE) REPORT.md THREE-16, explicit.py, explicit.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 9, outbox.jsonl line 10.  
**Priority:** high

**R-ONE-088 | THREE-17 Periodic collision coefficient**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-16 as t→∞ and 3^(a−1)/√t→∞, tE=F(log₉ t)+o(1), F continuous positive period one with nonzero first Fourier coefficient. E=3^a∑P²−1. Completing geometric scales costs O(√t/3^a) plus exponentially small fine terms. Unfold one period with u=9^(s−h), obtaining gamma times absolutely convergent Euler product at real part two with factor three removed. Neither vanishes, ensuring genuine variation.  
**Artifacts:** REVIEW.tsv:88 · RESULTS_INDEX.md:L583 (THREE) REPORT.md THREE-16–17, wave.py, wave.log, explicit.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 10.  
**Priority:** high

**R-ONE-089 | THREE-18 Finite oscillation comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Local SAMcalc checks under THREE-16 for a=2…9 and t=1,4,16,64 plus nine t values at depth eight. tE rises then falls on (81,135,243) and nine times that triple. No control_outcome returned. THREE/wave.out. At 729,1215,2187 intervals centered near .435,.451,.422 are disjoint, confirming both slope signs. Scale ratio nine comes from 17.  
**Artifacts:** REVIEW.tsv:89 · RESULTS_INDEX.md:L709 (THREE) REPORT.md THREE-18, explicit.py, explicit.log, wave.py, wave.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 10.  
**Priority:** medium

**R-ONE-090 | THREE-19 Entropy oscillation for all positive finite orders**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-16 the fixed Rényi order α>0 entropy deficit in nats is αE/2+o(1/t), including Shannon. Under THREE-17 its product by t approaches αF(log₉ t)/2 up to o(1). Four shifts cover all sites and transfer moment bounds. Upward steps of lifted f at most four and positive drift cover by offsets 0..3 even with downward jumps. Carry moments and binomial first difference O(1/t) over central √t log t range give Lp O(log²t/√t), exponential tails outside. Taylor on |u|≤1/2, higher fixed moment on complement including zero probabilities, leaves αE/2 after dividing by α−1. Shannon follows x log x separately.  
**Artifacts:** REVIEW.tsv:90 · RESULTS_INDEX.md:L175 (THREE) REPORT.md THREE-19, explicit.py, shannon.py, shannon.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 11.  
**Priority:** highest

**R-ONE-091 | THREE-69 Exact delayed capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAM composed walks on m=3q=3^a, a≥2, k≥1, q≤r<m. With D=r+2qw level-zero doubles as in THREE-61 at k+1, w≥k+1, equal current k digits permit exactly r−q hidden trits under unit pulses. At t pulses exactly max(0,r−q−((r−q+t) mod 2q)) prefix trits can appear. With fold zero to k+1, common k digits mean differences start at ek+q. Normalization changes depth by r_t−r. Exactly indices i<r−r_t survive in the 61 construction, and larger valuations never appear even at minimal r_t=q.  
**Artifacts:** REVIEW.tsv:91 · RESULTS_INDEX.md:L181 (THREE) REPORT.md THREE-69, delayed.py, delayed.log, delayed.json, compressed.py, layers.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 28.  
**Priority:** high

**R-ONE-092 | THREE-70 Two full release cycles**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAM exact_walk for THREE-69 at m=9,k=1,r=8,D=236 over 243 inputs gives 1,243,81,27,9,3 distinct outputs repeating through t=13. Local test, no control_outcome returned. THREE/delayed.out. 236=8+6·38 gives phase sequence 8,3,4,5,6,7. Exponent 8−r_t reproduces all counts.  
**Artifacts:** REVIEW.tsv:92 · RESULTS_INDEX.md:L835 (THREE) REPORT.md THREE-70, delayed.py, delayed.log, delayed.json, compressed.py, layers.py, realize.py, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-ONE-093 | THREE-71 Four steps are minimal**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Nine-site SAM walks with common continuation scale response, all + last trits, fixed (0,0,1) pulse. Maximum 243 outputs attained at four steps. Top-uncovered maxima at lengths 1–3 are 0,0,27. Local search, no control_outcome returned. THREE/pulse.out. Translation commutes with convolution so row orbits plus net shift exhaust short cases. 27 at three falls below 243 at four. Top cover repeats at most three independent sites.  
**Artifacts:** REVIEW.tsv:93 · RESULTS_INDEX.md:L7 (THREE) REPORT.md THREE-71, pulse.py, pulse.log, pulse.json, observe.py, samcalc_v3_0.py, outbox.jsonl line 29.  
**Priority:** highest

**R-ONE-094 | THREE-72 Systematic five-trit readout**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-71 for the 243-word family, sites 0–4 can spell any ternary word. Fiber sums and leading sign fix the other four. Full replay recovered all 243. No control_outcome returned. Fiber zero gives last block as negative first two sums. Lucas at y³ gives middle plus twice last, hence first minus middle, fixing site five uniquely. THREE/pulse.out and repair.out.  
**Artifacts:** REVIEW.tsv:94 · RESULTS_INDEX.md:L13 (THREE) REPORT.md opening and THREE-72, reveal.py, reveal.log, pulse.json, pulse.py, pulse.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 29, GUIDE.md, CAPABILITIES.md.  
**Priority:** highest

**R-ONE-095 | THREE-73 Sharp systematic pulse capacity on all rings**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For m=3q=3^a≥9, common SAM continuation scale signature, all + normalized last trits and pulse (0,0,1), maximum 2q−1 trits are readable directly at sites 0 through 2q−2. At most 4q−2 preparatory triples suffice. All 243 words at nine and eight seeded each at 27,81,243 passed. No control_outcome returned. Under 48 construction order m−1 advances to q with fixed sign. q fiber constraints and one moment leave 2q−1 independent entries, solved as 72. Weight residue leaves a padding unit double to remove. THREE/broad.out verifies 243 and seeded larger cases.  
**Artifacts:** REVIEW.tsv:95 · RESULTS_INDEX.md:L1 (THREE) REPORT.md THREE-73, broad.py, broad.log, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 30.  
**Priority:** highest

**R-ONE-096 | THREE-74 Exact eventual digit period**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAM exact_walk from any history on a ternary ring under (0,0,1) pulses. After stripping top covers, last k≥1 trits of normalized numerators have least eventual period 1 on a singleton, 12 on three sites, 4q·3^k on m=3q≥9. Scale omitted from periodic readout. Given 39 and 61, phase recurrence requires 2qL and worst phase depth 2qk. Binomial q choose i has valuation v3(q/i), so minimal correction in G at q/3 has depth 4q/3. After sign and cube-root removal each cube adds 2q by strict dominance over cubic term. Thus L=2·3^k. For q=1 multiplier −ζ² gives L=6.  
**Artifacts:** REVIEW.tsv:96 · RESULTS_INDEX.md:L157 (THREE) REPORT.md THREE-74, periods.py, periods.log, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 31.  
**Priority:** highest

**R-ONE-097 | THREE-75 Exact onset by scale gaps**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-74 for m≥3 cycle onset is first t with D+t≥q and scale gap K_m−K_q>k now and at the next top content jump. Binary search after locating two highest uncovered levels takes O(log(2q(k+2))) comparisons. Fold remainder F has degree <q, quotient G degree <2q so primitive depth separates their coefficients within each. X=0 mod 3^k and primitive depth ≥2qk+q forces F divisible one digit deeper, and conversely. Between jumps gap cannot decrease and lower ring jumps at least three times per complete top cycle. Testing current and next minimum suffices.  
**Artifacts:** REVIEW.tsv:97 · RESULTS_INDEX.md:L319 (THREE) REPORT.md THREE-75, periods.py, periods.log, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py.  
**Priority:** high

**R-ONE-098 | THREE-76 Period checks through 100 trits**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. THREE-74–75 checked over two cycles on 3,9,27 sites for 70 additional seeded histories plus examples. Compressed endpoint and proper-divisor checks for empty m=9,k=100 give T=301, period 12·3^100. No control_outcome returned. THREE/periods.out. 301 agrees with onset replay. 12·3^100 has only prime divisors 2,3 so excluding both quotient shifts rules out all proper periods.  
**Artifacts:** REVIEW.tsv:98 · RESULTS_INDEX.md:L841 (THREE) REPORT.md THREE-76, periods.py, periods.log, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-ONE-099 | THREE-77 Clock face multiplicities**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For THREE-74 m=3q≥9 on the permanent cycle of length R, h=q at k=1 and h=2q/3 otherwise. Each time at order r<q+h reads uniquely, others repeat three times. Distinct word counts 2R/3 or 5R/9 respectively. Solve 74 depth inequality with slack r−q. Saving one factor three requires slack q at k=1 or 2q/3 otherwise. Weighted fractions h/(2q)+(1−h/(2q))/3 give 2/3 and 5/9.  
**Artifacts:** REVIEW.tsv:99 · RESULTS_INDEX.md:L331 (THREE) REPORT.md THREE-77, sparse_time.py, sparse_time.log, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 32.  
**Priority:** high

**R-ONE-100 | THREE-78 Four-shift long jump**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-77 let b=q/3, Z=z^(5b)−z^(4b)−z^(2b)+z^b. At k=1 advance 2q by −z^q(1−Z), at k≥2 advance R/3 by 1+3^(k−1)Z. Six cycles and selected phases at 20 and 100 trits matched, no control_outcome returned. Mod π^e only b and 2b contribute to G−1. Z=(1+y^b)y^b y^q mod 3 hence δ=−Z there. Raising to 2·3^(k−1) cancels torsion and multiplies correction by −3^(k−1) modulo next depth. THREE/sparse_time.out.  
**Artifacts:** REVIEW.tsv:100 · RESULTS_INDEX.md:L325 (THREE) REPORT.md THREE-78, sparse_time.py, sparse_time.log, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 32.  
**Priority:** high

**R-ONE-101 | THREE-79 Snapshot complexity**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For known reference trajectory in THREE-77, unknown time modulo R, scale withheld, complete k-digit snapshots, exact worst-case optima are 2 adaptive, 2q/h fixed, 2q−h+1 consecutive. Eight examples, no control_outcome returned. First snapshot fixes phase, choose next delay into unique interval if needed. Indistinguishable third-period shifts survive all unreadable phases. Cover circle of 2q by arcs h or slide by consecutive single steps. This gives 2q/h and 2q−h+1.  
**Artifacts:** REVIEW.tsv:101 · RESULTS_INDEX.md:L337 (THREE) REPORT.md THREE-79, stamp.py, stamp.log, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py.  
**Priority:** high

**R-ONE-102 | THREE-80 Two calibrated sites meet the information bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-79 at known order q≤r<q+h, time among 2·3^k positions is distinguished by k trits at one calibrated site plus one at another. This attains the minimum k+1 ternary symbols. U,W independent by distinct orders so parity and mod-three coefficient separated. A nonzero ZU fiber cannot have both columns zero throughout by T identity. Same site splits higher triples since ZW vanishes. 3^k choices insufficient.  
**Artifacts:** REVIEW.tsv:102 · RESULTS_INDEX.md:L301 (THREE) REPORT.md THREE-80, two_sites.py, two_sites.log, pulse.json, sparse_time.py, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 33.  
**Priority:** high

**R-ONE-103 | THREE-81 Optimal fixed wiring**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-80 at r=q with nested final-digit sensors fixed before calibration and requiring distinguishability at each precision l=1…k, the exact minimum is 2q+(k−1)2q/3 installed trits. Specialize 83 at q (digits 10… and 21…). Products 2q and 2q/3. Nested suffix placement works simultaneously because first columns and ZU are precision-independent.  
**Artifacts:** REVIEW.tsv:103 · RESULTS_INDEX.md:L343 (THREE) REPORT.md THREE-81, two_sites.py, two_sites.log, pulse.json, sparse_time.py, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py.  
**Priority:** high

**R-ONE-104 | THREE-82 Clock reader replays**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAM exact_walk for THREE-80–81 on 243 nine-site catalogue programs k=2 gave 12 ordered calibrated pairs. Empty histories at (m,k)=(9,4),(27,3),(81,2) used (1,3),(3,9),(9,27). No control_outcome returned. THREE/two_sites.out. Pair (q/3,q) scales through q=3,9,27. Site roles differ at depth >1 so count ordered pairs.  
**Artifacts:** REVIEW.tsv:104 · RESULTS_INDEX.md:L847 (THREE) REPORT.md THREE-82, two_sites.py, two_sites.log, pulse.json, pulse.py, sparse_time.py, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 33.  
**Priority:** medium

**R-ONE-105 | THREE-83 Optimal wiring at every readable phase**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-80 at known r, sensors fixed before calibration measuring suffixes, only final depth k required. With d(s)=∏(3−s_j) over a trits the minimum installed count is d(r) for k=1 and d(r)+(k−1)d(r+4q/3) otherwise. Strengthens THREE-81. Lucas support nesting follows carry-free increment. Missing first support permits a zero-preserving lift by correcting one occupied site per fiber, indistinguishable under half-cycle negation. Missing deep support fails by 78 since Z is y^(4q/3) times a unit. Apply 42/47 separately.  
**Artifacts:** REVIEW.tsv:105 · RESULTS_INDEX.md:L307 (THREE) REPORT.md THREE-83, wiring.py, wiring.log, sparse_time.py, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py.  
**Priority:** high

**R-ONE-106 | THREE-84 Four fixed clock sites on any ring**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-83 optimize known phase for m=3q≥9. At k≥2 choose r=5q/3−1, four sites and k+3 installed trits. At k=1 choose 2q−1 and two trits. All 32 seeded phase cycles passed, nine-site minimum hitting sets enumerated. No control_outcome returned. Last readable r has digits 11 then twos at k≥2 giving d=4 and deep d=1. For k=1 leading one then twos gives two. Coordinatewise maximal digits minimize both products. THREE/wiring.out.  
**Artifacts:** REVIEW.tsv:106 · RESULTS_INDEX.md:L313 (THREE) REPORT.md THREE-84, wiring.py, wiring.log, sparse_time.py, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 34.  
**Priority:** high

**R-ONE-107 | THREE-85 Universal distance of every layout**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-83 define F_s by summing the smallest s_j+1 weights recursively per ternary fiber, highest digit first. For any-depth and full-depth site sets A,B respectively, universal Hamming distance across all calibrations equals min(F_r(1_A),F_(r+4q/3)(1_B)), omitting second term at k=1. In expansion in z^q−1 a prescribed nonzero leading coefficient needs respectively singleton, opposite pair or constant triple. Any such positions suffice by scaling, so minimize per fiber recursively. Order r+q increases first requirement. Half and third shifts in 83 attain both bounds independently.  
**Artifacts:** REVIEW.tsv:107 · RESULTS_INDEX.md:L289 (THREE) REPORT.md THREE-85, resilient.py, resilient.log, wiring.py, sparse_time.py, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py.  
**Priority:** high

**R-ONE-108 | THREE-86 Optimal cost with arbitrary site faults**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Optimize THREE-85 over fully distinguishable known phases, required distance d≥1. At k=1 minimum d+ceil(d/2) trits through d=2m/3. At k≥2 minimum 9 floor(d/4)+[0,4,6,8][d mod 4]+(k−1)d through 4m/9. Higher d impossible. At k=1 pay three per two distance plus two for remainder one. At k≥2 two smallest fiber contributions among three, each capped at two, require patterns 011,111,122,222 at costs 4,6,8,9. Combining remainders never beats filling blocks. Upgrade d sites since deep order m−1 has full support.  
**Artifacts:** REVIEW.tsv:108 · RESULTS_INDEX.md:L283 (THREE) REPORT.md THREE-86, resilient.py, resilient.log, wiring.py, sparse_time.py, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 35.  
**Priority:** high

**R-ONE-109 | THREE-87 Distance and cost checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. All nine-site masks and orders 3–5 checked, all d at k=1,2 replayed on empty-history SAM clocks through 81 sites. Constructed cost and recursive distance matched through 729 sites. No control_outcome returned. THREE/resilient.out. Nine sites have 512 masks. At distance three and depth two 8+3=11. Recursive cost check extends through 729.  
**Artifacts:** REVIEW.tsv:109 · RESULTS_INDEX.md:L853 (THREE) REPORT.md THREE-87, resilient.py, resilient.log, wiring.py, sparse_time.py, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-ONE-110 | THREE-88 Single-site correction at maximal pulse payload**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-73 one-pulse output has distance three. A single faulty trit changes its fiber sum d and moment by block number times d, recovering location and value with linear work. Zero fiber sums exclude weight one, moment excludes pairs in a fiber since block indices differ mod three. A constant triple attains three. Nonzero syndrome identifies fiber and error, moment divided by error identifies block.  
**Artifacts:** REVIEW.tsv:110 · RESULTS_INDEX.md:L19 (THREE) REPORT.md opening and THREE-88, repair.py, repair.log, pulse.json, reveal.py, samcalc_v3_0.py, outbox.jsonl line 36.  
**Priority:** highest

**R-ONE-111 | THREE-89 Sharp missing-site condition**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-88 with e_i missing sites per fiber and consistent readings, exactly 3^max(0,∑max(0,e_i−1)−1) messages remain. Independent erasure probability p gives success A^q+3qp²(1−p)A^(q−1), A=(1−p)³+3p(1−p)². First missing per fiber solved by sum. Any further freedom includes opposite changes with nonzero moment, so one additional rank. Unique iff at most one double and no triple, giving stated independent probability.  
**Artifacts:** REVIEW.tsv:111 · RESULTS_INDEX.md:L295 (THREE) REPORT.md THREE-89, repair.py, repair.log, pulse.json, reveal.py, samcalc_v3_0.py, outbox.jsonl line 36.  
**Priority:** high

**R-ONE-112 | THREE-90 Complete message fault replay**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Nine-site SAM catalogue gave 243 clean decodes, 4374 corrections and exact multiplicities on every mask. Unique masks by size 0–4 count 1,9,36,81,81. No control_outcome returned. THREE/repair.out. 243·9·2=4374. Unique size-three masks 27+3·3·6=81 and size-four masks 3·3·9=81.  
**Artifacts:** REVIEW.tsv:112 · RESULTS_INDEX.md:L859 (THREE) REPORT.md THREE-90, repair.py, repair.log, pulse.json, reveal.py, samcalc_v3_0.py.  
**Priority:** medium

**R-ONE-113 | THREE-91 Two-fault miscorrection**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Local violation of THREE-88 promise, no control_outcome returned. Transmit +-0-++00- and receive +-0-0+0--. The single-error decoder returns ++0-0, one error away from the received word after check digits are appended. THREE/repair.out confirms received distance one from ++0-0+0-- and two from transmitted. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:113 · RESULTS_INDEX.md:L865 (THREE) REPORT.md THREE-91, repair.py, repair.log, pulse.json, reveal.py, samcalc_v3_0.py.  
**Priority:** medium

**R-ONE-114 | THREE-92 Count all displays without limiting history**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Any SAM triple walk on m=3q=3^a≥9, last k≥1 normalized trits only. Zero q-fold contributes 3^(2qk)−3^(2q(k−1)), repeated displays add the lower-ring count for k≥2, remaining active lengths A<qk. Total asymptotic to the zero-fold count for fixed m. Two free coordinates per fiber less all multiples of three gives main term by 61. Repetition has fold valuation one so adds only at k≥2. By 93 fixed alphabet multisets of length <qk grow polynomially, lower ring exponentially smaller.  
**Artifacts:** REVIEW.tsv:114 · RESULTS_INDEX.md:L229 (THREE) REPORT.md THREE-92, universe.py, universe.log, pulse.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 37.  
**Priority:** high

**R-ONE-115 | THREE-93 Exact maximum exceptional length**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-92 for top uncovered and K_m−K_q<k, maximum active rows q−1 at k=1, qk−q/3−1 at even k, qk−2q/3 at odd k≥3. Achieved by unit doubles plus one top double in the last case. Combining lower and strict upper limits on t gives 4w<2k−2+c. Four-step c increase costs 2q−4. Substitution c=0,1,2,3 maximizes at 0 even or 1 odd ≥3. k=1 no top double and t<q.  
**Artifacts:** REVIEW.tsv:115 · RESULTS_INDEX.md:L235 (THREE) REPORT.md THREE-93, universe.py, universe.log, pulse.py, observe.py, samcalc_v3_0.py.  
**Priority:** high

**R-ONE-116 | THREE-94 Three-site display count**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For three sites under the display convention of THREE-92 total 11 at k=1 and 12k+10 at k≥2. Enumeration to k=10 matched. No control_outcome returned. Three deterministic plus six K=1 plus twelve per K=2..k plus twelve stabilized plus uniform yields 12k+10. At one digit primitive distinctions collapse to orders with counts 3+6+2. THREE/universe.out.  
**Artifacts:** REVIEW.tsv:116 · RESULTS_INDEX.md:L871 (THREE) REPORT.md THREE-94, universe.py, universe.log, pulse.py, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-ONE-117 | THREE-95 Nine-site display counts**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Unlimited histories on nine sites yield exactly 1331, 545560, 387238321 displays at k=1,2,3, with 603,14814,349227 short exceptions respectively. No control_outcome returned. THREE/universe.out. Nine-site main terms 728,530712,386889048. Adding 603,14814,349227 and 0,34,46 reproduces totals.  
**Artifacts:** REVIEW.tsv:117 · RESULTS_INDEX.md:L241 (THREE) REPORT.md THREE-95, universe.py, universe.log, pulse.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 37.  
**Priority:** high

**R-ONE-118 | THREE-96 Exact 27-site universe and failed power extrapolation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Unlimited histories on 27 sites give exactly 10622058956 normalized last-trit words, exceeding 11^9. Signed unit labels for low orders, saturation by THREE-53. All 4000 sampled label comparisons matched. Local check, no control_outcome returned. THREE/allrows.out 4000 direct comparisons. Sorted positive weights and nondecreasing indices in allsets.cpp count multisets once, mixed radix addition deduplicates. Order <9 excludes period nine by divisibility by y^18. THREE/allsets.log reproduces 951028395 visits and 219656457 labels at six. Independent generating product in totals.py plus 53 saturation gives 10622058956 in THREE/totals.out.  
**Artifacts:** REVIEW.tsv:118 · RESULTS_INDEX.md:L163 (THREE) REPORT.md THREE-96, allrows.py, allrows.log, allrows.txt, allsets.cpp, allsets, allsets.log, totals.py, totals.log, diameter.py, diameter.log, frontier.py, frontier.log, layered.py, realize.py, guard.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 38.  
**Priority:** highest

**R-ONE-119 | THREE-97 Exact one-step batching law**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For a≥1 SAM levels, at most one active hidden triple, arbitrary deterministic shifts, exact fresh scale queries and R≥1 adaptive batches, optimum B_R(a+1) as in THREE-37. At a=64 peaks 64,15,10,7,7 for R=1,2,3,5,10. Local comparison, no control_outcome returned. Doubles and inert force monotone two-valued cuts per query so batch branching ≤queries+1. Balanced partition attains with complete flag at endpoint. Product 8·9≥65 but 8²<65 verifies two rounds. THREE/single.out.  
**Artifacts:** REVIEW.tsv:119 · RESULTS_INDEX.md:L541 (THREE) REPORT.md THREE-97, single.py, single.log, batches.py, optimal.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 39.  
**Priority:** high

**R-ONE-120 | THREE-98 Exact two-step fixed optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. At most two active hidden triples, arbitrary deterministic translations, a≥1 levels, exact fresh SAM scale queries. Minimum fixed count 2,4 at a=1,2 and 2a−1 at a≥3, by disjoint content thresholds and reuse of threshold five. Each adjacent pair in covered triple requires threshold in (3p,4p] or (4p,5p]. Different levels cannot share since next threshold period ≥6p and upper level needed. Single steps force extra cut. At a=2 top thresholds miss D1 versus doubled D1. X locates first activity and cover signs, Y separates 4p and 5p, threshold five doubles as top test at a≥3. THREE/pair_probe.out.  
**Artifacts:** REVIEW.tsv:120 · RESULTS_INDEX.md:L547 (THREE) REPORT.md THREE-98, pair_probe.py, pair_probe.log, pair_exact.py, pair_exact.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 40.  
**Priority:** high

**R-ONE-121 | THREE-129 Cost of one unchanging binary question**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-122 with a single fixed deterministic yes/no mask across all observations, jointly optimizing it and the four-step encoder gives N* in [3168732655632297774,3169601039478730303]. Over 1199 times the rotating binary sufficient count. THREE/mask_bound.out. Combining 130 pair obstruction with 131 ordered decoder gives endpoints 3168732655632297774 and 3169601039478730303. Same fixed question must distinguish all pairs, so no averaging over orientations.  
**Artifacts:** REVIEW.tsv:121 · RESULTS_INDEX.md:L97 (THREE) REPORT.md THREE-129–131, static_mask.py, static_mask.log, mask_opt.py, mask_opt.log, mask_opt.json, mask_order.py, mask_order.log, mask_order.json, mask_bound.py, mask_bound.log, sensors.py, sensors.log, alternatives.py, alternatives.json, pulse.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 50.  
**Priority:** highest

**R-ONE-122 | THREE-130 Exact Bernoulli separation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-129 exact maximum of minimum squared success gap divided by v(1−v) with v=mask size/9 is 2.072816079426985…·10^−18. Arc 5–8 wins. The forced-only bound 5.6034·10^−18 is infeasible when other labels must fit. Local checks, no control_outcome returned. THREE/mask_opt.out. Complement preserves variance and gaps. Candidate gap occurs at some available numerator difference. Branching over all values of smallest domain and deleting strictly closer alternatives is exhaustive and monotone. Arc 5–8 survives at scaled 2.0728160794269858 (floating display only).  
**Artifacts:** REVIEW.tsv:122 · RESULTS_INDEX.md:L487 (THREE) REPORT.md THREE-130, static_mask.py, static_mask.log, mask_opt.py, mask_opt.log, mask_opt.json, mask_bound.py, mask_bound.log, alternatives.py, alternatives.json, pulse.py, observe.py, samcalc_v3_0.py.  
**Priority:** high

**R-ONE-123 | THREE-131 Spacing the closest scalar neighbors**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For THREE-129 at mask 5–8, the first assignment had a 1.8794-unit neighbor beside a closest pair. The selected one keeps all such gaps above 6.61 units. Midpoint decoding error <0.099995116 at N=ceil(6.570/R), R from THREE-130. Local checks, no control_outcome returned. THREE/mask_order.out rows 0,69 give 1.879385 and 6.613574. Two midpoint tail events are disjoint. THREE/mask_bound.out upper .099995115070 < .099995116 at stated ceiling.  
**Artifacts:** REVIEW.tsv:123 · RESULTS_INDEX.md:L493 (THREE) REPORT.md THREE-131, mask_opt.json, mask_opt.log, mask_order.py, mask_order.log, mask_order.json, mask_bound.py, mask_bound.log, alternatives.json, static_mask.py, alternatives.py, pulse.py, observe.py, samcalc_v3_0.py.  
**Priority:** high

**R-ONE-124 | THREE-132 Mixed alphabet converse**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-122 with arbitrary preplanned mixture of alphabet sizes b_i, hard capacity budget ∑log₂ b_i must exceed 2.431777 quadrillion bits. The weighted information bound uses ∑η_(b_i), maximized per bit by ternary. Under 122 forced-pair averaging, contributions add by independence. Bound sum η by maximum per bit times total charge, ignoring constant reports. THREE/adaptive_price.out lower 2.431777124696 rounds down as stated.  
**Artifacts:** REVIEW.tsv:124 · RESULTS_INDEX.md:L499 (THREE) REPORT.md THREE-132, adaptive_price.py, adaptive_price.log, sensors.py, sensors.log, sampling.py, bright.json, forced.json, samcalc_v3_0.py, outbox.jsonl line 51.  
**Priority:** high

**R-ONE-125 | THREE-133 One feedback decision beats all preplanned schedules**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-122 allowing one adaptive batch change, bright.json uses 1.5 quadrillion rotating pilot bits then 0.75 quadrillion rotating or pair-oriented bits. Error bounds ≤0.098925900655 and ≤0.099449032512 on the two classes, saving >7.4% of capacity. No control_outcome returned. THREE/feedback.out. Union bound pilot wrong class/pair plus unconditional intended second comparison avoids conditioning Gaussian tails on pilot success. Bonus difference enters as (a_i−a_j)/d. Maxima .098925900655 and .099449032512. 1−2.25/2.431777>.074.  
**Artifacts:** REVIEW.tsv:125 · RESULTS_INDEX.md:L67 (THREE) REPORT.md THREE-133, feedback.py, feedback.log, feedback_probe.py, feedback_probe.log, geometry_probe.py, pulse.json, sampling.py, bright.json, adaptive_price.py, adaptive_price.log, samcalc_v3_0.py, outbox.jsonl line 51.  
**Priority:** highest

**R-ONE-126 | THREE-134 Capacity floor with unrestricted feedback**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-120 allowing arbitrary outcome-adaptive endpoint partitions, randomization and stopping with hard pathwise cost ∑log₂ b, >1325339409564242 bits necessary. Exact binary maximizer for the forced comparison is sites 3–6. No control_outcome returned. THREE/adaptive_price.out. Cell ratios are weighted endpoint averages. Binary maximum 4.955711686081·10^−15 upper, larger alphabets cost ≥log₂3 and full information <1.5 binary maximum. Pathwise add then apply 135.  
**Artifacts:** REVIEW.tsv:126 · RESULTS_INDEX.md:L73 (THREE) REPORT.md THREE-134, adaptive_price.py, adaptive_price.log, bright.json, forced.json, sensors.py, sensors.log, sampling.py, samcalc_v3_0.py, outbox.jsonl line 52.  
**Priority:** highest

**R-ONE-127 | THREE-135 Smooth likelihood comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, sequential probability. Under THREE-134 for the forced pair, |p/u−1|≤1.2·10^−7 and pathwise conditional chi-square sum ≤6.568 imply TV ≤1−2Q(√6.5681/2)+0.000008 by Gaussian smoothing with remaining budget. Binary error exceeds 0.1. Taylor log likelihood around zero under p gives mean j/2+O(γj), second j+O(γj), third absolute O(γj). Smoothing positive part with Gaussian budget τ keeps derivative bounds finite. Conditional replacement telescopes by Gaussian composition since j predictable. Integral endpoint correction ≤1+γ²/τ. THREE/adaptive_price.out gives .000007343475 upper, half correction below tail surplus.  
**Artifacts:** REVIEW.tsv:127 · RESULTS_INDEX.md:L505 (THREE) REPORT.md THREE-135, adaptive_price.py, adaptive_price.log, sensors.py, sensors.log, sampling.py, bright.json, forced.json, samcalc_v3_0.py, outbox.jsonl line 52.  
**Priority:** high

**R-ONE-128 | THREE-136 Irrational phase despite repeating displays**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Under THREE-118 and integer t≥0 unit pulses, a binary mask with T=∑ζ^(−j) has probability s/9+(2/9)ρ^t Re(exp(itα)TC_i)+O(ρ₂^t), where (2+ζ)/3=ρ exp(iα) and ζ=exp(2πi/9). T=0 exactly for unions of residue classes modulo three, always silent. α/π irrational implies equidistribution on every positive-step progression. Φ9 forces equal coefficients per residue fiber, hence silent masks exactly unions. Modes ±1 uniquely dominate. Root-of-unity ratio would have order dividing 18 by cyclotomic degree. Positive sign requires opposite adjacent orientations with same doubled position, negative impossible by fiber equality of coefficients with total six and support at most four (two adjacent positive terms cannot lie in one fiber, two full fibers need six sites). Geometric averages vanish on each progression.  
**Artifacts:** REVIEW.tsv:128 · RESULTS_INDEX.md:L355 (THREE) REPORT.md THREE-136, outbox.jsonl line 53.  
**Priority:** high

**R-ONE-129 | THREE-137 Small gap frequency**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For one THREE-136 catalogue and non-silent fixed mask, G_t minimum Bernoulli gap divided by ρ^t√(v(1−v)), v=s/9. For sufficiently small x>0 its limiting CDF on every progression equals (2/π)∑ arcsin(x/(Lℓ_d)), shortest parallel lengths ℓ_d, L=2|T|/√(s(9−s)). Normalize Fourier pair gap by variance to get L times length times absolute cosine. Parallel directions retain shortest only. Finitely many distinct zeros modulo π have disjoint small neighborhoods, each of length twice arcsine. Uniform phase via 136.  
**Artifacts:** REVIEW.tsv:129 · RESULTS_INDEX.md:L361 (THREE) REPORT.md THREE-137.  
**Priority:** high

**R-ONE-130 | THREE-138 Exact direction and line census**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAMcalc convolution in Q(ζ), label V/conj(V) via real norm. For pulse and bright respectively 2745 and 2394 directions, maximum collinear sizes 15 and 16. For four adjacent sites THREE-137 slopes in (15607.64612,15607.64613) and (9732.41735,9732.41736). Line size spectra and diagnostic spacing counts at 1.3 lower-endpoint cutoff retained. THREE/angles.out. V/conjugate(V) cancels exactly real nonzero ratios including negatives. Grouping pair directions and taking shortest before summing reproduces four-site slopes including 9732.417351464 for bright.  
**Artifacts:** REVIEW.tsv:130 · RESULTS_INDEX.md:L367 (THREE) REPORT.md THREE-138, angles.py, angles.log, pulse.json, bright.json, samcalc_v3_0.py, outbox.jsonl line 53.  
**Priority:** high

**R-ONE-131 | THREE-147a Short-list obstructions**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. No control_outcome returned. At t=0 under THREE-146 none of the 45 qualifying two-mask multisets supports one listed occurrence per orbit. A four-list attempt with index 20 in direct.py also missed, corrected to 21. Local integral-flow test. Keep 45 unsuccessful integral-flow trials separate from corrected list index 21 and successful surplus tests in THREE/threshold.out. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:131 · RESULTS_INDEX.md:L973 (THREE) REPORT.md THREE-147, compact.py, compact.log, compact-extra.log, direct-error.log, direct.py, direct.log, lottery.py, match.py, static_mask.py, alternatives.json, samcalc_v3_0.py.  
**Priority:** low

**R-ONE-132 | THREE-148 Randomizing once removes precisely nine obstructions**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. At 90% per word in THREE-146 with iid binary samples, known t and shared design, bounded Nρ^(2t) suffices uniformly for large t away from even j angles. Along approaches to even j, bounded normalized budgets give success ≤43/54+o(1) on the forced prior. At THREE-144's t a two-question schedule saves >10^48 over the randomized one-mask model. Under 146 finite designs give positive separation on compact sets away from even angles with odd listed rate 76/81>.9. Even ties collapse in TV at bounded normalized cost and 43/54<.9. Quantitative saving uses 144 as input.  
**Artifacts:** REVIEW.tsv:132 · RESULTS_INDEX.md:L397 (THREE) REPORT.md THREE-148, recurrence.py, recurrence.log, direct-half.json, compact.log, outbox.jsonl lines 57–58.  
**Priority:** high

**R-ONE-133 | THREE-149 Drawing one question at 216 pulses**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. For THREE-118 at t=216, shared randomness chooses the encoder and one fixed binary mask for all iid trials. For ≥90% success per message averaged over the draw, 195·10^15<N*≤340·10^15. Upper via 60 designs times nine rotations, lower via a forced-orbit prior and adjacent overlaps. Saves >9-fold over deterministic choice, changing questions between groups saves >73-fold again. THREE/certify_coin.out and weighted_bound.out. Rotation averages per orbit, maximum upper risk .0980935179 at 340. Adjacent weighted overlaps sum below total Bayes error by deleting the maximal density and charging edges away from it. Minimum lower .1001803460 at 195. At 197 lower method misses .1.  
**Artifacts:** REVIEW.tsv:133 · RESULTS_INDEX.md:L103 (THREE) REPORT.md THREE-149, hull-340-60.json, hull.py, hull.log, coin_search.py, certify_coin.py, certify_coin.log, weighted.py, weighted.log, weighted_bound.py, weighted_bound.log, width-check.log, fixed_coin.py, lottery.py, static_mask.py, alternatives.json, forced.json, bright.json, samcalc_v3_0.py, outbox.jsonl line 58.  
**Priority:** highest

**R-ONE-134 | THREE-150 Single-catalogue pilot**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. In THREE-149 using bright, one uniformly rotated mask and midpoint thresholds, independent normal pilot covering 29 shapes estimates best worst-word errors 0.10437 and 0.08996 at 1500 and 2000 quadrillion trials. Other grid points retained. Pilot only. Pilot uses one catalogue and uniform rotation, narrower than 149 mixture. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:134 · RESULTS_INDEX.md:L985 (THREE) REPORT.md THREE-150, fixed_coin.py, fixed_coin.log, lottery.py, static_mask.py, bright.json, forced.json, samcalc_v3_0.py.  
**Priority:** low

**R-ONE-135 | THREE-150a Adjacent threshold estimates and clipping**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Local floating pilot, no control_outcome returned. In THREE-149 40-design adjacent estimates at 350 quadrillion gave apparent 0.09556, rising to 0.11452 after 364 clips to adjacent gaps. 250 also missed and clipped 450,550 passed the pilot criterion. Superseded by the ordered envelope of THREE-150b. Clipping exposed unordered thresholds. Use ordered envelope in 150b. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:135 · RESULTS_INDEX.md:L979 (THREE) REPORT.md THREE-150, coin_search.py, coin_search.log, coin-350-40-1.json, coin-450-40-1.json, coin-550-40-1.json, clip.py, clip.log, cuts-450.json, cuts-550.json, static_mask.py, alternatives.json, samcalc_v3_0.py.  
**Priority:** low

**R-ONE-136 | THREE-150b Gaussian envelope search**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Local pilots, no control_outcome returned. Under THREE-149 the upper envelope of weighted normal densities gives ordered intervals with skipped labels. Search at 300 and 320 quadrillion missed 90% in 60 designs, 340 succeeded and was certified in THREE-149. Diagnostic search at 340 supplies hull-340-60.json input to THREE/certify_coin.out. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:136 · RESULTS_INDEX.md:L919 (THREE) REPORT.md THREE-150, hull.py, hull.log, hull-340-60.json, coin_search.py, static_mask.py, alternatives.json, certify_coin.py, certify_coin.log, samcalc_v3_0.py.  
**Priority:** medium

**R-ONE-137 | THREE-150c Uniform priors and nonuniform improvement**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. No control_outcome returned. Under THREE-149 pilots searched 4095 forced-orbit subsets at 200, 250 and 300 quadrillion. Uniform prior codes 3902 and 4095 missed at tested budgets 175–182 and 175–185. A nonuniform 200 pilot prior certified 195 with lower endpoint >0.1001803 but missed 197. THREE/weighted_bound.out lower passes 195 and misses 197. Uniform pilot bounds superseded by weighted prior. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:137 · RESULTS_INDEX.md:L925 (THREE) REPORT.md THREE-150, prior.py, prior.log, fixed_coin.py, certify_coin.py, certify_coin.log, lower-extra.log, weighted.py, weighted.log, weighted_bound.py, weighted_bound.log, width-check.log, static_mask.py, bright.json, forced.json, samcalc_v3_0.py.  
**Priority:** medium

**R-ONE-138 | THREE-151 Self-contained 243-message replay**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAMcalc 3.0 with standard Python. Uniform three-site fold, scale four, all-plus starting digit, four triples on nine sites. All 243 prefixes after one pulse, all 4617 clean or single-error readings unambiguous, all two-trit tables return after 108 unit pulses. Local assertions, no control_outcome returned. THREE/pocket.out verifies 243·19=4617. Independent 88 distance-three argument separates all radius-one balls and 74 gives 108 at k=2.  
**Artifacts:** REVIEW.tsv:138 · RESULTS_INDEX.md:L31 (THREE) REPORT.md THREE-151 after THREE-72, pocket.py, pocket.log, samcalc_v3_0.py, CAPABILITIES.md, GUIDE.md.  
**Priority:** highest

**R-ONE-139 | THREE-152 Three prices at a blind direction**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. THREE-146 shared draw before iid trials, known t→∞ with phase distance δ→0 to jπ/18 mod π and δ≥ρ^(t/2). For fixed 0<τ<1 success per word and p=43/54 at even j or 76/81 at odd j, N_τ ρ^(2t) is O(1) below p, Θ(log(1/δ)) at p, Θ(δ^(−2)) above p. Such approaches exist on every positive-step progression. Under 146 and 153, x=Nρ^(2t) gives within-group perturbation O(√x δ) and cross-group loss exponentially small in x. At equality compare gain c√x δ against exp(−Cx), forcing logarithmic x in both directions. Fixed surplus needs order δ^−2, fixed shortfall constant by finite separation. Equidistribution visits shrinking annuli successively at arbitrarily late times satisfying lower cutoff.  
**Artifacts:** REVIEW.tsv:139 · RESULTS_INDEX.md:L37 (THREE) REPORT.md THREE-152–154, threshold.py, threshold.log, surplus-zero.json, surplus-half.json, direct-zero.json, direct-half.json, small-zero.json, small-half.json, outbox.jsonl line 59.  
**Priority:** highest

**R-ONE-140 | THREE-153 A circulation through tied words**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. In THREE-152 use the direct 6 or 9 base designs and uniform rotation. Removing hard values still allows 44 or 77 occurrences per other orbit by integral flow. Directed ties connect all 12 or all 9 hard orbits strongly. Replacing a listed choice by a fair pair choice around a cycle keeps all hard successes equal and permits simultaneous gains at nearby angles. THREE/threshold.out. Reachability sizes 12 and 9 and surplus 1 True each. Simple cycle fair switches lose and gain one half per participating orbit. Uniform rotation distributes gains across words, midpoint breaks each tie with strictly positive first-order slope.  
**Artifacts:** REVIEW.tsv:140 · RESULTS_INDEX.md:L403 (THREE) REPORT.md THREE-153, threshold.py, threshold.log, surplus-zero.json, surplus-half.json, direct.py, direct-zero.json, direct-half.json, small-zero.json, small-half.json, compact.py, lottery.py, match.py, static_mask.py, alternatives.json, angles.py, choose.py, samcalc_v3_0.py, outbox.jsonl line 59.  
**Priority:** high

**R-ONE-141 | F115-11 Six candidate recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, signal reconstruction. For model 09, errors strictly below half minimum distance permit recovery from six consecutive integer candidates. Inverting the symmetric endpoint matrix gives absolute error <D/(2(Q−1)), respectively 1,15/8,≤28/13 for n=2,3,≥4 by 10. Integers strictly within three are contained in the six indicated offsets. Triangle inequality excludes two survivors.  
**Artifacts:** REVIEW.tsv:141 · RESULTS_INDEX.md:L169 (FOUR) REPORT.md F115-11, dual.py, dual.txt, fold.py, samcalc_v3_0.py, outbox.jsonl line 4 (HANDOFF.md)  
**Priority:** highest

**R-ONE-142 | F115-110 Sparse run comparisons**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, symbolic dynamics. 81 length-radius cases n=2..10 checked exhaustively. At n=10^100,g=n/4,j=8 plus side count has 5270 bits. Local comparison, no control_outcome returned. FOUR/critical.out and critical_limit.out replay complete. REPORT.md:708 and critical_limit.txt identify residue 646387934. Bit length consistent with degree 16 times log2 n less factorial and spacing costs.  
**Artifacts:** REVIEW.tsv:142 · RESULTS_INDEX.md:L883 (FOUR) REPORT.md F115-110, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, critical_initial.py, critical_initial.txt, critical.txt, critical.py, critical_limit.py, critical_limit.txt, outbox.jsonl line 27 (HANDOFF.md)  
**Priority:** high

**R-ONE-143 | F115-111 Exact suffix counter**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, symbolic dynamics. For signed cyclic n≥2 trits, H=3^(n−1), floor(H/2)≤R<H, count one miss by binary-trit ceiling, suffix failure links and wrapped comparison in O(n²) transitions. Unique miss fixes rotation and sign because any active sign switch misses. Zero successor preserves D since 3D−1≥D. Round up within binary trits, first excess outweighs both tails (one finite), trailing exact match needs wrapped prefix ≤A−D. Proper borders end before required final one so reject. Failure transitions reuse shorter borders, giving linear states times n.  
**Artifacts:** REVIEW.tsv:143 · RESULTS_INDEX.md:L445 (FOUR) REPORT.md F115-111, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt  
**Priority:** highest

**R-ONE-144 | F115-112 Tie census**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, symbolic dynamics. Under 111, all words and radii through n=9 matched. Ties needed for 2021 of 3281 radii at n=9. Local check, no control_outcome returned. FOUR/onemiss.out. onemiss.txt has 3281=6561−3280 radii and 2021 tie corrections. Full-word comparison replayed with 3.0.  
**Artifacts:** REVIEW.tsv:144 · RESULTS_INDEX.md:L889 (FOUR) REPORT.md F115-112, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt  
**Priority:** high

**R-ONE-145 | F115-113 Four fixed-miss regimes**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, symbolic dynamics. For signed cyclic n trits H=3^(n−1) R=floor(βH), fixed j≥1, counts have powers j, 2j−1, 2j on [1/2,2/3), {2/3}, (2/3,5/6], then exponential to β<1. REPORT.md:694–706,726–739. Below 2/3 long following gap forces singleton or extra miss, so each free length costs one miss. At center j runs need odd switches, at least one singleton unless solitary length-two correction. One singleton and one switch gives 2n choices times compositions in 2j−1 parts, order n^(2j−1), j=1 gives 4n. Fewer runs cost two powers. Above through 5/6 long separated runs give 2j free endpoints, bounded gaps lower order. Then apply 114.  
**Artifacts:** REVIEW.tsv:145 · RESULTS_INDEX.md:L451 (FOUR) REPORT.md F115-113, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, critical_initial.py, critical_initial.txt, critical.txt, critical.py, critical_limit.py, critical_limit.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 28 (HANDOFF.md)  
**Priority:** highest

**R-ONE-146 | F115-114 Common exponential rate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, symbolic dynamics. Under 113 with 5/6≤β<1 nth roots converge to λ where Σ λ^(−i)=1 over zero positions of the least infinite binary word with every ternary suffix ≥1−β. Minimal admissible w exists by compactness. Each reset at zero position i gives block ending in 1, all internal suffixes dominate w by shift minimality. Prefix-free renewal series has root stated (length one ensures aperiodicity, truncate for lower bound). Cut at j misses, pad pieces by ones for upper bound. Conversely concatenate after initial 1, reserve constant isolated tail for extra misses. Strict digit gains dominate negative wrap. At endpoint use 113 polynomial bound.  
**Artifacts:** REVIEW.tsv:146 · RESULTS_INDEX.md:L457 (FOUR) REPORT.md F115-114, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 28 (HANDOFF.md)  
**Priority:** highest

**R-ONE-147 | F115-115 Inverse design of a growth rate**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, symbolic dynamics. Under 114 every 1<λ<2 occurs at β=B=1/2+Σ b_i/3^i for greedy base-λ expansion b of one. Continuous monotone rate with endpoint limits 1,2. Greedy residuals <1 imply every positive shift lexicographically smaller, so complement is self-minimal and equals threshold in ternary. Telescoping residual leaves error ≤λ^−n. Monotonicity from nested one-miss sets and surjectivity excludes jumps.  
**Artifacts:** REVIEW.tsv:147 · RESULTS_INDEX.md:L55 (FOUR) REPORT.md F115-115, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 28 (HANDOFF.md)  
**Priority:** highest

**R-ONE-148 | F115-116 Every plateau endpoint**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, symbolic dynamics. Under 115 plateau iff greedy expansion terminates. Left endpoint repeats last-one-lowered block. Golden ratio on [7/8,17/18], rate locally constant outside a null set. Finite prefixes stable until a residual hits zero. Approaching a termination from below lowers last one and restarts residual at 1 from below, hence periodic left limit. Nonterminating prefixes stable both ways. Ternary binary-digit set has length bound (2/3)^n. 1/2+1/3+1/9=17/18 and 1/2+3/8=7/8.  
**Artifacts:** REVIEW.tsv:148 · RESULTS_INDEX.md:L463 (FOUR) REPORT.md F115-116, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 29 (HANDOFF.md)  
**Priority:** highest

**R-ONE-149 | F115-117 Logarithmic onset**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, symbolic dynamics. Under 114 at β=5/6+3^(−k), integer k≥3, λ^(k−1)(λ−1)=1. As β approaches 5/6 from above λ−1 is asymptotic to log(k)/k for k=floor(log₃(1/(β−5/6))). Two ones give λ^−1+λ^−k=1. Intermediate residual powers below one verify greedy order. Writing x=λ−1 gives (k−1)log(1+x)=−log x, bracketing by (1±ε)log k/k and adjacent k gives asymptotic.  
**Artifacts:** REVIEW.tsv:149 · RESULTS_INDEX.md:L895 (FOUR) REPORT.md F115-117, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 29 (HANDOFF.md)  
**Priority:** high

**R-ONE-150 | F115-118 Slow endpoint test**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Outside SAM, symbolic dynamics. At β=5/6 strict bracket comparison waited for second greedy one and was interrupted. Replaced with inclusive comparisons in 119. Local control_outcome absent. Equality at the endpoint cannot resolve by strict comparison. See REPORT.md:771 and 119 for replacement.  
**Artifacts:** REVIEW.tsv:150 · RESULTS_INDEX.md:L1117 (FOUR) REPORT.md F115-118, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 29 (HANDOFF.md)  
**Priority:** medium

**R-ONE-151 | F115-164 Bounded lies to a short list**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, ordered search under lies. N≥2 ordered items, integer b≥0 false replies. At sphere bound t (least with NΣ_{j≤b}binom(t,j)≤2^t), binomial median leaves ≤1+floor((2b+1)binom(2b,b)/4^b) items. Pascal splitting makes branch difference per item C(r−1,b−e). Nearest half adds at most maximum divided by 2^r to normalized mass. Increasing b changes summed maxima by fair-binomial central probability via waiting time for success b+1. Telescoping gives (2b+1)C(2b,b)/4^b, then floor. At b=0 finite tail gives strict <2.  
**Artifacts:** REVIEW.tsv:151 · RESULTS_INDEX.md:L577 (FOUR) REPORT.md F115-164, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, outbox.jsonl line 38 (HANDOFF.md)  
**Priority:** highest

**R-ONE-152 | F115-165 Compressed contradiction history**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, ordered search under lies. Under 164, live intervals number ≤2b+1. Count threshold comparisons and split weighted lengths on intervals rather than enumerating N items. Each internal threshold charges exactly one extreme survivor. ≤2b distinct boundaries, deleting dead runs cannot increase count. Constant weights allow multiplication by interval size.  
**Artifacts:** REVIEW.tsv:152 · RESULTS_INDEX.md:L583 (FOUR) REPORT.md F115-165, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, outbox.jsonl line 38 (HANDOFF.md)  
**Priority:** highest

**R-ONE-153 | F115-166 Pair potential closing**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, ordered search under lies. Under 164 on m survivors, nearest half with 2^(−contradictions) contracts the distinct pair mass by 3/4 or better. At m=4,b=8 this yields 45 extra comparisons. Nearest cut imbalance ≤M gives cross product ≥(W²−M²)/4≥P/2. Each cross pair loses half, so 6(3/4)^45<4^−8 by audit.log.  
**Artifacts:** REVIEW.tsv:153 · RESULTS_INDEX.md:L1009 (FOUR) REPORT.md F115-166, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, outbox.jsonl line 38 (HANDOFF.md)  
**Priority:** high

**R-ONE-154 | F115-167 Intermediate cubic bound**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, ordered search under lies. Under 164, nearest-half geometric weights r^e for 0<r<1 contract piecewise cubic-root potential by factor ≤(2+r)/3. Gives 3b+O(√(b log b)) extra questions at m=O(√b). Above p=1/3 cubic decreases. Agreeing maximum leaves rest ratio ≤(1+r)/2, whose square ≤((2+r)/3)^3 by AM-GM applied to 1 and two copies of (1+r)/2. Disagreeing maximum costs r if still heavy, else log derivative numerator (1+2r)p−1≤0. Below third weight contracts directly. Choose 1−r of order sqrt(log b/b) in log ratio.  
**Artifacts:** REVIEW.tsv:154 · RESULTS_INDEX.md:L1015 (FOUR) REPORT.md F115-167, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, outbox.jsonl line 39 (HANDOFF.md)  
**Priority:** high

**R-ONE-155 | F115-168 Pivot and two flanks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, ordered search under lies. For any m≥2 ordered items and b≥0 lies, keep every weight (8/9)^(3e) even beyond budget, split nearest half. Worst comparisons ≤3b+ceil(log_(9/8) m). Normalize by running minimum. If smaller side ≥1/(1+γ+γ²), normalized total cannot rise. Otherwise median flanks start below that bound. Isolating larger X preserves X²(P+Y) or scales by r, opposite cubic scales by ≤r or ≤1/r respectively. Thus larger ≤h/r and smaller ≤h. Crossing half would cost ≥1/8 since tilt ≤1/r and 1/(1+r)<2/3, impossible by 8·81310473<653972032. At deadline each survivor weighs ≥m so only pivot possible.  
**Artifacts:** REVIEW.tsv:155 · RESULTS_INDEX.md:L31 (FOUR) REPORT.md F115-168, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, outbox.jsonl line 40 (HANDOFF.md)  
**Priority:** highest

**R-ONE-156 | F115-169 Exact triples and quadruples**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, ordered search under lies. For thresholds on three items with nonnegative remaining allowances a,b,c worst optimum is a+b+c+2. Four fresh equal allowances b need exactly 3b+2. Middle-consistent answers exhaust one endpoint at unit cost per informative step. Two survivors require sum of allowances plus one, matching total budget minus one. Central four split costs b+1+t then 2(b−t)+1, maximal at t=0.  
**Artifacts:** REVIEW.tsv:156 · RESULTS_INDEX.md:L589 (FOUR) REPORT.md F115-169, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt  
**Priority:** highest

**R-ONE-157 | F115-17 Exact cycle criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, error correction. For signed permutations of d equal balanced trit blocks, one positive leader each after normalization, optimal spacing iff every first-other cycle on every subset has product of negated signs −1. A leader of size two leaves ≥2H−(H−1)>H. For unit changes cancellation along each first edge requires propagation by −s. A consistent cycle alone supports a sub-H witness since removing outsiders retains first edges. Missing leader fails on its unit.  
**Artifacts:** REVIEW.tsv:157 · RESULTS_INDEX.md:L187 (FOUR) REPORT.md F115-17, cycles.py, cycles.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 7 (HANDOFF.md)  
**Priority:** highest

**R-ONE-158 | F115-170 Information bound plus controlled overhead**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, ordered search under lies. Under 164, general upper bound t+3b+O(log(b+1)) for b>0. At N=3^512,b=8 guarantee ≤901, lower bound 875. audit.log brackets sphere threshold at 875 and gives m=4. Applying 169 after resetting allowances costs 26 more. General log overhead follows central coefficient O(4^b/√b) and 168.  
**Artifacts:** REVIEW.tsv:158 · RESULTS_INDEX.md:L595 (FOUR) REPORT.md F115-170, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt  
**Priority:** highest

**R-ONE-159 | F115-171 Worst-branch and local path checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, ordered search under lies. Binomial stage plus 166, all reply paths through five trits b=0..3. At n=512 b=8 local maximal-weight path ended at 875 with one admissible integer. No local control_outcome. FOUR/lies.out and lieaudit.out. lies.txt large row confirms 875 steps and interval peak 17 consistent with 165. Both branches replayed on small instances.  
**Artifacts:** REVIEW.tsv:159 · RESULTS_INDEX.md:L1021 (FOUR) REPORT.md F115-171, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt  
**Priority:** high

**R-ONE-160 | F115-172 Short game and contraction checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, ordered search under lies. All length-six exponent vectors in 0..5, both choices and four ratios checked for 167. Optimal five-item depth 3b+3 for b=0..10 by finite search. No local control_outcome. FOUR/endgame.out. endgame.txt ends 10 33. Four ratios times two outcomes times 6^6 gives 373248 checks. Finite minimax replay agrees. State transitions decrement exactly the contradicted side.  
**Artifacts:** REVIEW.tsv:160 · RESULTS_INDEX.md:L1027 (FOUR) REPORT.md F115-172, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt  
**Priority:** high

**R-ONE-161 | F115-191 Large-list question gap**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** context. Outside SAM, ordered search under lies. For 3^512 ordered readings, adaptive binary thresholds and at most eight lies, the optimum lies in [875,901] by 170. The guaranteed improvement from retaining the exact residual budgets is unresolved. audit.log and 170 bracket the cost. Exploiting remaining allowances requires minimax over reachable residual lists. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:161 · RESULTS_INDEX.md:L1141 (FOUR) REPORT.md F115-191, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt  
**Priority:** medium

**R-ONE-162 | F115-20 Complete census through five**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, error correction. Under 17 all order profiles work through d=4. At five 24480 of 24^5 fail. Direct trit enumeration at d=2,3 gives 2,56 signed designs. Local checks returned no control_outcome. Fixing row zero leaves 24^4 trials at five, each orbit size 24. Parity consistency rejects 1020 representatives giving 24480. replay/cycles.log and cycles.py. Four-row bins sum to 1296.  
**Artifacts:** REVIEW.tsv:162 · RESULTS_INDEX.md:L661 (FOUR) REPORT.md F115-20, cycles.py, cycles.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 8 (HANDOFF.md)  
**Priority:** high

**R-ONE-163 | F115-21 Optimal unequal trit partition**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, error correction. For n balanced trits and 1≤d≤n signed digit permutations, exact optimal spacing 3^(n−ceil(n/d)). Since d(k−1)<n a unit escapes the top k−1. Split evenly and examine the two earliest changed leaders in common index order. Opposite relative signs make one reinforce, giving at least the smallest leading weight.  
**Artifacts:** REVIEW.tsv:163 · RESULTS_INDEX.md:L199 (FOUR) REPORT.md F115-21, mixed.py, mixed.txt, channels.py, fold.py, samcalc_v3_0.py  
**Priority:** highest

**R-ONE-164 | F115-22 Mixed radices**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, error correction. For d independent centered blocks with odd radices ≥3, optimal signed whole-block order distance is product of radices divided by maximum radix, quadratic recovery below half distance. Lower differences telescope to L_i−1 even with unequal bases. Same two-leader argument as 21, largest block unit bounds all orders. Noise plus centered tail ≤L_i−1 leaves adjacent candidates only. The first differing lower block dominates later differences so opposite cross signs exclude one diagonal per row pair.  
**Artifacts:** REVIEW.tsv:164 · RESULTS_INDEX.md:L205 (FOUR) REPORT.md F115-22, mixed.py, mixed.txt, channels.py, fold.py, samcalc_v3_0.py  
**Priority:** highest

**R-ONE-165 | F115-23 Unequal partition checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, error correction. Seven cases listed in mixed.txt. At n=7,d=4 gap 243 and 34992 corner recoveries. No control_outcome returned for local checks. replay/mixed.log. Seven trits in four blocks give 2187·16 corners and 3^5 from the two-trit leader. Difference box covers every possible pair by independent endpoint choices.  
**Artifacts:** REVIEW.tsv:165 · RESULTS_INDEX.md:L667 (FOUR) REPORT.md F115-23, mixed.py, mixed.txt, channels.py, fold.py, samcalc_v3_0.py  
**Priority:** high

**R-ONE-166 | F115-24 Sharp simultaneous erasure law**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, error correction. For d≥2 cyclic readings of d blocks radix M=3^k, k≥1, worst gap after r=1..d−1 erasures is M^(d−r−1), optimal among signed block orders. Top r slots average r per column. Erase a column’s occurrences there at or below average. For rotations two small readings within r steps differ after scaling by <M^d−1 so agree exactly. Either close the cycle (impossible for nonzero) or spend all r holes in one gap forcing growth ≥M^(d−r−1).  
**Artifacts:** REVIEW.tsv:166 · RESULTS_INDEX.md:L211 (FOUR) REPORT.md F115-24, rotations.py, rotations.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 9 (HANDOFF.md)  
**Priority:** highest

**R-ONE-167 | F115-25 Recover from surviving rotations**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, error correction. For 24 and integer errors strictly under half gap, centered jumps after largest gap recover first error by rounding in O(d) block updates. Removing largest gap leaves jumps ≤r, so (1+M^r)e<R/2 fixes each error increment. Product S≥L gives final error/S strictly below half. One survivor has zero budget.  
**Artifacts:** REVIEW.tsv:167 · RESULTS_INDEX.md:L217 (FOUR) REPORT.md F115-25, rotations.py, rotations.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 9 (HANDOFF.md)  
**Priority:** highest

**R-ONE-168 | F115-26 Cyclic erasure checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, error correction. For each case listed in rotations.txt all differences and all nonempty proper survivor sets at all error corners. At d=6,k=1 484056 recoveries. No control_outcome returned for local checks. replay/rotations.log. Six trits have 729(3^6−2^6−1)=484056 extreme trials counting repeated zeros. Sorted gaps follow 24 and 27 including 728/4=182.  
**Artifacts:** REVIEW.tsv:168 · RESULTS_INDEX.md:L673 (FOUR) REPORT.md F115-26, rotations.py, rotations.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 9 (HANDOFF.md)  
**Priority:** high

**R-ONE-169 | F115-27 Ordinary rotation cost**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, error correction. In 24 without erasures the sharp gap is (M^d−1)/(M+1) for even d and M^(d−1)−(M^(d−2)+1)/(M+1) for odd d. Even recurrence forces (M+1)P≥M^d−1 with alternating equality. Odd sub-H requires alternating nonzeros, hence odd zeros. Adjacent zeros beat +0−+…− lexicographically, otherwise odd many runs of even total length include an even run, whose early termination replaces a minus by zero. Pattern attains bound by summing alternating tail.  
**Artifacts:** REVIEW.tsv:169 · RESULTS_INDEX.md:L679 (FOUR) REPORT.md F115-27, rotations.py, rotations.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 9 (HANDOFF.md)  
**Priority:** high

**R-ONE-170 | F115-28 Universal erasure optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, error correction. Keep leader and wrapped digits positive, negate those between. Worst gap after r arbitrary omissions is M^(d−r−1) for every 0≤r<d with M=3^k. Optimal among signed block permutations. Ascending subset cycle has exactly one wrap satisfying 17. A small nonzero leader needs r saturated successors by place value, using every large site. Its small predecessor must then be zero with reinforcing next two digits forcing ≥H/M. Remaining small zero sites obey 24 modulo N+1, wrap preserves magnitude.  
**Artifacts:** REVIEW.tsv:170 · RESULTS_INDEX.md:L37 (FOUR) REPORT.md F115-28, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, outbox.jsonl line 10 (HANDOFF.md)  
**Priority:** highest

**R-ONE-171 | F115-59 Mask checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, error correction. Every cyclic survivor mask up to rotation for d=2..8,k=1 and 2..4,k=2 matched direct signed dot products. Seven of 35 classes below H at eight trits. Local control_outcome absent. replay/mask.log. Binary necklaces at eight total (256+16+8+8)/8=36 including empty. 35 nonempty and seven strict.  
**Artifacts:** REVIEW.tsv:171 · RESULTS_INDEX.md:L769 (FOUR) REPORT.md F115-59, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, outbox.jsonl line 15 (HANDOFF.md)  
**Priority:** high

**R-ONE-172 | F115-60 Count every explanation**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, discrete inverse problems. Signed readings with individual integer bands, omitted sites allowed. Four-trit gross example gives counts 0,1,0,6,74 by number of misses. replay/ledger.log. 999 always misses. Four single-trit signed readings are permutations, each ordinary width-three band hits three words. Nine total hits equal 3+6 with the unique triple intersection, giving 74 all-misses.  
**Artifacts:** REVIEW.tsv:172 · RESULTS_INDEX.md:L85 (FOUR) REPORT.md F115-60, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** highest

**R-ONE-173 | F115-61 Band inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, discrete inverse problems. For F115-36 signed orders an inclusive integer reading band maps to at most three anti-periodic coordinate intervals per observation. Fixed leading value v reverses the contiguous H-block about Hv. Interior blocks stay complete, only two endpoints can split. A singleton band pulls back to one point.  
**Artifacts:** REVIEW.tsv:173 · RESULTS_INDEX.md:L295 (FOUR) REPORT.md F115-61, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** highest

**R-ONE-174 | F115-62 Reflected paths**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, discrete inverse problems. On n balanced trits, interval tests in anti-periodic coordinates give a bijection between words and reflected paths after two turns of half-integer cut refinement. Doubled affine translations vanish mod 2R. N²−1=(N−1)R divisible by 2R closes two turns. Inverse branch chain with reflection contracts by 1/N. Fixed point solves (N+1)T=R·word hence integral and never on an odd cut.  
**Artifacts:** REVIEW.tsv:174 · RESULTS_INDEX.md:L301 (FOUR) REPORT.md F115-62, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** highest

**R-ONE-175 | F115-63 One packed mismatch polynomial**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, discrete inverse problems. Under 62, d signed observations, z=3^(n+1) separates all mismatch counts in O(n(n+d)^2) integer updates. Minimum-cost paths give nearest words. For fixed terminal interior point and labels inverse path is unique. ≤3^n paths per entry prevent base 3^(n+1) carries. Three monotone branches give linear edges, times starts and layers yields stated cost. Equal-cost suffixes preserve prefix order.  
**Artifacts:** REVIEW.tsv:175 · RESULTS_INDEX.md:L307 (FOUR) REPORT.md F115-63, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** highest

**R-ONE-176 | F115-64 Insufficient cut refinement**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Outside SAM, discrete inverse problems. One turn retained only five paths for n=2 with no tests. Corrected by 62. Local assertion returned no control_outcome. At N=9, −21+20=−1. One turn misses this cut. Two turns close by 62. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:176 · RESULTS_INDEX.md:L1105 (FOUR) REPORT.md F115-64, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, ledger_initial.py, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** medium

**R-ONE-177 | F115-65 Exact 96-trit histogram**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, discrete inverse problems. Alternating experiment in 79. Graph count at 96 trits with 959 cells at peak accounts for every word. All 372 short cases matched direct lookup. Local checks returned no control_outcome. audit.py and audit.log independently sum testledger.txt final row, first positive at 47, width 959. Short cases use direct enumeration instead of reflected closure.  
**Artifacts:** REVIEW.tsv:177 · RESULTS_INDEX.md:L775 (FOUR) REPORT.md F115-65, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** high

**R-ONE-178 | F115-66 All ambiguous pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, discrete inverse problems. Signed single-trit rotations and individual distance thresholds admit exact unordered pair counting by reflected paths weighted by 3−|x| per difference digit x. Each labeled path of 62 now has independent digit multiplicities 1,2,3,2,1. Removing N diagonal choices and dividing by reversal of ordered pairs works also with no tests, giving N(N−1)/2.  
**Artifacts:** REVIEW.tsv:178 · RESULTS_INDEX.md:L313 (FOUR) REPORT.md F115-66, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, outbox.jsonl line 18 (HANDOFF.md)  
**Priority:** highest

**R-ONE-179 | F115-67 Polynomial mask distance**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, discrete inverse problems. For 57 the grouped difference graph decides a candidate gap in O(p² log(p+1)) integer operations for p survivors. Binary search takes O(dk) decisions. Taking 58’s allowed patterns, each grouped affine map translates doubled endpoints by multiples of 2R. Product N preserves 62 closure. Two reachability masks separate all-zero paths. Constant choices per layer and O(p) cuts give O(p² log(p+1)) including sorting. Threshold inclusion is monotone.  
**Artifacts:** REVIEW.tsv:179 · RESULTS_INDEX.md:L319 (FOUR) REPORT.md F115-67, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, outbox.jsonl line 16 (HANDOFF.md)  
**Priority:** highest

**R-ONE-180 | F115-68 Graph comparisons**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, discrete inverse problems. Every ordered gap composition of totals 2..11 at k=1,2 matched 58. Random threshold pair counts through n=5 matched explicit pairs. Local control_outcome absent. replay/testsep.log. Composition count per radix Σ2^(n−1)=2046 for n=2..11. Pair oracle counts directly without contracting paths and checks threshold inclusivity.  
**Artifacts:** REVIEW.tsv:180 · RESULTS_INDEX.md:L781 (FOUR) REPORT.md F115-68, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, outbox.jsonl line 16 (HANDOFF.md)  
**Priority:** high

**R-ONE-181 | F115-69 Carry detection by bounded sums**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAMcalc composition, carry detection. For arbitrary integer combinations of equal-length balanced trit words, signed cyclic channel totals all fit the original width iff every raw column fits. Four-trit example detects hidden −2. By 70 with M=3 legal peak ≤H+J and illegal ≥2H−J=H+J+1. Third row on (1,0,−2,1) gives −54−9+3=−60. replay/carries.log.  
**Artifacts:** REVIEW.tsv:181 · RESULTS_INDEX.md:L91 (FOUR) REPORT.md F115-69, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, carries.py, carries.txt, outbox.jsonl line 19 (HANDOFF.md)  
**Priority:** highest

**R-ONE-182 | F115-70 Sharp reading count and amplitude bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAMcalc composition, carry detection. F115-17 designs with odd M, H=M^(d−1), J=(H−1)/(M−1) and nonzero integer vector of peak v give reading peak between vH−(v−1)J and v(H+J). Minimum d signed range tests. Restrict 17 to peak indices. Some first peak reinforces, its weight exceeds the entire later sum. Earlier nonleaders cost ≤(v−1)J. A lone peak needs no reinforcement. At first overflow lower bound exceeds legal ceiling by one. Unled coordinate alone at first overflow costs ≤(M+1)H/(2M) for d≥2.  
**Artifacts:** REVIEW.tsv:182 · RESULTS_INDEX.md:L325 (FOUR) REPORT.md F115-70, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, carries.py, carries.txt, outbox.jsonl line 19 (HANDOFF.md)  
**Priority:** highest

**R-ONE-183 | F115-71 Exact compatible-pair counts**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAMcalc composition, carry detection. F115-17 ternary designs have (7^d−3^d)/2 unordered distinct compatible pairs at half range, 2d·3^(d−1) at first contact H. Exclude two opposite pairs per column then remove diagonal and divide by two. At H two changed unit sites force strict reinforcement by 17. One site gives two adjacent unordered choices times 3^(d−1). Both formulas give two at d=1.  
**Artifacts:** REVIEW.tsv:183 · RESULTS_INDEX.md:L331 (FOUR) REPORT.md F115-71, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, carries.py, carries.txt, outbox.jsonl line 19 (HANDOFF.md)  
**Priority:** highest

**R-ONE-184 | F115-72 Carry checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. SAMcalc composition, carry detection. Raw columns through d=6,M=3 and d=4,M=9 with v≤floor(M/2)+2. Pair counts through ten at half range and even lengths 4..12 at H. Local control_outcome absent. replay/carries.log and replay/testsep.log. Enumeration boxes have 7^d−1 or 13^d−1 nonzero columns. Independent count (282475249−59049)/2=141208100 at ten.  
**Artifacts:** REVIEW.tsv:184 · RESULTS_INDEX.md:L787 (FOUR) REPORT.md F115-72, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, carries.py, carries.txt, outbox.jsonl line 19 (HANDOFF.md)  
**Priority:** high

**R-ONE-185 | F115-73 Erased Latin power sums**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, erasure coding. For simultaneous equal-block design and p≥1, sharp surviving pth power sum Σ M^(pj) for j=0..d−r−1. Full-data bound by averaging. Four trits after one loss improve from 91 to 99 squared via 76. Apply 28-type simultaneous guarantee to removal of k−1 largest readings, bounding each order statistic. Latin unit column achieves every bound. Full-power column average is fixed by row permutations. 81+9+1=91.  
**Artifacts:** REVIEW.tsv:185 · RESULTS_INDEX.md:L793 (FOUR) REPORT.md F115-73, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 20 (HANDOFF.md)  
**Priority:** high

**R-ONE-186 | F115-74 Four-trit sign search**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, erasure coding. For stated four rows of unsigned weights, 336 of 512 normalized signings achieved 99 surviving squared distance. Direct SAMcalc check on winner. No control_outcome returned locally. replay/energy.log. Nine free signs after normalization. Frequencies total 512. Winner column with weights 9,3,9,3 leaves 99 after largest deletion, matching exhaustive lower check.  
**Artifacts:** REVIEW.tsv:186 · RESULTS_INDEX.md:L799 (FOUR) REPORT.md F115-74, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 20 (HANDOFF.md)  
**Priority:** high

**R-ONE-187 | F115-75 Lower rank imbalance**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Outside SAM, erasure coding. At six trits nonrotated lower ranks gave 6885 against intended 8181, corrected by cyclic balance. Local control_outcome absent. Unbalanced lower powers permit cheaper unit columns. Parent paired_initial.txt 6885 vs cyclic paired.txt 8181. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:187 · RESULTS_INDEX.md:L805 (FOUR) REPORT.md F115-75, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 20 (HANDOFF.md)  
**Priority:** high

**R-ONE-188 | F115-76 Grouped erasure theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, erasure coding. d=tm balanced radix M blocks, t,m≥2, t−1 erasures. For p≥1 with Q=M^p≥h=d−t the sharp minimum surviving power sum is Q^h+t Σ Q^j over h−m+1..h−1. Grouped construction also attains max norm M^h. Top t slots force exact balance or a unit costs ≤(h+1)Q^(h−1)<E. Average m rank-t columns after deleting other high slots. mh=d(m−1) fills at most m−1 full lower ranks. For grouped rows E≤2W^p by geometric sum, complementary survivors suffice by Jensen. Lone active group with one unit leader has reverse magnitude ≥M^((t−1)(m−1)) by dominance or pure unit, filling lower ranks. Avoiding pairs in multiple groups consumes 2 floor(t/2) deletions so exactly two odd-copy groups remain. Each large leader gives ≥W. Against a pure unit, large and small give ≥(3−2/M)W combined, sufficient by Jensen. Two pure units reinforce one extra row by opposite signs and t remaining terms pay the tail since (M−1)^p≥Q/(Q−1). Unit in one group with t−1 copies erased attains equality. Max bound uses same cases without Q restriction.  
**Artifacts:** REVIEW.tsv:188 · RESULTS_INDEX.md:L97 (FOUR) REPORT.md F115-76, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 21 (HANDOFF.md)  
**Priority:** highest

**R-ONE-189 | F115-77 Grouped distance checks**  
**Status:** Unconditional  
**Summary & key equation(s):** checked. Outside SAM, erasure coding. All nonzero differences up to sign for eight t,m,k cases. At t=3,m=3,k=1 observed squared gap 728271. No local control_outcome. grouped.py check loops through one sign per nonzero vector, retaining h+1 smallest. grouped.txt eight rows. At t=m=3, 9^6+3(9^4+9^5)=728271. At t=5,m=2, 9^5+5·9^4=91854.  
**Artifacts:** REVIEW.tsv:189 · RESULTS_INDEX.md:L811 (FOUR) REPORT.md F115-77, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 21 (HANDOFF.md)  
**Priority:** high

**R-ONE-190 | F115-78 First-power controls**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** context. Outside SAM, erasure coding. Outside 76 for M=3,m=2,p=1, t=4 yields 174 vs 189, t=5 yields 506 vs 648. Optimality there open. No control_outcome for local comparisons. grouped.txt rows 5,8 have Q<h, so the complementary pair estimate cannot cover the target. No control_outcome returned.  
**Artifacts:** REVIEW.tsv:190 · RESULTS_INDEX.md:L817 (FOUR) REPORT.md F115-78, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 21 (HANDOFF.md)  
**Priority:** high


**R-ONE-191 | Scalar entropy deficit**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-53, mutual information is log M minus scalar detector entropy. See C1 for the input law and Rényi extension.  
**Artifacts:** CONNECTIONS.md C1, REVIEW.tsv rows 21–25 and 47–50, TWO/delayed.out.  
**Priority:** highest

**R-ONE-192 | Odd-radix compatible pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** F115-17 designs at radix 2u+1 have M²−u(u+1) ordered legal pairs per site.  
**Artifacts:** CONNECTIONS.md C2, REVIEW.tsv rows 157 and 181–184, replay/carries.log.  
**Priority:** high

**R-ONE-193 | Replay faults and transfer boundary**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Import fixed, metadata-only invocation missing parent index. Clock distance and power-sum objectives differ. No control_outcome returned for local diagnostics or ordinary native replays.  
**Artifacts:** REPORT.md coverage and reproduction, replay/ledger.err, replay/ledger.log, TWO/record_check.err, CONNECTIONS.md C3–C4.  
**Priority:** medium
