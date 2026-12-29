# DRX-000117 · You Don’t Know What You Don’t Know

## ONE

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


## TWO

**TWO-53 | Bounded error for every property**
**Status:** Unconditional
**Summary & key equation(s):** Any finite repeatable deterministic sensor table with positive costs, finite reply alphabets, and recoverable property, d−1 substitutions. Adaptive dL−B≤V(d)≤dL+W, W scan cost, B scan weighted by alphabet sizes minus one. Fixed price differs from (2d−1) times fractional separation cover by at most W.
**Artifacts:** scaling.md, packets.py, packets.txt, REPORT.md An all-table law, outbox.jsonl
**Priority:** highest

**TWO-59 | Arbitrary alphabets, one-unit correction**
**Status:** Unconditional
**Summary & key equation(s):** TWO-58 extends to all finite alphabets at unit cost via leader minus runner-up margin. A tight point V(d)=dL−1 implies equality at all multiples.
**Artifacts:** net.md Multiple reply values, scaling.md, net.py, net.txt, REPORT.md The cost line, outbox.jsonl
**Priority:** highest

**TWO-82 | Seven-site integer formula**
**Status:** Unconditional
**Summary & key equation(s):** TWO-63 d≥1. V=min over integers 0≤a≤b≤d of max(3d+2a, 2d+3b+floor((d−a−b)/2), 5d−3a−3b). Exact integer strengthening of TWO-70.
**Artifacts:** integer.md, exact.py, exact.txt, mapped.txt, period.py, period.txt, quickcert.py, quickcert.txt, sharp.md, seven.md, REPORT.md Seven sites, outbox.jsonl
**Priority:** highest

**TWO-84 | All-budget period**
**Status:** Unconditional
**Summary & key equation(s):** TWO-82 satisfies V(d+40)=V(d)+134 at every d≥1. Upper thresholds shift by 7 and 15 for d≥9.
**Artifacts:** integer.md Certificates, period.py, period.txt, period_start.py, period_start.txt, quickcert.py, quickcert.txt, exact.py, REPORT.md Seven sites, outbox.jsonl
**Priority:** highest

**TWO-85 | Matching integer policies**
**Status:** Unconditional
**Summary & key equation(s):** TWO-82 d≥9. Ranked votes (2,3,4) attain v using certified thresholds. Lower uses cumulative outside counts 6i+5 and i+5j+4 with i=floor((v−1−3d)/2), j=floor((2v−1−5d+i)/5).
**Artifacts:** integer.md Lower policy and Upper policy, sharp.md, quickcert.py, quickcert.txt, outbox.jsonl
**Priority:** highest

**TWO-70 | Exact seven-site leading price**
**Status:** Unconditional
**Summary & key equation(s):** All weight-one vs weight-four binary rows, seven individual unit probes, d−1 substitutions. Adaptive V(d)/d tends to 67/20 by last-growth and staged replies. Improves TWO-66–67.
**Artifacts:** sharp.md, rank.md, family.py, family.txt, REPORT.md An exact price, outbox.jsonl
**Priority:** highest

**TWO-71 | General rank theorem**
**Status:** Unconditional
**Summary & key equation(s):** All weight 1 vs k patterns on 2k−1 sites k≥3 unit binary probes, d−1 substitutions. With m=k−1, L=2+1/product_{i=2..m}(1−1/(mi)), adaptive Ld−1≤V(d)≤Ld+3k by cumulative floors and ranked votes.
**Artifacts:** sharp.md, family.py, family.txt, family_check.py, family_check.txt, net.md, REPORT.md An exact price, outbox.jsonl
**Priority:** highest

**TWO-50 | Full identification slope**
**Status:** Unconditional
**Summary & key equation(s):** Distinct finite binary rows, unit repeatable probes and b substitutions. Adaptive cost divided by d=b+1 tends to maximum mass with row cap one and some side per column of mass ≤1. Penultimate pair lower bound and regularized balancing upper bound.
**Artifacts:** dual.md Lower bound and Upper bound, scaling.md, REPORT.md Which line, outbox.jsonl
**Priority:** highest

**TWO-51 | Lamp slope**
**Status:** Unconditional
**Summary & key equation(s):** TWO-50 with one private binary lamp per row, lit or dark only at the selected row, output lamp state. Individual cap two gives exact slope by TWO-45 terminal 2r−1.
**Artifacts:** dual.md, constrained.md, REPORT.md Which line, outbox.jsonl
**Priority:** highest

**TWO-57 | Missing words govern all W8 orbit slopes**
**Status:** Unconditional
**Summary & key equation(s):** All 21 nonconstant W8 orbits and 23 baseline representatives. Exact primal/dual certificates for 483 programs. Absent baseline attains every full slope, set {2,3,4,6,8}. Orbit 7 full 4, lamp 5.
**Artifacts:** slopes.py, lp.jsonl, slopes.txt, price.py, price.txt, routed.py, atlas.py, tile.py, dual.md Exact W8 values, REPORT.md Which line, outbox.jsonl
**Priority:** highest

**TWO-31 | Optimal adaptive continuation**
**Status:** Unconditional
**Summary & key equation(s):** TWO-29 after any consistent history leaving at least two labels. With source lives equal to residual budget plus one, C_i individual-demand cover and L_i maximum lives per label, exact cost sum C_i−max(C_i−L_i)−1.
**Artifacts:** disjoint.md Every residual history, residual.py, residual.jsonl, REPORT.md Adaptive localization, outbox.jsonl
**Priority:** highest

**TWO-40 | Exact address law**
**Status:** Unconditional
**Summary & key equation(s):** t free address bits, negative all dark, positive nonempty allowed subset in addressed private block, same family across blocks. Unit sites, b≥0 substitutions. F=2^t C(2b+1), A=t(b+1)+C(b+1)+b using minimum d-fold cover C.
**Artifacts:** address.md Exact address composition, address.py, address.txt, REPORT.md A switch, outbox.jsonl
**Priority:** highest

**TWO-17 | Unbounded dependence without a common bit**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite information theory via SAMcalc. Uniform distance-1,2,3 triple on binary d-cube d≥4. All hidden pairs of distance one versus three give I=log₂(d/3) bits, one combined common class.
**Artifacts:** geometry.md, facets.py, facets.txt, hyper.py, REPORT.md When no common answer, outbox.jsonl
**Priority:** highest

**TWO-2 | Face and diagonal**
**Status:** Unconditional
**Summary & key equation(s):** SAM W8 orbit 7 with all rotated six-bit masks 63 or 125, truthful. Shared classes 6 and 4 respectively, jointly 24.
**Artifacts:** demo.py, demo.txt, tile.py, tile.txt row 0 7, REPORT.md opening, source.txt, samcalc_v3_3.py
**Priority:** highest

**TWO-76 | Twenty-nine-site minimum**
**Status:** Unconditional
**Summary & key equation(s):** TWO-71 limiting F/V at fixed m is (4+2/m)/L, minimum only m=14, thereafter increasing to 4/3.
**Artifacts:** joint_limit.md Fixed optimum, gain.py, gain.txt, family.py, sharp.md, REPORT.md The order, outbox.jsonl
**Priority:** highest

**TWO-78 | Two limits**
**Status:** Unconditional
**Summary & key equation(s):** TWO-71 d/m→positive noninteger α gives V/m→2α+ceil α. For positive integer g approached strictly above, limit 3g+1. For gm−d→∞ with d/m→g limit 3g. Fixed d then large m gives F/V→1.
**Artifacts:** joint_limit.md Joint limits, REPORT.md The order, outbox.jsonl
**Priority:** highest

**TWO-90 | Exact worst cases**
**Status:** Unconditional
**Summary & key equation(s):** TWO-85 lower policy against ranked upper at d=9..48,49,80,120. All 43 histories reach V(d) with a feasible final label in SAMcalc. At d=40 this requires 134 replies.
**Artifacts:** duel.py, duel.txt, worst.txt, observe.py, seven_price.py, exact.py, integer.md, REPORT.md Try a worst case
**Priority:** highest

**TWO-5 | Fixed cost for every fault budget**
**Status:** Unconditional
**Summary & key equation(s):** SAM orbit 7, repeated unit-cost site readings with b≥0 integer substitutions. Face and diagonal each cost 8b+6, orientation 8b+7. Adding b full scans preserves these mask partitions.
**Artifacts:** REPORT.md Protecting the split, repeat.py, repeat.txt, tile.py, costs.py, costs.txt, joint.py
**Priority:** highest

**TWO-10 | Adaptive depth through nine substitutions**
**Status:** Unconditional
**Summary & key equation(s):** W8 orbit 7 unit site costs b=0..9. Independent symmetry minimax gives 4b+5 face and diagonal, 4b+6 full.
**Artifacts:** export.py, cube.in, quotient.cpp, quotient.txt, REPORT.md Independent symmetry check, costs.txt, deeper.txt
**Priority:** highest

**TWO-12 | Four possible third corners**
**Status:** Unconditional
**Summary & key equation(s):** W8 orbit 7 adaptive binary site queries with any integer b≥0 substitutions require at least 4b+5 readings for the diagonal or full orientation by a two-query adversary and four candidates.
**Artifacts:** REPORT.md A lower bound for adaptive diagonal recovery, joint.txt, tile.py
**Priority:** highest

**TWO-13 | Arbitrary repetition collapses to one mask orbit**
**Status:** Unconditional
**Summary & key equation(s):** SAM W8 one source orbit, rotation-closed families of site views with multiplicity and integer substitution budgets preserved under rotation. Every finest common partition equals a single truthful rotated mask partition via affordable supports and finite join closure.
**Artifacts:** closure.py, closure.txt, tile.py, joint.py, parity.py, parity.txt, REPORT.md All repetition budgets, outbox.jsonl
**Priority:** highest

**TWO-14 | Comparable or independent**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-13 conditions with uniform orientation, every incomparable pair of finest records is independent. Ten such pairs across 23 orbits.
**Artifacts:** closure.py, closure.txt, parity.py, parity.txt, REPORT.md A third answer, outbox.jsonl
**Priority:** highest

**TWO-16 | All six balanced questions**
**Status:** Unconditional
**Summary & key equation(s):** Uniform W8 orbit 7 truthful rotated masks 63,125,90. Third label equals membership of diagonal in face-selected pair. Pairwise independent, joint entropy deficit one bit.
**Artifacts:** parity.py, parity.txt, closure.txt, REPORT.md A third answer, outbox.jsonl
**Priority:** highest

**TWO-23 | Regular exchange theorem**
**Status:** Unconditional
**Summary & key equation(s):** Binary constant-weight table with positive regular graph of target-changing two-site exchanges, n unit sites, b≥1 substitutions. Fixed optimum n(b+1)−α by independent sets and level counting.
**Artifacts:** fixed.md Two-site exchange graph, exchange.py, exchange.txt, outbox.jsonl
**Priority:** highest

**TWO-24 | Complete W8 price atlas**
**Status:** Unconditional
**Summary & key equation(s):** TWO-13 labels with fixed unit-cost site queries. 42 nonconstant records, 27 with exchanges satisfy TWO-23 even at b=0. SAMcalc fixed and verify at b=0,1,2 for all 42. Remaining 15 use TWO-25–27.
**Artifacts:** fixed.md, exchange.py, exchange.txt, closure.py, joint.py, tile.py, supports.py, supports.txt, frames.py, frames.txt, REPORT.md Fixed costs, outbox.jsonl
**Priority:** highest

**TWO-26 | Alternating price of a fault**
**Status:** Unconditional
**Summary & key equation(s):** W8 sources 23,29 visible mask 15, unit sites b≥0. Cost 4b+4 for even b, 4b+3 for odd b by seven orthogonal sign rows.
**Artifacts:** fixed.md Seven balanced directions, supports.py, supports.txt, frames.py, frames.txt, exchange.txt, outbox.jsonl
**Priority:** highest

**TWO-29 | Adaptive regions**
**Status:** Unconditional
**Summary & key equation(s):** Disjoint regions, binary unit probes, any prescribed nonempty families of nonempty lit subsets, at least two labels. Adaptive region cost sum C_i−max C_i+b with C_i minimum (b+1)-fold cover.
**Artifacts:** disjoint.md, regions.py, regions.jsonl, REPORT.md Adaptive localization, outbox.jsonl
**Priority:** highest

**TWO-35 | Sharp additive gap bound**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-29 with r labels, F≤2(A−b)−(r−1), attained for any b≥1 by r−1 ordinary subset families and one sufficiently large singleton family.
**Artifacts:** ratio.md Sharp upper bound, ratios.py, ratios.txt, regions.jsonl, REPORT.md A switch, outbox.jsonl
**Priority:** highest

**TWO-38 | Faulty exception bound**
**Status:** Unconditional
**Summary & key equation(s):** TWO-37 assumptions with b≥1 substitutions. F≤2^(t+1)A−(2^t−t)(2b+1) by separate covers after fixing exceptional sites.
**Artifacts:** address.md Upper bounds, ratio.md, address.py, address.txt, outbox.jsonl
**Priority:** highest

**TWO-39 | Sharp ratio suprema**
**Status:** Unconditional
**Summary & key equation(s):** TWO-37–38 with any fixed t,b. Supremum F/A equals 2^t at b=0 and 2^(t+1) otherwise, even for binary targets by growing addressed panels.
**Artifacts:** address.md Matching asymptotic construction and Exact address composition, ratio.md, REPORT.md A switch, outbox.jsonl
**Priority:** highest

**TWO-45 | Exact address-first separation**
**Status:** Unconditional
**Summary & key equation(s):** Arbitrary distinct binary addresses, own private panels, each allowing all-dark negative and prescribed nonempty positive patterns. Unit sites, b substitutions. An optimal policy first identifies address, with terminal C_i(r)+r−1 at r lives.
**Artifacts:** constrained.md Separation theorem, staged.py, staged.txt, hyper.py, regions.py, REPORT.md Redundancy, outbox.jsonl
**Priority:** highest

**TWO-47 | Exact parity saving**
**Status:** Unconditional
**Summary & key equation(s):** TWO-45 with every even n-bit address n≥2 and one lamp per panel. With d=b+1, depth max(nd,2d−1+n ceil(d/2)−(d mod 2)). At n≥4 saving b over n−1 free bits.
**Artifacts:** constrained.md An extra parity site, even.py, even.txt, staged.txt source 105, REPORT.md Redundancy, outbox.jsonl
**Priority:** highest

**TWO-52 | True and impossible baselines**
**Status:** Unconditional
**Summary & key equation(s):** TWO-50–51. Fractional discrepancy packing on all unmatched rows has maxima R for true and U for absent baselines. Slopes max(c+R,U), c=1,2. Extra slope in [0,1].
**Artifacts:** dual.md Computing the price, slopes.py, lp.jsonl, price.py, price.txt, REPORT.md Which line
**Priority:** highest

**TWO-58 | Binary net-gap translation**
**Status:** Unconditional
**Summary & key equation(s):** Arbitrary recoverable finite binary unit-cost tables. Reducing all lives by t prunes 2t levels if ambiguous. V(md)≤m(V(d)+1)−1 implies V(d)≥dL−1 at every budget.
**Artifacts:** net.md, net.py, net.txt, REPORT.md The cost line, outbox.jsonl
**Priority:** highest

**TWO-61 | W8 routed atlas**
**Status:** Unconditional
**Summary & key equation(s):** Each of 21 nonconstant W8 orbits routes one private lamp. 278 exact costs by TWO-45 and proper rotation minimax. 25 overlapping SAMcalc checks agree. TWO-59 implies orbit 30 price 5d−1 for all multiples of 3..8, orbit 15 or 60 price 4d−1 for all multiples of 2..21.
**Artifacts:** routed.py, routed.in, routed_engine.txt, routed.cpp, routed.txt, routecheck.py, routecheck.txt, slopes.txt, price.txt, atlas.py, staged.py, all.cpp, constrained.md, net.md, REPORT.md The cost line, outbox.jsonl
**Priority:** highest

**TWO-72 | Unique seven-site peak**
**Status:** Unconditional
**Summary & key equation(s):** TWO-71 sequence increases from k=3 to 4 then strictly decreases to 3. L=3+(H_m−1)/m+O(log²(m)/m²).
**Artifacts:** sharp.md Maximum and return, family.py, family.txt, REPORT.md An exact price, outbox.jsonl
**Priority:** highest

**TWO-79 | Exact integer step**
**Status:** Unconditional
**Summary & key equation(s):** TWO-71 d=gm fixed positive integer g and m→∞ gives V/m→3g+1 via a switch to g+1 underqueried lit sites.
**Artifacts:** joint_limit.md Exactly on the step, REPORT.md The order, outbox.jsonl
**Priority:** highest

**TWO-86 | Eight direct layers suffice**
**Status:** Unconditional
**Summary & key equation(s):** TWO-82 only needs direct depths d=1..8 plus checks 9..48 by relaxing i+2j+2<d to ≤d. Largest necessary direct layer 101309 states.
**Artifacts:** integer.md Short certificate, seven.cpp, seven.txt, quickcert.py, quickcert.txt, exact.py, period_start.py, period_start.txt
**Priority:** high

**TWO-93 | Single baseline fails for arbitrary properties**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Weight 1 vs 4 on seven sites, uniform unit costs. Proposed max over baselines of minimum label-capped packing has value 3, below exact slope 67/20. The label extension is superseded by TWO-70 here. No control_outcome returned.
**Artifacts:** dual.md Property obstruction, ../THREE/switch.md, sharp.md, REPORT.md An exact price, outbox.jsonl lines 25 and 28, HANDOFF_MAP.md
**Priority:** high

**TWO-88 | Executable observer**
**Status:** Unconditional
**Summary & key equation(s):** TWO-82 policy uses small signed minimax through d=8 and thresholds thereafter. With b=1 replies 010000 recover weight one while two rows survive. SAMcalc infer agrees.
**Artifacts:** observe.py, observe.txt, seven_price.py, exact.py, integer.md, REPORT.md Try a worst case
**Priority:** high

**TWO-89 | Policy comparisons**
**Status:** Unconditional
**Summary & key equation(s):** 4662 source/error schedules across ten budgets. All 42 rows with every error placement up to b through b=2 and five selected schedules at each larger tested budget. Returned labels agree with truth and SAMcalc infer. No control_outcome returned.
**Artifacts:** observer_check.py, observer_check.txt, observe.py, seven_price.py, exact.py, REPORT.md Try a worst case
**Priority:** high

**TWO-3 | Exhaustive split census**
**Status:** Unconditional
**Summary & key equation(s):** SAM W8 all 23 source and mask orbits, every rotated mask a view, b=0,1. Exactly 14 source/unordered mask pairs combine proper labels to full orientation, all b=0, all using 125. No control_outcome returned for local fault variation.
**Artifacts:** tile.py, tile.txt, joint.py, joint.txt, REPORT.md Exhaustive W8 comparison, samcalc_v3_3.py
**Priority:** high

**TWO-7 | Adaptive measurements**
**Status:** Unconditional
**Summary & key equation(s):** SAM orbit 7 unit-cost binary readings. Minimax adaptive costs for face, diagonal, full at b=0,1,2,3 are 4b+5,4b+5,4b+6 respectively. All returned policies verified.
**Artifacts:** costs.py, costs.txt, deeper.py, deeper.txt, tile.py, joint.py, samcalc_v3_3.py
**Priority:** high

**TWO-9 | Symmetry reduction**
**Status:** Unconditional
**Summary & key equation(s):** Finite deterministic W8 orbit 7, unit-cost individual site queries, b substitutions. Signed axis permutations preserve target equality for each of the three targets so adaptive depth is constant on life-vector orbits.
**Artifacts:** REPORT.md Independent symmetry check, export.py, cube.in, quotient.cpp, quotient.txt, joint.py, tile.py
**Priority:** high

**TWO-18 | Native information gap**
**Status:** Unconditional
**Summary & key equation(s):** TWO-17 d=4, 48 equiprobable cells of 64, divergence ln(4/3) nats relative to product. COMPLETED, no control_outcome returned.
**Artifacts:** gap.py, hyper.py, TWO_GAP.json, TWO_GAP.submitted.json, TWO_GAP.return.json (TWO_GAP), REPORT.md When no common answer
**Priority:** high

**TWO-20 | Subgroup calculation**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite group action on one transitive source orbit with invariant confusion edges. H generated by elements moving the seed to confusable states gives [G:H] classes, intersections give joint labels.
**Artifacts:** REPORT.md How far, subgroups.py, hyper.py, dim3.txt, dim4.txt
**Priority:** high

**TWO-21 | Full cube census**
**Status:** Unconditional
**Summary & key equation(s):** Full signed permutations, uniform single source orbit, arbitrary families of rotated truthful masks. Dimension 3 has 22 orbits, 0 new joins, 10 incomparable pairs all independent. Dimension 4 has 402 orbits, 32 with new joins, 536 of 837 incomparable pairs dependent.
**Artifacts:** subgroups.py, hyper.py, dim3.txt, dim4.txt, census.py, census.txt, REPORT.md How far
**Priority:** high

**TWO-22 | Irreducible mixture**
**Status:** Unconditional
**Summary & key equation(s):** Dimension 4 source 31, full isometries. Hidden masks 3 and 384 combined give 24 classes unavailable singly among 402 masks. Local comparison, no control_outcome returned.
**Artifacts:** mixed.py, mixed.txt, hyper.py, dim4.txt, REPORT.md How far
**Priority:** high

**TWO-25 | Complement obstruction**
**Status:** Unconditional
**Summary & key equation(s):** W8 TWO-24 records with zero exchange degree and 6,12 or 36 minimal supports, b≥0. Fixed cost 2D+1, D=2b+1 by antipodal sums or orthogonality.
**Artifacts:** fixed.md Four-site supports, supports.py, supports.txt, frames.py, frames.txt, exchange.txt
**Priority:** high

**TWO-27 | Checkerboard allocation**
**Status:** Unconditional
**Summary & key equation(s):** W8 TWO-24 zero exchange degree with 16 or one minimal supports, b≥0. Costs ceil(4D/3) and D respectively, D=2b+1.
**Artifacts:** fixed.md Six and eight sites, supports.py, supports.txt, exchange.txt
**Priority:** high

**TWO-28 | Single lit property**
**Status:** Unconditional
**Summary & key equation(s):** n possible lit sites, largest target class L<n, unit binary probes and b≥0 substitutions. Adaptive cost (n−L)(b+1)+b.
**Artifacts:** singleton.md, policy.txt, atlas.py, REPORT.md Adaptive localization, outbox.jsonl
**Priority:** high

**TWO-30 | Uniform subset cover and checkerboard**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-29 with all k-subsets of m positions, 1≤k≤m, C=d+(m−k)ceil(d/k), d=b+1. W8 sources 5,95 mask 26 cost 3b+3 even b, 3b+2 odd.
**Artifacts:** disjoint.md, colors.txt, joint.py, policy.txt, atlas.py, REPORT.md Adaptive localization
**Priority:** high

**TWO-32 | Independent cover checks**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc adaptive and verify matched local cover predictions on 3030 initial cases b=0..2 and 1889 residual cases b=1,2, length-three histories. Family 0 b=2 history (3,0),(5,1),(5,1) gives cost 5, largest raw cover would give bound 6. No control_outcome returned.
**Artifacts:** regions.py, regions.jsonl, residual.py, residual.jsonl, disjoint.md, REPORT.md Adaptive localization
**Priority:** high

**TWO-33 | Fixed regional cover formula**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-29 with C_i(d) d-fold covers, D=2b+1. Fixed cost min over j and 0≤d≤b of C_j(d)+sum_{i≠j} C_i(D−d).
**Artifacts:** ratio.md One exceptional region, ratios.py, ratios.txt, regions.jsonl, regions.py
**Priority:** high

**TWO-34 | Equality criterion**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-29, r≥3 targets and b≥1, fixed equals adaptive iff each region has a universally lit site. Two-region exception in ratio.md. At b=0 equality always.
**Artifacts:** ratio.md When adaptivity helps and Sharp upper bound, ratios.py, ratios.txt, regions.jsonl, outbox.jsonl
**Priority:** high

**TWO-37 | Truthful exception bound**
**Status:** Unconditional
**Summary & key equation(s):** Finite binary unit site table determining at least two targets, at most t columns with both replies possible for multiple labels. Truthful F/A≤2^t via adaptive subtree.
**Artifacts:** address.md Upper bounds, address.py, address.txt, outbox.jsonl
**Priority:** high

**TWO-42 | Adaptive W8 atlas**
**Status:** Unconditional
**Summary & key equation(s):** W8 TWO-24 targets, unit-site minimax. 401 exact depths using proper rotation quotient across 42 labels in atlas, matching 114 completed SAMcalc policies at b=0..2. Per-record budgets in reconcile.txt.
**Artifacts:** atlas.py, atlas.in, policy.txt, all.cpp, all.txt, reconcile.py, reconcile.txt, quotient.cpp, exchange.py, closure.py, joint.py, tile.py, REPORT.md Adaptive atlas
**Priority:** high

**TWO-44 | Three-of-four staircase**
**Status:** Unconditional
**Summary & key equation(s):** W8 26/5 and 91/5, integer b≥0 unit-cost adaptive recovery. TWO-29 with m=4 k=3 gives 2b+1+ceil((b+1)/3).
**Artifacts:** disjoint.md, REPORT.md Adaptive atlas, policy.txt, atlas.py, all.txt, reconcile.txt, tile.py
**Priority:** high

**TWO-46 | One-hot panel address**
**Status:** Unconditional
**Summary & key equation(s):** TWO-45 with one lit address bit and one lamp per panel. For address lives totaling S and largest a≥c (zero padded), exact value max(S,2a+c−1).
**Artifacts:** constrained.md One-hot addresses, staged.py, staged.txt source 22, REPORT.md Redundancy, outbox.jsonl
**Priority:** high

**TWO-48 | Compressed even recursion**
**Status:** Unconditional
**Summary & key equation(s):** TWO-47 recursion reduces to remaining lives, parity and clipped sorted vote gaps. All 175 rows in even.txt match the formula with n=2..16 and b up to 20 subject to per-n stop after crossing 120000 cumulative states.
**Artifacts:** constrained.md Independent recurrence check, even.py, even.txt, REPORT.md Redundancy
**Priority:** high

**TWO-54 | Finite alphabet extension**
**Status:** Unconditional
**Summary & key equation(s):** TWO-50–51 finite address alphabets, binary lamp. Replace side test by some reply with weight outside its class ≤1 in each column.
**Artifacts:** dual.md Finite alphabets, REPORT.md Which line, outbox.jsonl
**Priority:** high

**TWO-55 | Policy translation replay**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc minimax policies on four tables including ternary replies, unequal costs and repeated labels, (d,m)=(1,2),(2,2),(2,3). All 24 compiled up/down policies passed full reachable reply replay and cost bounds.
**Artifacts:** packets.py, packets.txt up and down, scaling.md, REPORT.md An all-table law
**Priority:** high

**TWO-56 | Throwing away unused replies**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local control, no control_outcome returned. Twelve discard variants still decode. Single bit d=2 m=2 costs 8 versus 7 buffered, m=3 costs 13 versus 11. Discarding breaks the stated cost guarantee.
**Artifacts:** packets.py, packets.txt discard, REPORT.md An all-table law
**Priority:** high

**TWO-60 | Net policy replay**
**Status:** Unconditional
**Summary & key equation(s):** Five finite unit tables including three and four reply values, three starting budgets d=1..3 and m=2,3. All 30 direct translations from SAMcalc adaptive passed reachable-state replay and cost bound.
**Artifacts:** net.py, net.txt, net.md, REPORT.md The cost line
**Priority:** high

**TWO-63 | Seven-site solver and direct overlap**
**Status:** Unconditional
**Summary & key equation(s):** Weight 1 vs 4 on seven sites, unit-cost binary probes, d−1 substitutions. Sorted vote states factor into a Cartesian product at each positive count. Rolling recursion solves d=1..38. Direct SAMcalc overlap depths 5,7,11.
**Artifacts:** seven.md, seven.cpp, seven.txt, counts.py, counts.txt, seven_engine.py, seven_engine.txt, outbox.jsonl
**Priority:** high

**TWO-66 | Extended exact depth**
**Status:** Unconditional
**Summary & key equation(s):** TWO-63 game d=1..45. V(45)=151 with 6407578929 unresolved states in final layer. Net-gap upper progressed through 98/29 at d=29 to 27/8 at d=40. Improved by TWO-67 then TWO-70.
**Artifacts:** mapped.cpp, mapped.txt, seven.md, net.md, REPORT.md An exact price, outbox.jsonl
**Priority:** high

**TWO-67 | First ranked upper**
**Status:** Unconditional
**Summary & key equation(s):** TWO-63 game ranks 2,3 to negative thresholds ceil(2d/11),ceil(4d/11) then rank 4 to zero and triple cover. Depth ≤37d/11+9. Sharpened in TWO-70.
**Artifacts:** rank.md, rank.py, rank.txt, disjoint.md, outbox.jsonl
**Priority:** high

**TWO-69 | Sharpened rank check**
**Status:** Unconditional
**Summary & key equation(s):** TWO-63 d=10,20,30,40. Thresholds ceil(7d/40) and ceil(15d/40) with terminal cover give guarantees 34,68,102,135. Final cover may overcount early termination.
**Artifacts:** sharpen.py, sharpen.txt, rank.py, rank.md, outbox.jsonl
**Priority:** high

**TWO-75 | All fixed prices in the family**
**Status:** Unconditional
**Summary & key equation(s):** TWO-71 with D=2d−1, fixed optimum D+(m+1)ceil(D/m) by all m-subsets.
**Artifacts:** joint_limit.md Fixed optimum, disjoint.md, family_check.py, family_check.txt
**Priority:** high

**TWO-77 | Fixed rank inequality**
**Status:** Unconditional
**Summary & key equation(s):** TWO-71 for 2≤j≤k, V≥2d−1+m ceil(d/m), and asking rank j costs at most 2d−1+ceil(d/(j−1))+m ceil(d/(k−j+1)).
**Artifacts:** joint_limit.md A simple rank rule, rank.md, outbox.jsonl
**Priority:** high

**TWO-80 | Bounded-offset limits**
**Status:** Unconditional
**Summary & key equation(s):** TWO-71 fixed integers g≥1,s≥0 and d=gm−s. V/m→3g+1 for s<g and →3+1/(s+1) for g=1. More generally lower 3g+δ whenever 0<δ≤1 and sum floor(g/(2(g−r)+δ))≥s+1 over r=1..g.
**Artifacts:** joint_limit.md Bounded offsets, REPORT.md The order, outbox.jsonl
**Priority:** high

**TWO-1 | Clock staircase**
**Status:** Unconditional
**Summary & key equation(s):** SAM deterministic rotations, all shifted contiguous views, b substitutions. Classes equal gcd of period and shifts with minimum window distance ≤2b. Primitive binary necklaces lengths 4–12 scanned at b=1, maximum distinct counts at length 12 is four.
**Artifacts:** scan.py, scan.txt, REPORT.md Starting point, source.txt, samcalc_v3_3.py
**Priority:** medium

**TWO-4 | Information comparison**
**Status:** Unconditional
**Summary & key equation(s):** Uniform orbit 7, b=0, masks 63 and 125 give mutual information zero. Repeated 63 comparison gives log 6. Both COMPLETED, no control_outcome returned.
**Artifacts:** joint.py, joint.txt, tile.py, TWO_AB.json, TWO_AB.submitted.json, TWO_AB.return.json (TWO_AB), TWO_AA.json, TWO_AA.submitted.json, TWO_AA.return.json (TWO_AA), REPORT.md Exhaustive W8 comparison
**Priority:** medium

**TWO-6 | Remove one occurrence**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local control, no control_outcome returned. For orbit 7 at b=0..8 deleting one occurrence of one fixed site wherever present in the rotated augmented views reduces classes 6,4,24 to 1,1,4 respectively.
**Artifacts:** repeat.py, repeat.txt, tile.py, REPORT.md Protecting the split
**Priority:** medium

**TWO-15 | Drop rotational closure**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. On uniform orbit 7, single sites 0 and 1 give counts 10,5,5,4, dependent and incomparable locally.
**Artifacts:** parity.py, parity.txt, REPORT.md A third answer
**Priority:** medium

**TWO-36 | Fixed versus adaptive sample**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc fixed and verify match TWO-33 in all 3030 TWO-32 initial cases. Equality in 1010,417,417 cases at b=0,1,2 respectively. No control_outcome returned.
**Artifacts:** ratios.py, ratios.txt, regions.py, regions.jsonl, REPORT.md A switch
**Priority:** medium

**TWO-41 | Address checks and limits**
**Status:** Open / Diagnostic
**Summary & key equation(s):** All (b+1)-subsets in address.py grid b=0..2, t=0..3 subject to size bounds. 42 fixed and 36 adaptive minima agree with TWO-40, six adaptive calls reached SearchLimit. No control_outcome returned.
**Artifacts:** address.py, address.txt, REPORT.md A switch
**Priority:** medium

**TWO-49 | Irregular address comparison**
**Status:** Open / Diagnostic
**Summary & key equation(s):** 21 nonempty three-bit address orbit representatives × 2 panel choices × b=0,1,2. Local SAMcalc adaptive and verify agree with staged recursion on 102 completions, 24 state limits at 30000. No control_outcome returned.
**Artifacts:** staged.py, staged.txt, hyper.py, regions.py, constrained.md, REPORT.md Redundancy
**Priority:** medium

**TWO-68 | Equal thresholds comparison**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local comparison with no control_outcome returned. At d=11,22,33,44 equal thresholds 3d/11 gave upper costs 39,78,117,156 versus 38,75,112,149 for TWO-67.
**Artifacts:** rank.py, rank.txt, rank.md
**Priority:** medium

**TWO-74 | Finite rank controls**
**Status:** Open / Diagnostic
**Summary & key equation(s):** k=3..6 d=1..6 ranked policy checks. At d≤2 eight SAMcalc fixed completions, six adaptive completions and two 40000-state adaptive limits. k=4 d=2 rank price 8 vs optimum 7. No control_outcome returned.
**Artifacts:** family_check.py, family_check.txt, family.py, REPORT.md An exact price
**Priority:** medium

**TWO-81 | Offset gap**
**Status:** Open / Diagnostic
**Summary & key equation(s):** TWO-80 limsup ≤3g+min(1,g/(1+floor(s/g))). Exact value unresolved where the bounds differ. Earlier speculative denominator g−r+δ replaced by rigorous 2(g−r)+δ in TWO-80.
**Artifacts:** joint_limit.md Bounded offsets, outbox.jsonl
**Priority:** medium

**TWO-83 | Ceiling control**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local comparison, no control_outcome returned. Replacing the middle floor with a ceiling overpredicts by one at d=2,7,12,29,34,39,42 among 1..45. Floor version matches all 45.
**Artifacts:** period_start.py, period_start.txt, exact.py, exact.txt, mapped.txt, integer.md
**Priority:** medium

**TWO-87 | Large budget example**
**Status:** Unconditional
**Summary & key equation(s):** Calculated TWO-82 at d=10^12. V=3350000000000, thresholds 175000000000 and 375000000000. Formula evaluation only.
**Artifacts:** seven_price.py, seven_price.txt, exact.py, integer.md
**Priority:** medium

**TWO-92 | Further questions**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Whether arbitrary recoverable finite sensor properties always have eventually periodic bounded price offsets, and which other group actions permit single-mask compression, remain open here. TWO-53 and TWO-13 are the respective starting points.
**Artifacts:** REPORT.md Evidence and open questions, scaling.md, net.md, integer.md, closure.py, closure.txt, mixed.txt, joint_limit.md
**Priority:** medium

**TWO-94 | Native display truncation and recovery**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Duck 2.3.5 in this session cut the three GEN5_RELATIVE_ENTROPY displays at 12000 characters even with --full. Parsing the display failed at character 12000. The runner return files were copied directly and parsed successfully, all COMPLETED with matching keys. No control_outcome returned. This corrects the initial storage route for TWO-4, TWO-18 and TWO-91.
**Artifacts:** TWO_AB.display.txt, TWO_AA.display.txt, TWO_GAP.display.txt, TWO_AB.return.json (TWO_AB), TWO_AA.return.json (TWO_AA), TWO_GAP.return.json (TWO_GAP), GUIDE.md, METHOD_NOTES.md, outbox.jsonl line 65, HANDOFF_MAP.md
**Priority:** medium

**TWO-8 | Enumeration limits**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Default adaptive limit 100000 exhausted for diagonal and full b=2 and all b=3. Raised to 900000 in deeper.py, resolving those cases but exhausted for all b=4. No control_outcome returned.
**Artifacts:** costs.py, costs.txt, deeper.py, deeper.txt, tile.py, joint.py
**Priority:** low

**TWO-11 | State cap**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Same targets at b=10 exceeded 12000000 memo entries each. Local computation, no control_outcome returned. General adaptive formula open.
**Artifacts:** quotient.cpp, quotient.txt, cube.in, REPORT.md Independent symmetry check
**Priority:** low

**TWO-19 | Small sample missed dependence**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Initial full-isometry scan in dimensions 3,4 sources 1,3,7,15,23 and specified hidden pairs missed incomparable dependent records. Replaced by TWO-21. No control_outcome returned.
**Artifacts:** hyper.py, hyper.txt, REPORT.md How far
**Priority:** low

**TWO-43 | Adaptive atlas limits**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local searches, no control_outcome returned. 12 default limits at 100000 memo states, 35 C++ caps at 4000000 entries on b=0..12 path. Caps do not determine later depths.
**Artifacts:** atlas.py, atlas.in, policy.txt, all.cpp, all.txt, reconcile.py, reconcile.txt, REPORT.md Adaptive atlas
**Priority:** low

**TWO-62 | Routed search limits**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local limits, no control_outcome returned. 38 unrestricted cases at 40000 states and 15 proper-rotation cases at 6500000 entries unfinished by those searches.
**Artifacts:** routed.py, routed.in, routed_engine.txt, routed.cpp, routed.txt, routecheck.py, routecheck.txt, REPORT.md The cost line
**Priority:** low

**TWO-64 | Seven-site direct limits**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAMcalc 200000-state limit reached at d=4,5. No control_outcome returned. Both depths resolved independently in TWO-63.
**Artifacts:** seven_engine.py, seven_engine.txt, seven.md, seven.txt
**Priority:** low

**TWO-65 | Empty strata mapping fault**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Initial local file-backed implementation attempted zero-length mmap at d=1. Corrected by skipping allocation on zero size. No control_outcome returned.
**Artifacts:** mapped_issue.txt, mapped.cpp, mapped.txt, seven.md
**Priority:** low

**TWO-73 | Empty rational suffix**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Initial exact threshold equality assertion failed on empty suffix due to integer-zero division introducing float. Fixed with Fraction(0) summation start. No control_outcome returned.
**Artifacts:** family_issue.txt, family.py, family.txt
**Priority:** low

**TWO-91 | Instrument diagnostics**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Root menu wrapper path failure resolved with installed menu implementation. No scipy installation needed for the exact external LP. Native entropy calls completed without control_outcome. No scientific inference from launcher diagnostics.
**Artifacts:** CAPABILITIES.md, UPDATE_INDEX.md, UPGRADE_INDEX.md, METHOD_NOTES.md, READING_NOTES.md, source.txt, samcalc_v3_3.py, GUIDE.md, slopes.py, TWO_AB.return.json (TWO_AB), TWO_AA.return.json (TWO_AA), TWO_GAP.return.json (TWO_GAP)
**Priority:** low


## THREE

**THREE-52 | Exact every-budget seven-site price**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-51 with n=7,k=4. V=T* for all d≥1 and V(d+40)=V(d)+134. Fixed base or phase endpoint tests cover ten early basic-test misses, then levels shift by (7,15,18) from d=15..54.  
**Artifacts:** guard_proof.md, guards.py, guards.txt, staircase.md, staircase.py, staircase.txt, family.md, product.md, outbox.jsonl line 40, certified.py, certified.txt, price.txt line 3, deeper.cpp, deeper.txt line 5, REPORT.md §How to play the opening example. Companion route TWO-82–90 in ../TWO/REPORT.md, ../TWO/integer.md, ../TWO/observe.py and ../TWO/worst.txt.  
**Priority:** highest

**THREE-51 | Scalar price and eventual periodicity**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-47 with c>1 and d≥1. For signed h_i=floor((i(T−2d+1)−1−d+S_{i−1})/(Mi−1)) at i<w, h_w=floor((T−2d)/M), S_i cumulative from zero, let T* be least T with S_w≥d. V=T* if both trials T*−1,T* have nonnegative nondecreasing levels, the latter has h_{w−1}<h_w and either M≥w or T*≥3d+M−1. These hold eventually, with periodic V−(2+c)d.  
**Artifacts:** staircase.md, staircase.py, staircase.txt, family.md, product.md, extended.py, demo.py, five.txt, five.cpp, deeper.txt, deeper.cpp, outbox.jsonl lines 34–40.  
**Priority:** highest

**THREE-47 | Product formula and expanded domain**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-44 game with w=k−1≥2, M=n−k≥2, c=M/[w product over i=2..w of (1−1/(Mi))]≥1. Then V(d)=(2+c)d+O_n(1), including shorter tables passing this test.  
**Artifacts:** product.md, family.md, extended.py, extended.txt, demo.py, outbox.jsonl line 32.  
**Priority:** highest

**THREE-44 | Matching many switches with ranks**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM observation, all weight-one versus weight-k binary rows, n≥2k−1, k≥3, unit repeatable probes, d−1 substitutions. For increasing levels summing to one, c=(n−k)G_i+(1−sum through i of G)/i independent of i, V(d)=(2+c)d+O_n(1). Seven at k=4 gives 67/20, resolving THREE-39.  
**Artifacts:** family.md, thresholds.py, demo.py, demo.txt, extended.py, extended.txt, outbox.jsonl lines 25–30.  
**Priority:** highest

**THREE-50 | One versus three**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-44 for k=3, n≥5, M=n−3, d≥1. V(d)=min over integers h≥0 of max(3d+(M−1)h,2d+M(d−h)). Policy checked n=5..12,d=1..13 and SAMcalc optimum n=5..7,d=1..3.  
**Artifacts:** triples.md, triples.py, triples.txt, five.md, five_exact.md, switch.md, demo.py, samcalc_v3_3.py, outbox.jsonl line 33.  
**Priority:** highest

**THREE-30 | Largest entire common alphabet**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM THREE-26 regular exclusions, m≥3,g≥2. Maximum including nonsingletons m^g+1 when g≥3, m²+2 at g=2. Equality precisely matched boxes.  
**Artifacts:** total.md, maximal.md, transversal.md, estimate.py, packcheck.py, packcheck.txt, outbox.jsonl, REPORT.md §Can a different pattern win by pooling records?  
**Priority:** highest

**THREE-21 | Free identification**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM m,g≥2, all weight-g rows in m groups of g, unit probes, f≥0 substitutions. Pure vs mixed has identical optimal cost to full-group identity or mixed, both adaptively (THREE-16,17,20) and fixed mg(f+1)−g.  
**Artifacts:** binary.md, sweep.md, wide.md, boolean.py, boolean.txt, outbox.jsonl, REPORT.md §Knowing which group is full comes free.  
**Priority:** highest

**THREE-22 | Sharp square-root order**  
**Status:** Unconditional  
**Summary & key equation(s):** Combinatorics of observation. Complete binary weight-k slice, nonconstant binary property invariant under a site-transitive group, unit site costs, f≥0 substitutions. Adaptive A²≥n(f+1)/2. Fixed/adaptive ratio O(sqrt(n)) for fixed f, attained in order along n=g².  
**Artifacts:** symmetry_bound.md, binary.md, sweep.md, REPORT.md §How large can the saving be?, outbox.jsonl.  
**Priority:** highest

**THREE-20 | All group counts**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM THREE-16 assumptions extended to m>g≥2. With A=g(f+1)+f, B(f)=max(A+m−1+(m−g)min(f,g−2), A+g(m−g) if f≥g−1, mg+B(f−g) if f≥g).  
**Artifacts:** wide.md, wide.py, wide.txt, sweep.md, REPORT.md §Knowing which group is full comes free, outbox.jsonl.  
**Priority:** highest

**THREE-35 | Switching beats a constant baseline**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM seven binary unit sites, all weight-one vs weight-four rows, d−1 substitutions. Maximum over baselines of minimum terminal-label capped packing equals 3; zeros then pair gives ≥31d/10−8/7.  
**Artifacts:** switch.md opening, outbox.jsonl, REPORT.md §Why a changing answer pattern matters.  
**Priority:** highest

**THREE-06 | Arbitrary total weight**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM indexed binary cycles 2n≥4, fixed weight and runs, alternating views. After swaps and complements with 1≤a≤b≤n−a, interior incidence 0<t<2a connects. Reduce 2a to zero by complementing B. At zero incidence g=n−a−b≥1, classes n binom(a−1,g−1) binom(b−1,g−1)/g+[g≥2]. Constant sides give one class per fixed weight pair. Fault rule THREE-04 extends.  
**Artifacts:** arbitrary.md, slide.md, extreme.md, unbalanced.py, unbalanced.txt, REPORT.md §Unequal weights and an exact census, outbox.jsonl line 4.  
**Priority:** highest

**THREE-02 | Full recovery from either half**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM observation. For THREE-01 with n=2k+r, k≥1 even-site ones, r≥1, either half individually identifies the same I=(n/r) binom(k−1,r−1)² singleton records. Jointly shared classes number I+[r≥2]. Complement gives the opposite extreme.  
**Artifacts:** extreme.md, rings.py, rings.txt, larger.txt, outbox.jsonl line 2.  
**Priority:** highest

**THREE-03 | Block slide connectivity**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM, indexed balanced 2n-bit rings n≥2, alternating views and known circular runs r. Every interior weight |n−2k|<r<n forms exactly one common class at zero faults.  
**Artifacts:** slide.md, extreme.md, REPORT.md §A slide connects the interior, audit.py, audit.txt, rings.py, outbox.jsonl line 3.  
**Priority:** highest

**THREE-04 | One substitution collapses the common record**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM, THREE-03 setup with f≥1 substitutions per view, 1≤r≤n. One class except two if r=n>2f.  
**Artifacts:** REPORT.md §One substitution, slide.md, audit.py, audit.txt, rings.py, outbox.jsonl line 3.  
**Priority:** highest

**THREE-10 | Price of fault protection**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM disjoint endpoint n=a+b+g, a,b≥g≥1, one view of size n with a ones, fixed unit readings f≥1 substitutions, recover zero-fault shared label. Minimum n(f+1)−1 except g≥2,n=3g gives nf+2g and g=1,1<a<n−1 gives h ceil((n/h)(2f+1)/2), h=gcd(n,a).  
**Artifacts:** repeat.md, arbitrary.md, swaps.py, swaps.txt, fixed.py, fixed.txt, REPORT.md §Restoring the shared labels.  
**Priority:** highest

**THREE-14 | Three-box adaptive theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM binary individual sites, g ones among three boxes of g sites, g≥3, full box identity or mixed, unit adaptive cost with f≥0 substitutions. Optimum g(f+1)+f+2.  
**Artifacts:** adaptive.md, sweep.md, sweep.py, sweep.txt, symmetric.py, symmetric.txt, REPORT.md §A new question from the exception, outbox.jsonl line 5.  
**Priority:** highest

**THREE-16 | Adaptive sweep across boxes**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM, g≥2 ones over m boxes each of g binary sites, 3≤m≤g+1. Full box identity or mixed costs g(f+1)+f+m−1+max(0,m−g) min(f,g−2) adaptively, f≥0 substitutions, unit costs.  
**Artifacts:** sweep.md, sweep.py, sweep.txt, REPORT.md §A new question from the exception, outbox.jsonl line 6.  
**Priority:** highest

**THREE-24 | Boxes realized by disjoint circular views**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM m≥3,g≥2, n=mg sites per observer, each marks g positions, offsets 0..m−2 forbidden between views. Exactly m singleton records plus one pool. One substitution collapses all. Enumeration g=2,m=3..13; g=3,m=3..8; g=4,m=3..5; g=5,m=3.  
**Artifacts:** shadow.md, shadow.py, shadow.txt, outbox.jsonl, REPORT.md §Same number of marks.  
**Priority:** highest

**THREE-26 | Maximum separately identifiable records**  
**Status:** Unconditional  
**Summary & key equation(s):** Combinatorics of observation. Regular bipartite forbidden graph degree m−1, n=mg sites per side, m≥3,g≥1, all compatible g-subsets on each side. At most m^g singleton records, equality exactly g copies of complete bipartite graphs of size m per side minus a matching. Derived maximal independent set bound (N/k)^k for size k on N vertices.  
**Artifacts:** maximal.md, offsets.py, offsets.txt, transversal.py, transversal.txt, outbox.jsonl, REPORT.md §Same number of marks.  
**Priority:** highest

**THREE-31 | Singleton loss**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-30 with m≥4 outside matched boxes. I≤(m−1)m^(g−1) by encoding against one fixed singleton and counting forbidden choices.  
**Artifacts:** total.md §THREE-31, maximal.md.  
**Priority:** highest

**THREE-32 | Amplification**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-30. Each pooled component has at least C(t,g) views per side, where t starts at g+1 and grows by the convex averaging recurrence in total.md. Terminal t(t−1)≥(m−1)g(g−1). Preliminary count-only and intersection estimates lacked the singleton loss term.  
**Artifacts:** total.md §THREE-32, estimate.py, estimate.txt.  
**Priority:** highest

**THREE-36 | Singleton prefix improvement and correction**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-35. Singleton then pair forces ≥23d/7−4/3. First handoff used a+b instead of b for stopping; count only outside probes.  
**Artifacts:** switch.md §THREE-36, outbox.jsonl, verifyseven.py, verifyseven.txt.  
**Priority:** highest

**THREE-01 | Alternating views**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM finite observation. Indexed binary circles of length 2n with n ones and fixed circular run count r, even and odd views, zero faults. All 2≤n≤10 enumerated. At n=8,r=2 there are 35 common classes on 392 rows.  
**Artifacts:** rings.py, rings.txt, larger.txt, samcalc_v3_3.py, version.txt, READING_NOTES.md, REPORT.md §What two observers, outbox.jsonl line 1.  
**Priority:** high

**THREE-05 | Complete balanced enumeration**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM local control, no control_outcome returned. All 54 cases n=2..10, r=1..n match predicted zero-fault classes and singletons by weight and one-fault class totals.  
**Artifacts:** audit.py, audit.txt, rings.py, samcalc_v3_3.py, version.txt, REPORT.md §Evidence.  
**Priority:** high

**THREE-07 | Unequal weight checks**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM local enumeration, no control_outcome returned. Normalized scan lists every nontrivial partition for n=2..9. All binary rings in that range matched THREE-06 counts at zero and one fault.  
**Artifacts:** general.py, general.txt, unbalanced.py, unbalanced.txt, rings.py, arbitrary.md.  
**Priority:** high

**THREE-08 | Shared entropy beyond the count**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM uniform indexed balanced length 16, two one-runs. Gain (128 ln 64−96 ln 48)/392 in [0.409953412303,0.409953412304] nats.  
**Artifacts:** entropy.py, rings.py, sizes.txt, admission.txt, FULL.json, FULL.submitted.json, THREE_RING_FULL FULL.return.json, COUNT.json, COUNT.submitted.json, THREE_RING_COUNT COUNT.return.json, read_entropy.py, entropy.txt, REPORT.md §How much is hidden in the gaps?  
**Priority:** high

**THREE-12 | Schedule replay**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM local, no control_outcome returned. THREE-10 schedules verify through n=12 for f=1,2. Built-in fixed optimum matches for f=1 through n=8.  
**Artifacts:** fixed.py, fixed.txt, repeat.md, samcalc_v3_3.py.  
**Priority:** high

**THREE-13 | Adaptive exploration**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM THREE-10 target, f=0,1 and 3≤n≤10, adaptive exact values on successful rows. Twelve one-fault cases at n=9,10 exhaust default state budget, no control_outcome returned.  
**Artifacts:** adapt.py, adapt.txt, fixed.py, REPORT.md §Restoring the shared labels.  
**Priority:** high

**THREE-15 | Six-site sweep**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-14 with g=2. The representative estimate leaves a gap; two-round sweep gives optimum 3f+4 for all f≥0.  
**Artifacts:** adaptive.md §THREE-15, branches.py, branches.txt, symmetric.py, sweep.py, sweep.txt, outbox.jsonl line 5.  
**Priority:** high

**THREE-17 | Two boxes**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-16 for m=2. Optimum g(f+1)+f via one group alone.  
**Artifacts:** sweep.md §THREE-17, sweep.py, sweep.txt, outbox.jsonl line 6.  
**Priority:** high

**THREE-18 | Policy replay**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM local infer checks for all feasible replies in 29 settings (m,g)=(2,2),(2,3),(3,2),(3,3),(3,4),(4,3),(4,4),(5,4), f=0..3 for g≤3 and 0..2 otherwise. Maximum depths attained, every leaf correct. No control_outcome returned.  
**Artifacts:** sweep.py, sweep.txt, samcalc_v3_3.py, sweep.md.  
**Priority:** high

**THREE-19 | Independent symmetry minimax**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM additional Python minimax for THREE-14–15. Three groups g=2..12,10,6,4 respectively for f=0,1,2,3, exact matches. Sort signed votes within and across groups, cancel opposite answers, clip forced signs, compute cheapest mixed competitor by selecting best 1..g−1 inside and remainder outside. Six-site zero branch traces f=1..4 inspired the sweep.  
**Artifacts:** symmetric.py, symmetric.txt, branches.py, branches.txt, adaptive.md, REPORT.md §A new question from the exception.  
**Priority:** high

**THREE-23 | Wide sweep and binary checks**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM local, no control_outcome returned. All feasible leaves matched at g=2,m=4..7,f=0..5 and g=3,m=5..8,f=0..3. Built-in binary optima agree for (m,g)=(2,2),(2,3),(3,2),(3,3),(4,2),(5,2), f=0,1.  
**Artifacts:** wide.py, wide.txt, boolean.py, boolean.txt, samcalc_v3_3.py, binary.md, wide.md.  
**Priority:** high

**THREE-25 | Offset census**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM THREE-24 with arbitrary forbidden offset sets of size m−1 modulo affine relabeling, 225 representatives, g=2,m=3..8 and g=3,m=3..5. All group size histograms retained. At m=4,g=3 there are examples with 0,4,16,64 singletons.  
**Artifacts:** offsets.py, offsets.txt, REPORT.md §Same number of marks.  
**Priority:** high

**THREE-27 | Complete labels at equality**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-26 equality case. Additional nonsingleton classes 0,2,1 for g=1,2,≥3 respectively. Total records [x^g y^g]((1+x)^m+(1+y)^m−1+mxy)^g.  
**Artifacts:** transversal.md, maximal.md, transversal.py, transversal.txt.  
**Priority:** high

**THREE-28 | Full radix convolution**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM THREE-27. Encode bidegrees at radix mg+1; exact convolve counts ten parameter pairs, cross-checked by common_record for the seven pairs with mg≤16. At (12,10) 2487265297803836943704136 records, 61917364224 singleton.  
**Artifacts:** transversal.py, transversal.txt, offsets.py, transversal.md, REPORT.md §Same number of marks.  
**Priority:** high

**THREE-33 | Packing inequality closure**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-30 m≥4. Analytic bounds outside 4≤m≤19,3≤g≤21. Exact integer/rational bounds inside, 304 pairs. Only (4,3) requires the 11-view strengthening.  
**Artifacts:** total.md §THREE-33, estimate.py, packcheck.py, packcheck.txt.  
**Priority:** high

**THREE-34 | Degree-two components**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-30 m=3,g≥3. Every regular forbidden graph has all nonsingletons in one component by connecting successive pairs on alternating cycles.  
**Artifacts:** total.md §THREE-34, transversal.md.  
**Priority:** high

**THREE-37 | Sorted seven-site minimax**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-35 finite exact depths d=1..26; two implementations agree 1..10. SAMcalc adaptive and verify agree 1..3. Depth 88 at d=26.  
**Artifacts:** switch.md §THREE-37, seven.py, seven.txt, deeper.cpp, deeper.txt, verifyseven.py, verifyseven.txt, samcalc_v3_3.py, outbox.jsonl.  
**Priority:** high

**THREE-40 | Switching family**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM observation, all weight-one versus weight-k binary rows on n=2k−1, k≥3, unit repeatable site probes, d−1 substitutions, integer d≥1. A singleton then pair forces leading lower coefficient 3+(k−2)/(k²−3k+3) versus single-pattern packing 3.  
**Artifacts:** five.md §THREE-40, switch.md, outbox.jsonl line 19.  
**Priority:** high

**THREE-41 | Rank policy for five**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-40 at k=3. Asking second then third rank with final quotas gives V(d)=10d/3+O(1). Each opposite pair consumes a substitution.  
**Artifacts:** five.md §THREE-41, rank.py, rank.txt, outbox.jsonl lines 20–22.  
**Priority:** high

**THREE-42 | Exact cost on five sites**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-40 at k=3. V(d)=ceil(10d/3) for every d. The initial singleton follows the first query and the final one-life branch saves a question. Independent minimax and policy bounds agree for d=1..44.  
**Artifacts:** five.md, five_exact.md, switch.md, rank_exact.py, rank_exact.txt, five.cpp, five.txt, outbox.jsonl lines 20–24.  
**Priority:** high

**THREE-46 | Choose orientation during play**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-45 with n=6. V(d)=13d/5+O(1) by changing orientation at extreme magnitude ceil(2d/5) and a three-light initial adversary. Explicit strategy checked through d=31. At d=25 local cost 66 versus optimum 65, no control_outcome returned.  
**Artifacts:** fork.md, fork.py, fork.txt, family.md, mirror6.cpp, mirror6.txt, demo.py, demo.txt, outbox.jsonl line 31.  
**Priority:** high

**THREE-48 | Persistent switching advantage**  
**Status:** Unconditional  
**Summary & key equation(s):** Under THREE-47 with M≥w the maximum over baselines of the smaller label-capped packing price is 2+M/w. The excess c−M/w strictly decreases to (H_w−1)/w at fixed k, where H_w is the harmonic sum.  
**Artifacts:** product.md §THREE-48, five.md, switch.md, outbox.jsonl line 32.  
**Priority:** high

**THREE-49 | One versus two**  
**Status:** Unconditional  
**Summary & key equation(s):** All weight-one and weight-two binary rows, n≥3, unit repeatable site probes, d−1 substitutions, d≥1. Querying the second signed vote gives V(d)=nd. SAMcalc branch replay n=3..8, d=1..3.  
**Artifacts:** adjacent.md, family.md, adjacent.py, adjacent.txt, demo.py, samcalc_v3_3.py.  
**Priority:** high

**THREE-54 | Scalar calculator prototype**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Python exact arithmetic implementing THREE-49–51. On n=1000,k=17,d=10^12 the certified price is 63586494518238. Null at (7,4,5) from insufficient separation, extended in THREE-55. No control_outcome returned for local cases.  
**Artifacts:** price.py, price.txt, staircase.py, extended.py, demo.py, staircase.md, adjacent.md, triples.md.  
**Priority:** high

**THREE-56 | Stage deadlines repair the integer argument**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** THREE-51. Local derivation only, no control_outcome returned. An early B-exit argument used S_w<d as though replacing later levels by H preserved that inequality. When the current level is smaller, the deadline excludes the exit instead. Separate equal-level deadlines decrease by one, requiring simultaneous activation.  
**Artifacts:** outbox.jsonl lines 34–40, staircase.md §Lower certificate, guards.txt.  
**Priority:** high

**THREE-09 | Omitted probability**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM THREE-08 count distribution with 264/392 removed. THREE_RING_BAD control_outcome FAILED_AS_DECLARED, probabilities must sum to one.  
**Artifacts:** entropy.py, rings.py, sizes.txt, admission.txt, BAD.json, BAD.submitted.json, THREE_RING_BAD BAD.return.json.  
**Priority:** medium

**THREE-11 | Distances of missing swaps**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM THREE-10, 3≤n≤18. For g≥2 only n=3g has missing swap distances, precisely multiples of three. For g=1 see raw exceptions.  
**Artifacts:** swaps.py, swaps.txt, repeat.md.  
**Priority:** medium

**THREE-29 | False agreement under radix truncation**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local SAM convolve, no control_outcome returned. Using radix g+1 aliases bidegrees. Agreement at (3,2),(3,3),(3,5) coexists with seven errors, including 97 vs 88 at (4,2).  
**Artifacts:** transversal.py, transversal.txt columns 3 and 5, transversal.md.  
**Priority:** medium

**THREE-38 | Misweighted first check**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** THREE-36 local check, no control_outcome returned. Cap B implementation used 1/2 instead of 1 on each singleton, yielding mass 2. Corrected check yields 3 and matches all stated loss vectors.  
**Artifacts:** verifyseven_first.py, verifyseven_first.txt, verifyseven.py, verifyseven.txt, switch.md.  
**Priority:** medium

**THREE-43 | Excess terminal charge**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** THREE-41, no control_outcome returned. Local original quota charge ceil(3D/2)+D−1 at D remaining lives yields one excess at multiples of three through d=60. Paths at d=3,6,9 and optimal branches isolate the D=1 positive leader case corrected in THREE-42.  
**Artifacts:** rank.py, rank.txt, rankpath.py, rankpath.txt, seven.py, fivetree.py, fivetree.txt, rank_exact.py, rank_exact.txt, five_exact.md.  
**Priority:** medium

**THREE-45 | Short symmetric tables**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Same game as THREE-44 except k=n−1. Local sorted minimax at n=5 through d=35 ends at 93, at n=6 through d=26 ends at 68. The tentative n=5 slope 8/3 remains open here. Tentative n=6 slope 18/7 is superseded by THREE-46. No control_outcome returned.  
**Artifacts:** mirror.cpp, mirror.txt, mirror6.cpp, mirror6.txt, seven.py, sixpath.py, sixpath.txt, fork.md.  
**Priority:** medium

**THREE-53 | Rounded policy versus literal source tables**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc replay for d=1..3 in THREE-44,46,47 at (n,k)=(5,3),(6,3),(7,3),(7,4),(8,4),(9,5),(6,5),(6,4),(8,5),(10,6),(12,7). Rounded policy at (6,3,3) costs 13 against exact 12. Local comparison, no control_outcome returned.  
**Artifacts:** demo.py, demo.txt, extended.py, extended.txt, samcalc_v3_3.py, version.txt, triples.txt, triples.py.  
**Priority:** medium

**THREE-55 | Extended certificate and unresolved small cases**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-51 lower test retained, upper accepts T*=2d+M if k≥2d or ordered nonnegative levels with both affine endpoint checks in each nonempty earlier phase. Among eight listed pairs at d=1..1000, (7,4,5) now returns 17. (6,4,2) fails lower ordering/nonnegativity and (9,5,3) fails the rank bound. No control_outcome returned, local tests only.  
**Artifacts:** guard_proof.md, guards.py, guards.txt, certified.py, certified.txt, price.py, price.txt, staircase.py, staircase.txt, staircase.md, extended.py, demo.py.  
**Priority:** medium

**THREE-57 | Single-pattern conjecture and early slope estimates**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-35. The idea of deriving an upper bound by smoothing the one-pattern packing was superseded by the switched counterexample. Early d≤9 data suggested 3.5, the subsequent handoff compared 67/20 to 37/11. THREE-44 and THREE-52 settle the seven-site coefficient at 67/20. No control_outcome returned for these local estimates.  
**Artifacts:** outbox.jsonl lines 10–18 and 25–28, switch.md, seven.py, seven.txt, family.md, guard_proof.md.  
**Priority:** medium

**THREE-58 | Short-table extension boundary**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-47. An initial suggestion to skip early phases whenever n<2k−1 was too broad. The product derivation requires M≥2 and c≥1 for nonnegative real levels. The M=1 fork of THREE-46 is separate. No control_outcome returned.  
**Artifacts:** outbox.jsonl lines 29–32, product.md, family.md, fork.md, extended.py, extended.txt, certified.py, certified.txt.  
**Priority:** medium

**THREE-61 | Boundary of the cycle formula**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** THREE-10 with g=1. Local derivation, no control_outcome returned. Consecutive cyclic intervals alone miss required swaps when a=1, since every distinct pair then differs by one swap. The corrected complete-graph price is n(f+1)−1, including 7 at n=4,f=1. The complement a=n−1 has the same graph but lies outside b≥1 here.  
**Artifacts:** repeat.md §Boundary correction for g=1, swaps.py, swaps.txt, fixed.py, fixed.txt lines 3–4, REPORT.md §Restoring the shared labels.  
**Priority:** medium

**THREE-62 | Finite guard census**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-51 with d=1..1000 and pairs (5,3),(6,4),(7,4),(8,4),(9,5),(11,6),(13,7),(20,7) in that order. Basic sufficient tests missed 2,7,10,13,23,50,86,190 cases respectively. Extended tests missed 0,1,0,0,1,2,4,8. These are counts of inconclusive certificates. No control_outcome returned for the local checks.  
**Artifacts:** staircase.py, staircase.txt, guards.py, guards.txt, staircase.md, guard_proof.md, demo.py, extended.py, five.cpp, five.txt, deeper.cpp, deeper.txt.  
**Priority:** medium

**THREE-39 | Seven-site slope**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-35. Lower leading coefficient 23/7; exact limiting cost undetermined by these finite searches. Resolved by THREE-44 and THREE-52.  
**Artifacts:** switch.md, seven.py, seven.txt, deeper.cpp, deeper.txt, outbox.jsonl, family.md, guard_proof.md, REPORT.md §Why a changing answer pattern matters.  
**Priority:** low

**THREE-59 | Preliminary component packing**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-30. For a guaranteed set of t sites per pooled class with all g-subsets present, distinct sets intersect in ≤g−1. Counting incidences and applying Cauchy gives at most n(t−g+1)/(t²−n(g−1)) such classes for t²>n(g−1). The auxiliary scan m=3..30,g=2..30 left gaps against its preliminary allowance, superseded by THREE-31–34. No control_outcome returned.  
**Artifacts:** estimate.py functions size and upper, estimate.txt, total.md, packcheck.py, packcheck.txt.  
**Priority:** low

**THREE-60 | Interface and evidence custody**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Runner interface. The standalone capabilities route was unavailable here. The supplied operation menu and live native bridge supplied the route. Full displays truncated long returns, so the original JSON was retained separately. No control_outcome returned for those local interface observations. THREE_RING_BAD control_outcome FAILED_AS_DECLARED (THREE-09).  
**Artifacts:** READING_NOTES.md, GUIDE.md, CAPABILITIES.md, version.txt, samcalc_v3_3.py, admission.txt, THREE_RING_FULL FULL.return.json, THREE_RING_COUNT COUNT.return.json, THREE_RING_BAD BAD.return.json, UPDATE_INDEX.md, UPGRADE_INDEX.md.  
**Priority:** low


## FOUR

# FOUR · Run 117 results

Clock entries use the binary digit parity of the unknown starting position plus the known query offset modulo n=2^k. Each reading costs one and offsets may repeat. Unless specified otherwise the goal is full identification against at most b arbitrary answer substitutions, with b a nonnegative integer. Write d=b+1, D=2b+1 and h=n/8 for n≥8. Fixed schedules choose all offsets in advance. Adaptive schedules can use all earlier answers. General finite tables and equality tests are labeled separately. Proofs are in REPORT.md under the indicated IDs. The line numbers in outbox.jsonl refer to historical handoffs, including preliminary ideas corrected in the report. All local controls lack an engine control_outcome.

**FOUR-15 | Carry decoder**
**Status:** Unconditional
**Summary & key equation(s):** SAM binary digit parity 2^k positions k≥2, repeatable offsets, truthful. Adaptive minimum k, fixed ≤2k−2 via signed shifts. All phases k=2..11 tested.
**Artifacts:** REPORT.md FOUR-15, decode.py, decode.txt, scan.py, outbox.jsonl lines 8, 39
**Priority:** highest

**FOUR-55 | Exact adaptive sensing through five faults**
**Status:** Unconditional
**Summary & key equation(s):** SAM n=64 binary digit parity, full phase, arbitrary repeatable unit times with b=2..5 substitutions. Exact costs 13,17,21,25 via FOUR-44 lower and verified policies through 366483 states.
**Artifacts:** REPORT.md FOUR-55, ring64.txt, emit.py, twofault.cpp, many.cpp, tf13.txt, tf13.log, tf17.txt, tf17.log, tf21.txt, tf21.log, tf25.txt, tf25.log, tfcheck.py, tfcheck.txt, tfmore.txt, scan.py, quartet.py, quartet.txt, outbox.jsonl lines 33, 39
**Priority:** highest

**FOUR-48 | All fixed costs through 128**
**Status:** Unconditional
**Summary & key equation(s):** SAM folded or unfolded binary digit parity phases, arbitrary unit times with repetitions, D=2b+1. Complete excess table n=4..128 dyadic. At n=64 excess over 4D returns to one at D=13 between two zeros. n=128 attains floor exactly at D≥15.
**Artifacts:** REPORT.md FOUR-48 table and FOUR-49..53 evidence, lift64.txt, lift21.txt, descend.py, floor128.py, floor128.txt, scan.py, outbox.jsonl lines 31, 32, 39
**Priority:** highest

**FOUR-42 | Thirty-two-site optimum**
**Status:** Unconditional
**Summary & key equation(s):** SAM n=32 full binary parity phase, d=b+1. Exact 4d+1 via three-question quartet lower and verified 690-state certificate graph with single-life switch. 4096 sampled paths d=1,2,3,4,7,15,32,64.
**Artifacts:** REPORT.md FOUR-42, compact.py, compact.txt, compact.json, tighten.py, replay32.py, replay32.txt, scan.py, outbox.jsonl lines 28
**Priority:** highest

**FOUR-27 | Optimal order of redundancy**
**Status:** Unconditional
**Summary & key equation(s):** SAM 2^k digit parity k≥2 arbitrary repeatable unit offsets and b≥1 substitutions. Optimal adaptive overhead Q−k=Θ(b log₂(2+k/b)) uniformly. At most 2^e phases per prescribed set of e wrong digit readings, pair potential contracts by ≤7/8.
**Artifacts:** REPORT.md FOUR-27, allbudget.py, allbudget.txt, scan.py, outbox.jsonl lines 16
**Priority:** highest

**FOUR-23 | Constant gap to one-error bound**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-18 model k≥5. Cost ≤k+11+ceil(log₂(1+ceil((k−4)/5))) via seven periodic probes separating 30 signatures then disjoint binary searches. Optimum k+log₂k+O(1).
**Artifacts:** REPORT.md FOUR-22 to FOUR-24, colors.py, colors.txt, robust.py, robust_small.py, scan.py, outbox.jsonl lines 14
**Priority:** highest

**FOUR-26 | Fibonacci ambiguity**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-15 unprotected decoder k≥2 with first reading flipped only. Among all 2^k transcripts, mean one candidate, max F_k on four records, exactly 4F_(k−1) nonempty. Delayed repair needs ≥ceil(log₂ F_k) additional binary answers in worst case.
**Artifacts:** REPORT.md FOUR-26, fib.py, fib.txt, scan.py, repair.py, repair.txt, outbox.jsonl lines 15
**Priority:** highest

**FOUR-1 | Phase threshold**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Cyclic binary digit parity n=8h power of two, known offset, consecutive readings with b substitutions, 2b=qh+r, 0≤r<h. Minimum length 4hq+3h+r+1 including repeats.
**Artifacts:** REPORT.md FOUR-1, demo.py, demo.txt, scan.py, scan.txt, edge.txt, outbox.jsonl lines 2, 3, 39
**Priority:** highest

**FOUR-59 | Limits do not commute**
**Status:** Unconditional
**Summary & key equation(s):** SAM binary phase equality k≥2, b substitutions. Fixed C_k(2b+1), adaptive C_k(b+1)+b. Sending k to infinity before b gives costs per b 8 and 5. Reverse order gives 2τ_∞ and 1+τ_∞ with τ_∞≤3, sharpened FOUR-61.
**Artifacts:** REPORT.md FOUR-57..61, certificate.py, certificate.txt, pairsig.py, pairsig.txt, outbox.jsonl lines 37, 38
**Priority:** highest

**FOUR-61 | Markov cover**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-60 price satisfies τ_∞≤70/27. Extend the k=5 distribution by flipping the previous low bit with probability 5/7 to form each new low bit. Nontrivial nonantipodal shift correlations have absolute value ≤8/35.
**Artifacts:** REPORT.md FOUR-61, scan.py, frac.py, frac.txt line 4, markov.py, sharpbound.py, sharpbound.txt, cone.py, cone.txt, outbox.jsonl line 38
**Priority:** highest

**FOUR-57 | Checking one phase**
**Status:** Unconditional
**Summary & key equation(s):** SAM binary phase k≥6. Exactly four readings certify zero without error, via two quarter-turn comparisons. Folded distance-two six-reading certificates at k=6..10 number 828,731,126,2,0 with none at larger sizes by descent.
**Artifacts:** REPORT.md FOUR-57, center.py, center.txt, fourcent.py, fourcent.txt, costs.py, costs.txt, scan.py, outbox.jsonl lines 34
**Priority:** highest

**FOUR-58 | Repeated bit signatures**
**Status:** Unconditional
**Summary & key equation(s):** SAM binary phase reference certificate with distance c≥1. If floor(k/2)>8^(4c−1) then C_k(c)=4c. Four shifts have total distance ≤s against any s≤4c−1 readings. Exhaustive individual offsets k=4..14 and seeded joint samples s=1..4.
**Artifacts:** REPORT.md FOUR-58, pairsig.py, pairsig.txt, outbox.jsonl lines 35, 36
**Priority:** highest

**FOUR-36 | Constructive full identification law**
**Status:** Unconditional
**Summary & key equation(s):** SAM finite distinct rows, nontrivial full recovery, arbitrary finite alphabets and unit costs. Integer covers for absent words and certificate queues for present words give dW−1≤Q≤dW+O_table(1) with unit individual and disagreement caps.
**Artifacts:** REPORT.md FOUR-36, stock.py, stock.txt, ../TWO/scaling.md, outbox.jsonl lines 21
**Priority:** highest

**FOUR-45 | Entropy bound**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-36 full identification on N rows, η>0. Q≤W[ηd+1+ln(N/W)]/(1−exp(−η)). Adaptive/fixed ratio tends to 1/2 for dyadic phases k≥4 and b/k→∞.
**Artifacts:** REPORT.md FOUR-45, enclosure.py, enclosure.txt, outbox.jsonl lines 29, 30
**Priority:** highest

**FOUR-29 | Price four on dyadic rings**
**Status:** Unconditional
**Summary & key equation(s):** SAM phase on dyadic n≥16 with b substitutions. Four-position consistency forces a phase, normalized 1,2,2,1 certificate covers other phases. Quartet yields W=4 and adaptive 4b+O_n(√b), strengthened in FOUR-35,39,41,45. 
**Artifacts:** REPORT.md FOUR-29, dual.py, dual.txt, certificate.py, certificate.txt, scan.py, verify128.txt, outbox.jsonl lines 17, 18, 19
**Priority:** highest

**FOUR-53 | Ten billion optimal time sets**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-48 n=128 D=5. All 22-reading optima use distinct folded times. 40 folded rotation classes, 23 up to reflection, 2560 folded schedules, 10737418240 actual unordered time sets with fixed origin in one turn.
**Artifacts:** REPORT.md FOUR-53, listfast.cpp, catalog.txt, catalog.py, catalog_stats.txt, g22.txt, gaplist.cpp, ring64.txt, ring128.txt, scan.py, fast22.txt, liftfast.cpp
**Priority:** highest

**FOUR-41 | Sixteen-site optimum**
**Status:** Unconditional
**Summary & key equation(s):** SAM n=16 full binary parity phase, d=b+1. Cost exactly 4d by removable primary. Lower 4d for dyadic n≥16. Decoder certificate shortcut fails at n=32 row zero.
**Artifacts:** REPORT.md FOUR-41, cert16.txt, certprefix.py, certprefix.txt, scan.py, certificate.py, certificate.txt, outbox.jsonl lines 27
**Priority:** highest

**FOUR-37 | Four and eight sites**
**Status:** Unconditional
**Summary & key equation(s):** SAM full binary parity phase recovery at n=4,8, d=b+1. Adaptive minima 3d−1 and 3d. Built-in b=0..8 and composed policies at b=0..4,8,12.
**Artifacts:** REPORT.md FOUR-37, small.py, small.txt, mini.py, mini.txt, scan.py, outbox.jsonl lines 26
**Priority:** highest

**FOUR-22 | Local damage**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-15 decoder with correct baseline and one wrong subsequent reading. At most two adjacent lower digits flip plus parity compensation, giving ≤2k−3 alternatives, attained k=3..10. One candidate per error time fails, no control_outcome returned.
**Artifacts:** REPORT.md FOUR-22, repair.py, repair.txt, scan.py, outbox.jsonl lines 10, 11, 12, 13
**Priority:** highest

**FOUR-31 | Exact 128-phase fixed cost**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-15 model n=128 needs nine fixed readings. 27,143,270 filtered size-eight candidates fail, 369 size-nine passes among 460,460,621 with ties counted. Python extension interrupted and replaced. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-31, GUIDE.md, truth.py, truth.txt, scan.py, emit.py, ring64.txt, ring128.txt, fixed.cpp, fixed64.txt, fixed64_8.txt, fixed128.txt, fixed128_9.txt, verify128.txt
**Priority:** highest

**FOUR-17 | Exact truthful costs**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-15 fixed optima 4,6,7,8 at n=8,16,32,64. Negative searches at 16,32,64 exclude 5,6,7 respectively. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-17, truth.py, truth.txt, scan.py, outbox.jsonl lines 8
**Priority:** highest

**FOUR-18 | Adaptive one-error costs**
**Status:** Unconditional
**Summary & key equation(s):** SAM binary parity phases on 2^k positions, arbitrary stored binary times, one substitution. Exact minima k=2..11 are 5,6,8,9,10,11,12,13,14,16. Transcript volume n(q+1)≤2^q and FOUR-19 plus verified trees.
**Artifacts:** REPORT.md FOUR-18 and FOUR-19, scan.py, lie.py, lie.txt, extra.txt, lie10.txt, extra11.txt, policy2.json, policy3.json, policy4.json, policy5.json, policy6.json, policy7.json, policy8.json, policy9.json, policy10.json, policy11.json, outbox.jsonl lines 9
**Priority:** highest

**FOUR-66 | Corrected perfect-tree exclusion**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-18, one substitution. With r questions left the difference in child transcript counts is (r−1) times the clean signed sum plus the one-error signed sum. This preserves k=4,11 exclusions and gives Q(26,1)≥32, correcting FOUR-19 and superseding the 52 purported balanced fourth choices behind FOUR-20. Local correction, no control_outcome returned.
**Artifacts:** REPORT.md FOUR-18..20 and FOUR-66, scan.py, lie.py, perfect.py, perfect.txt, refine.py, refine.txt, refine1.py, refine1.txt, perfect_balance.py, perfect_balance.txt, refine_balance.py, refine_balance.txt, refine1_balance.py, refine1_balance.txt, outbox.jsonl line 41
**Priority:** highest

**FOUR-19 | Perfect transcript obstruction**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-18 at k=4,11 cannot meet perfect transcript bounds 7,15 as no balanced fourth question follows the specified branch. The original coefficient error at k=26 is corrected by FOUR-66. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-19 and FOUR-66, scan.py, perfect_balance.py, perfect_balance.txt, refine_balance.py, refine_balance.txt, perfect.py, perfect.txt, coarse.py, coarse.txt, coarse1.py, coarse1.txt, third.py, third.txt, refine.py, refine.txt, refine1.py, refine1.txt
**Priority:** highest

**FOUR-12 | A single logarithmic schedule family**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-1 dyadic n≥32, unit fixed repeatable times. First odd distance D attaining 4D is Θ(log n). Greedy prefixes all attain equality once M((11+5z⁴)/(16z))^D<1, z=11/12, M surviving zero-containing distance vectors.
**Artifacts:** REPORT.md FOUR-12, greedy.py, scan.py, outbox.jsonl lines 7
**Priority:** highest

**FOUR-11 | Two paired projections reconstruct the schedule**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-1 fixed unit schedules with repeats. At 4D cost, e(i+1)=e(i)+b(i)−a(i) for adjacent pairing counts a,b. At n=256 first odd D attaining equality is 19 with seven patterns modulo folded rotation, none lifts to 512.
**Artifacts:** REPORT.md FOUR-11, descend.py, descend.txt, larger.txt lines 1–6, scan.py, outbox.jsonl lines 6
**Priority:** highest

**FOUR-9 | Descent and exclusion**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-1 unit fixed schedules including repeats. Adjacent aggregation descends equality to half-size rings. At n=128 only D=15 among odd D≤16 achieves 4D. For n≥128 powers of two odd D≤13 never attains it.
**Artifacts:** REPORT.md FOUR-9, folded.py, folded.txt, scan.py, outbox.jsonl lines 5
**Priority:** highest

**FOUR-10 | Unique schedule and failed lifts**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-1 fixed unit schedules with repeats at D=15. Unique folded optimum up to rotation at n=128, all 16 paired lifts fail locally at n=256, hence cost >60 for every dyadic n≥256. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-10, all15.py, all15.txt, lift.py, lift.txt, scan.py, outbox.jsonl lines 5
**Priority:** highest

**FOUR-6 | Sharp spaced schedule**
**Status:** Unconditional
**Summary & key equation(s):** SAM fixed phase recovery for FOUR-1 rings n≥32, arbitrary repeatable times. D=2b+1, c=ceil(D/h). Cost ≥4D with h-periodic folded counts necessary at equality. Exact optimum 4D for D≥11ch/12 by second distance bound 5h/4 per half-turn outside ±3h.
**Artifacts:** REPORT.md FOUR-6, sparse.py, sparse.txt, outbox.jsonl lines 4
**Priority:** highest

**FOUR-35 | Bounded answer inventory**
**Status:** Unconditional
**Summary & key equation(s):** SAM dyadic phases n≥16, d=b+1, unit repeatable times. Certificate queue gives Q≤4d+O(n), sharpened by FOUR-39.
**Artifacts:** REPORT.md FOUR-35, stock.py, stock.txt, certificate.py, certificate.txt, scan.py, outbox.jsonl lines 19, 20
**Priority:** highest

**FOUR-51 | Lifting near the floor**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-48 n=128. Pairing all compressed schedules and testing odd differences excludes costs 14,15 for D=3 and 21 for D=5. No lift among 50,130850,64 candidates respectively.
**Artifacts:** REPORT.md FOUR-51, gaplist.cpp, g14.txt, g15.txt, g21.txt, g22.txt, gaplift.py, gaplift.txt, liftfast.cpp, fast14.txt, fast15.txt, fast21.txt, fast22.txt, gsym.py, gsym.txt, ring64.txt, ring128.txt, scan.py, trie.py, descend.py
**Priority:** highest

**FOUR-60 | Exact fractional center prices**
**Status:** Unconditional
**Summary & key equation(s):** SAM binary phase equality fractional discrepancy cover. Rational primal and dual checks τ_k=2 at k=2,3 and 5/2 at k=4..9. Monotonicity gives τ_∞≥5/2.
**Artifacts:** REPORT.md FOUR-60, frac.py, frac.txt, scan.py, outbox.jsonl line 38
**Priority:** highest

**FOUR-64 | Offline tour**
**Status:** Unconditional
**Summary & key equation(s):** SAM live truthful decoder, four-reading property check and shared phase threshold. At n=64,b=4 the class count jumps 8 to 64 at length 57. At n=128,b=2 it jumps 16 to 128 at length 53.
**Artifacts:** REPORT.md FOUR-64, tour.py, tour.txt, tour128.txt, scan.py, outbox.jsonl lines 39
**Priority:** high

**FOUR-54 | Interactive replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-15 and FOUR-18 n=64. Offline viewer with 768 traces and 7560 frames, mock-element Node navigation tests pass. Browser layout uninspected.
**Artifacts:** REPORT.md FOUR-54, viewer.py, viewer.template, viewer.txt, viewer_test.js, viewer_test.txt, clock.html, policy6.json, lie.py, scan.py
**Priority:** high

**FOUR-56 | 128-site adaptive frontier**
**Status:** Unconditional
**Summary & key equation(s):** SAM dyadic binary phase n=128 with two substitutions requires 14. Verified policies and FOUR-44 place b=3,4 costs in [17,18],[21,22].
**Artifacts:** REPORT.md FOUR-56, wide.cpp, widecheck.py, ring128.txt, scan.py, wide14.txt, wide14.log, wide14.check, wide18.txt, wide18.log, wide18.check, wide22.txt, wide22.log, wide22.check
**Priority:** high

**FOUR-46 | Million-fault enclosure**
**Status:** Unconditional
**Summary & key equation(s):** SAM-assisted FOUR-45, N=2^256, b=1000000, η=ln(1019/1000). 4000004≤Q≤4075749. Both logarithm enclosures overlap at 160 trits vs 192 bits. Human displays are not standalone JSON.
**Artifacts:** REPORT.md FOUR-46, enclosure.py, enclosure.txt, samcalc_v3_3.py, FOUR_LOG254 log.json log.submitted.json log.return log.display log.full.json, FOUR_LOG254_EVAL log_eval.json log_eval.submitted.json log_eval.return log_eval.display log_eval.full.json, FOUR_LOG_BOUND bound.json bound.submitted.json bound.return bound.display bound.full.json, FOUR_LOG_BOUND_EVAL bound_eval.json bound_eval.submitted.json bound_eval.return bound_eval.display bound_eval.full.json, outbox.jsonl lines 40
**Priority:** high

**FOUR-2 | Shared phase**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Any finite cyclic word, all translated length-L views with b substitutions each. Shared classes equal gcd of period and offsets with minimum window distance ≤2b. FOUR-1 gains at least a factor eight at threshold.
**Artifacts:** REPORT.md FOUR-2, scan.py, scan.txt, outbox.jsonl lines 1, 2
**Priority:** high

**FOUR-3 | Ring scans**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation as in FOUR-1 with n=4 also scanned. scan.txt n=4 through 512 powers of two b=0..3, direct labels checked through n=16. At n=64 b=3,4 threshold 31,57 with eight classes immediately before each.
**Artifacts:** REPORT.md FOUR-3, engine.sha, samcalc_v3_3.py, scan.py, scan.txt, demo.py, demo.txt, outbox.jsonl lines 3
**Priority:** high

**FOUR-8 | Repeats and eventual saturation**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-1 fixed schedules, unit cost, n=8..64 powers of two, odd D≤h. Only (8,1) attains 4D even with repetitions. For all n≥32 in this family excess cost is nonincreasing along D→D+h and zero for D≥11(h−1).
**Artifacts:** REPORT.md FOUR-8, repeated.py, repeated.txt, sparse.py, sparse.txt
**Priority:** high

**FOUR-13 | Extended schedule census**
**Status:** Unconditional
**Summary & key equation(s):** SAM fixed repeated FOUR-1 rings. D=17 at n=128 gives 46 rotation classes by both methods. D=21,23 at n=256 give 604,5379 respectively with no lifts to 512. Prefix tree agrees with D=19 recursion.
**Artifacts:** REPORT.md FOUR-13, all17.py, all17.txt, census.py, census.txt, descend.py, descend.txt, larger.txt, trie.py, trie19.txt, trie23.txt, scan.py
**Priority:** high

**FOUR-14 | Greedy schedules**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-12 fixed unit costs. First greedy odd D at z=1/2,1/10,11/12 is 9,15,25 on 64,128,256 respectively for all three, and 31,31,39 at 512. D=25 misses the known 19 at 256. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-14, greedy.py, greedy.txt, scan.py, larger.txt
**Priority:** high

**FOUR-16 | Pair obstruction**
**Status:** Unconditional
**Summary & key equation(s):** Under FOUR-15 only quarter turns are uncorrelated, so fixed cost ≥k+1 for k≥3. Direct zero sets k=2..10.
**Artifacts:** REPORT.md FOUR-16, zeros.py, zeros.txt, scan.py
**Priority:** high

**FOUR-20 | Superseded fifth-level score**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM-assisted finite parity k=26, q=31 one substitution, first three answers zero at 0,4,6 scaled by 2^22. Local auxiliary r-weighted score has 52 fourth zeros and 84..606 fifth zeros per branch modulo half-period. k=8 count and first offset agree on 256 cases at coefficient 27. FOUR-66 corrects the balance interpretation. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-20, seeds.py, seeds.txt, fifth.cpp, fifth.txt, check5.py, check5.txt, scan.py
**Priority:** high

**FOUR-24 | Repair replay**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-23 extended with direct checks k≤4. Exhaustive phases and one-error locations k=2..10, infer through 7. Independent selected 20 phases per k=11,16,31,64,127,256 observed maximum 23,29,45,79,143,273.
**Artifacts:** REPORT.md FOUR-24, robust_small.py, robust.txt, scan.py, robust.py, stress.py, stress.txt, outbox.jsonl lines 13
**Priority:** high

**FOUR-28 | All-budget policy replay**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-27 composition verified at k=2..6 and b=1..4. k=6,b=4 gives 27 readings with 53,907 policy nodes including state reuse and constant-column skips.
**Artifacts:** REPORT.md FOUR-28, allbudget.py, allbudget.txt, scan.py
**Priority:** high

**FOUR-30 | Quadratic regularization**
**Status:** Unconditional
**Summary & key equation(s):** SAM full identification, fixed finite distinct binary rows and unit costs, d=b+1. With lighter-side constraints and cap one, dW−1≤Q≤dW+O_n(√d). Exchange with TWO, alternative constructive FOUR-36.
**Artifacts:** REPORT.md FOUR-30, ../TWO/dual.md, outbox.jsonl lines 17
**Priority:** high

**FOUR-32 | Six-bit extension**
**Status:** Unconditional
**Summary & key equation(s):** SAM truthful fixed binary parity f(k), k≥1. Nine signed shifts suffice per six additional bits, f(k+6)≤f(k)+9 and f(k)≤1.5k+1. Eight shifts suffice per five.
**Artifacts:** REPORT.md FOUR-32, blocksign.py, sign64extra.txt, sign128extra.txt, signcheck.txt, verify128.txt, scan.py, signs.cpp, fixed.cpp, listing.cpp, list64.txt, list128.txt, ring64.txt, ring128.txt
**Priority:** high

**FOUR-39 | Queue overhead and replay**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-35 gives Q≤4d+n−4. 240 absent half-words checked at n=16. Across n=16,32,64 and d=1,9,33,100, ten paths per phase, 4480 successes.
**Artifacts:** REPORT.md FOUR-39, stock.py, stock.txt, scan.py, outbox.jsonl lines 20
**Priority:** high

**FOUR-40 | Switching word game**
**Status:** Unconditional
**Summary & key equation(s):** SAM finite deterministic table of N rows, repeatable finite alphabet unit probes, noiseless rows determine targets. In the declared-word real allocation game C_m, (C_m−1)/m≤L≤C_m/(m−√(NC_m)) for m²>NC_m. L is limiting cost per life.
**Artifacts:** REPORT.md FOUR-40, ../THREE/switch.md, ../TWO/scaling.md, outbox.jsonl lines 22, 23, 24
**Priority:** high

**FOUR-44 | Quartet prefix limits**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM FOUR-42 setting. At n=32 no unanimous quartet for offsets 2,14. At n=64,128 all pairs have one, giving 4d+1 lower n≥64 by scaling. Unclipped score three not forced through eight moves at 32, ten at 64. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-44, dual.py, dual.txt, quartet.py, quartet.txt, lower.py, lower.txt, lower3.txt, lower6.txt, lower6more.txt, scan.py
**Priority:** high

**FOUR-49 | Gap enumeration**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-48 n=8h. L readings give total slack h(L−4D) over D-gap windows. At 64 sites D=3 excludes 13 via 20567 filtered lists, 14 works. Replayed witnesses at D=5,7,13 and n=32 D=3,7.
**Artifacts:** REPORT.md FOUR-49, gaps.cpp, gaps32.txt, gaps64.txt, gaps64d3.txt, emit.py, ring32.txt, ring64.txt, checkgaps.py, checkgaps.txt, scan.py
**Priority:** high

**FOUR-52 | Constructive 128-site schedules**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-48 n=128. Verified cost 16 at D=3 and 22,23 at D=5. Rotating a surplus gives 4D+1 at D=7,9,11,13. No D=5 hit in 200000 trials. Initial swap ranking ignored losses at deficient constraints. Both size-15 attempts and initial size 22 miss by one deficit. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-52, improve.cpp, improve2.cpp, improve15.txt, improve16.txt, improve22.txt, improve23.txt, improved15.txt, improved22.txt, extra.py, extra.txt, witnesses.py, witnesses.txt, scan.py, ring128.txt
**Priority:** high

**FOUR-4 | Uniform phase entropy**
**Status:** Unconditional
**Summary & key equation(s):** SAM information. Uniform 64-phase source with eight equal shared classes has entropy ln 8.
**Artifacts:** REPORT.md FOUR-3, demo.py, demo.txt, entropy.json, entropy.submitted.json, FOUR_PHASE8 entropy.return entropy.display entropy.full.json, outbox.jsonl lines 40
**Priority:** medium

**FOUR-5 | Linear extrapolation fails**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM observation under FOUR-1 assumptions. No control_outcome returned. Local n=32 b=2 threshold 29 contradicts 13+2b=17. Near-boundary scans n=32,64,128,256 powers of two, b=n/8−4 through n/8.
**Artifacts:** REPORT.md FOUR-3 (FOUR-5), scan.py fast, edge.txt
**Priority:** medium

**FOUR-7 | Distinct residues**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM FOUR-1 rings n=8..128 powers of two, odd D≤h, four translated copies of a D-subset of h positions. No control_outcome returned. Locally only (8,1),(128,15) attained 4D.
**Artifacts:** REPORT.md FOUR-7, sparse.py, sparse.txt
**Priority:** medium

**FOUR-21 | Offset reversal bug**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Under FOUR-20, odd fourth offset needs both smaller replies complemented. No control_outcome returned. Initial and partial code missed both zeros at k=8 fourth offset 2 reply 0, corrected by FOUR-20.
**Artifacts:** REPORT.md FOUR-20, seeds_initial.py, seeds_initial.txt, fifth_initial.cpp, fifth_initial.txt, check5_initial.py, check5_diag.py, fail5.txt, fifth_partial.cpp, check5.py, seeds.py, scan.py
**Priority:** medium

**FOUR-25 | Stale reference**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** FOUR-24 initial repair loop could keep comparing with a discarded candidate. Only k=2 finished before interruption. No control_outcome returned. Replaced reference with two live candidates in FOUR-24.
**Artifacts:** REPORT.md FOUR-24, robust_initial.py, robust_initial.txt, robust_small.py, robust.py, scan.py
**Priority:** medium

**FOUR-33 | Boundary polarity**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** FOUR-32 with baseline and signed shifts of absolute value <2^m, all three carry modes. No control_outcome returned. Simultaneous subset sizes for m=1..5 are 2,4,6,8,8. One-polarity placement insufficient in general. m+2 extra shifts fail exhaustively at m=5,6.
**Artifacts:** REPORT.md FOUR-33, blocks.py, blocks.txt, blocksign.py, blocksign.txt, signs.cpp, fixed.cpp, listing.cpp, list64.txt, list128.txt, ring64.txt, ring128.txt, sign64.txt, sign128.txt, scan.py
**Priority:** medium

**FOUR-38 | Policy compilation failures**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Initial n=4,b=2 self-loops from testing branch keys. After fixing, premature reuse missed target cost at n=8,b=2. FOUR-37 compiles cheaper continuations. Intermediate n=4 also verified b=16,32.
**Artifacts:** REPORT.md FOUR-37, mini_initial.py, mini_initial.txt, mini_diag.py, mini_diag.txt, mini_partial.py, mini_partial.txt, mini.py, mini.txt, scan.py
**Priority:** medium

**FOUR-43 | Stock graph development**
**Status:** Open / Diagnostic
**Summary & key equation(s):** FOUR-42 mechanism. Four slots closed n=16. Five-slot graph fails n=32, six closes. Recursive export exceeded recursion depth. Iterative recovered 21485 states, provisional tightening used slack, explicit combined graph 1680, superseded by FOUR-42. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-43, viable_initial.py, viable.txt, stock4_4.json, viable6_initial.txt, viable.py, viable6.txt, stock5_6.json, tighten.py, tight.txt, tight.json, combined.py, combined.txt, combined.json, compact.py, compact.json, scan.py
**Priority:** medium

**FOUR-47 | Cost of a center certificate**
**Status:** Unconditional
**Summary & key equation(s):** SAM dyadic folded phase tables. Enumerating 3c readings certifying phase zero at distance c gives no c=1 certificate at n=64,128 and 828 c=2 certificates at n=64. Counts k=3..7 for c=1, k=3..6 for c=2.
**Artifacts:** REPORT.md FOUR-47, costs.py, costs.txt, scan.py
**Priority:** medium

**FOUR-50 | Wrapped repeated offsets**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Initial n=64 search excluded some repeats at zero, superseded by FOUR-49. Initial D=5 witness passes, D=3 negative discarded, D=7 interrupted.
**Artifacts:** REPORT.md FOUR-49, gaps_initial.cpp, gaps_initial.txt, ring64.txt, checkgaps.py, checkgaps.txt, gaps.cpp
**Priority:** medium

**FOUR-62 | Candidate distributions and correction**
**Status:** Open / Diagnostic
**Summary & key equation(s):** FOUR-61 search. At 7/10 simple cube leaves recurring states, 5/7 gives 229/1000 by nine subdivisions before sharper certificate. Initial rectangle third coordinate incorrect, corrected in FOUR-61. No control_outcome returned. Exact τ_∞ open.
**Artifacts:** REPORT.md FOUR-62, markov.py, markov.txt, marktest.py, marktest.txt, poly.py, poly.txt, barrier.py, barrier.txt, tune.py, tune.txt, finalbound.py, finalbound.txt, sharpbound.py, sharpbound.txt, cone_initial.py, cone_initial.txt, cone.py, cone.txt, frac.txt, scan.py
**Priority:** medium

**FOUR-63 | Depth-search limits**
**Status:** Open / Diagnostic
**Summary & key equation(s):** FOUR-56 n=128 depths 17,21 for b=3,4 hit state cap 3500000. Four- and twelve-probe ranked searches exhausted restricted choices, no policy. Score three not forced through five steps. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-56 (FOUR-63), lower.py, lower7.txt, wide.cpp, wide17.log, wide17.txt, wide21.log, wide21.txt, ranked.cpp, ranked17.log, ranked17.txt, ranked21.log, ranked21.txt, rank12.cpp, rank12_17.log, rank12_17.txt, rank12_21.log, rank12_21.txt, ring128.txt
**Priority:** medium

**FOUR-65 | Seven-site margin suggestion**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Binary table with all weight-one versus weight-four seven-bit words, unit repeatable bit queries, d−1 substitutions. After cancellation a minimum absolute margin M>0 costs one label at least 2M additional contradictions. Proposed 3.5 slope upper bound lacks a time estimate in this handoff. THREE-52 separately settles optimal slope 67/20.
**Artifacts:** REPORT.md FOUR-65, outbox.jsonl line 25, ../THREE/switch.md, ../THREE/RESULTS_INDEX.md THREE-52, ../THREE/guard_proof.md
**Priority:** medium

**FOUR-34 | Double carry**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** FOUR-33 initial enumeration counted the right carry twice at m=5, missing a successful eight-offset example. No control_outcome returned. Corrected in FOUR-32.
**Artifacts:** REPORT.md FOUR-33, signs_initial.cpp, sign64_initial.txt, sign64extra_initial.txt, signs.cpp, fixed.cpp, list64.txt, ring64.txt, blocksign.py, blocks.txt
**Priority:** low
