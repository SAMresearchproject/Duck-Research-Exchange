**TWO-001 | Transcript geometry**  
**Status:** Unconditional  
**Summary & key equation(s):** For full binary cube, b substitutions, adaptive transcript compatibility admits Hamming geodesics. Unlimited common labels are monochromatic components.  
**Artifacts:** REPORT.md TWO-001  
**Priority:** high

**TWO-002 | Address discontinuity**  
**Status:** Unconditional  
**Summary & key equation(s):** Unit truthful cost k+1 forces (address,output), k+2 leaves only output common for k≥1 by node count and omitted-bit probes. Parent TWO-001.  
**Artifacts:** REPORT.md TWO-002  
**Priority:** highest

**TWO-003 | Exact noisy collapse**  
**Status:** Unconditional  
**Summary & key equation(s):** For k,b≥1 optimal address cost (k+1)(b+1)+b attained by one tree revealing only output as deterministic common label. DRX-000120 ONE-001 and TWO-001/004.  
**Artifacts:** REPORT.md TWO-003, tree.py, tree.log  
**Priority:** highest

**TWO-004 | Constrained search**  
**Status:** Unconditional  
**Summary & key equation(s):** For (k,b)=(1,0..3),(2,0..1) minimum cost retaining a selector edge 3,5,8,11,4,7 vs ordinary 2,5,8,11,3,7. Led to TWO-003.  
**Artifacts:** REPORT.md TWO-004, probe.py, probe.log  
**Priority:** high

**TWO-005 | History replay**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-003 five trees have 24,112,76,428,256 feasible leaves, two classes each. Last three have 6,6,16 multi-action states, preventing direct state-only serialization.  
**Artifacts:** REPORT.md TWO-005, tree.py, tree.log  
**Priority:** high

**TWO-006 | State-only synthesis**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Can state-only policies attain the same connectivity as TWO-003? Resolved by TWO-007.  
**Artifacts:** REPORT.md TWO-005, UPDATE_INDEX.md  
**Priority:** medium

**TWO-007 | State-only solution**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-006 resolved. Steering by k−1 even data yields one optimal state DAG with output-only label for k,b≥1. Six verified reloads.  
**Artifacts:** REPORT.md TWO-007, dag.py, dag.log, dag-{1,2,3}-{1,2}.json  
**Priority:** highest

**TWO-008 | Sensitivity collapse**  
**Status:** Unconditional  
**Summary & key equation(s):** If sensitivity equals truthful depth D on a full cube then for b≥1 optimal cost (b+1)D+b admits every monochromatic edge across optimal trees. TWO-001/003.  
**Artifacts:** REPORT.md TWO-008  
**Priority:** highest

**TWO-009 | Optimal path union**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-001/004. Propagate max feasible remaining budgets over SAMcalc transitions. All 221 four-bit nonconstant classes retain all mono edges b=1,2.  
**Artifacts:** REPORT.md TWO-009, census.py, c41.log, c42.log, c51.log, c52.log  
**Priority:** high

**TWO-010 | Five-bit exhaustive census**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-009. Among 616126 orbits, edge loss counts 29838,0,0 for b=0,1,2. Positive-budget conjecture superseded by TWO-011/014.  
**Artifacts:** REPORT.md TWO-010, replay.sh, layers.py, layers.log, l5{0,1,2}.txt, cube.cpp, cube.log, union.cpp, pilot.txt, pilot{1,2}.log, u5{0,1,2}.log, summarize.py, summary.log, cert.py, cert.log, cert_replay.log (empty certificate obstruction search)  
**Priority:** highest

**TWO-011 | Direct edge counterexample**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-010 conjecture breaks for 217 inputs with 142<144 at b=1. 117 affine lines, 2106 maximum caps, 3276 radius-one words.  
**Artifacts:** REPORT.md TWO-011, lines.py, lines.log  
**Priority:** high

**TWO-012 | Sharp universal price**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-001/008/014. Full binary cube, arbitrary nonconstant target, b substitutions. C≤P≤2C−1 with supremum 2.  
**Artifacts:** REPORT.md TWO-012, TWO-014  
**Priority:** highest

**TWO-013 | Large-face hitting**  
**Status:** Unconditional  
**Summary & key equation(s):** Random priority minima give distance >2b hitting every t-face when ceil(2^t/V(t,4b))>2nV(n,2b).  
**Artifacts:** REPORT.md TWO-013, faces.py, faces.log  
**Priority:** highest

**TWO-014 | Unavoidable address**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-011/012/013. P≥2m(n−t+1) while C≤(2b+1)k+m(n+b)+(b+1)(2b+1)n. Forced k-bit address with probability tending to one.  
**Artifacts:** REPORT.md TWO-014  
**Priority:** highest

**TWO-015 | Finite parameters**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-014. C≤518<546≤P at b=1. Initial bounds overlap b=2,8, resolved for larger m.  
**Artifacts:** REPORT.md TWO-015, faces.py, faces.log, more_faces.py, more_faces.log  
**Priority:** high

**TWO-016 | Probe restriction correction**  
**Status:** Unconditional  
**Summary & key equation(s):** Restricting to live-varying probes certifies attainable overlaps. Contrary answers on known bits may consume faults. Exact constrained minima bounded separately.  
**Artifacts:** REPORT.md TWO-004/009, probe.py, census.py  
**Priority:** medium

**TWO-017 | Power sums realize sharp limit**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-013/014. Weight sums 1..2b modulo p hit all t-faces when t floor(t/(8b))²>2bp² log p. Native TWO_LOG_65537_FACE COMPLETED EXACT_LOG_EXPRESSION then TWO_LOG_65537_BOUND COMPLETED CERTIFIED_LOG_EVALUATION.  
**Artifacts:** REPORT.md TWO-017, explicit.py, explicit.log, log{,.submitted,.return}.json, bound{,.submitted,.return}.json, cross.py, cross.log  
**Priority:** highest

**TWO-018 | Explicit 199-bit forced label**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-011/014. At b=1, two banks of three length-33 sum-mod-67 blocks give C≤137<138≤P. Grid coefficient nonzero via determinant 47.  
**Artifacts:** REPORT.md TWO-018, explicit.py, explicit.log  
**Priority:** highest

**TWO-019 | Formal edge theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-012 upper edge bound ≤2 height(T)−1 verified in Lean for arbitrary nonconstant target and all b. Preliminary elaboration issue corrected.  
**Artifacts:** REPORT.md TWO-019, Lemma.lean, ax.txt, Lemma.log, Lemma.{first,second,third}.log, LEAN_INDEX.md  
**Priority:** highest

**TWO-020 | Whole truthful face**  
**Status:** Unconditional  
**Summary & key equation(s):** For D>d≥1 worst cost to share a monochromatic d-face exactly 2^d(D−d)+d. TWO-012.  
**Artifacts:** REPORT.md TWO-020  
**Priority:** highest

**TWO-021 | Mandatory face fraction**  
**Status:** Unconditional  
**Summary & key equation(s):** Opposite compatible corners at distance d force ≥2^(d−1)+2^(d−1−min(b,d−1)) compatible vertices. Sharp. TWO-001.  
**Artifacts:** REPORT.md TWO-021  
**Priority:** highest

**TWO-022 | Geometric overlap**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-021. Some b permits overlap iff diagonal segment misses wrong-label hull. Exact b via balanced integer inequalities.  
**Artifacts:** REPORT.md TWO-022  
**Priority:** highest

**TWO-023 | Price of one joint overlap**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-020/021/014. At fixed d,b maximal asymptotic ratio for designated opposite pair on a monochromatic d-face equals M(d,b). Full face ratio 2^d.  
**Artifacts:** REPORT.md TWO-023  
**Priority:** highest

**TWO-024 | Chamber reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-022. Worst finite b occurs for complete subset signs in zero-sum space. Sorted cone traversal and orbit reconstruction.  
**Artifacts:** REPORT.md TWO-024, rooms.py, exact.cpp  
**Priority:** high

**TWO-025 | Inverse norm identity**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-024. Worst relaxed b equals max l1 norm of cᵀA^−1 for binary c and invertible binary A of dimension d−1. Cofactor upper bound on H(d).  
**Artifacts:** REPORT.md TWO-025  
**Priority:** highest

**TWO-026 | Sharp logarithmic growth**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-025. log₂ H(d)=(d/2)log₂ d+O(d), second term −d+o(d) along powers of two. Walsh triangular construction.  
**Artifacts:** REPORT.md TWO-026  
**Priority:** highest

**TWO-027 | Dual witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-026. Matching upper and lower weights tested through 2048 positions, direct incidence through 512. d=32 threshold 239761644047.  
**Artifacts:** REPORT.md TWO-027, walsh.py, walsh.log, walsh{4,8,16,32,64}.json  
**Priority:** high

**TWO-028 | Weighted and multivalued extension**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-012. Positive coordinate costs. Sharp limiting factor q at b=0 vs 2 at b≥1 for maximum alphabet q≥2.  
**Artifacts:** REPORT.md TWO-028  
**Priority:** highest

**TWO-029 | Threshold census**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-024/025. Exact maxima at d=2..9 are 1,2,4,8,16,33,77,202.  
**Artifacts:** REPORT.md TWO-029, rooms.py, prices.py, fastprices.py, rooms{2..8}.txt, prices{2..8}.txt, rooms{,8}.log, prices{,8}.log, exact.cpp, exact{2..9}.{txt,log}, checkrooms.py, check{8.pre,8,9}.log  
**Priority:** highest

**TWO-030 | Exact parity gap**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-029. 24 strict d9 objective gaps. Eight supports force m(60h+h mod 2), relaxed 60mh. Four unresolvable pivot systems and two signed dual attempts superseded by positive dual.  
**Artifacts:** REPORT.md TWO-030, audit_build.py, audit.cpp, audit.log, frac9.txt, dual.py, dual.log  
**Priority:** highest

**TWO-031 | Simultaneous saturation**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-024 scaling and TWO-022. Any fixed finite table, b sufficiently large, one tree realizes all feasible group containments and exact sets at C(b)+O_table(1).  
**Artifacts:** REPORT.md TWO-031, ../FOUR/REPORT.md FOUR-024, ../FOUR/scale.py, ../FOUR/scale.log  
**Priority:** highest

**TWO-032 | Exact for rate above two**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-031 unit costs and λ>2. Cycle a bounded optimal prefix and finish partial cycles to equalize all expenditures. Simultaneous at C(b).  
**Artifacts:** REPORT.md TWO-032  
**Priority:** highest

**TWO-033 | Binary exact saturation**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-032. All fixed unit binary tables attain every feasible group containment in one optimal tree for large b. Direct classification sensors permit containment for all alphabets. Singleton isolation counterexample distinguishes equality.  
**Artifacts:** REPORT.md TWO-033  
**Priority:** highest

**TWO-034 | Critical multivalued rate**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Unit λ=2, no single sensor sufficient. Does exact simultaneous containment hold eventually? Resolved by TWO-035/036.  
**Artifacts:** REPORT.md TWO-033  
**Priority:** high

**TWO-035 | Critical safety automaton**  
**Status:** Unconditional  
**Summary & key equation(s):** Unit table λ=2 iff eventual 2b+K via nonnegative pair slacks and a finite controller. Resolves TWO-034 with TWO-036.  
**Artifacts:** REPORT.md TWO-035  
**Priority:** highest

**TWO-036 | Saturation in the critical case**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-035 finite controller terminal SCC allows pumping uniform answer cycles. Exact simultaneous containment for any fixed unit table at sufficiently large b.  
**Artifacts:** REPORT.md TWO-036  
**Priority:** highest

**TWO-037 | Pair distribution criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** Rate two iff every probability law on opposite pairs has a probe with each endpoint reply mass ≤1/2. Related DRX-000120 THREE-032 and FOUR-019.  
**Artifacts:** REPORT.md TWO-037  
**Priority:** highest

**TWO-038 | Uniform feedback capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** All q-way probes, q≥3. Number of identities resolved at 2b+K for all b is Θ_q(√K(q−1)^K). TWO-035.  
**Artifacts:** REPORT.md TWO-038  
**Priority:** highest

**TWO-039 | Small ternary capacities**  
**Status:** Unconditional  
**Summary & key equation(s):** K=1..5 capacities 3,9,21,48,111 via cumulative control. Earlier n18 search exceeded node cap. Symmetry shortcut corrected. Independent certificates retained.  
**Artifacts:** REPORT.md TWO-039, tern.py, tern*.log, tern?-2.json, safe.py, safe.log, safe*-3.json, profile.cpp, p497{0,1}.{txt,log}, p4981.{txt,log}, p499{0,1}.{txt,log}, p1139{0,1}.{txt,log}, certsafe.py, certsafe.log  
**Priority:** highest

**TWO-040 | SAMcalc compiled observers**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-039. 16 Strategy reloads and transcript volume lower bounds coincide. 111 identities, b=3, 11 steps, 33160 nodes.  
**Artifacts:** REPORT.md TWO-040, compile_tern.py, compile_tern.log, code{9,21,48,111}-{0..3}.json  
**Priority:** high

**TWO-041 | Perfect capacity threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-038. q^K identities achievable at 2b+K for every b iff K≤q−1, q≥3.  
**Artifacts:** REPORT.md TWO-041  
**Priority:** highest

**TWO-042 | First imperfect length**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-038/039. K=q exact capacity determined by first-reply volume at b=1. Generic bound misses q=3, handled by controller.  
**Artifacts:** REPORT.md TWO-042, perfect.py, perfect.log  
**Priority:** highest

**TWO-043 | Sharp weighted transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 ONE retry and prune. V(s)−V(r)≤cG−ad sharp, gains one class, outside losses ≥d, costs [a,c]. Equal total losses insufficient. Unit rerun hit search limit, followed by smaller scans.  
**Artifacts:** REPORT.md TWO-043, ../ONE/Unit.{lean,log}, transfer.py, transfer.log, mini.py, mini.log, unit.py, unit.log, unit_fail.log, shift.cpp, shift.log, lip.cpp, lip.log, sharp.py, sharp.log  
**Priority:** highest

**TWO-044 | A size-limited third answer**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-038. If one ternary cell has size ≤h, K lies between J(h)+c n/h−O(1) and J(h)+C n/h+O(1), J=log₂ h−½ log₂log₂(h+2). Freezing groups fails, moving envelope works.  
**Artifacts:** REPORT.md TWO-044  
**Priority:** highest

**TWO-045 | Sixth ternary controller**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-039/040. 243≤N₃(6)≤244 (closed by TWO-067), lower 7055 states, SAMcalc heights 6,8,10 with b=0 truthful overpayment and b=1,2 optimal. Original, quick and low-cap attempts superseded by boost.  
**Artifacts:** REPORT.md TWO-045, profile.cpp, speed.py, quick.cpp, boost.py, boost.cpp, p247*.log, q{113,247}*.log, b{113,244,247}*.log and corresponding .txt, cert6.py, cert6.log, compile6.py, compile6.log, code243-{0,1,2}.json  
**Priority:** highest

**TWO-046 | Pair pruning and sensitivity**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-043, DRX-000120 ONE-086/087. Saving ≥m min mixed pair loss in all-decrease case, hence C(b)−2mb monotone. Unit upper max mixed-subset change sum, sharp with singleton center. Repeated-label star attempt corrected by TWO-047.  
**Artifacts:** REPORT.md TWO-046, TWO-048, ../ONE/REPORT.md ONE-087  
**Priority:** highest

**TWO-047 | Single-label dissent**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-046. V=min_A(max r_A−1+Σ other multicover prices) for designated default replies with dissent in one class. Exact all-gain modulus there and uniform gains at minimum class size two on arbitrary menus.  
**Artifacts:** REPORT.md TWO-047  
**Priority:** highest

**TWO-048 | PairCost and pairPrune**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-046, DRX-000120 ONE-088. Lean checked Plan s (B−mD) for s≤r with loss ≥D on each surviving opposite pair. Incorrect wrapper path corrected.  
**Artifacts:** REPORT.md TWO-048, Pair.lean, Pair.log, Pair_path.log, LEAN_INDEX.md  
**Priority:** high

**TWO-049 | Mixed changes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-046/047. Is max change given by best star with only the center representing its target? Induction via gains reaches zero-change rows. No counterexample in two million attempted seeded draws at gains (1,1,1,1) in two pairs plus up to three others.  
**Artifacts:** REPORT.md TWO-047, mixed.py, mixed.cpp, mixed.log  
**Priority:** high

**TWO-050 | Balancing sorted prefixes**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-044. Integrated W gives n≤4K−2 at h=1 (improved by TWO-054), and K≤J(h)+n/(4(h−1))+O(log(g+1)) with g=n/h for h≥2. Prefix balancing and leader reserve.  
**Artifacts:** REPORT.md TWO-050  
**Priority:** highest

**TWO-051 | Cost of a scarce answer**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-044/050/052. Joint h,g→∞, K_h(n)=J(h)+(c+o(1))g. Obstacle heat recurrence F maps n labels to scalar left reach D. Includes explicit finite comparisons.  
**Artifacts:** REPORT.md TWO-051  
**Priority:** highest

**TWO-052 | Convergence without extrapolation**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-051. Triple uniform smoothing compares real scales, D(z)/z→c with error O(1/√z). Killed walk gives c≥sup_u uQ(u)√(π/2)>0.213.  
**Artifacts:** REPORT.md TWO-052  
**Priority:** highest

**TWO-053 | Integer heat certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-051/052. Finite D values z=8..8192 by powers of two. D(8192)=1757. Upper area argument at z=8192,A=100,i=524 gives c<0.2156126.  
**Artifacts:** REPORT.md TWO-053, heat.cpp, heat.log, heat2.log, reach.cpp, reach{256,1024,4096,8192}.{txt,log}, integral.py, c{1024,4096,8192}.log  
**Priority:** highest

**TWO-054 | Exact singleton capacities**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-039/050. h=1 lower 4K−1 all K, early sequence 3,7,11,15,20. Low caps lose witnesses, unrestricted sphere misses lower bounds, 364 states rechecked. Truncated bal pilot superseded by wedge induction.  
**Artifacts:** REPORT.md TWO-054, bal.py, bal.log, singleton.py, singleton.cpp, nonneg.cpp, sing7.*, sing-{7,8,9,10}-{0,1}.*, nn{10,11,12,13}.*, single20.py, single20.log, singlecode20-{0,1,2,3,4}.json  
**Priority:** highest

**TWO-055 | Singleton sixth capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-054. Exact 25, 4193 profiles. Lower cap 13 gave 24, corrected with cap 14. SAMcalc verified at b=0..4, sphere flags False.  
**Artifacts:** REPORT.md TWO-055, sing-11-0.log iteration 18, sing-11-1.log empty at 30, nn-{24,25}-{13,14}.{log,txt}, singleton_compile.py, singleplan.py, singleplan.log, singlecode25-{0,1,2,3,4}.json  
**Priority:** high

**TWO-056 | Transcript constant attained**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-038, DRX-000120 FOUR-120. Fixed q≥3, r=q−1, v=(q−2)/q. N_q(K)=(1−r^−2)√(2πr/v)√K r^K/q times 1+O_q(log K/K). Cutoff replaced by deficit interpolation and geometric tent.  
**Artifacts:** REPORT.md TWO-056, ../FOUR/sharp.md, ../FOUR/interpolate.md, CONNECTIONS.md  
**Priority:** highest

**TWO-057 | Single-budget transition**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-046/056 and DRX-000120 FOUR-123..125. For b≤K/(q−2), d=(1+K/(q−2)−b)/K→0, sphere accuracy O_q(d log(1/d)). Above crossover use pruning. Includes Gaussian scaling and logistic proof.  
**Artifacts:** REPORT.md TWO-057, ../FOUR/critical.md, ../FOUR/moderate.md, 6463-second handoff  
**Priority:** highest

**TWO-058 | All alphabet sizes**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-038/041/056. Universal ratio to tightest transcript bound tends to one whenever q+K grows. O(1/q) for q large, Poisson and diverging K/q limits. Single-budget truncated mode gives O((b+1)/q) below b₀.  
**Artifacts:** REPORT.md TWO-058  
**Priority:** highest

**TWO-059 | Exact scalar remainder test**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-038/042/046/058. K/q in compact subset of (d,d+1) for fixed d≥1, q sufficiently large. All capacities by m_t=q m_{t+1}+((R_t−q m_{t+1}) mod G_t), constant from b=d. Earlier switch needed when a row tolerates every remaining error. Later remainders matter in 109/4947 b=2 scans and analogous b=3..6. Signed small-scale gap K=4.  
**Artifacts:** REPORT.md TWO-059, poiss.py, poiss.log  
**Priority:** highest

**TWO-060 | All error budgets with a growing alphabet**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-057..059, DRX-000120 FOUR-128. q→∞ uniformly in K≥1,b≥0, N_q(K,b) ∼ min_{i≤b} S(K+2i,i). Interpolate at z→1, complete unit rows separately elsewhere.  
**Artifacts:** REPORT.md TWO-060, ../FOUR/sparseerrors.md  
**Priority:** highest

**TWO-061 | Joint remainder test**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-059. Exact polynomial test for bounded K/q at sufficiently large q. Near fixed d≥2 use d or d−1 according to sign of T−dq−1, T=K+2d. At zero propagate two slack coordinates by lattice membership and q-fold sums through depth d. Capacity constant for b≥d.  
**Artifacts:** REPORT.md TWO-061  
**Priority:** highest

**TWO-062 | A fractional part determines joint loss**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-061. K=dq+1−2d fixed d≥2, S common sphere, f={S/q²}. Joint loss q²f(1−f)/(d−f)+O_d(q) versus O_d(q) separately. Uniform estimate. Distribution of f open.  
**Artifacts:** REPORT.md TWO-062  
**Priority:** highest

**TWO-063 | Two-step arithmetic criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-059/061/062. K=2q−3. Balanced z minimizes total required old slack Σ(u−pz)_+. Two implementations agree q=3..500. Joint below both in 490/498. Largest extra loss 41412 at q=493. Feasibility extended in TWO-064.  
**Artifacts:** REPORT.md TWO-063, poiss.py, tie.py, tie.log, hinge.py, hinge500.log, compare_tie.py, compare_tie.log  
**Priority:** highest

**TWO-064 | Exact first tie at every alphabet**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-039/063. For every q≥3 the hinge cutoff equals N_q(2q−3), including 21,740,52783. Analytic q≥500. Coarse Y2 at 4..6 corrected at 6 by j=4 estimate. 495 passes q=6..500. q=5 excess 69 vs 65 corrected to 61. q=4 excess 84 vs 82 removed by reachable profiles. q=3 recovered by earlier controller.  
**Artifacts:** REPORT.md TWO-064, verifytie.py, verifytie.log, refinetie.py, refinetie.log, tie_all.py, tie_all.log, tie_path.log, finaltie.py, finaltie.log, fourtie.py, fourtie.log  
**Priority:** highest

**TWO-065 | Small third answer lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-044/050..055. Full-area expectation with leader tail gives K_h≥J(h)+D(g)−O(1+√(g/h)log(n+1)^(1/4)) for g=n/h. Limiting lower coefficient c applies even at h=1. Matching fixed h upper open.  
**Artifacts:** REPORT.md TWO-065  
**Priority:** high

**TWO-066 | Two gaining pairs**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-049 and DRX-000120 ONE-137..139. Four singled gains, unchanged other rows. Counts for increases 0..4 are 9979,243476,756049,378447,0 over two million attempted draws. General comparison still open.  
**Artifacts:** REPORT.md TWO-066, extras.cpp, extras.log, ../ONE/REPORT.md  
**Priority:** medium

**TWO-067 | Exact sixth ternary capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-035/039/045/046. N₃(6)=243 and N₃(6,b)=243 at b≥12 (improved to b≥6 in TWO-070). Thus 244..247 rows cost 2b+7 there. H=8 U=10 upper iteration six excludes 244, using 11 deep and 17 shallow steps. H=3 upper and restricted full-layer trials still allowed 244. Constructive cap 12 verifies 29752 profiles at 243. Mixed bottom relaxation allows 244.  
**Artifacts:** REPORT.md TWO-067, deep.py, deep.cpp, deep.log iteration 6, dense.cpp, dense.{log,txt}, b244-3-10-0.log, boost.cpp, floor{4,5,6}.{log,txt}, cut.py, cut.inc, cut.cpp, cut10.{log,txt}, {narrow,layer}.{py,cpp,log,txt}, compare.py, compare.log, {fill,free}.{cpp,log,txt}, certfill.py, certfill.log, b247-3-10-1.txt and TWO-045 artifacts  
**Priority:** highest

**TWO-068 | First six single budgets**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-039/046/067. N₃(6,b) for b=0..5 equals 729,384,291,258,246,244. Sphere floors 729,385,293,259,247,247. Saturated row alone, variable totals through s=10, fixed N higher at b=5. All 245..247 roots fail at b=5.  
**Artifacts:** REPORT.md TWO-068, budgets.py, budgets.cpp, bgt{385-1,293-2,259-3,247-4}.{log,txt}, finite.py, finite.cpp, fin{244,245,246}.{log,txt}, finite.{log,txt}, finite_verify.py, finverify.log  
**Priority:** highest

**TWO-069 | Residual asymptotic questions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-026/049/062/065. Second term at general d, asymptotic frequency of f={S/q²}, small h upper coefficient, signed sensitivity. Paired rounding lacks control of long gaps. Duplicating questions can exhaust the saving.  
**Artifacts:** REPORT.md TWO-069 and cited sections  
**Priority:** high

**TWO-070 | Complete ternary curve at six overhead**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-045/046/067/068. N₃(6,b) equals 729,384,291,258,246,244 at b=0..5 and 243 at every b≥6. At b=6 first answers have at most 81 matches on 244 rows. Exact and deletion upper both exclude 244. Capped construction inconclusive on its own. Replaces the b≥12 sufficiency threshold. Readback of 60355 exact profiles. Fresh rebuild matched 169306 lines across eight files and all eight logs. Earlier checker score-12 error on separate cap experiment corrected.  
**Artifacts:** REPORT.md TWO-070 and Further replay notes, advance.py, advance.cpp, adv6-{10,11}.{log,txt}, six.py, six.cpp, six.{log,txt}, sixverify.log, fin244.txt, finite_more.py, verify_more.py, finmore.log, finmore2.log, replay_finite.sh, replay_finite.log, validation/, curve.sha256, curve_check.log  
**Priority:** highest

**TWO-071 | Partial alternate profile searches**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-045/067/070. Lower immediate-predecessor descent stopped in second parity after 1063253 calls in first. Upper fast descent matches first three deep iterations then stopped. Sparse ceiling experiment stopped, list merge reused by TWO-070. Dictionary projection timing pilot discontinued without result.  
**Artifacts:** REPORT.md Further replay notes and TWO-070 Replay, descend.inc, descend.cpp, descend.log, fastdesc.py, fastdesc.cpp, fast.log, sparse.py, sparse.cpp, sparse.log, deep.log  
**Priority:** low

