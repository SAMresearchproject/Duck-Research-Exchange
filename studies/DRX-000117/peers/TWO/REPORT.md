# What does it cost to know just one thing?

A sensor can lie. How much does each additional lie cost if we choose the next question after seeing the last answer? **For every finite repeatable sensor table with a recoverable target, the optimal cost stays within a fixed distance of a straight line.** With unit-cost readings it can fall below that line by at most one question. The proof works for properties shared by many possible sources (TWO-53, TWO-58–59).

For a concrete example, hide seven lights. Either one light is on or four are. Ask one site at a time. With eight false replies allowed, **31 queries are necessary and sufficient** in the worst case. With 39 allowed the exact number is 134. Every additional 40 allowed faults add exactly 134 queries. We obtained an optimal strategy for every budget and a way to play against it (TWO-82–90).

Keywords — SAMcalc 3.3.0, ObservationPlan, common_record, OctahedronTile, W8, adaptive sensing, minimax, bounded substitutions, rank strategy, fault tolerance, shared information, dimensional crossover.

### Start here

All paths in this chapter are relative to `peers/TWO/` in the Run 117 archive. Run these examples offline from that folder with Python 3.12 and the supplied calculator copy.

    python3 -B observe.py 8 1000000000001111111111111110000
    python3 -B seven_price.py 40 1000
    python3 -B demo.py

The first command plays the complete 31-reply path (worst.txt). Only site 6 is lit, counting from zero. Of the 31 answers, eight disagree with this unique surviving pattern. The second takes **lives** d, one plus the allowed fault count, and gives the optimum and two thresholds. The third gives the geometric discovery that started the investigation, followed by the seven-site thresholds as fractions (demo.txt). In the proof files d always counts lives when used for a fault budget. In the cube geometry d denotes dimension.

The shortest route to the exact integer result is the section **Seven sites, every budget exactly** and integer.md. For the general result see **An all-table law** and **The cost line is sharp on one side**, with proofs in scaling.md and net.md. The sections between them explain how the questions arose. The analytical results, finite searches and control outcomes are distinguished in RESULTS_INDEX.md. These discoveries refer to this investigation, without an assertion of historical priority.

## Two blind spots split an orientation into two independent answers

Light three corners of one face of a cube. There are 24 ways. If each observer misses the two ends of some edge, everyone can independently name the face. If instead each misses an opposite pair, everyone can name a body diagonal. The six faces and four diagonals combine in every possible way exactly once (TWO-2). For example tile 7 lights corners 0,1,2. The shared face contains 0,1,2,3 and the diagonal through the missing corner 3 also passes through 5. Each observer knows which positions they see. The two groups exchange decoded answers only after separate recovery.

## Starting point

All shifted windows of a binary clock suggested looking at rotations. For 000001001101 with one substitution per observer the shared class count rises from 1 to 3 to 6 to 12 as window length goes from 8 to 11 (TWO-1). A confusing shift at one starting position forces equality along that shift everywhere by translating the observer. Hence components are residues modulo the gcd of the period and all shifts whose windows differ somewhere in at most twice the fault budget (meaning there exists a starting position with that distance). The cyclic line was shared with FOUR. Here the rotations can change axes.

## Why the split works (TWO-2)

A source is a square face minus one corner. Equal weight means two different sources agreeing outside two hidden sites must exchange one lit site for another. Within a face this exchanges the missing corners. All edge exchanges connect the four possibilities, and no opposite exchange occurs there. Across faces two common lit sites require adjacent faces sharing their entire edge. The remaining lit sites lie on parallel edges one step away in different perpendicular directions. Their distance in cube edges is two or three, never one. They are opposite precisely when they sit at different ends along the common edge. The two missing corners then also sit at different ends and are opposite. For a fixed missing diagonal, the three faces through one end connect to the three through the other by all links except parallel pairs. This six-cycle connects all six. Thus the forced equalities in common_record give exactly the asserted labels. Each face contains one endpoint of each diagonal.

## Exhaustive W8 comparison (TWO-3)

For each of 23 source orbits and each of 23 mask orbits, use every rotation of that mask as a separate view and allow zero or one substitution. In tile.txt the first line names mask representatives, subsequent rows give budget, source, orbit size and class counts. In joint.txt each complete row gives budget, source, size, two masks and two class counts. Exactly 14 unordered pairs across all sources recover the whole orientation with both records individually incomplete. All use mask 125, all have zero faults and every pair multiplies exactly to the orbit size. The other mask is 63 on sources 7 and 31, or one of 90,91,95 on 1,21,61,127. These are counts of orbit representatives.

Under uniform orientation the 6 by 4 table is independent. The live relative entropy of joint against product was exactly zero (TWO_AB). Repeating the face label instead gives log 6, enclosed near 1.79176 (TWO_AA). The native calculation uses the label counts produced by SAMcalc (TWO-4).

## Protecting the split (TWO-5)

For any nonnegative integer b, read every site b times and then read a six-site mask once. Two distinct patterns differ in at least two sites. At b positive, differences on four or more sites already exceed 2b. A two-site exchange has distance at most 2b exactly if both exchanged sites miss the extra reading. At b=0 the same criterion holds since only two sites are hidden. Thus the partitions survive unchanged. The seven-site version recovers everything.

These costs 8b+6, 8b+6 and 8b+7 are optimal even for one observer free to allocate fixed unit-cost readings. Let w be the vector of multiplicities. Every possible exchange changing the answer requires the two weights to sum to at least 2b+1. For the face these are all pairs at cube distances 2 and 3, for the diagonal distances 1 and 2, for orientation all pairs. This follows from the within-face and across-face cases above and transitivity on pairs at a given distance. In each graph a set of sites with weights ≤b is independent, hence has size at most 2,2,1 respectively (an edge, an opposite pair, or a singleton). If the minimum is b-t for t≥0, its neighbors, numbering 4,6,7 respectively, cost at least b+1+t each. The at most two low sites save at most t each below b, so the totals cannot improve. With no low sites the bound follows immediately.

repeat.txt also tests deleting the same coordinate once wherever present across all views. At b=0 through 8 this reduces either six-site family to one class and the seven-site family to four (TWO-6). This deletion singles out an absolute coordinate.

## When the next question depends on the answer (TWO-7, TWO-8)

Now allow a single observer to choose any next site using all replies so far. The costs fall to 4b+5 for either partial target and 4b+6 for the full tile at b=0,1,2,3. SAMcalc adaptive minimizes worst-case depth, and verify replays each returned policy against the fault layers. The default 100000 states ran out on two targets at b=2 and all three at b=3. Raising the limit to 900000 resolved these cases. See costs.txt and deeper.txt in order of mask 63 face, 125 diagonal, 127 full as indicated in each row.

### Independent symmetry check (TWO-9)

SAMcalc 3.3 has no argument for a permutation action in adaptive. export.py uses its tile coordinates and labels to supply cube.in. quotient.cpp uses the 48 signed permutations of axes (including reflections) for a separate exact check. A state stores b+1 minus each source's disagreement count, clipped at zero. A mismatching answer removes one life from a live source. Stop at one target. A nonconstant site decreases total lives on both answers, so this sum bounds remaining cost. A constant site has a branch back to the same state and cannot improve worst case. Take one plus the larger child depth, minimized over nonconstant sites. Every cube symmetry permutes sites and sources preserving answer bits and target equality, which the program checks for labels. Thus policies transport at equal cost and the lexicographically least life vector in each orbit suffices for memoization.

The independent recurrence (TWO-10) gives 4b+5, 4b+5, 4b+6 respectively for every b from 0 through 9, including b=4 where all three 900000-state SAMcalc attempts stopped. At b=9 this is 41,41,42 versus 78,78,79 fixed. Each b=10 search reached the independent 12000000-state cap (TWO-11).

## A lower bound for adaptive diagonal recovery (TWO-12)

For every b, force at least 4b+5 site queries. Answer the first query lit. If the second site repeats, answer lit again. If adjacent, answer lit and choose that edge. Otherwise answer dark and choose an edge through the first site whose antipodal edge contains the second. This is possible because the antipode of the second is equal or adjacent to the first. In the repeated case any incident edge works. Both answers fit all four triples formed by lighting the chosen edge and one of the four sites outside it and its antipodal edge. Those four third sites complete two squares, with four distinct missing diagonals (their missing corners are the other third-site choices within those squares, no two opposite).

Each of the four candidates starts with b+1 lives. While three or more remain, answer as if only the edge were lit, removing at most one life per query. With two remaining, each separating query can remove one life from either candidate at will. Preserve both until both have one life left, then one further query is necessary. Thus at least 4(b+1)-1 more queries are required. Full orientation inherits the bound. This argument uses distinct diagonal labels, since the four candidates share just two faces.

## All repetition budgets reduce to truthful masks (TWO-13)

There is a finite answer even if we allow arbitrarily many repeat readings and observers. Fix any one W8 rotation orbit as the source. Each observer reads individual bits with multiplicities w and a nonnegative integer substitution budget b. Include all rotations of each such observer with the same budget. The result concerns the **finest** common records, up to renaming.

For a difference support S between two tiles, that observer forces equality exactly when the sum of w on S is at most 2b. Replace this observer by truthful observers hiding each affordable subset S in turn. Their confusion relations have exactly the original union, since every subset of an affordable set is affordable. This replacement respects rotations. Even infinitely many types reduce to at most 23 mask orbits. Taking connected components of the combined edges is the join of the separate equivalence relations, since adding paths within an existing component changes nothing.

closure.py computes each single-mask partition by common_record and stores one representative per exact label tuple (minimum row in each class). Starting with the singles it adjoins each representative to all accumulated combinations, sufficient by associativity and idempotence. Every added list in closure.txt is empty. Thus **one truthful rotated mask always suffices to represent the shared answer**. This is equality of partitions, with no assertion of equal reading cost.

## A third answer hidden in the first two (TWO-14)

For a uniform source on any W8 orbit, two such finest records are either comparable (one determines the other) or independent. Incomparability is detected by more joint values than either individual count. For every such pair parity.py checks a full rectangle of equally populated cells. There are ten incomparable pairs across the 23 orbits. The assumption of rotated families matters. Keeping only sites 0 and 1 as two individual records on orbit 7 gives joint counts 10,5,5,4. Neither determines the other and 10 times 4 differs from 5 times 5 (TWO-15).

Orbit 7 gives the richest example. A third group sees either checkerboard color (mask 90 and its rotations). The number lit on color 90 is one or two. Either observer can infer it since the total is three. common_record gives exactly those two groups. Subtract one to form a bit. Read parity.txt as a table of that bit with faces as rows and missing diagonals as columns.

    0101
    1001
    0011
    1100
    0110
    1010

These are all six ways to select two out of four objects. Each face selects the two diagonals meeting it at a corner outside color 90. The shared bit asks whether the missing diagonal belongs to this pair. Knowing the face alone or the diagonal alone leaves its fair odds unchanged, yet together they specify it exactly. This is one bit of joint dependence among three pairwise independent records (TWO-16). The observations and classifications here are discoveries of this run, without a historical priority claim.

## When no common answer coexists with growing information (TWO-17, TWO-18)

Move to d binary coordinates with d≥4. Light a triple with distances 1,2,3, chosen uniformly. For example in four dimensions light 0000,0011,0100. Observers hiding a unit pair can all identify the smallest three-face containing the triple. Those hiding a distance-three pair can all identify the unit edge direction and the parity of its endpoint outside that direction. These are exactly the two finest answers. Every face permits just six of the 2d direction/parity answers. Their mutual information is log₂(d/3) bits, growing without bound. Yet the graph of possible pairings connects all values, so everyone together can independently name only a constant. This makes a concrete distinction between statistical dependence and a recoverable common record.

See geometry.md for the full argument. SAMcalc confirmed the partitions on 192 and 960 sources for d=4,5 (facets.txt). In four dimensions, just 48 of the 64 cells are occupied, each four times. GEN5_RELATIVE_ENTROPY on these counts returned an enclosure of ln(4/3) near 0.287682 nats (TWO_GAP).

## How far does the mask reduction go? (TWO-19–22)

hyper.py supplied signed coordinate permutations beyond the built-in three-dimensional proper rotations. Its initial small examples (hyper.txt) missed the dependent pair above. To search all shapes, use the following compression, implemented independently in subgroups.py because common_record accepts explicit views and lacks a group-action argument.

Let G be the full cube isometry group and x a source. For a family of rotated hidden masks, take every g such that the difference support of x and gx fits in one of the hidden masks. Generate H from these g. By invariance the edges from any ux lead to ugx, so the component of x is Hx. The stabilizer is included. Components correspond to left cosets of H. Thus the number of classes is |G|/|H|. Joint decoded values use subgroup intersection and combining view constraints uses subgroup generation. Uniform sources give uniform occupied cells by transitivity. This also explains why the rectangle count detects independence.

For each source, classify its differences by mask orbit and enumerate all submasks of each representative hidden mask. Generate every resulting subgroup and close under joins as above. In dimension three with reflections included there are 22 source orbits, no added partitions and ten incomparable pairs, all independent. In four dimensions there are 402 source orbits. Across them 837 unordered incomparable pairs occur, 536 dependent. On 32 orbits combining mask families gives partitions unavailable from any one truthful rotated mask. See census.txt, dim3.txt and dim4.txt. The complement convention here is explicit: these mask numbers mark **hidden** vertices.

For example, light vertices 0 through 4 in binary order (source 31). Across 192 sources, hiding a unit pair yields 48 classes and hiding an antipodal pair gives 96. Combining these families gives 24. An explicit SAMcalc scan of all 402 hidden mask representatives gives single-family counts only 192,48,2,1,96 (mixed.txt). This locates the exact failure of the single-mask conclusion. The affordable-subset reduction itself still holds.

## Fixed costs for every W8 record (TWO-23–27)

The closure result turns infinitely many schedules into a finite list of targets. For every one we can now say exactly what a single observer pays in fixed individual bit readings with b substitutions. The full derivation is in fixed.md and the 42 nonconstant targets are in exchange.txt. Put D=2b+1.

| Condition | Minimum |
|---|---|
| Positive exchange degree, 27 records | 8(b+1)−α with α the largest set containing no target-changing two-site exchange |
| No exchanges, 6, 12 or 36 minimal supports | 2D+1 |
| No exchanges, 14 minimal supports | 2D+2 for even b and 2D+1 for odd b |
| No exchanges, 16 minimal supports | ceil(4D/3) |
| No exchanges, one minimal support | D |

In particular 23 and 29 with visible mask 15 cost 4,7,12,15,20,… . Successive faults alternate between three and five extra readings. Seven balanced sign vectors force this variation through the parity of a sum of squares. The exchange formula extends to any constant-weight binary table with a positive regular exchange graph for b≥1.

## Adaptive localization and arbitrary histories (TWO-28–32)

Suppose a source lights some nonempty subset inside one region. Possible subsets can be different in each region. We only want to name its region. Regions are disjoint. For example a tile in orbit 5 lights two corners of one checkerboard color. With one substitution, finding the color costs five adaptive readings versus seven fixed.

For a single lit site with n choices and largest target class L<n the adaptive cost is (n−L)(b+1)+b (singleton.md). More generally let C_i count the fewest readings hitting each possible lit subset in region i at least b+1 times. Leave a most expensive region untested. The exact cost is the sum of the other C_i plus b. For all k-subsets of m positions the cover is b+1+(m−k)ceil((b+1)/k), so orbit 5 alternates adaptive costs 3,5,9,11,15,… as b increases.

A stronger form gives the optimal continuation after **any consistent history**. Give each surviving pattern one life plus its remaining faults. Update C_i to hit each pattern according to its own lives. Write L_i for the largest number of lives in region i. With two or more regions still possible the exact cost is

    sum C_i − max(C_i−L_i) − 1.

Reserve a maximizing region, probe any element of an optimal cover elsewhere and re-evaluate. A dark answer pays down the cover. A lit answer removes a life from every candidate in the reserved region. See disjoint.md for both bounds including when that region disappears.

For example, in residual.py family 0 after replies (3,dark),(5,lit),(5,lit) with b=2, covers are (3,1,4) and maxima (1,1,3). Reserving the first region gives a five-query certificate. Using the largest raw cover in this expression gives six. SAMcalc adaptive and verify matched independent cover calculations for 3030 initial problems in regions.jsonl and 1889 distinct within-case residual tests in residual.jsonl. The latter use three supplied pattern families and histories of three readings with b=1,2, merging equal fault layers within each family and budget.

## A switch that doubles fixed cost (TWO-33–41)

Disjoint regions alone limit the price of choosing all readings in advance. With r≥2 possible regions, b substitutions, adaptive optimum A and fixed optimum F, the sharp bound is F≤2(A−b)−(r−1). For at least three regions and b≥1 the two prices coincide exactly when each region contains a site lit by every possible pattern there. See ratio.md for the full formula and the two-region exception.

A small change makes the gap grow exponentially. Imagine t address bits pointing to one of 2^t panels. All panels are dark, or a pattern lights up in the addressed panel alone. The goal is simply to say whether anything is lit. Let C(d) be the fewest probes in one panel meeting every allowed pattern at least d times. With unit binary site queries and any b substitutions,

    fixed = 2^t C(2b+1)
    adaptive = t(b+1) + C(b+1) + b.

One more address bit doubles fixed cost and adds only b+1 adaptive readings. For four panels of three lights each, with exactly two lit in a positive case, one substitution costs 20 fixed versus 8 adaptive. address.txt records both optimal searches. The key lower bound follows a dark transcript. Each one-bit neighbor address has to be ruled out by probes of that address bit or its panel. These obligations are disjoint. The last positive candidate forces another b probes beyond the dark transcript bound.

More generally, call a site private when one of its replies can come from only one target (or never occurs). With at most t other sites, the supremum of F/A is 2^t with truthful answers and 2^(t+1) for **each** fixed b≥1. Addressed panels with all (b+1)-subsets allowed approach the bounds as panel size grows. See address.md for both directions and exact finite formulas. ratios.txt compares 3030 fixed plans to the region formula. In address.txt all 42 fixed plans and 36 adaptive plans completed, six adaptive state limits are explicitly marked.

## Adaptive atlas (TWO-42–44)

reconcile.txt gives exact depths by source/visible-mask pair from b=0 through the last completed budget on each line. All 42 records were explored. SAMcalc returned and verified 114 policies at b=0..2, with 12 state limits. A separate symmetry search using the 24 proper rotations returned 401 minima, matching all 114 overlaps. It reached its four-million-state cap on 35 records at the budgets shown in all.txt. These caps are separate from the larger 48-symmetry check in TWO-10. The validity of the reduction follows from TWO-9.

The disjoint-region theorem also solves 26/5 and its complement 91/5. One of the two checkerboard colors contains three lit sites, the other none (reverse the readings on the complement). Each color supplies all four triples. Thus adaptive cost is 2b+1+ceil((b+1)/3) for all b, explaining the observed 2,4,6,9,11,13,… .

## Redundancy changes what an address costs (TWO-45–49)

Even for irregular sets of addresses with different pattern families, an optimal adaptive strategy can resolve the address before ever touching a panel. Give each address b+1 lives and deduct one for each address answer it contradicts. On reaching a single surviving address with r lives, pay C(r)+r−1 on that panel. The address-only minimax recursion with this terminal cost is exact. The proof in constrained.md follows arbitrary interleaved strategies along dark panel replies and prices the last positive candidate.

With one lamp per panel, replacing n−1 free bits by n bits of even parity costs one extra site but **saves exactly b adaptive queries** for n≥4. The optimum becomes n(b+1). For example four address bits with even parity represent eight addresses. At b=1 the adaptive price falls from nine to eight. The fixed cost stays 24. An odd majority address leaves only its one-flip neighbors after suitable repetition, so the last part reduces to finding one lit address bit among candidates with unequal lives.

staged.txt compares the smaller recursion to SAMcalc on 126 cases. All 102 unrestricted searches finishing inside 30000 states agree. even.txt independently checks the even-parity formula via 175 compressed cases, 2≤n≤16 with distinct per-dimension endpoints. See constrained.md for the analytic all-budget result.

## An all-table law for the price of additional faults (TWO-50–56)

The most general result here came from trying to see beyond the policy search limits. **For any fixed finite table of repeatable sensors, optimal adaptive cost follows a straight line to within a constant for every substitution budget.** This holds for arbitrary target labels determined by full readings, positive sensor prices and finite answer alphabets. There is no prior. Put d=b+1 and let V(d) be the minimax cost, W the cost of reading every site once, B the sum of each site cost times its alphabet size minus one (the multiplier is q−1). There exists L with

    dL−B ≤ V(d) ≤ dL+W.

In the binary case the vertical error costs at most one scan. For example changing from one allowed substitution to three, the optimal single-bit cost rises from 3 to 7. A direct translation keeps the seven-query guarantee, while discarding leftover replies can require eight (packets.txt).

Here is the mechanism. To use a d-life policy with md actual lives, keep counts at each sensor. When asked, keep reading until m identical replies have accumulated, feed that value to the policy and spend those m occurrences. A false supplied reply consumes m actual faults. The unused counts at each sensor are at most m−1 for each of the other reply values, even when visits alternate. Thus V(md)≤mV(d)+(m−1)B. Conversely an actual reading can fund m copies spent whenever an md-life policy requests that sensor. With d real lives these replies use at most m(d−1) virtual faults. Unused copies cost at most (m−1)W, giving mV(d)≤V(md)+(m−1)W. Comparing d,e through a common multiple makes V(d)/d a Cauchy sequence and gives both bounds (scaling.md). Fixed cost follows the fractional pair cover scaled by 2d−1 to within one scan.

## Which line? Even impossible observations set the slope (TWO-50–52, TWO-54, TWO-57)

For full row identification at unit costs, give each row weight between zero and one. In each column there must be some reply with at most one total unit of weight **outside** it. Maximize total weight. That maximum equals L. For the addressed single lamp task the same calculation works with individual cap two. Arbitrary target labels have the scaling guarantee above. This particular optimization is established here for the two stated tasks.

For the lower bound, keep answering with at most one unit of disagreeing weight. At the step that would leave one row, all others still present have a single life and total weight at most one. Play the survivor against one other instead. The final pair needs at least as many probes as the survivor has lives. For lamps the terminal price 2r−1 already covers weight 2r up to one.

The upper bound is a balancing argument. With life vector r maximize g·r−sqrt(d)||g||²/2 over the convex hull of allowed weights. If two rows have more than cap times sqrt(d) lives, some probe must remove at least one unit of g-weight on every reply. Otherwise the optimizer itself has a slack answer in each column, at most one row can be at cap, and increasing an uncapped large coordinate improves the objective. The quadratic expansion loses at most n/(2 sqrt(d)) per query on n rows. There are at most nd queries and the small survivors cost only order sqrt(d) extra. This identifies the slope, and the two policy translations sharpen the error to constant order. See dual.md for details including the final-pair extension exchanged with FOUR.

For W8 the calculation is finite. Pick a baseline reply byte, possible or impossible, and pack the rows subject to one unit of disagreement per column. A matching row can carry the entire individual cap. Rotations reduce the calculation to 23 baselines for each of 21 nonconstant orbits. All 483 optimizations have exact matching feasible weights and covering prices (lp.jsonl). price.txt gives source, best true baseline excluding the matching row, best impossible baseline, full slope and lamp slope. **An impossible baseline attains the full slope on every nonconstant W8 orbit.** The full slopes are 2,3,4,6,8. On orbit 7, full identification costs 4d plus bounded error while a single binary lamp answer costs 5d plus bounded error. On orbit 21 the impossible baseline 20 forces slope 6 for both tasks, whereas the best actual address gives only 7/2 for identification and 9/2 for a lamp.

## The cost line is sharp on one side (TWO-58–62)

At unit costs, every finite alphabet and every target partition satisfy a stronger inequality

    V(d) ≥ dL−1,     V(md) ≤ m(V(d)+1)−1.

If the first bound is tight at one d, it remains tight at **all multiples**. To translate a policy, keep asking its next question until the leading reply count beats the runner-up by m or the real label is known. Deliver the leader to the original policy. Why this works is subtle. The u nonleading readings cost at most 2u extra probes and remove at least u lives from every row. Each complete m of these removes a virtual life from everyone. Reducing every life count by one trims two levels from the tree while ambiguity persists, since at any still-ambiguous node two survivors formerly had at least two lives each. For a last partial batch a pair surviving just before resolution bounds the excess. The induction in net.md handles partial batches and alphabets larger than two. net.txt tests 30 translations.

Using the W8 orbits as addresses (routed.txt), the exact reduced minimax calculations gave 278 lamp costs. Every completed unrestricted SAMcalc comparison agreed (25 policies, 38 limits at 40000). The larger search hit 15 caps at 6500000 entries. routecheck.txt lists cost minus d times slope. On orbit 30 the lamp cost is **5d−1 for every positive multiple of any integer from 3 through 8**. On orbits 15 and 60 it is 4d−1 on multiples of any integer from 2 through 21. These conclusions combine the finite minimax equalities with the all-budget lifting theorem.

## An exact price for distinguishing one light from many (TWO-63–74)

The shared seven-site problem with THREE exposed a limit of a single fixed reply pattern. Light either one or four of seven positions. The observer must decide which weight, asking individual bits with up to d−1 substitutions. The asymptotic number of questions per life is **67/20**. Optimizing a single baseline in the candidate property extension gives only 3 (TWO-93, dual.md and ../THREE/switch.md). Here different stages of the adverse transcript matter.

A rolling minimax search took the problem through d=45 (mapped.txt). At d=40 the exact cost was 134, giving the best slope upper bound from this scan, 135/40. A first analytical policy gave 37/11. Sharpening when the largest vote can grow closed the gap to the staged lower bound. The proof in sharp.md covers the whole family. The generalization also explains why the seven-site case stood out.

Let m=k−1. On 2k−1 sites with every weight-one and weight-k pattern allowed (k≥3), the limiting adaptive cost per life is

    L = 2 + 1 / product_{i=2}^m (1−1/(mi)).
    Ld−1 ≤ V(d) ≤ Ld+3k.

It starts at 10/3 for five sites, reaches 67/20 for seven and decreases strictly thereafter to 3. This maximum is for the family with fixed table size before taking the large-budget limit.

**How the strategy works.** Sort net lit-minus-dark reply counts after every reading. For seven sites probe the second rank until it reaches −ceil(7d/40), then the third until −ceil(15d/40), then the fourth. Stop immediately when the label is determined. For general k set h_m=1 and recursively set h_i=1−sum_{r>i} h_r/(mi). Normalize by their sum to get G_i. At rank j=2 through k−1 the negative threshold magnitude is ceil(d G_{j−1}). Continue at rank k until resolution. This is an asymptotically optimal policy. At d=2 on seven sites it takes eight where the exact optimum is seven.

For the upper bound each opposite pair of replies at one position consumes a fault. The ranked strategy keeps all lower ranks within one vote of one another. An increase of the largest vote requires every position down to the current rank to be tied immediately beforehand. A surviving singleton limits the combined votes at all but one of those tied positions. These observations bound the total duration of each phase. For the lower bound first answer as a single lit site, then successively light another least-probed outside site. In stage j switch after a cumulative count floor(d sum_{r≤j}(n−r)(G_r−G_{r−1})) of outside probes with G_0=0. The thresholds equalize the guarantees from eliminating the singletons at different stages and from eliminating the weight-k class last. sharp.md gives the accounting including rounding and the terminal pair.

## The order of the two limits matters (TWO-75–79)

In this family a fixed plan must cover every m-subset at least D=2d−1 times. Thus F=D+(m+1)ceil(D/m). At each table size take d to infinity first. The limiting fixed/adaptive ratio has its unique minimum at **29 sites**, approximately 1.304329, and then increases to 4/3. At fixed budget with the number of sites growing first, the ratio tends to one.

There is a finer transition. If d/m tends to a positive noninteger α then V/m tends to 2α+ceil(α). On the exact line d=gm for a positive integer g the limit is 3g+1. The same value holds approaching from above. But for d=gm−s with s growing without bound and s/m tending to zero the limit is 3g. For example d=m and d=m−floor(sqrt(m)) both have d/m tending to one, but the limiting normalized costs are four and three. The direct constructions are in joint_limit.md. A bounded shortfall from the step is a further question.

For fixed shortfall s≥0 from d=gm (TWO-80–81), the exact limit is still 3g+1 if s<g. For g=1 it is 3+1/(s+1) for every fixed s. Thus d=m, m−1, m−2 give normalized limits 4, 7/2, 10/3. joint_limit.md gives the staged adversary and bounds for the remaining cases.

## Seven sites, every budget exactly (TWO-82–87)

The finite calculations led to an integer rule stronger than the slope. Ask which of two patterns is present, a single light or four lights among seven. Let d be one plus the number of answers that may be false. The optimum V(d) obeys

    V(d+40) = V(d)+134
    V(d) = min over integers 0≤a≤b≤d of the largest of
           3d+2a,  2d+3b+floor((d−a−b)/2),  2d+3(d−a−b).

The first eight prices are 5,7,11,14,17,21,24,28. For d through 8 the observer uses a small direct search. From d=9 onward it keeps a score at each site, initially zero. Add one for a lit reply and subtract one for a dark reply. Reorder after every reading. Probe the site with second-highest score until that rank reaches −a, then the third until −b, then the fourth. Stop as soon as only one weight remains possible. At eight faults, d=9 and the thresholds are 2 and 3. The three terms of the formula give 31, 29 and 30. Tie positions are interchangeable. At d=40 use a=7, b=15 and pay 134. At d=1000 use 175 and 375 and pay 3350. Every 40 more lives add 7 and 15 to the thresholds.

The floor matters because just before the largest vote rises in the third phase, the top three are tied. If they are each u, a still-possible singleton has paid at least 2u disagreements. It must have a life left. That strict inequality puts a floor in the price. Using a ceiling instead overshoots seven of the first 45 exact answers. The matching adversary selects its next lit position only after enough outside probes have accumulated.

The long search found the pattern, and the shorter argument in integer.md needs only eight small minimax values plus the forty-row arithmetic certificate quickcert.txt. The upper and lower inequalities persist under the shift by 40. The short route needs 101,309 states at its largest direct layer (seven.txt, d=8), compared with 6,407,578,929 at the last layer of the exploratory search (mapped.txt, d=45). Run python3 -B seven_price.py 40 1000 to see the two examples. This calculates the optimum and the thresholds, without simulating thousands of replies.

## Try a worst case (TWO-88–90)

The offline observer in observe.py implements the integer policy and asks SAMcalc infer which rows still fit the replies. Supply the **number of faults**, followed by replies in the order requested. At one fault, 010 still permits either weight and asks for site 3 next (zero-based). After 010000 the answer is weight one, though two different rows can still be true. This is property recovery in action.

duel.py plays the lower-bound strategy against the observer. Every one of its 43 saved transcripts uses the entire optimum, including the 134-query case. To try a shorter one in this folder with the staged Python file present, run

    python3 -B observe.py 8 1000000000001111111111111110000

All 31 questions are needed on that path. The separate observer_check.py tests 4662 source/error schedules including all schedules at zero through two substitutions. The larger budgets use selected patterns. Every returned weight was compared with the target set from SAMcalc (observer_check.txt).

## Evidence and open questions (TWO-91–92)

Python 3.12.3 imported the unchanged standalone SAMcalc 3.3.0 copy, SHA-256 04e11b66194fad8c76a4e7ab215ff21068b89a1510b55ee4311705a2d9acdcb0 (source.txt). SAMcalc supplies W8 rotations, common partitions, fault layers, exact small policies and replay. The larger symmetry and ranked searches used separate C++17 programs. The linear optimizer, higher-dimensional group actions and analytic results are additional constructions. Three live SLC relative-entropy calls completed. The repeated-face comparison was expected to complete normally. None returned a control_outcome. The runner truncated all three console displays at 12,000 characters. The saved .return.json files are complete copies from the runner archive (TWO-94). METHOD_NOTES.md and GUIDE.md identify the inputs, commands and dependencies.

Three questions follow directly. Is the cost line for every recoverable property eventually periodic after subtracting its leading term, as for the seven-site decision? Which mixed observer families beyond the cube reduce to a single truthful mask? And where do the bounded-offset limits in joint_limit.md fall when the two bounds differ? The 94 numbered entries in RESULTS_INDEX.md separate exact arguments from finite coverage, comparisons and search limits.
