**ONE-38 | Unbounded adaptive saving at a fixed error budget**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free site values in any nontrivial finite group, full relative recovery by repeatable unit edge ratios on a connected simple graph, b substitutions, D=b+1. Triangle linked to a common hub by three internally disjoint length-s paths, s≥2, fixed b≥1. No shortcut (2b+2)s+O(b+1), one shortcut [3+3 floor(b/2)+(b mod 2)]s+O(b+1). At b=3 saving at least s−21 even though both fixed optima equal 12s+3.
**Artifacts:** REPORT.md §ONE-38, shortcut.md, walkthrough.md, shortcut.py, shortcut.txt, decode.py, samcalc_v3_3.py, outbox.jsonl L21–22,30, provenance.txt, CAPABILITIES.md, GUIDE.md
**Priority:** highest

**ONE-37 | A shortcut invisible to fixed cost**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free site values in any nontrivial finite group, full relative recovery by repeatable unit edge ratios on a connected simple graph, b substitutions, D=b+1. Clique rim r≥3, hub joined by equal disjoint paths length s≥2, any direct hub shortcuts. Fixed optimum rs at zero, otherwise r[sD−1]+ceil(rD/2). Fractional cover r(s/2+1/4). For r=3 one shortcut reduces slope 2s+1 to 3s/2+7/4.
**Artifacts:** REPORT.md §ONE-37, shortcut.md, walkthrough.md, slope.md, spokes.py, spokes.txt, restricted.py, prices7.jsonl, outbox.jsonl L19–20, provenance.txt
**Priority:** highest

**ONE-31 | Binary calculation of the group law**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free site values in any nontrivial finite group, full relative recovery by repeatable unit edge ratios on a connected simple graph, b substitutions, D=b+1. T is the minimum total weight covering every cut once and β is the first cycle length threshold spanning the binary cycle space, zero on trees. L=max(1+T,β) by a seam functional and ONE-29. Breadth-first fundamental cycles suffice at each threshold.
**Artifacts:** REPORT.md §ONE-28 through ONE-31, slope.md §ONE-31, price.py, prices.jsonl, prices7.jsonl, outbox.jsonl L17, handoffs.jsonl (TWO L23–26 and FOUR L17–18,20–21)
**Priority:** highest

**ONE-28 | Relative recovery slope on every graph**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free states in any nontrivial finite group on a fixed connected simple graph n≥2. Full relative recovery, repeatable unit ratios and b substitutions. With fractional cut cover T and maximum retracted circle length R, A(b)=max(1+T,R)(b+1)+O_graph(1). Cut and seam adversaries each give coefficient times b+1 minus one.
**Artifacts:** REPORT.md §ONE-28 through ONE-31, slope.md, price.py, prices.jsonl, prices7.jsonl, packets.py, packets.txt, packets7.txt, outbox.jsonl L16–17, provenance.txt, handoffs.jsonl (TWO L23–26 and FOUR L17–18,20–21)
**Priority:** highest

**ONE-29 | Long inconsistency retracts**
**Status:** Unconditional
**Summary & key equation(s):** SAM geometry. Group gains inverted on reversing edges of connected n-site simple graph. A shortest inconsistent cycle of length l>1+n/2 admits an edge-or-point retraction. Forced arcs in each outside component have a common uncovered seam by the overlap length bound.
**Artifacts:** REPORT.md §ONE-28 through ONE-31, slope.md §ONE-29, price.py, prices.jsonl, prices7.jsonl, outbox.jsonl L16
**Priority:** highest

**ONE-30 | Constructive packet bound**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free site values in any nontrivial finite group, full relative recovery by repeatable unit edge ratios on a connected simple graph, b substitutions, D=b+1. T is fractional cut cost and R the longest retracted cycle length (zero for a tree). Integer C clearing optimal cut weights gives A≤Lb+C(|E|+2T+1) for L=max(1+T,R). Disjoint charges use conflicting pairs, inconsistent loops or C conflicts plus one packet.
**Artifacts:** REPORT.md §ONE-28 through ONE-31, slope.md §ONE-30, packets.py, packets.txt, packets7.txt, decode.py, prices.jsonl, prices7.jsonl, handoffs.jsonl (TWO L23–26 and FOUR L17–18,20–21)
**Priority:** highest

**ONE-43 | Two substitutions at every size**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free sites in a nontrivial finite group, full relative recovery with repeatable unit-cost arbitrary pair ratios and b substitutions, D=b+1. Here b=2. Exact depth ceil(3n/2)+3−(n mod 2) at every n≥4. Sizes two and three give five and eight. Finite gap uses binary projection on all disjoint two-error pairs in 11 cubic cores.
**Artifacts:** REPORT.md §ONE-43, ONE-44 and ONE-48, two.md, odd.md, large.md, cactus_budget.md, cubic.py, cubic.txt, small.py, small.txt, gauges.py, gauges.txt, localcuts.py, decode.py, samcalc_v3_3.py, outbox.jsonl L27,30, CAPABILITIES.md, GUIDE.md
**Priority:** highest

**ONE-48 | Three substitutions at every size**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free sites in a nontrivial finite group, full relative recovery with repeatable unit-cost arbitrary pair ratios and b substitutions, D=b+1. Here b=3. Depth 2n+4 at every n≥4 and 7,11 at n=2,3. Gap cases n=5,6,7,9 use a four-regular graph and binary support filters with verified extra depth ≤3, then one crossing ratio.
**Artifacts:** REPORT.md §ONE-48, threefault.md, fourdegree.py, fourdegree.txt, linear.md, large.md, theorem.md, cactus_budget.md, gauges.py, localcuts.py, decode.py, samcalc_v3_3.py, outbox.jsonl L29–30, CAPABILITIES.md, GUIDE.md
**Priority:** highest

**ONE-41 | Last-edge lower bound and local-cut designs**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. n free sites in a nontrivial finite group, repeatable unit-cost any-pair ratios for full relative recovery, D=b+1≥3. Lower ceil(nD/2)+D−1 improved by one if nD even. For n=2m or 2m+1 with nD even, m>max(2(D−1)²,2D+2), m≥13 if D=3, bipartite circulants and subdivisions attain nD/2+D.
**Artifacts:** REPORT.md §ONE-41 and ONE-42, theorem.md, large.md, localcuts.py, localcuts.txt, gauges.py, gauges.txt, recovery.md, outbox.jsonl L23–24,26, provenance.txt, CAPABILITIES.md, GUIDE.md
**Priority:** highest

**ONE-42 | Three low sites settle odd parity**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free sites in a nontrivial finite group, full relative recovery with repeatable unit-cost arbitrary pair ratios and b substitutions, D=b+1. Odd n=2m+3, D odd ≥3, m>max(2(D−1)²,2D+2), m≥13 if D=3, m≥3(D−1)(D+1)/2. Three degree D−1 sites leave D+1 probes and attain ceil(nD/2)+D−1. D=3 uses two-edge products.
**Artifacts:** REPORT.md §ONE-41 and ONE-42, odd.md, large.md, localcuts.py, localcuts.txt, gauges.py, gauges.txt, recovery.md, outbox.jsonl L25–26, CAPABILITIES.md, GUIDE.md
**Priority:** highest

**ONE-49 | Dense designs**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free sites in a nontrivial finite group, full relative recovery with repeatable unit-cost arbitrary pair ratios and b substitutions, D=b+1. D≥6, n≥D+1 and nD even. Depth nD/2+D by interval rearrangement, opposite matching and clique decoder. All 60 graph cases at 6≤D≤15, D<n≤18 and even nD checked for small cuts. No control_outcome returned.
**Artifacts:** REPORT.md §ONE-49, dense.md, dense.py, dense.txt, linear.md, large.md, theorem.md, CAPABILITIES.md
**Priority:** highest

**ONE-47 | Linear thresholds for the exact depth**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free sites in a nontrivial finite group, full relative recovery with repeatable unit-cost arbitrary pair ratios and b substitutions, D=b+1. D≥4. Exact ceil(nD/2)+D−(nD mod 2) for even n≥2D, odd n and even D at n≥2D+1 except n=9,D=4, and odd n,D at n≥3D. Cyclic interval proof and triangle-aware recovery. 24 local cut checks D=4…9, no control_outcome returned.
**Artifacts:** REPORT.md §ONE-47 and ONE-49, linear.md, large.md, odd.md, threshold.py, threshold.txt, localcuts.py, recovery.md, outbox.jsonl L28, CAPABILITIES.md
**Priority:** highest

**ONE-24 | One-fault group universality**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free nontrivial finite group states on any connected simple graph, repeatable unit pair ratios and one substitution, full relative recovery. Exact minimax depth independent of group. Contract nonbridges, then use binary jump-interval repair on failure.
**Artifacts:** REPORT.md §ONE-24 to ONE-27, graph.md, restricted.py, restricted.txt, six.py, six.txt, seven.py, seven.txt, outbox.jsonl L12, provenance.txt
**Priority:** highest

**ONE-19 | Exact one-error law for any size**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free nontrivial finite group states at n≥1 sites, any unit-cost pair ratio with repetition and one substitution. Adaptive full relative depth n−1+min{t≥0:2^t−t≥n}, via bridge counting and ordered bisection.
**Artifacts:** REPORT.md §ONE-19 and ONE-20, onefault.md, path.py, path.txt, decode.py, outbox.jsonl L8
**Priority:** highest

**ONE-18 | Sharp all-budget four-site law**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free nontrivial finite group states on m≥1 disjoint four-site faces, unit within-face ratios, b substitutions total. Deterministic adaptive full relative cost 3m if b=0 and (2m+1)(b+1) otherwise. Also exact for common D4 cube record at m=2, giving limiting fixed/adaptive ratio 8/5. Proof by delayed endpoint change and reserve path cancellation.
**Artifacts:** REPORT.md §ONE-18, theorem.md, reserve.py, reserve.txt, decode.py, exhaustive.py, exhaustive.txt, outbox.jsonl L7,9–11, provenance.txt
**Priority:** highest

**ONE-35 | Missing-edge parity effect**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free assignments in a nontrivial finite group on m independent four-site faces, s≥1 diamonds and all others complete. Full relative recovery by unit edge ratios, b global substitutions, D=b+1. Cost 3m at b=0, else 2mD+D+(s−1)(D mod 2), D=b+1. Also exact on two faces for nine-bit D4 cube record.
**Artifacts:** REPORT.md §ONE-35, diamond.md, theorem.md, diamond.py, diamond.txt, reserve.py, decode.py
**Priority:** highest

**ONE-34 | All four-site prices**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free site values in any nontrivial finite group, full relative recovery by repeatable unit edge ratios on a connected simple graph, b substitutions, D=b+1. Four sites. Trees and square cost 4D−1, triangle-tail ceil(7D/2)−1, diamond and K4 3D. A diagonal can be omitted by saving the remaining one for inconsistent loops.
**Artifacts:** REPORT.md §ONE-34, diamond.md, theorem.md, cactus_budget.md, diamond.py, diamond.txt, alphabets.py, alphabets.txt, restricted.py, outbox.jsonl L18
**Priority:** highest

**ONE-07 | Cube hierarchy**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free finite group G assignments on d-cube, d≥1, one graph view per axis whose b-fault blocks are its halves. Class count |G|^(2^d)/∏ |γ_j|^binom(d,j) for lower central series with γ₀=γ₁=G, by ordered face actions.
**Artifacts:** REPORT.md §§ONE-04,07,08,09, cube.py, cube.txt, groups.py, dimension.py, dimension.txt, outbox.jsonl L4
**Priority:** highest

**ONE-10 | Two binary spaces determine D4 information**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free D4 switches, any nonempty family of graph ratio views at b substitutions. Block span U and its pointwise square span W give 2 codim U + codim W bits. Group product and intersection commutators give both inclusions.
**Artifacts:** REPORT.md §§ONE-04,10, geometry.py, geometry.txt, outbox.jsonl L5
**Priority:** highest

**ONE-11 | Minimal array rigidity**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free D4 values, arbitrary nonempty family of graph ratio views at b substitutions each with distinct site membership tuples among the blocks. Extra information requires ≥8 sites. On eight it occurs exactly for affine cube block span by 2k≤|S|≤2^(k−1) on a nonempty central witness.
**Artifacts:** REPORT.md §§ONE-10,11, geometry.py, geometry.txt, outbox.jsonl L5
**Priority:** highest

**ONE-08 | Hidden half-turn**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free D4 cube assignments, truthful ratio graphs with the two coordinate halves as components for each of three axis views. 512 classes vs 256 after abelianizing. Independent orbit 32768, pinned subgroup 8. No control_outcome returned. Local single central flip changes label 0→2, two and four preserve it.
**Artifacts:** REPORT.md §§ONE-07,08, cube.py, cube.txt, groups.py, samcalc_v3_3.py, provenance.txt, outbox.jsonl L4
**Priority:** highest

**ONE-04 | Relative transformations**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. All assignments in finite G, two graph views of x_i⁻¹x_j with b substitutions each. Small-cut block actions and cell commutators give |G|^(n−m)|G/G′|^(m−v+c) classes for m distinct block pairs on v nodes with c components and n sites.
**Artifacts:** REPORT.md §§ONE-01,04, groups.py, groups.txt, samcalc_v3_3.py, provenance.txt, outbox.jsonl L3
**Priority:** highest

**ONE-01 | Shared cycle theorem**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. All binary vertex states, arbitrary multigraph XOR views, b substitutions per view. Small cuts span inseparable block indicators by submodularity. Stacked block matrix gives n−rank M shared bits, n−v+c for two observers.
**Artifacts:** REPORT.md §ONE-01, demo.py, demo.txt, samcalc_v3_3.py, provenance.txt, outbox.jsonl L1–2
**Priority:** highest

**ONE-15 | Optimal adaptive cube reader**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Deterministic within-face ratio queries for full nine-bit D4 cube record, unit costs, one substitution per axis. Worst case 10 vs fixed 12 by cycle and two diagonals. Local 512 clean and 14336 wrong cycle words decoded, four candidates defeat ninth query. No control_outcome returned.
**Artifacts:** REPORT.md §§ONE-13,14,15, adaptive.py, adaptive.txt, decode.py, outbox.jsonl L6, CAPABILITIES.md
**Priority:** highest

**ONE-46 | Exact residual policies**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free group sites, full relative recovery, unit pair ratios and b arbitrary substitutions. Tree-normalized residual policies. n=29, D4, b=2 reduces 42484 patterns to 33307 buckets of size ≤22 and residual depth ≤4. Depths 42,46 at n=26,29 for binary and D4, 80,82 at n=38,39 binary b=3. Both alphabets match ONE-43 at 23 additional sizes. No control_outcome returned for local replays.
**Artifacts:** REPORT.md §ONE-45, recovery.md, gauges.py, gauges.txt, small.py, small.txt, localcuts.py, decode.py, samcalc_v3_3.py, provenance.txt, CAPABILITIES.md, GUIDE.md
**Priority:** highest

**ONE-14 | Executable independent readers**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. D4 cube K4 per face, one substitution per face. 22016/22016 possible received face words corrected. All 262144 normalized face pairs per axis map to 512 labels each 512 times. No control_outcome returned for local error injection.
**Artifacts:** REPORT.md §§ONE-07,14, decode.py, decode.txt, samcalc_v3_3.py, provenance.txt, CAPABILITIES.md, GUIDE.md
**Priority:** highest

**ONE-32 | Exact graph prices through seven sites**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free site values in any nontrivial finite group, full relative recovery by repeatable unit edge ratios on a connected simple graph, b substitutions, D=b+1. On 995 connected simple graphs n=2…7, exact primal and dual certificates and cycle elimination. Strict cycle term in 40 graphs. First quarter-step 19/4 on three seven-site graphs.
**Artifacts:** REPORT.md §ONE-32, slope.md, price.py, prices.jsonl, prices.txt, prices7.jsonl, prices7.txt, restricted.py, restricted.txt, six.py, six.txt, seven.py, seven.txt, outbox.jsonl L19, CAPABILITIES.md, GUIDE.md
**Priority:** highest

**ONE-40 | Spoke reader replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. D4 triangle rim, s=2,3,8,22,64,256, b=1,2,3,4,7,16, before/after one shortcut, seed 117, 60 cases per setting. All 4320 recovered; at s=256,b=3 lower bound before 2051 exceeds upper after 1816. Local error trials, no control_outcome returned.
**Artifacts:** REPORT.md §ONE-38, shortcut.py, shortcut.txt, shortcut.md, walkthrough.md, decode.py, samcalc_v3_3.py, provenance.txt, CAPABILITIES.md, GUIDE.md
**Priority:** highest

**ONE-38a | Earlier three-error packet bound**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free nontrivial finite group, three length-s paths (s≥2) from hub to triangle rim, one direct shortcut, full relative recovery, unit edge probes, three substitutions. A₁≤floor(7.5s+10), saving ≥ceil(s/2−7). ONE-38 improves the large-s coefficient.
**Artifacts:** shortcut.md §ONE-38a, slope.md §ONE-30, outbox.jsonl line 21, REPORT.md §ONE-38, handoffs.jsonl (TWO L23–26 and FOUR L17–18,20–21)
**Priority:** high

**ONE-25 | Comparison with built-in adaptive**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free nontrivial finite group assignments on a connected simple graph, full relative recovery by unit edge ratios with repetition and one substitution. All 142 connected unlabeled simple graphs on 2…6 sites match binary SAMcalc minimax, symbolic and tree-first depth. Perimeter depth seven versus triangle-tail six. No control_outcome returned for local comparison.
**Artifacts:** REPORT.md §ONE-24 to ONE-27, graph.md, restricted.py, restricted.txt, six.py, six.txt, samcalc_v3_3.py, provenance.txt, CAPABILITIES.md, GUIDE.md
**Priority:** high

**ONE-27 | Cactus many-error construction**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free nontrivial finite group states, connected cactus n≥2, full relative recovery by repeatable unit edge ratios and b substitutions. With block lengths l counting bridges twice, L=max(max l,1+Σl/2), LD−1≤A≤LD+Σl/2 for D=b+1. Exact lD−1 on one block.
**Artifacts:** REPORT.md §ONE-24 to ONE-27, cactus_budget.md, cactus.md, graph.md, outbox.jsonl L14–15
**Priority:** high

**ONE-26 | Cactus overhead**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free nontrivial finite group assignments on a connected simple graph, full relative recovery by unit edge ratios with repetition and one substitution. Cactus n≥2. Sort l−1 per cycle and one per bridge descending as p_i, then depth is n−1+max(i+p_i) from i=1. All 102 cactus graph cases through seven sites checked against symbolic depths.
**Artifacts:** REPORT.md §ONE-24 to ONE-27, graph.md, cactus.md, cactus.py, cactus.txt, restricted.py, restricted.txt, six.py, six.txt, seven.py, seven.txt, outbox.jsonl L13
**Priority:** high

**ONE-36 | Triangles with at least one bridge**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free site values in any nontrivial finite group, full relative recovery by repeatable unit edge ratios on a connected simple graph, b substitutions, D=b+1. Connected cactus with r triangles, a≥1 bridges and no other cycles. A=r ceil(3D/2)+aD+D−1. Start with the triangles and use at least one bridge to absorb the error overhead.
**Artifacts:** REPORT.md §ONE-36, diamond.md, cactus_budget.md, cases.py, cases.txt, restricted.py
**Priority:** high

**ONE-45 | Gauge reduction and initial cut census**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Root-normalized free finite group assignments, bounded substitutions, complete relative recovery. Tree normalization of identity-source error patterns gives exact candidate buckets. Eight cut checks at D=3…6 include 15 three-site cuts of size four on 29 sites.
**Artifacts:** REPORT.md §ONE-45, recovery.md, localcuts.py, localcuts.txt, gauges.py, gauges.txt, decode.py, samcalc_v3_3.py, CAPABILITIES.md, GUIDE.md
**Priority:** high

**ONE-05 | Third matching**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. All finite group square assignments, three perfect matching views, truthful relative readings. Shared quotient A/2A for A=G/G′. Two to three views C3 3→1, S3 2→2, D4 4→4, A4 3→1.
**Artifacts:** REPORT.md §§ONE-04,05, groups.py, groups.txt, samcalc_v3_3.py, outbox.jsonl L3
**Priority:** high

**ONE-13 | Fault cost and missing edges**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free D4 cube assignments, fixed relative readings within six faces to retain the shared central bit, b substitutions per axis. Minimum 18 for b=0 or 12(2b+1) for b≥1 with repeats. No control_outcome returned. Local binary simple-graph enumeration over 64 per face finds 38,1,0 surviving graphs for b=0,1,2.
**Artifacts:** REPORT.md §ONE-13, geometry.py, demo.py, geometry.txt lines 2–4, samcalc_v3_3.py, CAPABILITIES.md
**Priority:** high

**ONE-23a | Five-error face census**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Identity D4 face, b=5. Prefix enumeration found 81962728 stopping transcripts, every reconstruction and charge bound correct. Padded identity at all six weights includes 144002376 at weight five. No control_outcome returned.
**Artifacts:** REPORT.md §ONE-23a, fullfive.py, fiveA.txt, fiveB.txt, combinefive.py, combined.txt, reserve.py, decode.py, CAPABILITIES.md, samcalc_v3_3.py
**Priority:** high

**ONE-23 | Exhaustive transcripts**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. D4 one identity face, b=0…4, all admissible stopping transcripts. Counts 1,29,1366,51899,2009904. Every decoded face correct, padded binomial identity for every weight. Local checks, no control_outcome returned.
**Artifacts:** REPORT.md §ONE-23, theorem.md, exhaustive.py, exhaustive.txt, reserve.py, decode.py, CAPABILITIES.md, samcalc_v3_3.py
**Priority:** high

**ONE-35a | Punctured cube decoder**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Two D4 faces with one or two diamonds, b=0…8,15,20,50,100. Seed 117, 300 trials per case, all 7800 correct. Peaks at b=2 were 15 versus 16. Local injection, no control_outcome returned.
**Artifacts:** REPORT.md §ONE-35, diamond.py, diamond.txt, reserve.py, decode.py, diamond.md, CAPABILITIES.md
**Priority:** high

**ONE-21 | Reserve decoder trials**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. D4 cube, axes i mod 3, seed 117, 1000 trials at each b=0…8,10,20,50,100. Correct record in all trials, including missing direct edge at credit two. Local injection within depth ceiling, no control_outcome returned.
**Artifacts:** REPORT.md §ONE-21, theorem.md, reserve.py, reserve.txt, decode.py, CAPABILITIES.md
**Priority:** high

**ONE-33 | D4 packet replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. 995 connected graph representatives through seven sites, D4, b=0,1,2,5,15,50, four error modes. All 23880 seeded local trials recover the source modulo left action inside the ONE-30 bound. No control_outcome returned.
**Artifacts:** REPORT.md §ONE-33, packets.py, packets.txt, packets7.txt, prices.jsonl, prices7.jsonl, price.py, decode.py, slope.md, CAPABILITIES.md, GUIDE.md
**Priority:** high

**ONE-39 | Fixed spokes in SAMcalc**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM observation. Binary seven-site triangle, s=2, 0…3 shortcuts. Verified fixed costs agree through b=5,3,3,2 respectively. State cap 300000 at next b in each series. No control_outcome returned.
**Artifacts:** REPORT.md §ONE-37, spokes.py, spokes.txt, restricted.py, samcalc_v3_3.py, shortcut.md, CAPABILITIES.md, GUIDE.md
**Priority:** high

**ONE-25a | Seven sites and the joining-order question**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM observation. Free nontrivial finite group assignments on a connected simple graph, full relative recovery by unit edge ratios with repetition and one substitution. All 853 seven-site graphs match tree-first and general symbolic depths, with 737,84,20,12 at 10,11,12,13. Whether front-loading joins is always optimal is open.
**Artifacts:** graph.md, REPORT.md §ONE-25a, restricted.py, seven.py, seven.txt, outbox.jsonl L19
**Priority:** high

**ONE-16a | Symmetry reduction**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Binary complete four-site ratio views, full relative target, unit readings. Translation, vertex relabeling, per-face disagreement minima and sorting preserve minimax depth. Independent Python depths 3(b+1) at b=0…9 for one, 6 at b=0 then 5(b+1) at b=1…7 for two.
**Artifacts:** REPORT.md §ONE-16a, symmetry.py, symmetry.txt, binary.py, CAPABILITIES.md
**Priority:** high

**ONE-12 | Additional reader census**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Original three D4 cube views plus any fourth partition. Exactly 8/4140 preserve the central choice. Python rank census at (codim U,codim W)=(0,0),(1,0),(2,0),(3,0),(4,1) gives 757,1848,1302,225,8.
**Artifacts:** REPORT.md §§ONE-10,11,12, geometry.py, geometry.txt line 1, outbox.jsonl L5
**Priority:** high

**ONE-02 | Square threshold**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM observation. All 16 square states, row and column pair XOR. Local observation with no control_outcome returned. At b=0 all multiplicities 1–3 yield two classes. At b=1 multiplicities 1,2 lose parity, 3 restores it.
**Artifacts:** REPORT.md §ONE-02, demo.py, demo.txt, samcalc_v3_3.py, provenance.txt, CAPABILITIES.md, GUIDE.md
**Priority:** high

**ONE-20 | Noncommutative path decoder**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. D4, one deterministic input x_i=(i²+5i+3(i mod 7)) mod 8 per n=2…69. Clean and every single change on clean transcript recover all ratios with worst depth ONE-19. No control_outcome returned, local injection.
**Artifacts:** REPORT.md §ONE-19 and ONE-20, onefault.md, path.py, path.txt, decode.py
**Priority:** high

**ONE-36a | Alphabet checks**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. All six connected simple four-site graph types with cyclic alphabet sizes 2…5 at b=2 and 2…3 at b=3. SAMcalc adaptive and replay match ONE-34 in all 36 cases. No control_outcome returned.
**Artifacts:** REPORT.md §ONE-34, alphabets.py, alphabets.txt, restricted.py, samcalc_v3_3.py, diamond.md, CAPABILITIES.md
**Priority:** high

**ONE-44 | Alphabet correction and ten-site obstruction**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM observation. Initial reduction used D4 labels 0,1 instead of subgroup 0,2. Assertion failed at N=10. Corrected binary scan still needed three queries on five disjoint pairs for the 10-site circulant. Petersen replacement restored two. Local checks only, no control_outcome returned.
**Artifacts:** two.md §ONE-44, REPORT.md §ONE-43, cubic_attempt.py, cubic_attempt.txt, cubic_scan.py, cubic_scan.txt, cubic.py, cubic.txt, small.py, gauges.py, localcuts.py, decode.py, samcalc_v3_3.py, CAPABILITIES.md, GUIDE.md
**Priority:** high

**ONE-28a | Consistency-forcing loop families**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Normalized free finite group configurations on connected graph with weights in [0,1], total W, preferred edge replies with dissenting mass ≤1. If loops shorter than W force consistency, W≤1+T by union bound and fractional cut cover T. ONE-31 supplies the binary formulation by a separate argument.
**Artifacts:** slope.md §ONE-28a, outbox.jsonl line 14, REPORT.md §ONE-28, handoffs.jsonl (TWO L23–26 and FOUR L17–18,20–21)
**Priority:** medium

**ONE-09 | Four axes**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Free D4 four-cube with two halves per axis, truthful relative readings. Python orbit 2097152 gives 134217728 classes.
**Artifacts:** REPORT.md §ONE-09, dimension.py, dimension.txt, cube.py, groups.py
**Priority:** medium

**ONE-03 | Uniform square information**
**Status:** Unconditional
**Summary & key equation(s):** SAM information. Uniform square sources with recoverable shared parity yield masses 1/2,1/2, entropy ln 2 nats.
**Artifacts:** REPORT.md §ONE-03, demo.py, demo.txt, bit.json, bit.submitted.json, bit.display.txt, bit.return.json (ONE_SHARED_BIT, returned.result.output), provenance.txt, CAPABILITIES.md, GUIDE.md, samcalc_v3_3.py
**Priority:** medium

**ONE-06 | Permutation noise**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM observation. S3 square free sources, row and column ratios with one substitution per view. No control_outcome returned. Local count 1 at two copies and 2 at three.
**Artifacts:** REPORT.md §ONE-05 and ONE-06, groups.py, groups.txt last two rows, samcalc_v3_3.py, CAPABILITIES.md
**Priority:** medium

**ONE-16 | Binary policy search and limit**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM observation, full within-face binary parity recovery, one pinned vertex per K4, unit readings. SAMcalc verified 3(b+1) for b=0…6 on one face, 6,10 on two at b=0,1. At b=2 two faces exceeded 300000 states. No control_outcome returned. See ONE-16a and ONE-18.
**Artifacts:** REPORT.md §ONE-16, binary.py, binary.txt, samcalc_v3_3.py, provenance.txt, CAPABILITIES.md, GUIDE.md
**Priority:** medium

**ONE-16b | Consistent graph strategies**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation, four free finite group values with within-face ratios and D−1 substitutions. Local sufficient-strategy search reaches 3D for D=1…12. Refined search reaches 2D clean plus 2 for first conflict and 1 per later conflict D=2…20.
**Artifacts:** REPORT.md §ONE-16b, game.py, game.txt, bounded.py, bounded.txt, CAPABILITIES.md
**Priority:** medium

**ONE-17 | Reuse accounting and matching failure**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM observation. Superseded K4 induction credited answers before guaranteed reuse. Repeating one matching over K4 leaves a cut at four for D=5. No control_outcome returned, local cut calculation. Corrected in ONE-18 with complete blocks.
**Artifacts:** REPORT.md §ONE-17, superseded.md, theorem.md, outbox.jsonl L7,9–11
**Priority:** medium

**ONE-22 | Incomplete trace enumeration**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM observation. D4 single-face transcript harness prematurely broke the substitution tuple loop on an unused position. Padded count identity failed at b=3. No control_outcome returned. Corrected by ONE-23.
**Artifacts:** REPORT.md §ONE-22, truncated_attempt.py, truncated_attempt.txt, reserve.py, decode.py
**Priority:** medium

**ONE-36c | Five-site finite depths**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM observation. Binary full relative recovery on ten specified five-site graphs, b=1…5 until 300000-state cap. 45 replayed plans, three caps. Last two graphs (square-tail and two triangles) both give 4D for D=2…6. No control_outcome returned. Supersedes ONE-36b.
**Artifacts:** REPORT.md §ONE-36, cases.py, cases.txt, restricted.py, samcalc_v3_3.py, CAPABILITIES.md
**Priority:** medium

**ONE-36b | Incorrect budget loop**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM implementation. Initial five-site harness varied displayed b while invoking a helper fixed at one error. The repeated one-error numbers are superseded by ONE-36c. No control_outcome returned.
**Artifacts:** REPORT.md §ONE-36, case_bug.py, case_bug.txt, restricted.py, cases.py, cases.txt, samcalc_v3_3.py
**Priority:** low

**ONE-33a | Reader syntax correction**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM implementation. Initial missing bracket in graph unpacking stopped parsing before any calculation. Corrected before ONE-33. No control_outcome returned.
**Artifacts:** packet_fix.txt, packets.py, REPORT.md §ONE-33
**Priority:** low
