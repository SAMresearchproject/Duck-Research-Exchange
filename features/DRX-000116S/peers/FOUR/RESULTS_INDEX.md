**S-FOUR-001 | Integer box**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-009,011 give d≥(h−1)/2 disjoint fractional sum classes with counts x,2(n−1−x),x.  
**Artifacts:** REPORT.md §001 and CONNECTIONS.md. Analytic only, no native keys or returns.  
**Priority:** high

**S-FOUR-002 | Local threshold price**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/THREE-108 comparison model per bin. B=ceil(log₂ n)+2k for n≥3. dB≤T≤(d+k)B. Lower bound strengthened by 004.  
**Artifacts:** REPORT.md §002 and CONNECTIONS.md. Analytic only, no native keys or returns.  
**Priority:** high

**S-FOUR-003 | Pooled rank**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/THREE-108 and 116R/R-FOUR-375 give d log₂ n+k log₂(d log₂ n)+O_k(1) for one base-n order.  
**Artifacts:** REPORT.md §003 and CONNECTIONS.md. Analytic only, no native keys or returns.  
**Priority:** high

**S-FOUR-004 | Exact fiber and terminal cost**  
**Status:** Unconditional  
**Summary & key equation(s):** 115/TWO-08 via 115R/R-ONE-009. Margins force box. T≥dB+k with B=k+1 for binary. Equality for n=2,3.  
**Artifacts:** REPORT.md §004 and CONNECTIONS.md. Analytic only, no native keys or returns.  
**Priority:** high

**S-FOUR-005 | Larger alphabets**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Exact additive cost T−dB for n≥4 and k>0, resolved for n=4 by 006, bounded by 007 and resolved for sufficiently large d by 009,011.  
**Artifacts:** REPORT.md §005 and CONNECTIONS.md. Analytic only, no native keys or returns.  
**Priority:** high

**S-FOUR-006 | Mixed alphabets through four**  
**Status:** Unconditional  
**Summary & key equation(s):** Under 002 with 2≤n_i≤4, T=ΣB_i+k. Resolves 005 for n=4.  
**Artifacts:** REPORT.md §006, analytic.  
**Priority:** high

**S-FOUR-007 | Shared logarithmic price**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-009,011 and 116/THREE-108 via 116R/R-FOUR-375. Separate thresholds achieve H+k log₂ H+O_{d,k}(1) for fixed d,k, H=Σ log₂ n_i. Bounded runs and adaptive recoding replace restart of 002.  
**Artifacts:** REPORT.md §007. Analytic, no native tasks.  
**Priority:** highest

**S-FOUR-008 | Eventual exact affine law**  
**Status:** Unconditional  
**Summary & key equation(s):** For the products of 001–004 at fixed n,k, T_d=dB+constant eventually. Alarm spends one lie, allowing cheaper future verification.  
**Artifacts:** REPORT.md §008 analytic recurrence.  
**Priority:** highest

**S-FOUR-009 | Exact eventual constant**  
**Status:** Unconditional  
**Summary & key equation(s):** Products of 001, n_i≥3. T=Σ(L_i+2k)+k for d≥k(L+2k). Resolves 008. Threshold improved by 011.  
**Artifacts:** REPORT.md §009 analytic validation schedule.  
**Priority:** highest

**S-FOUR-010 | Restart accounting failure**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** With q=2 a second conflict after reset saves zero on other digits. Replaced by 011.  
**Artifacts:** REPORT.md §010 analytic example, no native control or control_outcome.  
**Priority:** medium

**S-FOUR-011 | Single-counter rescue**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/THREE-108 via 116R/R-FOUR-375 and 009. Exact law if d≥max(L,ceil(Q/2)+k), Q=min{t:N(t,k−1)≥2^L}.  
**Artifacts:** REPORT.md §011 analytic.  
**Priority:** highest

**S-FOUR-012 | Sharp dyadic transition**  
**Status:** Unconditional  
**Summary & key equation(s):** For the 001 product n=2^L≥4 and one lie, T=d(L+2)+1 iff d≥L−1. Rigidity of optimal truthful paths strengthens 011.  
**Artifacts:** REPORT.md §012 analytic.  
**Priority:** highest

**S-FOUR-013 | Fixed-k dyadic upper threshold, corrected by 074**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-009,011 products, 116/THREE-108 via 116R/R-FOUR-375. For k≥2 equality T=d(L+2k)+k if d≥5k+7, 2d+k≥L+1, 2(d−k)≥Q+max(0,L−d). Initial iff at L−1−k superseded by 074.  
**Artifacts:** REPORT.md §013, analytic.  
**Priority:** highest

**S-FOUR-014 | Full square product**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-009,011 and 115/TWO-18 yield n^(h−1) tables with identical margins. Double groups have extra mixed cuts.  
**Artifacts:** REPORT.md §014 analytic.  
**Priority:** highest

**S-FOUR-015 | Exact binary depth with coupling**  
**Status:** Unconditional  
**Summary & key equation(s):** On 014, n=2, T=(h−1)(k+1)+k even with all mixed cuts. Native rows 0011,2301,2031,0101.  
**Artifacts:** REPORT.md §015, rectangle.json, rectangle.submitted.json, rectangle.return FOUR_RECT_BINARY COMPLETED CERTIFIED_ENCLOSURE, no control_outcome.  
**Priority:** highest

**S-FOUR-016 | Exact mixed truthful depth**  
**Status:** Unconditional  
**Summary & key equation(s):** 014 double at n=3, k≥1 requires and admits 2k+3 truthful comparisons. Finite minimax depths 5,7 for k=1,2. Printed certificate minimum off-diagonal disagreement two.  
**Artifacts:** REPORT.md §016, truth.py, truth31.log, truth32.log, check_tree.py, check_tree.log. Independent Python, no native return.  
**Priority:** highest

**S-FOUR-017 | Exact ternary full fiber price**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-009,011 via 014,016 and 004. At k≥1 T=(2k+2)S+(2k+3)D+k with S≥4. Each double saves 2k+1. For (5,2), k=1, 101 vs 113. At k=0 T=2S+4D.  
**Artifacts:** REPORT.md §017 and 115/TWO/fibers.txt rows (2,1),(5,2). Analytic.  
**Priority:** highest

**S-FOUR-018 | Exact reduction to truthful certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** 014,009,011 yield S(L+2k)+D C(n,k)+k if S≥k(L+2k), 2S+1≥C. Geometric linear lower bound on S.  
**Artifacts:** REPORT.md §018, analytic.  
**Priority:** highest

**S-FOUR-019 | Eight rivals**  
**Status:** Unconditional  
**Summary & key equation(s):** n≥5. At most three of eight kernel displacements separated per test. ceil(8r/3)≤C≤2L+8ceil(r/3), r=k+1. Refined in 020.  
**Artifacts:** REPORT.md §019.  
**Priority:** high

**S-FOUR-020 | Uniform additive price**  
**Status:** Unconditional  
**Summary & key equation(s):** On 014, n≥5. Four-spaced truthful subgrid leaves ≤8 useful near cuts. C=2 log₂ n+8k/3+O(1) uniformly.  
**Artifacts:** REPORT.md §020.  
**Priority:** highest

**S-FOUR-021 | Four-level packing and cover**  
**Status:** Unconditional  
**Summary & key equation(s):** 014 n=4. Five rivals impose ceil(5r/2), double covers cost five. Improved by 022.  
**Artifacts:** REPORT.md §021, cover.py, cover.log, truth41.log. Python finite checks, no native return.  
**Priority:** high

**S-FOUR-022 | Exact parity obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** n=4,k≥1, C=floor(5r/2)+1. Disjoint tight first cuts on 12 and 21. Base depths 6,8, state counts 45066,1260586. Global size restriction removed by 023.  
**Artifacts:** REPORT.md §022, truth.py, truth41.log, truth42.log, tight.py (initial support enumeration), verify_four.py, verify_four.log. No native return.  
**Priority:** highest

**S-FOUR-023 | Exact four-level full cost**  
**Status:** Unconditional  
**Summary & key equation(s):** 014 full rotation n=4. T=(2k+2)S+(floor(5r/2)+1)D+k for k≥1 by restart cost ≤9 per certified lie. T=2S+4D for k=0.  
**Artifacts:** REPORT.md §023.  
**Priority:** highest

**S-FOUR-024 | Uniform separate-counter threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** 001,004,009. T=Σ(L_i+2k)+k for n_i≥3,d≥L+4, every k≥1. Net boundary votes maintain P=q+Σ(q+1−height). Replaces k-dependent sufficient threshold in 018.  
**Artifacts:** REPORT.md §024, analytic.  
**Priority:** highest

**S-FOUR-025 | Uniform full-fiber reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** 018,020,024. For n≥5, S≥min(40L+500,4n+4) suffices uniformly in k. Compressed truthful trees, eight-type validation rounds and a five-cut edge cover.  
**Artifacts:** REPORT.md §025, edge.py, edge.log (independent finite check).  
**Priority:** highest

**S-FOUR-026 | Exact eight-over-three progression**  
**Status:** Unconditional  
**Summary & key equation(s):** On 014, n≥5 and r≥24L+240, C=ceil((8r+W(n−4))/3). W charges 3 minus the number of eight rivals hit. Lower bound for all r.  
**Artifacts:** REPORT.md §026, §027 native check.  
**Priority:** highest

**S-FOUR-027 | Inverse and shifted index**  
**Status:** Unconditional  
**Summary & key equation(s):** Triple-sum times scaled inverse returns 3I. Off-index control gives 3 times shift by five, preserving totals.  
**Artifacts:** REPORT.md §027, triple_gen.py, triple_{GOOD,OFF}.{json,submitted.json,return,full}, triple_read.py, triple_read.log. FOUR_TRIPLE_GOOD and FOUR_TRIPLE_OFF COMPLETED CERTIFIED_ENCLOSURE. No control_outcome returned for either.  
**Priority:** high

**S-FOUR-028 | Exact weighted prices**  
**Status:** Unconditional  
**Summary & key equation(s):** W(1..16)=0,0,3,3,4,5,7,7,8,8,9,9,11,11,12,12. Point-list memory failure at 13 replaced by bitsets.  
**Artifacts:** REPORT.md §028. weighted.py, w1.log–w13.log, weighted_failure.txt, bitweight.py, b1.log–b16.log and respective .err files, replay_weight.py and replay_weight.log.  
**Priority:** high

**S-FOUR-029 | Dyadic stabilization**  
**Status:** Unconditional  
**Summary & key equation(s):** W(2^j m)−6j eventually constant at fixed m by discount ≤40 and quadrant subdivision.  
**Artifacts:** REPORT.md §029 analytic.  
**Priority:** high

**S-FOUR-030 | Uniform exact onset**  
**Status:** Unconditional  
**Summary & key equation(s):** Strengthens 026 to every n≥5, r≥180. Leaf slice bounds 13 rows and 57 columns permit constant-cost edge rescue.  
**Artifacts:** REPORT.md §030, analytic.  
**Priority:** highest

**S-FOUR-031 | Exact overlap classification**  
**Status:** Unconditional  
**Summary & key equation(s):** Resolves 115R/R-ONE-010. D=2 times qZ[i] count in (0,2b²)×(0,(a−b)²). Positive iff b>1 and a−b>1.  
**Artifacts:** REPORT.md §031 analytic.  
**Priority:** highest

**S-FOUR-032 | Maximal limiting coupling**  
**Status:** Unconditional  
**Summary & key equation(s):** D/h limiting maximum 3−2√2, finite (23,10) exceeds it at 108/629. 6596 cases through a=180.  
**Artifacts:** REPORT.md §032, groups.py and groups.log.  
**Priority:** high

**S-FOUR-033 | Euclidean overlap count**  
**Status:** Unconditional  
**Summary & key equation(s):** 031 evaluated in O(log h) divisions. All 6596 slice comparisons agree, five larger counts to a=2^128.  
**Artifacts:** REPORT.md §033, floor_groups.py, floor_groups.log. Independent Python.  
**Priority:** high

**S-FOUR-034 | Pell predecessor identity**  
**Status:** Unconditional  
**Summary & key equation(s):** Iterate (2a+b,a) from (2,1). Then D=b²+(a−2b)²−1. Ternary comparison savings equal (2k+1) times the previous lost dimension.  
**Artifacts:** REPORT.md §034, derivation from 031–032.  
**Priority:** highest

**S-FOUR-035 | Two-tick labeled recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** 014 with S-THREE-010 and S-TWO-001, from 116/ONE-338–339 via 116R/R-TWO-066–067. Minimum common grid N=2d+1. Re P≥5/32 yields stable spectral factorization.  
**Artifacts:** REPORT.md §035, analytic.  
**Priority:** highest

**S-FOUR-036 | d deterministic parity means**  
**Status:** Unconditional  
**Summary & key equation(s):** 035 spectra from two equal zero-offset lag k ticks per block. Tail norm ≤2A+AB<1.  
**Artifacts:** REPORT.md §036, analytic.  
**Priority:** high

**S-FOUR-037 | Sharp mean squared price**  
**Status:** Unconditional  
**Summary & key equation(s):** 035–036, S-TWO-003 and 116/ONE-340 via 116R/R-TWO-068. Scaled minimax risk Θ(min(1,d²/M)) on continuous box.  
**Artifacts:** REPORT.md §037, analytic.  
**Priority:** highest

**S-FOUR-038 | Exact integer simultaneous price**  
**Status:** Unconditional  
**Summary & key equation(s):** 035 integer levels 0..m with full-grid lag access. Θ(d²m² log(d/δ)) independent two-tick blocks for worst error δ≤1/4.  
**Artifacts:** REPORT.md §038, analytic.  
**Priority:** highest

**S-FOUR-039 | Composite resonances**  
**Status:** Unconditional  
**Summary & key equation(s):** 035, S-TWO-016,020 and S-THREE-013. Five fixed absent primes, cN≤K≤d. Risk ≍min(1,(N²+G⁸)/M). N=3q^s, s=1,2,3 jump at K=q^s.  
**Artifacts:** REPORT.md §039 including G definition and circle lemma reference.  
**Priority:** highest

**S-FOUR-040 | Fifth missing prime criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** 039, S-TWO-019. At cN≤K≤(1/2−η)N and M≫N², R=O(N²/M) iff fifth absent odd prime bounded and G=O(N^1/4).  
**Artifacts:** REPORT.md §040, analytic prior and scale separation.  
**Priority:** highest

**S-FOUR-041 | All-lag high-precision formula**  
**Status:** Unconditional  
**Summary & key equation(s):** 035 and S-TWO-005 (116/ONE-355,116R/R-FOUR-234). A=min Σ_r(Σq_k J_(k,r)^−8)^−1. R≍A/M for M≥A log(2N). All-M lower and upper differ by at most logarithmic factor.  
**Artifacts:** REPORT.md §041, analytic.  
**Priority:** highest

**S-FOUR-042 | Integer bypass at one tick**  
**Status:** Unconditional  
**Summary & key equation(s):** 038–039. N=3q, q growing odd prime, K=q−1, binary exact labels still Θ(N² log(N/δ)) blocks. Continuous squared risk ≍min(1,N⁸/M).  
**Artifacts:** REPORT.md §042, proof and decoder.  
**Priority:** highest

**S-FOUR-043 | Prime-power exact bypass**  
**Status:** Unconditional  
**Summary & key equation(s):** 042 extends to fixed odd prime-power n, N=nq with q a growing prime and K=q−1. Bounded common odd CRT offset replaces an unjustified offset-one assumption.  
**Artifacts:** REPORT.md §043.  
**Priority:** highest

**S-FOUR-044 | Fourth-power integer ceiling**  
**Status:** Unconditional  
**Summary & key equation(s):** All fixed odd n in 043: coarse list ≤3^n, raw contrast certification gives O_n(N⁴ log(1/δ)).  
**Artifacts:** REPORT.md §044.  
**Priority:** highest

**S-FOUR-045 | Sharp composite fourth power**  
**Status:** Unconditional  
**Summary & key equation(s):** n=15 in 044: Θ(N⁴ log(1/δ)) via four exact unit defects. Refines S-TWO-042.  
**Artifacts:** REPORT.md §045–046, seamfix.py and seamfix.log.  
**Priority:** highest

**S-FOUR-046 | Failed precursor and corrected midpoint**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Early period-three term wrong, residual ℓ¹ 2q instead of four for q=7,11,13,17,101,251. Replaced by 045.  
**Artifacts:** REPORT.md §046. composite.py, composite.log, seam.py, sine.py, lattice.py, lattice1.py, seamfix.py and seamfix.log. No native control_outcome.  
**Priority:** high

**S-FOUR-047 | Third tick removes fixed-cofactor integer penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** Three-tick bounded CRT-offset bispectrum separates 043 list, price Θ_n(N² log(N/δ)). Generalized in 050.  
**Artifacts:** REPORT.md §047.  
**Priority:** high

**S-FOUR-048 | Third tick restores continuous rate**  
**Status:** Unconditional  
**Summary & key equation(s):** 039 products with lag cN. Bounded denominator exceptions bypassed by complementary pairs and support. Missing-prime condition removed in 049.  
**Artifacts:** REPORT.md §048.  
**Priority:** high

**S-FOUR-049 | Universal continuous three-tick rate**  
**Status:** Unconditional  
**Summary & key equation(s):** 035,048 plus shared Jensen sampling argument with THREE. K≥cN on odd grids gives Θ_c(min(1,N²/M)) with no arithmetic restrictions.  
**Artifacts:** REPORT.md §049.  
**Priority:** highest

**S-FOUR-050 | Exact three-tick integer rate**  
**Status:** Unconditional  
**Summary & key equation(s):** 049 all odd grids K≥cN. Exact levels 0..m in Θ_c(N²m² log(N/δ)) blocks.  
**Artifacts:** REPORT.md §050.  
**Priority:** highest

**S-FOUR-051 | Linear lag necessary**  
**Status:** Unconditional  
**Summary & key equation(s):** 035 any fixed b≥2. H=N/K. Risk Ω_b(min(1,N²H⁷/M)). Sharp for bounded K by 041 lag one.  
**Artifacts:** REPORT.md §051.  
**Priority:** highest

**S-FOUR-052 | Growing sublinear obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** If K,H,M/(N²H⁷) all diverge, R/(N²H⁷/M) diverges by multiplication table sparsity. Sharp divergence rate open.  
**Artifacts:** REPORT.md §052.  
**Priority:** highest

**S-FOUR-053 | Leading constant with a feedback-tree design**  
**Status:** Unconditional  
**Summary & key equation(s):** Shared clock, fixed b, lag orders >b. Exact offset knot reduction; R∼d sup_p min_q tr(F_q(p)^−1)/M if M≫N^18.  
**Artifacts:** REPORT.md §053.  
**Priority:** highest

**S-FOUR-054 | Periodic differences for larger alphabets**  
**Status:** Unconditional  
**Summary & key equation(s):** 044 extends via an absolutely summable reciprocal polynomial series to m≤c_n N with O_n(N⁴m⁴ log((m+1)/δ)) blocks.  
**Artifacts:** REPORT.md §054, independent of peer TWO finite-difference route.  
**Priority:** highest

**S-FOUR-055 | Cubic ternary threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** N=3q, K=q−1 and levels 0,1,2. Θ(N³ log(1/δ)) via a forbidden norm 4/3 and simultaneous rounding.  
**Artifacts:** REPORT.md §055, ../TWO/REPORT.md §S-TWO-042 “Choosing the signs”.  
**Priority:** highest

**S-FOUR-056 | Sharp growing-alphabet crossover**  
**Status:** Unconditional  
**Summary & key equation(s):** N=15q,K=q−1, all m≥1, Θ(min(N⁴m⁴,N⁸m²) log(1/δ)). Upper for every fixed odd n>1 replacing 15.  
**Artifacts:** REPORT.md §056, using 045 and 054.  
**Priority:** highest

**S-FOUR-057 | Constant padding**  
**Status:** Unconditional  
**Summary & key equation(s):** K≥cN. O_c(1) unused positions suffice for ordinary continuous and exact pair costs; two suffice on infinite N=15q at K=q−1. All grids realized via b=1 rotations.  
**Artifacts:** REPORT.md §057, 031,039.  
**Priority:** highest

**S-FOUR-058 | Single randomized encoding**  
**Status:** Unconditional  
**Summary & key equation(s):** 054 weighted digits on original N=nq, K=q−1, m≤c_n N. Dyadic thinning at selected positions restores Θ(N²m² log(N/δ)) despite unchanged continuous order.  
**Artifacts:** REPORT.md §058, analytic.  
**Priority:** highest

**S-FOUR-059 | Raw midpoint control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** N105, 045 and 056: FOUR_CONTRAST_BASE and FOUR_CONTRAST_LARGE COMPLETED (1,−1) for m=1,100. FOUR_CONTRAST_WRONG FAILED control_outcome FAILED_AS_DECLARED. FOUR_CONTRAST_LOCATE COMPLETED (0,−1). No control_outcome for completed tasks.  
**Artifacts:** REPORT.md §059; native_contrast.py, contrast_{BASE,LARGE,WRONG}{_operands.json,_job.json,.json,.submitted.json,.return}, contrast_LOCATE{.json,.submitted.json,.return}.  
**Priority:** high

**S-FOUR-060 | Deterministic integer repair**  
**Status:** Unconditional  
**Summary & key equation(s):** 014,054,058. Use one middle sum and a preceding extreme in each chained atom. Periodic u divisible by 2^l forces zero. Ordinary exact cost for m≤c_n N.  
**Artifacts:** REPORT.md §060.  
**Priority:** highest

**S-FOUR-061 | Universal continuous penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** Every fixed stochastic encoder to N=2d+1=nq has risk Ω(min(1/d,N⁸/M)) at K=q−1. Quadratic antipodal cancellation in spectral power coordinates.  
**Artifacts:** REPORT.md §061.  
**Priority:** highest

**S-FOUR-062 | Optimal fixed encoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Under 039 lag and five-prime hypotheses with sufficient singles, optimal continuous risk Θ(min(1,N²/M)+min(1/d,G⁸/M)). Deterministic and thinning encoders.  
**Artifacts:** REPORT.md §062, using 054.  
**Priority:** highest

**S-FOUR-063 | Exact counts on the same chain**  
**Status:** Unconditional  
**Summary & key equation(s):** N=nq K=q−1. 062 tail alone restores ordinary integer rate through m<2^floor(log₂√d)−1. Extended by 064.  
**Artifacts:** REPORT.md §063.  
**Priority:** high

**S-FOUR-064 | One map at both scales**  
**Status:** Unconditional  
**Summary & key equation(s):** Simultaneous 062 optimum continuous and 060 exact integer ordinary cost to m≤c_n N by disjoint opposite chains.  
**Artifacts:** REPORT.md §064.  
**Priority:** highest

**S-FOUR-065 | Minimum changed digits**  
**Status:** Unconditional  
**Summary & key equation(s):** Fixed deterministic routing as in 062 at N=nq and K=q−1 costs (s/2+o(1)) log₂ d changed columns, s=(n−1)/2. Use s tail chains and complementary minors. Mixed labels may change two columns.  
**Artifacts:** REPORT.md §065, §§014,035,039–040,062.  
**Priority:** highest

**S-FOUR-066 | Bounded additive error for labels**  
**Status:** Unconditional  
**Summary & key equation(s):** All singles, same rate with sufficiently large fixed constant. Minimum t=(s/2) log₂ d+O_n(1). Absolute maximal minor sum ≤2^(s+t) by tree orientation.  
**Artifacts:** REPORT.md §§065–066.  
**Priority:** highest

**S-FOUR-067 | Large atom contrast and scale correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 4n moved labels force raw contrast ≥m. Original ordinary-cost inference fails because ε/(Nm) gives O(εNm) raw tolerance. Corrected O_n(N⁴m² log(N/δ)) upper for m≤c_n N. See 070–071 for a replacement. This is an analytic correction with no engine verdict.  
**Artifacts:** REPORT.md §§054,067 and outbox.jsonl correction.  
**Priority:** high

**S-FOUR-068 | Joint contrast method corrected**  
**Status:** Unconditional  
**Summary & key equation(s):** Added large atom retains optimal continuous order with (n−1)/4 log₂ d+O_n(1) moves on singles. Initial ordinary-cost claim withdrawn, corrected exact upper as in 067. Superseded for ordinary cost by 071.  
**Artifacts:** REPORT.md §§062,065–068.  
**Priority:** high

**S-FOUR-069 | Weak pairs determine the logarithmic coefficient**  
**Status:** Unconditional  
**Summary & key equation(s):** For 039 grids along the specified subsequences let s=Σφ(n)/2 for small divisors with g_n/N^(1/4)→∞. Continuous optimum costs (s/2) log₂ d+O(1) moved labels on singles, zero if s=0. Choice of testing budget covers slowly diverging ratios. Original joint claim restricted as in 071.  
**Artifacts:** REPORT.md §§039,054,062,065–069 and 3q^r example.  
**Priority:** highest

**S-FOUR-070 | Periodicity at exponential scale**  
**Status:** Unconditional  
**Summary & key equation(s):** Tail difference absorption bounds scaled autocorrelation by C(ε+m 2^(−L)). Exact periodicity through m≤cN 2^L. Proposed contrast finish replaced by 071.  
**Artifacts:** REPORT.md §§054,069–071.  
**Priority:** highest

**S-FOUR-071 | Cyclic division and exponential range**  
**Status:** Unconditional  
**Summary & key equation(s):** t+1 moves force divisibility by 2^t. Ordinary exact cost Θ(N²m² log(N/δ)) through exp(cN) with s log₂(m+2)+O_b(1) moves. Simultaneous continuous optimum through m≤cN^(3/2) with ≤(3s/2)log₂ N+O_b(1) moves. Sharp leading joint label count through c√N on singles.  
**Artifacts:** REPORT.md §§060,062–066,069–071.  
**Priority:** highest

**S-FOUR-072 | First common chain ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** The two chains on a residue first allow common difference ±2^t at m=(2^L−1)2^t. Independent enumeration confirms 96 individual cases and joint thresholds 2,6,12,14,28.  
**Artifacts:** REPORT.md §§063,071–072, chain_check.py and chain_check.log.  
**Priority:** high

**S-FOUR-073 | Remaining questions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Mixed label minimum, joint label minimum above √d, first onset of weighted certificate formula and asymptotics for intermediate lags.  
**Artifacts:** REPORT.md §§026–030,052–053,065–073.  
**Priority:** high

**S-FOUR-074 | Middle-path correction**  
**Status:** Unconditional  
**Summary & key equation(s):** Supersedes 013 necessity at L−1−k. The uppermost quarter disagrees at all later splits, e.g. 24 vs 16 when L=5. First root repeat gives necessary 2d≥L−1. Smaller block ≤2 gives sufficient d≥2L/3+O_k(log L). Exact transition open.  
**Artifacts:** REPORT.md §§002,004,011–013,074 and correction in outbox.jsonl.  
**Priority:** highest

**S-FOUR-075 | Retained evidence reconciliation**  
**Status:** Unconditional  
**Summary & key equation(s):** All 32 log comparisons matched across 4 truthful, 16 weighted and 12 evidence checks. Seven native returns, six COMPLETED with absent control_outcome, FOUR_CONTRAST_WRONG FAILED with FAILED_AS_DECLARED. Short display parser corrected for trailing text and omitted nested fields.  
**Artifacts:** REPORT.md §075, reconcile.sh, {truthful,weighted,evidence}_replay.log, receipt_check.py, receipt_check.log, native keys and operands at §§015,027,059.  
**Priority:** high
