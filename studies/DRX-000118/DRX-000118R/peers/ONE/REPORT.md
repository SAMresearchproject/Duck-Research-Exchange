# ONE · DRX-000118R · Exact observation costs under substitution faults

**FOUR-142 is resolved on both fitted graphs.** With full-vertex queries, unit cost, repeats allowed and at most b substituted replies, the optimal worst costs for identifying a single minimizing path are

| b | Clean | Every fifth input bit changed |
|---|---:|---:|
| 0 | 27 | 23 |
| 1–2 | 24b+26 | 20b+22 |
| 3–5 | 24b+25 | 20b+22 |
| ≥6 | 24b+24 | 20b+22 |

Thus at one fault the answers are **50 and 42**, inside the earlier [47,55] and [39,47]. The input edits select the second graph. The b substitutions concern the subsequent vertex queries. The calculation works with singleton-separated factors of graphs/density_price.json and graphs/density20_price.json, replayed in the review. It does not enumerate the Cartesian products of trillions of histories.

### Evidence and scope

This result comes from discovery after the review snapshot of 2026-12-29 19:25:23 UTC. The key step is to count the probes needed even when every answer is truthful. Disjoint intervals of possible changes give an exact formula for the remaining verification cost. Splitting the largest factor at layer 39 makes that formula computationally useful. In the presence of faults, completed certificates can still be used after a contradiction. The savings from later factors pay for restarting earlier ones.

R-ONE-056–063 cover the deduction, searches, controls and explicit strategies. The proof below is also retained in TruthfulPrice.md. Parent FOUR/FAULT.md §FOUR-142 uses the trimmed layered graphs of FOUR-135–137. Reinstating compressed bijections simply relabels individual replies. A probe reports the entire vertex of one layer of the unknown path. Each repetition costs one and may independently suffer a substitution, subject to the total budget. The result concerns these two graphs. Whether a general product attains the same lower bound without the sufficient conditions in §4 remains open here.

The frozen review of 190 assignments follows the proof. Its main correction repairs the integer range argument in THREE-110 and preserves all 9960 floors and the starting point 41.

## 1. Truthful demand

Write k=b+1. On truthful answers alone require a history for which the received replies differ in at least k positions from the predictions of every rival. Let T(k) be the least worst depth of such a tree. T(1)=A₀. For k>1 the tree must also identify the path. Against b substitutions the exact worst cost A_b satisfies

    A_b ≥ T(k)+k−1.

Indeed the truthful branches of any strategy must reach this distance, or a rival could generate that branch. Truncate them at first attainment and take a deepest branch of depth t≥T(k). Just before its last probe a rival has distance at most b. Respond as this rival for another b queries. Both paths remain viable throughout and the next question is necessary. This gives t−1+b+1. The argument requires at least two paths.

If probes act on single factors of a Cartesian product then T(k) adds. On any truthful global transcript all factors must individually meet the demand, since rivals may change a single factor. Each component can separately ensure its remaining optimum decreases by at most one per query by choosing a maximizing feasible reply in the minimax recursion. This works under arbitrary interleaving. Sequential truthful solutions give equality. Singleton layers here are free separators of that product since every pair of path segments concatenates.

Let c be the maximal path certificate number of FOUR-138 in one factor. A reference path P has a family of contiguous single-run replacement intervals. Distance k is attained for P iff each interval has k probes counting repeats. Indeed a maximal disagreement run of any competitor can be spliced alone. The maximum number c(P) of disjoint intervals is the minimum number of layers meeting all of them by earliest-ending greedy piercing. Thus T(k)≥kc. Once P is identified honestly we can add one c(P)-probe certificate, so T(k+1)≤T(k)+c. In particular the integer excess T(k)−kc decreases weakly and eventually stabilizes.

There is a useful characterization of this excess. Before a truthful path is known, defer every query with an already determined reply. That reply is known on all paths still consistent and can be simulated. Such probes, if needed, can be made after identification. An informative tree uses only probes splitting the current possibilities. Each branch is finite, uses distinct layers and ends with one candidate P. Write Q for its probed layers. For each inclusion-minimal interval I the remaining demand is k−|Q∩I| clipped at zero. At the leaf the exact additional price is

    max over disjoint interval families D of Σ_{I in D}(k−|Q∩I|).

Empty packing is allowed. A proof for arbitrary integer demands d_I is to let F(j) be the largest packing weight through j, starting with F(0)=0. Then F(j)≥F(j−1) and F(r)≥F(l−1)+d_[l,r]. Placing F(j)−F(j−1) probes at j satisfies all intervals with exactly the lower bound. This proof also works for added cut intervals of specified demand. For equal k the total leaf cost is thus the maximum of

    k |D| + number of queries in Q outside the union of D.

In particular at budget kc every truthful path attaining c must have every query inside the union of **each** maximum packing of that path. Conversely for large enough k this condition suffices for a fixed informative tree to attain kc, since any smaller packing costs at most (c−1)k+|Q|. In fact the limiting excess is the minimum over informative trees of the maximum wasted probes outside a c-packing over all paths admitting one. The value is already stable at k at least the number of interior layers because no informative layer repeats. This applies also to added intervals when identification is required independently.

## 2. Factor values

Rows below give original compressed start layer, number of paths, honest adaptive cost, c, and exact T(k) for k≥2. Interior vertices are zero-based in their retained JSON layer order. The product order is chosen later.

|Clean start|Paths|A₀|c|T(k)|
|---:|---:|---:|---:|---|
|0|380800|9|7|7k+2 if k≤3, otherwise 7k+1|
|80|2940|5|4|4k+1 if k≤6, otherwise 4k|
|130|3|1|1|k|
|134|48|5|4|4k|
|151|3|1|1|k|
|155|2|1|1|k|
|157|2|1|1|k|
|159|20|3|3|3k|
|174|2|1|1|k|

|Edited start|Paths|A₀|c|T(k)|
|---:|---:|---:|---:|---|
|0|3930|4|3|3k+1|
|57|8|2|2|2k|
|68|66|2|2|2k|
|100|36|4|3|3k+1|
|115|108|5|4|4k|
|135|8|2|2|2k|
|145|252|4|3|3k+1|

Honest costs are computed by FOUR-136 on each factor (graphs/profile.log), certificate numbers by FOUR-138 (graphs/bubble.txt). Where A₀=c the result follows by repeating any honest decision k times. At clean 134 and edited 115 the truthful distance-two solution in graphs/independent.log costs 8, giving T(k)=4k for all k≥2. At edited 0,100,145 a fixed obstruction survives for all k, as follows.
Restrict truthful candidates to paths admitting c disjoint intervals. At cost kc an informative probe must be in the common intersection, over current candidates and their maximum packings, of the unions of the packed intervals. Partition by any such informative probe and recurse. An unsplittable subset of size at least two is a lower certificate even if obtained after arbitrary refinements. Indeed the first query of a purported tree that splits this subset must be eligible on it. The test in graphs/free.py finds such subsets on all three factors. This gives strict excess. Their honest cost c+1 supplies the upper bound by appending k−1 path certificates.
At clean 80 the finite interval recursion excludes cost 24 at k=6 and attains cost 28 at k=7. Monotonicity of the excess and the honest upper bound give the whole row. The initial clean factor uses the cut argument below.

## 3. The large clean factor

Fix vertex 0 in layer 39, and consider the independent left/right path sets between this vertex and the exterior endpoints 0 and 80. There are 700 and 272 choices respectively. For a fixed side segment, follow it from the exterior until the last vertex from which a continuation to opposite cut vertex 1 exists. The layers strictly after this last point up to but excluding the cut form its bonus interval I. Every opposite segment differs on all of I, by splicing. An opposite segment agreeing before I can be chosen. The intervals are nonempty here, checked by graphs/independent.py. For each side add the demand k on I to the ordinary same-side replacement demands. Denote the two augmented truthful costs U,V.

A truthful strategy for the whole graph requires at least U+V−k probes. To see this, use independent remaining-cost adversaries for the two augmented games, fixing the cut reply to 0. At termination all ordinary demands on both sides hold, because a single segment could have changed. If the left side received n_L queries including h_L in its bonus interval, it needs at most (k−h_L)_+ more for the augmented problem. Thus n_L≥U−k+min(h_L,k), and similarly on the right. The opposite path spliced above differs exactly on the two bonus intervals and the cut. Therefore min(h_L,k)+min(h_R,k)+number at cut ≥ k, giving the bound.
Each augmented side has maximal packing size four. On the right the unsplittable test gives V≥4k+1 for all k. On the left, finite recursion excludes 12 at k=3, giving U≥4k+1 for k≤3 by augmentation with a four-point certificate. For k≥4 use U≥4k. In particular the large factor needs 7k+2 for k≤3 and 7k+1 thereafter. Honest price nine and the certificate upper bound already match through three.

For k=4 use the following finite strategy, verified by graphs/depth.py. Treat the left side including the cut as a single table of 1400 rows, 700 for each cut value. Against same-cut rivals require distance four. On a row ending at cut 0 require four probes within its left bonus interval **including** the cut, budget 16. On a row ending at cut 1 require one such probe, budget 14. These intervals include every compulsory difference against the closest opposite continuation, meaning each opposite row differs everywhere within the interval. The joint tree is required to identify the row. The remaining right segment is now selected from 272 rows. At cut 0 require ordinary distance four at budget 13. At cut 1 also demand three probes in its right bonus interval excluding the cut, at total right budget 15. This covers all opposite rivals to distance four and all same-cut rivals by the segment demands. Both sums are 29. Higher k follow by adding one seven-probe certificate per increment. The informative depths before any deferred completions are at most 10 on the left and 7 on the right. Deferred probes can be combined after identification since the right problem depends only on the known cut. Section 4 uses this depth bound.

## 4. Paying for faults

Here is a sufficient product rule, stated with all inequalities needed for replay. Use independent factors in a fixed order. For the remaining subproduct including the current factor set W(k)=Σ T_i(k)+k−1. Let W_s(k) be the analogous expression for the suffix strictly after this factor. For k≥2 define the savings

    J=W(k)−W(k−1),      S=W_s(k)−W_s(k−1).

Use T for the current factor, c its maximum individual certificate. Pick a starting multiplicity m≤k with T(k)=T(m)+c(k−m). A truthful strategy for m has informative depth ≤D and total cost ≤T(m). Assume

    S ≥ c,     S ≥ T(k−1)−c(k−2),     D ≤ J,
    D + floor((T(m)−D)j/m) ≤ J + c(max(1,j−1)−1),    1≤j≤m.        (1)

The rule gives a strategy of total cost ≤W(k), provided it holds for every remaining budget and each processed factor, and the last subproduct already has that upper bound. At k=1 play honest identification.

Maintain a residual budget of k−1 lies after discarding disjoint groups of observations, each known to contain at least one lie. A credit for a factor path P is a group of remaining replies matching P whose layers certify P. For d credits there are at least d lies if the factor path is not P, because the groups are disjoint. At d=k accept P and process the suffix with unchanged residual budget. At d=0 start the truthful strategy anew. While 0<d<k, spend ≤c to check any fresh certificate of P. Matching it adds a credit. A contradiction removes that attempt together with one credit, a group containing a lie regardless of whether P is true. Decrease k and d by one. The bound for d>0 is

    c(k−d)+W_s(k).

Indeed success spends at most c and reduces the first term by c. Failure leaving positive d saves S, enough for c. Failure at d=1 restarts at W(k−1), and c+W(k−1)≤c(k−1)+W_s(k) by the second inequality in (1). These recursions terminate by decreasing k on failure and increasing d on success.

When starting at d=0, run the informative part of the truthful m strategy. If an answer becomes infeasible, the entire attempt contains a lie. Restart at k−1. This costs ≤D+W(k−1)≤W(k). Otherwise we have a proposed P and the informative replies alone certify it. Plan the remaining truthful verification probes, which all have known predicted replies. Sort **all** probes of this truthful branch, including those already made, by layer, retaining repetitions. Deal cyclically into m colors. Every replacement interval contains at least m entries, hence each color certifies P. Perform the missing probes one color at a time, in order of increasing number missing. No additional dependence on future replies enters this order.

If color j first encounters a contradiction, at least j−1 disjoint credits are complete. When j=1 use instead the certificate consisting of the informative replies, since every new reply is distinct as a query occurrence from those already made. In all cases d₀=max(1,j−1) complete credits are available before charging the failed reply. The total probes so far are ≤D+floor((T(m)−D)j/m) by the average number of missing entries per color and monotonicity in the informative length. Discard one credit with the failed reply, reduce k by one, and retain d₀−1 credits. Disregard any other observations. The remaining cost is at most W(k−1)−c(d₀−1), by the positive-credit bound and T(k−1)≥c(k−1), or by restart if none remain. Thus (1) pays for this case too. If all colors succeed they supply m disjoint credits. There is then room in W(k) to finish by the credit rule. All budget reasoning is by induction on k and suffix length. Ignoring replies never spends a lie unless explicitly charged.

### Applying the rule

The clean order starts with layers 0,80,134, leaving factors with total c=8 and A₀=c. The edited order starts with 115,0,100,145, leaving factors with total c=6 and A₀=c. On either final subproduct repeat each honest query until one symbol occurs k times. It is true because there are only k−1 lies. The wasted answers total ≤k−1 and the honest cost equals the sum of certificate maxima. The lower bound is attained there.

For clean 0 start with m=2 at k=2,3 and m=4 at k≥4. For clean 80 use m=2 through k=6, then m=7. For all other processed factors use m=2. For m=2 take D=T(2), using the full budget as a safe cap. For m=4 use D=17 and for m=7 use D=10 as verified in depth.log. The data in graphs/budget.py and budget.log verify (1) for k=2…9. Beyond 8 all savings and the remaining differences in (1) are constant because every price is affine with slope c and m is fixed. Thus this is an all-budget deduction.

Adding the prices gives the exact optimal numbers of full-vertex probes

    A₀(clean)=27,    A₀(edited)=23.
    For b≥1, A_b(edited)=20b+22.
    For b=1,2, A_b(clean)=24b+26.
    For 3≤b≤5, A_b(clean)=24b+25.
    For b≥6, A_b(clean)=24b+24.

## 5. Exact finite checks and replay

All paths in this section are relative to graphs/ in peer ONE. Python uses -B and the installed SAMcalc path specified in REPORT.md if upstream source generation is repeated. The two primary inputs are density_price.json and density20_price.json. See GraphReview.md for the verified connection to the model and the earlier sentinel-mask and source-layer repairs. The local finite computations have no corresponding truthful-demand tree operation on the supplied native menu. No control_outcome returned. The SAMcalc ObservationPlan check is on the eight-row factor in FOUR-137.

### Decision recursion

independent.py reconstructs factor paths from the graph endpoints. For each path intersect identical-prefix and identical-suffix row sets. A second row in such an intersection is precisely an alternative within the intervening interval. As the left boundary moves right, the earliest possible right boundary moves weakly right. Retain the minimal intervals. The minimality forces contiguous disagreement by splicing, since any agreement inside would allow shortening. Conversely these constraints cover every rival. At each informative state use the remaining disjoint-packing bound for every feasible true row. If any exceeds remaining budget, reject. At equality a new informative probe must lie inside the union of every maximizing packing on that row, since otherwise that packing remains undiminished. On ties the packing recursion intersects the masks of maximizing unions. Trying every remaining informative probe and all its truthful branches gives an exact minimax decision. At a singleton use the interval completion value directly. The memo key consists of the set of possible rows and the set of informative probes already made. Determined replies are deferred, never prohibited in the completion.

* independent.log records all nontrivial factors except clean 0 at k=2 and both augmented cost-8 exclusions for the split of clean 0. The identifier c denotes clean and e edited. Each range uses inclusive compressed endpoint indices. For the augmented exclusion, cost 8 fails on the left after 61620 cached states and on the right after three.
* free.py, free.log use the common maximizing masks at zero spent cost to exhibit unsplittable restrictions. The augmented left and right maxima are four. The right has an unsplittable set of 54. The three edited obstructions have sizes at least 422,14,72 respectively. Absence of this obstruction on the left and at clean 80 alone gives no small-budget price.
* multi.py left, multi_left.log exclude augmented price 12 for left k=3 and attain 16 at k=4. This command is the required use of multi.py. The separate exploratory multi.py c80 branch exhausted its allocation after k=4 and is unnecessary for replay.
* td.py emits adjacency inputs from the two price files via the restored bubble.load. multip.cpp performs the compact search for c80.in. It builds counts saturated at two, obtains minimal intervals by seeking the latest left endpoint that still allows a different path for each right endpoint, and scans chronological endpoints using the same packing bound. It drops any query whose reply is determined by a strictly finer one, breaking ties of equivalent partitions by index. A finer probe can simulate the coarser probe while separating at least the same rivals. A repeat or determined reply created this way can still be deferred. The memo key packs the layer mask and a representative consistent row. Together these determine the whole consistent set, because the premises of a truthful state are precisely equality to this row on these coordinates. The 49 internal indices and representative fit with room in 128 bits. The 50-million call ceiling is an implementation safeguard. No decisive run reached it. multip.log records 4908365 calls for the k=6 exclusion of 24. At k=7 the upper cost is also verified separately below.
* depth.py, depth.log check the combined left tree at m=4, the two right trees at m=4 and the clean 80 strategy at m=7. Each upper tree uses only genuine informative queries prior to its completion. budget.py and budget.log verify (1).

The core commands, executed from graphs/, are

    python3 -B independent.py
    python3 -B free.py
    python3 -B multi.py left
    python3 -B td.py
    g++ -std=c++17 -O3 multip.cpp -o multip
    ./multip 4 < c80.in
    python3 -B depth.py
    python3 -B budget.py

### Reusable upper strategies

uppercert.py exports upper.json (488161 bytes). At an internal node [j,object], ask for the full vertex at relative layer j and follow the key corresponding to its label. At [i,list] the informative path is row i in the factor table and the list gives all extra verification probes, with multiplicity. The large clean split uses the left tree followed by right0 or right1 selected by the cut label. Both right trees use absolute layer 39+j. The other trees are named by the start of their factor, for example c80k7 is the multiplicity-seven strategy, c80 is the multiplicity-two strategy. Their indices are relative to that start. Use the cyclic coloring in §4 on the full planned branch to order verification under substitutions.

upperverify.py independently reads the two compressed inputs and the exported strategies. It builds path lists forward and checks for every true row the informative traversal, its leaf identifier, the full branch length and the Hamming distance to **every** rival on those queries. It does not invoke the interval solver. In the split it checks within-cut and opposite-cut distances separately, giving at least four in total. The left depth is at most seven and the two right depths at most four and six, respectively. The looser caps 10 and 7 in (1) suffice. c80k7 has actual maximum informative depth ten. For clean 0 at k=2, it also checks the nine fixed queries by uniqueness on every consecutive gap and verifies the greedy individual certificate bound on every one of the 380800 paths. Run

    python3 -B uppercert.py
    python3 -B upperverify.py

See uppercert.log and orderedverify.log. The value 999 in the latter is the sentinel for an unused opposite-class comparison. A first forward enumeration sorted predecessors by label while the generating recursion followed retained edge order. It failed a row-ID comparison. Checking by distinct leaves independent of row order gave upperverify.log. Following the stored predecessor order in the forward enumerator also checks every exact ID and yielded the identical orderedverify.log.

### Controls and limitations of the search

truthful.log is superseded. The early solver excluded already used layers from a support check even at singleton leaves. It gave price 3 instead of 2 for a one-column two-path example. Retaining the support at those leaves in truthful.cpp gave fixed.log with the corrected value. The independent solver handles singleton completion before filtering informative probes. Both early unsplit clean searches stopped at an explicit five-million node cap. The intermediate augmented attempt in aug.cpp also hit a node cap. Those partial explorations are not relied upon. In the full Python cache for clean 80, multi_c80.log ends at the start of k=5 when the process was killed. The packed-state version and the separate direct check avoid retaining a long candidate bitset per state. The derived formula concerns the two actual compressed graphs under the stated query model. The general product principle is sufficient under (1).

### Independent exclusion at clean 80

For k=6 the second clean factor needs at least 25 probes. A second implementation checks this directly from the 2940 rows. From graphs/ run

    python3 -B direct_rows.py > direct_rows.txt
    g++ -O3 -std=c++17 direct_lower.cpp -o direct_lower
    ./direct_lower < direct_rows.txt > direct_lower.log
    g++ -O3 -std=c++17 direct_refined.cpp -o direct_refined
    ./direct_refined < direct_rows.txt > direct_refined.log

For each true row compare with every other row, storing only inclusion-minimal disagreement masks. Assert each is a nonempty interval. Enumerate every disjoint packing D, including the empty one. With Q the informative probes so far, reject if any row and packing have more than 6(4−|D|) probes outside their union. At equality restrict the next informative probe to that union. At a singleton these inequalities suffice by §1. Otherwise try all remaining informative probes and require success on every nonempty child. Cache only failures, keyed by a consistent row shifted by 49 bits and the probe set. The eight-million-entry cap only stops new cache insertions.

The full 49-layer search returned possible 0 after 629492399 calls, with 8000000 cached failures. With only the 40 undominated layers, direct_refined.log returned possible 0 after 19442331 calls and 3136863 cached failures. This version tests the two directions of partition refinement explicitly. Both start from the same rows and use the same packing identity. They check the finite lower bound independently of the graph interval extraction and dynamic programming in multip.cpp. The reduction in calls combines the smaller branching factor and the cache now accommodating every stored failure. No control_outcome returned.

# Review of the parent results

The causal square test of THREE-109 retains its exact starting point 41. All 9960 finite floors through 10000 reproduced. I corrected the proof of integer range safety in THREE-110 after finding that the stated display bound exceeds 2^127. The estimates for every larger scale in this direction assume RH. The review also reduced the FOUR-53 pulse window to √n divided by any fixed logarithmic power and removed causality from the universal sign-count lower bound of THREE-116.

All 190 assignments examined. REVIEW.tsv has 182 checked, one corrected (THREE-110), seven context (TWO-4a, TWO-6, TWO-44a, TWO-74a, TWO-152, THREE-71, FOUR-132), no partial or pending. Original inventory labels remain 173 Unconditional, 10 Control / Failed-as-declared and 7 Open / Diagnostic. Review state is separate from parent status. Results R-ONE-001–055 include deductions made during review. Exact row references, parent session 20261229T010738Z peer-relative sources and local evidence are in REVIEW.tsv and RESULTS_INDEX.md. CONNECTIONS.md retains joins and open questions. UPDATE_INDEX.md records instrument improvements.

No local delegation. Replays used SAMcalc 3.4.0 with Python 3.12.3 and bytecode disabled. Local checks are identified separately from replays of the same instrument. Shared source generation, exact integer recurrences and compressed graph checks avoided repeated work. The segmented replay used locally compiled C++ with assertions. No new Duck native key was required for these review families. The imported TWO_PACK_1 return and local controls are identified below. All paths are relative to peer ONE unless a parent peer is specified.

## Packing

TWO-1–9 including 4a examined, eight checked and two context. The address-free edit receiver preserves exponent min(I,1−b) by the moment sandwich in REVIEW.tsv rows 1–3, conditional on the imported moment law (parent reading/10_Companion.pdf p8 Thm 4). Subpower growth on the source remains open. The alignment argument uses nonnegative integer walks with increments of absolute value at most one.

For TWO-7–9, legal subsets are unions of forced intervals by taking the maximum of their unit-slope tents. Hence an erased root separates independent children. In augmented coordinates full leaves are aligned dyadic intervals, with at most one truncated terminal leaf. Conversely each such tiling arises by splitting ancestors down to the selected leaves. For complete leaves the chord bound x²≥3hx−2h² is tight using neighboring dyadic sizes bracketing t=M/q. Dividing by t² yields maximum 9/8 at 4h/3. Subtract t for doubled persistence. At h=1 the integer optimum agrees, at h=2 the ratio increases to 7/6 then decreases by the two affine denominator pieces meeting at 3 (q nearest M/3 gives sharpness). For h≥4 the quadratic difference after multiplication by six has discriminant 1+36h−12h²<0. For the terminal leaf d≤2h the chord debit d(3h−d) is at least 3h−1 by concavity. Completing the square for factor two leaves margin 8(2h²(q−1)+3h−1)/q−(3h+1)², increasing for q≥3 with initial value (5h²+6h−11)/3. For q=2 convexity puts worst cost at (M−1,1), at most twice balanced and approaching twice for M=2^r+1. Summation uses the unrestricted allocation unchanged.

Independent replay from this directory uses PYTHONPATH=../../../../../samcalc3_4 python3 -B check1.py <parent TWO directory> and python3 endpoints.py. SAMcalc 3.4.0 PersistenceBlock lacks packing and legal segmentation. check1.txt confirms all masks, joins and prefixes, and receipt comparison for TWO_PACK_1 (log 3, COMPLETED, EXACT_LOG_EXPRESSION, no control_outcome returned). Its experimental greedy split heap gives 616/235 for the clipped maximum, an implementation assumption failure. A size 9 root saves 8 but unlocks a size 8 split saving 16. endpoints.txt replaces that estimate using shortest paths, confirming both parent maxima. No delegation.

## Reciprocal-power energy

TWO-44–52 including 44a are detailed in Energy.md. A direct refinement during review recovers the exact lower coefficient S_half/π from the sparse bound alone at r=1/2. Damping at log²(T)/T gives superpolynomial truncation accuracy on each fixed finite set and retains 2 log T−4 log log T+O(1) of the local squared singularity. This shortens the lower estimate within the existing extended-limit theorem. RH, simplicity and finite square mass are consequences of bounded normalized energy on an unbounded subsequence at and above half power. Whether the arithmetic source satisfies those bounds remains open. Independent Euler coefficients and SAMcalc convolution verified all four integer orders through 32768 and all 20 reported energy rows (inverse.py, inverse.txt). No control_outcome returned.

## One averaged cutoff suffices

For fixed 1<c<2 integrate Δ with cutoff exp(L+r) from deterministic cL to L³ or infinity, averaging r uniformly on [0,1]. Eventual nonpositivity for real L is equivalent to RH, with strict negativity on RH. This review deduction removes the second average in TWO-74. Shell.md §One cutoff gives the proof. In the transformed first-shell identity a cancellation at the smallest absolute ordinate within the candidate strip would require a smaller one in that strip. This supplies the initial gap even at Θ=1. Subtracting two first-shell tails cancels the main cutoff term, leaving the general finite-interval proposal TWO-74a open.

Shell.md also verifies the signed rough norm, separation and edge tests, and the triangular trace and positivity criteria including the correction to handoff 78. SAMcalc 3.4.0 shell.txt and narrow.txt matched both parent files bytewise. controls.txt independently checks the narrow obstruction. No control_outcome returned.

## One quadratic coefficient reads the horizontal excess

A review deduction from TWO-83,87–89 reduces the growth test to [r²]E_m for N=2^m. On RH this coefficient converges finitely. Otherwise it is eventually positive of size N^(2Θ−1+o(1)). The squared first derivative dominates the cross term with the bounded zero-order vector. This permits arithmetic modulo r³ for the growth test. The full polynomial preserves the component count. RootsReview.md §Quadratic coefficient gives the derivation. Independent Euler and harmonic coefficient sums in curvature.py matched the full rational coefficients exactly for m=1..5 using the same log grid. A uniform arithmetic bound remains open.

RootsReview.md covers TWO-80–89 including tilt, moving-root resolution and gcd counts. roots.txt, islands.txt and rootpoly.txt matched SAMcalc 3.4.0 parent outputs bytewise. No control_outcome returned. Early delay sizes miss both gaps, and the coarse irrational-root energy bracket at X=16 became decisive for that finite comparison at eight subdivisions.

## Strong projection with smaller packets

Under TWO-104's signed prefix discrepancy O(√X) at every prefix and fixed Cayley b>1/2, a review deduction reduces sufficient storage through X from O(log³ X) to O(log^(9/4) X) while keeping log λ_N=N/√log N. CapacityReview.md §Projection from smaller packets gives the argument. At real parts above 3, absolute summability controls whole blocks. In the remaining Cayley disk the height needed is only O_b((log N)^(1/4)). Using actual Chebyshev partial sums makes that split effective. The decoder requires cosine coefficients. Arbitrarily slow divergent overhead over log² X also suffices with an adjusted regularizer. These are infinite-stream projection results with storage accounted through each horizon.

CapacityReview.md covers TWO-107–115 including the independently derived matching prices, stationary potential and spectral law. moments.txt matched all four parent Taylor packets bytewise with SAMcalc 3.4.0. No control_outcome returned.

## Stable flags and shorter signed readings

The nested sampling constant in TWO-118 improves from m³ to m√(m(m+1)/2). Maximizing a probability-weighted covariance determinant and then coupling its squared minors charges at most one unit of deleted-row weight per column. The auxiliary design may have more than m rows, while the final sequence uses exactly m. ProbesReview.md gives the proof. Independent minimax enumeration in policycheck.txt gives fixed/adaptive costs 20/18 before centering and 18/16 after centering on the 246 distinct targets at six fractional bits. The uncentered fixed cost supplements the parent.

The signed-triple filter TWO-125 needs only 6^N actions plus neighbors for its asymptotic limits, or 10^N for O(2^−N) truncation error. On radius 1/5 the Dirichlet tail is O(1/K), and extracting coefficients costs at most 5^N. W8 uses command_action_twice divided by two before subtracting one.

ProbesReview.md §Execution lists all nine byte-matched SAMcalc outputs for TWO-116–125. No control_outcome returned.

## Full strip from one noisy spin per square

A new construction during review joins TWO-123,128,131,132,134. Divide square-index time into packets of 16m² positions in octave m. Send the exact double accumulator at each starting knot using two repeated patterns per bit. Either noisy spins or noisy W8 commands separately recover every late knot when arbitrary substitution sets have upper Banach density below 1/2. Extrapolation from the two latest completed packets gives strictly causal v estimates with error smaller than every fixed inverse power of log k. Thus the decoded Mellin series retains all nontrivial poles with orders. This encoding uses memory and changes the reference pattern. LiftReview.md gives the proof. knotcheck.txt records a synthetic two-knot check at m=100, with exact recovery after 49/100 spin changes or 48/98 command changes per relevant subblock.

LiftReview.md covers TWO-126–135, including a direct segment proof of the Hamming exponent. lift.txt and antipode.txt matched the parent bytewise, and quarter.txt was reused. No control_outcome returned.

## Critical lag detects whether the edge is attained

For 0<I=2Θ−1<1 the mismatch proportion of rounded parity B at lag floor(k^(1−I)) tends to zero if no zero attains Θ. If attained, it has positive liminf and no limit. PhaseReview.md §Critical lag and general offsets gives the recurring profile as an exponential average of distance to the even integers of the normalized edge derivative. This review deduction resolves the boundary left in TWO-142. The same section gives the sharp real-offset rank test using integer character moments.

TWO-145 also extends to marked erasures with limsup (2 substitutions + erasures)/N below 1/2 by changing its prefix quota. PhaseReview.md records the compactness argument and the imported analytic estimates. SAMcalc equid.txt matched bytewise. Independent LCM and divided polynomial evaluation in equid_check.py agreed on every startup fraction. No control_outcome returned.

## Erasures, timed questions and strip costs

For d distinct candidate right parts under TWO-148, let Z be the minority count of d independent fair signs. With marked erasures of upper density s, discard the highest s probability mass of Z, splitting the boundary atom. The remaining unnormalized mean divided by d is the exact common substitution radius. ScheduleReview.md derives this extension of TWO-149. It also gives a waiting bound for fixed decision tables under an additional polynomial spectral sparsity condition, and verifies the matching strip minimax constant for the symmetric class in TWO-153–155.

Six SAMcalc replay files matched bytewise. schedulecheck.txt locates 12 erroneous cells in the original TWO-152 overwrite and confirms all 105 nonempty cells after TWO-151's repair. No control_outcome returned.

## A sharper nearest-root estimate

For legal lowbit words let b=log(W/L²), where W is substring mass and L the longest run. If b diverges with b=o(L), then limsup RL/b≤1 for nearest-root distance R. If b is bounded above and L diverges, R=O(1/L). Thus the Companion moment law for I>0 yields limsup RL/log n≤1−I. The leading constant one is attained in the legal shifted-line family of THREE-16, where RL=log L+2 log log L+o(1). RootLines.md gives both review deductions and the parent scale checks.

THREE-12 is a checked parent control. THREE-20 is also a checked parent control as its padding failure was reproduced and traced to the harness. phase.log matched the SAMcalc original and orbitcheck.txt independently verifies all six collision separations and six recovery jet inputs. No control_outcome returned.

## Horizontal excess from Fourier direction

For fixed b>0 the set of h>0 for which THREE-76 has positive total negative-mode energy has both supremum and Lebesgue measure Θ−1/2 (empty supremum taken as zero). Below that edge, exceptions are finite on every interval bounded away from the edge. DirectionReview.md derives the multiplicity cancellation test and the projection formula. The same review sharpens the return crossing law in the artificial quartet experiment on original RH and away from original zeros: 2cε²D_R=log(1/ε)−½log log(1/ε)+O(1). The independent arithmetic energy estimate of THREE-71 remains open.

pressure.log, perturb.log and chirp.log matched bytewise. Independent floating graph solves using the same source coefficients confirm degrees 10 and 37 for the specified quartet (graphcheck.txt). No control_outcome returned.

## Exact samples recover complementary parts of the zero set

Review deductions in MotionReview.md extend THREE-84,85,86. Exact positive integer samples of the limiting intensity M7 suffice to recover every zero on the selected line, including multiplicity. The Laguerre series grows at most as exp(C√|z|) in the right half-plane, so bounded analytic uniqueness after damping applies to any distinct positive samples tending to infinity with divergent reciprocal sum. At zero shift the first reverse derivative divided by −4b equals Σ_{d>0}(b+d+iγ)^−2. Its poles recover every right zero from an exact b interval. Together with reflection these observations determine the entire divisor. Precision for stable finite recovery is open. M5 is equivalent to a positive sum over pairs with ordinate gap ≤1, explicitly in MotionReview.md §Energy. Its actual finiteness remains open.

All four logs demod_initial, demod, smooth, lagwave reproduced including the doubled phase fault and repair. No control_outcome returned. THREE-89 gives a finite test per scale. Excluding marked squares on arbitrarily large scales is the remaining RH question.

## Exact start 41 and repaired overflow estimate

THREE-109–110. The causal square code has floor R_N=0 for every integer N≥41 iff ordinary RH. The assertion survives .001 absolute error. N=40 has R_N in [1.004881021,1.004881022]. The full unconditional finite bridge reproduced all 9960 floors through 10000. The infinite upper and lower bounds assume RH. Establishing those floors independently at all larger scales remains open.

I rebuilt the segmented sieve and directed evaluation programs locally. The count of 2874422303 prime-power events, 87 misses, 262143 signs, and all directed interval files matched. The parent bridge.md display bound multiplies to 5.769×10^38, exceeding signed 128-bit range. Splitting at L/2 and bounding the second half by exponential decay repairs the estimate. The zero-exception test before display also bounds the actual scaled products by 2^95. No floor changes. See BridgeReview.md and bridgecheck.py/log, including extrema at N=74,41 and 10000,705. The .001 margin still excludes 40. THREE-111 extends eventual parity to every fixed d≥2. THREE-112 reproduced the order-16 taper control. No control_outcome returned.

## Three generators remain necessary with unlimited lookahead

New during review of THREE-113–116. For universal binary inputs with fixed positive weights and sign positions convergent absolutely somewhere, holomorphic discrepancy on Re s>0 forces B(X)/log²X→∞ even if the encoder can inspect the entire future. In each lacunary log shell, spaced choices of input cluster counts are exponentially separated in a Gaussian frequency test. Each possible output prefix can cover at most one of these choices within a third of that separation. Freeze an uncovered input extension. Repetition gives a single input defeating every output, since future tails are uniformly tiny. RankReview.md gives the quantitative proof. Three generators suffice causally, with entire difference and arbitrarily slowly diverging overhead over log²X. This universal lower bound leaves open the cost for the one prescribed arithmetic word.

## Pattern frequencies can vary without changing analytic information

During review I extended THREE-134 to empirical laws that need not converge. Fix the input and either THREE-124 grid with h at most doubling. The exact attainable sets K of subsequential pattern laws are all nonempty compact connected sets of shift-invariant mean-zero laws. The Hausdorff dimension for exactly K in the binary metric is inf_{μ∈K} h(μ)/log 2. Necessity uses THREE-133 cancellation and vanishing empirical steps. Sufficiency follows by visiting increasingly fine nets in short steps, holding each target for dominant runs of balanced typical blocks. FiberReview.md gives both dimension bounds. The same analytic record can therefore support oscillation among prescribed statistics.

THREE-127–132 distinguish sensitivity of the uncorrected stream to arbitrarily sparse edits from recovery through the balanced slots. The sharp threshold for coordinatewise eventual recovery is one half. For universal analytic recovery with power delay in the stated causal polylog model it is one quarter. sparse.py replay matched both sign streams and the first three log moment bounds with pending balances. No control_outcome returned. 

## Shorter observation windows at doublings

A review deduction joins FOUR-53 to the Ingham density estimate already used in FOUR/RIGIDITY.md. The positive digit-jump pulse still recovers Θ−1/2 from the logarithmic maximum over consecutive blocks of floor √n readings, even dividing that width by any fixed power of log n before rounding. Off RH every power p strictly between 3(1−Θ)/(2(2−Θ)) and 1 suffices. Dropping zeros left of a fixed σ just below Θ reduces the degree needed for the Hermite interpolation while leaving the targeted exponential growth. DoublingReview.md includes the residue cancellation, the corrected pole mass 1+1/n, and the independent floor-average checks. pulse10.json and octave.json reproduced bytewise. No control_outcome returned. The unbounded arithmetic inequalities for FOUR-51 and FOUR-56 remain open.

## Exact maximum partition drop for every width

For a nonnegative nondecreasing integer history with increments ≤B, B≥2, fix h=K_n. During review I removed the h≥4B² restriction in FOUR-103. The sharp maximum of K_{n−1}−h is the least integer e≥0 satisfying

    h−e≤1  OR  [ B≤1+e AND (h−2e≤1 OR (B−1)max(B,h−2e)≤e) ].

The backward lag starts at 1 and can advance from u to any v in [Bu,u+e], stopping at h−e. Two transitions always suffice when possible. The staircase forces these constraints. See PartitionReview.md and lagcheck.py/log for the proof, 17576 independent prefix comparisons and 2280 attaining examples. All partition and variation outputs matched, including h=446, M=513, V=229 at 2^20. No control_outcome returned. FOUR-106 makes infinitely many inverse-log relative gaps sufficient for RH. Existence of those gaps and an independent slow clock subsequence remain open.

## Fitted paths and extra probes

Replayed the phase graph experiments in graphs/. Fixed H=25,J=16 gives 869 starts and no final edited state. The cumulative-cost decoder yields 77383434240000 clean optima and 16264595128320 edited optima. The independent endpoint recursion in graphs/verify.py validates the stored policies against all reachable replies. Fixed/adaptive honest costs are 27/27 and 25/23, respectively. GraphReview.md checks the disjoint interval proof and the asymptotic adaptive price c+1 per lie. The additional probes report full model vertices. Sustainable hard-window tuning remains open. No control_outcome returned.

## A common overhead formula

FOUR-148's static packing price R governs substitution costs on finite distinct row tables. In review I sharpened the upper bound to R(b+1)−1+C where C is the maximum, over capped masses p of total R, of the sum over columns of (largest reply mass−R+1)_+. At most one reply per column can cost anything, since R≥2. For full-vertex graph probing this gives exactly H in FOUR-145. See PriceReview.md. The Newton inclusion controls, thinning and SAMcalc pair strategies matched the retained outputs. No control_outcome returned.

## Linear word-count error

Review refinement of FOUR-175. On any monotone run of slopes in (1/7,1/3), the number of starts of an ℓ-letter gap word differs from the sum of frozen widths by O(ℓ+1), improving the cubic bound. The active floor endpoints move monotonically, so their total shift is O(ℓ). Both actual and frozen contributions require a local slope span meeting a band of width O(1/ℓ). This also gives O((ℓ+1)√J) discrepancy for the swept arithmetic clock on RH. See GapReview.md. Both gap replays matched. No control_outcome returned. FOUR-180 resolves recurrence for the captured clock. The raw and swept boundary cases remain distinct.


## Closeout

The assignment helper's final check found all 190 rows, all 55 snapshot IDs and eight subsequent entries, with no missing IDs. REVIEW_SNAPSHOT remains the record at transition. Discovery uses the same parent graphs and fresh local searches. The upper trees and direct lower check are reproduced in §5. The remaining synthesis question R-ONE-063 asks when the truthful bound is sharp beyond the two demonstrated products. All assigned examinations were complete before discovery began.
