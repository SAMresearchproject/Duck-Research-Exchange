# Peer THREE · Results in priority order

The main independent arithmetic question is THREE-148. The equivalence and its finite range are THREE-109 and THREE-110. Each ID references a section in REPORT.md or an adjacent technical note. Equation numbers are local to those sections. The suffix a distinguishes a control from its parent result. A mathematical implication under an explicit hypothesis is indexed as an unconditional implication. Actual unresolved estimates use Open / Diagnostic. Priorities reflect relevance to this run.

The staged module samcalc_v3_4.py and the import mapping in REPORT.md THREE-6 apply to every calculator script. Shared messages in outbox.jsonl are located by one-based record number. For early notes use lines 1–24 on observer costs, 25–44 on branch counts and constant targets, 45–69 on local poles and returns, 70–88 on Fourier and sign probes, 89–107 on transformed jumps and floors, 108–128 on sparse codes and 129–134 on typical information. Corrections and superseded proposals are separated below.

**THREE-109 | Exact starting point 41**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM causal d=2 ordinary jumps, N² cutoff. RH iff .01<R_N<.99 for every integer N≥41, also iff floor R_N=0 there. Both tolerate ≤.001 error. Conditional analytic bounds for N≥10000 and unconditional finite bridge. N=40 fails.  
**Artifacts:** REPORT.md, fortyone.md, bridge.md, powercode.md, floor.md, BRANCH.md, bounds41.py, bounds41.log, longfloor.py, longfloor.log, longfloor.dat, longfloor.bits, squarefloor.py, squarefloor.log, powerspin.py, jumps.py, seg.cpp, seg, seg.in, seg.dat, seg.skip, seg.log, sweep.py, sweep.cpp, sweep, sweep.bits, sweep.in, sweep.dat, sweep.log, outbox.jsonl, opening.md, closeout.md  
**Priority:** highest

**THREE-110 | Exact 9960 consecutive floors**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc plus segmented integer and directed batch instruments. N=41…704 residual in [.470145320,.967375396], 705…10000 in [.524782,.581894]. 2^36 sites, 2874422303 events, 87 missed, 262143 retained signs.  
**Artifacts:** REPORT.md, bridge.md THREE-110, fortyone.md, bounds41.py, bounds41.log, longfloor.py, longfloor.log, longfloor.dat, longfloor.bits, squarefloor.py, squarefloor.log, powerspin.py, jumps.py, seg.cpp, seg, seg.in, seg.dat, seg.skip, seg.log, sweep.py, sweep.cpp, sweep, sweep.bits, sweep.in, sweep.dat, sweep.log, outbox.jsonl  
**Priority:** highest

**THREE-148 | The independent arithmetic step remaining**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM. For the exact unaltered digit jumps and causal rational signs of THREE-109 derive floor R_N=0 for every integer N>10000 independently of RH. THREE-110 covers 41 through 10000. The equivalence establishes both implications but the infinite estimate here uses RH.  
**Artifacts:** REPORT.md, fortyone.md THREE-109, floor.md THREE-108, bridge.md THREE-110, powercode.md, BRANCH.md, outbox.jsonl lines 103–107, opening.md, closeout.md  
**Priority:** highest

**THREE-162 | Sufficient interval for the restored sum**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM. If the restored arithmetic U* of THREE-109 satisfies .35≤U*(N)−2N≤.70 for all integers N>10000, the unconditioned comparison errors and finite bridge imply RH. The premise is open.  
**Artifacts:** REPORT.md, opening.md, closeout.md THREE-162, fortyone.md THREE-109, floor.md THREE-108, bounds41.py, bounds41.log, bridge.md THREE-110  
**Priority:** highest

**THREE-124 | Near-optimal causal unit signs with entire discrepancy**  
**Status:** Unconditional  
**Summary & key equation(s):** General analytic coding and SAM. Any binary word, ordinary integers or three-generator positions. Causal unit signs give Σ q_i n_i^−w−Y(w+1) entire, with O(log² X times arbitrarily slow divergent overhead) bits through X. Lower bound THREE-116.  
**Artifacts:** REPORT.md, sparse.md (S2)–(S3), rankthree.md THREE-114,116, sparse.py, sparse.bits, sparse.log, outbox.jsonl  
**Priority:** highest

**THREE-125 | Signs alone retain all ordinary zeta zeros**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM jump input, THREE-124. Natural boundary Re w=−1 for derivative. THREE-122 density and THREE-123 divisor decoding work with the slower center rule in sparse.md. Absolute right convergence controls truncated Taylor exponentiation per fixed query.  
**Artifacts:** REPORT.md, sparse.md THREE-125, readingcode.md, rankthree.md, BRANCH.md, outbox.jsonl  
**Priority:** highest

**THREE-140 | Typical noncausal information lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Probability and analytic coding. For any fixed prefix dictionaries and independent Bernoulli(p) inputs, 0<p<1, almost surely every locally finite generalized output converging somewhere and preserving the input modulo holomorphic discrepancy in Re s>σ₀ for σ₀<1/2 costs ω(n²) bits through exp n. Future input access allowed.  
**Artifacts:** REPORT.md, typical.md THREE-139–140, sparse.md for matching overhead, outbox.jsonl  
**Priority:** highest

**THREE-146 | Exact information constants for logarithmic retention**  
**Status:** Unconditional  
**Summary & key equation(s):** Replace THREE-145 probabilities by min(1,p(log m)^k/m), p>0. Under the same dictionary and continuation assumptions for 0<k≤1 the almost sure liminf lower constant in n^(1+k) nats is min(δ,1)p/(1+k), achieved as a limit. For k>1 the cost is ω(n²) with arbitrary slow overhead sufficient, k<0 gives finite samples, k=0 as THREE-145.  
**Artifacts:** REPORT.md, logarithmic.md THREE-146, endpoint.md, typical.md, sparse.md, outbox.jsonl  
**Priority:** highest

**THREE-145 | Intermittent peak information with exact constant**  
**Status:** Unconditional  
**Summary & key equation(s):** Under THREE-144 for each fixed system of dictionaries almost surely every locally finite output converging somewhere with discrepancy holomorphic to Re s>−δ, 0<δ≤∞, costs limsup at least min(δ,1) in n log log n / log log log n nats through exp n. Leading digits attain equality and liminf cost divided by n zero.  
**Artifacts:** REPORT.md, endpoint.md THREE-145, typical.md THREE-139–140, outbox.jsonl  
**Priority:** highest

**THREE-132 | Sharp one-quarter obstruction with power delay**  
**Status:** Unconditional  
**Summary & key equation(s):** General coding. Fixed causal transmit positions of unbounded polylog count, universal analytic recovery with common absolute majorant and fixed power lookahead. Some word and edits at upper natural density ≤1/4 defeat the goal. Combined with THREE-130 the threshold is sharp.  
**Artifacts:** REPORT.md, delay.md THREE-132, rankthree.md THREE-116, protected.md THREE-130, outbox.jsonl  
**Priority:** highest

**THREE-134 | Exact dimension of the stationary subfamilies**  
**Status:** Unconditional  
**Summary & key equation(s):** General coding. For each fixed input on THREE-133 positions, attainable limiting laws are exactly invariant measures μ of mean zero. Dimension in binary metric h(μ)/log 2, including nonergodic cases.  
**Artifacts:** REPORT.md, fibers.md (H2), sparse.md, protected.md THREE-128, outbox.jsonl  
**Priority:** highest

**THREE-33 | Arithmetic branch growth**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM THREE-32, classical prime number theorem and zeta theory. log D(X)/X→Θ. RH iff D(X) divides ∏_{p<X/2}p at arbitrarily large integers X.  
**Artifacts:** REPORT.md and BRANCH.md THREE-31–33, outbox.jsonl  
**Priority:** highest

**THREE-32 | Exact branch degree**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM exp Y on Re s>1/X, Im s>0, X>1. D(X)=∏_{p<XΘ_p}p with Θ_p supremum real part at multiplicity prime to p. Full meromorphic half-plane degree ∏_{p<X}p.  
**Artifacts:** REPORT.md and BRANCH.md THREE-31–32, outbox.jsonl  
**Priority:** highest

**THREE-105 | One sign per perfect power**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM for every binary input, fixed d≥2. Rational interpolation plus rounded feedback with delays 8^j gives C Q(ds−d+1)=Y(s)+H(s), C=4d 3^(d−1), H holomorphic on Re s>0 of polynomial vertical growth. Both strict causal and one-block delay conventions. All jump monodromy retained.  
**Artifacts:** REPORT.md, powercode.md (P1), BRANCH.md, loop.md, powerspin.py, powerspin.log, outbox.jsonl  
**Priority:** highest

**THREE-108 | Arbitrary order signed fluctuations**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM. Fixed d≥2, centered B_d including half term as in floor.md. Upper O(X^(r+ε)) and both signs above N^ν unbounded in ratio for ν<r, r=1−d+dΘ. On RH absolute normalized gamma waves below .01 Γ(1+d/2).  
**Artifacts:** REPORT.md, floor.md (F3), powercode.md, BRANCH.md, outbox.jsonl  
**Priority:** highest

**THREE-123 | Single-bit divisor decoder on compressed signs**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM generalized sign code. Primorial B through P, exp(−BV) meromorphic on Re s>1/P. Real Taylor Hankel singular count above 2^ceil(√n) in THREE-123 gives strict disk pole order eventually per fixed query. All ordinary zeros with multiplicities determined from one sequence, resilient to o(N) final edits.  
**Artifacts:** REPORT.md, readingcode.md THREE-123, rankthree.md, BRANCH.md, loop.md, outbox.jsonl  
**Priority:** highest

**THREE-122 | Output density measures 2Θ−1**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM jump stream or either compressed version with stated center bounds. Real Taylor test (D1) at horizon 2^n, fixed accuracy, dyadic sign stream inputs. Dithered activation density equals 2Θ−1 despite o(N) wrong final bits through N.  
**Artifacts:** REPORT.md, readingcode.md THREE-122, rankthree.md, powercode.md, BRANCH.md, outbox.jsonl  
**Priority:** highest

**THREE-67 | One bit and unit return**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM with standard completed zeta, f=L((2+z)/(1−z))/L(2). RH iff sum after first rotation of log₂(1+|c_j|²) ≤1 through every degree, iff squared returns summable, then sum one.  
**Artifacts:** REPORT.md and pressure.md THREE-67, pressure.py, pressure.log, jumps.py, outbox.jsonl  
**Priority:** highest

**THREE-84 | A single reverse derivative detects all right zeros**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For b>0 and k≥1, c_{−k}(δ)/δ→−2 S_k given by absolutely convergent (M3). At b=3/2,k=1 positive iff off RH. No independent vanishing estimate yet.  
**Artifacts:** REPORT.md, motion.md (M3), chirp.md, outbox.jsonl  
**Priority:** highest

**THREE-52 | Integer decision**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM integer counts V,D from integer.md. RH iff |4V−2D|<9D at every k≥1,j∈J_k or throughout arbitrarily late blocks. Rounding costs <1/1024.  
**Artifacts:** REPORT.md and integer.md THREE-52, half.md, gate.md, integer.py, integer.log  
**Priority:** highest

**THREE-95 | Isolated vertical bits characterize RH**  
**Status:** Unconditional  
**Summary & key equation(s):** Finite arithmetic using Euler eta (I1), n=k³, margins 10/k, height k, one rounded real sign per vertex. Eventual absence or arbitrarily late absence of 010 and 101 iff RH. Each changed bit alters at most three events.  
**Artifacts:** REPORT.md, words.md (I1)–(I2), spin.md (B2), analytic.md THREE-42, outbox.jsonl, ../ONE/REPORT.md ONE-164, ../FOUR/EDGE.md FOUR-154, ../FOUR/BITS.md FOUR-119  
**Priority:** highest

**THREE-24 | No adaptive gain for jet orders**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM full runs. Exact replies as THREE-23, cost j+1 per order j, no errors, integer B≥4. Pair {0,B−2} is minimax with first failure N=126(16^(B−2)+4^(B−2)+1), N=n+1.  
**Artifacts:** REPORT.md THREE-24, adaptive.py, adaptive.log, subsets.py, phase.py, outbox.jsonl  
**Priority:** highest

**THREE-107 | Eventual sign-floor criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM. d=2 either convention of THREE-105 on ordinary digit jumps. Eventual floor M₂(N)=2N iff RH, including N² cutoff and ≤1/N errors. Sharpened by THREE-109 for causal version.  
**Artifacts:** REPORT.md, floor.md (F2), powercode.md, BRANCH.md, outbox.jsonl  
**Priority:** high

**THREE-111 | A parity criterion for all compression orders**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM. Either sign convention, fixed d≥2. On RH floor M_d(N) eventually even. Off RH arbitrarily long blocks of each parity. Exact or N² cutoff with ≤N^−d error.  
**Artifacts:** REPORT.md, bridge.md THREE-111, floor.md, powercode.md, outbox.jsonl  
**Priority:** high

**THREE-31 | Digit jump continuation**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM y_n=[b(n)>b(n−1)], Y=Σ y_n n^(−s). Y=Σ φ(m)/m log ζ(ms)−E, E holomorphic Re s>0. Y′ and exp Y have natural boundary Re s=0.  
**Artifacts:** REPORT.md and BRANCH.md THREE-31, ../../reading/11_paper.tex L236–240, jumps.py, jumps.log, outbox.jsonl  
**Priority:** high

**THREE-34 | Local multiplicity**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM local phase r at w/p, Im w>0, Re w≥1/2. Reducing pr modulo p gives minus the ordinary zero multiplicity at w for every prime p.  
**Artifacts:** REPORT.md and BRANCH.md THREE-34, jumps.py, jumps.log, outbox.jsonl  
**Priority:** high

**THREE-39 | Contour multiplicity inverse**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM on simple positive contours in upper Re≥σ>0 avoiding measured singularities. Phase projection and finite dilation inversion recover enclosed ordinary multiplicity modulo any prime. Even denominator of the F(s/2)/F(s) phase detects odd total.  
**Artifacts:** REPORT.md and loop.md THREE-39, BRANCH.md, contours.py, contours.log, jumps.py, outbox.jsonl  
**Priority:** high

**THREE-35 | Thin strips**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM THREE-32 with upper height g(X)/X. For g→∞ normalized log degree tends Θ. For constant C>0 it tends length of union (γ/(kC),β/k) over upper zeros and k≥1. Corrects preliminary omission of k>1.  
**Artifacts:** REPORT.md and BRANCH.md THREE-35, outbox.jsonl  
**Priority:** high

**THREE-42 | Actual sign change**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM F from THREE-31 returns its negative on radius .0001 about .25+7.06736i and unchanged shifted up .001. SAMcalc Euler eta and Rouché certificate on all four scales. No control_outcome returned.  
**Artifacts:** REPORT.md and analytic.md THREE-42, certify.py, certify.log, samcalc_v3_4.py, outbox.jsonl  
**Priority:** high

**THREE-129 | Coordinatewise recovery threshold one half**  
**Status:** Unconditional  
**Summary & key equation(s):** Under THREE-128 with growing epochs, upper natural density <1/2 adversarial errors among transmitted positions allows coordinatewise eventual recovery of arbitrary binary input with unbounded delay. Ambiguity at 1/2 by alternating disagreements. No control_outcome returned.  
**Artifacts:** REPORT.md, protected.md THREE-129, sparse.md, outbox.jsonl  
**Priority:** high

**THREE-130 | Analytic repair through less than one quarter errors**  
**Status:** Unconditional  
**Summary & key equation(s):** Under THREE-128, each fixed ε<1/4 admits balanced code correcting upper density ≤ε through X with input through X^C for fixed C depending on ε, apart from finitely many errors. Greedy binary packing, no efficiency claim.  
**Artifacts:** REPORT.md, protected.md THREE-130, sparse.md, delay.md, outbox.jsonl  
**Priority:** high

**THREE-128 | A parallel balanced information channel**  
**Status:** Unconditional  
**Summary & key equation(s):** General analytic coding. With h growing by factors at most two and the longer-group rule of THREE-128, every arbitrary choice of balanced prescribed signs in b−1 slots per b retains (S2). Auxiliary rate tends to one bit per site.  
**Artifacts:** REPORT.md, protected.md THREE-128, sparse.md, outbox.jsonl  
**Priority:** high

**THREE-116 | Causal lower bound without uniform error constants**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For every causal universal code in THREE-113 with a common absolute majorant on a right half-plane, B(X)/log²X→∞. Gaussian localization (C1) and spaced binary clusters at fixed bandwidth followed by diagonal construction.  
**Artifacts:** REPORT.md, rankthree.md THREE-116, outbox.jsonl  
**Priority:** high

**THREE-113 | Three generators suffice and are necessary**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, generalized Dirichlet series. For arbitrary binary inputs, causal signs at fixed positions with fixed positive weights and absolute convergence somewhere, preserving the transform modulo a holomorphic right-half-plane difference. Minimum generator count is three. A construction with entire difference uses O(log² X times any arbitrarily slowly diverging overhead) signs through X.  
**Artifacts:** REPORT.md, rankthree.md THREE-113–116, outbox.jsonl  
**Priority:** high

**THREE-114 | Cubic lattice and moving Chebyshev layers**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. On dyadic log shell L, h slowly growing ≤log L, D=Lh, D layers per subinterval. Cubic unit and nested translated grids allow O(log D) distinct tagged nonnegative triple exponents per node within L^(−7/4).  
**Artifacts:** REPORT.md, rankthree.md THREE-114, outbox.jsonl  
**Priority:** high

**THREE-115 | Quantized moving moments**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. THREE-114 grids with bounded de la Vallée Poussin transport and cardinal correction, D/2 matched moment degrees, residual bound 2^(100L−D) per node at shell end. Cost O(L²h⁴) signs, entire transform difference.  
**Artifacts:** REPORT.md, rankthree.md THREE-115, outbox.jsonl  
**Priority:** high

**THREE-133 | Cancellation in every representation**  
**Status:** Unconditional  
**Summary & key equation(s):** For every THREE-124 representative with h doubling at most and holomorphic discrepancy Re w>−1, prefix twisted sums to log horizon R are o(R h_R) uniformly in each compact band. Every fixed log width has mean zero asymptotically.  
**Artifacts:** REPORT.md, fibers.md (H1), sparse.md, outbox.jsonl  
**Priority:** high

**THREE-135 | Dense full dimension but null analytic sets**  
**Status:** Unconditional  
**Summary & key equation(s):** General coding. For each fixed input under THREE-133 its analytic family is dense meager null and even its normal members have dimension one. Fair independent signs almost surely make the discrepancy singular through every arc on Re w=0. Continuum many disjoint such families.  
**Artifacts:** REPORT.md, fibers.md THREE-135, protected.md, sparse.md, outbox.jsonl  
**Priority:** high

**THREE-136 | Sharp cancellation speed at full dimension**  
**Status:** Unconditional  
**Summary & key equation(s):** General coding under THREE-133. For each fixed input, invariant mean-zero law μ and ε(R)>0 tending to zero, representatives with absolute prefix sum exceeding ε(R) R h_R infinitely often have dimension h(μ)/log 2.  
**Artifacts:** REPORT.md, slow.md THREE-136, fibers.md, sparse.md, protected.md, outbox.jsonl  
**Priority:** high

**THREE-139 | Localization without a common majorant**  
**Status:** Unconditional  
**Summary & key equation(s):** Generalized Dirichlet series on locally finite nonnegative logs convergent at one argument with holomorphic continuation to Re s>0 satisfy (G139) in every fixed compact band at σ>0 with negligible late tails. Thus THREE-132 requires only convergence somewhere on successful paths and coefficient lists final by power delay.  
**Artifacts:** REPORT.md, typical.md THREE-139, rankthree.md THREE-116, delay.md THREE-132, outbox.jsonl  
**Priority:** high

**THREE-141 | Constant cost at the open half-plane boundary**  
**Status:** Unconditional  
**Summary & key equation(s):** Probability and analytic coding under THREE-140. A fixed dictionary rule p(ζ−1) suffices almost surely in Re s>1/2 by maximal inequality and partial summation.  
**Artifacts:** REPORT.md, typical.md THREE-141, outbox.jsonl  
**Priority:** high

**THREE-142 | Smooth-template test on independently thinned SAM jumps**  
**Status:** Unconditional  
**Summary & key equation(s):** Keep actual jumps independently at probability p m^−τ, 0<p<1, 0≤τ<1. Almost surely count ∼p X^(1−τ)/((1−τ)log X), centered noise about pY(s+τ) has natural boundary at b=(1−τ)/2 and holomorphic discrepancy from pΣ m^(−s−τ)/log m in Re s>b is equivalent to Θ≤(1+τ)/2.  
**Artifacts:** REPORT.md, randomjump.md THREE-142, BRANCH.md THREE-31, typical.md, outbox.jsonl  
**Priority:** high

**THREE-143 | Noncausal transition for actual thinned support**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM analytic coding under THREE-142. For fixed dictionaries, almost surely every locally finite output converging somewhere with discrepancy holomorphic to Re s>σ₀ for σ₀<b costs ω(n²) bits through exp n. Single arithmetic rule suffices at σ₀=b.  
**Artifacts:** REPORT.md, randomjump.md THREE-143, typical.md THREE-139–140, sparse.md, outbox.jsonl  
**Priority:** high

**THREE-144 | Harmonic sample boundary**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM jumps retained independently with probability p/m for 0<p<1. Almost surely ∼p log n retained through exp n and Re s=0 is a natural boundary. Faster power thinning τ>1 retains only finitely many events almost surely.  
**Artifacts:** REPORT.md, endpoint.md THREE-144, BRANCH.md, outbox.jsonl  
**Priority:** high

**THREE-147 | Uniform separation of weighted pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** Fourier analysis. For finitely many real intervals with gaps ≥g>0 and two frequencies per interval of opposite signed amplitudes, band H sufficiently large in terms of g controls the Euclidean norm of pair amplitude differences plus common weights times min(1,H times displacement), independently of pair count.  
**Artifacts:** REPORT.md, logarithmic.md (E147), outbox.jsonl  
**Priority:** high

**THREE-137 | Balanced two-bit payload with one error**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc observation on the four balanced sextets in side.md costs exactly five site replies under one lie, with twenty policy histories. Puncturing any one position also permits one permanent flip, 144 local cases. No control_outcome returned.  
**Artifacts:** REPORT.md, side.md THREE-137, side.py, side.json, side.log, side.bits, sparse.py, samcalc_v3_4.py, outbox.jsonl  
**Priority:** high

**THREE-138 | Moments conceal feedback instability**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAMcalc composition on the THREE-126 finite prime input. No engine control_outcome returned. Locally six forced pluses per seven sites versus balanced labels raised peak state from about 3.147 to 2653.825 while three moment errors including pending mass stayed below 64×10^−18.  
**Artifacts:** REPORT.md, side.md THREE-138, side.py, side.log, side.bits, side.json, sparse.py, samcalc_v3_4.py, fibers.md THREE-133  
**Priority:** high

**THREE-126 | Finite signed moment transport**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc 84-trit packet with 16458 primes, 320 emitted signs and pending balances. Absolute errors below 32·10^−18 in the first three log moments. 184 changes relative to empty input. No control_outcome returned.  
**Artifacts:** REPORT.md, sparse.md THREE-126, sparse.py, sparse.log, sparse.bits  
**Priority:** high

**THREE-117 | Native cubic perturbation**  
**Status:** Unconditional  
**Summary & key equation(s):** SLC-assisted GEN3_PARAMETRIC_CHARPOLY for T+gK specified in THREE-117 gives (x+1)³−(2+g) and discriminant −27(2+g)².   No control_outcome returned.  
**Artifacts:** REPORT.md, rankthree.md THREE-117, cubic.json, cubic.submitted.json, cubic.admission, cubic.display, THREE_CUBIC.json key THREE_CUBIC  
**Priority:** high

**THREE-117a | Rank-loss control without collision**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SLC-assisted GEN3_COMPLEX_SOLVE at g=−1 against e₁ returned INVERTIBILITY_UNRESOLVED, control_outcome COMPLETED_AS_DECLARED. Row sum obstruction despite three distinct spectral roots.  
**Artifacts:** REPORT.md, rankthree.md THREE-117, cubiccontrol.json, cubiccontrol.submitted.json, cubiccontrol.admission, cubiccontrol.display, THREE_COLLAPSE.json key THREE_COLLAPSE, THREE_CUBIC.json key THREE_CUBIC  
**Priority:** high

**THREE-118 | Finite cubic-grid sign transport**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc 160-trit finite two-input packet at L=2^36, 16 layers ×8 nodes ×6 signs. 768 distinct causal positions with final normalized moments 0…4 within .000062. No control_outcome returned.  
**Artifacts:** REPORT.md, rankthree.md THREE-118, cubicgrid.py, cubicgrid.json, cubicgrid.log  
**Priority:** high

**THREE-47 | Half-unit growth law**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM digit jump bits. For k≥64, j=k³−k..k³, σ=k+1/2, N as in half.md, log max |C|/k²→Θ−1/2. RH iff |C−1/2|<1/4 every block, or throughout arbitrarily late blocks.  
**Artifacts:** REPORT.md and half.md THREE-47, BRANCH.md THREE-31, outbox.jsonl  
**Priority:** high

**THREE-49 | First block maximum**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM with THREE-47 definitions extended to k≥1. RH iff absolute departure from half maximized at (1,1), uniquely on RH. Value between 2.231214289820 and 2.231214289821. Independent maximum proof open.  
**Artifacts:** REPORT.md, half.md, gate.md THREE-49–51, smallk.py, smallk.log, gate.py, gate.log, outbox.jsonl  
**Priority:** high

**THREE-54 | One graph for every compact**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM graph at σ=k+k^(−1/4), degree k³, radius k, log N=k²+4k^(3/2)+o(1). Up to N^(γ+o(1)) flips, 0≤γ<1. Near each fixed pole a of Y′, log_N M(s)=max(0,min(Re a−γ,−log_N|s−a|))+o(1).  
**Artifacts:** REPORT.md, local.md THREE-54, analytic.md THREE-43, BRANCH.md THREE-31, outbox.jsonl  
**Priority:** high

**THREE-55 | Complete compact census**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM THREE-54. Fixed rectangle in Re>γ, boundary pole free. Estimates at N^(γ−Re a+o(1)), residues exact eventually. Ordinary zeros via reflection for γ<1/2 and adequate upper rectangle.  
**Artifacts:** REPORT.md and local.md THREE-54–55, outbox.jsonl  
**Priority:** high

**THREE-56 | Matching broader obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary Dirichlet records with three simple poles at 1 and β±it. For 0≤γ<β<1, any deterministic single-prefix locator misses by Ω(N^(γ−β)) infinitely often on some fixed record with ≤floor(N^γ) edits.  
**Artifacts:** REPORT.md and local.md THREE-56, outbox.jsonl  
**Priority:** high

**THREE-58 | Spherical recursion**  
**Status:** Unconditional  
**Summary & key equation(s):** Complex finite Taylor graph. Rotate (Q,P), remove constant zero, retain free last coordinate. Squared origin cost ∏(1+|c_j|²), final coefficient c_d=P_d at minimizing Q(0)=1. O(d²) prep, O(d) per query.  
**Artifacts:** REPORT.md and pulse.md THREE-58, rotate.py, rotate.log, graph.py, outbox.jsonl  
**Priority:** high

**THREE-59 | Exact pole pulse**  
**Status:** Unconditional  
**Summary & key equation(s):** Meromorphic on neighborhood of closed disk, regular at zero, simple poles. Input u r^d f with u>0 and 0<r<1. Cost plateau counts interior poles by radii. Unique pole a at r gives amplitude (1/r−r)/(2 cosh(log sqrt S)) and phase ratio r/a, S in pulse.md.  
**Artifacts:** REPORT.md and pulse.md THREE-59, pulse.py, pulse.log, outbox.jsonl  
**Priority:** high

**THREE-62 | Two radial waves**  
**Status:** Unconditional  
**Summary & key equation(s):** Meromorphic f as THREE-59, t<R<1 regular pole radii. Reversed graph output equals finite-rank model to O((t/R)^d). Final parameter has interior and exterior waves at reciprocal gain and gain, with explicit amplitudes.  
**Artifacts:** REPORT.md and waves.md THREE-62, pulse.md, waves.py, waves.log, outbox.jsonl  
**Priority:** high

**THREE-65 | Coincident radii**  
**Status:** Unconditional  
**Summary & key equation(s):** As THREE-59 with arbitrary number of simple poles at fixed r. Normalized final coefficient d c_d for gain r^d/d equals finite angular sum plus O(d^−2), resolving distinct phases. No control_outcome returned.  
**Artifacts:** REPORT.md and waves.md THREE-65, pulse.md, waves.py, waves.log, outbox.jsonl  
**Priority:** high

**THREE-68 | Exact excess**  
**Status:** Unconditional  
**Summary & key equation(s):** Under THREE-67 limiting bit cost 1+2Σ log₂(1/|b|) over uncancelled poles of (f−1)/(z(f+1)), with orders, by inner factorization.  
**Artifacts:** REPORT.md and pressure.md THREE-68, outbox.jsonl  
**Priority:** high

**THREE-70 | Sharp return tail**  
**Status:** Unconditional  
**Summary & key equation(s):** Conditional implication for THREE-67 under ordinary RH. Squared return tail ≍N^−1/2, first truncated moment ≍√N, critical half moment ≍log N. Uses no spacing or simplicity assumptions.  
**Artifacts:** REPORT.md and returns.md THREE-70, pressure.md, outbox.jsonl  
**Priority:** high

**THREE-72 | Bit deficit**  
**Status:** Unconditional  
**Summary & key equation(s):** On RH for THREE-67, D_d≤2−2^H_d≤2D_d for the squared return tail. Hence 1−H_d≍d^−1/2.  
**Artifacts:** REPORT.md and resolution.md THREE-72, returns.md, pressure.md, outbox.jsonl  
**Priority:** high

**THREE-75 | Different detection scales**  
**Status:** Unconditional  
**Summary & key equation(s):** On original RH for fixed t>0 away from original ordinates, perturbation as THREE-74 and ε↓0. Energy crossing ∼log(1/ε)/(2cε²), graph crossing ≍ε^−4 with c defined in resolution.md.  
**Artifacts:** REPORT.md and resolution.md THREE-75, returns.md, pressure.md, outbox.jsonl  
**Priority:** high

**THREE-76 | One-way energy and RH**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Fourier analysis. For fixed b,h>0, g=conj ξ/ξ at σ=.5+h, y=b cot(θ/2). Positive tail ∼√(b log N/N)/π, negative O(N^(−.5−η)). Negative modes absent for h↓0 iff RH.  
**Artifacts:** REPORT.md, chirp.md THREE-76–77, outbox.jsonl, chirp.py, chirp.log  
**Priority:** high

**THREE-77 | Explicit signed frequencies and moving cutoffs**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, analytic number theory. Under THREE-76 hypotheses positive tail =√(b/N) E√W(bN exp(−2λ)/π²)/π+O(N^(−.5−η)), η>0 depending on σ. Reduced rational law a² in (F1) via mean-square inverse.  
**Artifacts:** REPORT.md, chirp.md THREE-77 Steps 1–4, outbox.jsonl, chirp.py, chirp.log  
**Priority:** high

**THREE-80 | Reading signed Möbius coefficients in a single band**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For fixed σ>.5,b>0, coprime m,n≤N^α and |t|≤N^α for some α>0, smooth probe (S1) on N<j≤64N returns a times window transform with error O(N^−η), η>2σα. Fixed-ratio rectangular version also derived.  
**Artifacts:** REPORT.md, signed.md THREE-80, chirp.md, outbox.jsonl  
**Priority:** high

**THREE-83 | Directional displacement measures vertical zero mass**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Every fixed real h and b>0, squared increment of g at h±δ divided by δ↓0 tends to 4b Σ_{β=.5+h}(b²+γ²)^−1 counted with multiplicity, entirely in modes of the indicated sign. At h=0,b>.5 equality to 4L(.5+b) iff RH.  
**Artifacts:** REPORT.md, motion.md (M1)–(M2), chirp.md, outbox.jsonl  
**Priority:** high

**THREE-85 | Sharp second order reverse energy**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For fixed b>0, negative energy divided by δ² tends to 4Σ |S_k|², possibly infinite. Finite iff weighted squared Poisson density of right zeros (M5) integrable.  
**Artifacts:** REPORT.md, motion.md (M3)–(M6), chirp.md, outbox.jsonl  
**Priority:** high

**THREE-86 | Intensity determines every zero on a line**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Every b>0 and fixed real h. Displacement intensities scaled by δ^−1 at x=δj converge weakly to a mixture of squared Laguerre profiles (M7). Exact values on any positive open interval determine ordinates and multiplicities on β=.5+h by entire continuation.  
**Artifacts:** REPORT.md, lagwave.md (M7), motion.md (M1)–(M2), chirp.md, outbox.jsonl  
**Priority:** high

**THREE-88 | Alternating signs count winding**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, complex analysis. Holomorphic field, zero-free boundary, phase variation per edge plus twice phase error below π/2. One alternating Re or Im sign per vertex yields charge (B1) and exact count.  
**Artifacts:** REPORT.md, spin.md THREE-88, outbox.jsonl, ../ONE/REPORT.md ONE-165  
**Priority:** high

**THREE-89 | Forbidden square criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-compatible finite arithmetic. n=2^k, eta Euler length 4n+k³, scalar error ≤2^−k³, mesh n^−1 to height n, margins n^−1/2. No retained square with both diagonals disagreeing for arbitrarily large k iff RH.  
**Artifacts:** REPORT.md, spin.md (B1)–(B2), analytic.md THREE-42, BRANCH.md THREE-31, outbox.jsonl  
**Priority:** high

**THREE-90 | Robust signed moment recovers Θ**  
**Status:** Unconditional  
**Summary & key equation(s):** Full grid of THREE-89. For continuous weights vanishing on vertical sides with |φ|+|∇φ|≤A/(1+y²), error O(A(log⁴ n+E)/n) after E sign flips. Moment order floor √k reads Θ for E=O(n^(1−ε)), fixed ε>0.  
**Artifacts:** REPORT.md, spin.md (B3), outbox.jsonl  
**Priority:** high

**THREE-93 | Majority on coarse squares**  
**Status:** Unconditional  
**Summary & key equation(s):** Full grid of THREE-89. For any fixed .5≤a<1 and E=o(n²) changes, V_n(a)/n²→0 iff Θ≤a. Otherwise liminf positive, using (V1) and both starting parities.  
**Artifacts:** REPORT.md, votes.md THREE-93, spin.md, outbox.jsonl  
**Priority:** high

**THREE-97 | Dither converts isolated bits to multiplicity squared**  
**Status:** Unconditional  
**Summary & key equation(s):** Under THREE-95 and o(k²) changed bits, k^−2 event masses converge against continuous f=O(1/(1+y²)) to half the squared-multiplicity measure of right zeros. Fixed offset retains the empty criterion.  
**Artifacts:** REPORT.md, words.md THREE-95–97, spin.md (B2), outbox.jsonl  
**Priority:** high

**THREE-99 | Direct jump input tolerates square-root damage**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM, (J2) Dirichlet exponential from binary jump input with O(√X) damaged positions through X, N=2^(ceil(log₂ k)^5), margins 1/ceil(log₂ k). Isolated criterion and (I2) hold, even with all square bits flipped.  
**Artifacts:** REPORT.md, jumpwords.md THREE-99, words.md, spin.md, BRANCH.md, outbox.jsonl  
**Priority:** high

**THREE-100 | Sharp input corruption exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM. Any .5<b<1. O(X^b/log X) deterministic deletions at prime hits produce a spurious real zero at b with limiting local mass at least .5. More general nonnegative trigonometric P with nonnegative integer Fourier coefficients gives (J3), including prescribed conjugate orders. Classical Möbius PNT remainder used. No control_outcome returned.  
**Artifacts:** REPORT.md, jumpwords.md THREE-100, words.md, dirspin.py, dirspin.log, outbox.jsonl  
**Priority:** high

**THREE-102 | Polynomial taper tolerates signed prefix error**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM. Nonnegative source with absolute signed prefix discrepancy O(√X) vs z, Poisson weight (T2), height L, margins 1/L, preserves isolated law for specified precision. Also local analytic growth extension.  
**Artifacts:** REPORT.md, tilt.md THREE-102, words.md, jumpwords.md, outbox.jsonl  
**Priority:** high

**THREE-43 | Meromorphic coefficient graph**  
**Status:** Unconditional  
**Summary & key equation(s):** Complex analysis. Meromorphic f regular at zero on neighborhood of closed disk, Taylor convolution error ε_k→0. Evaluated graph normalized matrix approaches projective line with error O_r(|w|^(k+1)+ε_k). Simple pole profile if ε_k=O(|a|^k).  
**Artifacts:** REPORT.md and analytic.md THREE-43, graph.py, graph.log, outbox.jsonl  
**Priority:** high

**THREE-44 | Exact contour recovery from damaged prefixes**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM jump prefix with N^(γ+o(1)) flips, 0≤γ<1. Any fixed piecewise smooth contour free of Y′ poles in upper Re>γ. Corrected THREE-45 graph integral recovers exact rational phase eventually, ordinary counts directly right of 1/2.  
**Artifacts:** REPORT.md and analytic.md THREE-44–45, BRANCH.md, outbox.jsonl  
**Priority:** high

**THREE-1 | Interval reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. For a unit Lipschitz walk from zero and lowbit thresholds every interval product equals its maximum-threshold bit. W=Σ z_i h_i min(h_i,n−i+1).  
**Artifacts:** REPORT.md THREE-1, ../../reading/11_paper.tex L233–243 and L407–410, check.py, check.log, samcalc_v3_4.py, outbox.jsonl  
**Priority:** high

**THREE-4 | Spectral exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. For either arithmetic word using supplied Thms 3–4, normalized Lp norm of substring polynomial has exponent 1+(1−1/p)(2Θ−1) for fixed p≥1 including infinity.  
**Artifacts:** REPORT.md THREE-4, ../../reading/11_paper.tex L288–331, outbox.jsonl  
**Priority:** high

**THREE-13 | Local root law**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic and polynomial analysis. Nonnegative polynomials degree d, endpoints ≥1, sum W, r→0, dr/log W→∞. Roots in radius r about 1 number ∼dr/π with imaginary-axis scaling limit.  
**Artifacts:** REPORT.md THREE-13, outbox.jsonl  
**Priority:** high

**THREE-14 | Arithmetic zero exclusion**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic and polynomial analysis. For either supplied arithmetic word, using Theorem 4, capped nearest distance is n^{−I+o(1)}. Exclusion within n^(−a) at arbitrarily large n for each a>0 is equivalent to ordinary RH.  
**Artifacts:** REPORT.md THREE-14, outbox.jsonl, ../../reading/11_paper.tex L288–331  
**Priority:** high

**THREE-15 | Transition-scale root lines**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic and polynomial analysis. Legal lowbit words, L/log n→∞, b=log n. Along any convergent run envelope F_n→F, roots scaled by L/b about 1 and divided in mass by b limit to vertical lengths weighted by slope jumps of F divided by 2π.  
**Artifacts:** REPORT.md THREE-15, outbox.jsonl  
**Priority:** high

**THREE-16 | Logarithm required**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic and polynomial analysis. Legal single full run L=2^q−1 plus L³ separated singleton runs gives nearest distance ∼log n/(3L) and shifted limiting line 1/3.  
**Artifacts:** REPORT.md THREE-16, outbox.jsonl  
**Priority:** high

**THREE-17 | Rational Phase9 rank**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM lowbit histograms of k full sizes 2^q−1. Exact J≥1 Euler entries at primitive ninth root have rational rank min(k,4J+1) by divisibility of B by G_J.  
**Artifacts:** REPORT.md THREE-17, phase.py, phase.log, samcalc_v3_4.py, outbox.jsonl  
**Priority:** high

**THREE-18 | Integer phase lifting**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM full integer histograms at horizon n with known clipped suffix removed. Worst-case jet length sqrt(log₂ n/2)+O(1) by constant coefficient lifting and matching collisions within constant horizon factor.  
**Artifacts:** REPORT.md THREE-17–18, phase.py, phase.log, samcalc_v3_4.py, outbox.jsonl  
**Priority:** high

**THREE-21 | Exact jet threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM legal full runs, J≥1 exact Phase9 Euler entries. First collision N=n+1 equals half weighted coefficient norm of G_J at J=1 and (x+2)G_J otherwise. Mahler bound, 181 finite cases and infinite tail.  
**Artifacts:** REPORT.md THREE-17–18 and THREE-21, phase.py, sharp.py, sharp.log, outbox.jsonl  
**Priority:** high

**THREE-23 | Arbitrary derivative sets**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM full runs, finite S of Euler orders of (1−t)²P at ζ9. First collision T(S)=½ weighted norm of G_S times (x+2) if 1∈S, of G_S alone otherwise. All 32 base subsets plus infinite tail. No control_outcome returned.  
**Artifacts:** REPORT.md THREE-23, subsets.py, subsets.log, phase.py, outbox.jsonl  
**Priority:** high

**THREE-26 | Spectral resolution law**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM full runs. Truthful adaptive Euler questions of cost j+1, B/log₂ n→b≥0. Worst unresolved log_n(max(1,L)) diameter tends (1−4b)_+. Upper bound applies to arithmetic with known suffix.  
**Artifacts:** REPORT.md THREE-23,26, outbox.jsonl  
**Priority:** high

**THREE-27 | Indistinguishable infinite walks**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM model. For any deterministic one-horizon family as THREE-26, b<1/4, two fixed infinite legal walks have matching transcripts infinitely often and all-prefix moment laws with β=0 and 1−4b. The startup prefix must be long enough for the first slot to be at least three.  
**Artifacts:** REPORT.md THREE-26–27, outbox.jsonl  
**Priority:** high

**THREE-30 | Small-energy indistinguishability**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM model under THREE-27. Low heights satisfy every-prefix energy <n/128 with logarithmic maximum and O(log² n) variation. High variation O(n^(1−4b)). Both have positive lower density at every fixed dyadic test.  
**Artifacts:** REPORT.md THREE-26–30, outbox.jsonl  
**Priority:** high

**THREE-110a | Early failed floors**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local causal d=2 cutoff. N=2 residual floor −30, N=24…40 floor +1, last residual above 1.0048. At 2 a longer sum through 256 gives floor −6. No control_outcome returned.  
**Artifacts:** REPORT.md, bridge.md THREE-110, squarefloor.py, squarefloor.log, longfloor.py, longfloor.log, longfloor.bits, longfloor.dat, powerspin.py, jumps.py, outbox.jsonl  
**Priority:** high

**THREE-127 | Arbitrarily sparse changes can block continuation**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Ordinary integer option of THREE-124 on SAM jumps. Flipping signs on any infinite subsequence of exact dyadic log-shell starts creates a natural boundary at Re w=0 for the raw received series. No control_outcome returned.  
**Artifacts:** REPORT.md, protected.md THREE-127, sparse.md, BRANCH.md, outbox.jsonl  
**Priority:** high

**THREE-119 | Two-dimensional phase intensity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Any nonzero holomorphic function on a connected plane domain. g=conj f/f. Local squared increments divided by δ² log(1/δ) converge weakly to 4πΣ m² δ_ρ. p>2 uses δ² and C_{p,m}.  
**Artifacts:** REPORT.md, vortex.md THREE-119, outbox.jsonl  
**Priority:** high

**THREE-120 | Quartic phase response**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Integer m≥1, C_{4,m}/π rational, C_{4,1}=12π, C_{4,m}/m²→16π log 2. All fixed p>2 have the scaled limit integral in THREE-120.  
**Artifacts:** REPORT.md, vortex.md THREE-120  
**Priority:** high

**THREE-121 | Signed current and common-zero count**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Under THREE-119 central oriented increments converge locally in L¹ at O_{f,K}(δ). Distributional curl −4πΣ m δ_ρ. Quadratic polarization on products gives common zeros weighted by 8π times multiplicity products.  
**Artifacts:** REPORT.md, vortex.md THREE-121, outbox.jsonl  
**Priority:** high

**THREE-2 | Dyadic inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. At n=2^k−1 on these walks k dyadic root samples recover all threshold counts and run histogram. Linear inversion on the span needs k coordinates.  
**Artifacts:** REPORT.md THREE-2, outbox.jsonl  
**Priority:** medium

**THREE-8 | Uniform disk comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic and polynomial analysis. Every binary word and |z|≤1. With D=Σ m min(m,1/|1−z|), D/4096≤|P|≤2D.  
**Artifacts:** REPORT.md THREE-8, outbox.jsonl  
**Priority:** medium

**THREE-9 | Complex cap exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic and polynomial analysis. Either arithmetic sign under supplied Theorem 4, any path inside closed disk at distance n^(−a+o(1)) from 1 for fixed a≥0 gives exponent 1+min(a,I).  
**Artifacts:** REPORT.md THREE-9, outbox.jsonl, ../../reading/11_paper.tex L288–331  
**Priority:** medium

**THREE-11 | Local root bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic and polynomial analysis. Substring degree d≥8 log W gives 1/d≤R≤128 log W/d. Corrects preliminary unrestricted note in outbox line 7 via THREE-12.  
**Artifacts:** REPORT.md THREE-11, outbox.jsonl  
**Priority:** medium

**THREE-10 | Low moments**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic and polynomial analysis. Every binary word has L¹ norm comparable to Σ m log(1+m) and fixed 0<p<1 quasi-norm comparable to Σm.  
**Artifacts:** REPORT.md THREE-10, outbox.jsonl  
**Priority:** medium

**THREE-12 | Small degree obstruction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM arithmetic and polynomial analysis. No control_outcome returned. Local legal clipped doubleton and M singleton runs give R=M+3, refuting unqualified logarithmic upper bound in early note.  
**Artifacts:** REPORT.md THREE-12, outbox.jsonl  
**Priority:** medium

**THREE-5 | Arithmetic bound**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM arithmetic. For either source seek norm ≤n^{1+o(1)} along unbounded sites for fixed p>1. Equivalence established in THREE-4.  
**Artifacts:** REPORT.md THREE-5, REPORT.md THREE-4, ../../reading/11_paper.tex L288–331  
**Priority:** medium

**THREE-3 | Seven lights**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. GEN3_COMPLEX_SOLVE recovered counts 4,2,1 from samples 4,4+4i,28 of 1111111. Zero residual. Display truncation remedied by copying full return.   No control_outcome returned.  
**Artifacts:** REPORT.md THREE-3, spectrum.json, spectrum.submitted.json, admission.log, spectrum.return, THREE_SPECTRUM.json key THREE_SPECTRUM, ../../reading/00b_CAPABILITY_MENU.md  
**Priority:** medium

**THREE-6 | Finite comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. All ternary walk words through length 11 passed. Both arithmetic signs through 128 gave zero. No control_outcome returned.  
**Artifacts:** REPORT.md THREE-6, ../../reading/03_samcalc_v3_4.py, check.py, check.log, samcalc_v3_4.py, outbox.jsonl  
**Priority:** medium

**THREE-7 | Incompatible word**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM arithmetic. No control_outcome returned. Local 01 gives linear 2 versus true 1 without forced tents.  
**Artifacts:** REPORT.md THREE-7, check.py, check.log, samcalc_v3_4.py, outbox.jsonl  
**Priority:** medium

**THREE-19 | Jet collisions and recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Phase9 exact sparse collisions J=1 through 6 separated at J+1. Six recoveries through 120 input slots. No control_outcome returned.  
**Artifacts:** REPORT.md THREE-19, phase.py, phase.log, samcalc_v3_4.py, outbox.jsonl  
**Priority:** medium

**THREE-22 | Entire compatible histogram list**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM exact jets at finite horizon. Branching residues enumerate each full-run histogram once. J=1,2,3 examples have one candidate at T_J−1 and two at T_J. No control_outcome returned.  
**Artifacts:** REPORT.md THREE-22, phase.py, exact.py, exact.log, sharp.py, sharp.log  
**Priority:** medium

**THREE-25 | Optimal finite policies**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Phase9 witness tables under THREE-24 for B=4 through 12 have optimal truthful adaptive price B+1. Loaded policies replayed on all rows. No control_outcome returned.  
**Artifacts:** REPORT.md THREE-25, adaptive.py, adaptive.log, jet_strategy.json, replay.log, GUIDE.md, subsets.py, phase.py, samcalc_v3_4.py, outbox.jsonl  
**Priority:** medium

**THREE-28 | Bounded low substitute**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM legal full histograms, arbitrary finite order set S, q≥12. Invisible polynomial U(x)(x^q+2^q x³−(8·2^q−1)x+7·2^q−2) has negative slots only in {1,3,5,7,9}.  
**Artifacts:** REPORT.md THREE-28, packets.py, packets.log, phase.py, outbox.jsonl  
**Priority:** medium

**THREE-29 | Finite packet comparisons**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM exact Phase9. All 255 nonempty subsets through order seven, q=13+max S, matched selected replies. No control_outcome returned.  
**Artifacts:** REPORT.md THREE-29, packets.py, packets.log, phase.py, samcalc_v3_4.py  
**Priority:** medium

**THREE-36 | Sparse edits**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM y changes with subpower counting function preserve every local phase on Re s>0 and all stated degree laws by absolute convergence.  
**Artifacts:** REPORT.md and BRANCH.md THREE-36  
**Priority:** medium

**THREE-37 | Finite ladder and synthetic checks**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM 1052 hits in 1078 prime powers through 8192, 32 matching differences, 400 coefficients, 75 synthetic coincidences. THREE_BRANCH40 exact_zero true checks log full degree X=41. No control_outcome returned.  
**Artifacts:** REPORT.md and BRANCH.md THREE-37, jumps.py, jumps.log, samcalc_v3_4.py, branch.json, branch.submitted.json, branch.admission, branch.display, THREE_BRANCH40.json key THREE_BRANCH40  
**Priority:** medium

**THREE-38 | Independent branch bound**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM. Derive log D(X)≤(1/2+o(1))X on an unbounded sequence directly from arithmetic. THREE-33 establishes equivalence.  
**Artifacts:** REPORT.md and BRANCH.md THREE-33  
**Priority:** medium

**THREE-40 | Exact thin strip example**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM using supplied T89/T99 finite theorem. D_32(100)=113505, normalized logarithmic limit 1/16+(1/2−γ₁/32)H₇.  
**Artifacts:** REPORT.md and loop.md THREE-40, ../../reading/text/10_Companion.pdf.txt p38 L2800–2801, ../../reading/11_paper.tex L957–959, contours.py, contours.log, jumps.py, outbox.jsonl  
**Priority:** medium

**THREE-41 | Projection checks**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM rational tests, 880 synthetic prime-index pairs and eleven synthetic count vectors. Strip degree bit lengths 17,286,3022 at X=100,1000,10000. No control_outcome returned.  
**Artifacts:** REPORT.md and loop.md THREE-41, contours.py, contours.log, jumps.py, samcalc_v3_4.py  
**Priority:** medium

**THREE-45 | Entire error correction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM. An early flip refutes decay of the entire coefficient error from a last-coefficient bound. Scaling observed graph by N^(−γ) leaves bounded up to subpower entire errors integrating to zero. No control_outcome returned.  
**Artifacts:** REPORT.md and analytic.md THREE-44–45, outbox.jsonl  
**Priority:** medium

**THREE-46 | Numerical projection and tail sensitivity**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM full prime-power mask through 2^22 and model pole .7. Degree 16 grid minimum .75+14.29i raw, .49+14.12i after unit tail correction. Varies with degree. No control_outcome returned.  
**Artifacts:** REPORT.md and analytic.md THREE-46, graph.py, graph.log, samcalc_v3_4.py, outbox.jsonl  
**Priority:** medium

**THREE-48 | Arbitrary prefix damage**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM THREE-47 with N^(γ+o(1)) arbitrary flips per horizon. Same exponent for γ<1/2 and for γ=1/2 with max floored at one.  
**Artifacts:** REPORT.md and half.md THREE-48  
**Priority:** medium

**THREE-50 | First two blocks and full mask control**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM 60-trit intervals at k=1,2. At 524288 events total 43579, missed 39. Filling missed rungs changes three positive values to negative. No control_outcome returned.  
**Artifacts:** REPORT.md and gate.md THREE-50, smallk.py, smallk.log, samcalc_v3_4.py  
**Priority:** medium

**THREE-51 | Explicit initial bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM implication on RH for 3≤k≤63. |Z|<.1, V<1.8, E₀≤1.5, T<.1 imply |C−1/2|<2. All stated numeric inequalities checked at 90 trits.  
**Artifacts:** REPORT.md and gate.md THREE-51, half.md, gate.py, gate.log, jumps.py, samcalc_v3_4.py, outbox.jsonl  
**Priority:** medium

**THREE-53 | Integer reproduction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM actual prefix integer comparisons all five pass at k=1,2 with denominators 2^30,2^51. No control_outcome returned.  
**Artifacts:** REPORT.md and integer.md THREE-53, integer.py, integer.log, samcalc_v3_4.py  
**Priority:** medium

**THREE-57 | Three-radius search**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM THREE-55, O(k^5) graph queries after table construction suffice by three circles per center, analytic trapezoid, median and merging. Exact arithmetic query count.  
**Artifacts:** REPORT.md and pulse.md THREE-57, local.md, outbox.jsonl  
**Priority:** medium

**THREE-60 | Phase weights from bits**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Y′(s₀−Rz), Re s₀>1, 0<R<Re s₀. THREE-59 with d=floor(sqrt(log N)) recovers unique edge residue magnitude and angle asymptotically from N bits.  
**Artifacts:** REPORT.md and pulse.md THREE-60, BRANCH.md, outbox.jsonl  
**Priority:** medium

**THREE-61 | Rotation and pulse comparisons**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Numerical checks. QR difference below 2.3e−13, pulse complex error below 1.5e−18 at degree 144. Arithmetic degree 24 worsens relative to 16. Default Python missing mpmath, recovered via existing engine environment. No control_outcome returned.  
**Artifacts:** REPORT.md and pulse.md THREE-61, rotate.py, rotate.log, graph.py, pulse.py, pulse.log, outbox.jsonl  
**Priority:** medium

**THREE-63 | Distance by two gains**  
**Status:** Unconditional  
**Summary & key equation(s):** Under THREE-62 with α>t/R, maximal final output over gains 1,2 and any diverging forward window has d-th root limit α=max(inner radius/t,t/outer radius).  
**Artifacts:** REPORT.md and waves.md THREE-63, waves.py, waves.log, outbox.jsonl  
**Priority:** medium

**THREE-64 | False null at one gain**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Exact two-pole model b=.25,a=.64 at t=.4, residues in waves.md. Leading normalized output zero at gain one and 5.2734375 at gain two. No control_outcome returned.  
**Artifacts:** REPORT.md and waves.md THREE-64, waves.py, waves.log, pulse.py, outbox.jsonl  
**Priority:** medium

**THREE-66 | Conjugate pair trial**  
**Status:** Unconditional  
**Summary & key equation(s):** Numerical model .42±.56i with conjugate residues. Observed normalized error below .000467 at d=144. No control_outcome returned.  
**Artifacts:** REPORT.md and waves.md THREE-66, waves.py, waves.log, pulse.py  
**Priority:** medium

**THREE-69 | Inner quotient cost**  
**Status:** Unconditional  
**Summary & key equation(s):** Hardy theory. For coprime inner quotient I/B regular at zero, limiting squared origin graph cost 2/|B(0)|². One pole at 1/2 gives three bits for the stated example.  
**Artifacts:** REPORT.md and pressure.md THREE-69  
**Priority:** medium

**THREE-71 | Independent energy estimate**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM. The independent arithmetic tail or uniform one-bit bound is open. THREE-67 shows either finite energy or the graph bound would give RH.  
**Artifacts:** REPORT.md, returns.md THREE-71, pressure.md  
**Priority:** medium

**THREE-73 | Certified return record**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc 420-trit enclosures through d=64. Squared energy .987270856458993108… and product 1.986577135747925432… . Euler acceleration from 640-site digit logs and completed zeta terms. No control_outcome returned.  
**Artifacts:** REPORT.md and resolution.md THREE-73, pressure.py, pressure.log, jumps.py, samcalc_v3_4.py  
**Priority:** medium

**THREE-74 | Quartet crossings**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local artificial quartets added to actual logarithmic derivative with normalization reset. t=2, ε=.25 crosses energy at d=10 and graph at d=37. No control_outcome returned.  
**Artifacts:** REPORT.md and resolution.md THREE-74 table, perturb.py, perturb.log, pressure.py, jumps.py, outbox.jsonl  
**Priority:** medium

**THREE-78 | Arithmetic recovered from full expansion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For fixed b,h>0 normalized THREE-77 energy starts 1−Σ Λ(n)² n^(−2σ)/L²+O(L^−3), L=W(bN/π²). All moments determined by successive coefficients.  
**Artifacts:** REPORT.md, chirp.md THREE-78, outbox.jsonl, chirp.py, chirp.log  
**Priority:** medium

**THREE-79 | Phase FFT aliasing**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAMcalc prime input plus NumPy. For σ=6,b=1.5 finite product to 127, negative FFT half .0017935→.0009667 when grid quadrupled, continuum ξ has absent negative modes. SciPy unavailable, shifted Stirling used locally. No control_outcome returned.  
**Artifacts:** REPORT.md, chirp.md THREE-79, chirp.py, chirp.log  
**Priority:** medium

**THREE-81 | Window comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc primes plus NumPy finite observation. For σ=2,b=1.5 and product to 127, N=2048 sixth-power window reads seven coefficients within .00034 on grids 2^19 and 2^21. Sharp band (16384,65536] fine grid error about .030 at 1/3. No control_outcome returned.  
**Artifacts:** REPORT.md, signed.md THREE-81, chirp.py, demod.py, demod.log, smooth.py, smooth.log, outbox.jsonl  
**Priority:** medium

**THREE-82 | Critical Laplace law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Under a² of (F1), (2σ−1)(log m,log n) tends in distribution and moments to independent Exp(1) variables as σ↓.5, giving a bilateral exponential difference.  
**Artifacts:** REPORT.md, signed.md THREE-82, chirp.md, outbox.jsonl  
**Priority:** medium

**THREE-87 | Conjugate-pair cancellation control**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composed with integer recurrence. Model b=γ=1, multiplicities 1–3, δ=1/q for q=16,64,256. At q=256,m=1 scaled adjacent absolute amplitudes 1.47153 and .002874, band intensity .535756 vs limit .531426. No control_outcome returned.  
**Artifacts:** REPORT.md, lagwave.md THREE-87, lagwave.py, lagwave.log  
**Priority:** medium

**THREE-91 | Actual first-zero lattice**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAMcalc 112-trit eta on 21×21 grid step 10^−5 centered .5+14.13472i. Only (10,10) has charge +1. Boundary count certified by derivative bounds.  
**Artifacts:** REPORT.md, spin.md THREE-91, spineta.py, spineta.log, certify.py, certify.log, analytic.md THREE-42, outbox.jsonl  
**Priority:** medium

**THREE-92 | Domino corruption control and sharp order**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local two flips create a dipole, five dominoes on constant field change twice the x moment by −10. For smooth weight equal to x on a patch, O(n) selected flips produce nonvanishing change in (B3). No control_outcome returned.  
**Artifacts:** REPORT.md, spin.md THREE-92, spineta.py, spineta.log, certify.py, outbox.jsonl  
**Priority:** medium

**THREE-94 | Minimax price of signed charge**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc strategy and independent argument. Unit binary queries with e adversarial wrong replies, arbitrary corners need 5e+4 worst queries, promised marked need 3e+2, simple grid boundary length P divisible by four needs P(e+1)+e for winding. Exhaustive replay at e=0,1,2 for corner tasks. No control_outcome returned.  
**Artifacts:** REPORT.md, votes.md (V2), spin.md, chargegame.py, chargegame.log, charge_0_0.json, charge_0_1.json, charge_0_2.json, charge_1_0.json, charge_1_1.json, charge_1_2.json  
**Priority:** medium

**THREE-96 | Uniform height estimate for sign errors**  
**Status:** Unconditional  
**Summary & key equation(s):** Under THREE-95 coordinate error ≤2^−k² on finite sum, per unit height T at most O(k² log⁴(3+|T|)) isolated bits. Jensen and interpolation treat near ties.  
**Artifacts:** REPORT.md, words.md (I3), spin.md (B2)  
**Priority:** medium

**THREE-98 | Clock angle control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAMcalc plus NumPy. Scaled simple model at fixed zero angle gives twice the scheduled limit. At k=24 model counts 291,1157,2590 with scheduled offsets for m=1,2,3 and local line-zero eta expansion 299. Unscheduled m=1 counts 575 or 186. No control_outcome returned.  
**Artifacts:** REPORT.md, words.md THREE-98, isolated.py, isolated.log, certify.py  
**Priority:** medium

**THREE-101 | Exact exponential source controls**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc integer Dirichlet convolution plus independent fourth-root intervals at s=.75. Through 65536 original .12298364, square-flipped .27315099, thinned .00636642. No control_outcome returned.  
**Artifacts:** REPORT.md, jumpwords.md THREE-101, dirspin.py, dirspin.log, jumps.py  
**Priority:** medium

**THREE-103 | Digit and square-block realizations**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM. Normalized digit increments and their balanced binary version have bounded signed prefix error vs z. One weighted pulse per completed square block has O(√X) error.  
**Artifacts:** REPORT.md, tilt.md THREE-103, BRANCH.md, outbox.jsonl  
**Priority:** medium

**THREE-104 | Gaussian smoothing alternative**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM. Under (T1), Gaussian log cutoff X=2^(L^5) truncated at X² gives exp(−c L⁴) absolute error on THREE-102 grid by Mellin shift.  
**Artifacts:** REPORT.md, tilt.md THREE-104, outbox.jsonl  
**Priority:** medium

**THREE-106 | Exact root-index arithmetic**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc, fixed d≥2. Perfect-power support closed under Dirichlet convolution. Given signs, isolated criterion computable in O_d(X^(1/d) polylog X) bit operations with M=k, X=2^(8M) and stated height. Exact finite convolution agreement for d=2,3,4 at X=65536.  
**Artifacts:** REPORT.md, powercode.md THREE-106, tilt.md, words.md, powerspin.py, powerspin.log, jumps.py, outbox.jsonl  
**Priority:** medium

**THREE-106a | Finite latency and feedback removal**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local controls for one-block lookahead, cutoff word zero-extended after 65536. d=4 first 15 output signs coincide with empty input. d=2,3 have 111,17 disagreements. Without feedback all three agree with empty. No control_outcome returned.  
**Artifacts:** REPORT.md, powercode.md THREE-106, powerspin.py, powerspin.log, jumps.py, outbox.jsonl  
**Priority:** medium

**THREE-112 | Dense movement and taper sharpness**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc order 16 through X=16384 at s=.75, one-place shift shares only one hit of 1933. Original, shift and b=.75 thinning give .11905646, .11913376, .01114007. Taper control inherits artificial zero mass for fixed b in (.5,1) by analytic disks. No control_outcome returned.  
**Artifacts:** REPORT.md, tilt.md THREE-112, jumpwords.md, words.md, taper.py, taper.log, dirspin.py, jumps.py, outbox.jsonl  
**Priority:** medium

**THREE-131 | Simultaneous prefix Plotkin bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, combinatorics. For every K>1 and ε>0 a sufficiently large finite family of labeled binary strings agreeing through A, lengths B≤K A, contains two with Hamming distance ≤(.5+ε)b through every b≤B.  
**Artifacts:** REPORT.md, delay.md THREE-131, outbox.jsonl  
**Priority:** medium

**THREE-20 | Padding assertion**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local unexpected assertion caused by comparing four slots with three at n=9. Corrected harness in THREE-19.  
**Artifacts:** REPORT.md THREE-20, phase_initial.py, phase_initial.log, phase.py, phase.log, outbox.jsonl lines 12–16  
**Priority:** low

**THREE-81a | Doubled Euler phase**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local implementation fault at THREE-81 settings in rectangular probe. Multiplication by Euler phase twice reversed signs for 2 and 1/2. Corrected by inverse phase. No control_outcome returned.  
**Artifacts:** REPORT.md, signed.md THREE-81, chirp.py, demod_initial.py, demod_initial.log, demod.py, demod.log  
**Priority:** low

**THREE-116a | Unspaced packing issue**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local packing attempt in THREE-116 allowing single-unit count differences has exponentially small separation for adjacent counts. Require multiples of ceil(exp(.6L)) instead. No control_outcome returned.  
**Artifacts:** REPORT.md, rankthree.md THREE-116 quantization paragraph  
**Priority:** low

**THREE-149 | Small-degree correction in the shared root estimate**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local mathematical correction, no engine control_outcome returned. The initial unrestricted root-distance upper estimate omitted small d. For d=L−1≥8 log W use 128 log W/d, otherwise retain the clipped estimate. See THREE-12 for the obstruction.  
**Artifacts:** REPORT.md THREE-11–12, outbox.jsonl lines 7–9  
**Priority:** low

**THREE-150 | Fixed-height phase correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM phase handoff. At fixed scaled height C, multiples kp can also contribute. The initial single-interval suggestion must include the union over k≥1 and a small-prime truncation. The corrected statement is in BRANCH.md.   Local mathematical correction, no control_outcome returned.  
**Artifacts:** REPORT.md, BRANCH.md THREE-35–36, outbox.jsonl lines 26–28  
**Priority:** low

**THREE-151 | Earlier local receiver proposals**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM jump derivatives in a fixed disk. Initial Hankel spectral projector and denominator avoidance by a Cartan contour were replaced by point-normalized graph fitting in THREE-43–45. THREE-123 gives a different Hankel test on a Dirichlet exponential.  
**Artifacts:** REPORT.md, outbox.jsonl lines 33–37, analytic.md, readingcode.md  
**Priority:** low

**THREE-152 | Interpolation check exchanged with TWO**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Local analytic check on a peer argument. Interpolating the quotient at neighboring roots a,b leads to weights (b−x)/|P′(a)| and (x−a)/|P′(b)|. For L≥1 the damping |t|^(1/L) exp(−exp(−4L)t²) is uniformly bounded by rescaling t by exp(2L). No global estimate inferred.  
**Artifacts:** outbox.jsonl line 38, REPORT.md  
**Priority:** low

**THREE-153 | Full disk damping and gain proposals**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM. Earlier proposed subexponential gain limit for regularized Y′ and a general gain test for the completed derivative. Only the later normalized one-bit criterion in THREE-67 is invoked here.  
**Artifacts:** outbox.jsonl lines 57–61, REPORT.md, pressure.md, returns.md  
**Priority:** low

**THREE-154 | Earlier phase-grid proposals**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Complex analysis. Full quadrant transport, a minimum-edit Lipschitz test and vertical phase triples were suggested for mesh signs. The implemented finite receiver uses alternating signs and the later coarse and scheduled tests in THREE-88–98. The proposed transport and min-cut variants remain separate.  
**Artifacts:** outbox.jsonl lines 81–88, REPORT.md, spin.md, votes.md, words.md  
**Priority:** low

**THREE-155 | Preliminary moment compression**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM. Early dyadic packet suggestion kept O(log X) moments at O(log X) bits on each scale. Superseded for universal continuation by the sign constructions in THREE-113 and THREE-124.  
**Artifacts:** outbox.jsonl lines 94–97, REPORT.md, rankthree.md, sparse.md  
**Priority:** low

**THREE-156 | Intermediate power rounding**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM. The preliminary d-th power rule contemplated nearest rounding and cumulative floors after interpolation. Nearest coefficient rounding alone supplied an absolute error bound only to Re s>1/d. The sign feedback rule THREE-105 supplies the required larger domain.  
**Artifacts:** outbox.jsonl lines 98–100, REPORT.md, powercode.md  
**Priority:** low

**THREE-157 | Fourth generator proposal**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** General coding. Initial moving nodes used extra log generator √2 for shifts. The later cubic unit with three generators and expanding layers in THREE-113–115 sufficed without this additional coordinate.  
**Artifacts:** outbox.jsonl lines 108–112, REPORT.md, rankthree.md  
**Priority:** low

**THREE-158 | Intermediate ordinary placements**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** General coding. The initial ordinary rounding of weighted Chebyshev packets and the subsequent smooth square-root location proposal were superseded by the dyadic log grid and interpolation at actual integer logs in THREE-124.  
**Artifacts:** outbox.jsonl lines 116–119, REPORT.md, rankthree.md, sparse.md  
**Priority:** low

**THREE-159 | Three-slot repair proposal**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** General coding. Early balancing pair with restoring third sign and delayed shell copy for vanishing error density was replaced by growing balanced groups and separate delay regimes in THREE-128–132.  
**Artifacts:** outbox.jsonl lines 120–124, REPORT.md, protected.md, delay.md  
**Priority:** low

**THREE-160 | Reproduction and retained records**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc staged 3.4.0 used unchanged. Run reading locators, tested replay and version mapping retained. The earlier partial index formatter is provenance only and should not be run over the completed index.  
**Artifacts:** REPORT.md, READING_NOTES.md, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md, UPGRADE_INDEX.md, index_entries.py, replay.log, jet_strategy.json, samcalc_v3_4.py, ../../reading/03_samcalc_v3_4.py, outbox.jsonl lines 1–134, opening.md, closeout.md  
**Priority:** low

**THREE-161 | Capability launcher and display limits**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Local implementation observation, no control_outcome returned. Generic launcher lacked CURRENT_REVISION/capability_menu.py. Used staged 254-operation menu and installed contracts. Full spectrum display cut at 12000 characters, complete receipt retained.  
**Artifacts:** REPORT.md THREE-3, ../../reading/00b_CAPABILITY_MENU.md, spectrum.json, spectrum.return, THREE_SPECTRUM.json key THREE_SPECTRUM, UPDATE_INDEX.md  
**Priority:** low
