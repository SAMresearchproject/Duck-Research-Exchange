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
