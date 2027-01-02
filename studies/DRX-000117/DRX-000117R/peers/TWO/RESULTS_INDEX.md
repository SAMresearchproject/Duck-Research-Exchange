# TWO review index

All parent IDs are DRX-000117. Source files are relative to the parent peer ONE root. Row numbers refer to the headerless REVIEW.tsv. Each indexed parent entry retains its original classification alongside the review state. Local checks use Python 3.12.3 with -B in replay/ or games/ and SAMcalc 3.3.0 where imported. See replay/README.md, games/README.md and CONNECTIONS.md §Dependency map for this review. No control_outcome returned unless separately stated.

**R-TWO-001 | Sharp all-budget four-site law**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-18. Parent Unconditional. SAM observation. Free nontrivial finite group states on m≥1 disjoint four-site faces, unit within-face ratios, b substitutions total. Deterministic adaptive full relative cost 3m if b=0 and (2m+1)(b+1) otherwise. Also exact for common D4 cube record at m=2, giving limiting fixed/adaptive ratio 8/5. Proof by delayed endpoint change and reserve path cancellation. Review checked. Cut credits and endpoint split yield (2m+1)D at positive budget.  
**Artifacts:** REVIEW.tsv row 1. Parent theorem.md L1–53. Local checks.md §18, cube uses ONE-08. No control_outcome returned.  
**Priority:** highest

**R-TWO-002 | Exact one-error law for any size**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-19. Parent Unconditional. SAM observation. Free nontrivial finite group states at n≥1 sites, any unit-cost pair ratio with repetition and one substitution. Adaptive full relative depth n−1+min{t≥0:2^t−t≥n}, via bridge counting and ordered bisection. Review checked. Each internal query i protects at most 2^(t−i)−1 bridges.  
**Artifacts:** REVIEW.tsv row 2. Parent onefault.md L1–20. Local checks.md §19, attained by path blocks. No control_outcome returned.  
**Priority:** highest

**R-TWO-003 | Noncommutative path decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-20. Parent Unconditional. SAM observation. D4, one deterministic input x_i=(i²+5i+3(i mod 7)) mod 8 per n=2…69. Clean and every single change on clean transcript recover all ratios with worst depth ONE-19. No control_outcome returned, local injection. Review checked. Ordered prefix cancellation and all single changes n=2…69.  
**Artifacts:** REVIEW.tsv row 3. Parent path.py L1–52, onefault.md L21–23. Local replay/path.txt identical, checks.md §20–23a. No control_outcome returned.  
**Priority:** high

**R-TWO-004 | Reserve decoder trials**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-21. Parent Unconditional. SAM observation. D4 cube, axes i mod 3, seed 117, 1000 trials at each b=0…8,10,20,50,100. Correct record in all trials, including missing direct edge at credit two. Local injection within depth ceiling, no control_outcome returned. Review checked. Seed 117, 13000 trials, bank paths and record asserted.  
**Artifacts:** REVIEW.tsv row 4. Parent reserve.py L23–133. Local replay/reserve.txt identical, checks.md §20–23a. No control_outcome returned.  
**Priority:** high

**R-TWO-005 | Incomplete trace enumeration**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/ONE-22. Parent Control / Failed-as-declared. SAM observation. D4 single-face transcript harness prematurely broke the substitution tuple loop on an unused position. Padded count identity failed at b=3. No control_outcome returned. Corrected by ONE-23. Review context. break loses tuples at b=3, fixed in ONE-23.  
**Artifacts:** REVIEW.tsv row 5. Parent truncated_attempt.py L20–25. Local replay/bug.txt reproduced, checks.md §20–23a. No control_outcome returned.  
**Priority:** medium

**R-TWO-006 | Exhaustive transcripts**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-23. Parent Unconditional. SAM observation. D4 one identity face, b=0…4, all admissible stopping transcripts. Counts 1,29,1366,51899,2009904. Every decoded face correct, padded binomial identity for every weight. Local checks, no control_outcome returned. Review checked. Continue preserves later substitutions, padding identity.  
**Artifacts:** REVIEW.tsv row 6. Parent exhaustive.py L6–28. Local checks.md §20–23a, replay/exhaustive.txt identical. No control_outcome returned.  
**Priority:** high

**R-TWO-007 | Five-error face census**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-23a. Parent Unconditional. SAM observation. Identity D4 face, b=5. Prefix enumeration found 81962728 stopping transcripts, every reconstruction and charge bound correct. Padded identity at all six weights includes 144002376 at weight five. No control_outcome returned. Review checked. Prefix recursion bijective.  
**Artifacts:** REVIEW.tsv row 7. Parent fullfive.py L5–29. Local checks.md §23a final replay, replay/pad.py combines replay/a.txt and replay/b.txt into replay/combined.txt. No control_outcome returned.  
**Priority:** high

**R-TWO-008 | One-fault group universality**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-24. Parent Unconditional. SAM observation. Free nontrivial finite group states on any connected simple graph, repeatable unit pair ratios and one substitution, full relative recovery. Exact minimax depth independent of group. Contract nonbridges, then use binary jump-interval repair on failure. Review checked. Free offsets absorb joins, normalized interval tests separate jumps.  
**Artifacts:** REVIEW.tsv row 8. Parent graph.md L1–20. Local checks.md §24–26 verifies both branches. No control_outcome returned.  
**Priority:** highest

**R-TWO-009 | Comparison with built-in adaptive**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-25. Parent Unconditional. SAM observation. Free nontrivial finite group assignments on a connected simple graph, full relative recovery by unit edge ratios with repetition and one substitution. All 142 connected unlabeled simple graphs on 2…6 sites match binary SAMcalc minimax, symbolic and tree-first depth. Perimeter depth seven versus triangle-tail six. No control_outcome returned for local comparison. Review checked. Orbit census and verified binary depths.  
**Artifacts:** REVIEW.tsv row 9. Parent graph.md L21–25, restricted.py L7–103, six.py L1–8. Local replay/restricted.txt and replay/six.txt identical, checks.md §24–26. No control_outcome returned.  
**Priority:** high

**R-TWO-010 | Seven sites and the joining-order question**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/ONE-25a. Parent Open / Diagnostic. SAM observation. Free nontrivial finite group assignments on a connected simple graph, full relative recovery by unit edge ratios with repetition and one substitution. All 853 seven-site graphs match tree-first and general symbolic depths, with 737,84,20,12 at 10,11,12,13. Whether front-loading joins is always optimal is open. Review context. Joining order beyond seven remains open.  
**Artifacts:** REVIEW.tsv row 10. Parent seven.txt last line, graph.md L17–25. Local checks.md §24–26, replay/cacti.txt, mixed class settled in odd_mixed.md §One substitution. No control_outcome returned.  
**Priority:** high

**R-TWO-011 | Cactus overhead**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-26. Parent Unconditional. SAM observation. Free nontrivial finite group assignments on a connected simple graph, full relative recovery by unit edge ratios with repetition and one substitution. Cactus n≥2. Sort l−1 per cycle and one per bridge descending as p_i, then depth is n−1+max(i+p_i) from i=1. All 102 cactus graph cases through seven sites checked against symbolic depths. Review checked. Repeat cost cancels reduced repair cost.  
**Artifacts:** REVIEW.tsv row 11. Parent cactus.md L1–19. Local checks.md §24–26 and replay/cacti.txt 102 matches. No control_outcome returned.  
**Priority:** high

**R-TWO-012 | Cactus many-error construction**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-27. Parent Unconditional. SAM observation. Free nontrivial finite group states, connected cactus n≥2, full relative recovery by repeatable unit edge ratios and b substitutions. With block lengths l counting bridges twice, L=max(max l,1+Σl/2), LD−1≤A≤LD+Σl/2 for D=b+1. Exact lD−1 on one block. Review checked. Last success controls loop count even before later failures.  
**Artifacts:** REVIEW.tsv row 12. Parent cactus_budget.md L1–34. Local checks.md §27, stronger dominant cycle law. No control_outcome returned.  
**Priority:** high

**R-TWO-013 | Relative recovery slope on every graph**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-28. Parent Unconditional. SAM observation. Free states in any nontrivial finite group on a fixed connected simple graph n≥2. Full relative recovery, repeatable unit ratios and b substitutions. With fractional cut cover T and maximum retracted circle length R, A(b)=max(1+T,R)(b+1)+O_graph(1). Cut and seam adversaries each give coefficient times b+1 minus one. Review checked. Cut delay and seam lives combine with ONE-29–30.  
**Artifacts:** REVIEW.tsv row 13. Parent slope.md L1–21. Local checks.md §28 and 28a, §30. No control_outcome returned.  
**Priority:** highest

**R-TWO-014 | Consistency-forcing loop families**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-28a. Parent Unconditional. SAM observation. Normalized free finite group configurations on connected graph with weights in [0,1], total W, preferred edge replies with dissenting mass ≤1. If loops shorter than W force consistency, W≤1+T by union bound and fractional cut cover T. ONE-31 supplies the binary formulation by a separate argument. Review checked. Strict loop union bound requires consistency-forcing family.  
**Artifacts:** REVIEW.tsv row 14. Parent slope.md L72–74. Local checks.md §28 and 28a, equality boundary. No control_outcome returned.  
**Priority:** medium

**R-TWO-015 | Long inconsistency retracts**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-29. Parent Unconditional. SAM geometry. Group gains inverted on reversing edges of connected n-site simple graph. A shortest inconsistent cycle of length l>1+n/2 admits an edge-or-point retraction. Forced arcs in each outside component have a common uncovered seam by the overlap length bound. Review checked. Overlap obstruction via q+h≤l.  
**Artifacts:** REVIEW.tsv row 15. Parent slope.md L22–47 and slope.md L58–61. Local checks.md §29 verifies ordered transport and integer extension. No control_outcome returned.  
**Priority:** highest

**R-TWO-016 | Constructive packet bound**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-30. Parent Unconditional. SAM observation. Free site values in any nontrivial finite group, full relative recovery by repeatable unit edge ratios on a connected simple graph, b substitutions, D=b+1. T is fractional cut cost and R the longest retracted cycle length (zero for a tree). Integer C clearing optimal cut weights gives A≤Lb+C(|E|+2T+1) for L=max(1+T,R). Disjoint charges use conflicting pairs, inconsistent loops or C conflicts plus one packet. Review checked. Packet cancellation preserves threshold deficit.  
**Artifacts:** REVIEW.tsv row 16. Parent slope.md L48–57. Local checks.md §30 obtains smaller stock bound. No control_outcome returned.  
**Priority:** highest

**R-TWO-017 | Binary calculation of the group law**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-31. Parent Unconditional. SAM observation. Free site values in any nontrivial finite group, full relative recovery by repeatable unit edge ratios on a connected simple graph, b substitutions, D=b+1. T is the minimum total weight covering every cut once and β is the first cycle length threshold spanning the binary cycle space, zero on trees. L=max(1+T,β) by a seam functional and ONE-29. Breadth-first fundamental cycles suffice at each threshold. Review checked. Binary separator above 1+T invokes ONE-29.  
**Artifacts:** REVIEW.tsv row 17. Parent slope.md L62–71. Local checks.md §31–33a, replay/cert.py. No control_outcome returned.  
**Priority:** highest

**R-TWO-018 | Exact graph prices through seven sites**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-32. Parent Unconditional. SAM observation. Free site values in any nontrivial finite group, full relative recovery by repeatable unit edge ratios on a connected simple graph, b substitutions, D=b+1. On 995 connected simple graphs n=2…7, exact primal and dual certificates and cycle elimination. Strict cycle term in 40 graphs. First quarter-step 19/4 on three seven-site graphs. Review checked. Complete orbit census, cut duality and cycle span.  
**Artifacts:** REVIEW.tsv row 18. Parent price.py L7–97, prices.jsonl and prices7.jsonl all rows, slope.md L62–71. Local replay/cert.txt and replay/orbit.txt, checks.md §31–33a. No control_outcome returned.  
**Priority:** highest

**R-TWO-019 | D4 packet replay**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-33. Parent Unconditional. SAM observation. 995 connected graph representatives through seven sites, D4, b=0,1,2,5,15,50, four error modes. All 23880 seeded local trials recover the source modulo left action inside the ONE-30 bound. No control_outcome returned. Review checked. Rooted potentials find shortest inconsistent cycle.  
**Artifacts:** REVIEW.tsv row 19. Parent packets.py L8–98. Local replay/packet_trials.txt 23880 matches, checks.md §31–33a. No control_outcome returned.  
**Priority:** high

**R-TWO-020 | Reader syntax correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/ONE-33a. Parent Open / Diagnostic. SAM implementation. Initial missing bracket in graph unpacking stopped parsing before any calculation. Corrected before ONE-33. No control_outcome returned. Review context. Missing slice bracket fixed before execution.  
**Artifacts:** REVIEW.tsv row 20. Parent packet_fix.txt L1, packets.py L27–30. Local replay/packets.py parses, checks.md §31–33a. No control_outcome returned.  
**Priority:** low

**R-TWO-021 | All four-site prices**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-34. Parent Unconditional. SAM observation. Free site values in any nontrivial finite group, full relative recovery by repeatable unit edge ratios on a connected simple graph, b substitutions, D=b+1. Four sites. Trees and square cost 4D−1, triangle-tail ceil(7D/2)−1, diamond and K4 3D. A diagonal can be omitted by saving the remaining one for inconsistent loops. Review checked. Retained two-edge path pays three per failed triangle.  
**Artifacts:** REVIEW.tsv row 21. Parent diamond.md L1–26. Local checks.md §34–36c verifies six types using 18,27,36. No control_outcome returned.  
**Priority:** highest

**R-TWO-022 | Missing-edge parity effect**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-35. Parent Unconditional. SAM observation. Free assignments in a nontrivial finite group on m independent four-site faces, s≥1 diamonds and all others complete. Full relative recovery by unit edge ratios, b global substitutions, D=b+1. Cost 3m at b=0, else 2mD+D+(s−1)(D mod 2), D=b+1. Also exact on two faces for nine-bit D4 cube record. Review checked. Odd regular perimeter has deficient opposite cut.  
**Artifacts:** REVIEW.tsv row 22. Parent diamond.md L27–39. Local checks.md §34–36c derives parity surcharge. No control_outcome returned.  
**Priority:** highest

**R-TWO-023 | Punctured cube decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-35a. Parent Unconditional. SAM observation. Two D4 faces with one or two diamonds, b=0…8,15,20,50,100. Seed 117, 300 trials per case, all 7800 correct. Peaks at b=2 were 15 versus 16. Local injection, no control_outcome returned. Review checked. Missing pair excluded, seeded face trials.  
**Artifacts:** REVIEW.tsv row 23. Parent diamond.py L5–74. Local replay/diamond.txt identical, checks.md §34–36c. No control_outcome returned.  
**Priority:** high

**R-TWO-024 | Triangles with at least one bridge**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-36. Parent Unconditional. SAM observation. Free site values in any nontrivial finite group, full relative recovery by repeatable unit edge ratios on a connected simple graph, b substitutions, D=b+1. Connected cactus with r triangles, a≥1 bridges and no other cycles. A=r ceil(3D/2)+aD+D−1. Start with the triangles and use at least one bridge to absorb the error overhead. Review checked. At least one bridge absorbs triangle charges.  
**Artifacts:** REVIEW.tsv row 24. Parent diamond.md L40–46. Local checks.md §34–36c verifies 2F compensation. No control_outcome returned.  
**Priority:** high

**R-TWO-025 | Alphabet checks**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-36a. Parent Unconditional. SAM observation. All six connected simple four-site graph types with cyclic alphabet sizes 2…5 at b=2 and 2…3 at b=3. SAMcalc adaptive and replay match ONE-34 in all 36 cases. No control_outcome returned. Review checked. All rooted cyclic rows and policy verification.  
**Artifacts:** REVIEW.tsv row 25. Parent alphabets.py L1–14. Local replay/alphabets.txt identical, checks.md §34–36c. No control_outcome returned.  
**Priority:** high

**R-TWO-026 | Incorrect budget loop**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/ONE-36b. Parent Open / Diagnostic. SAM implementation. Initial five-site harness varied displayed b while invoking a helper fixed at one error. The repeated one-error numbers are superseded by ONE-36c. No control_outcome returned. Review context. Third argument cap, always one error.  
**Artifacts:** REVIEW.tsv row 26. Parent case_bug.py L1–10, restricted.py L88–103. Local checks.md §34–36c links replacement ONE-36c. No control_outcome returned.  
**Priority:** low

**R-TWO-027 | Five-site finite depths**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/ONE-36c. Parent Open / Diagnostic. SAM observation. Binary full relative recovery on ten specified five-site graphs, b=1…5 until 300000-state cap. 45 replayed plans, three caps. Last two graphs (square-tail and two triangles) both give 4D for D=2…6. No control_outcome returned. Supersedes ONE-36b. Review context. Budget passed correctly, three caps.  
**Artifacts:** REVIEW.tsv row 27. Parent cases.py L1–16, cases.txt all rows. Local replay/cases.txt identical, checks.md §34–36c, K5 cap covered by all_sizes.md, final two series by cactus_all.md. No control_outcome returned.  
**Priority:** medium

**R-TWO-028 | A shortcut invisible to fixed cost**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-37. Parent Unconditional. SAM observation. Free site values in any nontrivial finite group, full relative recovery by repeatable unit edge ratios on a connected simple graph, b substitutions, D=b+1. Clique rim r≥3, hub joined by equal disjoint paths length s≥2, any direct hub shortcuts. Fixed optimum rs at zero, otherwise r[sD−1]+ceil(rD/2). Fractional cover r(s/2+1/4). For r=3 one shortcut reduces slope 2s+1 to 3s/2+7/4. Review checked. Half incidence minimization and binary spanning threshold.  
**Artifacts:** REVIEW.tsv row 28. Parent shortcut.md L1–28. Local checks.md §37–40, replay/spoke_verify.txt. No control_outcome returned.  
**Priority:** highest

**R-TWO-029 | Unbounded adaptive saving at a fixed error budget**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-38. Parent Unconditional. SAM observation. Free site values in any nontrivial finite group, full relative recovery by repeatable unit edge ratios on a connected simple graph, b substitutions, D=b+1. Triangle linked to a common hub by three internally disjoint length-s paths, s≥2, fixed b≥1. No shortcut (2b+2)s+O(b+1), one shortcut [3+3 floor(b/2)+(b mod 2)]s+O(b+1). At b=3 saving at least s−21 even though both fixed optima equal 12s+3. Review corrected. Last qth reading may never occur, deficient edge alone forces overhead.  
**Artifacts:** REVIEW.tsv row 29. Parent shortcut.md L29–56. Local checks.md §38 lower bound repair preserves both coefficients. No control_outcome returned.  
**Priority:** highest

**R-TWO-030 | Earlier three-error packet bound**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-38a. Parent Unconditional. SAM observation. Free nontrivial finite group, three length-s paths (s≥2) from hub to triangle rim, one direct shortcut, full relative recovery, unit edge probes, three substitutions. A₁≤floor(7.5s+10), saving ≥ceil(s/2−7). ONE-38 improves the large-s coefficient. Review checked. Packet with two rim edges has distance two.  
**Artifacts:** REVIEW.tsv row 30. Parent shortcut.md L57–63. Local checks.md §38 lower bound repair, paragraph 2 verifies packet bound. No control_outcome returned.  
**Priority:** high

**R-TWO-031 | Fixed spokes in SAMcalc**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/ONE-39. Parent Open / Diagnostic. SAM observation. Binary seven-site triangle, s=2, 0…3 shortcuts. Verified fixed costs agree through b=5,3,3,2 respectively. State cap 300000 at next b in each series. No control_outcome returned. Review context. Caps preserved, all fixed words meet cut threshold.  
**Artifacts:** REVIEW.tsv row 31. Parent spokes.py L1–18, spokes.txt all rows. Local replay/spoke_verify.txt, checks.md §37–40. No control_outcome returned.  
**Priority:** high

**R-TWO-032 | Spoke reader replay**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-40. Parent Unconditional. SAM observation. D4 triangle rim, s=2,3,8,22,64,256, b=1,2,3,4,7,16, before/after one shortcut, seed 117, 60 cases per setting. All 4320 recovered; at s=256,b=3 lower bound before 2051 exceeds upper after 1816. Local error trials, no control_outcome returned. Review checked. Ordered products and source equality across 4320 trials.  
**Artifacts:** REVIEW.tsv row 32. Parent shortcut.py L9–100. Local replay/shortcut.txt identical, checks.md §37–40. No control_outcome returned.  
**Priority:** highest

**R-TWO-033 | Shared cycle theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-01. Parent Unconditional. SAM observation. All binary vertex states, arbitrary multigraph XOR views, b substitutions per view. Small cuts span inseparable block indicators by submodularity. Stacked block matrix gives n−rank M shared bits, n−v+c for two observers. Review checked. Small sides generate block algebra by submodularity.  
**Artifacts:** REVIEW.tsv row 33. Parent REPORT.md L51–62. Local checks.md §01–06 gives kernel and incidence dimensions. No control_outcome returned.  
**Priority:** highest

**R-TWO-034 | Square threshold**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/ONE-02. Parent Control / Failed-as-declared. SAM observation. All 16 square states, row and column pair XOR. Local observation with no control_outcome returned. At b=0 all multiplicities 1–3 yield two classes. At b=1 multiplicities 1,2 lose parity, 3 restores it. Review context. Repetition threshold >2b.  
**Artifacts:** REVIEW.tsv row 34. Parent REPORT.md L45–50, demo.py L4–15. Local replay/demo.txt identical. No control_outcome returned.  
**Priority:** high

**R-TWO-035 | Uniform square information**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-03. Parent Unconditional. SAM information. Uniform square sources with recoverable shared parity yield masses 1/2,1/2, entropy ln 2 nats. Review checked. Uniform cosets and entropy ln 2.  
**Artifacts:** REVIEW.tsv row 35. Parent REPORT.md L63–66, bit.return.json returned.result.output. Local checks.md §01–06, entropy.return.json TWO_03_UNIFORM. entropy.json, entropy.submitted.json, entropy.return.json (TWO_03_UNIFORM, COMPLETED, CERTIFIED_ENTROPY in NATS). No control_outcome returned.  
**Priority:** medium

**R-TWO-036 | Relative transformations**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-04. Parent Unconditional. SAM observation. All assignments in finite G, two graph views of x_i⁻¹x_j with b substitutions each. Small-cut block actions and cell commutators give |G|^(n−m)|G/G′|^(m−v+c) classes for m distinct block pairs on v nodes with c components and n sites. Review checked. Integer span, independent cell commutators and abelian vertex differences.  
**Artifacts:** REVIEW.tsv row 36. Parent REPORT.md L67–76. Local checks.md §01–06 checks torsion and multiplicities. No control_outcome returned.  
**Priority:** highest

**R-TWO-037 | Third matching**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-05. Parent Unconditional. SAM observation. All finite group square assignments, three perfect matching views, truthful relative readings. Shared quotient A/2A for A=G/G′. Two to three views C3 3→1, S3 2→2, D4 4→4, A4 3→1. Review checked. Third matching adds 2A shifts.  
**Artifacts:** REVIEW.tsv row 37. Parent REPORT.md L77–82. Local checks.md §01–06 and replay/groups.txt identical. No control_outcome returned.  
**Priority:** high

**R-TWO-038 | Permutation noise**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/ONE-06. Parent Control / Failed-as-declared. SAM observation. S3 square free sources, row and column ratios with one substitution per view. No control_outcome returned. Local count 1 at two copies and 2 at three. Review context. S3 one fault requires three copies.  
**Artifacts:** REVIEW.tsv row 38. Parent REPORT.md L77–82, groups.py L7–22, groups.txt final two lines. Local replay/groups.txt identical. No control_outcome returned.  
**Priority:** medium

**R-TWO-039 | Cube hierarchy**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-07. Parent Unconditional. SAM observation. Free finite group G assignments on d-cube, d≥1, one graph view per axis whose b-fault blocks are its halves. Class count |G|^(2^d)/∏ |γ_j|^binom(d,j) for lower central series with γ₀=γ₁=G, by ordered face actions. Review checked. Union commutator filtration and triangular factor recovery.  
**Artifacts:** REVIEW.tsv row 39. Parent REPORT.md L83–96. Local checks.md §07–09 including positive-index induction. No control_outcome returned.  
**Priority:** highest

**R-TWO-040 | Hidden half-turn**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-08. Parent Unconditional. SAM observation. Free D4 cube assignments, truthful ratio graphs with the two coordinate halves as components for each of three axis views. 512 classes vs 256 after abelianizing. Independent orbit 32768, pinned subgroup 8. No control_outcome returned. Local single central flip changes label 0→2, two and four preserve it. Review checked. Even half-turn residual on pinned slice.  
**Artifacts:** REVIEW.tsv row 40. Parent REPORT.md L97–100, cube.py L6–48. Local checks.md §07–09 and replay/cube.txt identical. No control_outcome returned.  
**Priority:** highest

**R-TWO-041 | Four axes**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-09. Parent Unconditional. SAM observation. Free D4 four-cube with two halves per axis, truthful relative readings. Python orbit 2097152 gives 134217728 classes. Review checked. Orbit exponent 15+6.  
**Artifacts:** REVIEW.tsv row 41. Parent REPORT.md L101–104, dimension.py L1–5. Local checks.md §07–09 and replay/dimension.txt identical. No control_outcome returned.  
**Priority:** medium

**R-TWO-042 | Two binary spaces determine D4 information**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-10. Parent Unconditional. SAM observation. Free D4 switches, any nonempty family of graph ratio views at b substitutions. Block span U and its pointwise square span W give 2 codim U + codim W bits. Group product and intersection commutators give both inclusions. Review checked. Central carry plus intersection commutators.  
**Artifacts:** REVIEW.tsv row 42. Parent REPORT.md L105–114. Local checks.md §10–13 gives exact orbit dimension. No control_outcome returned.  
**Priority:** highest

**R-TWO-043 | Minimal array rigidity**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-11. Parent Unconditional. SAM observation. Free D4 values, arbitrary nonempty family of graph ratio views at b substitutions each with distinct site membership tuples among the blocks. Extra information requires ≥8 sites. On eight it occurs exactly for affine cube block span by 2k≤|S|≤2^(k−1) on a nonempty central witness. Review checked. Self-orthogonality and distinct affine columns.  
**Artifacts:** REVIEW.tsv row 43. Parent REPORT.md L115–118. Local checks.md §10–13 extends rigidity through eleven, replay/witness12.txt. No control_outcome returned.  
**Priority:** highest

**R-TWO-044 | Additional reader census**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-12. Parent Unconditional. SAM observation. Original three D4 cube views plus any fourth partition. Exactly 8/4140 preserve the central choice. Python rank census at (codim U,codim W)=(0,0),(1,0),(2,0),(3,0),(4,1) gives 757,1848,1302,225,8. Review checked. Self-duality excludes any nonaffine new block.  
**Artifacts:** REVIEW.tsv row 44. Parent REPORT.md L119–122, geometry.py L5–32. Local checks.md §10–13, replay/geometry.txt all 4140. No control_outcome returned.  
**Priority:** high

**R-TWO-045 | Fault cost and missing edges**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-13. Parent Unconditional. SAM observation. Free D4 cube assignments, fixed relative readings within six faces to retain the shared central bit, b substitutions per axis. Minimum 18 for b=0 or 12(2b+1) for b≥1 with repeats. No control_outcome returned. Local binary simple-graph enumeration over 64 per face finds 38,1,0 surviving graphs for b=0,1,2. Review checked. Proper face splits destroy central choice.  
**Artifacts:** REVIEW.tsv row 45. Parent REPORT.md L123–128, geometry.py L18–32. Local checks.md §10–13, replay/geometry.txt graph counts. No control_outcome returned.  
**Priority:** high

**R-TWO-046 | Executable independent readers**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-14. Parent Unconditional. SAM observation. D4 cube K4 per face, one substitution per face. 22016/22016 possible received face words corrected. All 262144 normalized face pairs per axis map to 512 labels each 512 times. No control_outcome returned for local error injection. Review checked. Radius-one disjoint balls and normalized orbit size.  
**Artifacts:** REVIEW.tsv row 46. Parent REPORT.md L129–132, decode.py L11–61. Local checks.md §14–17, replay/decode.txt identical. No control_outcome returned.  
**Priority:** highest

**R-TWO-047 | Optimal adaptive cube reader**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-15. Parent Unconditional. SAM observation. Deterministic within-face ratio queries for full nine-bit D4 cube record, unit costs, one substitution per axis. Worst case 10 vs fixed 12 by cycle and two diagonals. Local 512 clean and 14336 wrong cycle words decoded, four candidates defeat ninth query. No control_outcome returned. Review checked. Interval tests cannot separate alternating central classes.  
**Artifacts:** REVIEW.tsv row 47. Parent REPORT.md L133–140, adaptive.py L4–37. Local checks.md §14–17, replay/adaptive.txt identical. No control_outcome returned.  
**Priority:** highest

**R-TWO-048 | Binary policy search and limit**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/ONE-16. Parent Open / Diagnostic. SAM observation, full within-face binary parity recovery, one pinned vertex per K4, unit readings. SAMcalc verified 3(b+1) for b=0…6 on one face, 6,10 on two at b=0,1. At b=2 two faces exceeded 300000 states. No control_outcome returned. See ONE-16a and ONE-18. Review context. Direct two-face cap at b=2 superseded by 16a and 18.  
**Artifacts:** REVIEW.tsv row 48. Parent REPORT.md L141–144, binary.py L4–15. Local checks.md §14–17. No control_outcome returned.  
**Priority:** medium

**R-TWO-049 | Symmetry reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-16a. Parent Unconditional. SAM observation. Binary complete four-site ratio views, full relative target, unit readings. Translation, vertex relabeling, per-face disagreement minima and sorting preserve minimax depth. Independent Python depths 3(b+1) at b=0…9 for one, 6 at b=0 then 5(b+1) at b=1…7 for two. Review checked. Additive minima and orbit reduction preserve feasible children.  
**Artifacts:** REVIEW.tsv row 49. Parent REPORT.md L145–148, symmetry.py L8–55. Local checks.md §14–17, replay/symmetry.txt identical. No control_outcome returned.  
**Priority:** high

**R-TWO-050 | Consistent graph strategies**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-16b. Parent Unconditional. SAM observation, four free finite group values with within-face ratios and D−1 substitutions. Local sufficient-strategy search reaches 3D for D=1…12. Refined search reaches 2D clean plus 2 for first conflict and 1 per later conflict D=2…20. Review corrected. Canonicalization between deletion and addition changes endpoints.  
**Artifacts:** REVIEW.tsv row 50. Parent REPORT.md L149–152, game.py L9–48 especially game.py L34, bounded.py L7–26. Local replay/witness.txt, replay/repair/game.py, checks.md §14–17 ranges recovered. No control_outcome returned.  
**Priority:** medium

**R-TWO-051 | Reuse accounting and matching failure**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000117/ONE-17. Parent Open / Diagnostic. SAM observation. Superseded K4 induction credited answers before guaranteed reuse. Repeating one matching over K4 leaves a cut at four for D=5. No control_outcome returned, local cut calculation. Corrected in ONE-18 with complete blocks. Review context. Same matching leaves pair cut four at D=5.  
**Artifacts:** REVIEW.tsv row 51. Parent superseded.md L1–17, REPORT.md L153–156. Local checks.md §14–17 and §18. No control_outcome returned.  
**Priority:** medium

**R-TWO-052 | Last-edge lower bound and local-cut designs**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-41. Parent Unconditional. SAM observation. n free sites in a nontrivial finite group, repeatable unit-cost any-pair ratios for full relative recovery, D=b+1≥3. Lower ceil(nD/2)+D−1 improved by one if nD even. For n=2m or 2m+1 with nD even, m>max(2(D−1)²,2D+2), m≥13 if D=3, bipartite circulants and subdivisions attain nD/2+D. Review checked. Endpoint split for n≥3, short cuts forced local by translate gap.  
**Artifacts:** REVIEW.tsv row 52. Parent large.md L1–37. Local checks.md §41–42, n=2 exception in 27. No control_outcome returned.  
**Priority:** highest

**R-TWO-053 | Three low sites settle odd parity**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-42. Parent Unconditional. SAM observation. Free sites in a nontrivial finite group, full relative recovery with repeatable unit-cost arbitrary pair ratios and b substitutions, D=b+1. Odd n=2m+3, D odd ≥3, m>max(2(D−1)²,2D+2), m≥13 if D=3, m≥3(D−1)(D+1)/2. Three degree D−1 sites leave D+1 probes and attain ceil(nD/2)+D−1. D=3 uses two-edge products. Review checked. Three low sites, split-product projection at D=3.  
**Artifacts:** REVIEW.tsv row 53. Parent odd.md L1–31. Local checks.md §41–42 verifies residual cases. No control_outcome returned.  
**Priority:** highest

**R-TWO-054 | Two substitutions at every size**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-43. Parent Unconditional. SAM observation. Free sites in a nontrivial finite group, full relative recovery with repeatable unit-cost arbitrary pair ratios and b substitutions, D=b+1. Here b=2. Exact depth ceil(3n/2)+3−(n mod 2) at every n≥4. Sizes two and three give five and eight. Finite gap uses binary projection on all disjoint two-error pairs in 11 cubic cores. Review checked. Disjoint four-cut binary supports, projection exceptions.  
**Artifacts:** REVIEW.tsv row 54. Parent two.md L1–28. Local checks.md §43–44 and replay/cubic.txt. No control_outcome returned.  
**Priority:** highest

**R-TWO-055 | Alphabet correction and ten-site obstruction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000117/ONE-44. Parent Control / Failed-as-declared. SAM observation. Initial reduction used D4 labels 0,1 instead of subgroup 0,2. Assertion failed at N=10. Corrected binary scan still needed three queries on five disjoint pairs for the 10-site circulant. Petersen replacement restored two. Local checks only, no control_outcome returned. Review context. Quarter-turn reversed, half-turn fixes alphabet but ten-site gap remains.  
**Artifacts:** REVIEW.tsv row 55. Parent two.md L29–31, cubic_attempt.py L27–28. Local replay/cubic_error.txt, replay/cubic_scan.txt and replay/cubic.txt. No control_outcome returned.  
**Priority:** high

**R-TWO-056 | Gauge reduction and initial cut census**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-45. Parent Unconditional. SAM observation. Root-normalized free finite group assignments, bounded substitutions, complete relative recovery. Tree normalization of identity-source error patterns gives exact candidate buckets. Eight cut checks at D=3…6 include 15 three-site cuts of size four on 29 sites. Review checked. Tree gauge bijection, cut pruning.  
**Artifacts:** REVIEW.tsv row 56. Parent recovery.md L1–11, localcuts.py L4–41. Local checks.md §45–46 and replay/localcuts.txt identical. No control_outcome returned.  
**Priority:** high

**R-TWO-057 | Exact residual policies**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-46. Parent Unconditional. SAM observation. Free group sites, full relative recovery, unit pair ratios and b arbitrary substitutions. Tree-normalized residual policies. n=29, D4, b=2 reduces 42484 patterns to 33307 buckets of size ≤22 and residual depth ≤4. Depths 42,46 at n=26,29 for binary and D4, 80,82 at n=38,39 binary b=3. Both alphabets match ONE-43 at 23 additional sizes. No control_outcome returned for local replays. Review checked. History layers reproduce individual costs with no synthetic probes.  
**Artifacts:** REVIEW.tsv row 57. Parent recovery.md L5–16, gauges.py L10–66, small.py main. Local checks.md §45–46 and replay/gauges.txt, replay/small.txt identical. No control_outcome returned.  
**Priority:** highest

**R-TWO-058 | Linear thresholds for the exact depth**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-47. Parent Unconditional. SAM observation. Free sites in a nontrivial finite group, full relative recovery with repeatable unit-cost arbitrary pair ratios and b substitutions, D=b+1. D≥4. Exact ceil(nD/2)+D−(nD mod 2) for even n≥2D, odd n and even D at n≥2D+1 except n=9,D=4, and odd n,D at n≥3D. Cyclic interval proof and triangle-aware recovery. 24 local cut checks D=4…9, no control_outcome returned. Review checked. Stabilizer bounds and clique residual analysis.  
**Artifacts:** REVIEW.tsv row 58. Parent linear.md L1–37, threshold.py main. Local checks.md §47 verifies ranges and decoder, replay/threshold.txt. No control_outcome returned.  
**Priority:** highest

**R-TWO-059 | Three substitutions at every size**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-48. Parent Unconditional. SAM observation. Free sites in a nontrivial finite group, full relative recovery with repeatable unit-cost arbitrary pair ratios and b substitutions, D=b+1. Here b=3. Depth 2n+4 at every n≥4 and 7,11 at n=2,3. Gap cases n=5,6,7,9 use a four-regular graph and binary support filters with verified extra depth ≤3, then one crossing ratio. Review checked. Half-boundary support filters and truthful final multiplier.  
**Artifacts:** REVIEW.tsv row 59. Parent threefault.md L1–9, fourdegree.py L1–17. Local checks.md §48 and replay/fourdegree.txt identical. No control_outcome returned.  
**Priority:** highest

**R-TWO-060 | Dense designs**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-49. Parent Unconditional. SAM observation. Free sites in a nontrivial finite group, full relative recovery with repeatable unit-cost arbitrary pair ratios and b substitutions, D=b+1. D≥6, n≥D+1 and nD even. Depth nD/2+D by interval rearrangement, opposite matching and clique decoder. All 60 graph cases at 6≤D≤15, D<n≤18 and even nD checked for small cuts. No control_outcome returned. Review checked. Reflection compression, exceptional antipodes, clique recovery.  
**Artifacts:** REVIEW.tsv row 60. Parent dense.md L1–17, dense.py main. Local checks.md §49, replay/dense.txt all 60 cases. No control_outcome returned.  
**Priority:** highest

**R-TWO-101 | Adaptive layers for full relative recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-18,41–49. Arbitrary nontrivial finite group, unit repeatable unrestricted pair ratios, full recovery, b≥2 substitutions. For n≥12, D=b+1, A=ceil(nD/2)+D−(nD mod 2).  
**Artifacts:** twelve.md §§1–3, checks.md §§18,41–49, replay/low5.py and low5.txt, REVIEW.tsv rows 1,52–60.  
**Priority:** highest

**R-TWO-102 | Earlier degree thresholds**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-41,42,47,49. In the same model, two layers for n≤D≤2n−3 at D≥22 even product, then arbitrary layers for n≥24. Preserved intermediate constructions.  
**Artifacts:** layers.md, odd_layers.md, replay/design.py, replay/design.txt, REVIEW.tsv rows 52–60.  
**Priority:** high

**R-TWO-103 | Fixed first stage obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-41,49. D-regular fixed first stage with j≥2 copies of a pair forces ≥D+j−1 further queries for j<D, and ≥2D−1 at j=D with n≥3.  
**Artifacts:** layers.md final section, REVIEW.tsv rows 52,60.  
**Priority:** highest

**R-TWO-104 | Polynomial survivor extraction**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-45,46. For k disjoint spanning trees and b≤2k, correct ≤1 reply on each earlier candidate tree and ≤2 only on last. At most k(1+(n−1)(|G|−1))+binom(n−1,2)(|G|−1)^2 proposals per word.  
**Artifacts:** packing.md, replay/packed.py and packed.txt, REVIEW.tsv rows 56–57.  
**Priority:** highest

**R-TWO-105 | Central witness gap**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-10,11. Distinct D4 membership columns force uniqueness of any extra witness through eleven sites. A sole full witness occurs on twelve sites.  
**Artifacts:** checks.md §10–13, replay/witness12.py and witness12.txt, REVIEW.tsv rows 42–43.  
**Priority:** high

**R-TWO-106 | Dominant cactus cycle**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-24,26,27. Cactus M≥S+k+3, k other blocks total S counting bridges twice. Exact full relative cost MD−1+S−k.  
**Artifacts:** checks.md §27, REVIEW.tsv rows 8–12.  
**Priority:** high

**R-TWO-107 | Smaller packet inventory**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-28,30. With C clearing optimal edge weights and z zero-weight edges, A≤Lb+CT+z+C−1.  
**Artifacts:** checks.md §30, REVIEW.tsv rows 13–16.  
**Priority:** high

**R-TWO-108 | Extended spokes**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-37,38. Fixed positive even b with r≥4, or odd b and r>2b, all shortcuts save at most O_{r,b}(1) as s grows.  
**Artifacts:** checks.md §37–40, REVIEW.tsv rows 28–30.  
**Priority:** high

**R-TWO-109 | D=5 dense supplement**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-47,49. Even sizes n≥6, D=5 attain nD/2+D by K6, complement of C3+C5 and ONE-47.  
**Artifacts:** checks.md §49, REVIEW.tsv rows 58,60.  
**Priority:** medium

**R-TWO-110 | Discarded sufficient condition**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-27. An early dominance estimate omitted k in the odd residual count. Superseded by M≥S+k+3.  
**Artifacts:** checks.md §27, outbox.jsonl, REVIEW.tsv row 12.  
**Priority:** low

**R-TWO-111 | Eight through eleven sites**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-18,27,41–49 in the same model. The full adaptive law extends to n=8,9,10,11 via strict-majority omission, low triples and triangle repair at a unique maximal pair.  
**Artifacts:** eight.md, nine.md, replay/eight.txt and replay/ninegraphs.py, replay/ninegraphs.txt. REVIEW.tsv rows 1,12,52–60.  
**Priority:** highest

**R-TWO-112 | Degree harness repair**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Initial n=11 D=5 omitted matching did not produce designated low sites. Replaced deletion list and recomputed all cut minima. No control_outcome returned.  
**Artifacts:** replay/ninegraphs_bad.py and ninegraphs_bad.txt, replay/ninegraphs.py and ninegraphs.txt.  
**Priority:** medium

**R-TWO-113 | Finite layer implementations**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary and D4 trials at selected sizes and budgets. First 324 cases at n≥24 then 816 cases of the tighter decoder including n=12,13. Rooted sources recovered inside depth. No control_outcome returned.  
**Artifacts:** replay/packed.py, replay/design.py and design.txt, replay/twelve.py and twelve.txt, packing.md, twelve.md. REVIEW.tsv rows 1,52–60.  
**Priority:** high

**R-TWO-114 | Exact depth at all sizes and budgets**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-18,19,27,41–49. All nontrivial finite groups, full recovery, repeatable unit any-pair ratios, global substitutions. n≥4,D=b+1≥3 gives floor((n+2)D/2). Smaller sizes and budgets as in all_sizes.md.  
**Artifacts:** all_sizes.md theorem and proof map, twelve.md, nine.md, eight.md, checks.md §§18–19,27,41–49. REVIEW.tsv rows 1–2,12,52–60.  
**Priority:** highest

**R-TWO-115 | Consistent-block induction**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-18,27,30. Complete graph credit n−1 suppresses initial disagreements while running a smaller policy. Triangle charges and degree termination give the induction for n≥5,D≥n+2.  
**Artifacts:** all_sizes.md §Consistent-block induction. REVIEW.tsv rows 1,12,16.  
**Priority:** highest

**R-TWO-116 | Nine finite policy roots**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-16b,18,43,48. Consistent path cancellation strategies reach the stated bounds at n=5 D4…7, n=6 D5…8, n=7 D5. No control_outcome returned.  
**Artifacts:** games/simple.py, games/export.py, games/export.txt, games/winning5.json, games/winning6.json, games/winning7.json, games/verify.py, games/verify.txt. REVIEW.tsv rows 1,50,54,59.  
**Priority:** highest

**R-TWO-117 | Short path restriction and memory ceiling**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-16b,43. Five sites D=3 shortest-path-only search false. Seven-site run exhausted 2600000 KiB virtual memory at D=7. Both cases resolved by separate strategies. No control_outcome returned.  
**Artifacts:** games/simple.py, games/five0.txt, games/six0.txt, games/seven0.txt, all_sizes.md finite strategy section. REVIEW.tsv rows 50,54.  
**Priority:** medium

**R-TWO-118 | Seven-site support masks**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-43,48. K7 plus matching or cycle, D=7,8. For r=1,2 union of feasible varying sites leaves an anchor and batch bound ≤7 on all 517524 error sets. No control_outcome returned.  
**Artifacts:** games/seven.py and seven.txt, games/loose.py and loose.txt, games/residual7.py and residual7.txt. all_sizes.md §Seven sites. REVIEW.tsv rows 54,59.  
**Priority:** highest

**R-TWO-119 | Complete regions under a global budget**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-18,19,26,27,36,36c and 41–49. Free sites, full within-region ratios. For D≥3 sum ceil(n_i D/2)+D−1+δ, δ=1 iff all products even and no bridge, except a lone triangle. D=2 via bridge slots.  
**Artifacts:** blocks.md and ../THREE/additive.md, games/clean.py and clean.txt. REVIEW.tsv rows 1–2,11–12,24,27,52–60.  
**Priority:** highest

**R-TWO-120 | Fixed relative price and limiting gain**  
**Status:** Unconditional  
**Summary & key equation(s):** Same independent complete regions. b≥1 fixed cost sums ceil(n_i(2b+1)/2), by farthest edge cover.  
**Artifacts:** blocks.md final section and REVIEW.tsv rows 1–2,45,52–60.  
**Priority:** high

**R-TWO-121 | Mixed policy replay**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-36c,18. SAMcalc 3.3 binary policies verified in 27 completed cases. No control_outcome returned.  
**Artifacts:** replay/mixed.py, replay/mixed.txt, REVIEW.tsv rows 1,27.  
**Priority:** high

**R-TWO-122 | Mixed direct caps**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Five direct searches exceeded 180000 states. Analytical values included separately. No control_outcome returned.  
**Artifacts:** replay/mixed.py and replay/mixed.txt, blocks.md, REVIEW.tsv row 27.  
**Priority:** medium

**R-TWO-123 | Cactus all odd lives**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-24,26,27,36c. A=N+(D−1)L for every odd D, also all D when maximum block length M≥1+B/2. Supersedes earlier sufficient range.  
**Artifacts:** cactus_all.md packet induction, REVIEW.tsv rows 8–12,27.  
**Priority:** highest

**R-TWO-124 | Sorted job lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-19,26,27,36c. Completion plus tail lower bound from a least-queried position just before a level completes. All 60 binary minima match, transferring via cancellation to any nontrivial finite group.  
**Artifacts:** cactus_all.md final sections, games/cactdp.py, games/schedule.py and schedule.txt, games/traces.py and tracebad.py. REVIEW.tsv rows 2,11–12,27.  
**Priority:** high

**R-TWO-125 | Unequal cycles and even lives**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-27. General equality of scheduled lower bound and upper for unequal cacti remains unresolved at even D≥6.  
**Artifacts:** cactus_all.md, games/profile.py and greedy.py. REVIEW.tsv row 12.  
**Priority:** high

**R-TWO-126 | Signed-pile finite policies**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000117/ONE-26,27,36c. The maximum-deficit policy with ties first attains the scheduled lower at D=2…10 on all 209 length multisets per D, one to four blocks with lengths two to seven. Updates valid over any nontrivial finite group. No control_outcome returned.  
**Artifacts:** four_lives.md signed representation, cactus_all.md later refinements, games/profile.py, games/greedy.py, games/recheck.py and recheck.txt. REVIEW.tsv rows 11–12,27.  
**Priority:** high

**R-TWO-127 | Profile descent failure**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-27. A candidate induction rises from 125 to 129 after a debit at a general signed state. Reachability from roots unspecified. The original wider sweep was interrupted after levels two and three for cache growth. No control_outcome returned.  
**Artifacts:** games/profile.py and greedy.txt, cactus_all.md later refinements. REVIEW.tsv row 12.  
**Priority:** medium

**R-TWO-128 | Cactus depth for three substitutions**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-24,26,27. Any cactus with D=4 has price N+2+max(completion+pressure), jobs (1,3a),(a+1,a) sorted by pressure, a=length−1. The continuation distinguishes the first failed job.  
**Artifacts:** four_lives.md through Three lives. REVIEW.tsv rows 8,11–12.  
**Priority:** highest

**R-TWO-129 | Slack for the signed policy**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-26,27. Nondebit cost after tree is at most C, C, (C+W)/2, W at zero to three charged faults respectively. 339 finite checks attain depth and respect all bounds. No control_outcome returned.  
**Artifacts:** four_lives.md Slack, games/fourcheck.py and fourcheck.txt. REVIEW.tsv rows 11–12.  
**Priority:** high

**R-TWO-130 | Mixed cliques and cycles at four lives**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-18,19,24,26,27,36,36c,41–49. A=N+P+3+max(W,C+E+δ) for D=4, free relative states and both block lists present, including articulated graphs.  
**Artifacts:** four_lives.md Exact mixed theorem, blocks.md. REVIEW.tsv rows 1–2,8,11–12,24,27,52–60.  
**Priority:** highest

**R-TWO-131 | Mixed cliques and cycles at odd lives**  
**Status:** Unconditional  
**Summary & key equation(s):** Same IDs and model. For odd D≥3, b=D−1, depth P+max(N+bM,C+E+b), C=N+bB/2, E=sum ceil(n_i D/2)−P. Joint debit interpolation covers arbitrary substitutions.  
**Artifacts:** odd_mixed.md, cactus_all.md, blocks.md. REVIEW.tsv rows 1–2,8,11–12,24,27,52–60.  
**Priority:** highest

**R-TWO-132 | Greedy one-substitution allocation**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-19,24,25a,26. Mixed cliques and cycles admit tree-first strategies. Assign each cycle its latest permissible slot, then allocate descending capacities to the largest residual clique demands. 23400 direct comparisons agreed. No control_outcome returned.  
**Artifacts:** odd_mixed.md One substitution, games/slots.py and slots.txt. REVIEW.tsv rows 2,8,10,11.  
**Priority:** high

**R-TWO-133 | Arbitrary attachments to a dominant cycle**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-24,26,27,28. A simple cycle that is an entire block needs MD−1+n−M probes overall when M≥2+S and S counts outside lengths in a spanning cactus, bridges twice. No restrictions on the other edges within attachments.  
**Artifacts:** odd_mixed.md last section, cactus_all.md. REVIEW.tsv rows 8,11–13.  
**Priority:** high

**R-TWO-134 | Odd mixture arithmetic**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-18,19,26,27. 785088 branch inequalities including 6995 equalities checked for b=2,4,6,8,10,12,20 and 888 lists at each level. This tests the bounds for all enumerated f,s regardless of reachability. No control_outcome returned.  
**Artifacts:** games/interpolate.py and interpolate.txt, odd_mixed.md. REVIEW.tsv rows 1–2,11–12.  
**Priority:** medium

**R-TWO-135 | Nine-site triple refinement**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-42,49. At n=9 a matched pair and one low site can have no crossing matching edge, correcting the earlier blanket claim about triples. Distance four of that pair forces the strict residual improvement at d=2,4. The overall bound is unchanged.  
**Artifacts:** nine.md Repeated layers, replay/ninegraphs.txt. REVIEW.tsv rows 53,60.  
**Priority:** high

**R-TWO-136 | Scope and receipt reconciliation**  
**Status:** Unconditional  
**Summary & key equation(s):** All DRX-000117/ONE entries. Parent comparison matches 33 Python files, 28 same-named output logs and two data inputs. The packet logs concatenate exactly. The cubic control keeps its raw traceback separately. Receipt totals agree with the finite ranges listed here. No control_outcome returned.  
**Artifacts:** verify_refs.py, verify_receipts.py, verification.txt, replay/README.md, games/README.md and CONNECTIONS.md dependency map. REVIEW.tsv rows 1–60.  
**Priority:** medium

**R-TWO-137 | Closeout harness corrections**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Two closeout parsing assumptions were repaired. Repeat the filename for each secondary source-line range. ninegraphs_bad.txt retained only stdout, so the degree mismatch was independently evaluated from the failed construction at vertices 7 and 10. Both discrepancies disappear with the corrected deletion list. No control_outcome returned.  
**Artifacts:** locator_patch.py, verify_refs.py, verify_receipts.py, replay/ninegraphs_bad.py, replay/ninegraphs.py and nine.md. REVIEW.tsv rows 15,50,53,60.  
**Priority:** low
