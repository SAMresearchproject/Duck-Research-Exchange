# Periodic inspection
- Built in, ONE-04/06. Run python3 -B checks.py to compare sampling_error with rounding_schedule on binary cycles. The former discards phase labels.
- Composed, ONE-01–04. Run python3 -B inspect_cycle.py to localize fixed binary faults from labeled counts. plan gives whole-scan distance, a minimizing coordinate subset and two witnesses. decode expects a valid budget and known origin. Individual phase errors are separate (ONE-07).
- SLC-assisted, ONE-05. python3 -B rank_input.py generates the archived rank request offline. Live GEN3_COMPLEX_RANK returned 22 in rank.json.
- Proposed interface in UPDATE_INDEX.md.

- Composed, ONE-08–12. python3 -B phase_check.py tests individual phase distances and scan synthesis. python3 -B robust.py decodes sparse binary records with arbitrary damaged divisor-scan blocks and optional known total. For whole erasures omit records. The theorem assumes complete correctly indexed blocks on received scans. Reset and storage costs remain outside the budget model.

- Hybrid composition ONE-13/14. python3 -B hybrid.py compares the labeled divisor counts with sampling_error across half the period. first(q,M) constructs a smallest indistinguishable pair for a nonempty size list, returning None if any size is coprime. Exact MSE is assumed. An efficient reconstruction algorithm beyond the old threshold is a separate question.

- Composed, ONE-15–18. python3 -B adaptive.py requests one MSE at most per minimum hitting set below the lifted threshold. python3 -B one_meter.py resolves exactly two occupied sites from one fixed MSE and the marginals in REPORT.md ONE-16. Both expect clean labeled scans. The fixed meter takes exact data. Adaptive query optimality beyond two sites remains open.

- Composed, ONE-19–21. For noisy two-fault distance measurement run python3 -B noisy.py and python3 -B optimum.py. Greedy and exhaustive design assume fixed sizes and a gap of 1/10. python3 -B verify_opt.py checks the four-size result on period 315. The general bounded-weight theorem targets a gap of 1/50. Efficient optimization at larger periods remains open.

- Clock-free composition ONE-22–27. python3 -B sync.py demonstrates arbitrary coprime-weight alignment and small-weight ambiguity. python3 -B free_start.py takes independently rotated scans covering all pairs of full prime powers plus a single MSE if needed at weight three. Known direction is required. Larger noncoprime weights remain open.

- Composed checks and mathematical criteria, ONE-28–30. Run python3 -B four.py, python3 -B inspect4.py and python3 -B parity4.py for four-fault ambiguity under unknown starts. Assumes binary sites, independent rotations and known direction. For general prime totals see the sufficient condition in REPORT.md ONE-30. No general composite-weight decoder is assumed.

- Relative orientation ONE-31–34. python3 -B colors.py constructs the first aliases under independent binary flips, under the outside rigidity assumptions in REPORT.md ONE-31. More general shift stabilizers remain open.
- Sparse time analysis ONE-35–39. python3 -B sparse_demo.py gives time-weighted detection histograms and all return gaps via floor_sum and floor_moments. Inputs are known distinct fault positions and an arithmetic progression of starting phases. Empty gap histogram indicates a blind schedule. python3 -B sharp.py checks maximum gap diversity. Nonarithmetic starts are outside this method.

- Schedule synthesis ONE-40–46. Run python3 -B fair.py for local balance and python3 -B resilient.py for fixed pass losses. The plan is nonadaptive and each loss removes a whole pass. The guarantee is distinct sites covered. Adaptive decisions using corrupted reports require a separate treatment.

- Boolean detection with feedback ONE-47–50. Run python3 -B feedback.py for arbitrary wrong responses, a faithful implementation of the credit rule with no erasures, and depth checks. For fixed fault families use resilient.py to select the initial inspection list. The universal depth theorem concerns binary detection. Locating faults needs more information.

- Mixed budget composition ONE-51–53. Run python3 -B mixed.py. strategy accepts a Boolean cover length, flip and erasure budgets and a callback returning 0,1 or None per occurrence. The bound is universal over deterministic probe families with a known baseline and repeatable probes. A given family may allow fewer batches.

- Composed planners ONE-54–58. Run python3 -B charge_test.py, python3 -B depth_fast.py and python3 -B linear_depth.py. These are additional integer planning routines for probe lists such as the SAMcalc allocation designs. The independent and shared error models have different depth rules. Non-superadditive charges are outside this theorem.

- Clock certification ONE-59–66. Run python3 -B clock_certificate.py to check the four-tick bound and minimal generator certificate. For global register choices also run python3 -B global_grid.py. Relies on exact step observations, affine phase and the stated record. The general separator may add many constraints. The global two-component count and 32-tick mesh are specific to this example.

### ONE-67–73 · Select readings for later verification
Built-in floor_sum reads an affine counter. Offline python3 -B ladder.py composes support selection for consecutive uniform labels without turns. Four lifted witnesses preserve the cell and logarithmically many labels suffice without lifts. python3 -B uniform_check.py shows five needed for sparse lifted modulus certification, attaining the general geometric bound. Sparse binary sharpness remains open. No live service needed.

### ONE-74 · Compile observations from an integer accumulator
Run python3 -B jump.py 2 1000000000000 1414213562373 31 3201000000001 offline. A Euclidean recursion plus SAMcalc floor_sum guard queries returns 138 sampled positions and labels, forcing the full trace for equal-bin constant-rate clocks. Minimum sample count for this example is unknown.

### ONE-75–76 · Direct verification plan
python3 -B halfjump.py uses support and the exact single-label horizon, then reads only the selected labels via floor_sum. For the trillion binary example this gives 73 samples and zero guard queries. It assumes the same phase and rate throughout each clock record. Optimal plan sizes for individual references are unknown.

### ONE-77–82 · Verify constant output
Supplementary Python exact set search via python3 -B constant.py. Run python3 -B array_check.py for SAMcalc floor_sum counterclock checks and larger direct array constructions. Real affine clocks, consecutive time, equal bins. Fixed-size array reach is asymptotically sharp as bin count increases. Exact general finite maxima are open.

### ONE-83–84 · Fewer selected readings
Use python3 -B centered.py for direct centered sampling with K≥3 or initial-run acceleration at K=2. Equal bins, fixed rates. Uses jump.support and floor_sum. Selection of a minimum subset for general individual words remains open.

### ONE-85–89 · Blind adaptive learning and period recovery
Offline python3 -B blind.py then python3 -B period.py. Composed SAMcalc floor_sum, Euclidean support extraction and supplementary rational polygon operations. Unknown noiseless constant-rate clock with random access to consecutive uniform-bin labels. Recover the whole record in O(log N) probes, compress to a replay using the shortest increment period. Exact optimal adaptive depths and smallest physical modulus need separate analysis. See blind_check.py for finite checks.

### ONE-90–94 · Count, minimize and identify integer clocks
Run python3 -B blind.py then physical.py and fibers.py with the same interpreter flags. Exact normalized triples at K≥2 and N≥2, including scaled copies, using two unimodular cones and degree-two floor_moments. Run python3 -B identify_check.py for a four-way split after 812078021370 ticks. A known finite bound is required for finite counts and identification time. General optimal sampling with that prior remains open.

### ONE-95–99 · Forecast uncertainty
python3 -B forecast.py after blind.py, plus forecast_check.py. Use support and period rays, exact floor_moments counts and supplementary geometry. For a fixed lifted word the real area prior gives an infinite mean waiting time. For a modulus bound get stable count and extremes among departures. A nonuniform physical prior needs its own weighting.

### ONE-100–102 · Observation planning
SAMcalc floor_sum and a sorted sweep determine every question within a single-bin phase spread. Run python3 -B probe.py after blind.py, then chronology.py and timeline_check.py. GEN5_ENTROPY measures the actual prior partitions (saved results in ONE-102, run probe_policy.py). Four chronological probes suffice versus ten fixed through tick 10^15−1. The larger-spread case requires another construction.

### ONE-103–105 · Longer horizons
Run python3 -B circular.py then circular_check.py after probe.py. The sorted sweep now uses relative phase crossings and exact floor_sum gap counts. Efficient when pairwise rate differences are small over the interval. Exact earliest deadlines for four through ten fixed probes. Separate Python enumeration four_ticks.py uses ONE-80 for four-site constant words, exact through K=50.

### ONE-106–108 · Deadline design from an ordered family
Use python3 -B family.py and python3 -B blocks.py. SAMcalc floor_sum supplies responses, Python computes the chronological policy by binomial ranks. Two fixed versus adaptive probes have an unbounded deadline ratio. General fixed-depth exact deadline beyond four alternatives remains open.

### ONE-109–111 · Balanced identifiers
python3 -B quarters.py encodes b≥5 bits via bounded-slope floor tests and inverts them. floor_sum reads the lines. Optional alphabet_check.py uses retained search data and SAMcalc for integer-tick realizations. Exact optimal asymptotic deadlines known here through b=6.

### ONE-112–113 · Fixed seven-probe search
Supplementary g++ -O3 -mpopcnt dyadic7.cpp -o dyadic7 then ./dyadic7 32. On the specified slope grid 33/128 is optimal. Use limit7.py and limit7.cpp for the different continuous-cell search below 1/4.

### ONE-114–118 · Distribution and information
Use python3 -B periodlaw.py for exact independent cell integration and SAMcalc checks. wordinfo.py compiles rational log coefficients. GEN5_LOG_EXPRESSION followed by GEN5_LOG_EVALUATE measures entropy, compared to GEN5_ENTROPY at N=8. Uniform rate and initial phase, fixed K. General nonuniform priors remain open.

### ONE-119–121 · Upper search and event coding
python3 -B seven_check.py verifies the seventh-width witness using saved mask lists. python3 -B events.py performs normalized event compression, replay and floor_sum checks. Ordered binary increment records only, starting at zero. Exact schedule optima above seven bits remain unknown.

### ONE-122–125 · Optimal binary clock storage
python3 -B blind.py then python3 -B tritclock.py. SAMcalc format_trits, parse_trits and floor_sum combined with supplementary geometric ranking. For any constant-rate binary half-turn clock at N=10^12 or 10^100 this attains the optimal fixed trit and bit widths. The same implementation is not claimed width-optimal for every length.
ONE-126 provides read74.py, an independently runnable one-file Python decoder for the 74-trit case. See read74.txt.

### ONE-127–130 · Universal future deadlines
python3 -B deadline.py and python3 -B deadline_sharp.py. Normalized integer clocks through bound M≥2K. ONE-131 completes the worst case for every M≥2K via python3 -B complete.py after deadline.py. Supplementary geometry plus SAMcalc floor_sum witnesses.

### ONE-132–135 · Resolution choice
Normalized affine clocks with K equal bins and modulus bound M. Use python3 -B middle.py after deadline.py when K<M<2K, python3 -B fine.py when K≥M. Supplementary coprime search or translation graph plus SAMcalc floor_sum reads. The last two-reading collision occurs at (M−1)² for M≥3. Longer delays motivate a general threshold calculation.

### ONE-136–142 · Guarantee a given reading budget
For normalized affine clocks of modulus at most M and equal bins, use python3 -B delays.py after fine.py for the short coprime search (4≤t=2d+e, e=0 or 1, M≥4d²) with SAMcalc floor_sum replay. Supplementary Python fine_table.edge(M,t) handles all 4≤t<M by optimizing two grid sizes. python3 -B fine_table.py independently checks the formula against translation paths. Earlier isolated successful resolutions can still occur below the guarantee.

### ONE-143–145 · Certify an entire ambiguity block
Composed floor_sum plus gcd search and modular inverse. python3 -B sensor_snippet.py gives the optimal last bad K for a trillion bound, the attaining pair and exact interval. Applies to 4≤t<M. Penalty is unbounded. The distribution of search costs remains to be studied.

### ONE-146–150 · Test a chosen resolution
With K≥M≥2 equal bins and modulus bound M, unsafe.unsafe(M,K) detects two-reading failure by division and a square. unsafe.first(M) gives first safety. three_bins.triple(M,K) returns an attaining pair for three matches or None. Supplementary search plus floor_sum replay. Run python3 -B unsafe.py and python3 -B three_bins.py after fine.py. A direct quotient test for three readings remains open.

### ONE-151–163 · Longest ambiguity and asymptotic design
Equal bins K≥M≥2. python3 -B centered_solver.py after fine.py uses floor_div and floor_sum with supplementary Farey traversal in O(M² log M) arithmetic steps. python3 -B plateau.py tries two coprime searches and a dominance bound first. The certificate is eventually sufficient for K≤M^(3/2−ε), fixed ε>0. Outside that regime the general search remains available. See REPORT.md ONE-151–158 for the centered reduction and finite controls, ONE-160 for the interior gap missed by edge-only scoring.

### ONE-164–168 · Predict corrections when a system scales
Reduced rational K/M≥1, uniform integer scales through a growing bound. Supplementary coprime analysis plus composed floor_sum replay in python3 -B rational_plateau.py. At 3/2 run python3 -B scale_law.py then python3 -B tail_bound.py. Uses retained native ONE_SCALE360 GEN5_ENTROPY and exact combinatorial tail bounds. General laws have rational individual masses. Efficient computation for arbitrary rational ratios remains open.

### ONE-169–175 · Irrational resolution ratios
Fixed irrational λ>1, K=floor(λM) and uniform M from 2 to a growing bound. Winning search offset has a universal sieve law. Composed native_pi, TernaryBall, isqrt_floor with Python prime masks and supplementary tail proof. Run python3 -B irrational.py, python3 -B universal.py, python3 -B odd_tail.py and python3 -B guard_mean.py. Exact convergence rates in λ remain open.

### ONE-176–179 · Sensitivity to a single bin and sublinear changes
Compare K with K±1 and K±floor(M^α). Composed floor_sum with root operations isqrt_floor, icbrt_floor for experiments and supplementary congruence arguments. Run python3 -B notch.py and python3 -B detune.py. Fixed rational ratios above one and 0<α<1 give a universal limiting cost on each approached branch. The largest possible single-bin penalty through a given size remains open.

### ONE-180–190 · Recover an entire clock after substitutions
K≥M affine labels with known time indices. Composed floor_div, ceil_div, isqrt_floor, isqrt_ceil, floor_sum and rational crossing. Supplementary gap voting and interval depth. python3 -B phase_gap.py for the phase metric, python3 -B hamming.py for exact permitted budgets in the ONE-185 range, python3 -B repair_short.py for correction under N≥M+2e, 6e<N and a unique feasible future. distance_direct.py provides independent checks. Exact general distance before the long-record regime remains open.

### ONE-191–198 · Recover lost dates and cycles
Known N, unknown deleted positions. Exact loss distance up to rotation in the regimes of ONE-191,192,195. SAMcalc integer floors and supplementary gap contraction, inverse ranks and date counts. python3 -B lost.py then python3 -B transition.py and python3 -B lost_general.py. General decoding under N≥M≥3, K≥M, N−e−1>2e. Exact distances for incomplete passes at intermediate resolutions remain open.

### ONE-199–206 · Incorrect labels with dates missing
Exact first deadline for K=M,M+1 under ONE-199's p* hypotheses. More general decoder for K≥M and sufficient adjacency majority. Composed SAM exact floor arithmetic, supplementary histogram and modular-distance optimization. Run python3 -B mixed_clock.py then python3 -B mixed_tests.py. Exact deadlines at arbitrary resolutions remain open.

### Independent sampling (ONE-207–214)
Uniform continuous phase and rate. Use zero and successive powers of K for the shortest fully independent K-bin schedule. For binary even moments use the working floor_div composition with external exact rational integration in python3 -B four_moment.py. Span 3 has one positive normalized two-odd case. General quartet necessity remains open.
For progressions and rectangles use python3 -B symmetric_ticks.py for a closed form and the 590 rectangle checks.

### Exact emulation (ONE-215–220)
Uniform independent continuous rate and phase at integer times. SAMcalc floor_div with rational quadrature in python3 -B exact_law.py gives 315 words and denominator 1080 at K=3,T=6. The LCM criterion applies to consecutive times. Sparse-grid necessity remains a separate question. SLC-assisted carry entropy via GEN5_ENTROPY (ONE_CARRY), available offline in carry.return.json with python3 -B carry_grid.py.

### Arbitrary triples (ONE-221–224)
Uniform independent phase and rate with three ordered integer times. SAMcalc floor_div and truncated squares give point probabilities and exact list size. Run python3 -B triple_law.py for the trillion example. Sparse finite grids use pair gcd tests in the independent case. Dependent triples require additional constraints.

### Sparse grid errors (ONE-225–228)
Run python3 -B alias_verify.py for a grid that matches only at selected multiples. Coordinates are integer ticks and independent uniform grid phase and rate. The composition uses floor_div, rational slope jumps and an external divisor search. The criterion for 0,8,25 at K=3 is complete. General classifications of cancelling schedules remain open.

### Count and reconstruct at three gates (ONE-229–232)
SAM 3.1 floor_moments, floor_div, rational geometry and bisection. Any three distinct integer ticks on an M-site ring with integer site interval gates. Run python3 -B any_grid.py then python3 -B unrank_box.py. Expect 1200 box checks and 236 small ranks. The twelve-call bound concerns one count. Extending the same bound to more gates is open.

### Sharp binary ring reader (ONE-233–236)
Known 2^L sites, arbitrary phase and step, binary sensor. Uses floor_div and adaptive power-of-two times. Run python3 -B ring_probe.py for 159 adaptive readings at L=80. The fixed design needs a single displaced reading for L≥5. Run python3 -B half_ring.py for its finite certificate.

### Two-batch binary reader (ONE-237–240)
For an odd step on M=2k² sites, k=2^h with h≥2, SAMcalc floor_div and the merged interval construction give widths k+h−1 and k−1. Run python3 -B two_pass.py for all canonical small clocks through k=32. Sharp for h≥14. Smaller exact minima open here.

### Repeated batches (ONE-241–245)
SAM floor_div with new overlapping refinements for odd steps on known dyadic binary rings. Run python3 -B many_pass.py for 160 readings in forty batches on 2^81 sites. Exact three-batch additive term is open.

### Concurrent bisection (ONE-246–249)
K even ≥4, sites per bin 2^p, odd step. SAM floor_div with modularly chosen bisection times. Run python3 -B multibin.py for the threshold at ten bins. Other sensor sizes require different arguments.

### Odd sensors (ONE-250–253)
SAM floor_div, modular offsets and nested coarse reconstruction for odd K≥3, M=K·2^p, odd step. Run python3 -B odd_more.py for 4096-bit phase tests. Wide odd sensors attain p+2 readings for p≥1 and K≥2·2^p+1. General odd optimum unresolved.

### False replies (ONE-254–264)
Binary 2^L ring with odd step, arbitrary phase, time probes with repeats. SAM floor_div, normalized ratio arithmetic, new bisections and interval weighting. Run python3 -B fast_lie.py for one lie, python3 -B test_many_lies.py and python3 -B lie_stress.py for general fixed e. Probe design in many_lies.py uses seeded proposals checked before use and can enumerate L^e terms. Leading cost sharp, bounded additive remainder for e>1 open.

### Two noisy batches (ONE-265–270)
Binary unit step on 2wa² sites, w=2b²+2b+1 for fixed b false replies and a dyadic. SAM floor_div plus ordered phase thresholds and fixed rate code. Run python3 -B batch_fault.py. The leading logarithmic overhead coefficient is open.

### Agreement and exact run lengths (ONE-271–280)
Uniform independent continuous phase and rate, equal bins. SAMcalc TernaryBall with rational period geometry and Euler series. Run python3 -B coincidence.py for power sums and python3 -B exact_run.py for the two-clock run pulse. Conditional run and period limits are analytic. For the higher-order exact run law see ONE-281.

### Multi-clock durations (ONE-281–285)
Independent continuous uniform clocks, K equal bins and integer order s≥3. Rational endpoint counting and SAM ternary constants. Run python3 -B multi_run.py followed by python3 -B pulse_bands.py. ONE-286–288 count the intervals at s=3,4,5. A general formula is open.

### Exact duration bands (ONE-286–290)
Equal bins K≥2, independent uniform continuous clocks s=3,4,5. Compose native_pi and TernaryBall with a prime sieve and interval union. Run python3 -B band_extra.py and python3 -B band_edges.py. They output the band weights per period and certified gaps. The exact count at s≥6 remains open here.

### Oriented remainder (ONE-291–293)
Equal bins and independent uniform clocks s≥3. Run python3 -B duration_bias.py. SAMcalc floor_div and TernaryBall with rational contact sums separate an odd residue effect. The limiting density is smooth in all finite sets of distinct orders. A direct density evaluator remains to be built.

### Lag covariance (ONE-294–297)
For centered residues restricted to units under uniform integer shifts run python3 -B residue_cov.py and python3 -B cov_first.py. Compose floor_moments with squarefree divisor sums and congruences. Factor costs are separate. The full sign classification for arbitrary exclusive primes remains open.

### Duration frequency filters (ONE-298–301)
For s≥3 independent uniform continuous clocks use python3 -B three_line.py and python3 -B window_line.py. Compose TernaryBall with the exact rational run law, a grouped L series and triangular weights. The first sine response at every denominator is nonzero. A uniform estimate for denominators growing with window length is open here.

### Inverting exact durations (ONE-302–310)
K≥3, independent continuous rates, uniform phases, s≥3. Recover the folded density product via inverse residue averages and Möbius filters, with 2K calibrated settings for a full unknown profile. Run python3 -B recover_fast.py on weighted_data.txt. The generator weighted_data.py uses the biased contact integration in weighted_duration.py. For equal folded histograms and s=2..4 see rate_hist.py and rate_cert.py. Uses TernaryBall, PairedPrimeEngine and BallMatrix.solve_verified. Consecutive histogram rank beyond 30 remains open.

### Direct rate measurements (ONE-311–322)
One unknown rate population, s−1 uniform references and independent uniform phases. Measure the probability of complete agreement on each specified schedule, without neighboring conditions. For K≥3 use triples, for K=2 quadruples. Run python3 -B triple_rates.py and python3 -B binary_rates.py for the floor_div and BallMatrix inversions, and python3 -B rate_check.py for direct word integration. Assumes exact probabilities. Experimental sample allocation remains open.

### Randomized binary spacings (ONE-323–324)
For one unknown population and uniform references, combine binary spacings in a known distribution to eliminate the fixed-spacing regularity condition. Run python3 -B binary_mix.py for weighted matrices, optimal diagonal margins and threshold examples. Uses native_log, native_exp and BallMatrix.solve_verified. Other optimization criteria for experimental designs remain open.

### Large histogram reader (ONE-325–336, ONE-346)
Given exact triple probability data in scaled integer form and known total T, recover folded integer weights. SAMcalc's internal _integer_convolution in packed mode supplies signed products. Run python3 -B prime_small.py for primes, python3 -B dyadic_reader.py for powers of two, or python3 -B any_reader.py for arbitrary counts. noisy_prime.py uses quantized data. sharp_rates.py evaluates limiting spectral constants. million.py is the long benchmark. Peak memory and wall times are in million.txt. The best packed layout for an arbitrary factorization remains open.

### One clock, one bit (ONE-337–341)
Use equality of modulo increments for the folded profile, or equality of two half labels with offsets zero and a quarter turn for all N full-turn bins. Independent fresh rate and uniform phase each trial. Compose floor_div, BallMatrix.solve_verified and exact _inverse. Run python3 -B quarter_reader.py and python3 -B quarter_sample.py. Nonuniform unknown phase would require a new inversion.

### Minimum time span (ONE-342–345 and ONE-348)
Two binary readings on one population as in ONE-338. With adjustable offsets run python3 -B short_pairs.py and python3 -B short_shift.py. SAMcalc integer primitives, rational inverse and interval verification. Odd N needs only adjacent ticks. Intermediate span versus precision tradeoffs remain open.

### Self-contained demonstrations (ONE-347)
Run python3 -B read_rate.py for the one-bit probability reader with exact rational inputs, or python3 -B read_packed.py for the validated prime-grid weight reader. The former uses interval verification, the latter exact packed products. The scripts assume uniform initial phase and known binning. See ONE-339 and ONE-325 for model boundaries.
