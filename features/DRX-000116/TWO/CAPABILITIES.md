# How much did a sensor miss?

Built in, low-first Gaussian carries with denominators prime to three. Try python3 -B -c 'import samcalc_v3_1 as s; print(len(s.carry_table()[0]))' for the U345 state space of TWO-1–3.

Composed, python3 -B scan.py counts exact lists from zero. python3 -B certify.py checks the two-mask worst case for every width. Other rotations remain open. See REPORT.md TWO-1–3.

Live SLC, GEN5_ENTROPY on exact probabilities from uniform input. See TWO-4 and entropy.json. Use ./native show TWO_SWITCH3 in the original session or inspect entropy.full.json offline. Proposed labeled transitions in UPDATE_INDEX.md.

Composed, python3 -B typical.py bounds how much information each step loses on iid uniform pairs using transfer_recurrence and native_log. See TWO-6 for the stationary argument, TWO-7–8 for the limits of exact prediction. python3 -B support.py and python3 -B rates.py give two complementary counts and growth bounds (TWO-5). Tight tail exponents remain open.

Composed exact schedule rule TWO-9–12. Run python3 -B -c 'from factor import formula; print(formula("010010"))' expecting 75 with spacing.txt present. Use nonempty binary strings and default rotation. Other rotations require their own laws.

Composed, run python3 -B triangle.py to compare worst lists at a wider trit scale with exact Gaussian carries. Run python3 -B spectrum.py for the Phase9 and transfer_recurrence route. TWO-13–16 cover the assumptions, a failed model and exact spectrum. The theorem extends to odd bases, direct carry_step validation uses powers of three. Typical rates for wider blocks remain open.

Grouped entropy bounds (TWO-18–20). Run python3 -B -c 'from block import run;run(2,5)' for the D=9 interval. Use python3 -B ceiling.py for the all-width upper bound on extra information. TWO-23–26 below give the wide-alphabet limiting constant and a certified interval.

Composed, python3 -B labels.py checks integer labels against Gaussian arithmetic. python3 -B continuum.py bounds comparison entropy using exact Bernstein coefficients and certified logs. TWO-22–24 give the wide-alphabet limit for uniform independent inputs. The convergence speed in D is not optimized.

Composed, run python3 -B couple.py and python3 -B error.py for the finite comparison coupling and rate bounds TWO-25–27. These hold with prescribed measured inputs or deterministic feedback under fresh uniform hidden digits. Optimal error order remains open.

Composed, python3 -B adaptive.py and python3 -B replay.py find and replay the first gain from controlling a visible trit. python3 -B criteria.py and python3 -B ties.py compare objectives. python3 -B commands.py bounds fixed periodic rates. See TWO-28–32 for the −i frame and uniform source. The best infinite feedback policy remains open.

Composed, python3 -B gap.py then python3 -B lag5.py and python3 -B finitegap.py. TWO-33–35 turn a 38-state policy into a certified entropy gap against every fixed command sequence. Requires the ternary −i frame, known policy and iid uniform hidden coordinate. Lag-three comparison unresolved by lag4.py.

Composed, python3 -B reader.py plays the 128-grid policies with the saved potential files. TWO-36–39 cover the one-coordinate posterior and disjoint lag bands. Rebuild using python3 -B sandwich.py 128 L for L=1,2,3,4 and python3 -B fine.py 320 L for L=3,4. The comparison beyond four is open.

Composed, python3 -B program.py synthesizes an attainable transcript for an exact rational posterior (TWO-40–41). python3 -B survival.py checks the memory lifetime law (TWO-42–43). The commands choose a possible branch. Its readings are stochastic, and shortest realization remains open.

Composed, python3 -B routes.py solves the abstract nonreset ratio objective for reduced targets in the demonstration range. python3 -B compare.py checks both physical witnesses by actual transition counts. python3 -B loops.py verifies equal predictions with different branch sizes. TWO-44–46 supersede the open shortest-route question for the specified nonreset target. Unconstrained reset paths remain a different problem.

Composed full route optimization TWO-47–49. Run python3 -B full.py for one branch starting at zero including resets, python3 -B auditfront.py for five efficient stopping times. This resolves the zero-start case left after the nonreset examples. The general number of efficient times is open.

Composed, python3 -B checkpoints.py checks reusable whole-map programs via packed Gaussian basis vectors. TWO-50–52 give m+1 efficient choices under m repeated map requirements. A single final target can have shortcuts.

Composed inverse branch pruning under TWO-53–54. python3 -B prune.py checks the unrestricted first four powers. python3 -B short.py constructs words in the branching interval at very large denominators. python3 -B slack.py checks the decreasing integer resource for finite frontiers. The C++ acceleration in REPORT.md is an additional instrument.

SLC-assisted log compression TWO-55. python3 -B gain.py builds the payload offline from replay.txt. Inspect gain.full.json or ./native show TWO_GAIN_ID during this run. A live rerun requires a fresh key. The identity is also checkable by the product ratio in TWO-30.

Additional instrument TWO-56–57: fast.cpp with scale.txt and limits.txt. REPORT.md TWO-53 supplies exact build and run steps. The checked inputs extend to six powers, beyond which the present 128-bit bounds would have to change.

Composed posterior design TWO-58–61. For any requested number m+1 of efficient times, python3 -B stagespace.py illustrates the first twelve stages, with no checkpoints required. Use step(P,spacing(i)) beginning at (3,1), i=1,…,m. Choose j long programs X among m copies, separating each update from its predecessor with the prescribed A stretch. python3 -B barriercheck.py checks the finite matrix cases used in the derivation. The smallest sufficient spacing remains unknown.

Improved spacing and replay TWO-62–65. Run python3 -B compact.py for the actual thirteen-way command/response list and graph replay. The compact rule is established for the first sixty stages by limitdepth.py. For arbitrary stages use python3 -B linearspace.py and its spacing function. Both are offline Python compositions over the same sensor model. The upper and lower growth bounds in denominator bits still differ.

Composed survival probabilities and limiting distribution, TWO-66–76. Under fresh uniform commands and hidden trits use python3 -B renew.py for waiting times, python3 -B pressure.py for finite conditional histograms and python3 -B distribution.py for exact rational cuts of the limiting law. The Gaussian transition table supplies support changes, GaussianRational carries coefficient pairs and TernaryBall bounds √11. Input a variable segment and condition on no reset for the histogram and law. The dimension lies between 0.41051065… and 0.94. Its exact value remains unknown.

SLC-assisted pivot check TWO-77. python3 -B pivotcheck.py reads a retained GEN3_COMPLEX_SOLVE return on a rational lift. Reproducing the live solve needs pivot.json with a fresh key.

Composed rational zoom profiles TWO-71–83. Run python3 -B resonance.py for vertical factors at rational ratios, python3 -B tangent.py for the universal profile and python3 -B phasecheck.py for a finite-width comparison. Exact Gaussian coefficient arithmetic and TernaryBall bounds are used as in TWO-76. The rationality criterion uses asymptotic masses. It does not decide arbitrary real inputs from finite width.

Composed irrational cutoff and local exponent TWO-84–88. Use python3 -B irrational.py and python3 -B exponent.py. Gaussian coefficient operations and a certified TernaryBall exponent bracket cover the finite inverse graph exceptions. Evaluation outside finite graphs by other exact methods remains open.

Composed exact-dimensional analysis TWO-91–93. Run python3 -B dimension.py for the interval from conditional bin entropy and projective overlap, with the 19-letter search as the largest memory cost. Includes exact projective grouping, TernaryBall and native_log. Applies to the long-survival law. The remaining gap measures unresolved reverse information.

Composed uniform mass bounds and address diagnostics TWO-94–100. Run python3 -B lowerbound.py for the interior exponent certificate, python3 -B trap.py for a truncated control and python3 -B sparseaddress.py for nested irrational examples. The least valid uniform lower mass exponent is still between 1.433266706… and 1.52.

Additional instrument TWO-102–107. Generate exact digits of z−1/2 from independent uniform trits by guarded.emit. Reproduction with python3 -B guarded.py checks seeded trials against samplelaw.py using SAMcalc format_trits. python3 -B speedlaw.py includes all three implementations. The limiting source cost is within 2.1 percent of entropy. Attaining the exact information limit with comparable bit cost remains open.

Composed register operations TWO-108–120. For D=3^h≥9 the zero-start carry_step construction stores the odd and even profiles. Run python3 -B oddregister.py and python3 -B wideregister.py for replay. Other odd D≥5 use the mathematical matrix rule. Run python3 -B readregister.py for exact prediction inversion by SAMcalc _matvec and integer row updates. One scalar suffices on the odd register and two suffice on the even register. The latter has a one-scalar tie in forecast.txt.

Additional analysis TWO-121–133. Run python3 -B blockcone.py for interval certificates using native_cos and native_pi at D=5,7,9,11,27. For the subsequent full-word separation see TWO-180–188 and TWO-201. Run python3 -B arcslopes.py for the two slopes at a finite program. The odd arc supports stable profile interpolation at every allowed forecast, with exact finite programming of every rational interior forecast at D=7 by rowwalk.py. D=9 rational termination remains open.

Additional algebraic tests TWO-134–140. Run python3 -B cubicpast.py and python3 -B periodboth.py to examine eventual A and short mixed periods at D=9 via matrix products and characteristic polynomials. The unit-root condition addresses periodic tails. A general rational input can still require an unresolved search.

Additional exact count readers TWO-142–159. Run python3 -B cuts.py and python3 -B sparsecuts.py. The signed sums use sorted chain counts for a finite weak rank path or a continuous permutation signature. SAMcalc register matrices supply an independent finite-width comparison. One exact probability of a turn specifies a valid signature up to initial direction. For the BA^j grouping rule at positive even j run python3 -B crosswidth.py. Arbitrary word families need their own width analysis.

Composed precision certificates TWO-160–189. Run python3 -B chainbound.py for a chosen chain, python3 -B slimverify.py 59 slim59.txt for the upper rate at 119 levels, python3 -B cycleverify.py 60 9 cyc60.edges at 121 levels and python3 -B cycleverify.py 121 14 cyc121.edges at five trits. The offline verifiers use additional interval comparisons and exact cumulative sums, with SAMcalc constants or matrix checks. For every fixed odd D≥5 a rate exists. Exact optimizing periods between the individually certified widths and the asymptotic regime remain a question.

Composed period selection TWO-190–204. Run python3 -B chainpoly.py for the transfer_recurrence comparison, python3 -B stairs.py 1000 to isolate the best repeated chain lengths, python3 -B mixcheck.py for the cost of changing lengths. The finite table optimizes over one chain length at a time. TWO-201 gives eventual unrestricted equality. Its starting width and possible ties remain open.

SLC-assisted and offline bounds TWO-205–211. In a scratch copy run python3 -B taper.py to select integer sine profiles and enclose their log upper bounds with native_log. Live key TWO_TAPER4096 supplies the formal GEN5_LOG_EXPRESSION for one list. The asymptotic minimum follows from the interlacing estimates. Exact finite minima for long words remain a separate computation.

Composed shape calculation TWO-212–221. Run python3 -B arch.py for TernaryBall enclosures of the limiting duration, height and spacing cost, using binomial series, sqrt, native_log, native_exp and native_pi. Applications assume growing m and n with the ratios specified in TWO-212 or TWO-218. The refined long-middle estimate uses the exact periodic rate. Quantitative finite error bounds for these asymptotics remain open.

Composed inverse shape planner TWO-222–224. Run python3 -B landen.py for the TernaryBall descent and certified bisection from integer n,m≥2. It returns intervals for the limiting model at those parameters. Increase scale if the inversion reports a stalled cut. No finite optimality estimate is supplied by bisection.

Composed finite designs TWO-225–229. Run python3 -B archdesign.py for integer operands and exact rational gaps evaluated with sparse cuts, native_sin and native_log. The alternating placement minimizes a product upper bound. Run python3 -B strictorder.py to see its scope at small widths. General strict reversals in continuous ranks remain open.

Composed precision estimates TWO-230–244. For n→∞ with bounded θ_n use python3 -B refinement.py for two lower-order corrections and python3 -B action.py for the bounded-error model. The latter uses TernaryBall, native_log, balanced_sum and balanced_series with a supplied complex-domain interpolation remainder. For m≥64 or continuous ranks the scalar action has exactly one minimum. An explicit uniform bound on its log error relative to the true minimum spacing remains open.

Additional asymptotic analysis TWO-245–256. Subtract n times the minimum smooth bulk cost and use the exact periodic rate to extend the action to arbitrary jointly growing n,m. A common limiting constant cancels in spacing ratios. Run python3 -B ends.py to evaluate fixed continuous exterior data in the covariance formula of TWO-257, using sparsecuts, native_log and balanced_series. The value of the limiting constant remains open.

Composed integer designs TWO-258–259. Run python3 -B enddesign.py for asymmetric physical arches, exact signed counts and native_log bounds. The initial offset is a proposal from an endpoint screen, with a zero-offset control. A generally optimal offset remains unknown.

Composed width comparisons TWO-260–265. Run python3 -B fourchains.py and python3 -B sixchains.py to see finite distortion on the n² scale. Run python3 -B finewidth.py for the finer n q response of one near-minimum design, using the same sparse integer and TernaryBall routes. At large widths the sparse products can be memory intensive. The optimal distortion coefficient among arbitrary histories is separate from the threshold for uniform approximation.

Composed distortion estimates TWO-266–292. For positive pairs of weak-rank forecast gaps and their continuous counterparts, run python3 -B joinwitness.py for quadratic width scaling, python3 -B firstswitch.py for the first branch crossing and python3 -B augmented.py for the finite correction. The proofs use binomial weights and path inequalities. The second crossing remains to be located. TWO-293–296 use shrink.py and shrinkbest.py for the opposite effect under the long alternating-run hypotheses. A sharp unrestricted minimum ratio remains open.

Composed characteristic data TWO-297–300. Run python3 -B runparity.py for rational interpolation of squared singular-value coefficients of B^k from full-order transfer_recurrence returns. Exact for integer k,p≥1 with the specified width samples. A general automatic selector for other kernels is open.

Additional analytic instrument TWO-301–304. Exact polynomial trial construction and Taylor remainders, combined with TernaryBall arithmetic and small packed_product calls, identify the h² log singular-ratio coefficient for fixed run length. See GUIDE.md for three commands. These asymptotics concern sufficiently large rank width at each fixed k. A uniform finite width threshold requires further work.

Composed and additional instruments TWO-306–323. Given scaled positive runs in the TWO-293 order of limits, compute limiting loss with native_log, find the sharp ceiling by sqrt (lossprice.py), and bound the end excess with native_exp and a rational Bellman envelope (python3 -B lossgrid.py 256). A separate analytic disk verifier (python3 -B lossfixed.py) uses source balls from SAMcalc. Read GUIDE.md for shooting and residual commands. A single periodic phase is proved in this model. Its counterpart for completely unrestricted histories remains open.

Composed lattice versus continuous transfer, TWO-324–344. For a run list, use lossrows.py with exact implicit-zero accumulations, SAMcalc _matvec and native_log, or the slower sparse route losssigma.py. For the repeated-length spectral correction run python3 -B losssecond2.py and python3 -B losstau.py using packed_product moment integration. At sufficiently large fixed m, mixed repeating patterns in the long-run family cannot improve on a constant one (TWO-341). Run python3 -B losspeak.py for the integer center estimate. These are offline. Unknowns include the minimum cutoff and the exact optimal-length decision inside the shrinking half-integer neighborhoods.

Composed with polynomial integration and spectral proof, TWO-345–363. Score the same pair of turn histories on five levels and in the continuum by integer prefix sums and SAMcalc _matvec, then use native_log on an exact rational interval. Try python3 -B nines.py. For all histories the sharp log shrinkage rate is 0.0992149389… per letter, attained by repeating AB⁸. Use python3 -B lossfive.py for the constant-length comparison and GUIDE.md for the mixed proof with packed_product, sqrt, native_log and native_exp. The eventual end patterns are finite but have yet to be enumerated. At 100 trits python3 -B losswinner.py gives the exact integer winner, also optimal against periods of runs ≥10⁸. Unrestricted short runs at that width remain open. All of this route works offline.

Additional analytic results TWO-364–368. At five levels the leading K pairs eventually stabilize modulo 18 for each fixed K. Each operation of taking accumulation points of centered adjacent scores requires one more separately growing stretch of nines. The maxima translate exactly from the ninth layer onward. Try python3 -B ninemodes.py for the signed ratios used in the proof. The intervening list maximizing J still needs identification.
