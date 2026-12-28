# Recovering cyclic mismatches
Built-in sampling_error computes phase errors on binary rings. FOUR-01–03 compose it with internal _inverse for exact jump correlations, assuming all sizes through half the period. Run python3 -B scan.py for 11001010 and exhaustive checks. Optional live solve FOUR_SCAN and singular control FOUR-04 use GEN3_COMPLEX_SOLVE. Reconstruction of the original arrangement from these invariants can be ambiguous.

## Correct noisy measurements
The working composition in robust.py uses the same inverse, then a parity-aware list of corrections. For q≥2 integer rings and rational half-scan observations within strictly 1/25 per measurement, robust(q,y) returns the folded jump correlation starting at zero. Run python3 -B robust.py. FOUR-05–09 describe accuracy and controls. Binary realizability outside the promise is unresolved by this operation.

## Known weight
FOUR-10–12 improve separation when E(1) is fixed. Offline python3 -B weight.py computes the equal-weight binary minima q=4…18 using the rational forward map. The universal sharp gap remains open.
FOUR-13 adds python3 -B known.py, using a two-constraint edit table at exact E(1). Returns folded correlations under the strict bound in REPORT.md.

## One-marker binary strips
Working composition FOUR-14–20. With n≥2 bits at sites 3i+1, a marker at zero and other sites zero on 3n cells, sampling_error and rational inversion recover the oriented payload. Run python3 -B reference.py for exact and noisy examples. Run python3 -B layouts.py and python3 -B optimal.py for the finite layout checks. Sharp noise tolerance is open.

## Optimal one-marker placement
For q≥8 use flexible.py best(q) for arbitrary raw binary sites, or capacity.py plan(q) for isolated lags. Both are working compositions using sieve_primes. Run python3 -B flexible.py and python3 -B capacity.py. FOUR-21–24 give the exact capacity, controls and boundary cases. The model fixes a single one and all nonpayload cells zero otherwise. Multiple markers are outside this theorem.

## Two-marker sign retrieval
FOUR-25–28. Offline python3 -B prime.py composes sampling_error, _inverse, packed_product and finite series recovery on twice an odd prime. python3 -B composite.py supplies the counterexamples. python3 -B two.py searches small lengths independently. Global finite capacity remains open.
FOUR-29–32 add a working power-of-three repair with packed_product and Phase9. Run python3 -B ladder.py and python3 -B pins.py. This optimum fixes the odd track and the first two even sites. Mixed prime factors remain outside this calculation.
FOUR-33–37 give placement for every even length 2n with n≥3 and exact optimal zeros within this layout for n=pq distinct primes. Use python3 -B universal.py and python3 -B mixed.py. General placement uses sieve_primes. Efficient general decoding remains open.

## General inverse and lists
FOUR-38–43 supply the direct decoder missing from the initial placement experiment. Use python3 -B spectrum.py and python3 -B fiber.py with python-flint 0.8.0 for exact polynomial factorization. Given a compatible example at a prime power, python3 -B waves.py tests the standard-library component counter. General sign enumeration can still grow with the number of divisors.
FOUR-44–49. Given a compatible track, links.py finds independent sign choices for cube-free half-lengths and some further cases by integer residue projections. python3 -B witness.py demonstrates a three-word branch at n=24. A general independent-component rule fails there.
FOUR-50–55 complete prime-power placement under the interleaved assumption. dyad.py tests for collisions with exact sums on a paired binary tree. odd.py decodes the p≥5 constructions with packed_product and integer series lifting. Run each with python3 -B. These operations require no external library.
FOUR-56–59 add standard-library constructions at any q≥12 (strip.py) and at q=5n for the tested prime-power layouts (fifth.py). Sampling errors, rational inversion and packed_product recover ordered words. Exact unrestricted capacity at general odd q remains open.
FOUR-60–65 add symmetry testing for dense binary layouts. Run python3 -B dense.py to check sampling_error collisions and python3 -B ruler.py for placement. Independent C++ enumerations bound three-marker recovery through length 42. Larger lengths are open.
Encoded-message experiment FOUR-66–70 uses sampling_error and rational inversion with an added binary column solver. Run python3 -B channel.py. Dictionary construction is exponential in m for q=4m. Global encoded capacity remains open.
FOUR-71–75 supply on-demand message encoding under specified public fields. Run python3 -B reader.py with python-flint 0.8.0. The 25-bit setting is guaranteed. The larger short-field examples cover selected messages. Standard-library SAMcalc provides measurement and inversion, python-flint supplies binary polynomial factors.
FOUR-76–81 offer modulo-eight encoding with affine collision counting. Use python3 -B joined.py for a combined 64-cell code or python3 -B mod8.py for list statistics. Exact rank sums and sampling_error require standard Python. The asymptotic count need not be attained by the finite skipped-event algorithm.

### Routing by output collisions (FOUR-82–89)
Composed sampling_error and exact profile inverse plus Python binary elimination. Run `python3 -B discrete.py` for fixed odd sum supports at q=4m. Encode by counting ordered collision pairs under readable parity prefixes. Decode with the same prefix capacities and a final local enumeration. FOUR-82 gives a lower rate bound across masks. Efficient joint outer mask selection at that rate remains open. Mixed-length rank diagnostics use python-flint in mixedrank.py.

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

### Binary track completion (FOUR-161–170)

For dyadic n≥4 recover n−2 data bits from sampling_error at sizes 1…n on a ring of length 2n. Run python3 -B oddpair.py. One marker and two parity bits suffice by a four-root binary solve. The more general known odd-weight track reader assumes exact overlaps and the other track's odd weight and even-index parity. For even b and dyadic k≥8, python3 -B pinned.py gives a grouped alternative at length bk. Run python3 -B critical.py for the paired rank law. All three use additional Python binary elimination. The best redundancy for general layouts remains open.
FOUR-171–174 extend the single-marker composition to 3·2^(n−3) messages for dyadic n≥8 via exact pair sums and parity. Run python3 -B extra.py. Optimal finite address count remains open in general.
For optimal whole-bit placement on one marked dyadic ring run python3 -B almost.py and python3 -B optimum.py. FOUR-175–178 cover exact count MSE, linear elimination and enumerative addressing. The remaining gap is in fractional bits. Tests above half-length 128 in almost.py exercise ranking only.
FOUR-179–181 achieve optimal fixed-track bits for dyadic n≥64. Run python3 -B asymmetric.py. SAMcalc sampling_error, _inverse and packed_product combine with Python finite-state counts and binary linear algebra. Exact best fractional capacities remain open.
Both-track polynomial reader FOUR-182–185. Run python3 -B half.py for the two-row layout and python3 -B quarter.py for four rows. SAMcalc sampling_error, _inverse and packed_product plus Python binary quotient solves separate the periodic and high-order data. Open question is how far polynomial rate can rise.
FOUR-186–187 convert shortened binary rank into a support/sign count. Run python3 -B surplus.py to measure the rank. Additional Python algebra, no aggregate writer tested.
FOUR-188–192 now give a typical lower bound for all bases. Run python3 -B surplus_gap.py to prepare the entropy and rate comparisons. Retained GEN5_LOG_EXPRESSION and GEN5_LOG_EVALUATE results FOUR_GAP, FOUR_RATE and their _BOUND extensions certify the margins. Efficient aggregate selection remains open.
FOUR-193–195 resolve asymptotic indexing by short descriptions. python3 -B aggregate.py exercises inner radix-five/sign recovery, excluding the outer compressor. See FOUR_ESCAPE.return.json for the SLC inequality. The onset of the asymptotic guarantee remains to be quantified.
Outer fallback FOUR-196–200 now implemented. Run python3 -B periodic_escape.py, python3 -B cutoff.py and python3 -B outer_check.py (last requires python-flint). Full scan at n=64 tests two modes with forced parameters. The n=4096 mask test exercises compression only.
Fast scans FOUR-202–206. Run python3 -B dyadbyte.py for SAMcalc _integer_convolution on dyadic binary scans through 16384 and fullscan.py for integrated 2643-bit decoding. No live service required. General lengths remain open for this fast method.
All lengths FOUR-207–211. Run python3 -B allscan.py for integer scans and python3 -B allnoise.py for noisy binary data. SAMcalc native_pi, native_cos and internal _integer_convolution with Python unit indexing give ≤3 candidates at strict error 1/25. Tightness of three remains open.
FOUR-212–216 give sharp row norm 16 via grouped Fourier series and SAMcalc sieve_mobius_omega. Run python3 -B rowbounds.py and python3 -B contrast.py. Individual rounding works through 1/32. The sharp protocol through strict 1/25 retains forward checking.
FOUR-217–220 sharpen rounding by imposing the sum constraint. Run python3 -B sumround.py, then sinebound.py for the SAMcalc 60-trit certificate. The strict radius 1/26 is sharp for this rule.
FOUR-221–224 give a one-reading repair for binary MSE errors strictly below 1/25. Run python3 -B onecheck.py. Finite precision rechecks multiples of five, exact inversion only multiples of 25. Unpromised data need full verification.
Five-free lengths FOUR-225–231 have sharp lattice gap 2/17, binary attainability open for larger multiples of 17. Independent integer moment classification uses relations.py then lowrelations.py, minors.py, torsion.py, short17.py and lift17.py.
FOUR-232–236 exclude the second binary pattern and bound the first by 17-site orbit constraints. Run python3 -B orbitcert.py and python3 -B orbitdual.py. Only the exploratory spectral17.py requires NumPy. Binary attainability of the first remains open.

FOUR-237–239 combine native_cos and native_pi with external C++17 set and run enumeration. Use python3 -B orbit3.py and the pipeline in REPORT.md to exclude binary equality on 51 cells via 23 heavy targets. Larger admissible scales remain open.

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

### Minimum repeat writer and pulse statistics · FOUR-343–352

Run `python3 -B primitive_counts.py` and `python3 -B quarter_index.py` for SAM rational inverse compositions and an independent divisor staircase. For L divisible by four, active first half and equal weights, compute least repeats for reflected odd-size responses vanishing at one. L=28 at t=7 costs four. The odd quarter case needs only the radical for the repeat count. The limiting distribution proof uses independent prime residues outside SAM. FOUR-353–358 resolve density and the filter dichotomy below.

### Classify count filters · FOUR-353–359

For uniform index modulo twice an odd primorial r, take the paired staircase W_r/r once per pair. A fixed nonzero real finite filter has a smooth limiting density if its coefficients sum to a nonzero number. Otherwise the limiting law is singular continuous with a full-measure set of Hausdorff dimension zero. This is an analytic extension of the SAM quarter pulse. Run `python3 -B staircase_check.py` for the finite identities underlying it, including the 5009 versus 32 comparison at 15015. Rates of approximation to these laws at arbitrary thresholds remain to be quantified.

### Predict a count from adjacent sums · FOUR-360–367

Offline Python, `python3 -B window_predict.py`, groups exact sums from quarter_index.py. On odd squarefree r>1 the largest prime minus one sums identify the position exactly. For the infinite staircase the analytic prime-hit decoder assumes arbitrarily accurate input and settles each label eventually. Optimal mean squared residual behaves as π²/(16 n log n) given n exact sums. Precision costs remain open for this infinite decoder.

### Direct position recovery · FOUR-368–370

Run `python3 -B hit_reader.py` for the exact finite reader. Given sorted odd prime factors and consecutive normalized sums at the threshold, denominator tests and SAMcalc GaussianInt.pow_mod recover a position even on a 1379-bit period. The optimal precision between Ω(P/log P) and O(P) remains open at largest prime P.

### Robust position reader · FOUR-371–373

Run `python3 -B hit_noise.py` for exact class scoring, ascending prime correction and SAMcalc GaussianInt.pow_mod. For supplied prime factors and n readings, budget returns a sufficient normalized radius and bottleneck prime. The long-window precision order is sharp, the minimum length for it remains open.

### Pointwise certification · FOUR-374–378

Run `python3 -B certify.py` for normalized measurements on supplied odd prime lists. SAMcalc GaussianInt.pow_mod handles position recombination. Testing the lower corner suffices to determine uniform success. The sharp leading constant two is for this reader on random primorial positions. A joint reader could behave differently.

### Joint position recovery · FOUR-379–386

Run `python3 -B joint_hits.py` and `python3 -B hit_closure.py` for normalized error-box certification. The second script continues to singleton closure and recovered all 30 seeded positions at P=509 by 1018 observations. Uses SAM GaussianInt.pow_mod. At radius c/P the asymptotically optimal coefficient on P log P/log log P for uniform odd primorial positions is 1/Pr(F>2c) for 0<c<1/2. Exactly at the threshold the limiting success fraction is open.

### Boundary prediction · FOUR-387–391

The leading equality in FOUR-382 succeeds when ρ has finite derivative at the chosen c, including almost every c. The analytic second coefficient is one in the normalization of FOUR-387. The equality at that second term remains open. For the underlying finite decoder run python3 -B hit_closure.py.

### Conditional correction series · FOUR-392–396

Analytic extension outside SAM of the prime-block conditioning method. For real r>2 and almost every valuation profile, the series in REPORT.md FOUR-392 has a smooth density with sharp Fourier logarithmic power. Example r=4 gives P=|t|^(1/3) and infimum Gevrey order three. This proof has no numerical dependency. For the related finite conditioning identities run python3 -B staircase_check.py, which checks FOUR-359 only. Further iterated logarithms remain open.

### Sign of residue covariance · FOUR-397–403

Run `python3 -B sign_cov.py`. Compose SAM GaussianInt.mod unit permutations with exact inner products. At fixed gcd g, negative covariance is possible iff g does not divide 24. Four auxiliary primes suffice. Exact two-prime classification remains open outside the stated family.

### Compressed unit sums · FOUR-404–408

Use `python3 -B direction_cov.py` with SAM floor_moments. Given g and its distinct prime factors, evaluate each projected inner product with 2^ω(g) calls. For sufficiently large g the two-prime sign question has a parity criterion. The full exceptional set is unresolved.

### Sharp negative phase bounds · FOUR-409–412

Run `python3 -B extremal_cov.py` for the universal three-prime construction and six exceptional cubic pairs. SAM GaussianInt.mod applies unit permutations. The analytic bound classifies equality at every factor count. Best strict values when equality is excluded remain open.

### Optimize arbitrary factor counts · FOUR-413–418

SAMcalc _inverse validates simplex membership in orbit_cov.py. Try `python3 -B -c 'from orbit_cov import solve; solve(14)'` for the 22-point example in orbit_cov.txt. The minimum divided by 2^k V stabilizes universally. The least universal bound is unknown. Full hulls can be expensive even at small g.

### Translated score search · FOUR-419–423

Run `python3 -B orbit_fast.py` for 21 exact optimizations including gcd 13. The rational cyclic cap uses SAM _inverse. The longer threshold challenges use C++20 as in REPORT.md FOUR-422. The proven universal saturation lower bound is 51.

### Four phases and multilevel sampling · FOUR-424–429

Use the standalone public Python example in REPORT.md FOUR-424. Two three-mark binary rings give a multiplicative Gaussian unit on nonzero sizes mod 17. Run python3 -B multilevel.py with tri17.txt for arbitrary integer height scans by nested binary masks. Both sharp integer lattice cases are realized. The first binary pattern at larger scales remains open.

### Classify all three-mark imaginary channels · FOUR-430–434

Run quartic.py, hex_phase.py and phase_verify.py with Python 3.11+. SAM _inverse needs two coordinates per eligible orbit. Only 17 supports order four, five lengths support order three. Both records must have exactly three marks. Higher weights remain to explore.

### Six phases in two trits · FOUR-435–439

Run python3 -B six_phase.py. Two 63-cell binary rings give two balanced trits via sampling_error and format_trits. The order-six minimum of eight marks is proved under the imaginary channel requirement. The finite atlas covers all lengths through eight marks. A census for larger weights remains open.

### One-size dial · FOUR-440–444

Run python3 -B seven_levels.py for a 21-cell multiplication table from sampling_error. The difference-only channel tolerates errors strictly below 1/42 on each MSE. The rotated projection optimization includes both weights up to eight after complementing. Larger weights are outside this census.

### Global multiplication-table certificate · FOUR-445–449

The seven-level table is unique among all scaled binary MSE differences surjective and multiplicative modulo seven. Use seven_bound.py to enumerate the finite candidate set with SAM _inverse and seven_exclude.py for 50-trit harmonic exclusions. Which binary records realize this profile on each multiple is a separate problem.

### Compute and store on the same rings · FOUR-450–457

Run python3 -B table_code.py for a fixed interval edit on 21k binary cells giving the full seven-level difference and 2k−1 bits in either scan. SAM convolution and verified inversion recover 1023 bits at k=512. Run python3 -B trit_code.py to use only residues of the two extracted bands. The 131071-bit run is band-only. seven_records.py enumerates minimum-period pairs. All possible edits at larger periods remain unclassified.
