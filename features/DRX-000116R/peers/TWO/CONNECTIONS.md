# Connections
* ONE-266–269 and THREE-15–19 use the same residual load kernel K(d)=(2b+1−2|d|)₊. Boundary discounts count unused endpoint allowances. Periodic and finite versions differ in missing neighbors. Unknown step adds rate coding, so ordered capacity alone cannot price the clock. Can the ordered harmonic optimizer quantify the next rate overhead?
* ONE-271/272 crossover derivation in REPORT.md uses shared parent cell counts. A direct prediction is CDF (1−exp(−2cu))/(1−exp(−2c)) at 0<u<1 for fixed c≠0. Compare with the law of exact durations only after imposing both end failures. Ordinary survival weights do not impose them.
* THREE-98 and THREE-115–120 separate binary from M≥3 fixed alphabets. Extreme trajectories always emit one adjacent error, while typical digits emit d. The resulting coefficient d−1 vanishes at M=2. The 2/M boundary contraction also disappears there, so substitution into the grouped proof fails. Compare the modulus approach with binary replacement.
* ONE-60 and THREE-66 both split uncertainty at actual threshold changes. The former uses monotone real lifts and signed comparison, the latter uses integer jump cover and a reflected trace. The trace counts a fixed point only after including the hole convention. No transfer of continuous area to integer counts is assumed.
## Exactly one jump bit per independent table bit
Combine FOUR-453,454,456 and 212. At q=21k impose the specified filled interval edit and the positive table. The following proof uses the two isolated lag bands from FOUR-454. It also establishes that the 2k−1 selected binary outputs range independently over their entire cube.

Take either profile. Use as reference its value at the assignment with all signs positive. Write Δ for subtraction of this reference. Since the difference of the two tracks' overlaps is fixed, both give the same ΔC. In the notation of FOUR-454 this is ΔC_Z/4. Similarly ΔD_j=2ΔC_j−ΔC_(j−1)−ΔC_(j+1) for the jump autocorrelation. Retain only the parity of ΔD at
     
    3k+1 ≤ j < 4k,       7k ≤ j < 8k.

There are two zero initial ΔC values at 3k,3k+1 (the first square coefficient is always one), and at 7k−1,7k (the preceding band ends at 5k−1). The recurrence ΔC_(j+1)=ΔD_j+ΔC_(j−1) modulo two therefore recovers the needed overlap parities. For k=1 the first list is empty.

Normalize the reflection so a₀=1 and let a_i=1−2u_i, b_i=1−2v_i. Use U,V for their bit polynomials, U* for reversal in k slots and H=1+z+…+z^(k−1). In the first k positions of the square band starting at 3k+1 the overlap difference is
     
    −((H−2U)²−H²)/4 = HU−U².

Modulo two this is prefix sums of u plus U(z²). Thus each coefficient at i>0 gives u_i by XORing off the previous prefix and, for even i, u_(i/2). In the cross band starting at 7k+1 the first k differences are

    ((H−2U*)(H−2V)−H²)/2 = −H(U*+V)+2U*V.

First differencing modulo two and removing U* gives v. This triangular binary map is invertible and requires O(k) bit operations after extraction, counting each indexed bit access as one. No shorter fixed binary report can identify 2^(2k−1) possibilities. This uses jump parities, not a claim of fewer original MSE samples. With a noisy complete half-profile, FOUR-212 ensures each selected inverse entry rounds correctly even at 1/32 sup error because the finite row bounds are strict. The half-profile input can also use FOUR-217's constrained rounding below 1/26. The reference is exact.

four/parity_band.py recomputed both jump arrays using 3.1 convolution on the same assignments as FOUR-455. four/parity_band.out gives k, number of bits read, and successful track count. All 688 checks passed, including both tracks at k=512. four/parity_scan.py also passed all 688 cases end to end from the exact half-profile through inversion and parity extraction (four/parity_scan.out). It uses direct sampling_error for k≤2 and the exact forward transform thereafter. The 1/32 noise guarantee follows from the real inverse row norm. This exact-input replay does not exercise noisy inversion.

FOUR-396 endpoint window repair is proved in REPORT.md. endpoint.py initially skipped zero but admitted u=−1 at the extraneous D=1 boundary s=p. Filtering to unit representatives 1≤u<p fixes the test and changes no estimates. FOUR-395's independent coarser cylinder proof needs no change.

FOUR-213 and FOUR-339 both reduce a dilation to a gcd condition. In the inverse, the preimages give parity-dependent fixed rows. In the forward map, the same multiplicity fixes the d²/N scaling. The small cases in four/pulse_writer.out check the forward reduction. They give no independent check of the inverse norm. Can a future compilation preserve error budgets through both reductions without expanding the ring?

FOUR-94–100 and FOUR-453–456 expose different binary readouts after scan inversion. A union over masks helps the first because the same parity label has many affine sign images. For the second no mask enumeration is needed, since subtraction of a reference makes two isolated bands triangular modulo two. A useful question is which other fixed edits have that separation. The factor of four must be divided out before reducing the signed correlation identities.

### Sharp noise threshold for the selected parity reader
For the fixed edit in FOUR-453–456, let M be the largest absolute row sum of the real inverse from unscaled MSE to the selected jump entries. For independent nearest-integer rounding followed by the binary decoder, the sharp open sup-error radius is 1/(2M). Below this radius each retained integer is correct. Just above it, choose signs matching a maximizing row. Its error exceeds one half while every error is still below one. At least one parity flips, and the binary map is bijective, so the message changes. This concerns the specified reader. It does not bound a reader using the remaining entries.

four/parity_noise.py used SAMcalc 3.1 sampling_error and exact rational inversion. Both signs of each selected row's worst perturbation at 1/32 passed for both tracks of every assignment at k=1,2 (16 and 192 tests). The sharp open radii were 8/135 and 468/11587 respectively. The all-positive reference on Y decoded incorrectly at 334/5625 and 58617/1448375 respectively, each 1.002 times the corresponding threshold. See four/parity_noise.out. No control_outcome returned.

## Intermediate known-weight decoder at a smaller radius
Under FOUR-02,05,210,217 any binary q-ring of known weight w up to complement admits exact jump recovery at sup MSE error **at most √2/30**. For FOUR-453 either identified track has known weight 2k or 5k, so the parity decoder applies afterward. This sufficient bound uses more constraints than independent rounding.

Divide fixed entries of the folded jumps by two. The resulting integer array a satisfies Σa_i=0 and Σi(q−i)a_i=−w(q−w) by the size-one formula. Full squared Euclidean distance charges twice each squared change, four times at fixed sites. Below eight, only a +1,−1 exchange could preserve the sum nontrivially. Strict increase of i(q−i) through q/2 excludes this exchange. Thus distance is at least √8. By FOUR-05 spectral errors are at most 30 times sup noise with zero frequency exact. Parseval gives full squared error ≤2(q−1)/q<2. Therefore exactly one feasible grid point lies within distance strictly below √2.

Round normalized coordinates to nearest and let t_i be their absolute rounding distances. Since Σt_i²<1, at most 15 exceed 1/4. True corrections change at most three entries to the other neighboring integer, each costing at least 1/4 in normalized squared error. At most one changed site has t_i≤1/4 since two would cost 2(3/4)²>1. Enumerate subsets of up to three of the 15 sites. The sum fixes any remaining correction sign, the moment fixes its index by a quadratic equation. Check the full error bound. This costs at most 576 subset tests, linear work after inversion.

four/weight_noise.py and four/weight_noise.out replayed all 208 signed perturbations at 0.04714, recovering every jump and message including 128 targeted nearest-rounding failures. The first assertion caught missing doubling of the normalized zero entry on return. Restoring it passed every case. No control_outcome returned.

## Three coordinates replace the quadratic edit table
FOUR-10 and FOUR-13 (FOUR/REPORT.md lines 111–125,131–136) already prove the stronger open radius √(8+√2)/60 given exact E(1), including known binary weight. The improvement here concerns the search, not that radius. It supersedes the 576-subset method above for this application.

Use the parent inverse with exact E(1) inserted. Normalize fixed coordinates as above. The squared normalized error is below (8+√2)/8 < 6/5 by Parseval. Take the three largest distances to nearest integers (all if fewer). **At most one other coordinate needs correction.** Indeed, if two outside require changes, let t be the larger of their distances to nearest. The three retained coordinates each cost at least t² regardless of the answer. The two omitted changes each cost at least (1−t)². But

    3t² + 2(1−t)² = 6/5 + 5(t−2/5)².

No edit has size two since that would cost at least 9/4. Try −1,0,1 on the selected coordinates, giving at most 27 trials. For each, the exact sum determines the remaining edit sign or its absence. The exact size-one moment fixes its index by strict monotonicity of j(q−j) on the folded interval. Check the exact forward residual as in FOUR-13. Uniqueness uses FOUR-10. Thus candidate generation is linear after inversion and requires no pair index. The forward checks can use one baseline transform plus at most four changed columns per trial. The direct replay uses dense forward checks.

four/known_three.py with SAMcalc 3.1 reproduced all 7020 FOUR-13 cases, lengths 2 through 9 at noise ±0.0511 on sizes other than one. See four/known_three.out. The intermediate cutoff version four/known_short.py retained up to 22 coordinates and gave identical counts. No control_outcome returned.

### Eight trials and at most two candidates
Use the same exact E(1) and strict noise promise √(8+√2)/60 as FOUR-13. THREE independently confirmed FOUR-10 and FOUR-13 in its handoff at 2564 seconds. The following tightening uses the later inverse norm from FOUR-212.

Each inverse entry error is below 16√(8+√2)/60 < 1, including after normalization. Therefore a changed entry can only go to the other adjacent integer in the direction of the real residual. Exact integers cannot change. The three selected coordinates now require only **eight subsets**, each completed by the moment and sum as above. This replaces the 27-trial version.

Furthermore at most **two distinct candidates** pass the squared full-distance filter <59/25. Any two feasible sum-and-moment grid points have squared distance at least eight by the exchange argument. If three candidates existed, their summed squared distances to the inverse would be at least the sum of pairwise squared distances divided by three, by subtracting their centroid. This is at least eight, whereas 3·59/25<8. The true point passes since (8+√2)/4<59/25. With two survivors, evaluate their forward difference at each size using only their at most eight changed coordinates. FOUR-10 guarantees a separating size at twice the promised radius or greater. One exact forward row for either candidate there determines which fits the noisy observation. Hence only linear additional arithmetic after the real inverse is needed, without a full forward transform. This last evaluation rule assumes the noise promise.

four/known_eight.py uses the simpler full residual checks on at most two candidates, asserting the candidate cap on the same 7020 FOUR-13 cases. Its output four/known_eight.out matches four/known_three.out exactly. The one-row selection follows analytically from separation. No control_outcome returned.

## Why the common-shift exception needs a different suffix
FOUR's handoff at 2603 seconds (../FOUR/THREE/exception.log) separates the two displacement models. I checked the suffix independently with motion_check.py by enumerating every weakly ordered cut list on the surviving ranks. Sorting a report to a yes prefix minimizes Hamming distance to every truthful prefix simultaneously. A reported bin thus retains its own ranks unchanged and only the fresh ranks of adjacent bins as spent. For pruning, each fresh rank needs its honest transcript plus at least one distinct transcript per remaining nonempty round by flipping the first bit there. Spent ranks need one. This is a necessary bound even for adaptive later rounds.

With bins (5,6,2,2), motion_check.out gives fresh capacities 17,16,16,15 with zero or one spent rank on each flank. On 18 ranks at radius eight, consider apparent ranks 8 and 9 under common shift. Each alone corresponds to 17 consecutive true ranks. Their two truthful reports must differ, since their union covers all 18. One differing bit would admit the missing endpoint as spent with 17 fresh, also impossible. Both thresholds must therefore equal 9. On 19 ranks the same argument for apparent ranks 9 and 10 would force both to equal 10 as well, a contradiction. Under common motion at (9,9), unequal answers consume the flip, and 18 spent fit in 120 suffix transcripts. Under independent motion a mixed report leaves ranks 1 through 16 fresh with both endpoints spent, exceeding 15. Ignoring the tests attains 17.

Seven sharp singles instead give 12 in all four entries. This preserves the scope of THREE-167 and the independent-motion window proofs in THREE-169–185. The obstruction depends on the suffix losing capacity at its first spent endpoint. No control_outcome returned.

## Unique optimal allocation for the separating suffix
FOUR's 2647-second handoff gives a family of exceptions to extending THREE-167. The following refinement covers spent ends a,c from zero through four and proves uniqueness of the fresh allocation. For suffix bins (M,6,2,2), M≥4, with one reversal, the unique maximum vector is
     
    (3+[a=0], 3, …, 3, 3+[c=0]).

Thus capacity is 3M+[a=0]+[c=0]. Uniqueness concerns fresh bin sizes. It does not constrain every later threshold.

The independent cut enumeration in motion_family.py gives the (6,2,2) table in motion_family.out lines 1–5, agreeing with ../FOUR/THREE/sixbins.log. Since 24 suffix transcripts accommodate exterior spent ranks and neighboring arrivals at empty bins, THREE-126 equation (20) uses a and c as outside neighbors. A four needs either a zero opposite a neighbor of at most three or two neighboring ones. A three fails only between two fours. The displayed vector works because M≥4.

Charge each four to an adjacent internal bin of size ≤1 if possible, otherwise to an exterior zero. Each internal bin absorbs at most two charges and loses at least two relative to three. Thus equality forbids internal zeros and twos, and every internal one must absorb two charges. Such a one must sit between two fours. The outer neighbors are zero or one. An exterior zero would lose its free bonus because the adjacent four is already charged inward. Internal zeros were excluded. Thus at equality both outer neighbors are ones. Neither can be internal since the intervening four already spent its sole charge on the middle one. Hence the triple would be the entire path, impossible for M≥4. This leaves only threes and the claimed boundary fours.

The same enumeration checked all 25 endpoint pairs at each M=2 through 6. At M=3 with a=c=1 both (3,3,3) and (4,1,4) attain nine. With a=c=0 the maximum is ten rather than eleven. The boundary explains both the uniqueness and capacity restrictions. No control_outcome returned.

### Direct check of the one-reading decision
four/known_one.py implements the sparse forward difference of the two candidate jumps. For each size m and lag i>0 the scaled coefficient is −r(q−r)(2−[2i=q]) for r=mi mod q. Select m maximizing the absolute difference. The program certifies the separation by exact squaring and compares the observation to just the first candidate's predicted value there. This requires the promised noise bound.

The full decoder passed the 7020 cases in four/known_one.out. To exercise the two-input decision separately, I supplied the FOUR-11 length-13 words on {0,1,6} and {0,1,3} directly to the selector as jump candidates. They have full squared spacing eight. Both true words, both list orders and 32 perturbation corners at ±0.0511 with size one exact gave 128 correct decisions. This forced test does not claim both candidates survive the preceding energy filter. The earlier full-residual decoder remains a comparison. No control_outcome returned.

FOUR handoff 2749 seconds, ../FOUR/CONNECTIONS.md final grouped-motion argument and ../FOUR/THREE/group_test.log. With labeled tests and one shift per group the necessary local resource is a pair in one group or any triple. Two singleton groups can independently realize the mixed answer on the intersection, hence the spent endpoints obstruction of motion.md. Conversely the only way to retain extremes 2d+1 apart is disagreement in a common pair, exhausting the flip. If P counts available same-group pairs and O counts odd groups the maximum gain is P+floor(O/3). At 9,9,10,10 both equal-threshold pairs must stay intact, and merging those two groups or leaving them separate gives exactly two of fifteen partitions. This is shared evidence. No inference about unlabeled count-only messages follows from the pair test.

## Minimum report alphabet for grouped drift
Combining FOUR's grouped-motion extension with THREE-174's message question gives an exact alphabet. Take a fixed ordered sharp suffix as in THREE-126 with H count transcripts and one shared reversal. Suppose m=F(0,0)=2d+1 and F(1,1)=m−2. Write q for the number of drifting threshold tests, with one unknown integer shift in [−d,d] per group of labeled tests. For any feasible N=m+J ranks, J≥0, the minimum number of distinct first messages over designs and deterministic encoders of the raw response is

    J+1 + ceil(max(0,3J−q)/(H−m)).

The encoder does not know the shifts. Here F(1,0)=F(0,1)=m−1 by unit replacement and symmetry. H≥2m by transcript disjointness.

For each apparent rank d+i, 0≤i≤J, allow a common shift across all groups. Its truthful response is possible with all m true ranks in [i,i+m−1]. Thus J+1 distinct messages are mandatory. No such message can include even one spent rank outside its interval. Adjacent responses must differ in at least two bits, else the missing endpoint can be added at cost one. The number of differing bits is the number of tests at that boundary. If exactly two are present, they must share a shift, since otherwise their mixed report leaves m−1 fresh between two spent by the grouped-motion argument. At least p=max(0,3J−q) boundaries have exactly two copies. Each gives a mixed response obtainable by a single reversal from either adjacent truthful response. Its survivors therefore include an interval of m+1 ranks, which excludes all central messages. If one message combines these witnesses from r different boundaries their union has at least m+r ranks by distinct starts. Even with no further errors H bounds that number.

For attainment there are at least p disjoint same-group pairs by the necessity argument. Number boundaries by i=1,…,J with nominal cut d+i. Put p such pairs at consecutive initial boundaries and arbitrary triples at the remaining boundaries. Ignore any surplus. When all pairs agree, count the affirmative pairs and affirmative triple majorities. At true rank x every boundary at or below x−d votes yes and every one above x+d votes no, even with a flip. Thus count i implies x in [i,i+m−1], safe as fresh. When a pair disagrees the reversal is exhausted. Delete the disagreeing pair and let c count affirmative remaining votes. Its unknown vote leaves x in [c,c+m]. If its boundary number is i=c+1 (numbering from one), send the bucket of i in consecutive groups of H−m pairs. Each bucket covers at most H spent ranks, searchable by successive ordered splits. Otherwise the boundary c+1 is present. If its vote is yes, x≥c+1 so send center c+1. If no, x≤c+m−1 so send center c. Thus a flip at a faraway pair does not require reporting that pair. This proves attainment.

Independent check label_check.py allowed even uncoupled displacements except within locked pairs at m=17,d=8,H=120. All rank and fault cases for five small pair/triple inventories passed containment and alphabet counts (label_check.out). These tests exercise the single-bucket case. The proof handles arbitrary bucket counts. No control_outcome returned.

## Fixed layout and the cost of discarding test identities
Keep the preceding exceptional suffix and fix one locked pair or one triple at every central boundary d+i, 1≤i≤J, without other tests. Let S be the indices of the pairs. The exact minimum number of messages is J+1 plus the smallest number of parts partitioning S such that each part T satisfies

    |union over i in T of [i−1,i+m−1]| ≤ H

with integer endpoints included. For sorted i₁,…,i_r this cost is m+1 plus Σ min(m+1,i_(j+1)−i_j). The last interval has the rightmost endpoint, giving the increment directly. The mixed witness for each pair gives necessity by assigning its message to that index. Conversely use the preceding vote rule and send the part containing the ambiguous pair whenever its index equals c+1. Even disconnected unions are searchable in their induced order because every survivor has spent the reversal. This proves sufficiency without assuming that optimal parts are consecutive.

Consequently p pairs always require between ceil(p/(H−m)) and ceil(p/floor(H/(m+1))) additional messages. The lower bound is attained by adjacent pairs. The upper bound follows by grouping any floor(H/(m+1)) pairs together and is attained when at least m triples separate successive pairs, making their witness intervals disjoint.

For FOUR's interleaving example (../FOUR/interleaving), orders (2,3,3) and (3,2,3) both need exactly five messages with a labeled encoder. Only the former works with a raw total count. The distinction is which answers the encoder can inspect. fixed_labels.py tested all eight length-three orders at m=17,H=120, allowing independent displacement except within each locked pair. fixed_labels.out records 16578 report and fault cases for (3,2,3). No control_outcome returned.

FOUR's seven-pair example (2919-second handoff) realizes both extremes with J=109, m=17, H=120, 320 tests. Seven consecutive pair indices cover 24 ranks, since the first interval has 18 and each later one adds one. The original count of 23 missed the inclusive endpoint. One extra message suffices. Indices 1,19,…,109 instead cover 126 ranks, so two extra messages are necessary and sufficient. The total alphabet sizes are 111 and 112 respectively.

### Five-free rings with known weight
The same decoder extends to the five-free lattice bound of FOUR-225 with at most four candidates. Suppose 5∤q, binary weight known up to complement and MSE errors strictly below 1/17. Insert exact E(1). The precision allowance of FOUR-240 gives full squared error below 3.12, normalized squared error below 1.56 and every normalized coordinate error below .942. Select the eight largest rounding distances. Two edits outside them would cost at least 8t²+2(1−t)²≥1.6, taking t the larger outside distance. Enumerate at most 256 subsets and complete the unique possible missing edit by sum and moment as before. For n distinct surviving candidates the centroid bound gives 4(n−1)≤sum of squared distances<3.12n. Thus n≤4. FOUR-225 separates any two by at least 2/17 somewhere. At most three tournament comparisons suffice by FOUR-243. The known weight is essential to this argument and need not be supplied in the general FOUR-240 problem.

four/known17.py replayed the five-free portion of the FOUR-13 word and corner cases using exact 3.1 inversion and increased noise ±0.058823. All 6956 passed with singleton lists (four/known17.out). These small cases do not measure worst-case list length. For the fixed multiplication table q=21k, this higher radius applies when k is coprime to five. No control_outcome returned.

FOUR's 2977-second handoff rules out restricting the partition to consecutive parts. At m=17,H=120 the three pair runs 1..43, 61..163 and 181..223 have disjoint interval unions of lengths 60,120,60. The two outer runs share one message and the middle uses another. With only two messages any split within a run duplicates at least 17 ranks across parts, exceeding total capacity 240. A consecutive split at either gap places 180 in one message. Thus the nonconsecutive partition is necessary for the optimum here. This deduction uses the supplied run positions, independently of FOUR's partition code.

### Four is sharp for the arithmetic filters alone
At q=68 and weight 34, set the normalized fixed zero coordinate to 2, put −1 at lag 8 and +1 at lag 9, and put −1 at each lag of one of the pairs (1,30), (2,25), (3,22), (10,11). All remaining entries vanish. Each pair contributes moment −1207 since the squares of the distances from 34 sum to 1105. The change from 8 to 9 restores 51, giving −1156 as required. The four points have pairwise squared full distance eight. Their centroid gives eight fractional distances of 1/4 and squared full distance three to each point.

four/four_filter.py formed the centroid scan and applied the SAMcalc 3.1 exact inverse. All four survived the known-weight lattice filters. Their forward residuals in four/four_filter.out exceed 1/17, so this is a tightness example for the relaxed list stage only. A sharper promised-input bound would need information beyond these arithmetic filters.

FOUR's 3047-second handoff extends this obstruction to strong NP-completeness when M varies. In the stated 3-PARTITION reduction w_i=8M+3a_i−B lies strictly between 6M and 12M because B≤M and B/4<a_i<B/2. The sum of pair-run lengths plus separating triples is kH−3km+(3k−1)m=kH−m. At total load kH each of k parts must be full and no run can split. Three loads sum to 24M exactly when the three original integers sum to B. This verifies the reduction using the shared proof in ../FOUR/CONNECTIONS.md, section Why varying the sharp suffix changes the computation. The hard problem fixes the layout and varies M. Optimizing placement still has the explicit alphabet formula.

### A necessary spectral test on the whole list
The preceding four-point configuration is impossible under the noise promise, even when translated by a common vector or embedded at scaled lags. Let B_i be surviving full jumps, c their centroid, x the real inverse estimate. With n survivors, put V=Σ‖B_i−c‖²/n. Since every candidate lies within squared distance 3.12 of x, the centroid identity gives ‖x−c‖²<3.12−V. If B_i is true then ‖Fourier(x−B_i)‖∞<1.77 by FOUR-05 and the precision allowance in FOUR-240. Hence necessarily

    mean_m max(0, |Fourier(B_i−c)(m)|−1.77)² < 3.12−V.

This comparison uses the triangle inequality frequency by frequency and Parseval. It depends only on the candidate differences. In particular four survivors require V≥3. For the four lag pairs at 68 the four left sides exceed 0.2683, 0.4273, 0.3019 and 0.4362 respectively, all above 0.12. four/filter_spectrum.py bounds each cosine by a native 60-trit SAMcalc 3.1 interval and accumulates rational lower bounds in four/filter_spectrum.out. Scaling all lags and the period by the same positive integer only repeats the transform values. A common translation of the four vectors cancels in the differences. Thus no permitted observation can yield these four together on any such five-free length. Other four-point configurations remain open. No control_outcome returned.

### Exact state reduction and approximation
FOUR's handoff at 3140 seconds gives a polynomial-time approximation scheme for the whole message alphabet with an explicit layout. With D=H−m the greedy overhead is at most 1/(2D+4). If this exceeds ε, then H≥3m gives H<3/(4ε), so the exact algorithm takes polynomial time for each fixed ε. A fully polynomial scheme would force the exact answer at ε=1/(2J+2), since the alphabet is integral and ≤2J+1, contradicting the strong hardness reduction unless P=NP.

A smaller exact state follows by opening parts only when used. For each state retain the minimum number ever opened. Fewer opened parts with the same live state dominate because an unused part is always available up to the cap. A part last used at least m positions ago will pay m+1 next time. Remove it if its residual is smaller. Each surviving old part already spent at least m+1, so its residual lies in [m+1,H−m−1]. Only H−2m−1 histogram counts remain. Recent parts have distinct last-use positions in the last m slots. With p pair indices this gives at most

    (H+2)^m · (p+1)^(H−2m−1)

states per layer. As an additional pruning rule, unassigned positions of the global interval union must fit in the combined live and unopened capacity. This lower bound subtracts each global prefix increment only once, even when the construction pays for overlapping intervals in different parts.

histogram.py and histogram_cut.py independently reproduced FOUR's 768 small subset comparisons against brute force and two-part solutions at 189 and 173 paired sites (histogram.out and histogram_cut.out). The larger checks supplied the known feasible cap two. The general algorithm can use the greedy cap. This is a state count improvement, with no timing claim. No control_outcome returned.

ONE-271/272, REVIEW.tsv:49–50. The same bounded remainder controls both moving endpoint laws in REPORT.md §Uniform transition. The normalization cancels exponential growth on the lower-order side. This argument uses survival weights throughout. Does conditioning on exact duration change the endpoint scales?

R-TWO-409 answers the pooled integer version of the exact-duration question by weighting runs by their actual probabilities. Averaging normalized conditional laws with equal weight for each n changes the denominator and is a different operation.

FOUR-240, R-TWO-410. The centroid argument behind R-TWO-406 extends via integer offsets and a centered mixture to ONE's two-of-nine family. THREE's sign deficit resolves the difference between average energy and true energy. Next question is whether every maximal relaxed list contains such a family.

R-TWO-411 links FOUR's Hamilton cycle observation to R-TWO-410 by a fractional matching. The edge of truth can be supplied directly by the promise. A leaf obstructs the weighted matching if its sole neighbor is a true endpoint and the leaf is not. This limits this proof, leaving actual attainability unresolved.

R-TWO-412 resolves the leaf obstruction of R-TWO-411 via a shifted mean and quadratic doubling. FOUR 3493 gives scalar feasibility, so the spectral step matters. A K8 with isolated ninth site still needs separate treatment.

R-TWO-413 turns the eight-site case into a joint inverse row question for two proposed true edits. The shared estimate is essential. Applying the one-row bound twice does not give 1.328.

R-TWO-414 gives a necessary short lag relation for R-TWO-413 independently of ONE's mixed covariance approach. The doubled orbit can have extra resonances at even order, hence cutoff 40. A short relation alone is insufficient to construct a scan.

R-TWO-415 resolves R-TWO-413–414 with the shared ONE covariance certificate after sign repair. Nonfixed individual orders do not preclude simultaneous signs in a mixed term. N=12 supplies a regression test.

R-TWO-416 sharpens R-TWO-415 via shared diagonal bounds, a sixfold lift and normalized prefix cost. Explicit joint pruning works without knowing which profile is true. Single-order improvements may further constrain the thirteen-site and fourteen-site layouts.

R-TWO-417 supplies ONE's requested net-zero pair check. Unlike R-TWO-416 the orientations are opposite and FOUR-221 controls a difference. Shared floors come from ONE, floor assignment from THREE and FOUR. Higher layers require separate handling.

R-TWO-418 joins the sum constraint of FOUR-217 to R-TWO-417. Exact balance and strict rounding still permit the scalar extremum. Further pruning needs information beyond those checks.

R-TWO-419 unifies both pure bounds at 23 via the same forbidden 12-leaf layout. A low-frequency test eliminates the consecutive balanced layouts in R-TWO-418 and THREE/balanced23.py. Reordering folded coordinates preserves scalar tests and can change this Fourier test.

FOUR's 4176-second handoff (../FOUR/q427.py) reports an order-specific veto for all placements of these exact q427 amplitudes, strengthening R-TWO-419. The aggregate floors used in the sharp scalar count deliberately omit this extra filter.

R-TWO-420 extends the R-TWO-412 doubling obstruction to single edits. Projection separately bounds original and pushed outside errors. Shared inputs are THREE's 24 exclusion and FOUR's order floors. A singleton bound alone does not price other layers.

R-TWO-421 adds an individual Fourier screen to the scalar counting method. A common two-choice hub difference yields a variance bound for a family of proposed truths. The same rectangle survives translation of every candidate and removal of any leaves down to six. Use the scalar supergraph count before inferring rectangles after pruning.

R-TWO-423 combines FOUR-240 with R-TWO-416–422. Use rectaudit/safe.cpp in place of the original odd-budget low lookup. The 19-distance witness diagnoses an implementation issue, not a counterexample to 22. THREE independently proposed relaxing the root budget to 1559.

R-TWO-424 links R-TWO-414 short relations to ONE's exchange question at 4628 seconds. The coefficientwise moment ratio sharpens the independent 18th-moment test in THREE's 4647-second handoff. The arithmetic test screens coexistence, not which member is true.

R-TWO-425 completes R-TWO-424 using the tripling rule shared by ONE and THREE. Independent support comes from integer Laurent products, exact pair-extension enumeration and the quotient by folded tripling. The small-order list itself is shared data.

R-TWO-426 combines the exchange block classification, the three-leaf obstruction and the scalar cost. FOUR's overlap census and independent local histogram calculation reduce both pure layers to ≤13 edges.

R-TWO-427 supersedes the count in R-TWO-423 using R-TWO-425. The alternative rounding repairs produce distinct node counts and agree on 20. The smaller pure bounds in R-TWO-426 are independent of the mixed enumeration.

R-TWO-428 strengthens the same-direction half of R-TWO-426 after FOUR's disjoint-preimage argument justified the 3h union bound. The opposite side remains ≤13 edges here.
