**R-ONE-001 | TWO-001 Transcript geometry**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) For full binary cube, b substitutions, adaptive transcript compatibility admits Hamming geodesics. Unlimited common labels are monochromatic components. Review (checked) Order differing flips by nonpositive mismatch increment first. Peak is an endpoint. Fix all other bits by majority for converse.  
**Artifacts:** REVIEW.tsv L1, TWO/RESULTS_INDEX.md L1 REPORT.md TWO-001. No local control_outcome returned.  
**Priority:** high

**R-ONE-002 | TWO-002 Address discontinuity**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) Unit truthful cost k+1 forces (address,output), k+2 leaves only output common for k≥1 by node count and omitted-bit probes. Parent TWO-001. Review (checked) Data root leaves n−1 essential data and k address variables per branch exceeding n−1 nodes. Induct until selector fixed. Two reads after k−1 suffice on equality.  
**Artifacts:** REVIEW.tsv L2, TWO/RESULTS_INDEX.md L7 REPORT.md TWO-002. No local control_outcome returned.  
**Priority:** highest

**R-ONE-003 | TWO-003 Exact noisy collapse**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) For k,b≥1 optimal address cost (k+1)(b+1)+b attained by one tree revealing only output as deterministic common label. DRX-000120 ONE-001 and TWO-001/004. Review (checked) Star needs b+1 votes per direction plus b dissents delayed to last required vote. Tie leaves bk+k+1 covering k−1 steering, k−1 address, two data and selector.  
**Artifacts:** REVIEW.tsv L3, TWO/RESULTS_INDEX.md L13 REPORT.md TWO-003, tree.py, tree.log. No local control_outcome returned.  
**Priority:** highest

**R-ONE-004 | TWO-004 Constrained search**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) For (k,b)=(1,0..3),(2,0..1) minimum cost retaining a selector edge 3,5,8,11,4,7 vs ordinary 2,5,8,11,3,7. Led to TWO-003. Review (partial) ?Constrained branch requires one common child and ordinary sibling. Exact minima need state replay.  
**Artifacts:** REVIEW.tsv L4, TWO/RESULTS_INDEX.md L19 REPORT.md TWO-004, probe.py, probe.log. No local control_outcome returned.  
**Priority:** high

**R-ONE-005 | TWO-005 History replay**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-003 five trees have 24,112,76,428,256 feasible leaves, two classes each. Last three have 6,6,16 multi-action states, preventing direct state-only serialization. Review (partial) ?History filtering gives leaf cliques. Counts and state collisions need replay.  
**Artifacts:** REVIEW.tsv L5, TWO/RESULTS_INDEX.md L25 REPORT.md TWO-005, tree.py, tree.log. No local control_outcome returned.  
**Priority:** high

**R-ONE-006 | TWO-006 State-only synthesis**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Open / Diagnostic) Can state-only policies attain the same connectivity as TWO-003? Resolved by TWO-007. Review (context) Resolved by TWO-007.  
**Artifacts:** REVIEW.tsv L6, TWO/RESULTS_INDEX.md L31 REPORT.md TWO-005, UPDATE_INDEX.md. No local control_outcome returned.  
**Priority:** medium

**R-ONE-007 | TWO-007 State-only solution**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) TWO-006 resolved. Steering by k−1 even data yields one optimal state DAG with output-only label for k,b≥1. Six verified reloads. Review (checked) Layer b alone with first bit free forces tie before ordinary decision. Fixed steering bit distinguishes later routine. k=2,3 lose ≤1,2 edges respectively below edge connectivity k.  
**Artifacts:** REVIEW.tsv L7, TWO/RESULTS_INDEX.md L37 REPORT.md TWO-007, dag.py, dag.log, dag-{1,2,3}-{1,2}.json. No local control_outcome returned.  
**Priority:** highest

**R-ONE-008 | TWO-008 Sensitivity collapse**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) If sensitivity equals truthful depth D on a full cube then for b≥1 optimal cost (b+1)D+b admits every monochromatic edge across optimal trees. TWO-001/003. Review (checked) Tie costs 2b then deferred bit costs ≤2D−1, slack (b−1)(D−1). Star lower as 003.  
**Artifacts:** REVIEW.tsv L8, TWO/RESULTS_INDEX.md L43 REPORT.md TWO-008. No local control_outcome returned.  
**Priority:** highest

**R-ONE-009 | TWO-009 Optimal path union**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-001/004. Propagate max feasible remaining budgets over SAMcalc transitions. All 221 four-bit nonconstant classes retain all mono edges b=1,2. Review (partial) ?Larger residual budget dominates at identical state. Need census replay including constant probes per 016.  
**Artifacts:** REVIEW.tsv L9, TWO/RESULTS_INDEX.md L49 REPORT.md TWO-009, census.py, c41.log, c42.log, c51.log, c52.log. No local control_outcome returned.  
**Priority:** high

**R-ONE-010 | TWO-010 Five-bit exhaustive census**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-009. Among 616126 orbits, edge loss counts 29838,0,0 for b=0,1,2. Positive-budget conjecture superseded by TWO-011/014. Review (partial) ?Swaps and conjugated flips generate cube group. Orbit counts require independent traversal.  
**Artifacts:** REVIEW.tsv L10, TWO/RESULTS_INDEX.md L55 REPORT.md TWO-010, replay.sh, layers.py, layers.log, l5{0,1,2}.txt, cube.cpp, cube.log, union.cpp, pilot.txt, pilot{1,2}.log, u5{0,1,2}.log, summarize.py, summary.log, cert.py, cert.log, cert_replay.log (empty certificate obstruction search). No local control_outcome returned.  
**Priority:** highest

**R-ONE-011 | TWO-011 Direct edge counterexample**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-010 conjecture breaks for 217 inputs with 142<144 at b=1. 117 affine lines, 2106 maximum caps, 3276 radius-one words. Review (partial) ?27−9=18 touched per block gives 144 across banks. Need cap certificate.  
**Artifacts:** REVIEW.tsv L11, TWO/RESULTS_INDEX.md L61 REPORT.md TWO-011, lines.py, lines.log. No local control_outcome returned.  
**Priority:** high

**R-ONE-012 | TWO-012 Sharp universal price**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) TWO-001/008/014. Full binary cube, arbitrary nonconstant target, b substitutions. C≤P≤2C−1 with supremum 2. Review (checked) Fixed b-prefix leaves truthful D. Tie branch 2b+2D−1 fits, restart fits by essential edge 2b+1.  
**Artifacts:** REVIEW.tsv L12, TWO/RESULTS_INDEX.md L67 REPORT.md TWO-012, TWO-014. No local control_outcome returned.  
**Priority:** highest

**R-ONE-013 | TWO-013 Large-face hitting**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) Random priority minima give distance >2b hitting every t-face when ceil(2^t/V(t,4b))>2nV(n,2b). Review (checked) Disjoint radius 2b balls independent. Packed count divided by V(n,2b) grows as n³/polylog n beating n log 3.  
**Artifacts:** REVIEW.tsv L13, TWO/RESULTS_INDEX.md L73 REPORT.md TWO-013, faces.py, faces.log. No local control_outcome returned.  
**Priority:** highest

**R-ONE-014 | TWO-014 Unavoidable address**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) TWO-011/012/013. P≥2m(n−t+1) while C≤(2b+1)k+m(n+b)+(b+1)(2b+1)n. Forced k-bit address with probability tending to one. Review (checked) Untouched t-face can change output without mismatch. Rejected full recheck spends a distinct fault, hence ≤b+1 rechecks including acceptance.  
**Artifacts:** REVIEW.tsv L14, TWO/RESULTS_INDEX.md L79 REPORT.md TWO-014. No local control_outcome returned.  
**Priority:** highest

**R-ONE-015 | TWO-015 Finite parameters**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-014. C≤518<546≤P at b=1. Initial bounds overlap b=2,8, resolved for larger m. Review (partial) ?518<546 separates costs. Need finite packing parameters checked.  
**Artifacts:** REVIEW.tsv L15, TWO/RESULTS_INDEX.md L85 REPORT.md TWO-015, faces.py, faces.log, more_faces.py, more_faces.log. No local control_outcome returned.  
**Priority:** high

**R-ONE-016 | TWO-016 Probe restriction correction**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) Restricting to live-varying probes certifies attainable overlaps. Contrary answers on known bits may consume faults. Exact constrained minima bounded separately. Review (checked) Constant probe dissent consumes error globally so deletion need not preserve overlap. Restricted witnesses still executable.  
**Artifacts:** REVIEW.tsv L16, TWO/RESULTS_INDEX.md L91 REPORT.md TWO-004/009, probe.py, census.py. No local control_outcome returned.  
**Priority:** medium

**R-ONE-017 | TWO-017 Power sums realize sharp limit**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) TWO-013/014. Weight sums 1..2b modulo p hit all t-faces when t floor(t/(8b))²>2bp² log p. Native TWO_LOG_65537_FACE COMPLETED EXACT_LOG_EXPRESSION then TWO_LOG_65537_BOUND COMPLETED CERTIFIED_LOG_EVALUATION. Review (checked) Newton identities recover equal size ≤b differences, or pad shorter list with zeros to length 2b. Nonzero degree ≤2b phase has ≤2b preimages per residue, giving cosine decay outside central band.  
**Artifacts:** REVIEW.tsv L17, TWO/RESULTS_INDEX.md L97 REPORT.md TWO-017, explicit.py, explicit.log, log{,.submitted,.return}.json, bound{,.submitted,.return}.json, cross.py, cross.log. No local control_outcome returned.  
**Priority:** highest

**R-ONE-018 | TWO-018 Explicit 199-bit forced label**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-011/014. At b=1, two banks of three length-33 sum-mod-67 blocks give C≤137<138≤P. Grid coefficient nonzero via determinant 47. Review (partial) ?Distance follows since max pair sum 65<67. Need grid coefficient verification.  
**Artifacts:** REVIEW.tsv L18, TWO/RESULTS_INDEX.md L103 REPORT.md TWO-018, explicit.py, explicit.log. No local control_outcome returned.  
**Priority:** highest

**R-ONE-019 | TWO-019 Formal edge theorem**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-012 upper edge bound ≤2 height(T)−1 verified in Lean for arbitrary nonconstant target and all b. Preliminary elaboration issue corrected. Review (partial) ?Tie argument 012 verifies inequality mathematically. Lean declaration audit outstanding.  
**Artifacts:** REVIEW.tsv L19, TWO/RESULTS_INDEX.md L109 REPORT.md TWO-019, Lemma.lean, ax.txt, Lemma.log, Lemma.{first,second,third}.log, LEAN_INDEX.md. No local control_outcome returned.  
**Priority:** highest

**R-ONE-020 | TWO-020 Whole truthful face**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) For D>d≥1 worst cost to share a monochromatic d-face exactly 2^d(D−d)+d. TWO-012. Review (checked) Unary costs ≤Σ(D−h), integer bound 2^(d−h)≥1+d−h and Kraft yield claimed bound. Last flipped OR bit forces d further equality tests.  
**Artifacts:** REVIEW.tsv L20, TWO/RESULTS_INDEX.md L115 REPORT.md TWO-020. No local control_outcome returned.  
**Priority:** highest

**R-ONE-021 | TWO-021 Mandatory face fraction**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) Opposite compatible corners at distance d force ≥2^(d−1)+2^(d−1−min(b,d−1)) compatible vertices. Sharp. TWO-001. Review (checked) Pair padded reports as graph edges. Each reduces component count by ≤1, constant assignments tie. Star makes equality exact including b=0.  
**Artifacts:** REVIEW.tsv L21, TWO/RESULTS_INDEX.md L121 REPORT.md TWO-021. No local control_outcome returned.  
**Priority:** highest

**R-ONE-022 | TWO-022 Geometric overlap**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) TWO-021. Some b permits overlap iff diagonal segment misses wrong-label hull. Exact b via balanced integer inequalities. Review (checked) Balanced mismatch difference is subset sum. Reverse by prescribed signed counts and majority fallback on deviation. Extra opposite pairs preserve scores.  
**Artifacts:** REVIEW.tsv L22, TWO/RESULTS_INDEX.md L127 REPORT.md TWO-022. No local control_outcome returned.  
**Priority:** highest

**R-ONE-023 | TWO-023 Price of one joint overlap**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) TWO-020/021/014. At fixed d,b maximal asymptotic ratio for designated opposite pair on a monochromatic d-face equals M(d,b). Full face ratio 2^d. Review (checked) Simulations for M assignments cost MC plus fixed prefix and identification. Forced banks disjoint so M times touch lower bound, t/n→0 then m grows.  
**Artifacts:** REVIEW.tsv L23, TWO/RESULTS_INDEX.md L133 REPORT.md TWO-023. No local control_outcome returned.  
**Priority:** highest

**R-ONE-024 | TWO-024 Chamber reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) TWO-022. Worst finite b occurs for complete subset signs in zero-sum space. Sorted cone traversal and orbit reconstruction. Review (checked) Strict finite constraints survive generic perturbation then rational scaling. Adding signs only raises minimum.  
**Artifacts:** REVIEW.tsv L24, TWO/RESULTS_INDEX.md L139 REPORT.md TWO-024, rooms.py, exact.cpp. No local control_outcome returned.  
**Priority:** high

**R-ONE-025 | TWO-025 Inverse norm identity**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) TWO-024. Worst relaxed b equals max l1 norm of cᵀA^−1 for binary c and invertible binary A of dimension d−1. Cofactor upper bound on H(d). Review (checked) Active independent signed rows give inverse norm upper. Orient rows by signs of selector times inverse for matching dual lower, feasible by inversion.  
**Artifacts:** REVIEW.tsv L25, TWO/RESULTS_INDEX.md L145 REPORT.md TWO-025. No local control_outcome returned.  
**Priority:** highest

**R-ONE-026 | TWO-026 Sharp logarithmic growth**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-025. log₂ H(d)=(d/2)log₂ d+O(d), second term −d+o(d) along powers of two. Walsh triangular construction. Review (partial) ?Walsh triangular recurrence follows from subgroup indicator averaging. Need general dimension product estimate checked.  
**Artifacts:** REVIEW.tsv L26, TWO/RESULTS_INDEX.md L151 REPORT.md TWO-026. No local control_outcome returned.  
**Priority:** highest

**R-ONE-027 | TWO-027 Dual witnesses**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-026. Matching upper and lower weights tested through 2048 positions, direct incidence through 512. d=32 threshold 239761644047. Review (partial) ?verify.py and verify.log independently multiply primal and absolute dual columns for d=4..64 powers. Spread one bounds dual by positive mass. Larger dimensions outstanding.  
**Artifacts:** REVIEW.tsv L27, TWO/RESULTS_INDEX.md L157 REPORT.md TWO-027, walsh.py, walsh.log, walsh{4,8,16,32,64}.json. No local control_outcome returned.  
**Priority:** high

**R-ONE-028 | TWO-028 Weighted and multivalued extension**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) TWO-012. Positive coordinate costs. Sharp limiting factor q at b=0 vs 2 at b≥1 for maximum alphabet q≥2. Review (checked) Successful prefix excludes third symbols and exhausts errors. Both hypothetical paths skip b+1 costly probes if forked, leaving net saving c_i. Truthful unqueried line wholly free.  
**Artifacts:** REVIEW.tsv L28, TWO/RESULTS_INDEX.md L163 REPORT.md TWO-028. No local control_outcome returned.  
**Priority:** highest

**R-ONE-029 | TWO-029 Threshold census**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-024/025. Exact maxima at d=2..9 are 1,2,4,8,16,33,77,202. Review (partial) ?Sorted chamber enumeration needs independent coverage check.  
**Artifacts:** REVIEW.tsv L29, TWO/RESULTS_INDEX.md L169 REPORT.md TWO-029, rooms.py, prices.py, fastprices.py, rooms{2..8}.txt, prices{2..8}.txt, rooms{,8}.log, prices{,8}.log, exact.cpp, exact{2..9}.{txt,log}, checkrooms.py, check{8.pre,8,9}.log. No local control_outcome returned.  
**Priority:** highest

**R-ONE-030 | TWO-030 Exact parity gap**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-029. 24 strict d9 objective gaps. Eight supports force m(60h+h mod 2), relaxed 60mh. Four unresolvable pivot systems and two signed dual attempts superseded by positive dual. Review (partial) ?verify.py confirms xor zero excluding 278 so seven odd tight scores impossible. dual.log positive charges differ by one hence extra unit per block. Witness linear by parity. Census 24 outstanding.  
**Artifacts:** REVIEW.tsv L30, TWO/RESULTS_INDEX.md L175 REPORT.md TWO-030, audit_build.py, audit.cpp, audit.log, frac9.txt, dual.py, dual.log. No local control_outcome returned.  
**Priority:** highest

**R-ONE-031 | TWO-041 Perfect capacity threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) TWO-038. q^K identities achievable at 2b+K for every b iff K≤q−1, q≥3. Review (checked) b=1 volume rearranges to K≤q−1. At j≥2 old excess ≤r^(2j−2), new ≤r^(2j)/2, sum fits permanent 038.  
**Artifacts:** REVIEW.tsv L31, TWO/RESULTS_INDEX.md L241 REPORT.md TWO-041. No local control_outcome returned.  
**Priority:** highest

**R-ONE-032 | TWO-042 First imperfect length**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-038/039. K=q exact capacity determined by first-reply volume at b=1. Generic bound misses q=3, handled by controller. Review (partial) ?Worst child one-error demand n+r(q+1)ceil(n/q). Higher recurrence verified q=4..15 verify.log. q=3 controller and large-q transition need full audit.  
**Artifacts:** REVIEW.tsv L32, TWO/RESULTS_INDEX.md L247 REPORT.md TWO-042, perfect.py, perfect.log. No local control_outcome returned.  
**Priority:** highest

**R-ONE-033 | TWO-043 Sharp weighted transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 ONE retry and prune. V(s)−V(r)≤cG−ad sharp, gains one class, outside losses ≥d, costs [a,c]. Equal total losses insufficient. Unit rerun hit search limit, followed by smaller scans. Review (checked) Retry first dissent spends ≤c per gained life. Removing d outside lives allows truncation of last d questions since two labels surviving imply an outside row could still imitate other for d replies.  
**Artifacts:** REVIEW.tsv L33, TWO/RESULTS_INDEX.md L253 REPORT.md TWO-043, ../ONE/Unit.{lean,log}, transfer.py, transfer.log, mini.py, mini.log, unit.py, unit.log, unit_fail.log, shift.cpp, shift.log, lip.cpp, lip.log, sharp.py, sharp.log. No local control_outcome returned.  
**Priority:** highest

**R-ONE-034 | TWO-044 A size-limited third answer**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-038. If one ternary cell has size ≤h, K lies between J(h)+c n/h−O(1) and J(h)+C n/h+O(1), J=log₂ h−½ log₂log₂(h+2). Freezing groups fails, moving envelope works. Review (partial) ?Largest cell among A earliest scores ≥max(ceil(A/3),ceil((A−h)/2)). Need full logarithmic remainder argument.  
**Artifacts:** REVIEW.tsv L34, TWO/RESULTS_INDEX.md L259 REPORT.md TWO-044. No local control_outcome returned.  
**Priority:** highest

**R-ONE-035 | TWO-045 Sixth ternary controller**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-039/040. 243≤N₃(6)≤244 (closed by TWO-067), lower 7055 states, SAMcalc heights 6,8,10 with b=0 truthful overpayment and b=1,2 optimal. Original, quick and low-cap attempts superseded by boost. Review (partial) ?Weighted average ensures one of k successors carries ≥1/k total. Finite 243 feasibility and 244 ceiling need replay.  
**Artifacts:** REVIEW.tsv L35, TWO/RESULTS_INDEX.md L265 REPORT.md TWO-045, profile.cpp, speed.py, quick.cpp, boost.py, boost.cpp, p247*.log, q{113,247}*.log, b{113,244,247}*.log and corresponding .txt, cert6.py, cert6.log, compile6.py, compile6.log, code243-{0,1,2}.json. No local control_outcome returned.  
**Priority:** highest

**R-ONE-036 | TWO-046 Pair pruning and sensitivity**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) TWO-043, DRX-000120 ONE-086/087. Saving ≥m min mixed pair loss in all-decrease case, hence C(b)−2mb monotone. Unit upper max mixed-subset change sum, sharp with singleton center. Repeated-label star attempt corrected by TWO-047. Review (checked) Two surviving opposing rows can spend one combined life per query by imitating one of them. Hence cut last minimum pair loss. For unique center, negative path covers leaves then last pair, private outsider survival wastes ≥L extra charges on multiple core rows.  
**Artifacts:** REVIEW.tsv L36, TWO/RESULTS_INDEX.md L271 REPORT.md TWO-046, TWO-048, ../ONE/REPORT.md ONE-087. No local control_outcome returned.  
**Priority:** highest

**R-ONE-037 | TWO-047 Single-label dissent**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) TWO-046. V=min_A(max r_A−1+Σ other multicover prices) for designated default replies with dissent in one class. Exact all-gain modulus there and uniform gains at minimum class size two on arbitrary menus. Review (checked) Default path pays disjoint covers outside survivor A, last eliminating probe leaves A untouched so max remaining A life costs its value minus one before termination by pair mimicry. Dissent discards one cover token elsewhere or reduces A reserve.  
**Artifacts:** REVIEW.tsv L37, TWO/RESULTS_INDEX.md L277 REPORT.md TWO-047. No local control_outcome returned.  
**Priority:** highest

**R-ONE-038 | TWO-048 PairCost and pairPrune**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-046, DRX-000120 ONE-088. Lean checked Plan s (B−mD) for s≤r with loss ≥D on each surviving opposite pair. Incorrect wrapper path corrected. Review (partial) ?Pair mimicry supports pruning even if dead rows omitted. Lean scope needs declaration check.  
**Artifacts:** REVIEW.tsv L38, TWO/RESULTS_INDEX.md L283 REPORT.md TWO-048, Pair.lean, Pair.log, Pair_path.log, LEAN_INDEX.md. No local control_outcome returned.  
**Priority:** high

**R-ONE-039 | TWO-049 Mixed changes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Open / Diagnostic) TWO-046/047. Is max change given by best star with only the center representing its target? Induction via gains reaches zero-change rows. No counterexample in two million attempted seeded draws at gains (1,1,1,1) in two pairs plus up to three others. Review (context) Mixed repeated labels passed to 066.  
**Artifacts:** REVIEW.tsv L39, TWO/RESULTS_INDEX.md L289 REPORT.md TWO-047, mixed.py, mixed.cpp, mixed.log. No local control_outcome returned.  
**Priority:** high

**R-ONE-040 | TWO-050 Balancing sorted prefixes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-044. Integrated W gives n≤4K−2 at h=1 (improved by TWO-054), and K≤J(h)+n/(4(h−1))+O(log(g+1)) with g=n/h for h≥2. Prefix balancing and leader reserve. Review (partial) ?Cycling then alternating realizes both prefix ceilings. Singleton floor absorbs unit curvature of j(j−1). Need h≥2 tail estimates.  
**Artifacts:** REVIEW.tsv L40, TWO/RESULTS_INDEX.md L295 REPORT.md TWO-050. No local control_outcome returned.  
**Priority:** highest

**R-ONE-041 | TWO-051 Cost of a scarce answer**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-044/050/052. Joint h,g→∞, K_h(n)=J(h)+(c+o(1))g. Obstacle heat recurrence F maps n labels to scalar left reach D. Includes explicit finite comparisons. Review (partial) ?Averaging adds ≤1/2 for curvature one. Need uniform transfer of scalar extinction boundary to finite profiles.  
**Artifacts:** REVIEW.tsv L41, TWO/RESULTS_INDEX.md L301 REPORT.md TWO-051. No local control_outcome returned.  
**Priority:** highest

**R-ONE-042 | TWO-052 Convergence without extrapolation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-051. Triple uniform smoothing compares real scales, D(z)/z→c with error O(1/√z). Killed walk gives c≥sup_u uQ(u)√(π/2)>0.213. Review (partial) ?Triple box convolution allows two differences plus one averaging. Need integrated time discretization error bound.  
**Artifacts:** REVIEW.tsv L42, TWO/RESULTS_INDEX.md L307 REPORT.md TWO-052. No local control_outcome returned.  
**Priority:** highest

**R-ONE-043 | TWO-053 Integer heat certificates**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-051/052. Finite D values z=8..8192 by powers of two. D(8192)=1757. Upper area argument at z=8192,A=100,i=524 gives c<0.2156126. Review (partial) ?Running maximum dominates every time slice. Integer recurrence and numerical endpoints require replay.  
**Artifacts:** REVIEW.tsv L43, TWO/RESULTS_INDEX.md L313 REPORT.md TWO-053, heat.cpp, heat.log, heat2.log, reach.cpp, reach{256,1024,4096,8192}.{txt,log}, integral.py, c{1024,4096,8192}.log. No local control_outcome returned.  
**Priority:** highest

**R-ONE-044 | TWO-054 Exact singleton capacities**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-039/050. h=1 lower 4K−1 all K, early sequence 3,7,11,15,20. Low caps lose witnesses, unrestricted sphere misses lower bounds, 364 states rechecked. Truncated bal pilot superseded by wedge induction. Review (partial) ?At j=K+t total score nK+t gives defect (K−t)(K−t−1). At K=1 three scores equal one, not one row. Exact capacities 1..5 need profile enumeration.  
**Artifacts:** REVIEW.tsv L44, TWO/RESULTS_INDEX.md L319 REPORT.md TWO-054, bal.py, bal.log, singleton.py, singleton.cpp, nonneg.cpp, sing7.*, sing-{7,8,9,10}-{0,1}.*, nn{10,11,12,13}.*, single20.py, single20.log, singlecode20-{0,1,2,3,4}.json. No local control_outcome returned.  
**Priority:** highest

**R-ONE-045 | TWO-055 Singleton sixth capacity**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-054. Exact 25, 4193 profiles. Lower cap 13 gave 24, corrected with cap 14. SAMcalc verified at b=0..4, sphere flags False. Review (partial) ?Upper relaxation dropping floor constraints can only enlarge feasibility. 4193-state lower closure needs replay.  
**Artifacts:** REVIEW.tsv L45, TWO/RESULTS_INDEX.md L325 REPORT.md TWO-055, sing-11-0.log iteration 18, sing-11-1.log empty at 30, nn-{24,25}-{13,14}.{log,txt}, singleton_compile.py, singleplan.py, singleplan.log, singlecode25-{0,1,2,3,4}.json. No local control_outcome returned.  
**Priority:** high

**R-ONE-046 | TWO-056 Transcript constant attained**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-038, DRX-000120 FOUR-120. Fixed q≥3, r=q−1, v=(q−2)/q. N_q(K)=(1−r^−2)√(2πr/v)√K r^K/q times 1+O_q(log K/K). Cutoff replaced by deficit interpolation and geometric tent. Review (partial) ?Geometric parity sum gives 1/(1−r⁻²) in tilted kernel. Need boundary rounding to permanent rule.  
**Artifacts:** REVIEW.tsv L46, TWO/RESULTS_INDEX.md L331 REPORT.md TWO-056, ../FOUR/sharp.md, ../FOUR/interpolate.md, CONNECTIONS.md. No local control_outcome returned.  
**Priority:** highest

**R-ONE-047 | TWO-057 Single-budget transition**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-046/056 and DRX-000120 FOUR-123..125. For b≤K/(q−2), d=(1+K/(q−2)−b)/K→0, sphere accuracy O_q(d log(1/d)). Above crossover use pruning. Includes Gaussian scaling and logistic proof. Review (partial) ?Earlier volume constraints necessary by pair pruning. Uniform near-transition curvature estimates need verification.  
**Artifacts:** REVIEW.tsv L47, TWO/RESULTS_INDEX.md L337 REPORT.md TWO-057, ../FOUR/critical.md, ../FOUR/moderate.md, 6463-second handoff. No local control_outcome returned.  
**Priority:** highest

**R-ONE-048 | TWO-058 All alphabet sizes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-038/041/056. Universal ratio to tightest transcript bound tends to one whenever q+K grows. O(1/q) for q large, Poisson and diverging K/q limits. Single-budget truncated mode gives O((b+1)/q) below b₀. Review (partial) ?At K≤q−1 ratio exactly one by 041. Need growing K/q case beyond this branch.  
**Artifacts:** REVIEW.tsv L48, TWO/RESULTS_INDEX.md L343 REPORT.md TWO-058. No local control_outcome returned.  
**Priority:** highest

**R-ONE-049 | TWO-059 Exact scalar remainder test**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-038/042/046/058. K/q in compact subset of (d,d+1) for fixed d≥1, q sufficiently large. All capacities by m_t=q m_{t+1}+((R_t−q m_{t+1}) mod G_t), constant from b=d. Earlier switch needed when a row tolerates every remaining error. Later remainders matter in 109/4947 b=2 scans and analogous b=3..6. Signed small-scale gap K=4. Review (partial) ?Balanced mismatch prefix incurs <1 rounding per layer. Need proof of simultaneous slack absorption.  
**Artifacts:** REVIEW.tsv L49, TWO/RESULTS_INDEX.md L349 REPORT.md TWO-059, poiss.py, poiss.log. No local control_outcome returned.  
**Priority:** highest

**R-ONE-050 | TWO-060 All error budgets with a growing alphabet**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-057..059, DRX-000120 FOUR-128. q→∞ uniformly in K≥1,b≥0, N_q(K,b) ∼ min_{i≤b} S(K+2i,i). Interpolate at z→1, complete unit rows separately elsewhere. Review (partial) ?Earlier budgets impose min by 046. Uniform lower construction for growing b remains to check.  
**Artifacts:** REVIEW.tsv L50, TWO/RESULTS_INDEX.md L355 REPORT.md TWO-060, ../FOUR/sparseerrors.md. No local control_outcome returned.  
**Priority:** highest

**R-ONE-051 | TWO-061 Joint remainder test**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-059. Exact polynomial test for bounded K/q at sufficiently large q. Near fixed d≥2 use d or d−1 according to sign of T−dq−1, T=K+2d. At zero propagate two slack coordinates by lattice membership and q-fold sums through depth d. Capacity constant for b≥d. Review (partial) ?At integer transition two adjacent volume constraints must both apply. Need sufficiency through final balanced layers.  
**Artifacts:** REVIEW.tsv L51, TWO/RESULTS_INDEX.md L361 REPORT.md TWO-061. No local control_outcome returned.  
**Priority:** highest

**R-ONE-052 | TWO-062 A fractional part determines joint loss**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-061. K=dq+1−2d fixed d≥2, S common sphere, f={S/q²}. Joint loss q²f(1−f)/(d−f)+O_d(q) versus O_d(q) separately. Uniform estimate. Distribution of f open. Review (partial) ?Two-layer slope ratios differ at order q² for fixed d, enabling simultaneous correction. Fractional loss coefficient needs lower envelope derivation.  
**Artifacts:** REVIEW.tsv L52, TWO/RESULTS_INDEX.md L367 REPORT.md TWO-062. No local control_outcome returned.  
**Priority:** highest

**R-ONE-053 | TWO-063 Two-step arithmetic criterion**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-059/061/062. K=2q−3. Balanced z minimizes total required old slack Σ(u−pz)_+. Two implementations agree q=3..500. Joint below both in 490/498. Largest extra loss 41412 at q=493. Feasibility extended in TWO-064. Review (partial) ?V−vU forces U≥max(0,u−pz). Convexity minimizes sum at adjacent integers i,i+1. Need continuation and finite examples.  
**Artifacts:** REVIEW.tsv L53, TWO/RESULTS_INDEX.md L373 REPORT.md TWO-063, poiss.py, tie.py, tie.log, hinge.py, hinge500.log, compare_tie.py, compare_tie.log. No local control_outcome returned.  
**Priority:** highest

**R-ONE-054 | TWO-064 Exact first tie at every alphabet**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-039/063. For every q≥3 the hinge cutoff equals N_q(2q−3), including 21,740,52783. Analytic q≥500. Coarse Y2 at 4..6 corrected at 6 by j=4 estimate. 495 passes q=6..500. q=5 excess 69 vs 65 corrected to 61. q=4 excess 84 vs 82 removed by reachable profiles. q=3 recovered by earlier controller. Review (partial) ?Positive part test necessary by 063. Need finite refinement 4..6 and uniform estimates ≥500.  
**Artifacts:** REVIEW.tsv L54, TWO/RESULTS_INDEX.md L379 REPORT.md TWO-064, verifytie.py, verifytie.log, refinetie.py, refinetie.log, tie_all.py, tie_all.log, tie_path.log, finaltie.py, finaltie.log, fourtie.py, fourtie.log. No local control_outcome returned.  
**Priority:** highest

**R-ONE-055 | TWO-065 Small third answer lower bound**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-044/050..055. Full-area expectation with leader tail gives K_h≥J(h)+D(g)−O(1+√(g/h)log(n+1)^(1/4)) for g=n/h. Limiting lower coefficient c applies even at h=1. Matching fixed h upper open. Review (partial) ?Keeping exceptional row adds its positive deficit to W. Need square estimate controlling expectation.  
**Artifacts:** REVIEW.tsv L55, TWO/RESULTS_INDEX.md L385 REPORT.md TWO-065. No local control_outcome returned.  
**Priority:** high

**R-ONE-056 | TWO-066 Two gaining pairs**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Open / Diagnostic) TWO-049 and DRX-000120 ONE-137..139. Four singled gains, unchanged other rows. Counts for increases 0..4 are 9979,243476,756049,378447,0 over two million attempted draws. General comparison still open. Review (context) Four gains with repeated labels outside unique-center case 046.  
**Artifacts:** REVIEW.tsv L56, TWO/RESULTS_INDEX.md L391 REPORT.md TWO-066, extras.cpp, extras.log, ../ONE/REPORT.md. No local control_outcome returned.  
**Priority:** medium

**R-ONE-057 | TWO-067 Exact sixth ternary capacity**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-035/039/045/046. N₃(6)=243 and N₃(6,b)=243 at b≥12 (improved to b≥6 in TWO-070). Thus 244..247 rows cost 2b+7 there. H=8 U=10 upper iteration six excludes 244, using 11 deep and 17 shallow steps. H=3 upper and restricted full-layer trials still allowed 244. Constructive cap 12 verifies 29752 profiles at 243. Mixed bottom relaxation allows 244. Review (partial) ?244 forces first class ≥82. Need dense/deep exclusion of 82 and 045 construction.  
**Artifacts:** REVIEW.tsv L57, TWO/RESULTS_INDEX.md L397 REPORT.md TWO-067, deep.py, deep.cpp, deep.log iteration 6, dense.cpp, dense.{log,txt}, b244-3-10-0.log, boost.cpp, floor{4,5,6}.{log,txt}, cut.py, cut.inc, cut.cpp, cut10.{log,txt}, {narrow,layer}.{py,cpp,log,txt}, compare.py, compare.log, {fill,free}.{cpp,log,txt}, certfill.py, certfill.log, b247-3-10-1.txt and TWO-045 artifacts. No local control_outcome returned.  
**Priority:** highest

**R-ONE-058 | TWO-068 First six single budgets**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-039/046/067. N₃(6,b) for b=0..5 equals 729,384,291,258,246,244. Sphere floors 729,385,293,259,247,247. Saturated row alone, variable totals through s=10, fixed N higher at b=5. All 245..247 roots fail at b=5. Review (partial) ?b=0 gives 729 directly by raw ternary words. Five other profile pairs require verification.  
**Artifacts:** REVIEW.tsv L58, TWO/RESULTS_INDEX.md L403 REPORT.md TWO-068, budgets.py, budgets.cpp, bgt{385-1,293-2,259-3,247-4}.{log,txt}, finite.py, finite.cpp, fin{244,245,246}.{log,txt}, finite.{log,txt}, finite_verify.py, finverify.log. No local control_outcome returned.  
**Priority:** highest

**R-ONE-059 | TWO-069 Residual asymptotic questions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Open / Diagnostic) TWO-026/049/062/065. Second term at general d, asymptotic frequency of f={S/q²}, small h upper coefficient, signed sensitivity. Paired rounding lacks control of long gaps. Duplicating questions can exhaust the saving. Review (context) General second term and mixed gains remain linked.  
**Artifacts:** REVIEW.tsv L59, TWO/RESULTS_INDEX.md L409 REPORT.md TWO-069 and cited sections. No local control_outcome returned.  
**Priority:** high

**R-ONE-060 | TWO-070 Complete ternary curve at six overhead**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) TWO-045/046/067/068. N₃(6,b) equals 729,384,291,258,246,244 at b=0..5 and 243 at every b≥6. At b=6 first answers have at most 81 matches on 244 rows. Exact and deletion upper both exclude 244. Capped construction inconclusive on its own. Replaces the b≥12 sufficiency threshold. Readback of 60355 exact profiles. Fresh rebuild matched 169306 lines across eight files and all eight logs. Earlier checker score-12 error on separate cap experiment corrected. Review (partial) ?At b=6 cap 81 per child would force ≤243 permanently by pair pruning. Need s=17 antichain check.  
**Artifacts:** REVIEW.tsv L60, TWO/RESULTS_INDEX.md L415 REPORT.md TWO-070 and Further replay notes, advance.py, advance.cpp, adv6-{10,11}.{log,txt}, six.py, six.cpp, six.{log,txt}, sixverify.log, fin244.txt, finite_more.py, verify_more.py, finmore.log, finmore2.log, replay_finite.sh, replay_finite.log, validation/, curve.sha256, curve_check.log. No local control_outcome returned.  
**Priority:** highest

**R-ONE-061 | THREE-001 Fixed versus switching pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) Public reconstruction on all q-ary n-blocks, fixed pair merger, max(q,2^n) ≤ messages ≤ 2^max(n,ceil(log2 q)). Free switching costs q^n. Five finite examples in REPORT §001, parity gives two classes. Uniform three-bit cube entropy 3 log 2. Review (checked) Fixed pair differences factor into nonzero field element times subset sum of independent basis. Binary subcube and coordinate cliques force max. Free switch makes complete graph.  
**Artifacts:** REVIEW.tsv L61, THREE/RESULTS_INDEX.md L3 REPORT.md §THREE-001, check.py, check.log, entropy.json, entropy.submitted.json, entropy.log, THREE_CUBE8 COMPLETED CERTIFIED_ENTROPY, no control declaration.. No local control_outcome returned.  
**Priority:** high

**R-ONE-062 | THREE-002 Two switches at even lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) Extends 120/THREE-001. Four-symbol direction or pair observers, even n≥2, exact n+2 bits by adjacent field checks and one global sum. Review (checked) Two active pairs need identical first differences to cancel, requiring internal changes plus reset, three. First two free positions and binary tail attain lower clique.  
**Artifacts:** REVIEW.tsv L62, THREE/RESULTS_INDEX.md L9 REPORT.md §THREE-002, switch.py, switch.log, outbox.jsonl.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-063 | THREE-003 First failure and resulting common classes**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-002 at three switches leaves 4^(n/2+1) classes. For n=4,6 observed 64,256. Two repeated difference pairs generate kernel. Review (checked) Two-pair equal shifts generate sum-zero kernel by pushing each shift to final pair. Collision needs h≥2, h=1 kernel trivial.  
**Artifacts:** REVIEW.tsv L63, THREE/RESULTS_INDEX.md L15 REPORT.md §THREE-003, switch.py, switch.log. Local negative checks, no native control.. No local control_outcome returned.  
**Priority:** high

**R-ONE-064 | THREE-004 One switch via overlapping kernels**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) Four-symbol model of 120/THREE-002. Exact n+1 bits for n≥3 and 2n otherwise. Nonzero XOR differences need three nonzero runs after deleting zeros. Lengths 3–6 checked. Review (checked) runs.py checks bases and XOR closure. Extreme active blocks retain two runs each outside shared ends, losing at most one at join. Dimension increases two.  
**Artifacts:** REVIEW.tsv L64, THREE/RESULTS_INDEX.md L21 REPORT.md §THREE-004, overlap.py, overlap.log, outbox.jsonl.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-065 | THREE-005 Coset representative error**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent (Control / Failed-as-declared) Undeclared local implementation fault. Larger representatives broke XOR closure. False length-four negative superseded by smaller representatives and 120/THREE-004. Review (context) Coset error superseded by 004.  
**Artifacts:** REVIEW.tsv L65, THREE/RESULTS_INDEX.md L27 REPORT.md §THREE-005, base.py, base.log, corrected.py, corrected.log, search.py, search.log, outbox.jsonl. No native control.. No local control_outcome returned.  
**Priority:** medium

**R-ONE-066 | THREE-006 Nonlinear obstruction at five**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-004 run test at two switches, directions only. Maximum same-color size 5 by exhaustive enumeration, 205–256 messages hence 8 bits. Review (checked) runs.log independently maximizes clique among 264 eligible differences plus origin, size five with 102,541,987,442. Thus ≥205 and ≤256 by trailing symbol.  
**Artifacts:** REVIEW.tsv L66, THREE/RESULTS_INDEX.md L33 REPORT.md §THREE-006, search.py, search.log.. No local control_outcome returned.  
**Priority:** high

**R-ONE-067 | THREE-007 Remaining counts**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Open / Diagnostic) Exact message counts left between bounds in 120/THREE-001,006 and two-switch odd n≥7. Review (context) Exact counts unresolved per 006.  
**Artifacts:** REVIEW.tsv L67, THREE/RESULTS_INDEX.md L39 REPORT.md §§THREE-001,006.. No local control_outcome returned.  
**Priority:** medium

**R-ONE-068 | THREE-008 Sharp four-switch excess**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-002,003 four-symbol models. Excess above n is log₂ n+O(√log n) by exceptional positions and equal-norm weights. At s changes lower factor Σ binom(n,j)/2^j through floor(s/4), dropping denominator for directions. Review (checked) Four active pairs force successive rotations with XOR nonzero. Three-cycle checksum implies forbidden convex relation, impossible on equal norm digits without carry. Single exceptional position clique gives matching log order.  
**Artifacts:** REVIEW.tsv L68, THREE/RESULTS_INDEX.md L45 REPORT.md and switches.md §THREE-008, weights.py, weights.log, outbox.jsonl.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-069 | THREE-009 Three changes with local pair messages**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-008 upper works at three changes. Given all h local checks a further h+1 labels are necessary by single-pair modifications. THREE-122 removes those checks. Review (checked) Within fixed fiber h single shifts plus base differ on ≤4 positions hence clique at three switches. Unrestricted resolved 122.  
**Artifacts:** REVIEW.tsv L69, THREE/RESULTS_INDEX.md L51 switches.md §THREE-009.. No local control_outcome returned.  
**Priority:** high

**R-ONE-070 | THREE-010 Arithmetic weights and fifth change**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) Counterexamples to arithmetic weights at four changes and selected digit layer at five. Six-pair layer passes four changes, with 0,12,24,0 ordered candidates by support size. Review (checked) runs.py exhaustive ordered differences gives 0,12,24,0. Arithmetic sums 4=4, fifth-switch sums 1114=1114 on listed four weights.  
**Artifacts:** REVIEW.tsv L70, THREE/RESULTS_INDEX.md L57 switches.md §THREE-010, weights.py, weights.log, no native control.. No local control_outcome returned.  
**Priority:** high

**R-ONE-071 | THREE-031 Larger two-switch prices**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Open / Diagnostic) 120/THREE-029 beyond six. THREE-109 gives the uniform upper three. Preliminary first-fiber runs replaced by complete through six. Review (context) Larger two-switch cases linked to 109.  
**Artifacts:** REVIEW.tsv L71, THREE/RESULTS_INDEX.md L183 small.md, fiber.cpp, fiber.log, fiberpart, enumerate.part, enumerate.cpp.. No local control_outcome returned.  
**Priority:** medium

**R-ONE-072 | THREE-032 Unit prices and arbitrary alphabets**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) 120/FOUR-019,023,024. Full identity, positive lives. H−1≤C≤H+m, H maximum weighted lives over weights in [0,1] with each query allowing charge ≤1. Review (checked) Maximizing weights spend ≤1 per answer until final pair, then maximum residual life R requires R steps. Upper by 033 buffering leaving <t replies per sensor.  
**Artifacts:** REVIEW.tsv L72, THREE/RESULTS_INDEX.md L189 lives.md, ../FOUR/REPORT.md §§019,023,024, outbox.jsonl.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-073 | THREE-033 Quadratic query rule**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-032. At scale t maximize x·(u+3√t 1)−√t||x||² over convex hull. Query charges ≥1, penalty loss ≤n/(4√t). Downward simulation closes gap. Supersedes exponential pair sketch. Review (checked) Strict constraints allow increasing any unsaturated coordinate despite convexification. Strong concavity costs ≤n/(4√t) per step. Survivor restriction preserves H by zero extension, stage errors telescope to O(√t).  
**Artifacts:** REVIEW.tsv L73, THREE/RESULTS_INDEX.md L195 lives.md, outbox.jsonl.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-074 | THREE-034 Isolation after a partition**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-032. If no injective query and each answer group has simultaneous global isolator, exact 2(b+1). Candidate overhead resolved. 27 verified plans. Review (checked) First crossing k=m+1 reduces maximum to R−1−m with twice that many steps. Otherwise ≥R group names kill outsiders. Noninjective first query leaves same-answer pair needing 2R−1.  
**Artifacts:** REVIEW.tsv L74, THREE/RESULTS_INDEX.md L201 lives.md, critical.py, critical.log, critical.pkl.gz.. No local control_outcome returned.  
**Priority:** high

**R-ONE-075 | THREE-035 Single exceptional source**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) Unit property price τ+r_s−1 with demand multicover τ against exceptional row. Related 120/ONE star tests, derived directly. Review (checked) Following exceptional replies τ−1 leaves rival, switching r_s−1 keeps both. Repeat cover entries until matched, charging extra probes to dissent reserve.  
**Artifacts:** REVIEW.tsv L75, THREE/RESULTS_INDEX.md L207 cert.md, outbox.jsonl.. No local control_outcome returned.  
**Priority:** high

**R-ONE-076 | THREE-036 Certificate margin verification**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) Entire finite sensor table, arbitrary target and prices. Cost ≤sum prices+b times maximum certificate sum plus its largest price inside multiplier. Uses off-table certificates. Review (checked) Tie at j costs d paired faults. Other margins ≤d+1 so excess ≤d sum c + (2d−d−1+1)max c. Restart consumes d. Success margins ≤b−d+1 by minimum increments.  
**Artifacts:** REVIEW.tsv L76, THREE/RESULTS_INDEX.md L213 cert.md, outbox.jsonl.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-077 | THREE-037 Exact Hamming threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-036. Unit cost n+b(1+max(k,n−k+1)). 33 optimal plans verified. Review (checked) First k−1 distinct ones then zeros makes all zeros pivotal. Delay b contrary replies to last required zero vote. Complement for opposite half. Certificate upper 036.  
**Artifacts:** REVIEW.tsv L77, THREE/RESULTS_INDEX.md L219 cert.md, threshprice.py, threshprice.log, threshprice.pkl.gz.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-078 | THREE-038 Exact price from weight bands**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) Extends 120/THREE-037 to all symmetric functions. For each constant band [l,u], l>0, R=b+1, price contribution b+lR+max(n−l,R+(n−u−1)ceil(R/(u−l+1))) when u<n, else b+lR+n−l. Maximum over both orientations. Review (checked) Sorted h smallest votes total ≥R forces all later ≥ceil(R/h). First visits and final mimic add indicated terms. Upper conditional on 039–041.  
**Artifacts:** REVIEW.tsv L78, THREE/RESULTS_INDEX.md L225 symmetric.md §038, formula.py, formula.log.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-079 | THREE-039 Constructive strategy**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-038 achievable by initial pass then smallest active margin. Sorted gaps and sum of minorities determine accessible weights. Review (checked) Minorities cost d regardless of input, changed coordinates cost their margins additionally. Cheapest crossing on either side determines feasibility since mixed flips only add cost.  
**Artifacts:** REVIEW.tsv L79, THREE/RESULTS_INDEX.md L231 symmetric.md §039, greedy.py rule 0.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-080 | THREE-040 Two peaks force stability**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent (Unconditional) In nontrivial band geometry of 120/THREE-039, peaks summing to at most b+2 give sensitivity bound. Above it no tie can occur between first peak attainments, later peak on pivotal side. Review (checked) Before later g peak fewer than v dissents possible, preserving earlier leaders. Both crossing multipliers ≥2 contradict g+v>b. Earlier common minimum forces v≤b/2 hence later lower crossing singleton.  
**Artifacts:** REVIEW.tsv L80, THREE/RESULTS_INDEX.md L237 symmetric.md §040.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-081 | THREE-071 Unique mod-three exception**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-070. Distinct integer bills agreeing on residues 0,1 mod 3 must be (33,60,104),(39,66,92) scaled by a common positive integer. Sampled minimum defects pin down J and rotation, discriminants 313,265 exclude cross pairs. Review (pending) Read proof and independently reconstruct Unique mod-three exception  
**Artifacts:** REVIEW.tsv L81, THREE/RESULTS_INDEX.md L423 robust.md §071, mod3.py, mod3.log.. No local control_outcome returned.  
**Priority:** high

**R-ONE-082 | THREE-072 Adaptive quote bounds**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Open / Diagnostic) 120/THREE-036,070. Proved 3f+2 lower via parity star and 4f+3 upper via three-coordinate verification for known N≥197. Exact general count open. Review (context) Retain linked direction or control  
**Artifacts:** REVIEW.tsv L82, THREE/RESULTS_INDEX.md L429 robust.md §072, starquote.py, starquote.log.. No local control_outcome returned.  
**Priority:** high

**R-ONE-083 | THREE-073 Finite mask searches missed the third obstruction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent (Control / Failed-as-declared) 120/THREE-070 supersedes fractional cost 2 from restricted period samples with prices ≤42. Other trials include affine placeholder, known-slope fibers, 80% agreements and disjoint alternatives. No native controls. Review (context) Retain linked direction or control  
**Artifacts:** REVIEW.tsv L83, THREE/RESULTS_INDEX.md L435 robust.md §073, starquote.py, starfib.py, fibsep.py, largesep.py, agree.py, robust.py, quotelp.py, quotelp2.py and corresponding logs.. No local control_outcome returned.  
**Priority:** medium

**R-ONE-084 | THREE-074 Hidden conic and exchange symmetry**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-053. J=2a−p,K=(2a+p−c)/2 give S=7a−2(J+K), z=λ−S=a−JK/a. The conic (7) controls joint fibers and gives a real continuum at S=28,z=4 distinguishable at V₁. Review (pending) Read proof and independently reconstruct Hidden conic and exchange symmetry  
**Artifacts:** REVIEW.tsv L84, THREE/RESULTS_INDEX.md L441 orbit.md §074, Conic.lean.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-085 | THREE-075 Uniform bound on slope multiplicity**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-074. Integer S≤N. Primitive representations split into O(τ(|H|)) classes after summing over square divisors, with O(log N) members each. log₂ M(N)≤(4+o(1)) log N/log log N. Review (pending) Read proof and independently reconstruct Uniform bound on slope multiplicity  
**Artifacts:** REVIEW.tsv L85, THREE/RESULTS_INDEX.md L447 orbit.md §075 equation (7), Conic.lean classUnit.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-086 | THREE-076 Independent small perturbations**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-074. For fixed 0<η<1, find Ω_η(B^η) integers n in [B,2B) with private primes >B^η on n²−33. All subset products of their ratios are distinct. Review (pending) Read proof and independently reconstruct Independent small perturbations  
**Artifacts:** REVIEW.tsv L86, THREE/RESULTS_INDEX.md L453 orbit.md §076, Conic.lean generator and normMul.. No local control_outcome returned.  
**Priority:** high

**R-ONE-087 | THREE-077 Sharp information order**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-074–076. For integer prices, log₂ M(N)=Θ(log N/log log N), normalized liminf ≥1/2. λ=8S/7 common, V₁ alone separates construction. Leading constant resolved by THREE-084. Review (pending) Read proof and independently reconstruct Sharp information order  
**Artifacts:** REVIEW.tsv L87, THREE/RESULTS_INDEX.md L459 orbit.md §077.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-088 | THREE-078 12 bits in one quote**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-077. 4096-row SAMcalc quote plan with 282-bit S and common λ. Minimal sets ((1,),). Review (pending) Read proof and independently reconstruct 12 bits in one quote  
**Artifacts:** REVIEW.tsv L88, THREE/RESULTS_INDEX.md L465 orbit.md §078, orbit.py, orbit.log.. No local control_outcome returned.  
**Priority:** high

**R-ONE-089 | THREE-079 Conic Lean checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-074–076. Five Lean theorems checking the transform, norm law, generator and class unit after divisibility. Review (pending) Read proof and independently reconstruct Conic Lean checks  
**Artifacts:** REVIEW.tsv L89, THREE/RESULTS_INDEX.md L471 REPORT.md §079, Conic.lean, Conic.log, LEAN_INDEX.md.. No local control_outcome returned.  
**Priority:** high

**R-ONE-090 | THREE-080 Difference labels sharpen the entropy upper bound**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-075. Difference norm divisible by d². Prime-power labels modulo divisor F of H truncated near N² distinguish each dyadic bin. At most 2L/G+O(L/G²) bits for L=log N,G=log L. Review (pending) Read proof and independently reconstruct Difference labels sharpen the entropy upper bound  
**Artifacts:** REVIEW.tsv L90, THREE/RESULTS_INDEX.md L477 sharp.md §080.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-091 | THREE-091 Exact symmetric gap formula**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-038. Unit weights, all binary words, arbitrary target of Hamming weight. Equation (12) removes dominated gaps. Eventual bill by 4n³, slope from one distant quote after public parameters. Review (pending) Read proof and independently reconstruct Exact symmetric gap formula  
**Artifacts:** REVIEW.tsv L91, THREE/RESULTS_INDEX.md L543 gaps.md §091, gaps.py, gaps.log.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-092 | THREE-092 Few potential tied gaps**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-080,091. q divides h, h−1 divides qC. Labels gcd(h−1,F) with M/F≤q bound log count by (log 2+o(1)) log n/log log n. Gives period and eventual bill count upper bounds. Review (pending) Read proof and independently reconstruct Few potential tied gaps  
**Artifacts:** REVIEW.tsv L92, THREE/RESULTS_INDEX.md L549 gaps.md §092.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-093 | THREE-093 Recovering the eventual bill**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-092. Large tied candidates have isolated budgets via congruence and union bound. Small candidates have only trivial ties. At most one query per candidate after public parameters for large C. Review (pending) Read proof and independently reconstruct Recovering the eventual bill  
**Artifacts:** REVIEW.tsv L93, THREE/RESULTS_INDEX.md L555 gaps.md §093.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-094 | THREE-094 Programming a symmetric target**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-091. Separated pairs of cuts with prescribed h−1 dividing C have slope one above baseline. For the stated size, spacing and nondivisibility hypotheses each budget h reads its bit. Exact period lcm of selected lengths. Review (pending) Read proof and independently reconstruct Programming a symmetric target  
**Artifacts:** REVIEW.tsv L94, THREE/RESULTS_INDEX.md L561 gaps.md §094, readbits.py.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-095 | THREE-095 Sharp growth of periods, capacities and query counts**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-081,092–094,096. Random separated divisors u and multiplier M give private primes for h=Mu+1. log log P, log Q and log log K all asymptotic to (log 2)log n/log log n. Review (pending) Read proof and independently reconstruct Sharp growth of periods, capacities and query counts  
**Artifacts:** REVIEW.tsv L95, THREE/RESULTS_INDEX.md L567 gaps.md §095 and equation (11).. No local control_outcome returned.  
**Priority:** highest

**R-ONE-096 | THREE-096 Exact robust retrieval of stored bits**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-094,035. For k selectable gaps and f false quotes, costs k(f+1)+f adaptive and k(2f+1) fixed even with arbitrary named budgets. Review (pending) Read proof and independently reconstruct Exact robust retrieval of stored bits  
**Artifacts:** REVIEW.tsv L96, THREE/RESULTS_INDEX.md L573 gaps.md §096, readbits.log.. No local control_outcome returned.  
**Priority:** high

**R-ONE-097 | THREE-097 Gap compression checks and 1002-digit cycle**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-091–096. All 22396 comparisons pass. 18 and 286 visible lengths with 25- and 1002-digit periods. Verified SAMcalc 4-gap quote plans at f≤2. Review (pending) Read proof and independently reconstruct Gap compression checks and 1002-digit cycle  
**Artifacts:** REVIEW.tsv L97, THREE/RESULTS_INDEX.md L579 gaps.md §097, gaps.py, gaps.log, readbits.py, readbits.log, formula.py.. No local control_outcome returned.  
**Priority:** high

**R-ONE-098 | THREE-098 Packing all positive-slope gaps**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-091. At most O(n^(1/3)) gap parameters needed by disjoint interval spacing. Entire symmetric price dictionary uses O(n^(1/3) log n) bits per member. Review (pending) Read proof and independently reconstruct Packing all positive-slope gaps  
**Artifacts:** REVIEW.tsv L98, THREE/RESULTS_INDEX.md L585 transient.md §098.. No local control_outcome returned.  
**Priority:** high

**R-ONE-099 | THREE-099 An independent transient array**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-091,096,098. Independent digits at k=Θ(n^(1/3)) budgets with H=Θ(n^(1/3)) choices per position. Bills identical outside those positions. Exact k(f+1)+f adaptive and k(2f+1) fixed under f false quotes. Review (pending) Read proof and independently reconstruct An independent transient array  
**Artifacts:** REVIEW.tsv L99, THREE/RESULTS_INDEX.md L591 transient.md §099 equation (13), transient.py.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-100 | THREE-100 A single hidden transient needs square-root search**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-099. d=100H², H=floor(√(n/500)). A single insertion differs only at named h. Hence Ω(√n) adaptive quotes even with common eventual law. Review (pending) Read proof and independently reconstruct A single hidden transient needs square-root search  
**Artifacts:** REVIEW.tsv L100, THREE/RESULTS_INDEX.md L597 transient.md §100, transient.py.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-101 | THREE-121 Restrictions on two-map grids**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Open / Diagnostic) 120/THREE-112,113. Each of 228 feasible masks misses a permutation on each of three grids. 456 ordered disjoint pairs. General five-position attempt timed out in 3 seconds, linear test with opposite split gives a witness. Review (context) Retain linked direction or control  
**Artifacts:** REVIEW.tsv L101, THREE/RESULTS_INDEX.md L723 checks.md §121, makegrid.py, makegrid2.py, grid.cpp, gridslice.cpp, locallin.cpp, gridtest.py, slicetest.py, extendviews.py, matching logs of six checks.. No local control_outcome returned.  
**Priority:** medium

**R-ONE-102 | THREE-122 No-feedback threshold at four switches**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-002,004,008,009. For n≥3 both observation models satisfy n+3≤log₂ M₃(n)≤min(2n,n+6+n%2). GF(4) convolution (1565,1865) omitting first and last whole pairs. A nonzero word has at least five runs. Resolves 009. Review (pending) Read proof and independently reconstruct No-feedback threshold at four switches  
**Artifacts:** REVIEW.tsv L102, THREE/RESULTS_INDEX.md L729 compact.md §122, six.py, six.log, Runs.lean, Runs3.log, peer notes.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-103 | THREE-123 Finite invariant for all lengths**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-122. 2707 reachable triples, 10827 transitions, exits at 5 or 6. SAMcalc on 1137 schedules at eight positions plus three 120-sample checks. Lean RunBound.fromFirst gives all finite paths. Initial generator lacked PYTHONPATH and intermediate if_neg warnings corrected. Review (pending) Read proof and independently reconstruct Finite invariant for all lengths  
**Artifacts:** REVIEW.tsv L103, THREE/RESULTS_INDEX.md L735 compact.md §§123,128, six.py, six.log, makecert.py, runsExtra, Runs.lean, Runs.initial.log, Runs.log, Runs2.log, Runs3.log.. No local control_outcome returned.  
**Priority:** highest

**R-ONE-104 | THREE-124 A scalar finite filter obstruction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-004. Any binary input polynomial filter to two output bits has a nonzero finite input yielding ≤3 runs. An endpoint-visible projection divides a binomial after removing delay. Explains search through memory seven. Review (pending) Read proof and independently reconstruct A scalar finite filter obstruction  
**Artifacts:** REVIEW.tsv L104, THREE/RESULTS_INDEX.md L741 compact.md §124, conv.py, conv.log.. No local control_outcome returned.  
**Priority:** high

**R-ONE-105 | THREE-125 Systematic transfer searches**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent (Control / Failed-as-declared) 120/THREE-124. A=G=I always has a two-step return. No four-run survivor in sampled binary dimensions 3..7 or GF(4) companion search through dimension five. Design replaced by 126. Local trials. Review (context) Retain linked direction or control  
**Artifacts:** REVIEW.tsv L105, THREE/RESULTS_INDEX.md L747 compact.md §§125,128, state.py, trans.cpp, trans4.cpp and matching logs.. No local control_outcome returned.  
**Priority:** medium

**R-ONE-106 | THREE-126 Equal endpoint polynomials and puncturing**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-125. First pair (1033,1741) gave n+10 then n+8 even. Degree five sweep yielded 270 viable pairs, two permit dropping the entire two endpoint pairs, leading to 122. Review (pending) Read proof and independently reconstruct Equal endpoint polynomials and puncturing  
**Artifacts:** REVIEW.tsv L106, THREE/RESULTS_INDEX.md L753 compact.md §§126,128, both.cpp, bothall.cpp, convolution.py, punct.py, punct.cpp, punctboth.cpp, both.log, bothall.log, convolution.log, punct.log, punctboth.log, peer notes.. No local control_outcome returned.  
**Priority:** high

**R-ONE-107 | THREE-127 Short termination search**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent (Control / Failed-as-declared) 120/THREE-110,126. 1000 random restarts with six to eight terminal symbols attained 11,3,1 failing normalized states. Replaced by the changed pair in 122. Local trials. Review (context) Retain linked direction or control  
**Artifacts:** REVIEW.tsv L107, THREE/RESULTS_INDEX.md L759 compact.md §§127–128, enddata.py, enddata.log, ends.cpp, ends6.log, ends7.log, ends8.log.. No local control_outcome returned.  
**Priority:** low

**R-ONE-108 | THREE-128 Sharp additive constants**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Open / Diagnostic) 120/THREE-008,011,122. Best bounded redundancy for three switches and leading constant above four still open. Review (context) Retain linked direction or control  
**Artifacts:** REVIEW.tsv L108, THREE/RESULTS_INDEX.md L765 compact.md §128, switches.md.. No local control_outcome returned.  
**Priority:** high

**R-ONE-109 | THREE-129 Five-deletion search**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent (Control / Failed-as-declared) 120/THREE-126. 89100 fixed deletion tests on first ten positions and final pair yield no five-deletion scheme under the stated exit condition. Local trials. Review (context) Retain linked direction or control  
**Artifacts:** REVIEW.tsv L109, THREE/RESULTS_INDEX.md L771 finalcontrol.md, hole.py, hole.cpp, hole.log.. No local control_outcome returned.  
**Priority:** medium

**R-ONE-110 | THREE-130 Signed digit colors isolate through five**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) 120/THREE-115,116. Recording first differing values plus coordinate comparison signs isolates a unique edge on each 2–5 set. A 2×3 grid has multiplicities 3,3,3,2,2,2. Tests on all such subsets of 27 ternary and 16 quaternary words. Review (pending) Read proof and independently reconstruct Signed digit colors isolate through five  
**Artifacts:** REVIEW.tsv L110, THREE/RESULTS_INDEX.md L777 signed.md, signed.py, signed.log.. No local control_outcome returned.  
**Priority:** high

**R-ONE-111 | FOUR-081 Wrapped versus ordinary progressions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-075,079,080. Ordinary p=14 menu first missed cyclic target, onset 14. Four additional generators restore it. Threshold sharing, 300 exact cover checks and six True SAMcalc 3.5.0 verified policies including mixed step-three menu. Review (pending) Read proof and independently reconstruct Wrapped versus ordinary progressions  
**Artifacts:** REVIEW.tsv L111, FOUR/RESULTS_INDEX.md L481 REPORT.md §FOUR-081, onset.md, progression.py, progression-first.log, progression.log, progression.pkl.gz. No local control_outcome returned.  
**Priority:** high

**R-ONE-112 | FOUR-082 Sharp transient profile**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-080. Sorted exceptional counts q_(i)≤max(0,min(i,M−1)−1). For M≥p total ≤(p−1)(p−2)/2 with equality forcing all optimal sizes to be prefixes of repeated p−1. Review (pending) Read proof and independently reconstruct Sharp transient profile  
**Artifacts:** REVIEW.tsv L112, FOUR/RESULTS_INDEX.md L487 REPORT.md §FOUR-082, onset.md. No local control_outcome returned.  
**Priority:** high

**R-ONE-113 | FOUR-083 Hidden residue in the fixed bill**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-049,079. q+1 equal dimension tables O(log q), common affine adaptive price, fixed (t+4)D+1 plus an optional indicator b≡j mod q. Review (pending) Read proof and independently reconstruct Hidden residue in the fixed bill  
**Artifacts:** REVIEW.tsv L113, FOUR/RESULTS_INDEX.md L493 REPORT.md §FOUR-083, oracle.md. No local control_outcome returned.  
**Priority:** highest

**R-ONE-114 | FOUR-084 Exact randomized identification and decision**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-083. q exact price queries. Error ε<1/2 needs ceil(q(1−2ε)/(1−ε)) for affineness, ceil((1−ε)(q+1)−1) for identification. Review (pending) Read proof and independently reconstruct Exact randomized identification and decision  
**Artifacts:** REVIEW.tsv L114, FOUR/RESULTS_INDEX.md L499 REPORT.md §FOUR-084, oracle.md, outbox.jsonl. No local control_outcome returned.  
**Priority:** high

**R-ONE-115 | FOUR-085 One exceptional quote ever**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-083,084. Adding size 2q+2j+1 at charge one removes every exception except b=j. Same bounds even given common infinite tail. Review (pending) Read proof and independently reconstruct One exceptional quote ever  
**Artifacts:** REVIEW.tsv L115, FOUR/RESULTS_INDEX.md L505 REPORT.md §FOUR-085, oracle.md. No local control_outcome returned.  
**Priority:** highest

**R-ONE-116 | FOUR-086 Finite horizon for fixed prices**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-055. At n≥2, r=binom(n,2), H=r^ceil(r/2), L=(2^n+1)H. For some d≤H, F(D+d)=F(D)+αd for D≥(d−1)L via integral cone decomposition. Review (pending) Read proof and independently reconstruct Finite horizon for fixed prices  
**Artifacts:** REVIEW.tsv L116, FOUR/RESULTS_INDEX.md L511 REPORT.md §FOUR-086, oracle.md. No local control_outcome returned.  
**Priority:** highest

**R-ONE-117 | FOUR-087 Doubly exponential price learning**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-084–086. Worst-case quote count to decide fixed affineness or learn the fixed bill with fixed truthful price ≤S is 2^(2^Θ(S)), even with adaptive quotes and any fixed error below 1/2. Review (pending) Read proof and independently reconstruct Doubly exponential price learning  
**Artifacts:** REVIEW.tsv L117, FOUR/RESULTS_INDEX.md L517 REPORT.md §FOUR-087, oracle.md, outbox.jsonl. No local control_outcome returned.  
**Priority:** highest

**R-ONE-118 | FOUR-088 Isolated quote tests**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-085. 40 SAMcalc 3.5.0 fixed verifications at q=4, plus 48 direct compressed attainment checks at q=65536,2^64. Review (pending) Read proof and independently reconstruct Isolated quote tests  
**Artifacts:** REVIEW.tsv L118, FOUR/RESULTS_INDEX.md L523 REPORT.md §FOUR-088, oracle.md, oraclecheck.py, progression.py, oraclecheck.pkl.gz, oraclecheck.log. No local control_outcome returned.  
**Priority:** high

**R-ONE-119 | FOUR-089 Improved determinant and support bounds**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-086. Binary differences modulo two give Cramer cancellation by 2^max(0,s−n). Minimum support k has 2^k≤(k+1)^(r+1). Use B and L=KB from horizon.md in the horizon law. Review (pending) Read proof and independently reconstruct Improved determinant and support bounds  
**Artifacts:** REVIEW.tsv L119, FOUR/RESULTS_INDEX.md L529 REPORT.md §FOUR-089, horizon.md. No local control_outcome returned.  
**Priority:** high

**R-ONE-120 | FOUR-090 Two-window affine test**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-087,089. First B budgets and T..T+B certify affineness, T=KB². Double log complexity between S−O(1) and 2S+log₂ S+O(1). Review (pending) Read proof and independently reconstruct Two-window affine test  
**Artifacts:** REVIEW.tsv L120, FOUR/RESULTS_INDEX.md L535 REPORT.md §FOUR-090, horizon.md. No local control_outcome returned.  
**Priority:** highest

**R-ONE-121 | FOUR-111 Radius two resolves the next four sizes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-110. n=13..16 stabilize in five iterations with excess two, so price ceil(log₂ n)+3b for 3≤n≤16. At n=29..32 one error forces at least nine, exceeding the formula. Review (pending) Read proof and independently reconstruct Radius two resolves the next four sizes  
**Artifacts:** REVIEW.tsv L121, FOUR/RESULTS_INDEX.md L661 REPORT.md §FOUR-111, clipped.md, latticetwo.py, latticetwo.log, latticetwo.pkl.gz. No local control_outcome returned.  
**Priority:** highest

**R-ONE-122 | FOUR-112 Single-representative score certificates**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-109. Monotone defects on a clipped sorted lattice with one verified cut per state lift to a global top-three supersolution. Review (pending) Read proof and independently reconstruct Single-representative score certificates  
**Artifacts:** REVIEW.tsv L122, FOUR/RESULTS_INDEX.md L667 REPORT.md §FOUR-112, clamp.md, clamp.cpp, clampcheck.py. No local control_outcome returned.  
**Priority:** highest

**R-ONE-123 | FOUR-113 Exact all-subset binary price through 64**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-110–112. All b≥1 costs 3b+K with K=2,3,4,5,6,7 on successive intervals starting at 3 and ending 4,8,16,28,50,64. n=51 first split requires 259>256. Review (pending) Read proof and independently reconstruct Exact all-subset binary price through 64  
**Artifacts:** REVIEW.tsv L123, FOUR/RESULTS_INDEX.md L673 REPORT.md §FOUR-113, clamp.md, c28.2, c50.3, c64.2, corresponding .log, verify50.log, clampcheck.log. No local control_outcome returned.  
**Priority:** highest

**R-ONE-124 | FOUR-114 Radius and transcript controls**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent (Control / Failed-as-declared) DRX-000120 FOUR-109–113. Radius one stalls in 35 sweeps at six sizes; radius two exceeds cap at 80,100. Radius three verifies 49,50,51 with defects 4,4,5. Finite histogram controls attain 28 through b=3 and 50 through b=2. Local controls without native control task. Review (context) Retain linked direction or control  
**Artifacts:** REVIEW.tsv L124, FOUR/RESULTS_INDEX.md L679 REPORT.md §FOUR-114, clamp.md, latticemore.py, latticemore.log, c*.2.log, c49.3, verify49.log, c51.3, c51.3.log, verify51.log, finitevolume.py, finitevolume.log. No local control_outcome returned.  
**Priority:** high

**R-ONE-125 | FOUR-115 Golden-ratio window**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-107, TWO-038 tilt. Full binary K=sup_b(V_n(b)−3b) lies between log_φ n−½log_φ log_φ n−O(1) and log_φ n+O(1) by tilted volume and zero-pair stack correction. Review (pending) Read proof and independently reconstruct Golden-ratio window  
**Artifacts:** REVIEW.tsv L125, FOUR/RESULTS_INDEX.md L685 REPORT.md §FOUR-115, golden.md. No local control_outcome returned.  
**Priority:** high

**R-ONE-126 | FOUR-116 Binary moving-front problem**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Open / Diagnostic) DRX-000120 FOUR-115, TWO-038. Warmup reaches A_j≤φ^j for n≤c√K φ^K. Permanent leader controller with the two stated inequalities would sharpen K to the lower window. Resolved by FOUR-117. Review (context) Retain linked direction or control  
**Artifacts:** REVIEW.tsv L126, FOUR/RESULTS_INDEX.md L691 REPORT.md §FOUR-116, golden.md. No local control_outcome returned.  
**Priority:** highest

**R-ONE-127 | FOUR-117 Sharp unrestricted binary asymptotic capacity**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-115,116,107 and TWO-038. Capacity at 3b+K for every b is Θ(√K φ^K). No-adjacent-ones words with at most (2j−k)/3 ones allocate rivals of a leader at −k. Resolves FOUR-116. Review (pending) Read proof and independently reconstruct Sharp unrestricted binary asymptotic capacity  
**Artifacts:** REVIEW.tsv L127, FOUR/RESULTS_INDEX.md L697 REPORT.md §FOUR-117, fibonacci.md, golden.md, outbox.jsonl. No local control_outcome returned.  
**Priority:** highest

**R-ONE-128 | FOUR-118 Color the initial one**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-117. Counting an initial one twice preserves the recurrence and improves ordinary capacities to 2,4,5,8,12,19,… Review (pending) Read proof and independently reconstruct Color the initial one  
**Artifacts:** REVIEW.tsv L128, FOUR/RESULTS_INDEX.md L703 REPORT.md §FOUR-118, fibonacci.md. No local control_outcome returned.  
**Priority:** high

**R-ONE-129 | FOUR-119 Capacity calculations and additional exact bills**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-113,117,118. 84168 inequality checks per version. Colored K=7,8 certify 65,128. Exact 7+3b at n=65, 8+3b at 90..128 for b≥2. K=256 finite ratios 0.47474 and 0.65608. Review (pending) Read proof and independently reconstruct Capacity calculations and additional exact bills  
**Artifacts:** REVIEW.tsv L129, FOUR/RESULTS_INDEX.md L709 REPORT.md §FOUR-119, fibonacci.md, fibcheck.py, fibcheck.log, fibplus.py, fibplus.log. No local control_outcome returned.  
**Priority:** high

**R-ONE-130 | FOUR-120 Sharp binary capacity constant**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-115–119. With p=φ^(−2)/2 and C=(1−φ^(−3))√(2πp(1−p)/(1−3p)), N(K)~C√K φ^K, attaining the minimum transcript bound asymptotically. Moving heat plus integer Fibonacci reserve. Review (pending) Read proof and independently reconstruct Sharp binary capacity constant  
**Artifacts:** REVIEW.tsv L130, FOUR/RESULTS_INDEX.md L715 REPORT.md §FOUR-120, sharp.md, outbox.jsonl. No local control_outcome returned.  
**Priority:** highest

**R-ONE-131 | FOUR-121 Relative error approach**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-120. Relative error O(√(log K/K)) via logistic leader factor and tilted away-from-mean estimate. Review (pending) Read proof and independently reconstruct Relative error approach  
**Artifacts:** REVIEW.tsv L131, FOUR/RESULTS_INDEX.md L721 REPORT.md §FOUR-121, sharp.md. No local control_outcome returned.  
**Priority:** highest

**R-ONE-132 | FOUR-122 Relative error O(log K/K)**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-120,121 with TWO notes at 6238 and 6273. Interpolating the word capacities and tilted heat permits a logarithmic threshold strip. N(K)=C√Kφ^K(1+O(log K/K)). Review (pending) Read proof and independently reconstruct Relative error O(log K/K)  
**Artifacts:** REVIEW.tsv L132, FOUR/RESULTS_INDEX.md L727 REPORT.md §FOUR-122, interpolate.md, outbox.jsonl. No local control_outcome returned.  
**Priority:** highest

**R-ONE-133 | FOUR-123 Single-budget transition**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-110,120–122. With u=max(0,pK/v−b)=O(√K), ratio N(K,b)/(C√Kφ^K)=exp(v³u²/(2Kp(1−p)))·(1+O(log K/√K)). Flat side relative O(log K/K). Review (pending) Read proof and independently reconstruct Single-budget transition  
**Artifacts:** REVIEW.tsv L133, FOUR/RESULTS_INDEX.md L733 REPORT.md §FOUR-123, critical.md, outbox.jsonl. No local control_outcome returned.  
**Priority:** highest

**R-ONE-134 | FOUR-124 Transcript efficiency on the whole approach from below**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-122,123 and TWO notes 6450,6469. For b≤pK/v with difference o(K), N(K,b) asymptotically attains the transcript bound. Use a moving logistic center and cut the heat at k>j/3. Review (pending) Read proof and independently reconstruct Transcript efficiency on the whole approach from below  
**Artifacts:** REVIEW.tsv L134, FOUR/RESULTS_INDEX.md L739 REPORT.md §FOUR-124, moderate.md. No local control_outcome returned.  
**Priority:** highest

**R-ONE-135 | FOUR-125 Minimum tilt removes the window split**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-124,122 and TWO note 6484. For η=max(1/K,(pK/v−b)/K)→0 from b≤pK/v, the relative error to the exact transcript bound is O(η log(1/η)). Review (pending) Read proof and independently reconstruct Minimum tilt removes the window split  
**Artifacts:** REVIEW.tsv L135, FOUR/RESULTS_INDEX.md L745 REPORT.md §FOUR-125, moderate.md. No local control_outcome returned.  
**Priority:** highest

**R-ONE-136 | FOUR-126 Constant-factor efficiency away from criticality**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-120,124. For every fixed ζ>0, N(K,b) is at least c_ζ times the transcript bound when b/(K+3b)≤p−ζ. Restrict thresholds to j≤s−1 for s questions left and change attenuation at z=1/7. Review (pending) Read proof and independently reconstruct Constant-factor efficiency away from criticality  
**Artifacts:** REVIEW.tsv L136, FOUR/RESULTS_INDEX.md L751 REPORT.md §FOUR-126, global.md. No local control_outcome returned.  
**Priority:** highest

**R-ONE-137 | FOUR-127 Universal bounded price error**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-110,122,125,126. K₀ least K with all transcript bounds at j≤b permitting n gives V_n(b)=3b+K₀+O(1) uniformly n≥3. Error ≤1 eventually for K₀→∞ and liminf b/(K₀+3b)≥p. Review (pending) Read proof and independently reconstruct Universal bounded price error  
**Artifacts:** REVIEW.tsv L137, FOUR/RESULTS_INDEX.md L757 REPORT.md §FOUR-127, global.md. No local control_outcome returned.  
**Priority:** highest

**R-ONE-138 | FOUR-128 Exact leading volume at vanishing error fraction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-117,126,127. As z=b/(K+3b)→0 the ratio N(K,b)/S(K,b) tends to one. Stop with L=floor(½log₂(1/z)) questions left. Solve positive-error rows by permanent controller, fit zero-error rows into unused leaves. Review (pending) Read proof and independently reconstruct Exact leading volume at vanishing error fraction  
**Artifacts:** REVIEW.tsv L138, FOUR/RESULTS_INDEX.md L763 REPORT.md §FOUR-128, sparseerrors.md. No local control_outcome returned.  
**Priority:** highest

**R-ONE-139 | FOUR-129 Sparse residual finishing lemma**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-126,128. With L questions and n_d≤C₁2^L w^d+L³ rows at each remaining allowance 1≤d≤L/10, all solvable when Lw≤c₀(C₁) and L sufficiently large. Review (pending) Read proof and independently reconstruct Sparse residual finishing lemma  
**Artifacts:** REVIEW.tsv L139, FOUR/RESULTS_INDEX.md L769 REPORT.md §FOUR-129, exactsparse.md. No local control_outcome returned.  
**Priority:** highest

**R-ONE-140 | FOUR-130 Exact through square-root error counts**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-129,128 and TWO note 6805. For all large T and 1≤b≤c√T the exact capacity equals the sphere floor or one less, determined by the prefix slack gcd recursion. A one-row slack induction improves the preliminary three-row estimate. Review (pending) Read proof and independently reconstruct Exact through square-root error counts  
**Artifacts:** REVIEW.tsv L140, FOUR/RESULTS_INDEX.md L775 REPORT.md §FOUR-130, exactsparse.md, ../TWO/poiss.py testmenu, outbox.jsonl. No local control_outcome returned.  
**Priority:** highest

**R-ONE-141 | FOUR-141 Consecutive binomial gcd ratio**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-136. G_t/G_{t+1}=(T−t)/gcd(T−t,lcm(b−t+1..b)) by prime-power counting. Running diagonal gcd gives O(b) integer operations. Review (pending) Read proof and independently reconstruct Consecutive binomial gcd ratio  
**Artifacts:** REVIEW.tsv L141, FOUR/RESULTS_INDEX.md L841 REPORT.md §FOUR-141, collision.md, merges.py fast, ratios.py, ratios.log, outbox.jsonl. No local control_outcome returned.  
**Priority:** highest

**R-ONE-142 | FOUR-142 Necessary terminal collision conditions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-136,141. At last q_j>a=v₂(n−n′), equal sums for distinct strings require d=v₂(G_j/G_{j+1})=q_j, b−j≥a+1 and 2^(d+floor(log₂ j))≤T−j. Sum plus floor(log₂ T) low bits suffices. Least period 2^p_b. Review (pending) Read proof and independently reconstruct Necessary terminal collision conditions  
**Artifacts:** REVIEW.tsv L142, FOUR/RESULTS_INDEX.md L847 REPORT.md §FOUR-142, collision.md. No local control_outcome returned.  
**Priority:** high

**R-ONE-143 | FOUR-143 Intermediate bit loss and recovery**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-136. T=151,b=15,n=1,3. L₈ differs, L₉ and L₁₀ coincide, L₁₁ differs. Review (pending) Read proof and independently reconstruct Intermediate bit loss and recovery  
**Artifacts:** REVIEW.tsv L143, FOUR/RESULTS_INDEX.md L853 REPORT.md §FOUR-143, collision.md, ratios.log, ratios.py. No local control_outcome returned.  
**Priority:** high

**R-ONE-144 | FOUR-144 Does terminal compression lose any bit?**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Open / Diagnostic) DRX-000120 FOUR-140–143. No terminal collision at b=2..219, T=1025b+1..1025b+1024. Only 3 triples pass magnitude filter there. Parallel 2b range has 253 candidates. General terminal injectivity open. Review (context) Retain linked direction or control  
**Artifacts:** REVIEW.tsv L144, FOUR/RESULTS_INDEX.md L859 REPORT.md §FOUR-144, collision.md, merges.py, merges.log, tailsearch.py, tailsearch.log, ratios.py, ratios.log. No local control_outcome returned.  
**Priority:** high

**R-ONE-145 | FOUR-145 Binary precision in the sphere volume**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-136,137. h=2^r≤b<2h. On classes s=(T−1) mod 2h containing the bits of b−h, v₂(ΔW)=v₂(ΔT)−r. p_b=b for s≥h, else max(s+1,b−v₂W). All counts b−h+1..b occur. Review (pending) Read proof and independently reconstruct Binary precision in the sphere volume  
**Artifacts:** REVIEW.tsv L145, FOUR/RESULTS_INDEX.md L865 REPORT.md §FOUR-145, spectrum.md, spectrum.py. No local control_outcome returned.  
**Priority:** highest

**R-ONE-146 | FOUR-146 Complete power-of-two information spectrum**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-138,145. For b a power of two, density of p_b≤k equals k/(b·2^(b−k)), 1≤k≤b. Least period b·2^(b−1) with one parity-only class. Mean loss 1−2/b+2^(1−b)/b. Review (pending) Read proof and independently reconstruct Complete power-of-two information spectrum  
**Artifacts:** REVIEW.tsv L146, FOUR/RESULTS_INDEX.md L871 REPORT.md §FOUR-146, spectrum.md, outbox.jsonl. No local control_outcome returned.  
**Priority:** highest

**R-ONE-147 | FOUR-147 Spectrum enumeration**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-145–146. Eligible formula comparisons through b=64. Double-period cumulative counts k·2^k at b=1,2,4,8,16. Review (pending) Read proof and independently reconstruct Spectrum enumeration  
**Artifacts:** REVIEW.tsv L147, FOUR/RESULTS_INDEX.md L877 REPORT.md §FOUR-147, spectrum.md, spectrum.py, spectrum.log. No local control_outcome returned.  
**Priority:** high

**R-ONE-148 | FOUR-148 Polynomial compression of all information histories**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-136,141. For each b, histories (p₁,…,p_b) over T have exact density distribution computable in polynomial bit time with ≤1+(b+v₂b!)(b−1+b(b−1)/2) residue classes. Normalize by B_t and subdivide by reduced polynomial root multiplicities. Review (pending) Read proof and independently reconstruct Polynomial compression of all information histories  
**Artifacts:** REVIEW.tsv L148, FOUR/RESULTS_INDEX.md L883 REPORT.md §FOUR-148, atlas.md, atlas.py. No local control_outcome returned.  
**Priority:** highest

**R-ONE-149 | FOUR-149 Mean loss at most the digit sum**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-137,148. h greatest power of two ≤b. Average b−p_b ≤popcount(b)−1/h from mean capped valuation of a monic polynomial bounded by degree. Review (pending) Read proof and independently reconstruct Mean loss at most the digit sum  
**Artifacts:** REVIEW.tsv L149, FOUR/RESULTS_INDEX.md L889 REPORT.md §FOUR-149, atlas.md, outbox.jsonl. No local control_outcome returned.  
**Priority:** highest

**R-ONE-150 | FOUR-150 Exact distribution runs through b=70**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent (Unconditional) DRX-000120 FOUR-146,148–149. Every count realized b≤70. For b=64, 6189 leaves and 2017 profiles over terminal period 2^69. Mean loss at 27 and 46 differs from popcount(b)−2/h. Review (pending) Read proof and independently reconstruct Exact distribution runs through b=70  
**Artifacts:** REVIEW.tsv L150, FOUR/RESULTS_INDEX.md L895 REPORT.md §FOUR-150, atlas.md, atlas.py, atlas.log, atlas70.log. No local control_outcome returned.  
**Priority:** high

