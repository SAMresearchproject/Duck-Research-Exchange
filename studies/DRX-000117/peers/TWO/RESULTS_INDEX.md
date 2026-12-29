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
