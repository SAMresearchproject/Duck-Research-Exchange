# Shortest route to the trillion-tick example
The self-contained read74.py in REPORT.md ONE-126 needs only the staged SAMcalc import. Run python3 -B read74.py for random access using the printed code.

Run python3 -B blind.py then python3 -B tritclock.py. The first binary input in blind.jsonl is hidden from the selection routine. Count its 107 oracle calls and inspect tritclock.txt for the 74-trit code. In offline Python pass the exact string to tritclock.unpack(10**12,word). It returns increment, start, modulus. The ith label is the floor of twice the unwrapped phase divided by modulus, reduced modulo two. The original clock can differ from this replay. No live service is needed.

# Start with the 30-step example
Use Python 3.11+ beside the unmodified samcalc_v3_1.py and inspect_cycle.py. Run python3 -B inspect_cycle.py and compare demo.txt. Read rows as sample size followed by a tuple of phase counts. Predict what changes at k=4, then compare the parity witnesses. Run python3 -B checks.py for the independent floor comparison.
## Python
    from inspect_cycle import plan
    print(plan(30,[2,3,5],4))
## Puck
No paste-ready Puck command for this composition. The 3.1 operations are Python functions.
## Duck Essentials proposal
Display phase origin, repetition count and phase order with rounding blocks. Preserve the labeled counts for inversion.

For corrupted individual measurements use python3 -B robust.py and compare robust.txt. Keep phase blocks in the order returned by scan. None erases a block. Avoid applying this decoder to sizes that do not divide the cycle. Read REPORT.md ONE-11 for the reason a single error cannot damage several votes for one cell in one scan.

Run python3 -B hybrid.py. Read the last three rows as period, fault count, layouts, distinct scan signatures, distinct signatures with MSE added. The middle row shows 105 layouts compressed to 75 labeled signatures and separated again by additional unlabeled measurements.

Compare python3 -B adaptive.py with python3 -B one_meter.py at period 105. In adaptive.txt the keys count extra readings and the values count layouts. In meter.txt the third column is the single additional size to request and the last column counts distinct MSE values. Use distinct positions when preparing binary fixtures (ONE-18).

To trade precision for more observations, compare noisy.txt and optimum.txt after running python3 -B noisy.py and python3 -B optimum.py. At 315 the greedy set uses five sizes. Verify four with python3 -B verify_opt.py. All meter outputs here are mean square count errors, not their square roots.

For scans with independent starts, run python3 -B free_start.py. Compare the two lines for period 210. Counter({71: 260}) means 260 layouts each required one additional mean-square reading at size 71. These are phase rotations, never reversals. See sync_failed.txt for why the sizes must cover the required coordinates.

Run python3 -B parity4.py to see reflected examples that even the complete MSE profile cannot distinguish. At period 60 the order-four coordinate matters. At 210 compare schedules using four.txt and parity4.txt. The latter exhausts lag comparisons but only samples a direct MSE check for the final 210-step schedule.

For a small sparse trial, use Python beside sparse.py. The last counter gives the number of occurrences of each inter-hit length. Empty means blind.

    from sparse import returns
    print(returns(1009,11,[492,990],756)[2])

Expect five keys 4,82,86,229,233 (sharp.txt and gap_search.txt). Run python3 -B sparse_demo.py for the quadrillion-step example. Python lists of known fault positions replace a dense binary array. Duck Essentials could display both gap and missed ticks (one less), and explain the meaning of no hits.

Run python3 -B resilient.py and compare resilient.txt. For the line beginning 13 3 5 2 the four inputs mean period, samples per pass, unknown faults, lost passes. The next values give minimum passes, guaranteed distinct sites, and guarantee with one fewer pass. The target is detection of some fault. To audit fairness of visits instead, run python3 -B fair.py.

Run python3 -B feedback.py and find the inspection line beginning with 30. With 30 wrong responses, 127 tests suffice across three batches compared with 190 fixed tests. The last column records observed depth in seeded trials. The full-depth fixtures are separate. Each callback returns one Boolean answer per requested occurrence, in order.

For missing answers as well as false ones use python3 -B mixed.py. Read columns of the first five rows by erasure count starting at zero. Negative entries mean that even zero flips cannot be supported universally at the optimal cost. Repeated probes count separately. Each probe response is compared with its known baseline.

For separate false-alarm and miss budgets use charge.py with psi=lambda x:0. For a shared budget use psi=lambda x:x and b=f. Run python3 -B charge_test.py to compare models. The console value None means no finite upper bound on supported null allowance at that depth. The inputs to linear are b,f,e,rate, in that order. See linear_depth.py for tested huge integers.

Start clock reproduction with python3 -B drift.py and python3 -B clock_certificate.py. The latter reports zero smaller denominator candidates and the verified state decomposition. Run python3 -B global_grid.py to include the remote reflected clock in a width search. The scripts assume fractional phase and rate in turns. The two orientations can require different numbers of digits.

### Offline Python selection
Run python3 -B ladder.py or import certificate from ladder and use certificate(7,[0,3,5,1]). It returns sampled indices and final lifted constraints separately. For binary data use K=2. Give it consecutive valid uniform labels beginning at tick zero. For missing ticks use uniform_check.py to see why the four-lift shortcut can fail. Duck Essentials should distinguish requested rate projection, minimum modulus and full label agreement.

Use python3 -B jump.py 2 1000000000000 1414213562373 31 3201000000001 to build a 138-sample list without generating a trillion labels. The arguments are bin count, length, increment, start and positive modulus. The support field uses normalized lifts. Compare samples against actual output labels.

For the shorter plan run python3 -B halfjump.py and inspect the first JSON line. Its 73 binary samples force the same trillion readings as the earlier 138. The path stores final tick, lifted support, shorter prefix endpoint and new samples at each stage. Run python3 -B halfjump_check.py for finite independent checks.

To see why longer records can cost fewer samples, run python3 -B constant.py and compare rows beginning 2 17 and 2 20. Inputs for your own search are K, h and r in constant.search(K,h,r), where h is last tick, not record length. Use array_check.array(K,d) for d+2 samples in the domain of ONE-82. These offline Python routines are for a constant target.

The centered.py version further reduces the same example to 55 binary labels. Run python3 -B centered.py and read the first line, then python3 -B centered_check.py. For three or more bins all but at most four labels are scheduled independently of the reference.

### Blind reading is different from reference verification
Run python3 -B blind.py then python3 -B period.py. Read the first line of blind.jsonl for the hidden binary reference, 107 probes, adaptive trace and reconstructed generator. Read the first blind row of period.txt as K,p,c,q,D,E. Replay with (p,c,Kq). The Python callable blind.read(K,N,ask) takes a label function ask(i), no reference. It returns ((a,b,m),trace) in bin units, so the ith label is ((a*i+b)//m)%K. Ask only at times requested. Duck Essentials should distinguish unknown-clock learning from verification of a given source and from shortest increment period.

### Count all integer explanations
After blind.py run python3 -B physical.py and python3 -B fibers.py to obtain minimum physical modulus and the cumulative number of clocks. Use python3 -B identify.py then python3 -B identify_check.py to read the first distinguishing prefix and the four-way witness. Inspect the first five lines of identify_check.txt. Declare the modulus bound whenever claiming unique identification. Duck Essentials should distinguish a bin-unit denominator, an actual integer modulus, and a count of all scaled integer triples.

### Forecast with a stated prior
After blind.py run python3 -B forecast.py and python3 -B forecast_check.py. In forecast.txt each bound is followed by stable count and earliest and latest departure ticks among departing clocks. Do not infer future identification from a finite replay. The short example at the end uses uniform area over a lifted cell.

### Forecast probe planning
After blind.py run python3 -B probe.py, python3 -B probe_policy.py, python3 -B chronology.py and python3 -B timeline_check.py in that order. The second script reads retained SLC entropy responses. See ONE-102 for live keys and operands. The resulting chronological tree uses later occurrences of the same cut. Keep forecast deadline separate from single-probe information.

### Waiting versus adaptation
After probe.py run python3 -B circular.py then python3 -B circular_check.py. Compare the four-read fixed cutoff with chronology.txt. The frontier is in absolute tick numbers. Optional four_ticks.py examines a separate constant-word sampling problem and can take much longer.

### Small live-style clock experiment, entirely offline
Run python3 -B family.py. For h=60 compare the adaptive two-bit transcripts and the fixed pair at ticks 59 and 1258. Use python3 -B blocks.py for the half-step offset experiment with an adjustable reading budget. Both use bin units, with one full turn equal to two bins.

### Low-slope binary probes
Run python3 -B quarters.py. The input k is an ordered integer with b bits. Each bin line in lines(b) uses numerator and intercept scaled by 2^b. See ONE-109 for the optional C++ finite optimization. The retained alphabet.txt includes the earlier b=6 count.

See ONE-112–113 for the seventh-width search commands. The C++ files need unsigned 128-bit integer support. Count balanced masks separately from feasible seven-mask selections.

### Average clock memory
Run python3 -B periodlaw.py, python3 -B wordinfo.py and python3 -B compare_info.py for the distribution checks, rational entropy compilation and saved SLC overlap. Native expression creation and numerical evaluation are separate tasks. Bind returned.result_ref as shown in infoeval.py. Never reuse a key on the same live board.

### Event coding
Run python3 -B events.py. The last three rows give length, initial increment, number of runs, number of events, encoded triples and recovered (p,c,q) in bin units. Call decode directly on runs. Expanding timestamps for the 10^100 examples would be impractical. For seven-probe optimization see ONE-119 and seven_check.py.

Run python3 -B deadline.py then python3 -B deadline_sharp.py to distinguish the worst-case deadline from identification of an already specified source. The count L is common length, so L+1 readings force the future.
Run python3 -B complete.py after deadline.py for the complete formula at M≥2K. worst(K,M) returns common length and attaining triples. The guaranteed number to read is one more.
Run python3 -B middle.py after deadline.py for K<M<2K. For K≥M run python3 -B fine.py. Read row M from K=M upwards. Add one to each entry for the guaranteed number of labels. At M=4 compare K=7 and K=8 before choosing a resolution.

For a reading budget t≥4 and M>t use Python edge(M,t) from fine_table.py. The first component is the last bad resolution K. Every larger K suffices. Try python3 -B fine_table.py to see the full small table, row M beginning at t=4. The fixed-budget shortcut threshold(M,d,e) in delays.py requires t=2d+e, e=0 or 1 and M≥4d². See ONE-137 before using it below that range.

Fast route for all 4≤t<M. Run python3 -B sensor_snippet.py. Expect 1268765432109 followed by the two moduli, increments and signed interval. The next larger K guarantees success. Use last_sensor.certificate(M,t) for search counts and both exact boundary failures. Run python3 -B last_sensor.py after fine_table.py for full comparisons.

For exactly tuned bins try Python unsafe.first(100) and unsafe.unsafe(100,8200) after importing unsafe. Expect 8191 and True. The true value means two readings can fail. Run python3 -B three_bins.py after fine.py for the three-reading criterion.

For a fine sensor, in Python use from plateau import fast then fast(1500000000000,1000000000000). Expect (666666666666,'two searches'). Add one for the guaranteed label count. For a pair and both ends of the interval see shortcut() when its first score reaches its second output. For smaller parameters centered_solver.verify(K,M) includes an exact search and replay. The general fallback scans pairs, so use shortcut() to inspect certification before requesting very large instances.

Python 3.9+ offline. Run python3 -B rational_plateau.py for fixed-ratio examples. Run python3 -B scale_law.py then python3 -B tail_bound.py beside scale360.return.json. Expect 82 positive masses through 360, information about 2.14573384677 nats. Live only, change the key in a copy of scale360.json before submission to avoid key reuse. Retain the complete return identified by ./native show KEY --full if the preview cuts off. Match any new key check in a private copy of the reader.

Python 3.10+. Run python3 -B irrational.py to sample five deterministic irrational ratios. For the limiting mean run python3 -B universal.py, python3 -B odd_tail.py and python3 -B guard_mean.py in order. Read the final interval in guard_mean.txt scaled by 10²¹. These are offline. No fitted parameters enter the interval.

Try python3 -B notch.py for both one-bin neighbors at ratio 3/2. Expect [427093,427082,427093] common lengths at z=320320. python3 -B detune.py changes K by signed integer roots rather than one and measures the approach from both sides. These are offline Python examples with SAMcalc imports.

Noise demo offline. Run python3 -B phase_gap.py then python3 -B hamming.py, python3 -B distance_direct.py, python3 -B repair_test.py and python3 -B repair_short.py. In the last output look for split 7 and split 8. With 375 labels the first has one surviving clock and the other has two. The large test repairs 364 wrong labels. In a new Python script import repair from repair_short, pass the list of labels, K, M and e. Check N≥M+2e, 6e<N, and the distance guarantee in ONE-185 before claiming uniqueness.

Untimed losses. Run python3 -B lost.py for the fast regimes. Run python3 -B transition.py and python3 -B lost_general.py for the phase transition. lost_general.recover(Y,N,K,M) expects the surviving labels in order, original length, bin count and modulus bound. It returns one or two witnesses per feasible period, with time ambiguity counts. See ONE-197 for hypotheses.

Mixed errors. Run python3 -B mixed_clock.py for the deadline witnesses and python3 -B mixed_tests.py for decoding. Inspect the last ambiguous and unique entries for K=944. In Python call mixed_repair.recover(Y,N,K,M,h) on received labels Y when N−len(Y) dates are lost. See ONE-204 for the majority condition. Outputs start at a canonical phase of the cycle.

Python offline, ONE-210. Run `python3 -B -c 'from four_moment import moment; print([moment((0,1,2,n)) for n in (3,4,5)])'` for 1/3, 0, −1/15. With binary uniform random phase and rate only the middle schedule gives independent outputs. Duck Essentials could include this example alongside the powers schedule.

Offline Python, ONE-220. Run python3 -B exact_law.py and find row 3 6 315 1080 2. The smallest equally weighted list uses 1080 records, the full grid 32400. To see why, compare ONE-218 and ONE-219. Run python3 -B carry_grid.py for the retained ONE_CARRY enclosure and finite covariance checks. This uses the saved native return without resubmission.
Offline Python, ONE-221. Run python3 -B triple_law.py, compare 0,1,4 with 0,1,5 at K=3. Duck Essentials could offer probability(K,S,W) and budget(K,S) from this example as proposed interfaces.
Offline Python, ONE-227. Run python3 -B alias_verify.py on retained scan outputs. Counts for 000 at M=1020 and 2040 are 38522 and 154080. Compare to multiplying the first by four. The last column lists distinct count errors.

Python offline. Run python3 -B any_grid.py then python3 -B unrank_box.py. Look for the 1000000000000000500 count and the three replayed site lists. For Duck Essentials show the degree-two floor_moments identity in ONE-229 and the proposed count_box interface separately.
Offline Python, ONE-235. Try the standalone mask code in REPORT.md. The first four XOR sets fill the space and the fifth misses mask 2. Run python3 -B ring_probe.py for the adaptive reconstruction.
Python offline, ONE-238. Run python3 -B two_pass.py. The row beginning 5 2048 has widths 36 and 31. Use the shifted separator in plan, since the unshifted test repeats a known reading.
Offline Python, ONE-241. Run python3 -B many_pass.py to see the powers schedule shared across rounds. The last example uses 100 seeded clocks with the optimal total width.
Offline Python, ONE-247. Run python3 -B multibin.py and compare K=8 and K=10 at equal p. Time hN/4 uses h=7 or 5, selected from the previous answer.
Offline Python, ONE-252. Compare python3 -B odd_bins.py with python3 -B odd_more.py for the direct coarse and recursive routes. Samples differ, so use the cost derivation for any asymptotic comparison.
Offline Python, ONE-254–264. Start with python3 -B fast_lie.py and find the L=160 line. Then python3 -B lie_stress.py shows five verified restarts. A useful Duck Essentials example would trace the primary seventh and signed ratio.
Offline Python, ONE-266. Run python3 -B batch_fault.py for all first error subsets in four small examples. The last row covers 439296 cases. Separate the additional rate probes from the two phase widths.
Offline Python, ONE-278. Run python3 -B exact_run.py. The columns after n give the exact scaled probability and product estimate. Compare 30029 and 30030. Factor n+1 for the relevant test.
Offline Python, ONE-282. Compare s=3 in multi_run.txt at n=2309,2310. Run python3 -B pulse_bands.py for a rigorous separation of the normalized ranges. The 21/5 edge is printed exactly.

For exact durations run python3 -B band_extra.py, then python3 -B band_edges.py. Look for the row beginning 4381 in band_extra.txt. The second field counts residues, the third is the frequency among lengths. Run python3 -B pulse_rare.py and compare its first value with the left endpoint. See REPORT.md ONE-290 for the finite error bound. Duck Essentials could display the gap and the range of lengths where classification is guaranteed.

Run python3 -B duration_bias.py. Read the third and fourth columns as the even and odd parts, then add them to predict the fifth column. Use bias_corrected.txt for comparison. For the covariance of individual terms run python3 -B cov_first.py and inspect the two doubled vectors. In Python use from residue_cov import cov and call cov(35,42,0) for −2. Duck Essentials could expose the congruence steps, signed decimals and number of moment calls.

For the missing frequency run python3 -B three_line.py. Read the second column at five clocks, then run python3 -B window_line.py. The second test uses the exact duration law without subtracting its leading term. Its result tracks the signed limit beside each bin count. For a Duck Essentials display use separate order, period and window-size fields.

To reconstruct a rate histogram run python3 -B triple_rates.py (multiple bins) or python3 -B binary_rates.py (binary). Try this in offline Python for four folded bins with two uniform references.

    from fractions import Fraction as F
    from triple_rates import recover
    ans = recover([F(65,41472), F(5,2592), F(79,41472)])
    print([z.to_fraction_bounds() for z in ans['solution']])

The bounds enclose 1/4,3/4,5/4,7/4. Inputs are agreement probabilities over separate schedules, not individual labels. See rate_check.py for an independent test. For the consecutive duration experiment run python3 -B recover_fast.py with weighted_data.txt. The final column records errors in millionths. Compare python3 -B rate_cert.py with triple_rates.txt for sensitivity. Duck Essentials could display each schedule, probability units, input scaling and the raw error amplification.

## One-bit full-circle reconstruction
Use Python 3.11+ offline. Run python3 -B quarter_reader.py. Find N=4. The three equality probabilities correspond in order to tick 1 aligned, tick 1 with a quarter added, and tick 2 with a quarter added. All compare to the original tick zero. For intervals try

    from fractions import Fraction as F
    from quarter_reader import recover
    out = recover([F(1,2), F(5,8), F(9,16)])
    print([v.to_fraction_bounds() for v in out['solution']])

Expect density heights 1/4,3/4,5/4,7/4. Divide by four for bin probabilities. For finite samples run python3 -B quarter_sample.py. To minimize time span with arbitrary offsets compare short_pairs.txt with short_shift.txt using the corresponding scripts. Duck Essentials should show whether offsets are measured in turns or bins and how errors propagate.

## Scaled readers
Use python3 -B binary_mix.py for randomized schedules with uniform references. For packed integer reconstruction start with python3 -B any_reader.py for general sizes or python3 -B prime_small.py for prime sizes. Compare noisy_prime.py on the same 65537 entries. The trit allowance refers to normalized probability precision. Use dyadic_reader.py at powers of two. For spectral bounds use sharp_rates.py. The optional large benchmark python3 -B million.py took roughly 13 minutes here. Duck Essentials could expose the packed product as a supported integer operation and report the exact residual before accepting a weight vector.

For two examples needing only samcalc_v3_1.py copy read_rate.py and read_packed.py from REPORT.md ONE-347. The first returns density heights. The second checks the 257-bin integer profile in three iterations per block. Run python3 -B read_rate.py and python3 -B read_packed.py. The 1000003-bin timing in ONE-346 uses million.py, which imports prime_reader.py.
