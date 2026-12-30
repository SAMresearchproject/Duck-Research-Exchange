**R-ONE-001 | Packing and legal costs**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 1–4,8–10, TWO-1–4,7–9. Binary edit distance P_H, exponent min(I,1−b) under Companion Thm 4, legal unit walk cost factors 7/6 complete and 2 clipped.
**Artifacts:** REPORT.md §Packing, check1.py, check1.txt, endpoints.py, endpoints.txt. TWO_PACK_1 log 3 EXACT_LOG_EXPRESSION, no control_outcome returned.
**Priority:** highest

**R-ONE-002 | Insertion and failed greedy check**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** REVIEW.tsv rows 6,10. TWO-5 false run 16. Separate exploratory greedy failure on TWO-9 superseded by endpoint recurrence.
**Artifacts:** check1.txt, endpoints.txt, REPORT.md §Packing. No control_outcome returned.
**Priority:** medium

**R-ONE-003 | Source and display**
**Status:** Open / Diagnostic
**Summary & key equation(s):** REVIEW.tsv rows 5,7. TWO-6 subpower estimate open. TWO-4a compact comparison resolved after four omissions.
**Artifacts:** check1.py, TWO/native_return.json, REPORT.md §Packing. No control_outcome returned.
**Priority:** high

**R-ONE-004 | Sparse energy and exact half-power lower constant**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 11,13–20. TWO-44–52. For corrected r>0 or plain positive integer powers the extended limits follow under the alternatives in TWO-46. New review deduction at half power on a finite liminf sequence gives liminf E/log T ≥ S_half/π directly by σ=log²(T)/T, using TWO-47–48. Sharp and ramp aggregate constants include half the respective residue mass under TWO-42 condition 2.
**Artifacts:** Energy.md §§Window, Sparse, Limits, Finite. inverse.py, inverse.txt. No control_outcome returned.
**Priority:** highest

**R-ONE-005 | Alternative smoothing**
**Status:** Open / Diagnostic
**Summary & key equation(s):** REVIEW.tsv row 12 TWO-44a. General rational weights and delay factor remain proposals.
**Artifacts:** TWO/REPORT.md:481, Energy.md §Window. No control_outcome returned.
**Priority:** low

**R-ONE-006 | Signed shell and deterministic lower endpoint**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 21–24,26 TWO-71–75. Signed norm exponent Θ−1, separation for Θ<1 and edge test for 1/2<Θ<1. New review deduction for fixed 1<c<2, averaging only cutoff L+r over [0,1], eventual nonpositive integrated defect from cL to infinity or L³ iff RH.
**Artifacts:** Shell.md §§Signs, Separation, One cutoff, Replay. shell.py, shell.txt. No control_outcome returned.
**Priority:** highest

**R-ONE-007 | Broad finite intervals**
**Status:** Open / Diagnostic
**Summary & key equation(s):** REVIEW.tsv row 25 TWO-74a. P(L) cancels on subtracting two first-shell tails.
**Artifacts:** Shell.md §One cutoff. No control_outcome returned.
**Priority:** high

**R-ONE-008 | Triangular prime margins**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 27–29 TWO-76–78. For h≥1 or h=log(3/2) positivity throughout x≥h iff RH. On RH limsup h²/2+F(h) for any fixed h>0. Includes correction of handoff 78.
**Artifacts:** Shell.md §Triangle, narrow.py, narrow.txt. No control_outcome returned.
**Priority:** highest

**R-ONE-009 | Width control**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** REVIEW.tsv row 30 TWO-79. Prime 3 defeats h≤.36 positive. Optimal width remains open.
**Artifacts:** Shell.md §Triangle, controls.py, controls.txt. No control_outcome returned.
**Priority:** medium

**R-ONE-010 | Signed growth and root resolution**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 31–37 TWO-80–86. Nonreal isolated singularities of the specified types force both signed masses in proportional windows. For positive roots with displacement exponent −a the norm rate is max(D_r₀,D−a). Above-threshold zero multiplicities determine component counts when c<D and C>2. Delay model independently illustrates finite gaps.
**Artifacts:** RootsReview.md §§Two moments, Visibility, Components, Finite checks. roots.py, tangent.py, roots.txt, islands.py, islands.txt. No control_outcome returned.
**Priority:** highest

**R-ONE-011 | Quadratic rational coefficient detects horizontal excess**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 38–40 TWO-87–89 plus TWO-83. New deduction for N=2^m. On RH [r²]E_m converges finitely. Otherwise it is eventually positive with exponent 2Θ−1 in N. The whole polynomial retains the gcd count.
**Artifacts:** RootsReview.md §§Quadratic coefficient, Sampling, rootpoly.py, rootpoly.txt, curvature.py, curvature.txt. No control_outcome returned.
**Priority:** highest

**R-ONE-012 | Binary band capacity**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 41–42,44–50 TWO-107–115 excluding 108a. For arbitrary binary inputs fixed bands have log cost (a−b)²L²/(2I) in nats under TWO-110, growing bands at fixed tolerance have aHL²/(2π) under TWO-107. Real spectral dimension, greedy coordinates, stationary energy and finite packet replay included.
**Artifacts:** CapacityReview.md §§Growing bands through Limits and equilibrium, moments.py, hitmatrix.py, moments.txt. No control_outcome returned.
**Priority:** highest

**R-ONE-013 | Projection with smaller packets**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 42–43, TWO-108,108a,104,97. Review deduction for signed hit discrepancy O(√X) at every prefix and fixed Cayley b>1/2. True Chebyshev partial sums with degree O_b(L^(5/4)) per geometric block preserve strong projection at log λ=N/√log N using O(log^(9/4) X) bits. Cruder 5/2 storage estimate superseded by Cayley real-part split. Slower divergent overhead allowed with adjusted λ.
**Artifacts:** CapacityReview.md §Projection from smaller packets. No control_outcome returned.
**Priority:** highest

**R-ONE-014 | Quadratic interpolation bound and independent probes**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 51–56 TWO-116–121. New deduction improves simultaneous real-flag bound to m√(m(m+1)/2) by determinant-optimal probability design. Both prices in TWO-110 persist under half-step scalar errors. At p=6 on the stated sparse words fixed/adaptive costs 20/18 and 18/16, including new uncentered fixed count.
**Artifacts:** ProbesReview.md §§Quadratic simultaneous interpolation through Numerical band and Execution. band.txt, bandgreedy.txt, flag.txt, flags_more.txt, residue.txt, centered.txt, residue.json, centered.json, policycheck.txt and corresponding scripts. No control_outcome returned.
**Priority:** highest

**R-ONE-015 | Signed triple pole recovery at shorter cutoff**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 57–60 TWO-122–125. Base-54 signed quarter count transfers the right divisor, including after <1/4 upper Banach corruption. Review deduction uses 6^N action terms plus neighbors for asymptotic tie readings, 10^N for O(2^−N) tail.
**Artifacts:** ProbesReview.md §§Triple transfer, Shorter filter and Execution, quarter.py, quarter.txt. No control_outcome returned.
**Priority:** highest

**R-ONE-016 | Lift and hysteresis**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 61–65,70 TWO-126–130,135. Full-strip square tracking, sharp B=g(2)/2 for all corridor starts with bound a<1, and off-RH edit and Hamming exponents I and 1. Direct Hamming argument uses step spacing.
**Artifacts:** LiftReview.md §§Hysteresis and edit distance through Corridor. quarter.py, quarter.txt, lift.py, lift.txt. No control_outcome returned.
**Priority:** highest

**R-ONE-017 | Half-density spin and command channels**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 66–69 TWO-131–134. Log-cubed speed decay and <1/2 upper Banach substitutions permit bounded lift. Dithered commands can be erased at zero density. Fixed-grid replay has 803 survivors.
**Artifacts:** LiftReview.md §Half-density lifting, antipode.py, antipode.txt. No control_outcome returned.
**Priority:** highest

**R-ONE-018 | Full strip from noisy square packets**
**Status:** Unconditional
**Summary & key equation(s):** New review deduction joining TWO-123,128,131,132,134 (rows 58,63,66–67,69). One spin per square, separate spin or command substitution channels of upper Banach density <1/2. Exact transmitted knots imply strictly causal v estimates with error O_A(log^−A k) for every A, improving preliminary polylog error.
**Artifacts:** LiftReview.md §One noisy spin per square for the full strip. Synthetic W8 knotcheck.py and knotcheck.txt. No control_outcome returned.
**Priority:** highest

**R-ONE-019 | Geometric phases and signed observations**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 71–77 TWO-136–142. Shift average exponent min(1,I+a) off RH. Geometric A confined on RH, log size tends in density to I and dithered C has density I. Uses stated Ingham and Turán–Nazarov inputs.
**Artifacts:** PhaseReview.md §§Shift average through Large values and characters. equid.py, equid.txt, equid_check.py, equid_check.txt. No control_outcome returned.
**Priority:** highest

**R-ONE-020 | Critical lag detects attainment**
**Status:** Unconditional
**Summary & key equation(s):** New review deduction on TWO-142 row 77. For 0<I<1 lag floor(k^(1−I)) yields B mismatch mean J(log N)+o(1), tending to zero for unattained edge and recurring without convergence with positive liminf for attained edge. Arbitrary real offsets have exact Haar criterion l*(1−a)<I off RH.
**Artifacts:** PhaseReview.md §Critical lag and general offsets. No control_outcome returned.
**Priority:** highest

**R-ONE-021 | Erasure-aware spectral decoder**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 78–80 TWO-143–145. Distinct right parts have distance 1/2 for class (2). New quota extends finite-prefix vague recovery on class (3) to limsup weighted loss (2 errors + erasures)/N below 1/2.
**Artifacts:** PhaseReview.md §Recovery and erasures. No control_outcome returned.
**Priority:** highest

**R-ONE-022 | Scheduling and list radius**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 81–86 TWO-146–151. Fresh known orthogonal records attain sphere cost plus O(b+1). Universal schedule gives joint normality for distinct nonempty right parts of class (3). Review extensions give exact list radius after discarding the highest s mass of minority count and waiting ≤K exp(−(log K)^δ) under mode count O(T^q), δ<1−q, on the stated finite list.
**Artifacts:** ScheduleReview.md §§Exact erasure tradeoff through Replays and fault. rotate.py, rotate.txt, rotate.json, universal.py, universal.txt, universal.json, universal_sites.json, schedulecheck.py, schedulecheck.txt. No control_outcome returned.
**Priority:** highest

**R-ONE-023 | Overwritten coefficients**
**Status:** Open / Diagnostic
**Summary & key equation(s):** REVIEW.tsv row 87 TWO-152. Degrees 18–20 overwritten, 12 bad cells in first table. Superseded by TWO-151 modular addition, R-ONE-022.
**Artifacts:** TWO/universal_first.py:58, TWO/universal_first.txt, schedulecheck.txt. No control_outcome returned.
**Priority:** medium

**R-ONE-024 | Strip measurement and symmetric minimax**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 88–90 TWO-153–155. Finite digit kernel retains all nontrivial poles. At fixed b>1 the W model bit cost is asymptotic to bT log T log log T/(2π² log 2), a lower leading price for any fixed admissible multiplier over the finite symmetric class.
**Artifacts:** ScheduleReview.md §Strip measurement and minimax, strip.py, strip.txt. No control_outcome returned.
**Priority:** highest

**R-ONE-025 | Local roots and shifted lines**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 91,93–96 THREE-11,13–16. New review deduction for legal words with b=log(W/L²)→∞, b=o(L) gives limsup RL/b≤1, bounded b gives R=O(1/L) as L→∞. For I>0 and Companion moments limsup RL/log n≤1−I. Shifted-line model has RL=log L+2 log log L+o(1).
**Artifacts:** RootLines.md §§A smaller parameter and sharp leading constant through Review of the original scales. No control_outcome returned.
**Priority:** highest

**R-ONE-026 | Small-degree control and padding fault**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** REVIEW.tsv rows 92,100 THREE-12,20. R=M+3 contradicts unrestricted preliminary estimate at d=1. Separate n=9 trailing-zero comparison repaired by THREE-19.
**Artifacts:** RootLines.md, THREE/outbox.jsonl:7–9, THREE/phase_initial.py:76, orbitcheck.txt. No control_outcome returned.
**Priority:** medium

**R-ONE-027 | Exact Phase9 histogram rank and recovery**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 97–99 THREE-17–19. Rank min(k,4J+1) for k full slots, known clipping. Exact integer worst-case jet length √(log₂ n/2)+O(1).
**Artifacts:** RootLines.md §Phase9, phase.py, phase.log, orbitcheck.py, orbitcheck.txt. No control_outcome returned.
**Priority:** high

**R-ONE-028 | Return energy criterion**
**Status:** Open / Diagnostic
**Summary & key equation(s):** REVIEW.tsv row 101 THREE-71. The uniform graph bound or independent finite return estimate remains open.
**Artifacts:** DirectionReview.md §Pressure. No control_outcome returned.
**Priority:** high

**R-ONE-029 | Return and graph resolution**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 102–103,105 THREE-72,73,75. On original RH with t>0 away from zero ordinates the quartet model has 2cε²D_R=log(1/ε)−½log log(1/ε)+O(1) by review refinement. D_G≍ε^−4. Finite original energies through 64 enclosed without RH.
**Artifacts:** DirectionReview.md §§Pressure through Resolution and second term. pressure.py, jumps.py, pressure.log, graphcheck.py, graphcheck.txt. No control_outcome returned.
**Priority:** highest

**R-ONE-030 | Model quartet and aliasing controls**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** REVIEW.tsv rows 104,109 THREE-74,79. Quartet t=2 ε=.25 crosses at 10 and 37. FFT negative grid mass drops on refinement at σ=6.
**Artifacts:** DirectionReview.md, perturb.py, perturb.log, graphcheck.txt, chirp.py, chirp.log. No control_outcome returned.
**Priority:** medium

**R-ONE-031 | Directional spectrum and signed extraction**
**Status:** Unconditional
**Summary & key equation(s):** REVIEW.tsv rows 106–108,110 THREE-76–78,80. For fixed b,h>0 positive tail has Lambert mixture, signed ratio readings follow from a finite band. Review deduction identifies the exact fixed-shift obstruction and gives both supremum and measure Θ−1/2 for shifts with negative-mode energy.
**Artifacts:** DirectionReview.md §§Exact fixed-shift obstruction, Spectral tail, Signed band. No control_outcome returned.
**Priority:** highest

**R-ONE-032 | Window and critical scaling**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 111,113 THREE-81,82. Seven finite product errors below .00034 with smooth window. Independent Exp(1) limits under squared weights as ε↓0.  
**Artifacts:** MotionReview.md §Probes, smooth.py, demod.py, chirp.py and corresponding logs. No control_outcome returned.  
**Priority:** medium

**R-ONE-033 | Doubled Euler phase**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** REVIEW.tsv row 112 THREE-81a. Opposite signs at 2 and 1/2 repaired by inverse phase in R-ONE-032.  
**Artifacts:** MotionReview.md §Probes, demod_initial.py and demod_initial.log. No control_outcome returned.  
**Priority:** low

**R-ONE-034 | Exact complementary zero observations**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 114–118 THREE-83–87. For b>0 displacement measures line mass, first reverse derivative sees right zeros. Review deductions give meromorphic inversion in b, a pair test for M5 and exact integer sampling of M7.  
**Artifacts:** MotionReview.md §§Moving line, Energy, Intensity, lagwave.py and lagwave.log. Shared inversion and sampling via post. No control_outcome returned.  
**Priority:** highest

**R-ONE-035 | Charge by diagonal signs**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 119–120 THREE-88,89. With edge rotation plus twice vertex error below π/2 the sum of B1 counts zeros. Eventual absence of retained marks with specified eta precision iff RH.  
**Artifacts:** MotionReview.md §Signs. No control_outcome returned.  
**Priority:** high

**R-ONE-036 | Exact start and corrected range argument**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 121–122,124 THREE-109,110,111. RH iff all stated causal residual floors vanish from 41. Finite bridge unconditional. Corrected THREE-110 proof of 128-bit range by splitting at L/2. Parity criterion for either convention and fixed d≥2.  
**Artifacts:** BridgeReview.md §§Tail, Finite bridge, Parity. Local bounds41.py, longfloor.py, squarefloor.py, powerspin.py, jumps.py, seg.cpp, sweep.py, sweep.cpp, matching .log, .dat, .bits, .skip, .in files as listed there and bridgecheck.py/log. Repair posted. No control_outcome returned.  
**Priority:** highest

**R-ONE-037 | Early floors**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** REVIEW.tsv row 123 THREE-110a. N=2 gives −30 vs −6 through 256. N=24…40 give +1.  
**Artifacts:** BridgeReview.md §Finite bridge, squarefloor.log, longfloor.dat. No control_outcome returned.  
**Priority:** high

**R-ONE-038 | Shift and thinning**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv row 125 THREE-112. Degree 16 evaluation at 3/4, dense shift overlap 1/1933. Disk transfer at fixed introduced zero for 1/2<b<1.  
**Artifacts:** BridgeReview.md §Taper, taper.py/log, dirspin.py, jumps.py. No control_outcome returned.  
**Priority:** medium

**R-ONE-039 | Minimal generators even with unlimited lookahead**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 126–129 THREE-113–116. For all binary inputs, fixed weighted sign slots and holomorphic error on Re s>0, B(X)/log²X→∞. Review deduction removes causality by packing against all output prefixes. Three generators suffice causally with entire discrepancy and arbitrarily slow diverging overhead.  
**Artifacts:** RankReview.md §§Geometry, Moment transfer, Localization. Stronger converse posted. No control_outcome returned.  
**Priority:** highest

**R-ONE-040 | Unspaced packing control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** REVIEW.tsv row 130 THREE-116a. Unit differences fail to force growing separation. Multiples of ceil(exp(.6L)) achieve exponent .0475 in the weighted norm.  
**Artifacts:** RankReview.md §Localization. No control_outcome returned.  
**Priority:** low

**R-ONE-041 | Sparse packet and balanced information**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 131,133 THREE-126,128. Pending balances close three moments. Groups with b²/M→0 admit asymptotic auxiliary rate one while preserving entire discrepancy.  
**Artifacts:** FiberReview.md §§Finite packet, Sparse edits, sparse.py/log/bits. No control_outcome returned.  
**Priority:** high

**R-ONE-042 | Lacunary edit obstruction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** REVIEW.tsv row 132 THREE-127. Infinitely many exact shell-start flips create natural boundary Re w=0 for ordinary integer jump representative.  
**Artifacts:** FiberReview.md §Sparse edits. No control_outcome returned.  
**Priority:** high

**R-ONE-043 | Sharp delay-dependent thresholds**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 134–137 THREE-129–132. Coordinatewise eventual arbitrary-word recovery below half. For universal analytic recovery with fixed power delay, fixed causal polylog positions and common absolute majorant the threshold is one quarter.  
**Artifacts:** FiberReview.md §Density and delay, RankReview.md §Localization. No control_outcome returned.  
**Priority:** highest

**R-ONE-044 | Connected limit sets in analytic representatives**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 138–140 THREE-133–135. Fixed input, THREE-124 grids with h at most doubling. Review extension gives exactly nonempty compact connected K of invariant mean-zero laws as empirical limit sets, dimension inf_K h/log 2. Normal representatives alone have dimension one despite nullity.  
**Artifacts:** FiberReview.md §§Laws and size, Review extension. Shared by post. No control_outcome returned.  
**Priority:** highest

**R-ONE-045 | Shorter positive pulse blocks**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 141–145 FOUR-51–55. Corrected pole factor 1+1/n. Review deduction using parent Ingham estimate gives limit Θ−1/2 on floor √n readings, even divided by fixed logarithmic powers. Off RH sufficient power p>3(1−Θ)/(2(2−Θ)), p<1.  
**Artifacts:** DoublingReview.md §§Positive pulse, Alias separation. pulse10.py/json, rebuild.py and FOUR/RIGIDITY.md Ingham paragraph. Posted. No control_outcome returned.  
**Priority:** highest

**R-ONE-046 | Integer observations and robustness**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 146–150 FOUR-56–60. Dense floor averages recover Θ through doubled blocks with parity separation. For L→∞, L=o(B), order statistic tolerates floor L^b arbitrary edits for fixed 0≤b<1.  
**Artifacts:** DoublingReview.md §Integer register, octave.py/json, rebuild.py, terminal.py, cascade.py as restored at FOUR-215. No control_outcome returned.  
**Priority:** highest

**R-ONE-047 | Exact drop for every width**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 151–154 FOUR-101–104. For monotone nonnegative integers with increments ≤B, review extension removes h≥4B². Sharp drop equals least e satisfying the explicit reachability conditions in PartitionReview.md. Includes failure of B−1 extrapolation.  
**Artifacts:** PartitionReview.md §§Witnesses, Exact drop, Computation. lagcheck.py/log, partition.py, partition_pre.txt, partition_linear.py/json, partition_path.json, partition_cascade.py/json. Posted. No control_outcome returned.  
**Priority:** highest

**R-ONE-048 | Variation and travel**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 155–160 FOUR-105–110. Sampling gap ≤V_X(h). Off RH relative decay, travel and clock exponents for both maps. Averaged map exact unconditionally. Raw map upper travel bounds suffice for slow-clock equivalence.  
**Artifacts:** PartitionReview.md §§Computation, Variation, Travel. rigidity.py/json, partition_linear.py, blocks.py, unsigned.py, rebuild.py, dense.npy regenerated through 2^20. No control_outcome returned.  
**Priority:** highest

**R-ONE-049 | Arithmetic phase and fitted histories**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 161,163–164 FOUR-131,133,134. Costs 253/755 for clean/edited prefixes. Both optimal envelopes have maximal error 27/64.  
**Artifacts:** GraphReview.md §Replay lists exact graphs/ scripts and matched outputs. No control_outcome returned.  
**Priority:** high

**R-ONE-050 | Fixed windows fail to sustain paths**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** REVIEW.tsv row 162 FOUR-132. H=25,J=16 gives 869 edited starts and no final state. Four variations still need restarts. Sustainable hard-grid tuning open.  
**Artifacts:** GraphReview.md §Replay, graphs/density_path.py, density_trials.py and named JSON files. No control_outcome returned.  
**Priority:** high

**R-ONE-051 | Optimal probes and substitutions**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 165–170 FOUR-135–140. Simple trimmed layered graphs, full-vertex probes. Fixed cost (2b+1) times disjoint interval packing. Adaptive leading price c+1 per lie from maximal path certificate c.  
**Artifacts:** GraphReview.md §§Probes, Lies, graphs/verify.py/log, graph_price.py, graph_control.py, bubble.py and listed matched files. No control_outcome returned.  
**Priority:** highest

**R-ONE-052 | Graph selections and bounded overhead**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 171–177 FOUR-141–147. Newton evaluation and box balancing yield adaptive cost between r(b+1)−1 and that plus H for r=c+1. Thinned fitted graphs have H=88,74.  
**Artifacts:** PriceReview.md §§Power sums, Balancing, graphs/inclusion.py/json, bubble.py/txt and witnesses, thin.py/txt and retained JSONs. No control_outcome returned.  
**Priority:** highest

**R-ONE-053 | Fractional price and refined overhead**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 178–180 FOUR-148–150. For finite distinct rows and repeatable unit-cost columns the leading substitution price R is a capped packing optimum. Review refinement bounds additive overhead by maximum excess reply mass summed over columns, recovering H for graphs.  
**Artifacts:** PriceReview.md §Arbitrary tables, graphs/pair_cost.py/json, pair_b0.json, pair_b1.json. Posted. No control_outcome returned.  
**Priority:** highest

**R-ONE-054 | Pulse alphabet and correction**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 181–184,189 FOUR-171–174,179. Half-gain alphabet {3,5,7} criterion, o(M) editing stability of the 5/4 spectral readout on RH. Corrected linear term cancels from derivative.  
**Artifacts:** GapReview.md §§Trace, Replay. graphs/gapword.py/json/txt and dependencies listed there. No control_outcome returned.  
**Priority:** highest

**R-ONE-055 | Linear word discrepancy and capture**  
**Status:** Unconditional  
**Summary & key equation(s):** REVIEW.tsv rows 185–188,190 FOUR-175–178,180. Review deduction gives O(ℓ+1) uniform error for monotone slopes in (1/7,1/3). On RH rational capture makes positive width on I necessary and sufficient for recurrence.  
**Artifacts:** GapReview.md §§Word counts, Sweep, Replay. graphs/sweep.py/json. Posted refinement. No control_outcome returned.  
**Priority:** highest

**R-ONE-056 | Truthful demand and limiting excess**  
**Status:** Unconditional  
**Summary & key equation(s):** Post-snapshot discovery from FOUR-135,136,138,140,142 (REVIEW.tsv rows 165–166,168,170,172). T(k) is worst truthful cost for distance k against all rivals. T adds over independent factors and A_b≥T(b+1)+b. For trimmed simple layered graphs with full-vertex probes, T(k)−kc is nonincreasing and stable by k equal to the number of interior layers. Its limit measures unavoidable probes outside maximum interval packings.  
**Artifacts:** TruthfulPrice.md §1, GraphReview.md §§Probes, Lies. No control_outcome returned.  
**Priority:** highest

**R-ONE-057 | Splitting the largest clean factor without losing its lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Post-snapshot, FOUR-142 row 172. The 380800 paths between layers 0 and 80 have T(k)=7k+2 through k=3 and 7k+1 thereafter. Fixing vertex 0 at layer 39 for the adversary and retaining the interval of forced opposite-state differences on each side reduces the lower calculation to 700 and 272 segments. The upper strategy also handles vertex 1.  
**Artifacts:** TruthfulPrice.md §§2–3, graphs/independent.py and independent.log, free.py and free.log, multi.py and multi_left.log, depth.py and depth.log. Input graphs/density_price.json. Posted results. No control_outcome returned.  
**Priority:** highest

**R-ONE-058 | Remaining factor demands**  
**Status:** Unconditional  
**Summary & key equation(s):** Post-snapshot, FOUR-137,142 rows 167,172. Second clean factor has T(k)=4k+1 through k=6 and 4k afterwards. Three edited factors each have a permanent excess of one. Other factors attain kc for k≥2.  
**Artifacts:** TruthfulPrice.md §2 and replay section. graphs/density_price.json, density20_price.json, profile.py/log, independent.py/log, free.py/log, multip.cpp, c80.in, multip.log, depth.py/log. No control_outcome returned.  
**Priority:** highest

**R-ONE-059 | Fault recovery with completed certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** Post-snapshot, FOUR-142,145,146 rows 172,175,176. Under (1) of TruthfulPrice.md and the terminal product hypothesis, full-vertex substitution cost attains T(k)+k−1. For b≥1, edited costs 20b+22 and clean costs 24b+26 through two, 24b+25 through five, 24b+24 thereafter. At b=0 use FOUR-137.  
**Artifacts:** TruthfulPrice.md §4, graphs/budget.py and budget.log, R-ONE-056–058. Shared via post. No control_outcome returned.  
**Priority:** highest

**R-ONE-060 | Discovery search controls and resource limits**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Post-snapshot local controls in the FOUR-142 search. Excluding all previously queried layers from the certificate support at a singleton falsely gives T(2)=3 on two rows. Allowing deferred repeats restores 2. Unsplit clean search exceeded the programmed node limit. A second Python cache for clean 80 was killed at k=5. Cut obligations and compact C++ search give the retained answers.  
**Artifacts:** graphs/truthful.log (superseded), fixed.log, multi_c80.log, multip.cpp/log, independent.py/log, TruthfulPrice.md replay notes. No control_outcome returned.  
**Priority:** medium

**R-ONE-061 | Explicit truthful strategy certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** Post-snapshot verification of the upper strategies of R-ONE-056–059, FOUR-142 row 172. Direct row distances check the cut construction at k=4, clean 80 at k=7 and the remaining nontrivial distance-two trees. All 380800 clean first-factor paths also have a nine-query identifier and at most seven further certificate probes. The initial row-order discrepancy is resolved in TruthfulPrice.md §5.  
**Artifacts:** graphs/uppercert.py, graphs/upper.json, graphs/uppercert.log, graphs/upperverify.py, graphs/upperverify.log and graphs/orderedverify.log. No control_outcome returned.  
**Priority:** high

**R-ONE-062 | Direct exclusion on 2940 possible paths**  
**Status:** Unconditional  
**Summary & key equation(s):** Post-snapshot check of FOUR-142 row 172, clean factor at 80. Explicit pair differences and all disjoint packings exclude cost 24 at multiplicity six, both with all 49 probes and after reducing to 40 by refinement. This independently checks the lower direction used in R-ONE-059.  
**Artifacts:** TruthfulPrice.md §5, graphs/direct_rows.py and direct_rows.txt, graphs/direct_lower.cpp and direct_lower.log, graphs/direct_refined.cpp and direct_refined.log. Both return possible 0. No control_outcome returned.  
**Priority:** high

**R-ONE-063 | Scope of the product rule**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Beyond FOUR-142, determine which products admit A_b=T(b+1)+b when no factor ordering meets (1). The current sufficient rule uses savings in later factors to pay for contradictions. It supplies no necessity direction.  
**Artifacts:** TruthfulPrice.md §4, graphs/budget.py and budget.log, R-ONE-059. No control_outcome returned.  
**Priority:** medium
