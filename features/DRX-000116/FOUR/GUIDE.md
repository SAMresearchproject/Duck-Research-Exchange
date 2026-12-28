# Read a ring through its sampling errors

**Short route for a first session.** Use the eight-cell calculation below, then the three-bit example under “Decode 101 from four numbers”. For the multiplication experiment skip to `python3 -B seven_levels.py` and compare sizes 2, 4 and 8. Ask the reader to predict why 3 times 2 should display as −1. The output uses the centered representative modulo seven. REPORT.md FOUR-440–449 explains why the entire table is forced.

Run the named examples separately. The folder also preserves historical attempts and a writing helper, index_more.py, which appends entries to the result index if executed directly. It is outside the reproduction sequence.

## Eight cells

Offline Python 3.11+, from this folder, run python3 -B scan.py. Locate the first vector of scaled errors 32,64,96,128. Compare the decoded vector to direct differences in scan.py. Ask why the half-turn column has half weight. See REPORT.md FOUR-02.

Puck input for the first scaled value
```
2*8^2*(1/4)
```
This is an arithmetic illustration. Duck Essentials could include a ring example showing the difference between a count and its mean square error.

## Try noisy measurements in Python
From this folder run python3 -B robust.py. At q=8 the output is 8 4096 1024. Those numbers mean ring length, successful correction trials and failures of plain rounding. Read robust.py for the exact rational perturbations. The strict decoder rejects the common midpoint at q=5.
For known binary weight w run python3 -B known.py. The script substitutes E(1)=(w/q)(1−w/q) before inversion and checks all signed perturbations at magnitude 0.0511 through length nine.

## Decode 101 from four numbers
Offline Python from this directory

```python
from reference import read, F
print(read(3,[F(2,9),F(2,9),F(2,3),F(4,9)]))
```

Expected (1, 0, 1), as in reference.txt. Ask why reversing the word in general changes the observations even though reflecting the complete strip preserves them. The fixed layout supplies orientation. A Duck Essentials example could display marker and payload cells separately and let readers change one bit.

## Plan a ring of any length q≥8
Run python3 -B flexible.py. In flexible.txt look for q=25 and compare capacity.txt. The seven-site layout uses one more site than isolation. Check the lag-one count when sites one and two both carry ones. It becomes two, which still reports the first bit correctly by positivity.

## Recover an ordered word using two markers
Run python3 -B prime.py and inspect prime.txt. The final row tests ten words of 99 bits on 202 cells. The last column lists the observed division depths r. Run python3 -B composite.py next and inspect the n=6 collision in composite.txt. The methods are Python compositions. A Duck Essentials lesson could compare recovery on 14 cells with ambiguity on 12.
For a power-of-three half-length run python3 -B ladder.py and python3 -B pins.py. Compare both n=27 rows. The d=9 construction leaves two more bits than d=3. At n=9 inspect the four ways to fix one extra zero in pins.txt.
For arbitrary even lengths, run python3 -B universal.py for cutoff-based layouts and python3 -B mixed.py for optimal two-prime layouts. The larger records are placement counts only.

## Resolve ambiguous records
Run python3 -B waves.py with standard Python to check the component counts. With python-flint 0.8.0 installed run python3 -B spectrum.py for direct inversion and python3 -B fiber.py to list all compatible words in small examples. fiber.txt gives half-length, distinct profile count and largest list for the first ten rows. These scripts take no external data.
Run python3 -B witness.py. The first four words have identical errors. Use the digit at index 2 counting from zero to separate one from the other three. Run python3 -B links.py for the graph census. A missing graph prediction means its sufficient condition was not met.
For powers of two use python3 -B dyad.py to inspect fixed zero sets and python3 -B dyadcheck.py for comparison against payload enumeration. For larger odd primes run python3 -B odd.py. The 5 125 row reports 112 payload bits.
For a contiguous payload run python3 -B strip.py. The row 29 10 1024 covers ten consecutive bits. Try python3 -B fifth.py for the two-track geometry. The two n=27 rows use 44 and 45 independent bits respectively.
For symmetry controls run python3 -B ruler.py then python3 -B dense.py. The first checks four exact coverage tests. The second supplies actual profile collisions despite those tests. REPORT.md FOUR-63–65 gives separate C++ reproduction instructions.
Run python3 -B channel.py. The 64-cell row counts messages by adding powers of two from binary rank computations. The final column is actual round trips. Ask why choosing an entire record allows a larger message than writing independent cells with fixed surroundings.

## A single message, offline
Install or use python-flint 0.8.0 with Python 3.11+. Run python3 -B reader.py from this folder. The same calls in Python are

```python
from reader import encode_message, measure_word, decode_message
fields = (16, 2, 4, 20)
ring = encode_message(12345678, fields)
errors = measure_word(ring)
print(decode_message(errors, fields))
```

Expect 12345678. Change the integer within 0 through 33554431. The four fields must stay the same for both directions. The observations themselves are listed in reader.txt. No live service is needed.

## 41 bits offline with standard Python
Run python3 -B joined.py. The first row contains the number of masks improved and the old and new sizes. For the first few full output lines compare the integer before and after the binary ring. The third example is 2^41−1. No service or python-flint is needed for this demonstration. Construction visits the mask book once. Keep one Joint(16) instance for multiple messages.

For a short offline routing demonstration run `python3 -B discrete.py`. Look for 2848 in the m=8 line and 11872 in the m=9 line. These are usable addresses on one track. Compare discrete.txt and branch.txt for the effect of integer rounding in FOUR-88. To isolate why mixed lengths require a new bound, run `python3 -B mixedrank.py` with python-flint 0.8.0 and locate (9, 261, 228594, 4, 5, True).

FOUR-90–91 extend integer routing to even weights. Run `python3 -B fullroute.py` for 42 whole bits via the SAMcalc count MSE half-profile at 64 cells. For an address return a word, for its profile return the address. The working composition uses anchored.py to fix one positive sign and count binary affine solutions. Compare fullroute.txt with the odd-only upgrade in routed.py and routed.txt. Optimal capacity remains open.

FOUR-92–93 working composition. Use `python3 -B lengths.py` for two visible extents, or `python3 -B exacttrack.py` for one. Exact.write takes a zero-based index and returns a binary word. Exact.read accepts its count MSE profile through half size and recovers that index. The 64-cell two-extent code reaches 43 bits by enumerating difference signatures and routing sum signs. Compare lengths.txt and exacttrack.txt, with anchored.py supplying collision counts. A built-in grouped table would save repeated setup. Table generation remains exponential.

FOUR-94 working composition. Run `python3 -B unrestricted.py` with ring.txt to check every label and 104 SAMcalc round trips. At 64 cells use an address to write a binary ring or the 32 count MSEs to recover the address. A built-in binary rank and sign reader could use weight plus cyclic parity labels with the signed wrap correction. See ring.cpp for generation and unrestricted.txt for results. The best possible table size remains open.

FOUR-95–98 working diagnostics. Run `python3 -B ceiling.py` with ring.txt to bound a one-mask-per-label mod 4 reader at power-of-two lengths. With middle.txt run `python3 -B compare.py` for the 64-cell extra middle bit. See ceiling.txt and compare.txt. A rank planner can skip this row at odd weight and test sign parity at even weight. Exact best address count remains open.

FOUR-99–100 working composition. Run `python3 -B combined.py` with expanded.txt and ring.txt for 47 bits on 64 cells. Use setup(), send(index,rows,table) and receive(errors,table,inv) as in the script. A grouped affine union reader would remove the one-mask restriction. See expanded.cpp and combined.txt, and compare the smaller table in union.cpp, union.txt, multiplex.py, multiplex.txt. Reducing the table size at the same rate remains open.

FOUR-101–103 working composition. For the 47-bit reader with a small stored index, compile `g++ -O3 -march=native replay.cpp -o replay` and run `python3 -B tiny.py` with flags.xz. Address to ring and MSE to address use the same calls as combined.py inside tiny.py. Use this variant when stored table size matters more than replay time. See tiny.txt, compact.txt, thresholds.py and thresholds.txt. A built-in folded parity filter could accelerate per-label regeneration. The minimum table size remains unknown.

FOUR-104–106 working composition. Compile `g++ -O3 -march=native lift.cpp -o lift` and run `python3 -B direct.py` with direct.xz for a 47-bit reader using a 4388-byte stored table. Replace replay with cyclic binary folding and affine lift enumeration. Input address or MSE profile as in FOUR-100. See direct.txt, lift.txt and lift_stats.py. Optimal storage remains open.

FOUR-107–108 working composition. For 47 bits without a stored data table compile `g++ -O3 -march=native lift.cpp -o lift`, then run `python3 -B formula.py`. Use setup, send and receive as in the script with a 64-cell ring and 32 MSE values. A folded label reader would generate the 672 blocks from simple.py and solve one affine lift locally. See formula.txt, simple.txt, rule.py, rule.txt, folded.py and folded.txt. Extension of the width rule to other lengths is open.

FOUR-109–110 working rank shortcut. Run `python3 -B paritylaw.py` and `python3 -B balance.py` for binary paired shifts. At full rank and even half-length one restricted rank determines the other. At odd half-length and even weight test the additional parity row. See paritylaw.txt and balance.txt. Efficient direct selection of full-rank masks remains open.

FOUR-111–112 working construction. Run `python3 -B double.py` for balanced full-rank lifts with fold 3 at powers of two. See double.txt for full-rank counts versus usable labels. A general lift planner could partition columns of the folded code into independent double and empty sets. The number of distinct labels from general folds remains open.

FOUR-113–116 working residual rank calculation. Run `python3 -B pairing.py` and `python3 -B orient.py` to compare exact track ranks and evaluate orientations from the smaller matrix. Inputs are half-length, folded mask, double sites and upper singles. Outputs include rank, residual matrix and independence. See pairing.txt, orient.txt, obstruct.py and obstruct.txt for failures. A planner could reject common null vectors before orientation search. FOUR-117 shows this test is incomplete.

FOUR-117–119 working diagnostic. Run `python3 -B uncommon.py` then `python3 -B vanish.py` to test common kernels and compare formal with Boolean determinant counts for the retained failed partitions. See uncommon.txt and vanish.txt. A residual solver should reduce repeated variables before selecting a least-degree term. Efficient scaling past the small examples remains open.

FOUR-120–122 working composition. Run `python3 -B fastlabel.py` then `python3 -B wideword.py` to regenerate a balanced mask by label and read a word via sampling_error. Inputs m a power of two ≥4, label k and sign payload. See fastlabel.txt, wideword.txt, every.py and every.txt. A native fold sampler could replace binary polynomial products in Python. The distribution is uniform before acceptance with fair bits. Universal success and cost after rejection remain open.

FOUR-123–129 rate and enumeration. Run `python3 -B census.py` to count the exact profile multiplicities for q=3 through 20 using mismatch counts with SAMcalc sampling_error comparisons. See census.txt and scan.py. A built-in profile census could return counts and conditional entropy. The all-length rate-one result uses ideal counting and finite-field estimates. Efficient near-rate-one encoding remains open.

FOUR-130–131 composed Markov profile census. Run `python3 -B constrained.py` for exact no-adjacent-ones source probabilities and numerical profile entropy. See constrained.txt. SLC GEN5_ENTROPY used FOUR_CHAIN.json, retained as FOUR_CHAIN in chain.return.json. A built-in weighted census could accept a transition graph and output exact profile probabilities. FOUR-133 extends this to all fixed finite-state Markov sources.

FOUR-132–135 periodic support reader. Run `python3 -B periodic.py` with scan.py to compare cyclic and aperiodic measurements on the same free bits. See periodic.txt. A support-aware inverse could return the possible weights and overlap vector per weight for alternating layouts. Efficient enumeration of all matching words remains open.

FOUR-136–138 working reversible header and mathematical rate-one strip construction. Run `python3 -B ordinal.py` for the header demonstration using constant-weight columns. See ordinal.txt for two insufficient and two sufficient budgets. A header-aware inverse would take k,b,r and the measured profile, returning the candidate index and blank overlaps. Efficient listing for the asymptotic strip construction remains open.

FOUR-139–141 working quadratic completion. With python-flint 0.8.0 run splitword.py, halflist.py and hybrid.py. Given overlaps and invertible even track, recover the possible odd tracks. Given the 32-cell measured profile in hybrid.py, remove the candidate bit and decode. See splitword.txt, halflist.txt and hybrid.txt. An integrated reader could combine SAMcalc inversion and rational polynomial operations. Faster even-track search remains open.

FOUR-142–145 working binary unfolding. Run `python3 -B unfold.py` then `python3 -B stair.py`. Given a power-of-two fold of odd total, target cyclic correlations and entry bound K, return all extensions. See unfold.txt and stair.txt. Native binary elimination would enable an integrated reader. Typicality pruning and the asymptotic strip search are mathematical constructions beyond these finite tests.

FOUR-146–147 rank diagnostics. Run `python3 -B shrink.py` for exact conditional mean deficiencies of small random odd masks (shrink.txt). Input a binary support of power-of-two length, output weight minus restricted paired rank. A rank planner could use the one-sixth bound for typical search costs. Sharp asymptotics remain open.

FOUR-148–150 working charge diagnostics. Run `python3 -B work.py` and `python3 -B loadtest.py` for exact per-round estimates and actual binary nullities along seeded paths (work.txt, loadtest.txt). A decoder could cap each step by accumulated nullity. The faster all-message bound uses shared advice, with deterministic efficient selection still open.

FOUR-151–152 working quota primitive and uniform two-strip construction. Run `python3 -B quota.py` for deterministic subset indexing on self-orthogonal codes and dimension checks (quota.txt). The proposed integrated writer encodes counts before paired orientations to avoid shared advice at exponent 11/96. FOUR-155 subsequently improves this uniformly.

FOUR-153–155 tested potential and mathematical encoder. Run `python3 -B potential.py` to compare conditional rank estimates with independent averages on three small matrices. See potential.txt and work.txt. An integrated three-stage writer could use threshold ranks and chunk selection to achieve the uniform search bound. This full asymptotic implementation remains proposed.

FOUR-156–157 integrated finite demonstration. Run `python3 -B stage.py` for a 128-cell writer with rank-based internal choices and folded reading, then `python3 -B stageshift.py` to exercise the alternate settings. Inputs and outputs in stage.txt and stageshift.txt. The finite heuristic can reject messages if header slots run out. The full asymptotic chunk selection remains proposed.

FOUR-158–160 working direct reader. Run `python3 -B paritycols.py` to read even-weight columns with one marker at q=bk, b even and k dyadic. See paritycols.txt, inherit.txt and stagebounds.txt for checks. A built-in rank test could certify all higher lifts at once. The FOUR-156 layout remains undecided by this sufficient criterion.

### Short Python route for a single marker

Run python3 -B oddpair.py and look for the row beginning 16 16384 16384. All 14-bit inputs were reconstructed. Inspect read for the linear square in characteristic two. The two parity sites are calculated after writing the payload. Keeping them both constant changes the layout. FOUR-167–169 give the derivation. For the grouped alternative try python3 -B critical.py and python3 -B pinned.py (FOUR-161–166).
Extension FOUR-171–174 uses python3 -B extra.py for 50% more addresses with at most sixteen candidates. Run python3 -B rootlaw.py to see why the unrestricted binary list has exponential mean size.
Try python3 -B almost.py for FOUR-175–178. The fourth column is the excluded fraction of the reflection budget. Use python3 -B optimum.py for the small exhaustive jump census.
For the strongest fixed-track whole-bit result run python3 -B asymmetric.py. Read the row starting 64, checking the accepted fraction exceeds one half. The odd track carries enumeratively addressed data (FOUR-179–181).
For both tracks run python3 -B half.py. The last row starts with 64, followed by address count, 20 tests and 1 heavy word. Use quarter.py for four rows. The earlier quarter_light.py skips heavy words. See FOUR-182–185.
Run python3 -B surplus.py for the matrix diagnostic in FOUR-186–187. Last three columns are minimum, mean and maximum surplus rank. The forty samples per row concern rank only.
FOUR-191 uses surplus_gap.py offline for inputs only. Inspect FOUR_GAP_BOUND.return.json and FOUR_RATE_BOUND.return.json for native lower endpoints. On a live service use fresh keys and matching because links. Skip the rejected _VALUE attempts.
Run python3 -B aggregate.py to see the per-weight plan recover all 90 addresses. This test selects the attained surplus for each trial. FOUR-193 gives the public thresholds for a full encoder. The fallback comparison is in FOUR_ESCAPE.return.json.
For an end-to-end example use python3 -B outer_check.py with python-flint. Compare outer_direct.py offline. Expect mode numbers 29,31,31 and identical paired integers. See FOUR-196–200 for deliberate stress settings.
For large dyadic sizes run python3 -B fullscan.py. Last three rows begin 512 2643 235. See dyadbyte.py for the internal SAMcalc byte convolution and dyadinverse.py for the q² fold bound. These are local Python compositions.
Run python3 -B allnoise.py for a sharp-radius decoder. The last line should read midpoint rejected. The q=5 row includes 60 nearest-rounding corrections. allscan.py supplies fast centered transforms and certified cosine tables.
For FOUR-212–216 run python3 -B rowbounds.py. Use contrast.py to see the binary rival at 25. Preserve the forward residual test at noise above 1/32.
sumround.py illustrates largest fractional parts through strict 1/26 with exact inversion. The larger radius needs the residual test. See FOUR-217–220.
For promised noise run python3 -B onecheck.py. The last eight rows show swaps in both directions. narrowcert.py supplies the short-order SAMcalc checks. This fast reader assumes valid data.
For the five-free bound run python3 -B relations.py > relations.txt before lowrelations.py. Then run minors.py, torsion.py, short17.py, short17b.py and lift17.py with python3 -B. The two patterns are lattice changes. Binary attainment is a separate question.
For orbit certificates use python3 -B orbitcert.py and python3 -B orbitdual.py. Expected outputs include 1964 and −26, then a bound above 2.3165. The floating search is optional.

For a finite impossibility example follow the five offline shell lines in REPORT.md FOUR-237–239. Read both count files before interpreting the empty match file. The short search orb3.cpp alone cannot decide existence.

FOUR-240–242 working composition for binary q≥2 with 5∤q and absolute scan error <1/17. Run python3 -B decode17.py offline. solve(q,y) takes ordered half-scan readings, returns folded jumps, list length and iterations. Proposed calculator option for robust inverse using native_cos, _integer_convolution and ordered subset checks. See allscan.py, robust.py, scan.py, decode17.py, decode17.txt (two midpoint rejections), list17.cpp, list17.txt, ordered17.cpp, ordered17.txt. The 205 bound is sufficient. The smallest worst-case list remains unknown.

Prefer the working offline tournament for larger lists (FOUR-243–245). Run python3 -B duel17.py. With the same inputs as decode17.solve, tournament returns jumps or None, candidate count and size trials. It uses one post-inversion SAM convolution transform and sparse integer corrections. See duel17.txt for boundary controls and a 17-candidate case, decode17.py and allscan.py for dependencies. For sparse separation see FOUR-247.

Working composition FOUR-246–248. Run python3 -B separator_test.py and python3 -B separator_more.py offline, compare separator_test.txt and separator_more.txt. Given prime divisors and full sparse jump difference on a five-free ring as in FOUR-243, separator.py uses native_pi and native_sin for geometric interval means and returns a distinguishing size. The order-11 failure in separator_initial.py and separator_initial.txt motivates the revised ratio-three rule. Automatic precision extension on width assertion remains proposed.

FOUR-249–253 working sparse size planners. For five-free length and full jump difference D of ℓ¹ norm ≤24 use sparse23.witness(q,D) to separate by 2/17. For arbitrary ring and amplitude use anysize.size(q,D) for max(2/25,2‖D‖₂/61). Both assume integer symmetric zero-sum D with even fixed sites, as a nonempty dictionary of nonzero entries. Neither requires prime divisors. Run python3 -B sparse23.py and python3 -B anysize.py offline. See sparse23.txt, anysize.txt, separator.py, separator_test.py, scan.py, allscan.py. A public wrapper for native_sin interval sums would help. The smallest sufficient multiplier cutoff is unknown.

FOUR-254–257 proposed randomized sampling_error size. For length q use a uniform residue, multiply independently by each prime divisor p with probability 1/(p²+1), reflect and replace zero by one. This gives the sharp all-length expected squared difference guarantee H/900 on the integer jump lattice. Binary sharpness remains open. Offline shell control python3 -B size_law.py uses TernaryBall.sqrt and exact ratios (size_law.txt, scan.py). Live SLC positive log check FOUR_SIZE_LAW.json, FOUR_SIZE_LAW.submitted.json, size_return.txt. Use a fresh key for another live submission.

FOUR-258–262 settle binary sharpness of the sampling law asymptotically for all lengths. Working offline spectrum writer example python3 -B binary_power.py uses allscan.py, scan.py, _integer_convolution and TernaryBall.sqrt. See binary_power.txt for the relative error and orthogonality check. Proposed extension from three classes to bounded signed Fourier targets away from zero by probability synthesis and balanced rounding. The exact finite-length minimax law remains open.

FOUR-263–267 working design calculator. Run python3 -B bias_law.py, see bias_law.txt and scan.py. Given omitted prime powers, reciprocate norm2(p,a) and multiply with TernaryBall for a finite efficiency guarantee and asymptotically exact value. Proposed sampling_error option to select prime multipliers with a reported power bound. Calibration by total variation alone fails by FOUR-265. Finite binary optima remain open.

FOUR-268–273 theoretical erasure budget for W. For prime rings compare a missing folded size m to √q. Losing m=o(√q) is asymptotically free, m=O(√q) preserves positive efficiency and m/√q→∞ causes collapse. See REPORT.md FOUR-269 for simultaneous losses, FOUR-271 for proposed probability-to-block rounding, FOUR-272 for composite density condition. These asymptotic estimates are derivations. Finite transition constants remain open.

FOUR-274–278. Proposed warning for missing sample sizes using prime density at submultiples. Adjacent sizes can have opposite asymptotic effects. Run python3 -B cliffs.py offline for the working density computation with sieve_primes and TernaryBall, see cliffs.txt, scan.py. Finite h=2 tests cover weights. See REPORT.md FOUR-274 for the growing-h theorem. A full finite efficiency classifier remains open.

FOUR-279–284. Experimental design for arbitrary protected erasure patterns with W. Run python3 -B mask_law.py and python3 -B all_masks.py offline. These working placements use sieve_primes with general integer CRT. See mask_law.txt, all_masks.txt and correction to mask_law_initial.py in mask_law_initial.txt. A proposed general CRT operation would accept pairwise coprime moduli and residues and return the least nonnegative solution and period. The finite tests omit asymptotic density extensions. Smaller sufficient rings remain unknown.

FOUR-285–288. Prefer the all-length √q prefix transition over the earlier sufficient exponent 1/3. Given q and missing initial length r, compare x=r/√q. Under conditioned W, x→0 preserves efficiency and x→∞ destroys it. See REPORT.md FOUR-286–288 for the analytic bounds. A finite calibrated guarantee at x near one remains a proposal.

FOUR-289–292 mathematical extension. No change of size distribution above r rescues asymptotic efficiency for r/√q→∞. The proposed constrained rounding of block menus in REPORT.md FOUR-290 would take probability menus and d normalized tests and preserve each test within 4d. This existence construction has no finite runtime bound or implementation here. The working single-mode binary_power.py, binary_power.txt illustrates spectrum synthesis separately.

FOUR-293–295. Proposed four-tone construction for quarter-full records, conditioned W. See REPORT.md FOUR-294 for the alias correction before balanced rounding. The distinct half-full approach via python3 -B quarter_search.py and python3 -B quarter_three.py needs NumPy. Both rank searches yielded empty outputs quarter_search.txt and quarter_three.txt. Half-fill sharpness remains open.

FOUR-296–300. Half-fill sharpness for conditioned W follows on constructed lengths. Working interval correction python3 -B fib_correct.py uses allscan.py, scan.py, _integer_convolution. See fib_correct.txt. Proposed two-interval operation takes zero-sum endpoint-zero response vectors at coprime lengths and returns a scaled rotation solution. Full harmonic synthesis is a derivation. Optimized distribution at critical scaling remains open.

FOUR-301–304. Proposed priority rounding takes ordered unit-bounded tests and fractional cells, returns unbiased bits with expected squared error ≤8i at rank i. Existence argument only. Run python3 -B rank_mix.py for the working priority cost calculator using sieve_primes and TernaryBall. See rank_mix.txt, scan.py. Uniform rounding noise relative to an ideal spectrum leaves ideal synthesis open.

FOUR-305–311, theoretical extension of priority rounding. At primorial lengths above the critical prefix, a probability cap only on the exceptional set in REPORT.md FOUR-308 suffices for the sharp C⁻⁴ exponent. Proposed sparse warning based on preimages outside writable multiples. No finite implementation of the six-interval synthesis. See rank_mix.py and rank_mix.txt for the single-pool cost component. Unrestricted allocation remains open.

FOUR-312–317 remove the cap on the primorial sequence by a proposed two-marker construction. Run python3 -B marker_cancel.py with allscan.py and scan.py. Expected marker_cancel.txt has zero in the penultimate column, including the contrast with unextended targets. The complete construction is an asymptotic argument, with other lengths and sharp constants open.

FOUR-318–324 extend the critical exponent to lengths with sufficiently many medium prime divisors, allowing odd parity and repeated prime factors. Run python3 -B odd_clear.py using allscan.py and scan.py for exact convolution controls (odd_clear.txt). Proposed interval-kernel correction is described in REPORT.md FOUR-322. The full optimized critical construction on prime lengths remains open.

FOUR-325–332. The critical exponent also applies on prime powers. Run python3 -B block_shape.py for working denominator and balanced rounding controls. See block_shape.txt, scan.py and allscan.py. Proposed cumulative binary writer accepts integral-total probabilities in [3/8,5/8], uses groups of 10–19 and returns a fixed-weight word with suppressed low-frequency error. The complete spectrum construction remains analytic.

FOUR-333–337 combine the earlier analytic constructions. Every limiting optimized curve has exponent four with possible subsequence-dependent constants. The slow-prime case uses both marker types. For component demonstrations use python3 -B fib_correct.py, marker_cancel.py, odd_clear.py and block_shape.py separately with matching .txt outputs. No full finite synthesis implementation.

FOUR-338–342 working repeated-sum scan and odd-size writer. Recommended public operation with L,N, sum pattern and folded difference counts returning E via d² E_L(m/d)/N. Run python3 -B compressed.py and python3 -B pulse_writer.py with SAM _inverse and _integer_convolution. See compressed.txt, pulse_writer.txt, pulse_exact.txt and REPORT.md FOUR-342 for cell lookup and controls. Dependencies scan.py, allscan.py, decode17.py, robust.py. The smallest denominator-clearing scale was not optimized.

For a small writer example run `python3 -B primitive_counts.py`. Read the L=28 line as triples of size, minimum repeat count and pulse amplitude. Compare sizes 3 and 7 with 185 and 4 repeats respectively. Then run `python3 -B quarter_index.py` to see why quarter pulses at odd quarters have a direct divisor algorithm (FOUR-343–348). These are offline Python examples. Duck Essentials could include the primitive normalization and mirror parity rule alongside the inverse.

Run `python3 -B staircase_check.py` offline after quarter_index.py. The last two columns count distinct Y values and neighbor sums. The raw waveform alternates signs relative to Y, so the neighbor sum corresponds to a raw difference in magnitude. See FOUR-357 for the exact filter test, including its sampling convention.

For exact finite prediction run `python3 -B window_predict.py`. On the last line, 15015 positions give 15015 transcripts at window length 12, the largest prime minus one. The previous line has 13860 transcripts. The fourth column is the mean squared residual from grouping by observed sums. See FOUR-366–367.

Run `python3 -B hit_reader.py` offline for a position reader without the window_predict.py enumeration. Expect “167 1379 996 four recovered” followed by “ambiguous” from the deliberately shortened window (FOUR-369).

For bounded errors use `python3 -B hit_noise.py`. The last row starts 127 161 852 97, giving largest prime, bit length of period, window and tightest prime. Read FOUR-371 before applying the radius since the input is raw and the budget normalized.

Run `python3 -B certify.py` to test the entire error box with one lower corner (FOUR-375–376). The histogram gives first successful multiple of the largest prime. A rejection means this test did not certify the position.

Prefer `python3 -B hit_closure.py` for short finite windows. In the last line (3,2,23) means 23 positions needed three multiples of 509 with ascending certification and only two with closure. Compare `python3 -B joint_hits.py` for the effect of stopping after two parallel passes. Read FOUR-382 for why the singular product law controls the observation budget.

Run `python3 -B sign_cov.py` for the finite unit permutation calculation. The first three direct-period covariance results are 0, −2, −6. Compare the line for g=9 with FOUR-402.

Run `python3 -B direction_cov.py` for a degree-two moment example at g=3^50 times 5·7·11. Expect 320 in the last row. Read FOUR-407 for the exact sum and FOUR-406 for the size condition.

For the shortest universal negative construction run `python3 -B extremal_cov.py`. Its first line counts 6856 tests. The six following rows show arithmetic equality in the two- and five-factor phase bounds.

For a small exact orbit hull use `python3 -B -c 'from orbit_cov import solve; solve(14)'`. The row starts 14 22 67 and ends in five copies of 3. The full table includes much longer computations.

To skip the full hull run `python3 -B -c 'from orbit_fast import solve; solve(13)'`. Expect 871 visited nodes and minimum −3881/11264. For the length-51 lower bound use the separate C++20 instructions in REPORT.md FOUR-422.

For a three-mark example using public Python methods only, paste the code in REPORT.md FOUR-424. At size three expect −i. Run python3 -B three_phase.py for the full row from three_phase.txt. This uses binary_phase.py, multilevel.py and tri_shared.txt. The integer extension in FOUR-425 gives Duck Essentials a way to teach why nested masks matter.

For the uniqueness of 17 run the three offline commands at FOUR-434. In quartic.txt only one MATCH appears. In hex_phase.txt there are five matching cubic lengths and no sextic match. Read phase_verify.txt for actual sampling_error differences.

For a standalone public SAM demonstration run `python3 -B six_phase.py`. Each multiplication of the size by ten rotates the two trits one step. Look for +0, 0+, -+, -0, 0-, +- and 3969 verified products. The trits represent coefficients in the basis 1, exp(iπ/3). The multiplication law in FOUR-435 is a composition.

For the one-size reader run `python3 -B seven_levels.py`. Read sizes 2 and 4 then 8, remembering that the table begins with size zero. The answers 3,2,−1 multiply modulo seven. See FOUR-440 for the positions and FOUR-441 for what precision guarantees.

For global uniqueness run `python3 -B seven_bound.py > seven_bound.txt` then `python3 -B seven_exclude.py`. The former keeps periods 21 and 157. The latter tests the first harmonic at 157 and the fifth at 21. See FOUR-449 for the exact comparison, including the doubling at 21.

Run python3 -B seven_records.py for the two sparse and 33 heavier pairs. Run python3 -B table_code.py for the full 1023-bit case. Read its last row as k, ring length, choices tested, bits, inverse iteration count. Then python3 -B trit_code.py tests the later polynomial stage alone. Duck Essentials could include the distinction between a fixed difference and two variable individual scans.
