# DRX-000119 · How much information does an observation preserve?

## ONE

# ONE results · DRX-000119

All paths local except parent paths resolved in CONNECTIONS.md. No native control was declared. Duck 2.3.5 core 0.11.3, SAMcalc 3.4.0. Use bash run SCRIPT arguments for the Python evidence.

**ONE-001 | All superadditive prices**  
**Status:** Unconditional  
**Summary & key equation(s):** 118/ONE-98,101,107 and 118R/R-THREE-201. For p locally bounded vanishing near zero, h=Σ μ(d)p(x/d)/d. Its integral against every carry equals the superadditive defect of P=∫p. Inverse p=Σh(x/n)/n.  
**Artifacts:** REPORT.md ONE-001, outbox.jsonl.  
**Priority:** highest

**ONE-002 | Pulse certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** 118/ONE-108 and ONE-001. Entropy excess above .00114. Superseded by ONE-003.  
**Artifacts:** REPORT.md ONE-002, explore.py, first.py, pulse.json, pulse.submitted.json, pulse.full.json. ONE_PULSE360 COMPLETED CERTIFIED_LOG_EVALUATION, control_outcome absent. Pair −.00261300270965838.  
**Priority:** medium

**ONE-003 | Floor approximation of the tail**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-002, 118/ONE-107. Fit s q(s) by Σ a_j floor(s/j) with matched slope. Global inverse bound 1.16667, excess >.0022397. Superseded numerically by ONE-004.  
**Artifacts:** REPORT.md ONE-003, approx.py, certify.py, certificate.txt, pulse.full.json.  
**Priority:** high

**ONE-004 | Harmonic tail certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-003. Approximate q with Σ c_j H_floor(s/j), Σ c_j=0. Tail <.242175 and full bound .284108 give excess >.00411.  
**Artifacts:** REPORT.md ONE-004, grids/300_10_5.json, make_mu.py, mobius.npy, sharp.py, harmonic.py, price.py, price.txt, probe.py, optimize.py, sweep.py, sweep.log.  
**Priority:** highest

**ONE-005 | Exact positive price theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-001. Nonnegative integrable demands have minimum a.e. mixture cost equal to supremum of ∫R(1−h) over rational grids with h≤1 and superadditive primitive. Finite minima attained.  
**Artifacts:** DUAL.md §§1–3 reproduced in REPORT.md.  
**Priority:** highest

**ONE-006 | Computability**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-004–005 and 118/ONE-106. For the ramp, finite harmonic tests eventually decide every rational grid and rational atoms plus two dyadic tails give converging upper bounds. Pointwise infimum equals a.e. minimum.  
**Artifacts:** DUAL.md ONE-006 in REPORT.md.  
**Priority:** highest

**ONE-007 | Exact asymptotic product cost**  
**Status:** Unconditional  
**Summary & key equation(s):** 118/ONE-94,100,108, ONE-005–006. For fixed C≥1, X=N/n and n→∞ with X→∞, both sides ≥L→∞ and L²=o(X), the minimum normalized log cost of binomial products covering H with m≤CX tends to τ_C. Infimum over C equals τ.  
**Artifacts:** INTEGER.md reproduced in REPORT.md, outbox.jsonl.  
**Priority:** highest

**ONE-008 | Explicit positive mixtures**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-006–007. Equal random shifts of sides produce continuous affine pieces. Exact endpoint and tail tests give τ₁≤.6979779987 at N=300, superseding N=40,80,120,160,200,240.  
**Artifacts:** UPPER.md in REPORT.md, primal.py, primal.log, upper.py, upper300_6.json, upper.txt and corresponding listed JSON files.  
**Priority:** highest

**ONE-009 | Signed entropy separation**  
**Status:** Unconditional  
**Summary & key equation(s):** 118/ONE-106, ONE-008. Defects between zero and entropy suffice to bound negative cost. It exceeds .012036 by signed4500_450.json, improving signed2200_220.json and earlier tables.  
**Artifacts:** SIGNED.md ONE-009, signed.py, signed.log, signedcheck.py, signed.txt with all 44 lists and their numbers, outbox.jsonl.  
**Priority:** highest

**ONE-010 | Exact signed price theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-005,009. For finite absolute entropy representable demands, minimum negative entropy equals supremum of −∫hR on rational grids with defects in [0,E].  
**Artifacts:** SIGNED.md ONE-010 reproduced in REPORT.md.  
**Priority:** highest

**ONE-011 | Continuous maximum and finite-table convergence**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-010 and 118/ONE-106. Signed ramp cost maximizes −∫ m(u)[q(−log u)−q(−log(2u))]du/u over continuous solutions of the entropy defect inequalities. Finite mesh maxima with increasing cutoff converge.  
**Artifacts:** COCYCLE.md reproduced in REPORT.md.  
**Priority:** highest

**ONE-012 | Search and implementation diagnostics**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Uncertified LP objectives and harmonic fit experiments. Initial fit indexed j[0] incorrectly, corrected to j. Native preview truncation, menu path and default interpreter lacking scipy resolved by full receipt, supplied menu and engine virtual environment. LP mass row was heuristic, replaced for certification by aggregate tail test ONE-008.  
**Artifacts:** UPDATE_INDEX.md, pulse.truncated, pulse.return, run, approx.py, probe.py, sweep.log and grids/, primal.log, signed.log, deep.py and deep.log.  
**Priority:** medium

**ONE-013 | Open costs and transfers**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Exact numerical τ, dependence on fixed C, larger L growth, effective finite signed convergence rate, and direct 118/ONE-94 prime inequality remain open here.  
**Artifacts:** REPORT.md ONE-006–011, CONNECTIONS.md.  
**Priority:** high

**ONE-014 | Larger side cutoffs**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-007, 118/ONE-100. For L→∞, L=o(X) the fractional optimum tends to τ_C. Integer convergence holds if L log L=o(nX). Random central splitting covers all residual primes, derandomizable via conditional expectations. Supersedes the L² criterion in ONE-007.  
**Artifacts:** GAP.md ONE-014 and REPORT.md, outbox.jsonl.  
**Priority:** highest

**ONE-015 | Divergent integrality gap**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-014 and 118/ONE-94,100. Simultaneous approximation leaves a common no-carry interval. There exists a single sequence n=j, L=ceil(X_j/j), X_j large enough, with integer cost ≥j log 2 for every fixed C eventually while fractional cost tends to τ_C. Resolves the unrestricted side-growth question of ONE-013 in the negative.  
**Artifacts:** GAP.md ONE-015 and REPORT.md, outbox.jsonl.  
**Priority:** highest

**ONE-016 | Quantitative common interval**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-015, 118/ONE-106. Hyperbola summation gives quantitative prime error. With W=total log/L, W≫(log X)^(1/4) even uncapped. Superseded by ONE-017 and ONE-020.  
**Artifacts:** AVOID.md and REPORT.md.  
**Priority:** high

**ONE-017 | Perturbed simultaneous phases**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-016. Ignore huge tops during simultaneous approximation and exclude narrow phase slices instead. W log(2+W)≫√log X. Strengthened by ONE-020.  
**Artifacts:** PHASE.md and REPORT.md.  
**Priority:** high

**ONE-018 | Amplification construction**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-014. Initial binary chain squeezes surviving phase below 1/R. Random splits miss with probability ≤4/R. Gives I_C→τ_C for log X=o(nf log f).  
**Artifacts:** PHASE.md and REPORT.md.  
**Priority:** highest

**ONE-019 | Power interval implication**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-016–018. If every large Y has a prime in (Y,Y+Y^(1−β)] for fixed β>0, then I_C≍1+log X/(nf log f) for fixed C. Hypothesis supplied in ONE-020.  
**Artifacts:** PHASE.md and REPORT.md.  
**Priority:** high

**ONE-020 | Sharp orders and cap effect**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-019 with Guth and Maynard Corollary 1.3. Write Z=log X/n. Capped and unrestricted integer costs have orders 1+Z/(f log f), 1+Z/(f log(2+Z)) respectively. Ratio can diverge.  
**Artifacts:** ORDER.md, REPORT.md, outbox.jsonl.  
**Priority:** highest

**ONE-021 | Exact fixed-cap threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-005,007,018,020 and 118/ONE-100. I_C bounded between τ_C plus positive multiples of A=Z/(f log f), up to o(1). Thus convergence iff A→0.  
**Artifacts:** CRITICAL.md, REPORT.md, outbox.jsonl.  
**Priority:** highest

**ONE-022 | Odd harmonic pairing**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-004. Pair d,2d. Unpaired .373936 and paired .325732 at cutoff 300000 missed the finite bound. Cutoff 800000 gives tail <.277154 and full price excess ≥.0041341160.  
**Artifacts:** SECOND.md, REPORT.md, improved.py, improved.txt, odd.py, fastprice.py, grids/600_10_5.json.  
**Priority:** highest

**ONE-023 | Periodic endpoint reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-008. Exact tail from one reciprocal period and limiting mass. N=80 upper .7006061347. Original method N=360 gives .6978755502.  
**Artifacts:** SECOND.md, periodic.py, periodcheck.py, period80.json, period.txt, upper360_6.json, upper.txt.  
**Priority:** high

**ONE-024 | Sparse search for signed prices**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-009. Prefix closure and exact entropy ratios certify ≥.0126405018 at N=9000 K=1000.  
**Artifacts:** SECOND.md, deep.py, deep.log, deep9000_1000.json, fastprice.py.  
**Priority:** highest

**ONE-025 | Unrestricted transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-020–021, 118/ONE-100. If f=o(log X), escaping tops have negligible compact price. Fractional optimum tends to τ, integer increment has two-sided bounds by positive multiples of B=Z/(f log(2+Z)) up to o(1).  
**Artifacts:** UNCAP.md and REPORT.md.  
**Priority:** highest

**ONE-026 | Moving-cap law**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-020–021,025. For Z=log X/n, U=min(Cf,Z), J=Z/(f log(2+U)), the normalized cost has order 1+J for arbitrary moving caps. Additive comparison to τ_C under C=o(L) or f=o(log X), with continuity at every cap.  
**Artifacts:** MOVING_CAP.md reproduced in REPORT.md, outbox.jsonl.  
**Priority:** highest

**ONE-027 | First explicit constants**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-026. For liminf J>0 the limiting inferior and superior ratios of integer increment to J lie between (13/43)log 2 and 2 log 2. Superseded by ONE-028–029,032.  
**Artifacts:** CONSTANTS.md reproduced in REPORT.md.  
**Priority:** high

**ONE-028 | One fine coordinate**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-027. Partition top phase by 32 colors excluding a distance annulus. Lower coefficient doubles to (26/43)log 2. Improved in ONE-032.  
**Artifacts:** COLOR.md and REPORT.md, outbox.jsonl.  
**Priority:** highest

**ONE-029 | Reciprocal cells**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-027–028. Union over X^(1/2+o(1)) tests by grouping p>√X at reciprocal spacing 1/(MR), giving upper coefficient log 2.  
**Artifacts:** BASE.md and REPORT.md.  
**Priority:** highest

**ONE-030 | Exact all-base transition**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-028–029. For all integer bases b≥2 with first powers alone or with powers included, and liminf J>0, normalized cost is τ_C+(log 2+o(1))J.  
**Artifacts:** BASE.md and REPORT.md, outbox.jsonl.  
**Priority:** highest

**ONE-031 | Prime interval implication**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-030. If every sufficiently large Y has a prime within Y^ε to its right for each fixed ε>0, the same coefficient log 2 follows for primes. Exact prime coefficient open here.  
**Artifacts:** BASE.md and REPORT.md.  
**Priority:** high

**ONE-032 | Stronger unconditional prime interval input**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-028–029 and Baker–Harman–Pintz Theorem 1. Lower coefficient (38/59)log 2 via θ=.525. General bound 2(1−θ)/(2−θ) log 2 under a backward interval power θ.  
**Artifacts:** INTERVAL.md and REPORT.md with primary citation.  
**Priority:** highest

**ONE-033 | Upper prices via prime logarithms**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-008,023. Exact corrected upper .6976215802 at N=480 supersedes .6977333071 at N=420 and .6978755502 at N=360.  
**Artifacts:** NATIVE.md and REPORT.md. upper360_6.task.json, upper420_6.task.json, period480.task.json and corresponding submitted files. ONE_EXCESS_360.json, ONE_EXCESS_420.json, ONE_EXCESS_480.json all COMPLETED CERTIFIED_LOG_EVALUATION, control_outcome absent. price_task.py, period_task.py, price_receipts.py, price_receipts.txt, period480.txt.  
**Priority:** highest

**ONE-034 | Rounding deficiency**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Unrescaled rounded cover lists fail the endpoint test. At s=474, N=480 ratio 9999999883/10000000000. At s=415/8, N=420 ratio 79999993781/80000000000. Corrected by ONE-033. Local arithmetic control, no native control_outcome.  
**Artifacts:** NATIVE.md, upper.py, periodcheck.py, upper420_6.json, period480.json, upper.txt, period480.txt.  
**Priority:** high

**ONE-035 | Activation length**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-026,028–032. If the integer profile d_n/n converges uniformly to F continuous supported on [0,1] and the active low range starts at exp(−T), fixed C gives additive bounds 2(log 2)min(T,κ log X)/(nf log f) with κ=19/59 below and 1/2 above, up to relative and additive o(1). Exact when T≤(19/59)log X.  
**Artifacts:** ACTIVATION.md and REPORT.md, outbox.jsonl.  
**Priority:** highest

**ONE-036 | Rounding changes convergence**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-035. Floor and ceiling applied to n x(1−x) differ by ≤1 per prime, with identical fractional limits. Integer cost tends to that limit for floor but diverges for ceiling when f∼n∼log log X.  
**Artifacts:** ACTIVATION.md and REPORT.md, outbox.jsonl.  
**Priority:** highest

**ONE-037 | Arbitrary finite offsets**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-035. Profile (1+log(1/x))^(−1/β) tapered to zero gives any positive limiting excess 2 log 2/[d(β−1)] for β>1, X=ceil(exp(n^(β+1))), L=ceil(X log n/(d n^(β−1))).  
**Artifacts:** ACTIVATION.md and REPORT.md.  
**Priority:** high

**ONE-038 | Exact primorial interval cost**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-035. For 0<α≤19/59, f→∞, f log f=o(log X), fixed C, primes on [X^(1−α),X] need ∼α log X/log f factors, optimal log cost ∼2α(log 2)L log X/log f. Valid with bounded multiplicities growing as o(log X/(f log f)).  
**Artifacts:** PRIMORIAL.md and REPORT.md.  
**Priority:** highest

**ONE-039 | Near-minimal sides**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-038. For each fixed ε>0 the share of terms with either side above (1+ε)L and their share of cost vanish in asymptotically optimal lists.  
**Artifacts:** PRIMORIAL.md and REPORT.md.  
**Priority:** high

**ONE-040 | Explicit size-only construction**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-038. Amplify M/b by powers of two and shift by ceil(M/B^i), B=R/8. Covers the real band, with optimal prime asymptotics through α=19/59 and integer first-power optimality through α=1/2.  
**Artifacts:** LADDER.md and REPORT.md.  
**Priority:** highest

**ONE-041 | Irredundant 32-factor cover**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-040. B=2^r, X=B^(4r), M=X/B. A 2r-factor cover of all real bases from B^(3r) to X has a private integer witness for every factor, for r≥3.  
**Artifacts:** IDENTITY.md, bases.json, private_bases.py, bases.txt.  
**Priority:** highest

**ONE-042 | Private witness and deletion control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** ONE-041. Initial 1/(2B) offset caused a second hit at r=3 and task inputs were missing before admission. Offset 3/(4B) gives identity matrices r=3–16. 32 normalized row masses give log 32. Deleting D_16 gives mass 31/32.  
**Artifacts:** base_diagnostic.txt, bases.txt, bases.json, ONE_PRIVATE_ALL.task.json and ONE_PRIVATE_DROP.task.json with .task.submitted.json and named returns. ALL COMPLETED CERTIFIED_ENTROPY, control_outcome absent. DROP FAILED, control_outcome FAILED_AS_DECLARED, expected probability normalization error.  
**Priority:** high

**ONE-043 | All nonempty responses**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-041, 118/ONE-98 carry. Enlarge the band to (M/B^r,X]. Prescribed digits produce all nonzero 2r-bit responses, each on an interval, with ≫X/(B^(2r+2) log X) primes per response for large r by Guth and Maynard Corollary 1.3.  
**Artifacts:** CUBE.md, REPORT.md, cube.py.  
**Priority:** highest

**ONE-044 | Deterministic prime certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-043. Each odd candidate p has 2^e dividing p−1, 2^(2e)>p and 3^((p−1)/2)=−1 modulo p. Thus every prime divisor exceeds √p.  
**Artifacts:** cube.py, cube.log, cube8.log, cube4_6.tsv, cube5_6.tsv, cube6_6.tsv, cube7_6.tsv, cube8_4.tsv. Replay ONE-048.  
**Priority:** high

**ONE-045 | Fixed radix**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-043,032. All n≥3 with sides ≥X/16 by adaptive quaternary digits, all nonempty prime words for large n and H≥κn, κ>118/19. Initial reflection omitted complement and failed mask 1, corrected in box.  
**Artifacts:** COMPACT.md, radix4.py, radix8_initial.tsv, radix8_80.tsv, radix16_136.tsv, radix.log.  
**Priority:** high

**ONE-046 | Gray readout**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-043,045,032. X=2^H, sides ≥X/8, bases in (X/2^n,X]. Every base is covered. Near half phase response i is XOR of adjacent digits and parity. Full nonempty prime support for H≥κn, κ>99/19, n large.  
**Artifacts:** COMPACT.md and REPORT.md, gray.py, gray.log, gray8_80.tsv, gray16_128.tsv.  
**Priority:** highest

**ONE-047 | Logarithmic scale optimality**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-046. At most 2nX/Y jumps on (Y,X] for first powers, requiring log₂(X/Y)≥n−O(log n) to realize the nonempty cube.  
**Artifacts:** COMPACT.md and REPORT.md.  
**Priority:** high

**ONE-048 | Finite witness replay**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-044–046. Nine exact tables, 218871 rows, all 65535 nonempty 16-bit masks at three scales, including Gray primes in (2^112,2^128].  
**Artifacts:** TABLES.md, replay_tables.py, replay_tables.txt with all table filenames and hashes, cube.py, radix4.py, gray.py.  
**Priority:** highest

**ONE-049 | Finite typical information**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-046 and 118/ONE-100 interval bound. Uniform prime entropy converges to continuum entropy. After parity XOR, shifted deviations have probability O(i2^−i), continuum entropy suffix ≤(n²+5n+8)/2^(n−1).  
**Artifacts:** TABLES.md ONE-049 in REPORT.md.  
**Priority:** highest

**ONE-050 | Odd threshold correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Early incorrect parity law gave 188 masks versus 183 and estimates near 3.210 bits. Initial task input missing after assertion. Corrected with the distinct odd-branch threshold in ONE-049, replaced by ONE-051.  
**Artifacts:** superseded/gray_entropy.py, superseded/fine_entropy.py, superseded/entropy22.txt, superseded/entropy26.txt, superseded/entropy30_live.txt, independent.py, independent.txt.  
**Priority:** high

**ONE-051 | Entropy enclosure**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-049–050. 58,966,351 cells enclose the limiting entropy in [3.15342554,3.15344288] bits. Direct eight-bit partition matches 183 retained prefix masses.  
**Artifacts:** ENTROPY.md, gray_entropy.py, fine_entropy.py, entropy22.txt, entropy26.txt, entropy30.txt, independent.py, independent.txt, gray8.task.json, gray8.task.submitted.json, ONE_GRAY8.json COMPLETED CERTIFIED_ENTROPY control_outcome absent, 2.108677958528952 nats with tail symbol.  
**Priority:** highest

**ONE-052 | Final numerical prices**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-023–024,033–034. Positive upper .6975551267 after correcting s=443/3 deficiency at N=600. Signed lower .0130902522 at 16800/2100. Supersede all earlier upper and signed lower figures.  
**Artifacts:** ENTROPY.md, periodic600.log, period600.json, period600.txt, period600.task.json, period600.task.submitted.json, ONE_EXCESS_600.json COMPLETED CERTIFIED_LOG_EVALUATION control_outcome absent, price_receipts.txt. deep16800_2100.json, deep.txt, deep_more.txt and matching 31 candidate files.  
**Priority:** highest

**ONE-053 | Certificate replay**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-022,042,048,051–052. All eight native payloads matched. Nine tables, 218871 prime rows, private matrix, 20 million Möbius values and leading numerical certificates replayed. Tuple versus JSON array mismatch corrected by canonical JSON comparison.  
**Artifacts:** recheck.sh, custody.py, recheck.txt, superseded/recheck_tuple.txt, REPORT.md ONE-053.  
**Priority:** high

**ONE-054 | Direct partition cross-check**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-050–051. Matched all 3015 masks at n=12 and 426954 masks at n=22 with exact raw floors. At n=22 total probability discrepancy <2.796·10^−24 across 2636951 cells.  
**Artifacts:** independent.py, independent12.txt, independent22.txt, partition_check.py, partition22.txt, REPORT.md ONE-054.  
**Priority:** high


## TWO

**TWO-001 | Wrapped derivative**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-007. F' strictly log concave in log V by theta product. Unique peak b in (1/5,1/4).  
**Artifacts:** REPORT.md §2  
**Priority:** high

**TWO-002 | Single crossing**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-008. For each nonflat design (J−F)/(sF') strictly decreases through zero.  
**Artifacts:** REPORT.md §3  
**Priority:** high

**TWO-003 | Discontinuous transition**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-008–009. B=max crossing lies strictly between b and c. Coexistence at B, separated profiles below, flat alone above. Fourth derivative positive at b.  
**Artifacts:** REPORT.md §§1–4  
**Priority:** highest

**TWO-004 | Finite support**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-008. Positive r forces finite nonflat maximizing support by analytic first variation. Flat iff Haar. At r=0 second moment suffices.  
**Artifacts:** REPORT.md §5  
**Priority:** high

**TWO-005 | Uniform support bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-008–009. Bounded nonflat maximizing support across positive r and all scales, ≤2 for sufficiently small positive r, one for s≤b/2.  
**Artifacts:** REPORT.md §6  
**Priority:** highest

**TWO-006 | Tail estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-003. TWO_LOG_BOUND and TWO_LOG_EVAL4 COMPLETED, 6 log 10 <16.  
**Artifacts:** REPORT.md §7 log.json log.return.json eval4.json eval4.return.json  
**Priority:** medium

**TWO-007 | Binding corrections**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Clock observation. TWO_LOG_EVAL, TWO_LOG_EVAL2, TWO_LOG_EVAL3 REJECTED on incorrect result paths. Replaced by TWO-006. No control_outcome.  
**Artifacts:** REPORT.md §7 eval.json eval2.json eval3.json  
**Priority:** medium

**TWO-008 | Sharp cardinality**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Clock observation. TWO-005. Is two sufficient for nonflat maxima across all positive r? Resolved by TWO-022,027.  
**Artifacts:** REPORT.md §§1,6  
**Priority:** medium

**TWO-009 | Variance floor**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-008. K axes, r>0. Var X ≥ v_K and best loss ~ −s²F''(s)v_K/2 at fixed s>B. Strengthened by TWO-010–011.  
**Artifacts:** REPORT.md §8  
**Priority:** medium

**TWO-010 | Conditional convex order**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-009. For any ≤K array the conditional mean of its profile given the Blaschke product has the regular K law.  
**Artifacts:** REPORT.md §9  
**Priority:** highest

**TWO-011 | Unique regular instrument**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-010. Strict convex equality requires regular axes and weights. At fixed s>B regular uniquely wins eventually, also if s min X_regular ≥ c.  
**Artifacts:** REPORT.md §9  
**Priority:** highest

**TWO-012 | Final switch delay**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-011 and TWO-003. Fixed r>0, large K, B_K−B ~ −B²F''(B)v_K/(2λ). Bounded competing support near B.  
**Artifacts:** REPORT.md §10  
**Priority:** highest

**TWO-013 | Terminal Gaussian**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-007. Packet scores with pathwise bound V_N admit one final Gaussian top-up even for random information.  
**Artifacts:** REPORT.md §11a–b  
**Priority:** medium

**TWO-014 | Feedback envelope**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-013. For K≥2, arbitrary mixtures dominated in phase distribution by K regular sensitive directions.  
**Artifacts:** REPORT.md §11c  
**Priority:** medium

**TWO-015 | Exact feedback law**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-007–008 × TWO-013–014. D_K integral, one pilot message attains interactive value, gap T(1−h)F'(T)π²/(12K²)+O_T(K^-4).  
**Artifacts:** REPORT.md §11,11d  
**Priority:** highest

**TWO-016 | Sparse schedule gain**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-026–027. TV≤K times fixed TV, asymptotic equality for K=o(min(√I,1/t)). Extended by TWO-019.  
**Artifacts:** REPORT.md §12a  
**Priority:** medium

**TWO-017 | Moderate crossover**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-027. t√I→0 gives D∼4exp(−I)G/π by one pilot. Extended by TWO-019.  
**Artifacts:** REPORT.md §12b–d  
**Priority:** medium

**TWO-018 | Compensated upper bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-026–028. Variance deficit equals modulus cost to relative O(b), giving crossover upper bound throughout moderate regime.  
**Artifacts:** REPORT.md §§12c–d,13a  
**Priority:** medium

**TWO-019 | Balanced tree**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-016–018. Same crossover if t²(1+log min(K,√I))³→0 by balanced tree and full phase reconstruction.  
**Artifacts:** REPORT.md §13b–c  
**Priority:** highest

**TWO-020 | Long learning regime**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-028 × TWO-019. Determine sharp growing-list gain outside §13 hypothesis when learning costs accumulate.  
**Artifacts:** REPORT.md §13c  
**Priority:** medium

**TWO-021 | First harmonic screen**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-009. Preliminary endpoint differences −0.000423 and 0.000237 replaced by TWO-022.  
**Artifacts:** REPORT.md §14d  
**Priority:** medium

**TWO-022 | Weak switch enclosure**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-021. Full series bisection B(0) in (0.32522396608713519,0.32522396608713568).  
**Artifacts:** REPORT.md §14a,d weak.py weak.log replay.sh  
**Priority:** highest

**TWO-023 | Weak imbalance exclusion**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-009 × TWO-022. Bessel derivative has upward zeros at crossing. Only d=0,1 can win.  
**Artifacts:** REPORT.md §14b–c  
**Priority:** highest

**TWO-024 | Positive signal screens**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Clock observation. TWO-008. NumPy truncation to j=1,3 for exploratory margins. First unused X definition superseded by second, checks replaced by TWO-025.  
**Artifacts:** REPORT.md §15e explore.py explore.log check_low.py  
**Priority:** medium

**TWO-025 | Endpoint enclosures**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-024. SAMcalc grid and derivative allowances cover all p≤.046. Pure-flat difference changes sign between u=1.50 and 1.54.  
**Artifacts:** REPORT.md §15b,e replay.sh all_axes.py all_axes.log  
**Priority:** medium

**TWO-026 | Speed and distribution**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-008 × TWO-002. Concave angular speed implies a single CDF crossing for every nonsingle vs pure.  
**Artifacts:** REPORT.md §15a  
**Priority:** highest

**TWO-027 | Exact fixed optimizer**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-025–026. All r, only pure below B and flat above B with precisely both at equality. Resolves TWO-008, strengthens TWO-005.  
**Artifacts:** REPORT.md §15c–d  
**Priority:** highest

**TWO-028 | Every finite cap**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-009–012 × TWO-027. r>0 and K≥2: only pure or regular K, B_K strictly decreasing to B. Supersedes eventual restrictions.  
**Artifacts:** REPORT.md §16 all_axes.py all_axes.log  
**Priority:** highest

**TWO-029 | Pure transform**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-022 × TWO-027. E exp(−v/P)=exp(−v(1−w)) erfc(w√(v/(1+w))).  
**Artifacts:** REPORT.md §16  
**Priority:** medium

**TWO-030 | Signal monotonicity**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-028–029. On switch rectangle −.025<D_w<−.003 and .041<D_u<.091. Normalized B_K strictly increases, physical τ_K decreases in r.  
**Artifacts:** REPORT.md §17a switches.py derivative.log run_switch.sh  
**Priority:** highest

**TWO-031 | Switch table**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-030. 25 interval rows. At r=1 τ∞≈3.83498200964 vs τ₂≈3.83789352658. Refines TWO-022 at r=0.  
**Artifacts:** REPORT.md §17b switches.py switches.log run_switch.sh  
**Priority:** highest

**TWO-032 | Defective seven-reading searches**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. 116S/S-THREE-046–047. 85 rotation search ended at 25, partial 86 at one hole, mixed opening inversion at 39. Superseded for seven readings by TWO-036.  
**Artifacts:** REPORT.md C10 start.cpp start.log partial.cpp p86.log mixedinv.cpp m193.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-033 | Frozen coloring core**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. 116S/S-THREE-047. Blocking alternatives stabilized at 1793 representatives after removing one conflict endpoint, staged core left one. Motivated TWO-034.  
**Artifacts:** REPORT.md C10 ice.cpp ice.log inspect.cpp inspect.err staged.cpp stage86.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-034 | Signed walk square**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. 116S/S-ONE-004 × S-THREE-033. Nonoverflow C=(3−i)c separates two walks of count M_l. For l=6 found 258 max-size cliques by schedules including 170 forming 85×85.  
**Artifacts:** REPORT.md C1–2 cliques.py lattice.py hidden.py (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-035 | Binary rank coloring**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-034. Latin sum modulo M_l separates even arbitrary schedule switches on the regular square by non-touching strand differences.  
**Artifacts:** REPORT.md C3 rank.py (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-036 | Seven readings solved**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. 116S/S-THREE-046 × TWO-035. B(7)=255. 44,130 updates, zero collisions over 128 schedules.  
**Artifacts:** REPORT.md C4 lat85 code255 lat85.log cert.cpp cert.log (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-037 | Overflow correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. TWO-035. Unadjusted sum fails at two positions. Product suggestion superseded by TWO-038 for inversion symmetry.  
**Artifacts:** REPORT.md C5 auto.py outbox.jsonl (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-038 | Terminal overflow formula**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-035. Every l≥2, allow unrestricted last prefix step on both strands by virtual pair (H,0) or (0,e).  
**Artifacts:** REPORT.md C5 ext2.cpp (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-039 | Stale path correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. TWO-038. Initial path return omitted later digits. Assertion detected, corrected in ext2.cpp and verified by TWO-040.  
**Artifacts:** REPORT.md C6 ext2bug.cpp test6bug.log test6bug.initial (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-040 | Seven recheck, eight solved**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-038. B(8)=513 after 747 updates. B(7) alternate after 190. Independent zero collisions across 976424166 and 50511420 edges.  
**Artifacts:** REPORT.md C6 test6.log test6.check fix171.log fix171.check direct.cpp (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-041 | Nine readings solved**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-038. B(9)=1023, all 18846842184 conflicting prefix pairs checked.  
**Artifacts:** REPORT.md C7 fix341.log fix341.check fix341 direct.cpp (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-042 | Local continuation failures**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. TWO-038. State-only continuation restrictions hit empty candidate sets. Global extension remains possible via TWO-043.  
**Artifacts:** REPORT.md C10 exact.py flag.py full.py domains.py suffix.py (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-043 | Circular offset lifting**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-038. For every regular opening, two arbitrary subsequent prefix positions handled by 729 type offsets, gap indices 2,3,4. 6750 edges checked at four base scales.  
**Artifacts:** REPORT.md C8 verifylift.py verifylift.log i2_1 i2_2 i2_4 i2_8 i2_4.lift i2_8.lift (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-044 | Alternative slope and suffix trials**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. TWO-043. First circular orientation failed at tested base scales. Exact integer starts replaced it. Longer template searches only partly succeeded.  
**Artifacts:** REPORT.md C10 round.py nest.py c2.log nest3_*.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-045 | Relaxed opening failures**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. 116S/S-ONE-035. Six-prefix 43-label searches left 122 and 62 orbits. Second feeds TWO-046. No six-prefix impossibility inferred.  
**Artifacts:** REPORT.md C9–10 r43.log rr43.log rs43.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-046 | Repair after extension**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. 116S/S-ONE-004,035 × TWO-045. 86 relaxed labels at length 7 give all n≥8 bound 258·2^(n−7), asymptotic upper ratio 129/128.  
**Artifacts:** REPORT.md C9 gr86 gr86.log gr86.check bitcheck.py bitcheck.log (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-047 | Sparse certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-046. 124 base defects lead to 959 child defects repaired with 1421 changed labels, 440278 verifier comparisons after base check.  
**Artifacts:** REPORT.md C9 rs43.count rs43.edges sp86 sp86.log sp86.check sparse.cpp sverify.cpp (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-048 | General blind optimum**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Carry observation. TWO-041,046. Is B(n)=2^(n+1)+(−1)^n always? Full unrestricted result here through nine.  
**Artifacts:** REPORT.md C1–9 (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-049 | Gap necessity**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-043. Every forbidden offset difference is realized by complementary walked strands with a shared exposed coordinate. Exact criterion in the rank-offset family.  
**Artifacts:** REPORT.md C8,C11 (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-050 | Eventual parity decision**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-049. Simple cycle intercepts after tripling bounded by 2V for V=9^(d+1). At L>2V feasibility depends only on parity and implies a slope lift.  
**Artifacts:** REPORT.md C11 (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-051 | Three-step arbitrary suffix**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-049. Each t≥1 and d=3, alphabet 3M_l exact on the restricted source. 133392 type edges checked per base, lifts at 4 and 8.  
**Artifacts:** REPORT.md C11 verify3.py verify3.log i3_1 csi3_2 csi3_4 csi3_8 csi3_4.lift csi3_8.lift (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-052 | Other offsets and four-step trials**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Carry observation. TWO-044,051. Additional d=3 zeros, unsuccessful slope at 2. d=4 search zeros at 1,2 and best 61,236 at 4,8. Relaxed circular trial residual 20.  
**Artifacts:** REPORT.md C10–12 csnest3_2.log csnest3_4.log csc3.log make3.py nest4.py n4_*.log near28.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-053 | Compact sparse variants**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-047. 1453 and 1474 changes, 459400 and 465022 checks. Replay of all main certificates.  
**Artifacts:** REPORT.md C12 rapid.cpp compact.cpp rp86.check cp86.check certificates.sh replay.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-054 | Schedule-blind encoder and decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-036,040,041,046. SAMcalc 3.4.0 all 189 rows, seeded examples lengths 7–10,19,40 and alternating zeros.  
**Artifacts:** REPORT.md C12 codec.py codec1.log codec.log (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-055 | Defective eight-step seed**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. TWO-045–047. 171-color initial seed 36558 bad pairs, stopped search at 14254 orbits. Repair on full graph leaves 10543 with 93951 changes.  
**Artifacts:** REPORT.md C13 r8.cpp r171.log r171.initial record.cpp base8.count repair8.cpp p8.log update.cpp b8.count (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-056 | Longer sparse attempts**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. TWO-055. 342 labels best 10812 last 10814. Spare 343 leaves 1227 verified collisions, checked 260570568 comparisons.  
**Artifacts:** REPORT.md C13 cp342.log s343.log defects.cpp s343.check s343.edges (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-057 | One-label repair obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-056. 2454 endpoints, inconsistent variables 2126 full and 1886 relaxed. Earlier partial read failed size assertion. One fresh label alone impossible with all unmoved labels frozen.  
**Artifacts:** REPORT.md C13 cover.py full.log rel.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-058 | Exception code**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-055. 10494 exceptional prefixes colored with 21 extra labels. Under uniform trit pairs opening entropy below log(171.5) nats. TWO_ESCAPE_COST and TWO_ESCAPE_EVAL both COMPLETED, absent control_outcome.  
**Artifacts:** REPORT.md C13 escape.py esc escape.log and peer root ent.json ent.return.json enteval.json enteval.return.json (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-059 | Bit bias and entropy exploration**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Carry observation. 116S/S-ONE-004,006. Two-step one counts 38–40. Approximate fixed and adaptive estimates, mask 7 deficit 0.00075818 nats. Bounds superseded by TWO-061.  
**Artifacts:** REPORT.md C14 bias.py bias.log orient.py orient.log adapt.py adapt.log stream.cpp stream.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-060 | Child weight correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. TWO-059. Assertion caught missing factor nine from transition multiplicity. Corrected in TWO-061.  
**Artifacts:** REPORT.md C14 streambug.cpp streambug.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-061 | Adaptive strict entropy gain**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. 116S/S-ONE-004,006 × TWO-059. For independent uniform inputs greedy six-step reset entropy limsup ≤log2−.000750 nats vs liminf ≥log2−.000740 for all 8192 fixed neighbor tables.  
**Artifacts:** REPORT.md C14 components.py comp streamcert.cpp streamcert.log (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-062 | Optimal adaptive stream rate**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Carry observation. TWO-061. Best asymptotic entropy over past-dependent choices of neighbor bit tables unknown.  
**Artifacts:** REPORT.md C14 (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-063 | Information-priced pilot**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-007–009,026–028 × TWO-015. Limiting model, phase uniform, I≤R nats. D=inf_{β>0}(log max_ν Z_ν+R)/β by rotating tilted posteriors.  
**Artifacts:** REPORT.md I1–2  
**Priority:** highest

**TWO-064 | Pure templates**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-027,063. Pure maximizes Z at s≤B for every β and at sufficiently large β for each s>0.  
**Artifacts:** REPORT.md I2  
**Priority:** medium

**TWO-065 | High rate**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-064. F(T)−D ∼ πα exp(−2R)/(2e). Hard list ratio πe/6 at K=exp R.  
**Artifacts:** REPORT.md I3,§11  
**Priority:** highest

**TWO-066 | High precision**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-063. Limiting negative log loss divided by s is π² Q(R)/8, Q best upper quantile of mass exp(−R).  
**Artifacts:** REPORT.md I4  
**Priority:** highest

**TWO-067 | One bit threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-066. For R≥log2 use pure quantile (a²/μ)q(sin²(π exp(−R)/2)). At r=0 below that Q=1.  
**Artifacts:** REPORT.md I5,§11c  
**Priority:** highest

**TWO-068 | Essential singularity**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-066. Each fixed r>0, Q>1 at any R>0. R log(Q−1)→log p using a regular polygon bound and positive density from a sine vector.  
**Artifacts:** REPORT.md I5,§5  
**Priority:** highest

**TWO-069 | Strict mixed gain**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-067,068. For r>0, 0<R<log2, Q strictly exceeds both pure and flat. Orthogonal admixture raises pure boundary. Extends small R argument.  
**Artifacts:** REPORT.md I5–6  
**Priority:** highest

**TWO-070 | Every optimizer finite**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-068. r>0 and 0<R<∞. Separation on finite threshold set forces finite axis support.  
**Artifacts:** REPORT.md I7  
**Priority:** highest

**TWO-071 | Diverging support**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-010,070. Multiply Blaschke product by z to give constant conditional mean. K≥sqrt(1−r²a²)/(exp R−1), superseding partial fiber bound.  
**Artifacts:** REPORT.md I7,§§8–9 outbox.jsonl  
**Priority:** highest

**TWO-072 | Small-rate construction**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-068. Unitary moment matching through n−1 yields ≤(1+o(1))/R atoms attaining logarithmic gain equivalent.  
**Artifacts:** REPORT.md I7  
**Priority:** highest

**TWO-073 | Exact cardinality**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Clock observation. TWO-071,072. Least number of axes attaining Q below one bit at r>0 remains open.  
**Artifacts:** REPORT.md I7  
**Priority:** medium

**TWO-074 | Unreachable enlargement**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Carry observation. 116S/S-ONE-004 × TWO-061. Original bits give 31 closed pairs if reachability ignored. All three extras unreachable. Pairwise feasibility tested separately. Superseded by TWO-075.  
**Artifacts:** REPORT.md C10,C15 allowed.py allowed.log bip.py bip.log pat.log larger.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-075 | Enlarged carry invariant**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-074. Of 4096 masks up to complement, 3600,480,16 admit reachable closed sets of 28,30,32. Mask 9 uses original tag. Excuses 3,701,228,2 defects respectively in rs43, r171.initial, b8, s343.  
**Artifacts:** REPORT.md C15 components.py comp larger.py larger.log (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-076 | Speed normalization correction**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-026. The angular speed has denominator √(1−h) instead of 1−h by inverting q. Concavity and crossing unchanged.  
**Artifacts:** REPORT.md §15a  
**Priority:** medium

**TWO-077 | Raw return correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Replay. TWO-006,058. Human-readable views include trailing text, triggering JSON extra-data failure. Replaced with the full archived JSON. Four COMPLETED, control_outcome absent.  
**Artifacts:** REPORT.md Reproduction ent.show.txt enteval.show.txt audit.py audit.log  
**Priority:** medium

**TWO-078 | Reproduction check**  
**Status:** Unconditional  
**Summary & key equation(s):** Replay. TWO-022,025,031,053,054,055–058,061,075. Eight clock and carry logs and ten late comparisons matched. Removed unused cp342 branch without changing codec examples.  
**Artifacts:** REPORT.md Reproduction closecheck.sh closecheck.log carry/verify_late.sh carry/verify_late.log carry/codec_trial.py carry/codec_clean.log  
**Priority:** medium



## THREE

# DRX-000119 · THREE

Read first 034–036 (rank threshold), 028–031 (arbitrary ranks), 013–015 (spokes and cactus). P and R are the peer roots in CONNECTIONS.md. Throughout, b is the substitution budget, D=b+1, t=floor(b/2), δ=b mod 2, q=t+1. For the spoke results L_i≥2 are path lengths, S=sum, M=max, m=min, e=S−2M, K=S+bM+t e_+, F=qS+δM and J=S+bM+(b−r+2)_+m. Reported leading costs have explicit additive errors in the cited sources. Checks and controls below are separate from analytic implications. No declared native controls were run, so no control_outcome field was returned.

**THREE-001 | Odd budget witness**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-38 and 117R/R-TWO-108. For r≥4 equal spokes the leading cost with or without shortcuts is F. An aligned reread keeps its earlier outlier as evidence; two conflicts then consume three charges.  
**Artifacts:** SPOKES.md §001, outbox.jsonl L1–2; extended by 013.  
**Priority:** high

**THREE-002 | First unequal bound**  
**Status:** Unconditional  
**Summary & key equation(s):** 001, r≥4 and S≥2M+m+n for second shortest n give upper F plus rim and conflict overhead, matching even lower.  
**Artifacts:** SPOKES.md §002, outbox.jsonl L3; improved by 004.  
**Priority:** medium

**THREE-003 | Two rejected extensions**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 002. Other paths could be unfinished at the longest path's last query. Three-pair payment at lengths 2,4,4,6 costs 24 against 22. Corrected by 004.  
**Artifacts:** SPOKES.md §003. Mathematical counterchecks only.  
**Priority:** medium

**THREE-004 | Switch with one actual error**  
**Status:** Unconditional  
**Summary & key equation(s):** 117R/R-TWO-029, 002–003. For r≥4 and S≥2(M+m), leading price F. Continue with truth after one switch so all other paths still require qL−1. Pair disagreeing shortest copies against each other.  
**Artifacts:** SPOKES.md §004, outbox.jsonl L4–5.  
**Priority:** high

**THREE-005 | Two families of corrections**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-28 and 117R/R-TWO-106. Without shortcuts depth ≥J−(r−2)−D. The single-life estimate after extinction is replaced by at most D unused lives for a sole survivor.  
**Artifacts:** SPOKES.md §005, LAW.md §Lower bounds, ALL_RANKS.md §Lower price.  
**Priority:** high

**THREE-006 | Redundant paths**  
**Status:** Unconditional  
**Summary & key equation(s):** 001,005. r≥max(4,b+2) gives leading K for arbitrary lengths. A single outlier forces the majority.  
**Artifacts:** SPOKES.md §006, outbox.jsonl L6; generalized by 019.  
**Priority:** medium

**THREE-007 | One long path**  
**Status:** Unconditional  
**Summary & key equation(s):** 005, S≤2M, r≥3. Short-path certification gives leading J, a shortcut gives S+bM.  
**Artifacts:** SPOKES.md §007, outbox.jsonl L7.  
**Priority:** high

**THREE-008 | Transcript enumeration**  
**Status:** Unconditional  
**Summary & key equation(s):** 001,004,006. SAMcalc 3.4.0 infer isolated translated target zero in 961,2375,149,4754 reachable binary histories. Worst costs 20,27,22,35 against 21,28,22,36.  
**Artifacts:** replay.py, replay.log, example_2222_3.json, example_2333_3.json, example_2224_2.json, example_2345_3.json, SPOKES.md §008.  
**Priority:** high

**THREE-009 | Prepaid copies**  
**Status:** Unconditional  
**Summary & key equation(s):** 007 extends to S≤2M+m, r≥4 by paying ke+(c−k)_+m≤max(te,cm), c=(b−r+2)_+. Also for r≥5, b≤2r−4 in m<e<2m since c≤t and two shorts cost ≤M. The r=4 extension uses 013.  
**Artifacts:** SPOKES.md §009, outbox.jsonl L8,11.  
**Priority:** high

**THREE-010 | Interrupted known-product session**  
**Status:** Unconditional  
**Summary & key equation(s):** 004–005. With n_i correct-product identical copies, d total faults and k_i=(1+floor(d/2)−n_i)_+, price G=max(sum k_i L_i+(d mod 2) max incomplete length, max incomplete i of (d+1−2n_i)L_i+other blank lengths). Error below r+d+1, above d by 014.  
**Artifacts:** PRELOAD.md, LINEAR.md, outbox.jsonl L9.  
**Priority:** highest

**THREE-011 | All three-spoke lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-38 with 117R/R-TWO-029; 009. r=3 gives J before, K after. Last error by outlier.  
**Artifacts:** SPOKES.md §011, outbox.jsonl L10.  
**Priority:** high

**THREE-012 | Scalable finite policy**  
**Status:** Unconditional  
**Summary & key equation(s):** 010. Unknown-label policy verified 72 budget/profile cases at max(F,J); scaling lengths preserves comparisons. Lengths (2,3,4,6)s and b=7 give 67s before and 66s after a shortcut to bounded error.  
**Artifacts:** polar.py, polar.log, SPOKES.md §012. Earlier attempts 017, successor 013.  
**Priority:** high

**THREE-013 | Arbitrary spokes and budgets**  
**Status:** Unconditional  
**Summary & key equation(s):** 001–012. No shortcut W=max(K,J); any shortcut W=K. Two remaining labels are handled by U≤C+r and C>T implies U≥C+r−1. Depth between W−(r+b+1) and W+(r−1)(2b+1)+3b+1 by 014.  
**Artifacts:** LAW.md, LINEAR.md, REPORT.md §§013–014, outbox.jsonl L12–14.  
**Priority:** highest

**THREE-014 | Linear conflict payment**  
**Status:** Unconditional  
**Summary & key equation(s):** 010,013. Two conflict slots per physical copy replace repeated majority checks and reduce overhead from quadratic to linear, G+d for known offset.  
**Artifacts:** LINEAR.md, outbox.jsonl L15.  
**Priority:** high

**THREE-015 | Five substitutions on all cacti**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-26,27; 117R/R-TWO-123–128. D=6 exact N+5+max_{1≤x≤5 max(a)}[x−1+sum F(a,x)], F counts expanded priorities 5a, 4a down to 3a, 2a down to a per length a+1. Third slow wave leaves at most three lives.  
**Artifacts:** cactus/SIX.md, REPORT.md §015, outbox.jsonl L16–17, checks 016,039.  
**Priority:** highest

**THREE-016 | Native binary minima**  
**Status:** Unconditional  
**Summary & key equation(s):** 015. SAMcalc 3.4.0 strategy, serialized load and verify give depths 11,17,17,23,20,24,24,27. (4,3) reached 150000 and 900000 limits before success at cap 4000000.  
**Artifacts:** cactus/native.py, cactus/native.log, cactus/larger.py, cactus/larger.log, cactus/large4m.py, cactus/large4m.log, cactus/minimax{2,22,3,4,32,33,42,43}.json, cactus/check_saved.py and cactus/check_saved.log (eight hashes and initial depths matched).  
**Priority:** high

**THREE-017 | Priority and state-model diagnostics**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 010–012. Early reset accounting succeeded on 4/56 before conditional debits gave 56/56. Cheapest, balanced and hybrid priority tests gave 17,39,45 successes of 45. A fresh-label class mistaken for a single label produced 72 vacuous one-state returns. Corrected cheapest gave 59/72; two-path restriction 64/72; full polar 72/72. False is failure of a policy search. Superseded by 012–013.  
**Artifacts:** Each named pair of .py and .log files at peer root: game0, game, greedy, balanced, hybrid, state, poles, polar; vacuous.log corresponds to state.py before adding the fresh-class condition to the live stop.  
**Priority:** medium

**THREE-018 | Native discovery and adapter failures**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Duck 2.3.5 core 0.11.3. THREE_RETAINED_CACTUS FAILED, undeclared payload field; superseding THREE_RETAINED_CATALOG_JOB FAILED, operation outside candidate adapter. No control_outcome. Installed digest matched directly, 1840 objects. Used SAMcalc for table operations.  
**Artifacts:** native_evidence/discover.json, discover.submitted.json, discover.return.json, job.json, retry.json, retry.submitted.json, retry.return.json and catalog.log all in native_evidence/; UPDATE_INDEX.md.  
**Priority:** medium

**THREE-019 | Path-product codes**  
**Status:** Unconditional  
**Summary & key equation(s):** 006,010. With arbitrary finite product code of distance ≥b+2 on r paths, K−(r+b+1)≤depth≤K+b.  
**Artifacts:** CORE.md §019, outbox.jsonl L18.  
**Priority:** high

**THREE-020 | Alternative-route test**  
**Status:** Unconditional  
**Summary & key equation(s):** 019. Same bounds all budgets if a 3-edge-connected core has two disjoint detours costing ≤S−2L_i for each edge i.  
**Artifacts:** CORE.md §020, outbox.jsonl L19.  
**Priority:** high

**THREE-021 | Uniform subdivisions**  
**Status:** Unconditional  
**Summary & key equation(s):** 020. Uniform simple 3-edge-connected cores satisfy the detour condition. A shortest pair exhausting the remainder forces identical orders and parallel consecutive edges.  
**Artifacts:** CORE.md §021, outbox.jsonl L19.  
**Priority:** high

**THREE-022 | Doubled line exception**  
**Status:** Unconditional  
**Summary & key equation(s):** 005,021. n doubled links and a single closing edge, all lengths s. Leading depth max(K,D(n+1)s), by parity-sensitive cancellation and disjoint correction families.  
**Artifacts:** CORE.md §022, outbox.jsonl L20.  
**Priority:** high

**THREE-023 | Separated cut classes**  
**Status:** Unconditional  
**Summary & key equation(s):** 021–022. Contracting all but one representative per series class preserves lifted cycle tests even for separated edges and ordered products. Equal class size s gives the same alternatives.  
**Artifacts:** SERIES.md §Geometry and §§Lower bounds, Upper bound, outbox.jsonl L21.  
**Priority:** high

**THREE-024 | Bridges read last**  
**Status:** Unconditional  
**Summary & key equation(s):** 023. Add h bridges. Q=qS+Dh+δ(s−h)_+. A doubled core also competes with D(r+1)s/2+h; one class with Ds+h. Only bridges cost Dh+b for h>0.  
**Artifacts:** SERIES.md §Paying for the bridges, outbox.jsonl L22.  
**Priority:** high

**THREE-025 | Transmitting class constraints by rank**  
**Status:** Unconditional  
**Summary & key equation(s):** 119/FOUR-025–033, 023. For every finite full-word table with alphabet-power projection sizes the admissible tuples of a class conditional on its exterior coincide with those conditional on any lifted circuit through it. Cocircuits lift to every choice of representatives.  
**Artifacts:** MATROID.md §025, FRONT.md, outbox.jsonl L23–27.  
**Priority:** highest

**THREE-026 | Binary rank, arbitrary alphabet**  
**Status:** Unconditional  
**Summary & key equation(s):** 024–025. In a binary simplified dual, triples through a covered point partition the rest into pairs. The exceptional price of 024 holds in that case, ordinary Q otherwise, with error above 2b. Includes the seven-point dual example and noncovered cographic case.  
**Artifacts:** MATROID.md §026, CONNECTIONS.md cographic note, outbox.jsonl L25–26.  
**Priority:** high

**THREE-027 | Nonlinear spokes and cacti**  
**Status:** Unconditional  
**Summary & key equation(s):** 119/FOUR-025, 013,015,025. Path compatibility partitions into common labels by conditional product counts. Independent circuit blocks have quasigroup completions. Transfers unequal-spoke and D=6 cactus laws to all tables of those graphic ranks.  
**Artifacts:** MATROID.md §027, AFTER.md, outbox.jsonl L23–24.  
**Priority:** high

**THREE-028 | Arbitrary uniform rank law**  
**Status:** Unconditional  
**Summary & key equation(s):** 025–027. For s≥2 use 024's Q. With a covered point and m minimum number of dual lines through one covering the rest, take W=max(Q,q(r+1)s+h) for odd b, max(Q,(qr+t−m)s+h) for even b. A last discordant comparison transfers one repeat to the omitted class on the same line. Error bounded by 029.  
**Artifacts:** ALL_RANKS.md, REPORT.md §028, outbox.jsonl L28–29.  
**Priority:** highest

**THREE-029 | Overhead independent of class geometry**  
**Status:** Unconditional  
**Summary & key equation(s):** 028. W−(r+b+1)≤depth≤W+32b. Switch to the m=0 payment at odd residual or ms≤30b. Otherwise two-charge episodes cover their own comparisons except two small allowances.  
**Artifacts:** SLOPE.md §029, outbox.jsonl L31.  
**Priority:** high

**THREE-030 | Exact slope, unequal classes**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/FOUR-36 checked by 117R/ONE §G, 025. If all L_i≥2, slope max(1+h+S/2,max R_i). R_i=L_i+fractional minimum meeting each cocircuit through i on its remaining classes weighted by length. Uniform case exceptional slope max(1+h+S/2,(r+1)s/2).  
**Artifacts:** SLOPE.md §030, THRESHOLD.md reduction, outbox.jsonl L30,32.  
**Priority:** highest

**THREE-031 | Only remote centers can separate**  
**Status:** Unconditional  
**Summary & key equation(s):** 030. With k singleton series classes and h coloops, slope spread ≤(k/2−h−1)_+. Present and distance-one prices are fixed by rank. Improved by 036.  
**Artifacts:** SLOPE.md §031.  
**Priority:** high

**THREE-032 | Three singleton positions**  
**Status:** Unconditional  
**Summary & key equation(s):** 031. Balanced repair components force half-price and rank-four span allows simultaneous transfer. k≤3 yields rank-only slope. Extended by 034,036.  
**Artifacts:** THREE_SINGLETONS.md, outbox.jsonl L33.  
**Priority:** high

**THREE-033 | Two ternary tests**  
**Status:** Unconditional  
**Summary & key equation(s):** 028,032. SAMcalc 3.4.0 infer, 19683 rows: full and transferred inventories require three errors, removing a repeat lowers each to two. On 177147 rows the three-singleton history has 24 pair repairs and slope 15/2. No Duck control declaration.  
**Artifacts:** EXTRA.md §033; rank/verify.py, rank/verify.log, rank/full.json, rank/one_fewer.json, rank/transfer.json, rank/no_transfer.json, rank/pairs.json.  
**Priority:** high

**THREE-034 | Pair-anchored correction transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** 119/FOUR-025, 032. For repair pair {f,g} and f in T, g outside T, a correction on a subset of T exists iff g belongs to dual closure of T. All supports touching a transferred pair follow.  
**Artifacts:** THRESHOLD.md §Pair transfer, step 3, outbox.jsonl L35.  
**Priority:** highest

**THREE-035 | Five singleton counterexample**  
**Status:** Unconditional  
**Summary & key equation(s):** 119/FOUR-027, 029 and 034. Same dual rank over seven symbols using 100 101 102 010 011 114 114 u u. Choosing u=115 gives 9/2, u=153 gives 13/3. Initial expectation of no full-support center for 153 fails; its two imbalanced stars allow a cheaper cover.  
**Artifacts:** THRESHOLD.md §Five positions, rank/five_first.py, rank/five_first.log, rank/five.py, rank/five.log, rank/five_native.py, rank/five_native.log, rank/five_115.json, rank/five_153.json (117649 rows × 50 remote syndromes each, all pair layers matched), outbox.jsonl L37–39.  
**Priority:** highest

**THREE-036 | Sharp rank rigidity threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** 031–035. For k≤2h+4 the adaptive full identification slope depends only on rank for every alphabet-power projection table. Four is the sharp uniform threshold by 035. A center exceeding V₀ forces rank ≥4 on the paired columns and all minimal supports touch them.  
**Artifacts:** THRESHOLD.md §Why the number four arises, REPORT.md opening, outbox.jsonl L35–38.  
**Priority:** highest

**THREE-037 | Splitting restores common slopes**  
**Status:** Unconditional  
**Summary & key equation(s):** 119/FOUR-027,029 and 030. s≥2 pieces per symbol give projection rank |J|−|F|+ρ(F). Both six-coordinate examples now have slope 3s+1, formerly 8/3 and 3.  
**Artifacts:** EXTRA.md §037, outbox.jsonl L34.  
**Priority:** high

**THREE-038 | Fixed optimum after expansion**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-37, 025. With L_i≥2, b≥1 fixed price ∑[L_i(b+1)−1]+h(2b+1). A basis suffices at b=0.  
**Artifacts:** EXTRA.md §038, outbox.jsonl L39.  
**Priority:** high

**THREE-039 | Third-wave policy verification**  
**Status:** Unconditional  
**Summary & key equation(s):** 015. Signed branch enumeration over 2001 multisets of one to five blocks of lengths 2 through 10 matched the exact work. All three endgame lives exercised. Initial pressure-only macro relaxations left uncovered cases; replaced by direct residual arguments in 015.  
**Artifacts:** cactus/check_six.py 5 9, cactus/check_six.log; superseded exploratory cactus/initial.py and cactus/six.py (the latter supplies F).  
**Priority:** high

**THREE-040 | Open continuation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 117R/R-TWO-125 and 015. General unequal cacti at even D≥8 remain open here. The third-wave argument uses a remainder of at most three lives. For arbitrary unequal rank classes 030 gives the slope; 028 treats equal lengths at finite error and 013 treats spokes. General finite unequal-class leading prices remain open.  
**Artifacts:** REPORT.md, CONNECTIONS.md, cactus/SIX.md, ALL_RANKS.md.  
**Priority:** high

**THREE-041 | Cactus threshold domain correction**  
**Status:** Unconditional  
**Summary & key equation(s):** 015. The earlier display omitted x≤5 max(a). Above that priority every F vanishes so the unrestricted display is unbounded. The corrected range 1≤x≤5 max(a) counts at least one item. The schedule, controller and computed depths are unchanged.  
**Artifacts:** cactus/SIX.md opening, DETAIL.md, REPORT.md §015, cactus/native.py expected, cactus/check_six.py check.  
**Priority:** high

**THREE-042 | Full replay and file checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 008,012,016,033,035,039. All ten program outputs matched saved logs and 19 generated JSON files matched their SHA-256 digests. Initial diff compared a timing footer in rank/verify.log to un-timed stdout. Excluding that footer fixed the comparison.  
**Artifacts:** timing_diff.log, verify_partial.log, verify_close.sh, verify_close.log, recorded.sha256, recorded.log, fixed.sha256 (94 supporting files, excludes REPORT.md and RESULTS_INDEX.md), REPORT.md §Reproducing the checks, assemble.sh.  
**Priority:** medium


## FOUR

**FOUR-001 | Parallel path one-error depth**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-19,24,25a,26. Free nontrivial finite group, repeatable pair ratios, one substitution, simple r≥3 parallel paths sorted longest first. Tree-first optimal depth n−1+max(L₁+1,max over i≥3 with Lᵢ≥2 of Lᵢ+i−2).  
**Artifacts:** REPORT.md FOUR-001 construction and lower bound, CONNECTIONS.md.  
**Priority:** highest

**FOUR-002 | Binary minimax checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Eight binary instances of FOUR-001 match policy search and verification at 6,7,8,9,7,9,9,10.  
**Artifacts:** checks.py, checks.txt, REPORT.md FOUR-002. SAMcalc 3.4.0. No declared native control.  
**Priority:** medium

**FOUR-003 | Arbitrary mixed block scheduling**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-001 model on articulation sums of parallel blocks, cliques, cycles and bridges. Add L₁ and positive Lᵢ−1 for i≥3 to 117R/R-TWO-132 slot list. Tree-first attains exact optimum.  
**Artifacts:** REPORT.md FOUR-003, CONNECTIONS.md.  
**Priority:** highest

**FOUR-004 | Exponential chain capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** One-error ratio model, connected simple graph, edge-disjoint paths L≥2 with degree-two interiors. Depth n−1+t requires ∑2^(L−1)≤2^t−2 for nonempty collection. Group splits and singleton peeling give the local capacity, earlier repeats restore weights. Sharp for parallel lengths (t−1,t−1,t−1,t−2,…,2), t≥3.  
**Artifacts:** REPORT.md FOUR-004, FOUR-001, 117/ONE-24 via CONNECTIONS.md.  
**Priority:** highest

**FOUR-005 | Simultaneous bridge and search capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-004 assumptions n−1+∑(2^(L−1)−L)≤2^t−1−t. Reverse first-repeat charging preserves every bridge. Same sharp family.  
**Artifacts:** REPORT.md FOUR-005, FOUR-004, 117/ONE-19.  
**Priority:** highest

**FOUR-006 | Strict joining-order separation**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-25a, 117R/R-TWO-010. Arbitrary nontrivial finite group, one substitution. A 16-ring with five chords, hub, pendant square and triangle has n=22 and costs 26 unrestricted, 27 tree-first.  
**Artifacts:** REPORT.md FOUR-006, smallring.py, smallring.txt, FOUR-007, outbox.jsonl.  
**Priority:** highest

**FOUR-007 | Six exact projected minimax costs**  
**Status:** Unconditional  
**Summary & key equation(s):** Each forced cycle and anchor pair of FOUR-006 needs exactly five truthful repair tests. SAMcalc 3.4.0 visited 65535 states per instance and verified all six policies.  
**Artifacts:** fixed.py, fixed.txt, smallring.py, REPORT.md FOUR-007.  
**Priority:** high

**FOUR-008 | Subdivided counterexamples**  
**Status:** Unconditional  
**Summary & key equation(s):** L=2,3 ring paths with all short chords and pendant lengths 3…L+3 give overhead L+4 vs L+5. Earlier constructions simplified by FOUR-006.  
**Artifacts:** REPORT.md FOUR-008, ring.py, ring.txt, outbox.jsonl.  
**Priority:** high

**FOUR-009 | Fixed pivot witness correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local assertion failure, no native declaration or control_outcome. Pivot 10 at L=2 originally gave 7 instead of 6. Cutting at 5 first repairs the witness in FOUR-008.  
**Artifacts:** ring_initial.py, ring_initial.txt, ring.py, ring.txt.  
**Priority:** low

**FOUR-010 | Maximum cost of early joins**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-006 gives a gap of one. Unbounded by FOUR-012 and FOUR-013. FOUR-018 resolves the growth order. See FOUR-020 for the coefficient.  
**Artifacts:** CONNECTIONS.md, REPORT.md FOUR-006.  
**Priority:** high

**FOUR-011 | Expected repair penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform fault in FOUR-006 original ring discrepancy. Four further tests with deferred attachment, 65/16 optimal expected fixed cost. Native 3:5 entropy strictly below 4:4.  
**Artifacts:** REPORT.md FOUR-011, FOUR_SPLIT_3.json, FOUR_SPLIT_4.json and corresponding .submitted.json, entropy3.txt and entropy4.txt. Keys FOUR_SPLIT_3 and FOUR_SPLIT_4 COMPLETED CERTIFIED_ENTROPY. No control_outcome returned.  
**Priority:** high

**FOUR-012 | Backbone obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-24,25a. One-substitution group recovery on k-ring of length L arms with satellite squares and path. Deferred overhead ≤max(k+4,L+ceil log₂ k), tree-first ≥k+ceil(L/2) for 3≤L≤2k. Superseded for L=k by FOUR-013.  
**Artifacts:** REPORT.md FOUR-012, outbox.jsonl.  
**Priority:** highest

**FOUR-013 | Exact unbounded saving**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-004,012. L=k≥6 tree-first overhead k+floor(k/2)+1. For k=2^q, q≥4 unrestricted overhead k+q. Exact gap k/2+1−q on n=k(k+3) sites.  
**Artifacts:** REPORT.md FOUR-013, backbone.py, backbone.txt, outbox.jsonl.  
**Priority:** highest

**FOUR-014 | Tree construction check**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-013 tree, retirement counts and search masks checked k=6…64. At 16 overhead 25 versus first-discrepancy bound 24.  
**Artifacts:** REPORT.md FOUR-014, backbone.py, backbone.txt.  
**Priority:** high

**FOUR-015 | Integer comparison correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Initial assertion floor((L+1)/2) failed on even L. FOUR-014 uses floor((L+2)/2) for ceil((L+1)/2).  
**Artifacts:** backbone_initial.py, backbone_initial.txt, backbone.py, REPORT.md FOUR-014.  
**Priority:** medium

**FOUR-016 | Exact intermediate prices**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-012 with L=k≥16, k=2^p+r and 0≤r<2^p. A−n+1=k+p if r≤p−4, else k+p+1.  
**Artifacts:** REPORT.md FOUR-016,017, FOUR-004,012,013.  
**Priority:** high

**FOUR-017 | Boundary arms rule out one spare group**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-016. Earlier count-only r≤p−3 proposal fails. At equality every detour stays in one child, with two pinned arms unable to leave. Two spare groups suffice.  
**Artifacts:** REPORT.md FOUR-017, outbox.jsonl provisional threshold and correction.  
**Priority:** high

**FOUR-018 | Exact linear joining-order penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-25a via FOUR-012,013. Every n=6k+1+r≥61, 0≤r≤5, L=k+3+r. Short arms length 2, return L. A=n+L and T=n+k+floor(L/2), gap k−ceil(L/2). Maximum penalty Θ(n), resolving FOUR-010 in order.  
**Artifacts:** REPORT.md FOUR-018, linear.py, linear.txt, outbox.jsonl.  
**Priority:** highest

**FOUR-019 | Unequal graph check**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-018 graph construction checks at 426 sizes n=61…486, including 564 vs 602 at n=481.  
**Artifacts:** REPORT.md FOUR-019, linear.py, linear.txt.  
**Priority:** high

**FOUR-020 | Extremal coefficient**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-018 and its improvement FOUR-021 give n/10+O(1) ≤ maximum T−A ≤ n/3+O(log n) after FOUR-051. Determine the optimal leading constant.  
**Artifacts:** REPORT.md opening and FOUR-018,021,051.  
**Priority:** high

**FOUR-021 | Direct crossings improve the linear constant**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-25a, FOUR-018. Two direct rows, square links, return L=k+3+r. At n=5k+2+r≥52, 0≤r≤4, A=n+L, T=n+k+floor(L/2). Count a single crossing on either row. Extremal lower bound improves to n/10+O(1).  
**Artifacts:** REPORT.md FOUR-021, direct.py, direct.txt, outbox.jsonl.  
**Priority:** highest

**FOUR-022 | Two-row construction checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-021 both strategies independently checked for 355 sizes n=52…406.  
**Artifacts:** REPORT.md FOUR-022, direct.py, direct.txt.  
**Priority:** high

**FOUR-023 | Exact price of every deferral budget**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-021 with u joins outstanding at most at first internal reading. D(u)=n−1+max(L+1,k+ceil((L+1−u)/2)). Saturates at u=2k−L−1.  
**Artifacts:** REPORT.md FOUR-023, delay.py, delay.txt, outbox.jsonl.  
**Priority:** highest

**FOUR-024 | Independent budget checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-023 tree completions, checks and masks across 14200 instances.  
**Artifacts:** REPORT.md FOUR-024, delay.py, delay.txt.  
**Priority:** high

**FOUR-025 | One-error projection-rank theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** Extends 117/ONE-24 to finite tables with projection sizes q^rank, repeated columns and target tuple. In a discrepancy list, surviving i,j predict same dependent response iff its rank increment vanishes after deleting both. Includes groups and linear tables.  
**Artifacts:** REPORT.md FOUR-025, outbox.jsonl.  
**Priority:** highest

**FOUR-026 | Two-error continuation counterexample**  
**Status:** Unconditional  
**Summary & key equation(s):** Modulo 11 rank-two five-probe tables with t=4,6, same four replies 0,0,1,3, remaining costs 1 and 2. One-error three-reply comparison gives one in both. Strengthened to empty histories by FOUR-027.  
**Artifacts:** REPORT.md FOUR-026, projection.py, projection.txt.  
**Priority:** high

**FOUR-027 | Empty-history separation**  
**Status:** Unconditional  
**Summary & key equation(s):** Equal projection ranks on m=2k≥6 coordinates with three moment constraints. No triple external concurrence versus k opposite pairs. Two-error prices m+1 and 3k−1. Fixed 2m−3 and one-error m−1 in both.  
**Artifacts:** REPORT.md FOUR-027, FOUR-029, outbox.jsonl.  
**Priority:** highest

**FOUR-028 | Different limiting prices at identical ranks**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/FOUR-36,117/TWO-53, FOUR-027. Cost per life tends to (m+2)/3 and k respectively, by exact disagreement mass.  
**Artifacts:** REPORT.md FOUR-028, CONNECTIONS.md review §G and §I.  
**Priority:** highest

**FOUR-029 | Six sensors, eleven symbols**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-027 example on 1331 worlds each. Intersection counts 45 ordinary vs 33 ordinary plus 4 triple. SAMcalc residual costs verify 450 pairs vs 330 pairs and 40 triples. Exact depths 7 and 8.  
**Artifacts:** REPORT.md FOUR-029, secants.py, secants.txt, six.py, six.txt.  
**Priority:** high

**FOUR-030 | Every projective arc at two errors**  
**Status:** Unconditional  
**Summary & key equation(s):** For m≥6 projective columns in dimension three with any three independent and J maximum off-column secant concurrence, full adaptive cost m+J−1.  
**Artifacts:** REPORT.md FOUR-030, FOUR-027, outbox.jsonl.  
**Priority:** highest

**FOUR-031 | Every projective arc limiting price**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-030, 117/FOUR-36. For l=m−2J, W=max((m+2)/3,J+f(l)) where f(0)=f(1)=0, f(2)=1/2, otherwise l/3.  
**Artifacts:** REPORT.md FOUR-031, FOUR-028.  
**Priority:** highest

**FOUR-032 | Arbitrary budget rank separation**  
**Status:** Unconditional  
**Summary & key equation(s):** For every b≥2 and m=bk, k≥3, two tables over one alphabet with identical ranks min(s,m−2b+1) and fixed cost 2m−2b+1 have adaptive costs m+1 and m+k−1. Polynomial witnesses for simultaneous feasibility.  
**Artifacts:** REPORT.md FOUR-032, outbox.jsonl.  
**Priority:** highest

**FOUR-033 | Nonlinear extension**  
**Status:** Unconditional  
**Summary & key equation(s):** Every index-one strength m−3 table, m≥6. FOUR-030 and FOUR-031 hold with J the maximum number of distance-two neighbors of a word.  
**Artifacts:** REPORT.md FOUR-033, FOUR-030,031.  
**Priority:** highest

**FOUR-034 | Alphabet bound by two moments**  
**Status:** Unconditional  
**Summary & key equation(s):** Strength m−2b+1 index one, m≥2b, b≥2. For maximum distance-b neighbor count J, 1+binom(m−b,b)/(q−1)^(b−1) ≤ J ≤ floor(m/b). Normalized moments 1500,900 for both six-column examples.  
**Artifacts:** REPORT.md FOUR-034, six.txt.  
**Priority:** high

**FOUR-035 | Saturation forces common prices**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-033 with q≤m forces J=floor(m/2). Price m+J−1 and slope J. Exact alphabet threshold open.  
**Artifacts:** REPORT.md FOUR-035, outbox.jsonl.  
**Priority:** high

**FOUR-036 | Executable S3 reader**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-023 noncommutative recovery matched all 70 assignments, all 70200 altered paths and all predicted worst depths.  
**Artifacts:** REPORT.md FOUR-036, reader.py read and trial, reader.txt.  
**Priority:** highest

**FOUR-037 | Effective repair alphabet**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-025, full identification. Maximum dependent split arity is 2 or largest a≥3 with uniform minor of rank a−1 and size a+1.  
**Artifacts:** REPORT.md FOUR-037, outbox.jsonl.  
**Priority:** high

**FOUR-038 | Alphabet-sensitive capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-19 extended by FOUR-037. R+t≤∑_{j<t}p^j for one-error depth and effective alphabet p. Sharp with arbitrary linear probes over p-element fields.  
**Artifacts:** REPORT.md FOUR-038, outbox.jsonl.  
**Priority:** high

**FOUR-039 | First separation at nine sites**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-25a. K₂,₄ plus a three-edge path between two degree-two vertices and one pendant at an interior gives 12 vs 13. Minimality via FOUR-041. Smaller than FOUR-006.  
**Artifacts:** REPORT.md FOUR-039, census9.txt mask 29218048192, earlier0.txt, outbox.jsonl.  
**Priority:** highest

**FOUR-040 | Cycle recurrence**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-24, FOUR-025. Postpone joins to clean cycle closures. Fixed trees enumerate first rooted forests then use bridge masks.  
**Artifacts:** REPORT.md FOUR-040, census.cpp functions solve, repair, forest, cycle.  
**Priority:** highest

**FOUR-041 | Exhaustive eight and nine**  
**Status:** Unconditional  
**Summary & key equation(s):** All 11117 eight-site graphs tie. Exactly 12 of 261080 nine-site graphs differ, all 12 vs 13. 117/ONE-25a distributions through seven reproduced and earlier symbolic solver matches all 12 strict cases.  
**Artifacts:** REPORT.md FOUR-041, graphgen.cpp, graphgen.log, census.cpp, graphs2.txt through graphs9.txt, census2.txt through census9.txt, census9.log, summarize.py, census.txt, earlier_source.txt, earlier_depth.py, earlier_run.py, earlier0.txt, earlier1.txt.  
**Priority:** highest

**FOUR-042 | Compressed rank strategy**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-025,037. Verified flat plus independent pending columns or a circuit of live candidates suffices. Exact acyclic cost recursion.  
**Artifacts:** REPORT.md FOUR-042, rankplan.py, outbox.jsonl.  
**Priority:** highest

**FOUR-043 | 636 full-symbol comparisons**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-042 matches SAMcalc for all 636 weighted and unit test cases, including 121 impossible combinations and nonlinear S3 tables.  
**Artifacts:** REPORT.md FOUR-043, rankcheck.py, rankcheck.txt, reader.py, rankplan.py.  
**Priority:** high

**FOUR-044 | Row hashing correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Initial harness raised TypeError from unhashable list rows. Tuple conversion enabled FOUR-043.  
**Artifacts:** rankcheck_initial.py, rankcheck_initial.txt, rankcheck.py.  
**Priority:** low

**FOUR-045 | Rank policy transfer**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-042–043. All 515 attainable rank policies expanded, verified by SAMcalc, serialized, loaded and reverified. 38883 nodes.  
**Artifacts:** REPORT.md FOUR-045, transfer.py, transfercheck.py, transfercheck.txt, permutations.strategy.json.  
**Priority:** high

**FOUR-046 | Nine-site strategies**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-039 binary witness on 256 assignments, SAMcalc 3.4.0 verified upper costs 12,13 with 1695 and 3071 nodes.  
**Artifacts:** REPORT.md FOUR-046, nine_replay.py, nine_replay.txt, nine_12.strategy.json, nine_13.strategy.json.  
**Priority:** highest

**FOUR-047 | Exact planar subcubic budget**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-021,023. Even H≥2, k≥H+6, L=k+H+3, n=k(2H+4)+L−1. Planar bipartite degree ≤3, girth H+4. Same exact D(u). Draft column count 2H+6 corrected to sum of four side lengths 2H+4.  
**Artifacts:** REPORT.md FOUR-047, sparse.py, sparse.txt, outbox.jsonl.  
**Priority:** highest

**FOUR-048 | Girth correction and sparse checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Earlier short top allowed 10-cycle regardless of H. Long top in FOUR-047 corrects this. 488 independent graph checks each version.  
**Artifacts:** REPORT.md FOUR-048, sparse_short.py, sparse_short.txt, sparse.py, sparse.txt.  
**Priority:** high

**FOUR-049 | Exhaustive ten-site census**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-040–041. 303 of 11716571 graphs differ at depths 13 and 14.  
**Artifacts:** REPORT.md FOUR-049, graphs10.txt, census10.txt, census10.log, graphgen10.log, graphs_early.sha256, census_full.txt, graphgen.cpp, census.cpp, summarize.py.  
**Priority:** highest

**FOUR-050 | Exact deferral through ten**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-040–041,049. Free-offset elimination prices every deferral budget. One join suffices for all 315 strict cases through ten sites.  
**Artifacts:** REPORT.md FOUR-050, extend_budget.py, budgets.cpp, budgets9.txt, budgets10.txt, census9.log, census10.log.  
**Priority:** highest

**FOUR-051 | General joining-order upper bound**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-040. Any connected n-site graph in 117/ONE-24 model has 3(T−A)≤n−1+log₂ n by prioritizing the largest clean cycle and simulating exterior comparisons with ordered binary searches. Supersedes initial 2n/5 upper proposal.  
**Artifacts:** REPORT.md FOUR-051, upper.md, outbox.jsonl.  
**Priority:** highest

**FOUR-052 | One-step budget bound**  
**Status:** Unconditional  
**Summary & key equation(s):** D(u+1)≤D(u)≤D(u+1)+1 by inserting a join and ignoring its answer.  
**Artifacts:** REPORT.md FOUR-052.  
**Priority:** medium

**FOUR-053 | Graphic projection slope for all alphabets**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-28–31, 117/FOUR-36, 117/TWO-53. All nonlinear tables with graphic projection counts satisfy dP−1≤A≤dP+|E|, P=max(1+τ,β).  
**Artifacts:** REPORT.md FOUR-053–055, graphic.md, outbox.jsonl, CONNECTIONS.md.  
**Priority:** highest

**FOUR-054 | Connected-gluing long-cycle lemma**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-053 setting. Match exterior paths by gluing consistent projections on connected overlaps. 117/ONE-29 overlap argument now gives an integer lift per component for shortest inconsistent l>1+n/2.  
**Artifacts:** REPORT.md FOUR-054, graphic.md, 117/ONE/slope.md §29 and 117R/TWO/checks.md §29.  
**Priority:** highest

**FOUR-055 | Simultaneous nonlinear seam extension**  
**Status:** Unconditional  
**Summary & key equation(s):** For l=β>1+τ use separate component lifts, disconnect by deleting step i, change the uncovered edge freely and glue over the cycle. Mass l attains the lower price.  
**Artifacts:** REPORT.md FOUR-055, graphic.md.  
**Priority:** highest

**FOUR-056 | Size needing two delayed joins**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-023 with added diagonals gives a 26-site witness by direct counts. No overhead-four example in 309969 extensions or 60000 targeted trials at n=11. Minimum still unresolved.  
**Artifacts:** REPORT.md FOUR-056, search_budget.py, search_budget.cpp, targeted.py, gap2_11.log, gap2_11.txt, targeted.log, targeted.txt, census10.log.  
**Priority:** high

**FOUR-057 | Every budget at maximal concurrence**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/FOUR-36, FOUR-033. Index-one m−3 tables, m≥6, J=k=floor(m/2), d=b+1≥2. Even price kd−1, odd kd+1 at m=7,d≡1 mod 3 or m≥9,d=4, otherwise odd kd.  
**Artifacts:** REPORT.md FOUR-057–062, allbudgets.md, outbox.jsonl.  
**Priority:** highest

**FOUR-058 | Three substitutions erase the geometry difference**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-033 arbitrary J. Exact price 2m−1 at three faults via delayed attack on first complete four-set coverage and second scan.  
**Artifacts:** REPORT.md FOUR-058, inventory.txt, outbox.jsonl.  
**Priority:** highest

**FOUR-059 | Pair and triple lower adversaries**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-057. An unmatched column forces another reading at odd m. At m=7,d=3a+1 every triple off one false position enforces 3d+1.  
**Artifacts:** REPORT.md FOUR-059, allbudgets.md.  
**Priority:** high

**FOUR-060 | Scan inventory upper**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-057 budget upper under any J. Charge two using all but an unpaired column at odd m, triple an anomalous reply, and truncate matching packets.  
**Artifacts:** REPORT.md FOUR-060, inventory.py, 117/FOUR-36.  
**Priority:** high

**FOUR-061 | Separated scans linked by paid errors**  
**Status:** Unconditional  
**Summary & key equation(s):** A marked withdrawal on m−1 positions with minimum two errors allows a tight d=4 price 2m−2 for odd m≥7. At most three confirmations plus m−5 other readings distinguish residual competitors. Also used in FOUR-068.  
**Artifacts:** REPORT.md FOUR-061, allbudgets.md.  
**Priority:** highest

**FOUR-062 | Exceptional case corrections**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No native control. Tentative m=7,d=7 duplicate approach missed final verification. FOUR-059 forces 22. Linked scan draft miscounted omitted positions, corrected to five including z in FOUR-061.  
**Artifacts:** REPORT.md FOUR-062, outbox.jsonl, inventory.txt.  
**Priority:** high

**FOUR-063 | Every budget at minimum concurrence**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-033 with J=2. Exact price G(d)=2d−1+(m−4)ceil(d/3). Lower bound all J. Both six-site examples now priced at every budget.  
**Artifacts:** REPORT.md FOUR-063–064, exact_two.md, inventory.py, inventory.txt.  
**Priority:** highest

**FOUR-064 | Residue-dependent duplicate limits**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-063. Permit 0,2,1 extra copies by residue modulo 3. At six positions, three extras with two units of slack handle a boundary conflict.  
**Artifacts:** REPORT.md FOUR-064, exact_two.md.  
**Priority:** high

**FOUR-065 | Intermediate concurrence question**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Intersect G and dW−1 lower bounds with FOUR-057 upper. Improved by FOUR-068–069. Intermediate J≥3, l≥3 outside settled cases resolved by FOUR-070,072,073.  
**Artifacts:** REPORT.md FOUR-065,068,069.  
**Priority:** high

**FOUR-066 | Finite inventory replays**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-029,057,063,068–069. All 160,000 sampled trials across eight tables, d=1…40, recovered the hidden row. Maxima equal the original upper policy costs in 320 groups. See FOUR-071,074 for refinements.  
**Artifacts:** REPORT.md FOUR-066,071. inventory.py, inventory.txt, inventory.log, middlecheck.py, middlecheck.txt, middlecheck.log, examples.py, examples.txt.  
**Priority:** high

**FOUR-067 | Integer cover adversary**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/FOUR-36. For any finite full-row game with distinct rows, adaptive price ≥C_y(d)−1 for every absent word y, where C covers every row to d discrepancies. Strictly >dW−1 for a packing of weight W with all row weights below one.  
**Artifacts:** REPORT.md FOUR-067, middle.md.  
**Priority:** highest

**FOUR-068 | Two unused positions**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-033,060–061,067. m=2J+2, J≥3, d≥2. Exact floor(d(J+1/2)) plus one at d=4 or (m,d)=(8,7).  
**Artifacts:** REPORT.md FOUR-068, middle.md, middlecheck.txt.  
**Priority:** highest

**FOUR-069 | All remaining prices within two**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-033,064,067. For l=m−2J≥3, d=3a+s≥2 the price is between U−[0,2,1]_s and U=a(m+J)+[−1,m−J−1,m−1]_s. Exact multiples of three. Superseded by FOUR-070,072,073.  
**Artifacts:** REPORT.md FOUR-069, middle.md, middlecheck.py, middlecheck.txt.  
**Priority:** high

**FOUR-070 | Four substitutions**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-033,057,063,069. Price 5J−1 when m=2J, otherwise max(2m+1,2m+J−2). Repeat all except an unused column, cancel conflicts into a stock of at most m−2 doubles.  
**Artifacts:** REPORT.md FOUR-070, outbox.jsonl including the m=2J qualification.  
**Priority:** high

**FOUR-071 | Correction and tightened replay**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-066 initial m=9,J=3,d=5 assertion failed at d=2 from marked spare duplication. Corrected by consuming a whole d=4 scan. Sampling missed (10,3). New FOUR-070 replay passed 25,000 trials with maxima 17,20,19,22,24. No native control.  
**Artifacts:** middlecheck_initial.py, middlecheck_initial.txt, middlecheck_initial.log, corrected files in FOUR-066, fivecheck.py, fivecheck.txt, fivecheck.log, REPORT.md FOUR-066,071.  
**Priority:** medium

**FOUR-072 | Every d≡2 price**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-069,070. In the remaining range J≥3,l≥3,d=3a+2≥5, exact price a(m+J)+m−2. Initial 1,3,1 cap suggestion replaced by 1,2,1 in the simultaneous induction FOUR-073.  
**Artifacts:** REPORT.md FOUR-072–073, outbox.jsonl.  
**Priority:** highest

**FOUR-073 | Complete adaptive price sequence**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-033,057–070,072, m≥6, unique completion on any m−3 probes, full row, unit repeats, d−1 substitutions. For J≥3,l≥3,d=3a+1≥7 price a(m+J)+m−J−3 plus one exactly at (J,d)=(3,7). Together m and J determine all prices. Resolves FOUR-065.  
**Artifacts:** REPORT.md FOUR-072–073 lookup and induction, outbox.jsonl.  
**Priority:** highest

**FOUR-074 | Completed policy replay**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-073 tested on five tables from FOUR-066. All 100,000 sampled reply sequences recovered the target. Every group maximum attained the exact budget.  
**Artifacts:** REPORT.md FOUR-074, completecheck.py, completecheck.txt, completecheck.log, examples.txt.  
**Priority:** high

**FOUR-075 | Reproduction and reconciliation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-011,036,041,049,066,071,074. Price lookup matches the completed executions. Of 200 middlecheck groups, 152 already meet it, 25 cost one extra, 23 cost two extra. Replayed all 285,000 trials, census depths through ten, earlier nine-site recursions, noncommutative reader and saved Duck returns exactly.  
**Artifacts:** REPORT.md FOUR-075, replay_close.log, audit_close.py, audit_close.txt, verify_census.sh, verify_census.log, recheck*.log, check_head.log, verify_examples.sh, verify_examples.log, verify_inputs.py, verify_inputs.log, SHA256SUMS (157 fixed files).  
**Priority:** medium
