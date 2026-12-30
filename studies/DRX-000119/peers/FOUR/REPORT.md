# FOUR · Waiting to connect sites saves a linear number of observations

**The largest possible penalty for joining every site first is Θ(n).** The open question in DRX-000117/ONE-25a has an exact separation. For every n≥52 the construction below saves n/10+O(1) readings. At 402 sites the optimal reader uses **485** readings. The best reader that starts with a spanning tree needs **523**.

FOUR-023 gives the exact saving at every intermediate budget. In this example 76 delayed connections suffice for the full 38-reading saving, and fewer cannot achieve it.

A second discovery in FOUR-025–035 identifies the limit of projection ranks as predictors of observation cost. At one error they determine the optimal strategy structure whenever all projection sizes are powers of the alphabet size with matroid exponents. Decoding symbols still uses the table. At every larger budget tables with identical ranks and fixed prices can have linearly different adaptive prices. Six probes over eleven symbols give the smallest example studied here, with exact two-error prices 7 and 8.

**If every assignment to any m−3 columns extends to exactly one row, two integers determine the adaptive cost at every error budget.** They are the number of columns m≥6 and the largest number J of rows exactly two changes away from a single proposed word. The two six-probe tables above tie at three substitutions with cost 11, then separate again at four with costs 13 and 14. For the complete formula go directly to FOUR-072–073. FOUR-066,071,074 give 285,000 sampled executions of successive strategies. The derivation includes nonlinear tables.

For one substitution in repeatable group-ratio readings on connected simple graphs, the smallest separation is at nine sites. Exactly twelve connected graphs there have optimal depths 12 versus 13. See FOUR-039–041 for a short witness, an exhaustive census and independent replays.

The difference comes from choosing the role of the auxiliary sites after a consistency check. When the main loop agrees, these sites need only local measurements. When it disagrees, they become a common reference path. One comparison then decides whether to search the long return. A reader committed to an early spanning tree must either pay for many parallel connections on the clean branch or face many individual possibilities on the repair branch.

### Evidence guide

All unqualified artifact paths are relative to Run 119, peers/FOUR. Run-qualified parent paths are in CONNECTIONS.md. The numbered results follow the mathematical argument, with earlier versions retained for comparison. RESULTS_INDEX.md lists them in numerical order.

- For the cost of committing early, start at FOUR-021–024. FOUR-036 checks actual noncommuting replies, FOUR-039–041 and FOUR-049–050 cover graphs through ten sites, FOUR-047 treats sparse graphs, and FOUR-051 bounds the saving on every graph.
- For one-error readers that use only projection ranks to plan, see FOUR-025,037,042–046. For the scope of the graphic result without a group law see FOUR-053–055.
- For multiple errors see FOUR-027–035 for the geometry, FOUR-057–064 for the extreme cases, and FOUR-067–074 for the full answer.

## FOUR-021 · Count crossings regardless of route

Use the observation model of FOUR-018 below: unrestricted finite group site values in any nontrivial group, repeatable unit-cost edge ratios, one arbitrary substitution, full relative reconstruction. Let A and T be the unrestricted and tree-first worst-case depths. Set n=5k+2+r with k≥10, 0≤r≤4, and L=k+3+r.

Use two parallel rows v₀,…,v_{k−1} and c₀,…,c_{k−1}, each connected by ordinary edges in order. At every column connect v_i and c_i by two length-two paths via distinct private a_i,b_i. Close the top row from v_{k−1} to v₀ via a private L-edge return. There is no lower return. These are all the edges. Then

    A = n+L,       T = n+k+floor(L/2),
    T−A = k−ceil(L/2).

For arbitrary n≥52 take k=floor((n−2)/5). This improves the earlier coefficient 1/12 in FOUR-018 to 1/10. A repeated spanning tree and one tiebreak always cost at most 2(n−1)+1, while at least n−1 joins are necessary. FOUR-051 improves this upper bound. The largest penalty lies between n/10+O(1) and n/3+O(log n). Its sharp coefficient is open.

### Readers

Use the deferred strategy of FOUR-018. First read the top loop. On agreement read each square locally. On disagreement connect the bottom row through v₀,a₀,c₀, join a_i to c_i for i>0 and b_i to v_i for all i. Then a_{k−1} to v_{k−1} tests the whole return. Either spend L−1 rechecks there, or bisect the top edges using the prefix tests from a_i to v_i. The overhead over n−1 joins is at most max(k+4,L+1)=L+1.

For tree-first use m=floor(L/2)−1 consecutive lower links, exactly as specified in FOUR-018. Top edges are now single edges, so bisection requires no last within-arm recheck. The cost after a clean first loop remains at most k+m+2 slots, and the first-discrepancy cost is at most max(2+ceil(log₂(m+1)), k−m+L−1) slots. This gives the upper bounds.

### Lower bounds

Every private length-two link costs at least two occurrences on the clean identity transcript. Otherwise an internal site is disconnected or a bridge can hide a jump. The k−1 column boundaries each require a crossing except possibly one by connectivity. If the long return never forms part of a simple cycle, it costs at least 2(L−1) readings. Hence the clean total is at least 4k+(k−2)+2(L−1). The last useful clean retirement must leave a spare slot for a discrepancy as in FOUR-013. Thus overhead t≥k+L−1, already sufficient.

Otherwise the first simple cycle through the return crosses each column boundary exactly once. Indeed the cut of the first i columns has the return as one crossing and only two possible row edges as others (place the return interiors on the far side). Cycle parity forces one row edge. For unrestricted readers the L+1 lower bound of FOUR-018 applies unchanged: prior repeats cost slots, and unrepeated return positions require individual rechecks.

For a tree-first reader call a column boundary good if exactly one occurrence crosses there, **on either row**. Count g good boundaries and h return positions with prior repeats. The clean cost is at least

    4k + (k−1) + L + (k−1−g) + h.

Each nongood boundary costs one extra occurrence. Saving one slot after the clean transcript gives g≥2k+1+h−t. If g=0 the claimed bound follows. Otherwise every good crossing lies on the first simple cycle through the return and on no earlier simple cycle. For the latter claim use the same cut parity, since there is only one measured crossing other than the return.

Force disagreement there. Delete the g good crossings and L return edges from the initial tree plus the closing chord. The g+L resulting pieces are exactly the L−1 isolated return interiors and g+1 consecutive strips of whole columns. The tree already includes every site, and each piece is connected internally because the deleted edges all lie on the unique cycle. Keep the g crossing candidates and L−h unrepeated return candidates. Readings inside a strip are fixed. Either row edge at a good boundary isolates only that crossing, and each return reading isolates at most one return position. As in FOUR-018 this forces t≥g+L−h≥2k+1+L−t, matching the construction.

### FOUR-022 · Reproduction

Run python3 -B direct.py. direct.txt records the independent graph checks for k=10 through 80, r=0 through 4, all 355 sizes from 52 to 406. Columns follow FOUR-019. The first 402-site row gives 485,523,38 and fixed overhead bounds 122,122. The exact depths use the preceding lower bounds. The inverse menu has no clean-tree scheduling operation for one adversarial substitution. Independent SAMcalc minimax searches for the 22-site separation are in FOUR-007, and Duck entropy receipts are in FOUR-011.

## FOUR-023 · Exact price of each commitment

The two extremes admit an exact interpolation. Allow at most u outstanding joins at the first internal question. Let D(u) be the minimum worst depth. Thus u=0 is tree-first, and leaving more than the useful number of joins optional adds no cost. On FOUR-021's graph,

    D(u) = n−1 + max(L+1, k+ceil((L+1−u)/2)).

The minimum deferral for the unrestricted price is u*=2k−L−1. In the 402-site example this is **76 outstanding joins**. At u=0,20,40,60,76 the depths are respectively 523,513,503,493,485. On this family the ability to postpone two connections typically saves one reading, up to saturation.

### Lower bound even for components left floating

Repeat the clean crossing count from FOUR-021. At the first simple cycle through the return, there are at most u outstanding joins. Keep g good crossings and L−h unrepeated return alternatives. Even without a spanning tree we can choose the alternatives so that every new question, **including a join**, can single out at most one of them.

For precision, take the prefix through the forced discrepancy. Delete the g+L designated edges in this prefix, counting repeated copies at a return position as deleted too. The initial cycle breaks into one connected segment in each geometric region (a segment may be a single site). Every prefix component off this cycle which is detached by the deletion can be assigned the value of an arbitrary fixed cycle vertex in its own region throughout the family. Indeed only cycle vertices are endpoints of the deleted edges. For each alternative, set the selected position to the unique corrected value balancing the cycle and satisfy all other recorded answers. This is possible by the bridge argument in 117/ONE-24: no earlier simple cycle used any selected edge, and that occurrence was unrepeated. Between any two cycle vertices in a given region the observed relative product is unchanged. Thus all internal ratios in a region are fixed, including the chosen copies of detached sites. Each allowed crossing outside the return is parallel to just one good position. Even if its endpoint was floating, its answer therefore singles out only that candidate. Unselected repeated return edges have fixed true answers.

After the discrepancy at slot j at least g+L−h−1 further questions are needed. Up to u of them may be joins, so

    t ≥ g+L−h−u ≥ 2k+1+L−t−u.

The cases without a return cycle or with g=0 already satisfy the bound. Combine with the unrestricted L+1.

### Construction

Cap u at u* and set m=floor((L−2−u)/2), p=m+u. Then m≥L−k−1≥2 and p≤k−2. Use FOUR-021's spanning tree with m lower links, except at columns m+1,…,p. There join both a_i and b_i to v_i, leaving just c_i unattached. Close the top loop with exactly u joins left.

On agreement attach each deferred c_i to a_i and check the other side locally. This gives the same schedule of k−m ordinary squares followed by m pairs, with overhead k+m+2. On disagreement attach each deferred c_i to c_{i−1} in order. This gives p lower links. The c_p to c_{p+1} reading tests the first p+1 top edges. Within that prefix use the a_i to v_i comparisons for i≤m and a_i to c_i for m<i≤p. Beyond it test individual top edges by the remaining backbone and then the long return by rechecks. The overhead bound is

    max(k+m+2, 2+ceil(log₂(p+1)), k−p+L−1),

which equals the lower bound by the choice of m. Larger budgets simply keep the same strategy.

### FOUR-024 · Reproduction

Run python3 -B delay.py from FOUR. delay.txt lists k,L,u,m,p, later-discrepancy overhead, first-discrepancy overhead and target overhead. All 14,200 cases k=10,…,80, r=0,…,4, 0≤u≤u* pass independent checks of both spanning completions, retirement counts, projected masks and the cost identity. These tests address the strategy structure. The general lower bound includes arbitrary ways of leaving components unattached.

### FOUR-036 · End-to-end noncommutative replay

Run python3 -B reader.py. This is an independent implementation of read(k,L,u,ask) for the symmetric group on three objects. Symbols are permutations in lexicographic order, multiplied by function composition. The callback receives ordered site indices. The ring sites are 0 through k−2+L, the first k being the junctions. The remaining sites are consecutive triples a_i,b_i,c_i. The output normalizes site 0 to identity. The routine uses only allowed edges. No installed menu operation provided an adversarial delayed-attachment policy executor.

reader.txt records 70 cases with k=10,11,16,25,40,80 and L=k+3,k+4,k+7. Each uses a seeded assignment and one of u=0,1,floor(u*/2),u* (duplicates removed). For each clean transcript every position and every one of five distinct substitutions was injected. A lone substitution must first occur on a clean prefix, so this covers every one-fault branch for each of these assignments. All 70 clean and 70,200 altered runs recovered the complete normalized assignment, checked edge legality, and stayed within the analytic budget. In every case at least one branch attained that budget. For example k=80,L=83,u=76 has clean length 484, 2,420 altered runs, minimum 404 and maximum 485. This tests actual group products and correction, complementing FOUR-024's structural checks.

## FOUR-039 · Nine is the first size

There are exactly **twelve** connected simple nine-site graphs up to isomorphism on which spanning-tree-first costs more. On each, the optimum is 12 versus 13. All connected graphs through eight sites tie. The minimality and count use the finite census below. The following example has a direct proof independent of the census.

Take two hubs u,v each adjacent to all four sites A,B,X,Y. Add a path A–s–t–B and one pendant site adjacent to t. No other edges. This is mask 29218048192 in census9.txt with (u,v,A,B,X,Y,s,t)=(7,8,5,6,2,3,1,4) and pendant 0.

**Deferred reader.** First close A–s–t–B–u–A. If inconsistent, attach v to A then read v to B. This tests the three-edge path against the other two edges. At most two more singleton rechecks suffice. All unread sites now take joins alone. On agreement close u–X–v–Y–u. If inconsistent, v to A gives the comparison between opposite corners because the first cycle fixes A relative to u. One more recheck suffices. Finally read the pendant twice and break a tie if needed. The three closures need respectively 3,2,1 spare readings. Four slots above eight joins suffice, and three cannot suffice by the capacity bound 117/ONE-19.

**Tree-first lower bound.** At overhead four, a clean path has three useful slots of capacities 7,3,1 bridge retirements. The pendant takes one by itself. The seven core bridges therefore require a first cycle of length at least five, with at most three repairs. Its possibilities are the 5-cycle through the added path and one hub, or a 7-cycle through that path, both hubs and X or Y.

In a 7-cycle the three added path edges can only be checked individually or kept together. The first test must split 3:4. The four-position side cannot contain the whole path, since none of its tests could split 2:2. Thus the first test must isolate exactly the three path edges. No chord has endpoints A,B. The unused site among X,Y can project only to a hub, and the pendant projects to t. No such test exists.

In a 5-cycle assume the hub is u. Contract it together with the rest of this cycle after agreement. The next core slot must retire three bridges. It must close the only four-cycle of the remaining core, namely the contracted site–X–v–Y–contracted site. (A pendant repeat in slot two would leave just one bridge retirement.) Consequently the initial tree attached v through X or Y to u. Before contraction, on a discrepancy in the first cycle, v projects to u. Every available question therefore tests at most one of the five positions up to complement. Three repairs cannot suffice. One extra slot allows four singleton tests and the same clean schedule, with both cycle paths and the pendant edge measured as a tree before any checks. This gives 13 exactly.

## FOUR-040 · Reducing the census to cycles

The inverse menu offers information planning but no adversarial spanning-order optimizer. The following independent exact finite solver works on graphic ranks as in FOUR-025. It avoids enumerating all source assignments.

**Unrestricted recurrence.** Postpone every clean join until it first participates in a closure. To justify the reordering, keep the clean sequence of useful slots. On a clean branch the contracted bridge paths are independent of actual answer labels (117/ONE-24). To close the next path, join just its required edges now. If it disagrees, every postponed branch can be attached for free from the reserved n−1 joins before the original repair. Such branches are trees off this path, so no extra internal question is needed. If it agrees, contract the path and continue. Thus each clean step can be represented by a simple cycle of the current quotient, including a length-two repeat. A length-l cycle retires l−1 bridges and leaves a graph on n−l+1 sites after contraction. With t slots use only lengths satisfying l≤2^(t−1) and n−l≤2^(t−1)−t. These are the immediate repair and future bridge capacity bounds. Parallel edges in the quotient offer identical ratios and repetition is allowed.

For the discrepancy test label the cycle vertices in cyclic order. Each candidate is a position. Questions test intervals between labels up to complement. A floating vertex may take a neighboring label at zero slot cost. Joining two floating vertices can wait until their component attaches to a labeled one: then grow the same tree out from the attachment. Before attachment their true relative values are known after the joins and convey no cycle information. Thus recursion over single-vertex attachments and all informative interval splits is complete. Each split must solve both children in the remaining depth. Singletons are always available.

**Tree-first recurrence.** Enumerate the first cycle and every forest rooted on its vertices covering the other sites. Orient each outside vertex to a neighboring parent, excluding directed cycles. The cycle minus one edge plus the forest forms the initial tree, and the omitted edge's identity only rotates the fault list. Project forest vertices to their roots for first repair. On agreement contract the cycle. For a later query take the bit mask of its tree path intersected with live bridges. On agreement delete that mask. On disagreement the alternatives are those bits and a special position for the current question. Every available tree path tests its intersection with the mask, excluding the special position. The binary interval model of 117/ONE-24 justifies these masks for all groups. Test both children recursively. Memoize infeasible budgets on the live set. Search increasing overhead, first trying tree-first. If it fails, test unrestricted until its first success and continue to the first tree-first success.

### FOUR-041 · Enumeration and checks

Build and run from FOUR with GNU C++ and Python 3.12.

    g++ -std=c++20 -O3 graphgen.cpp -o graphgen
    g++ -std=c++20 -O3 census.cpp -o census
    ./graphgen 9
    for n in {2..9}; do ./census "$n" < "graphs$n.txt" > "census$n.txt" 2> "census$n.log"; done
    python3 -B summarize.py 9

graphgen.cpp adds one vertex with each nonempty neighborhood to each smaller connected graph. Every connected graph has a vertex removable without disconnecting it (a leaf of any spanning tree). Refine vertex colors by counts of neighboring colors. Minimize the graph bit mask over permutations within final colors. An all-twin color class needs no permutations because every transposition there preserves adjacency. This canonical form is invariant and identical masks exhibit isomorphism. Bit j(j−1)/2+i is edge ij for i<j. Graph inputs are graphsN.txt, outputs censusN.txt (mask, unrestricted, tree-first) and census9.log lists the twelve strict cases. census.txt records counts by both depths and checks one-to-one alignment with the generated inputs.

Through seven the entire depth distributions match the 117/ONE-25,25a census. The 11,117 eight-site graphs give 10,253, 585, 209, 46, 24 at common depths 11 through 15. Of 261,080 nine-site graphs, 251,098 have both depths 12, twelve have 12 versus 13, and 7,600, 1,652, 551, 119, 48 have common depths 13 through 17. These are exact finite counts in the model above.

The earlier unrestricted and tree-first recursions independently return 12 and 13 on every strict case. earlier_source.txt records the inspected 117/ONE/restricted.py source and local extraction hashes. earlier_depth.py keeps its graph and depth definitions, omitting the unused legacy calculator import and direct driver. Run python3 -B earlier_run.py 2 0 and python3 -B earlier_run.py 2 1 for the two halves in earlier0.txt and earlier1.txt. This is the symbolic depth code and uses no calculator API.

## Earlier construction and detailed strategy

## FOUR-018 · Exact linear separation

Each site carries an arbitrary element x of a common nontrivial finite group. A unit-cost question on an allowed edge reads x_u⁻¹x_v, with repetitions allowed and at most one arbitrary substitution. Recover all relative values deterministically in the worst case. Let A be the unrestricted depth and T the depth requiring the first n−1 queries to form a spanning tree. Write t for overhead above n−1. Every recovery uses exactly n−1 joins of previously separate components. The other questions, within components, are called slots.

Choose k≥10, 0≤r≤5 integral, L=k+3+r.

* Take k junctions v₀,…,v_{k−1}. Join each successive pair by a two-edge path with a private interior, called a short arm. Return from v_{k−1} to v₀ along a private L-edge path.
* Add a square v_i,a_i,c_i,b_i,v_i at every junction. Connect c₀,…,c_{k−1} by a path in that order. These k−1 extra links form the backbone. It does not wrap around.

The graph has n=5k−2+L=6k+1+r sites. The exact answers are

    A = n−1 + L+1,
    T = n−1 + k+floor(L/2)+1,
    T−A = k−ceil(L/2).

For example k=80,r=0 gives 481 sites and costs 564 versus 602. For any n≥61 take k=floor((n−1)/6) and r=n−1−6k. Conversely any connected n-site graph permits a spanning tree read twice with a deciding third reading on the first mismatch, costing at most 2(n−1)+1. Since A≥n−1, the maximum gap is at most n. Together these bounds give the stated linear order.

### Deferred strategy and matching lower bound

Read the ring first. If consistent, its ordered product rules out a single changed factor. Read each square by three joins and a closure. A discrepancy needs at most three rechecks. All remaining sites then need only joins. Overhead is at most 1+k+3≤L+1.

If the ring disagrees, subsequent readings are truthful. Join v₀ through a₀ to c₀, the backbone in order, each remaining a_i to c_i, and each b_i to v_i. These are precisely the 3k outstanding joins. Reading from a_{k−1} to v_{k−1} supplies the true ratio between the ends of the return. Compare to its recorded product. A fault there takes at most L−1 rechecks. Otherwise use the other a_i to v_i questions to bisect the ordered short arms by prefix comparisons, then one singleton test. The maximum overhead is 1+1+(L−1)=L+1. Recover a missing factor by the inverse prefix and suffix. No commutativity is used.

On truthful identity answers the measured multigraph must end connected and bridgeless. A single bridge permits a different relative assignment with one substituted answer. A degree-two private path of length m≥2 costs at least m occurrences: if an edge is missing, every other edge must be repeated, costing 2(m−1). The short arms, return and two length-two sides per square therefore cost at least n−1+k+1 total. The last useful clean slot must leave one further slot for a possible discrepancy, since at least two explanations survive and unmade joins can absorb a component offset (117/ONE-19,24). Redundant slots after the last bridge retirement can be dropped. Hence clean surplus over these minima is at most t−k−2.

If the return is incomplete or never lies on a simple cycle of distinct measured edges, the surplus is at least L−2, giving t≥k+L. Otherwise consider the first simple cycle containing it, at slot j. Let h return positions already have repeats. Then j≥h+1. Force a disagreement there. Each of the L−h unrepeated return positions is a possible fault. A question outside that path is constant across these alternatives, including after outstanding joins by copying their attachment values. At least L−h−1 further slots are necessary. If j≥h+2 this suffices. If j=h+1, the rest of the cycle has no repeats and contributes another candidate. A return recheck isolates one position and any other test is constant on the return alternatives. Keeping that outside candidate requires at least L−h further slots in the worst case. Thus t≥L+1.

### Why committing to the tree costs more

On the clean tree-first branch call a short arm good if both edges occur once and its parallel backbone link is never read. Let g count good arms. If the return is incomplete or never on a simple cycle the preceding surplus bound suffices. Otherwise write h for the number of distinct return positions repeated before its first simple cycle. Each short arm missing an edge has to use its parallel backbone link unless its whole boundary is absent. At most one boundary can be absent by connectivity. If any boundary is absent there is no simple cycle through the return: the crossings of the k boundaries in such a cycle have common parity, and the return is the only crossing at its boundary. Thus every nongood arm costs at least one extra occurrence, either a repeat on a fully present arm or a backbone link. Consequently

    g ≥ (k−1) − (t−k−2−h) = 2k+1+h−t.

If g=0 this already implies t≥2k+1≥k+floor(L/2)+1. Otherwise the first simple return cycle traverses every good arm, by the same parity argument. At its closing slot j force a nonidentity answer. Keep one fault candidate per good arm and all L−h unrepeated return positions.

Here is the geometric reason no probe halves this list. In the underlying simple measured graph those good arms and the return are in series. Delete their edges from the initial spanning tree plus the new chord. The unique cycle contains all of them, so deleting D=2g+L cycle edges leaves exactly D connected pieces. They are precisely the D geometric regions obtained by cutting those positions and suppressing the unused parallel links: isolated path interiors and the remaining arcs with their attached squares. Within each piece all true ratios are fixed across the candidates. Earlier chords are consistent because no prior simple cycle touched those series edges and no selected candidate had a repeat. Every allowed question between pieces is either an individual cut edge or a parallel link across one good arm. Relative to the recorded products it can single out at most one candidate (up to complement). There is no parallel link across the return. Tree-first matters here because every auxiliary site is already attached.

Thus g+L−h−1 more tests can be forced. Including j≥1 gives

    t ≥ g+L−h ≥ 2k+1+L−t,

or t≥k+floor(L/2)+1.

### A tree that attains the bound

Set m=floor(L/2)−1, so 1≤m≤k−2. Use all ring edges except the last return edge. At squares 0 and i>m take the path v_i,a_i,c_i,b_i. For i=1,…,m take c_{i−1} to c_i, c_i to a_i, and v_i to b_i. This is a spanning tree. Close the ring first.

On agreement close all k−m ordinary squares, including 0. Each needs at most three repairs. Then for i=1,…,m read a_i to v_i and b_i to c_i. In the first check only the backbone step and c_i to a_i on the tree path remain unverified. In the second only v_i to b_i remains. The last pair thus needs two and one further slots respectively. The overhead is at most k+m+2.

On disagreement compare c_m to c_{m+1}. Their tree attachments test the prefix of m+1 short arms. Inside that prefix use a_i to v_i comparisons for bisection and one recheck. Otherwise the k−2−m remaining backbone links individually test the remaining short arms. A match to a faulty arm needs one recheck, and if all are ruled out the return needs L−1. The resulting overhead is at most

    max(3+ceil(log₂(m+1)), k−m+L−1) ≤ k+m+2.

This matches the lower bound. The special choice of a long return concentrates the expensive singleton search on one path. It strengthens the equal-length construction of FOUR-012,013 from a square-root saving to a linear one.

### FOUR-019 · Reproduction

Run python3 -B linear.py from FOUR. The independent graph check builds both trees (deferred on disagreement), verifies spanning, computes the fixed fundamental paths and bridge retirements, and tests the prefix and individual short-arm masks. linear.txt contains all 426 cases k=10,…,80 and r=0,…,5. Columns are k, L, n, A, T, gap, fixed later-discrepancy overhead and fixed first-discrepancy overhead. These are construction checks, not full minimax searches. The supplied native inverse menu does not implement adversarial one-substitution tree scheduling. For independent SAMcalc minimax checks on the smaller separation see FOUR-007 and for Duck entropy receipts see FOUR-011.

## Related discoveries

FOUR-006 gives a 22-site witness, FOUR-004 and FOUR-005 give general search bounds, and FOUR-001 and FOUR-003 identify classes where tree-first is optimal. The next sections develop the equal-length version and its exact power-of-two transition.
## Equal-length construction and the power-of-two transition

**The joining-order question of 117/ONE-25a is settled.** On a family of n=k(k+3) sites with k=2^q and q≥4, unrestricted and spanning-tree-first readers have exact worst-case depths

    A = n−1 + k + q,     T = n−1 + k + k/2 + 1.

The saving is **k/2+1−q**, asymptotic to √n/2. At 304 sites the costs are 323 and 328. At 4,288 sites they are 4,357 and 4,384. The same unmeasured sites can serve as local checks when the record agrees, or as a common reference when a contradiction calls for bisection. Waiting to choose the connections lets one instrument perform both functions. Both readers spend exactly n−1 joins.

FOUR-012 below introduces the graph and obstruction. FOUR-013 sharpens them to equality. FOUR-016 and FOUR-017 extend the exact prices to every k≥16. FOUR-006 gives a 22-site example with depths 26 and 27. FOUR-004 and FOUR-005 supply general capacity bounds. FOUR-001 and FOUR-003 give exact families where early joins cost nothing extra.

## FOUR-012 · The ring with a second path

Give each site an arbitrary value in any nontrivial finite group. A question reads an allowed edge ratio x_u⁻¹x_v at unit cost, repeated questions allowed, with at most one arbitrary substituted answer. Recover all relative values deterministically. Write A for optimal worst-case depth and T for depth when the first n−1 questions must form a spanning tree. Both models spend exactly n−1 questions joining components. Further questions within components are called slots.

Take k≥3 junctions v_i in cyclic order indexed 0 to k−1. Connect each successive pair by a private path of L≥3 edges, called an arm. At each v_i put a square v_i,a_i,c_i,b_i,v_i. Add the path c₀,c₁,…,c_{k−1}, called the backbone. No other edges are available. Then n=k(L+3), and for L≤2k,

    A ≤ n−1 + max(k+4, L+ceil(log₂ k)),
    T ≥ n−1 + k+ceil(L/2).

For L=k and k a power of two at least 16, the saving is at least k/2−log₂ k, of order √n or greater. The bound concerns additive readings. For k=L=16 the two bounds are 323 and 327 on 304 sites.

### Deferred reader

Close the ring before touching any square. If consistent, the entire ring is truthful. Take three joins and one check per square. If a square disagrees, three single-edge rechecks suffice, and unread sites only need joins. The overhead is at most 1+k+3.

If the ring disagrees, exactly one ring occurrence is faulty and everything new is truthful. Join c₀ to v₀ through a₀ and attach all c sites via the backbone. Join each other a_i to c_i, and each b_i to its v_i. This uses precisely the 3k outstanding joins. Each remaining a_i to v_i question now supplies the true v₀ to v_i ratio by ordered multiplication. Comparing against the recorded prefix tests whether that prefix contains the faulty arm. Bisect k arms in at most ceil(log₂ k) slots. Recheck at most L−1 individual positions there. Recover the last factor by the cycle identity. Including the first closure this gives the stated A bound. This works without commutativity because a changed factor changes the product.

### Clean cost forces many arms with no measured bypass

Write T=n−1+t. Follow the all-identity transcript. At termination the measured multigraph is connected without bridges, by the single-jump alternative of 117/ONE-24. Any private length-m path with degree-two interiors contributes at least m occurrences for m≥2. With no omitted edge this is immediate. Otherwise at most one edge is absent, and both fragments must have every edge repeated, costing 2(m−1). For m≥3 an omission costs strictly more than m.

The ring and the 2k private length-two square links therefore consume at least kL+4k readings. The surplus available is at most t−k−1. Call an arm good if every edge occurs exactly once and the parallel backbone link c_i to c_{i+1} is never measured (the last arm has no such link). Every other arm uses at least one surplus reading, on itself or its own link. Hence the number g of good arms satisfies

    g ≥ 2k+1−t.

If g≤1 then t≥2k suffices for the claimed lower bound. Suppose g≥2.

### Why only one arm at a time can be tested

The gL good edges are in series in the measured multigraph. Removing them partitions the allowed geometry, with their parallel backbone links also suppressed, into g arcs of junctions with attached squares and g(L−1) isolated interiors. The only measured crossings between these gL regions are the good edges, arranged in a cycle. Any simple measured cycle using one of them must traverse them all. Such a cycle exists since none is a bridge.

Consider the first slot j putting a good edge on a cycle. Its fundamental cycle relative to the initial spanning tree contains all the good edges. Indeed any good tree edge first ceasing to be a bridge lies on the new fundamental cycle, and a newly read good edge itself lies on it. Remove those gL edges from the spanning tree plus this one chord. This connected unicyclic graph leaves exactly gL components, so each geometric region is already connected internally. This is the step that uses the early spanning tree.

Force the closing answer to be nonidentity. There is one distinct explanation for each of the gL good positions. If the closing edge is the chosen position the tree is truthful. Otherwise change the chosen tree factor to match the new answer. Earlier chords agree because no earlier fundamental cycle touched any good position. All measurements inside each region have the same true answers in this family, since the surviving internal tree edges are fixed (the closing chord, if retained, also has a fixed answer). A good edge recheck isolates one position. The only other possible crossing is the parallel backbone link of a good arm. That test distinguishes the arm as a whole, since its product is changed precisely for an error there relative to the recorded arm product. No question can test a union of multiple arms except by complement.

An adversary can retain untouched arms until only one remains. Each question touches at most one of them. This takes at least g−1 slots, then L−1 singleton tests within the untouched arm. Consequently

    t ≥ j+g+L−2 ≥ g+L−1 ≥ 2k+L−t.

This yields T as claimed. The proof also bounds just how much redundancy is needed to buy additional connections. Each additional measured bypass can remove at most one arm from this obstruction.

### Relation to the small example

FOUR-006 below gives exact costs on 22 sites. FOUR-012 amplifies the gap through a different mechanism. The first construction defers a single attachment. Here a whole path changes its function after the observation. The earlier one-error bridge argument 117/ONE-19 and the free-join analysis 117/ONE-24 supply the underlying observation model. Source locations and review paths follow in CONNECTIONS.md.

## FOUR-013 · Closing both bounds

Take L=k≥6. First, **the last clean slot must leave one further slot**. At the last useful bridge retirement a discrepancy has at least two explanations. Any outstanding joins cannot distinguish them under the free-offset argument of 117/ONE-24. A clean strategy can stop immediately once connected and bridgeless, omitting any trailing redundant measurements. In a tree-first reader the last useful slot therefore has index at most t−1. This saves one in the clean surplus calculation of FOUR-012, so g≥2k+2−t. If g≤1 then t≥2k+1. Otherwise

    t ≥ g+L−1 ≥ 2k+1+L−t,    hence t ≥ k+floor(L/2)+1.

**Matching tree.** Let m=floor(k/2)−1. Take all but the last ring edge (ending at v₀). At squares indexed 0 or i>m take the path v_i,a_i,c_i,b_i. At each i=1,…,m take c_{i−1} to c_i, c_i to a_i, and v_i to b_i. This spans. Close the ring first.

* If the ring agrees, close all k−m ordinary squares, including 0. A mismatch costs at most three more readings. Then process i=1,…,m in order. Read a_i to v_i, then b_i to c_i. On the first question only the backbone step and c_i to a_i remain unverified on the tree path. Hence at most two further tests suffice on disagreement. On the second, just one remains. The last pair needs remaining times 2 and 1. The total overhead at worst is k+m+2, since m≥1.
* If the ring disagrees, c_m to c_{m+1} tests the entire prefix of m+1 arms. Indeed the first endpoint projects to v₀ and the second to v_{m+1}. In that prefix, use the a_i to v_i comparisons for bisection. In the suffix, each remaining backbone link isolates one arm, leaving the last by elimination. Use L−1 rechecks inside the selected arm. Including closure and the prefix test this costs at most

      max(L+1+ceil(log₂(m+1)), k−m+L−1).

For L=k both terms are at most k+floor(k/2)+1, since ceil(log₂(m+1))≤m+1. This equals k+m+2. Thus T is exact for every k≥6.

**Matching unrestricted lower bound.** For k=2^q the k ring arms in FOUR-004 have total weight k·2^(k−1)=2^(k+q−1). The strict capacity ceiling 2^t−2 rules out t≤k+q−1. For q≥4 the deferred reader of FOUR-012 uses at most k+q. This establishes the two displayed costs by direct construction and lower bounds.

### FOUR-014 · Independent graph check

Run python3 -B backbone.py. No installed operation provided a graph-level check of a chosen clean spanning tree against one-substitution bridge retirements. The independent check builds the tree, verifies connectivity, computes each fundamental path, subtracts previously retired bridges and tests every prefix and singleton mask for each k=6,…,64. backbone.txt columns give k, n, overall overhead, maximum clean-branch schedule cost including a later discrepancy, and first-discrepancy bound. At k=16 the last three columns are 25,25,24. This checks the construction. The general lower bound is analytic.

backbone_initial.py and backbone_initial.txt preserve the initial assertion error. The comparison implemented floor((L+1)/2) instead of ceil((L+1)/2). The corrected comparison uses integer division of L+2 by 2. No graph logic changed.

## FOUR-016 · Exact unrestricted price between powers of two

For every k=L≥16 let p=floor(log₂ k), Q=2^p and r=k−Q. Then

    A−(n−1) = k+p       if 0≤r≤p−4,
              k+p+1     otherwise.

Thus the lower price persists for a short interval beyond each power of two. The last step in the threshold depends on the actual locations of the available tests.

### Lower bound

As in FOUR-013 one clean slot must be saved. This remains true with deferred joins because free component offsets on the discrepancy branch can absorb every outstanding join. Remove redundant slots that retire no bridge (agreement with a path already checked is immaterial). Thus g≥2k+2−t. All good arms enter a cycle together, as in FOUR-012. The local bound of FOUR-004 then requires g·2^(k−1)≤2^(t−j) for the slot j that first cycles them. For t≤k+p one has g≥k+2−p>Q/2. Hence t≥k+p and at equality j=1.

At t=k+p, g>Q is impossible. If g=Q the first cycle has no room for any further positions. It cannot consist of just these arms, since Q<k in this case (at k=Q the clean count alone need not force g=Q, but g=Q then allows the whole ring). Thus r≥p−2 is excluded. At r=p−3, Q<k and g must equal Q−1. The first cycle can contain no other full arm, since Q full arms already saturate the capacity and the entire ring has more. It crosses every boundary between adjacent junctions exactly once. Indeed the parity of crossings is constant around the ring, is odd at good arms, and there are at most two crossings per boundary. Therefore each of the other b=r+1 boundaries is traversed on the backbone. These b links consume all available excess. The first cycle alternates runs of arms and detours, each detour following one length-two link to the backbone, then its consecutive steps, then one length-two link back.

### FOUR-017 · Why one spare group fails

On disagreement, follow the branch retaining all the detour positions. Initially there are Q−1 full arms and all detours. Inductively, with 2^s−1 whole arms and all detours left, s≥2, each child has capacity 2^(s−1) in units of one full arm. A singleton peel from an arm leaves at least 2^s−2 full arms plus a nonempty fragment in one child, too much. Otherwise arms stay intact. One child must get exactly 2^(s−1) arms and **no detour position**, since even one extra candidate exceeds its budget. The other keeps every detour and 2^(s−1)−1 arms.

Every arm adjacent to a detour is forced into the latter child. To see this, project all tests onto the first cycle. A distinguishing chord comes from a path whose interior avoids the cycle: trace the two attachment trees of its endpoints back to the cycle. Previously made joins can only restrict these possibilities. Rechecking a cycle edge is also allowed. The arc isolated without detour positions cannot include a boundary arm unless one endpoint is the junction between that arm and its detour. At such a junction the only exits outside the cycle are the unused half-square route to the same detour's satellite, or the skipped ring segment. From that segment one can first return only at the other end of the same detour or at one of its backbone vertices, because all intermediate satellites already lie on the cycle. A chord of this kind either cuts the detour or separates exactly that entire detour from the rest. In the latter case the opposite side contains other detours, or, if there is only one detour, all surviving arms. Neither is the required detour-free half. There are at least two distinct boundary arms because Q−1≥2. Both would survive down to s=1, when only one arm can remain. This excludes r=p−3 and corrects the earlier tentative count-only threshold in outbox.jsonl.

### Attainment with two spare groups

For 0≤r≤p−4 take b=r+2≤p−2. Close first the cycle consisting of arms b through k−1 and the detour from v₀ via a₀,c₀,…,c_b,a_b to v_b. Keep the skipped arms and unused attachments unmeasured. On disagreement there are Q groups in cyclic order starting at c_b. Use c_b,a_b,v_b as the first group, the Q−2 ordinary arms individually, and v₀,a₀,c₀,…,c_b as the last. Each group has at most k positions.

Join the remaining backbone to c_b and each a_i for i>b to c_i. Queries to v_i from a_i test every prefix of lengths 2 through Q−2 by interval comparison. The first group alone can be tested using the other side of its square. For the last pair (last ordinary arm versus final group) read the skipped path from v₀ to v_b, using bL−1 joins and one internal question. It tests membership in the whole detour, hence separates this pair. These tests implement balanced bisection in p slots, then singletons need at most k−1. Any outstanding joins can be completed truthfully. Total overhead is at most k+p.

On agreement close the skipped b arms as the second slot, using the known endpoint ratio. On discrepancy the b arms are bisected via the intermediate c_i already on the clean detour: join a_i to c_i and read across to v_i. The cost including both closures is at most 2+ceil(log₂ b)+k−1≤k+p. After both agreements there remain k−b−1 untouched squares (one slot each with three repairs), b−1 intermediate squares with both opposite vertices known (two separate length-two links, one slot each with one repair), and two end squares each missing one such link. Schedule untouched squares first, then the links. The last slot number is 2+(k−b−1)+2b=k+b+1, with one repair to spare. This meets k+p. Elsewhere the whole-ring reader of FOUR-012 attains k+p+1.

## A smaller separation

**DRX-000117/ONE-25a is settled.** Connecting every site before checking any loop can cost an extra observation. On the 22-site graph below, unrestricted recovery takes exactly **26** readings. Every spanning-tree-first reader needs at least **27**, and 27 suffice. The extra information comes from choosing *where to connect one remaining site* after hearing an earlier answer. Both readers spend exactly 21 readings joining components.

## FOUR-006 · A 22-site separation

Sites carry arbitrary elements x of any nontrivial finite group. One unit reads x_u⁻¹x_v on any allowed edge, with repeats, and at most one answer may be substituted. Recover all relative values in worst-case deterministic depth. Tree-first means that the first n−1 readings join distinct components. Follow 117/ONE-24 and 117R/R-TWO-010 (CONNECTIONS.md).

Take the ring 0,1,…,15,0, with chords

    0–8, 1–3, 5–7, 10–12, 8–10.

Site 16 is a hub adjacent to 1,5,10,14. Attach a square and a triangle at site 0, otherwise disjoint, adding five sites. Call the ring, chords and hub the core. Number each ring edge by its starting site in increasing cyclic order. A slot is a reading within a component. Budget n−1+t permits at most t slots, including repairs after disagreement.

### Reader

Take all tree readings except the hub attachment, using the ring minus one edge and the two pendant cycles minus one edge each. Close the ring first. On agreement, attach the hub to 1. Close the square then the triangle, then repeat the hub link. A discrepancy takes at most 3, 2, 1 further slots respectively by singleton rechecks. These fit t=5.

On a ring discrepancy exactly one of the 16 positions is wrong. All new answers are truthful. Compare chord 0–8 to the ordered product on edges 0 through 7. The error is in that half precisely on disagreement. For the first half attach the hub to 1 and read the link to 5. For the other half attach it to 10 and read the link to 14. The attachment is the outstanding join. The second link supplies a truthful product across the middle four selected edges (edges 1…4 or 10…13). The four possible surviving sets are

    {1,2,3,4}, {0,5,6,7}, {10,11,12,13}, {8,9,14,15}.

In order, use 1–3, 5–7, 10–12 or 8–10 to isolate two positions, then recheck one. All four slots after closure suffice. Recover the bad factor by the ordered cycle identity.

For a 27-reading tree-first strategy attach to 1 before closure. In the second half use hub links to 14 then if needed 10, splitting off {14,15}, then separating {8,9} from {10,11,12,13}. This adds at most one slot.

### Why 26 is necessary and no fixed attachment achieves it

On truthful identity answers every bridge created by a join must retire. A slot with d remaining slots retires at most 2^d−1 bridges by 117/ONE-19 (also derived in FOUR-004). Only positive d helps. The square and triangle each need a separate slot with d at least 3 and 2 respectively, by FOUR-003. They cannot retire a core bridge. The core needs 16 retirements. At t=5 its best available d values are 4 and 1, giving exactly 15+1. Any smaller t fails. Thus the first slot must close a simple 16-cycle in the core, retiring 15 bridges. In particular it has no earlier within-component reading.

Force a nonidentity answer there. Every one of the 16 cycle positions is possible. In a tree-first reader the omitted core site is already attached to one cycle vertex. Project it to this attachment. Each future core question tests a cyclic interval between projected endpoints, up to complement, by 117/ONE-24. Pendant questions give no information. With four slots left every nonterminal split must halve the surviving positions.

There are only two unoriented 16-cycles, as enumerated by smallring.py. It starts at the least included site (0 or 1), extends every unused higher neighbor, and removes reversal duplicates. The only omitted sites are 16 and 9 respectively.

* On the original ring, 0–8 alone bisects. No two hub neighbors are antipodal. Chords spanning two edges cannot halve eight. The only hub pair halving the first half is 1–5, and the only pair halving the other is 10–14. A fixed attachment cannot supply both.
* On the other cycle the cyclic order is 0,8,7,6,5,4,3,2,1,16,10,11,12,13,14,15. Site 9 attaches to 8 or 10. Inspecting endpoint indices, the only bisector is the original edge 0–1. In the second half (indices 8 through 15 of this order) no available interval selects four positions. In particular 16–14 selects five and 16–5 meets this half in one. The extra edge through site 9 duplicates 8–10.

Thus no first cycle and attachment attain depth 26. The construction works for every allowed group since each candidate changes one factor and all interval comparisons are exact.

## Parallel paths and the cost of locating one wrong observation

Two long paths can check each other in a single reading. A third path, even a single edge, then tells us which of the two to search. This changes the repair time from the sum of their lengths minus one on an isolated cycle to the longer length. All joining measurements can be made first. This answers DRX-000117/ONE-25a for an infinite family with overlapping cycles.

## FOUR-001 · Exact parallel path theorem

Use DRX-000117/ONE-24's model. Sites carry arbitrary elements of a common nontrivial finite group. Read any allowed oriented edge ratio x_u⁻¹x_v at unit cost, with repetition. Recover all relative values deterministically with at most one arbitrary substitution. Suppose the graph consists of r≥3 internally disjoint paths between two terminals, lengths L₁≥…≥Lᵣ≥1 in edges, at most one direct edge. With n sites the minimum worst-case depth is

    n−1 + max({L₁+1} ∪ {Lᵢ+i−2 : i≥3, Lᵢ≥2}).

Take a spanning tree containing path 1 and all but one edge of every other path. Close path 2. If products differ, complete path 3 for a truthful terminal ratio, select the wrong path, and recheck all but one of its edges at worst. A single changed factor always changes an ordered group product, and the correct missing factor follows by inverse prefix and suffix. This costs at most L₁ further readings. On agreement both paths are correct. Close remaining nondirect paths in order. On discrepancy at path i use at most Lᵢ−1 rechecks. All remaining tree readings outside the inconsistent cycle are then trustworthy. A direct edge has no interior to recover.

### Lower bound allowing arbitrary joining order

Follow identity answers. Exactly n−1 questions join components. Call the rest slots, numbered from one. Let t be worst depth less n−1. A clean terminal must be connected and bridgeless in the queried multigraph, since a jump across a single bridge can be hidden. Each path therefore misses at most one distinct edge. A path missing one must have repeated every other edge. At least one path is complete.

A slot either repeats an edge or completes a path when another path is already complete. The first such nonrepeat closure covers two paths and later ones cover one each. Assign each covered path its closure slot, moved back to its earliest prior repeat if any. Assign an uncovered path of length ≥2 its first repeat. Only one slot can be assigned twice.

For length L≥2 its assigned slot a satisfies t≥a+L−1. Indeed if a closure at j has h distinct previously repeated edges on this path, then j≥a+h. Force a nonidentity closing answer. Each of the L−h unrepeated positions is a possible wrong occurrence, including the current answer if it belongs to this path. To see this, adjust just that factor to match the other path product and propagate values to attached trees. Within this list terminal ratios agree, and only a single-edge recheck on the path can distinguish a position from the others. Outside components copy their attachment on joining, separately in each possible world, so no compulsory join distinguishes these positions (DRX-000117/ONE-24). Thus t≥j+L−h−1. For an uncovered path with an omitted edge, L−1 repeats are needed and the last first-repeat can be contradicted, requiring another slot to distinguish which reading was wrong. For an uncovered complete path there are no other complete paths and all L edges must be repeated.

The longest path requires t≥L₁+1. If uncovered and incomplete, either another closure consumes a separate slot or a second incomplete path of length ≥2 needs repeats. In the latter case the last useful repeat across both paths needs a further deciding slot. If uncovered and complete use L₁ repeats and a deciding slot. If covered after the first closure, j≥h+2 suffices. At the first closure this same bound applies if any other repeat occurred. Otherwise the partner has no repeats. Include one possible fault there alongside the L₁−h positions. Any probe either singles out one position on the long path or is constant across it, so at least L₁−h further slots are needed. This includes the case of zero positions. Finally the first i long paths occupy at least i−1 distinct assigned slots, giving the other terms.

## FOUR-002 · Reproduction

Run python3 -B checks.py from FOUR. checks.txt records interpreter, SAMcalc 3.4.0 source hash, path lengths, edges, predicted and minimax costs. ObservationPlan.adaptive and verify on all rooted binary assignments give 6,7,8,9,7,9,9,10 in listed order. The supplied 00b menu has no adversarial substitution minimax in its inverse group (its adaptive policies optimize information), so the field guide's SAMcalc route supplies this operation directly. No Duck control_outcome applies. The project capabilities launcher lacked CURRENT_REVISION/capability_menu.py. The full supplied menu was read.

Prior evidence and review paths are in CONNECTIONS.md. The general joining question left by this calculation is settled above by FOUR-006,021,039.

## FOUR-003 · Exact scheduling across blocks

The same reader works on any connected graph assembled by attaching a new parallel path block, clique, cycle or bridge at one old vertex at a time. Pay n−1 joins first. For each parallel block write the list

    L₁, L₃−1, L₄−1, …   (omit zeros).

For each cycle of length m write m−1 and for a bridge write 1. Pool the lists. For trial overhead t, reserve one distinct slot i per entry w with t−i≥w. Give each entry its latest available qualifying slot, largest entry first. For each remaining slot i in increasing order assign up to 2^(t−i)−1 units to the largest remaining clique demand (initially clique size minus one, ignore unused capacity). The least t with all demands met gives the exact overhead.

Here is why interleaving does not spoil the lower bound. Articulation gluing leaves all local relative assignments independent, with offsets fixed recursively by agreement at the shared vertex. A simple cycle cannot cross blocks. Count slots globally. In one parallel block with local slots s₁<s₂<… (global indices), the longest-path argument gives t≥s₁+L₁ because every counted slot starts at s₁ or later. The first i nondirect paths need at least i−1 different assigned slots, so t≥s_{i−1}+Lᵢ−1. Thus even a strategy that postpones joins must supply the listed slots. For cycles the single closure needs m−1 rechecks less any prior repeated positions, each costing an earlier slot. If one edge is omitted, m−1 repeats and a deciding reading on disagreement give the same first-slot bound. Bridges require a repeat and a deciding reading on disagreement. Clique capacity follows from the binary bridge path bound in 117/ONE-19. On a discrepancy, readings outside the block supply no new distinctions because the articulation fixes only an offset.

Moving a reserved entry later by exchange leaves either an easier slot for another entry or greater capacity for a displaced clique allocation. Sort slots within each block to meet its nonincreasing list. At a remaining slot, all later capacities together are strictly less than the present positive capacity. A demand larger than present capacity must receive it in any feasible assignment. If all fit, move the largest demand here and transfer its former slots to the displaced smaller one. This is the scheduling argument of 117R/R-TWO-132. To attain the bound take the union of the local spanning trees, using a path in each clique. Follow FOUR-001 locally and close successive clique path intervals sized to their allocations. A failed interval of p edges plus direct reading has p+1 candidates, separable by contiguous bisection in the time left. The first disagreement guarantees all other tree data are accurate. The graph-wide problem thus reduces to sorting integer demands and testing a monotone feasibility condition.

## FOUR-004 · Exponential price of a hidden stretch

In the same one-substitution model take any connected simple graph, and any edge-disjoint collection of simple paths of lengths L≥2 whose interior vertices have degree two in the allowed graph. Endpoints may be shared. For worst-case depth n−1+t,

    ∑ paths 2^(L−1) ≤ 2^t−2.

This assigns an exponential price to each stretch whose interior can only be observed from its two neighbors. One extra interior site doubles its price even if every possible shortcut between external sites is supplied. The inequality is sharp simultaneously at arbitrarily many different lengths.

### Local capacity

Use the identity branch and slots of FOUR-001. A new distinct edge within a component closes a cycle and retires the bridges between its endpoints. Group its possible fault positions by the selected paths. A path first lying on a simple cycle at this slot lies wholly on that cycle, by degree two. Every already read edge of this path was a bridge in the underlying **simple** graph. In the measured multigraph the unrepeated ones were bridges. Include the current edge if on the path. There are m=L−h possible positions if h different path edges had repeats. Ignore zero groups and any candidates outside this list.

On a forced discrepancy, within each group all external vertex values can be chosen identically across its positions. Moving the fault changes only the internal vertices between old and new positions, since the corrected product through the path stays fixed. All vertices in that path already belong to the closing component. Later joins preserve this property by copying the external attachment multiplier, since no further join can attach inside a completed degree-two path. Hence each internal test either partitions whole groups, or isolates a single position from the entire list by rechecking that exact edge. This last assertion uses the fact that every other candidate takes the recorded answer there. It also holds for the new edge. There are at most two possible outcomes by the ordered bridge argument in 117/ONE-24.

With d remaining slots the sum of weights 2^(m−1) is at most 2^d. A leaf has at most one candidate. Whole-group splits add child weights. When a singleton from m≥2 is peeled, the other child retains at least half the total weight, so induction gives the same bound. With multiple groups equality requires an equal-weight whole-group split, since a partial peel then retains strictly more than half. This calculation includes adaptive use of unmade joins.

### Restoring repetitions and missing edges

Assign all selected paths first entering a simple cycle at slot j to one bucket. Move that bucket to the earliest of j and all prior repeat slots on its members, say a. Write H for the sum of h over these members. Then j−a≥H. Starting with weights for positive m only, restore one missing position at a time. Each restoration at most doubles the sum if positive, or creates one unit from zero. Thus original bucket weight is at most 2^(t−j+H)≤2^(t−a). This remains true if all groups had vanished. Different buckets occupy distinct slots because repeats involve just one selected path.

A path never on a simple cycle at termination is missing at most one edge by connectivity. Every measured edge on it must be repeated to avoid a bridge. Charge this path alone to its earliest repeat a. At least L−1 distinct first repeats occur, and the final such repeat could disagree, requiring a deciding slot. Thus t−a≥L−1. All occupied slots have positive remaining time since each bucket weighs at least two. Summing 2^(t−a) over a=1,…,t−1 gives the claim (for at least one selected path, t≥2).

### Sharpness

For any t≥3 use three parallel paths of length t−1 followed by one each of lengths t−2 down to 2. The first two fill the first slot, and each later path fills the next slot. FOUR-001 attains depth n−1+t and the sum is exactly 2^t−2. For t=4 the lengths are 3,3,3,2 and the weights 4+4+4+2=14. By contrast the ordinary bridge count in 117/ONE-19 gives n−1≤2^t−1−t, charging only linearly for internal sites.

## FOUR-005 · Combined site and search bound

One can keep the original bridge count at the same time. Under FOUR-004's hypotheses,

    n−1 + ∑ paths (2^(L−1) − L) ≤ 2^t − 1 − t.

Each interior stretch contributes its ordinary site count plus the extra search cost. This refines 117/ONE-19 and is sharp on FOUR-004's family, where the number of paths is t and n−1=∑L−t+1. Use both inequalities for general graphs.

Write f(0)=0 and f(m)=2^(m−1)−m for positive m. Slot i killing p bridges has p+1 candidates on disagreement. Retain every candidate, counting ungrouped ones as singleton groups. FOUR-004 gives p+∑f(m)≤2^(t−i)−1. Here groups are exactly the selected paths first entering a simple cycle, with their unrepeated positions. A path still outside all simple cycles can lose a bridge by an edge repeat, in which case the slot retires just that bridge.

To upgrade f(m) to f(L), process each different repeated edge once in reverse order of its first repeat before the closure. At the associated slot a, p=1 and spare capacity is 2^(t−a)−2. If the current restored count is k≥1, its weight 2^(k−1) is at most 2^(t−a−1), by the original closure bound and at most one doubling per intervening slot. Thus

    f(k+1)−f(k) = 2^(k−1)−1 ≤ 2^(t−a)−2.

At k=0 the increment vanishes. A path never entering a cycle can instead charge its full f(L) to its earliest repeat since t−a≥L−1 and L≥2. All spare-capacity charges use disjoint repeat slots. The bridge retirements sum to n−1. Sum the slot bounds through t, allowing unused slots, to obtain the displayed formula.

## FOUR-007 · Reproducing the six lower-bound cases

Run python3 -B smallring.py then python3 -B fixed.py. The first check enumerates cycles and balanced trees, the second uses SAMcalc 3.4.0 ObservationPlan.adaptive and verify on all 16 discrepancy candidates with all 25 projected core questions. fixed.txt records interpreter and module hash. For omitted site 16 with attachments 1,5,10,14 and omitted 9 with attachments 8,10 each minimax repair cost is 5, 65,535 states each, all verified. This calculation concerns the forced discrepancy subproblem. The slot argument makes it exhaustive for a putative depth-26 tree-first reader. The inverse menu has no substitution minimax with postponed joins. No control_outcome applies.

## FOUR-008 · Earlier subdivided versions and implementation correction

Replace the 16 ring edges by paths of common length L=2 or 3. Include all distance-one and distance-two terminal chords, 0–8, and the same hub links. Attach pendant cycles of lengths 3 through L+3 inclusive. The overhead is L+4, versus L+5 tree-first. Each arm requires L−1 singleton rechecks after identification. Ring search therefore costs L+3 after the first closure. Use the same four splits as FOUR-006 and spend the final L−1 readings within one arm. Delay hub attachment unless tree-first, when pivot 1 and the extra reading in FOUR-006 suffice. On clean answers schedule pendant closures largest first then the hub repeat.

For L=2 the core has 32 joins and two useful slots at best, d=5 and 1. The first must retire 31 bridges. Any cycle of length 32 must use every ring arm, since replacing one omitted interior by the hub requires consecutive hub neighbors and omitting a terminal loses both adjacent interiors. For L=3 the 16 paths weigh 64. FOUR-004's bucket assignment restricted to core slots requires d=6 since otherwise two slots of d≤5,4 cannot supply 64. At d=6 all through d=2 except the first are required by pendants. The other core slot has capacity 2, less than one path weight 4. Therefore all paths must be in the first bucket. This cannot be a repeat followed by a closure with d=1 since a single prior repeat leaves at least 15 intact groups. Thus in both cases the first closure is the ring. Balanced whole-group splits are forced by FOUR-004 and fail at a fixed pivot as before.

ring.py and ring.txt check every pivot and position and verify a four-arm subproblem with SAMcalc. ring_initial.py and ring_initial.txt preserve a failed upper-witness implementation. For pivot 10, its left-half test cut at 1 first, leaving seven arms. The corrected witness cuts at 5 first, leaving at most five. This affects the all-pivots diagnostic only. The existence argument uses pivot 1.

## FOUR-011 · Average price of the forced discrepancy

Condition on the original ring discrepancy with uniform location on the 16 positions. Count only further internal tests, since the number of joins is fixed. Adaptive attachment uses exactly four, the binary lower bound. A fixed attachment costs at least 65/16 in expectation, even with randomization independent of the fault and zero error. Indeed a binary tree on 16 equiprobable leaves has total external length at least 64 by Kraft and convexity, with equality only at uniform depth four. FOUR-006 excludes equality, so integrality gives 65 before averaging over any random seed.

This is attained. Anchor at 10. After the diameter, the right half has a perfect tree of depth three. On the left test 10–5 via the hub, splitting {0,…,4} and {5,6,7}. On the five use 1–3 for a 2:3 division and finish by singletons. The left total below the diameter is 8+(5+2+5)+5=25. Thus 16+24+25=65. This also gives the exact optimum among the six forced cycle/attachment instances under uniform location in each.

For a separate information check use Duck 2.3.5 core 0.11.3 GEN5_ENTROPY at 128 bits. The 3:5 split is the most balanced possible on the bad half for anchor 10, compared to 4:4 with adaptive attachment. Native keys FOUR_SPLIT_3 and FOUR_SPLIT_4, inputs FOUR_SPLIT_3.json and FOUR_SPLIT_4.json, bound requests with suffix .submitted.json, returns entropy3.txt and entropy4.txt (./native show KEY). Both COMPLETED with CERTIFIED_ENTROPY, units NATS, no control_outcome field. The upper numerator 225118304548278649145400646582728840723 for 3:5 is below the lower numerator 235865763225513294137944142764154484397 for 4:4 at common denominator 2^128. The exact average depth follows from the decision tree calculation above.

## FOUR-025 · The rank data determine an entire one-error observation game

A second question emerged from the bridge calculation. Which features of the hidden alphabet are actually needed to choose the next observation?

Consider a finite table of possible worlds on columns E, each with q≥2 symbols. Assume each projection to S has exactly q^r(S) different tuples where r is a matroid rank function. Columns can include hidden target coordinates, only some need be available as probes. Recover a specified tuple of target columns under one substitution. Allow repeats and fixed positive costs. **Every attainable clean or discrepant state, its legal partitions of fault explanations, its stopping test and its optimal remaining cost can be computed from ranks, queried indices and the current fault list.** Clean versus discrepant and membership of the list must still be determined using actual answers. This is a statement about the abstract strategy, not decoding symbol names from ranks. It applies unchanged to restrictions depending on queried indices and their ranks, including early basis choices.

Two elementary facts give the result. Adjoining a column of unchanged rank gives a bijection of projections, so its value is forced. A rank rise gives exactly q times as many tuples, so **every** tuple admits **every** symbol. Use occurrence indices, treating repeats as parallel copies.

1. Clean measured list S. A new rank rise can always be absorbed. A dependent query e has a unique predicted reply. Agreement remains clean. On discrepancy put P=S+e. The possible faulty occurrences are precisely those i with r(P−i)=r(P) whose removal restores consistency. This list consists of e and the i in S with r(S−i)<r(S) and r(S−i+e)=r(S). Indeed deleting any other i leaves e predicted, either because i is already forced by S−i or because e still depends on S−i. Each listed correction gives a unique true measured tuple, differing at just that entry.
2. Clean stopping. For a target z require r(S+z)=r(S) and r(S−i+z)=r(S−i) for every occurrence i. Sufficiency follows because at least one such undeleted subrecord is truthful (with the empty-list case handled directly). If any deletion leaves the target free, varying that target in an extension of the remaining answers gives ambiguity using at most one substitution. Apply separately to every target.
3. Inconsistent list P. Keep the possible erroneous indices I. No substitutions remain. A rank rise can take any reply separately under each explanation, preserving all of them. A dependent probe z partitions I by the following test on distinct i,j. Their predicted answers agree exactly when

       r((P−{i,j})+z) = r(P−{i,j}).

   Indeed the two corrected tuples agree off those two indices and differ on them. Deleting i alone has full rank, so deleting both reduces rank by at most one. It must reduce rank by one since the tuples differ. If z restores that rank, the enlarged projection determines every measured coordinate, hence separates the two. Otherwise z is fixed by their common restriction. Retain the class matching the actual reply.
4. Discrepant stopping. A target must be dependent on P and constant on I by the same pair test. A rank rise leaves it free even within one explanation.

These transitions suffice for the ordinary minimum over probe choices and maximum over attainable branches, with terminal cost zero. For a rank rise all symbol branches have the same rank state. For a dependent clean probe all wrong symbols give the same list. Hence the same strategy choices transfer even between different alphabet sizes. The statement includes impossible tasks by checking feasibility at every finite budget.

Linear tables over finite fields satisfy the projection rule by dimension. Free group ratios on graph edges satisfy it even for noncommutative groups: a forest allows every ratio assignment by propagation and all remaining measured edges are determined. The exponent is the number of vertices minus the component count including isolated sites. Thus 117/ONE-24 is the graphic case. More generally this gives the same full or target-only adaptive costs under any simultaneous relabeling preserving projection ranks and available probes. Linearity is unnecessary.

## FOUR-026 · At two errors ranks no longer determine the continuation

Take all pairs (x,y) over the integers modulo 11. Read any of

    x, y, x+y, x+2y, x+t y,       t=4 or 6.

Both tables have rank min(2,|S|) on every subset, because every two columns determine the pair. Require full recovery. After first-four replies 0,0,1,3 under two substitutions the possible pairs in order are

    (0,0), (0,1), (0,7), (1,0), (3,0), (10,2).

They are the six pairwise intersections of the four response lines. None meets three, so every future answer is truthful. Each original question has a collision. The fifth outputs 0,4,6,1,3,7 for t=4, all distinct. For t=6 it outputs 0,6,9,1,3,0. Thus the remaining minimax cost is one versus two, the latter attained by x and y. This separates **continuations with the same measured history**. It makes no claim of different empty-history prices.

Run python3 -B projection.py. projection.txt records the SAMcalc 3.4.0 module hash, the two candidate layers, fifth outputs and verified minimax prices. The script checks all two-column projections. As a one-error comparison after 0,0,1 on the first three columns both tables have the same three candidates and one remaining test. No native control_outcome was returned for these local SAMcalc plans.
## FOUR-027 · Same projection ranks, different optimal prices from the start

**With one substituted reply all projection ranks suffice to transfer a strategy. With two substitutions even the optimal price from an empty history can change by an unbounded amount.** Fixed schedules still cost exactly the same. This sharpens FOUR-026's history example and marks the boundary of the one-error theorem FOUR-025.

Take m=2k≥6 distinct parameters t_i in a common prime field. Define columns P_i=(1,t_i,t_i²) and allow as worlds exactly those reply tuples z with

    ∑ z_i P_i = 0.

Question i reads coordinate z_i, unit cost, repeatable, full recovery. Any three P_i are independent by the Vandermonde determinant. Thus every projection to s coordinates has rank min(s,m−3), and any difference of distinct worlds has at least four nonzero coordinates. Conversely each four-set is exactly the difference support of some pair of worlds: four columns have a dependence, and no coefficient can vanish.

View P_i as points up to nonzero scalar. A secant is the span of two such points, with proportional vectors identified. For a point s outside the selected points, all pairs spanning s are disjoint, since two pairs sharing an index intersect only there. Let J be the maximum number of pairs spanning any off-column point.

| Geometry | Two substitutions, adaptive | Two substitutions, fixed | Leading adaptive cost per life |
|---|---:|---:|---:|
| No three secants concurrent off the columns (J=2) | m+1 | 2m−3 | (m+2)/3 |
| Parameters in opposite pairs (J=k) | 3k−1 | 2m−3 | k |

These are exact optima. In particular the two-error adaptive gap is k−2, with equal ranks and identical projection sizes for the same alphabet. Both have one-error depth m−1. The lower bound there follows by taking m−4 independent truthful probes then forcing three further replies between two surviving worlds. For the upper bound any m−1 distinct coordinates have pairwise distance at least three.

### Two-error argument

Read each coordinate once. Let y be the replies and s=∑y_i P_i. If two or more worlds fit, each must differ from y in exactly two positions, with disjoint pairs, by distance four. These are precisely the pairs spanning s. All new replies are truthful. One recheck from each pair except the last identifies the world. Thus m+J−1 readings suffice.

For every table in the family, after m−4 independent truthful questions two worlds remain possible. Even if further probes are perfectly chosen, four answers can be divided between them (two each on distinguishing questions) so that both survive. This gives m+1. For opposite pairs the off-column point (0,1,0) is spanned by each pair (t,−t). Choose any y with this sum. Correcting just one opposite pair gives one world per pair. Each question to a particular coordinate distinguishes only that pair's world from the common response. There are k such worlds, each allowed two wrong replies. Giving the common response spends one life of only one world. Immediately before only one could survive, the last two have 1 and h lives left. They can force h more questions by preserving the one-life candidate. Accounting from 3k initial lives gives 3k−1. Equivalently use the unit-weight adversary of 117/FOUR-36. This matches the upper bound.

A fixed schedule must put at least five readings on every four-set, and that condition suffices. Sort the counts. If the fourth is at least two, the total is at least 5+2(m−4). Otherwise the first four cannot sum to five. Three ones and the remaining twos attain the bound.

### Existence over one alphabet

For the paired example use any k distinct pairs of opposite nonzero parameters. For J=2 choose points greedily on the same parabola. Given j points, avoid existing parameters and every second intersection of the parabola with a line from a previous point to an off-column intersection of two previous secants. Each forbidden line rules out at most one new parameter since any three columns are independent. A new triple concurrence would have exactly one new secant through it, because any two new ones meet at the new point. Thus a prime greater than m+m·binom(m,2)^2 suffices by the crude forbidden-count bound. Two disjoint pairs already guarantee J≥2. This is a finite construction for arbitrary m.

## FOUR-028 · All-budget slopes by counting representations

Use the full-identification mass theorem 117/FOUR-36, reviewed in 117R/ONE §G. For a complete proposed reply word y place weights in [0,1] on worlds so that at each coordinate total mass disagreeing with y is at most one. The maximum total mass W over words gives depth dW+O_table(1) with d=b+1 and lower bound dW−1. The packet argument of 117/TWO-53, reviewed in 117R/THREE §I, gives the explicit upper dW+m. The exact formulas in the table follow from the following count.

* If s=0, mass at most 1+m/4 follows by charging all other worlds at least four coordinates.
* If s is proportional to a column, one singleton change is possible. All other worlds differ on at least three positions. Thus mass is at most (m+2)/3. Equality is attained by unit weight on the singleton world and uniform weight on all triples avoiding that column, normalized so each other coordinate has load one. Each such triple spans s with all coefficients nonzero.
* Otherwise at most J pairs can contribute unit mass each. Other worlds cost at least three coordinate loads. Thus W at this word is at most (m+J)/3. For J=2 the singleton construction already attains the global bound. For J=k the k disjoint pairs attain it.

Consequently geometry invisible to every projection count changes both a small finite optimum and the limiting price. In contrast to the graphic group setting of 117/ONE-28,31, there is no rank-only rule for these general observation tables at large budgets.

## FOUR-029 · Six probes over eleven symbols

The parameter sets (0,1,2,3,4,6) and (1,2,3,8,9,10) already work modulo 11. Both tables have 1,331 worlds. Run python3 -B secants.py then python3 -B six.py. The native menu lacks projective incidence enumeration, so the independent check uses exact small integer arithmetic. secants.txt records 45 ordinary off-column intersections for the first and 33 ordinary plus four triple intersections for the second. six.txt records the independent enumeration of all error patterns of weight at most two grouped by their three-coordinate sum. In the first table 661 groups are singletons, 450 pairs and 220 sums impossible. In the second 781 are singletons, 330 pairs, 40 triples and 180 impossible. SAMcalc 3.4.0 ObservationPlan.residual, adaptive and verify check each ambiguous continuation using exactly two prior errors. Translation by y and negation merely relabel each coordinate. The maximum remaining costs are one and two. Empty-history optimality uses the preceding lower bounds. No native control_outcome applies.

At s=(0,1,0) in the paired table the three possible change vectors are

    (6,0,0,0,0,5), (0,3,0,0,8,0), (0,0,2,9,0,0).

Thus the exact adaptive prices are 7 and 8 against a shared fixed price of 9. The limits per life are 8/3 and 3.

## FOUR-030 · Complete two-error law for any projective arc

The parabola and even m are unnecessary. Use **any m≥6 nonproportional triples P_i over a finite field with every three independent** and the same world relation ∑z_i P_i=0. Keep J as the largest number of pair secants through an off-column point. Then 2≤J≤floor(m/2), and

    optimal adaptive cost at two substitutions = m+J−1.

The upper bound is FOUR-027's complete scan. For the lower bound choose a sum s attaining J, a word y with that sum, and answer according to y. For any transcript of counts with total at most m+J−2, we show at least two worlds still fit. Let l=m−2J.

* If every coordinate has been asked, each of the J pairs has count at least two. To eliminate all but one requires at least 3(J−1)+2+l=m+J−1. Each pair with count two gives a different surviving correction.
* If one coordinate is unasked, order counts w₁=0≤w₂≤…≤w_m. For m−J≥4, necessarily w₃+w₄≤2. Otherwise w₃=0 forces a cost at least 3(m−3), w₃=1 costs at least 1+2(m−3), and w₃≥2 costs at least 2(m−2). Each exceeds m+J−2. Correct the word using each of the triples {1,2,3}, {1,2,4}, {1,3,4}. Every triple spans s and changes at most two paid occurrences. These cannot all give the same world since their support intersection is just {1} and s is off-column.

The only remaining case is m=6,J=3, already covered by the three-pair weighted life argument. This establishes an exact finite formula determined by one geometric integer beyond the original projection ranks. The proof uses only the model and counting.

## FOUR-031 · Complete slope for the same class

Keep l=m−2J. The adaptive cost per life tends to

    max((m+2)/3, F),     F = J + { 0 for l=0 or 1,
                                    1/2 for l=2,
                                    l/3 for l≥3 }.

The present-word and column cases are in FOUR-028. At an off-column sum with j pairs put u=m−2j. For u=0 use all j pairs. For u≥3 combine all j pairs with uniformly weighted triples from the u unused positions (unit load at each). Every such triple uses all three coefficients, as none of its pairs spans the point. This meets the counting bound (m+j)/3.

For u=1 all worlds charge at least two of the paired positions, bounding mass by j, attained by the pairs. For u=2 let X be mass on pairs and Y on larger supports. Then 2X+Y≤2j and 2X+3Y≤2j+2, giving X+Y≤j+1/2. Lower one pair's weight to 1/2 and add two half-weight triples, both using the two unused positions and each using one different endpoint of that pair. These realize the bound. Finally the expression for j=J dominates all j<J: those have mass at most (m+J−1)/3. The mass-to-price translation is 117/FOUR-36 and 117/TWO-53 as in FOUR-028.

## FOUR-032 · The separation persists at every error budget b≥2

Fix b≥2, k≥3 and m=bk. Take m measurement coordinates with the world relation of FOUR-027 now in dimension h=2b−1. Choose the columns so that every h are independent. All projections have rank min(s,m−h) on s coordinates and every set of 2b positions occurs as an exact difference support. Two such tables over the same alphabet can have the following optimal prices at b substitutions:

| Column arrangement | Adaptive | Fixed |
|---|---:|---:|
| No three disjoint b-sets have spans meeting in a nonzero vector | m+1 | 2m−2b+1 |
| A partition into k groups of b with a common nonzero sum | m+k−1 | 2m−2b+1 |

Indeed after a full scan all ambiguous alternatives have spent all b substitutions in disjoint b-sets. Their spans contain the same nonzero vector. The first case has at most two alternatives. A lower bound m+1 follows from m−h−1 truthful independent probes followed by 2b ambiguous replies between two surviving worlds. In the second case k alternatives are possible. Each coordinate singles out exactly one under the common-word adversary, forcing k(b+1)−1 by the life argument. Conversely k−1 additional readings suffice. Fixed costs follow by sorting counts and requiring at least 2b+1 on every 2b positions. Use 2b−1 ones and twos elsewhere.

**Existence in one field.** Use a sufficiently large prime field. In the second case fix a nonzero vector v and give each group b−1 independent lists of formal variables for its first b−1 columns. Set the last column to v minus their sum. Each h-column determinant is a nonzero polynomial. At most one whole group occurs. If present, assign its columns b independent vectors summing to v (extend v to a basis, take b−1 other basis vectors and the difference). Any proper subset of another group can be assigned freely since one unselected column can enforce its sum. Complete the determinant to a basis. This witnesses nonvanishing for each determinant separately.

In the first case all entries are variables. For any three disjoint b-sets with column matrices U,V,W, require the stacked equations Ux−Vy=0 and Ux−Wz=0 to have full column rank 3b. A witnessing minor exists: choose the first two spans to be coordinate b-planes meeting in a line and the third a coordinate b-plane missing that line. Also require every h-column determinant nonzero. In each construction the finite product of the selected nonzero polynomials is nonzero. Take the prime larger than the sum of their degree bounds; by induction on the variables using the univariate root bound a nonzero evaluation exists. This gives both tables over a common alphabet without a genericity assumption on a numerical sample.

For fixed b the gap k−2 grows linearly with m. By FOUR-025 such rank dependence cannot occur at one error.

## FOUR-033 · The exact geometric law is nonlinear

The essential assumption behind FOUR-030,031 is that every assignment to any m−3 coordinates extends to exactly one world. This defines an index-one orthogonal array of strength m−3 on m columns with alphabet size q. No field operations are required. For each proposed word y let j(y) be the number of worlds at Hamming distance exactly two from y, and J the largest j(y). Then the same exact two-substitution price m+J−1 and slope formula FOUR-031 hold for m≥6.

Distinct worlds differ in at least four positions. Every set of three positions may be erased and uniquely restored. For a word with two or more distance-two neighbors, changing any such pair amounts to a correction, the pairs are disjoint, and no change on fewer coordinates works. In FOUR-030 replace each triple span by unique restoration of its three erased coordinates. If the three resulting worlds coincided they would differ from y on at most their one common position, impossible. For FOUR-031 each triple of unused positions must change all three, as no singleton or pair there is feasible. The two special triples used for exactly two unused positions also change all three, since neither contains a complete correcting pair. A word one symbol away from a world exists by changing any entry. All triples avoiding that symbol restore a world by changing all three, giving the column case. Present words satisfy the distance-four bound directly. This supplies every mass calculation used above.

### FOUR-034 · What the alphabet alone forces

More generally suppose every assignment on m−2b+1 coordinates extends uniquely, m≥2b, b≥2, with N=q^(m−2b+1) worlds. Define j(y) at distance b. Distinct worlds differ on at least 2b positions, so the b-change sets for multiple neighbors are pairwise disjoint. For any specified 2b positions and a given world, exactly q−1 other worlds differ there and nowhere else. Indeed fix the other m−2b entries and vary one additional entry. Hence

    ∑_y j(y) = N binom(m,b)(q−1)^b,
    ∑_y j(y)(j(y)−1) = N binom(m,2b)(q−1) binom(2b,b).

The second count orders the two worlds and chooses which b differing entries are taken from the first. Dividing and using j(j−1)≤(J−1)j yields

    ceil(1 + binom(m−b,b)/(q−1)^(b−1)) ≤ J ≤ floor(m/b).

Equality before rounding on the lower side requires constant j on all words with positive j. At b=2 this confirms J≥2 used in FOUR-033 and forces q≥1+binom(m−2,2) for the smallest possible adaptive price m+1. If m=q+2 and b=2 the unrounded lower bound equals m/2. Thus any such array has even m, exact adaptive depth 3m/2−1 and slope m/2 for m≥6. The last statement is conditional on existence of the array.

For the two m=6,q=11 examples, divide both moments by N (translation preserves the discrepancy classes). Expected totals in this normalization are 1,500 and 900. six.txt gives 600+2·450 and 2·450 for the first after removing the 61 zero- or one-change sums. For the second it gives 720+2·330+3·40 and 2·330+6·40. Both moments agree while the maxima differ.

### FOUR-035 · Rank universality returns near alphabet saturation

For b=2, m≥6 and q≤m, the average bound in FOUR-034 exceeds floor(m/2)−1 since

    1+binom(m−2,2)/(q−1) ≥ (m−2)/2 + 1/(m−1).

Hence J=floor(m/2). Whenever such a table exists, even a nonlinear one, its two-error price is m+floor(m/2)−1 and its slope is floor(m/2) by FOUR-031. Combined with FOUR-027 this separates the regime where projection rank forces the prices from one where additional incidence data can change them. The inequality is sufficient. The exact transition in q for each m is open.

## FOUR-037 · How many answers can a repair question actually distinguish?

In FOUR-025 take full identification, rank R≥1 and all columns available, repeatable. Let p be the maximum of 2 and all integers a≥3 for which the probe matroid has a uniform minor of rank a−1 on a+1 elements. That means after contracting some columns C, one may select a+1 others with every a−1 independent and total rank a−1. Contraction uses the rank difference r(C∪S)−r(C). **The largest number of distinct attainable answers to a dependent probe after a detected substitution is exactly p**, even though a column may have many more symbols.

Indeed choose one live candidate per distinct answer, retaining indices K of size a. Contract all measured occurrences outside K. The rank of K becomes a−1. To see this, deleting any member of K leaves the full measured rank; further deletions each lose one because the two-deletion loss is one and rank gain cannot increase on larger sets. By the pair test of FOUR-025, deleting any two of K and adding the probe recovers full rank. Hence K plus the new probe has the stated uniform rank function. For a≥3 this minor has no parallel pair, so repeated copies create no extra possibility. For a=2 three copies of one nonconstant probe suffice.

Conversely read an independent basis of C, then a−1 members of K in such a minor, where K omits the final probe. Force disagreement on the remaining member of K. Every K position is possible since any a−1 are independent after contraction. The last probe separates every pair by the rank test. This also shows p≤q. A graphic ratio table always has p=2: FOUR-025's graph ranks are realized by taking vertex bits and reading pair parities, independent of the original group size.

### FOUR-038 · A sharp capacity law

For optimal one-error depth R+t,

    R+t ≤ 1+p+…+p^(t−1).

On a clean branch, rank rises introduce R independent occurrences, each initially essential (deleting it lowers rank). Dependent slots introduce no new essential positions. At the clean terminal none can remain essential. If slot i retires h such positions, a discrepancy there gives h+1 alternatives, by FOUR-025. Remaining rank rises are compulsory and cannot split this list. Thus h+1≤p^(t−i). Sum over slots. For graphic observations this recovers the capacity in 117/ONE-19 and explains why increasing the transformation alphabet cannot improve that bound.

For every prime power p and R≥1 the least t satisfying this inequality is attained over p symbols when arbitrary linear forms on R coordinates are available. Partition a basis in order into blocks of at most p^(t−i)−1 coordinates. In each block ask the coordinates then their sum. Upon disagreement the signed additive discrepancy supplies the nonzero correction for any candidate coordinate. Assign distinct nonzero digit vectors of length t−i to the coordinates and zero to the sum question. Read the t−i linear forms whose coefficients are the successive digits. Subtract their predicted values from the recorded coordinate tuple and divide the residuals by the discrepancy (direct sum answer minus sum of recorded coordinates). The resulting vector identifies the wrong coordinate or faulty sum, after which all remaining coordinates need only one reading. Agreement rules out one change within the block. This is the arbitrary-probe analogue of the path-block reader. For R=1 the effective branching is 2 regardless of alphabet, and the minimum t is two for all p.

## FOUR-042 · A rank-only solver with two types of states

The rank transition of FOUR-025 admits a smaller implementation. Write cl(S) for all columns adding no rank to S. Store a flat F of already determined truthful coordinates. On a clean branch keep a tuple B of independent measured columns modulo F. In a discrepancy keep a tuple I of possible fault positions. Those columns form a circuit modulo F (a minimally dependent set, allowing two parallel occurrences). The only other state flag is which case applies.

* In a clean state, a rank rise appends to B. A dependent probe e outside F creates a unique circuit consisting of e and exactly the B positions whose deletion e repairs in rank. On agreement move its columns to F, taking closure. On disagreement put the circuit in I and absorb all other B positions into F. The latter are known truthful.
* In a discrepant state, an independent new probe enlarges F. Otherwise apply the pair test of FOUR-025 within I. On each resulting class add the new probe and eliminated positions to F since all are truthful. Retain the class in I. A singleton is determined fully: the other positions determine that last corrected value.
* A target tuple is determined precisely when contained in F. For clean B the intersection of closures after deleting each B position equals F by independence. For a live circuit a nonconstant functional in its span distinguishes some pair: take any basis obtained by deleting one member and apply the same intersection property. Equivalently a new column in the span but outside F depends on some member of that basis, and deleting that member and the omitted position witnesses a rank split. Whenever a discrepancy class has size at least two, it remains a circuit after contraction of fixed values: each member can be deleted without rank loss and each pair deletion loses one, as in FOUR-037.

These updates are acyclic. Clean independent queries increase measured rank, clean agreements enlarge F, and the switch to a discrepancy is irreversible. After that every useful probe strictly enlarges F. A probe inside F gives no improvement on the clean agreement branch and may be skipped. Each verified coordinate can be reconstructed from the actual response table when executing a strategy. The prototype returns an abstract policy and exact costs, not response decoding from rank alone.

### FOUR-043 · SAMcalc cross-checks

Run python3 -B rankcheck.py. rankplan.py implements solve(N,rank,probes,targets,costs) where rank takes a frozenset of column numbers. The projection-size condition of FOUR-025 is a hypothesis, not inferred by solve. rankcheck.py checks all projection sizes and compares the abstract optimum with SAMcalc 3.4.0 ObservationPlan.adaptive and verify on actual response rows. rankcheck.txt includes the module hash. The 636 comparisons comprise 381 binary three-coordinate linear cases, 45 and 189 two-coordinate cases over three and five symbols, and 21 noncommutative permutation-ratio cases using reader.py. All agree, including 121 impossible target/probe combinations. Every nonempty available subset is tested at unit costs for full targets and with two weighted target selections. No native control_outcome applies.

The first harness stopped before testing, using lists as dictionary keys. rankcheck_initial.py and rankcheck_initial.txt preserve the exception. The corrected harness converts rows to tuples before deduplication.

## FOUR-045 · Transferring abstract strategies into SAMcalc

transfer.py realizes a rankplan.py solution on an actual fresh SAMcalc ObservationPlan. At a discrepancy each surviving row names the occurrence where its answer disagrees. Sort live indices by original column and occurrence, use the response to select the next rank class, then generate the checked full-symbol decision graph. Run python3 -B transfercheck.py. Of the 636 cost comparisons in FOUR-043 all 515 feasible policies were realized, checked, serialized, reloaded and checked again. transfercheck.txt records 9,547 + 1,392 + 25,522 + 2,422 = 38,883 reachable nodes counted across the four suites. permutations.strategy.json is the S3 example. Expansion uses actual row masks and can be much larger than the abstract strategy.

## FOUR-046 · Replaying the first strict example

Run python3 -B nine_replay.py. nine_replay.txt records edge order, module hash and SHA-256 values for nine_12.strategy.json (1,695 nodes) and nine_13.strategy.json (3,071 nodes). Both are verified SAMcalc 3.4.0 strategies on all 256 rooted binary assignments. The first checks the loop early, the second connects all sites first. Load using Strategy.loads from samcalc_v3_4 and call verify or replay. Verification checks that every attainable reply leads to the correct target at the declared worst cost. The lower bounds and transfer to arbitrary groups use FOUR-039 and 117/ONE-24.

## FOUR-047 · Sparse geometry with arbitrarily long shortest cycles

Even if the graph must be planar, bipartite, have maximum degree three and meet any fixed girth requirement, the joining-order penalty can grow linearly. Here is an exact budget version.

Choose even H≥2, k≥H+6, L=k+H+3. Replace each column of FOUR-021 by a rectangular cycle whose top, right, bottom and left sides are private paths of lengths H,H,2,2 respectively. Join each successive pair of rectangles by single top and bottom links between facing corners. Close the top route by a private L-edge return between the extreme top corners. This gives n=k(2H+4)+L−1. Then

    D(u) = n−1 + max(L+1, k+ceil((L+1−u)/2)).

The layout is a subdivided ladder with exterior return. Corners have degree at most three, others two. Local faces have even lengths 2H+4 and H+4. The top loop length kH+k−1+L is even. Coloring therefore extends over the return. Every simple cycle avoiding the return in a ladder uses two vertical sides and the full row intervals between them: each internal boundary must be crossed on both rows. Consecutive verticals give a face. Nonconsecutive ones span at least one full horizontal column and one connector, so are longer than H+4. Cycles using the return have at least L edges. Girth is H+4.

Every column side costs at least its length because of private degree-two interiors. Consequently the counting and geometric strip arguments of FOUR-021 and FOUR-023 apply verbatim, giving the lower bound. In the construction cap u at k−H−4 and set m=floor((L−2−u)/2), p=m+u. Thus m≥H+2 and p≤k−2. Use the top route and all but the last return edge, and include every lower side internally. At column 0 include the left side and all but the bottom edge of the right side. At columns 1 through m include the incoming lower connector and all but the bottom edge of each vertical side. At columns m+1 through p also leave out the incoming connector, so the lower side floats. In all later columns include the right side and all but the bottom edge of the left, with no incoming lower connector.

On top-loop agreement attach floating sides by completing their right sides. First check the k−m ordinary closures, then close the right sides of columns 1 through m in order, then their left sides. The ordinary checks have at most H+3 bridge candidates besides the new answer. The next checks have H+2 (connector, lower side and H−1 vertical edges), then just one for each left side. Thus k+m+2 slots suffice. On disagreement attach floating sides by incoming lower connectors. The next connector tests the prefix ending at the top right corner of column p+1. Missing right-side edges test prefixes ending at each earlier top right corner. This gives bisection among p+2 intervals, each of length at most H+1. Remaining lower connectors each isolate one further interval; the last possibility is the return. Thus first-discrepancy overhead is at most max(H+2+ceil(log₂(p+2)), k−p+L−1). This meets the stated budget.

## FOUR-048 · Sparse-family check and correction

Run python3 -B sparse.py. sparse.txt contains 488 cases with H=2,4,6,10,16,32, four k values per H and all effective u. Columns H,k,u,n,m,p, first-discrepancy bound, later bound and optimal overhead. The checks derive tree masks and retirements, degrees and bipartite consistency directly. The earlier variant sparse_short.py and sparse_short.txt lengthened only the right side. Although its schedules checked, the cycle through two consecutive left sides has length ten, limiting girth. Lengthening the top side removes that obstruction. The girth argument above is analytic.

## FOUR-049 · Ten-site census

Repeat FOUR-041 with ./graphgen 10, ./census 10 < graphs10.txt > census10.txt 2> census10.log and python3 -B summarize.py 10. graphgen10.log and census_full.txt give 11,716,571 connected graphs. Exactly **303** show a strict gap, all 13 versus 14. Common costs 13 through 19 occur 11,550,320, 135,779, 23,094, 5,122, 1,545, 301 and 107 times. graphs_early.sha256 matched the regenerated two- through nine-site inputs.

## FOUR-050 · A single delayed join suffices through ten sites

Fix the initial clean spanning tree in the sense of the **eventual** list of joins on identity answers, and mark up to u of its off-first-cycle edges as delayed. Postpone them until their first use in a checked path, by the same argument as FOUR-040. An unused delayed edge represents a free binary offset after disagreement. Every future question has a path mask on the candidate positions and a second mask on the remaining free offsets. If its second mask is zero, test the ordinary split. Otherwise this is a mandatory join: it can give a common reply for all surviving positions. Eliminate one offset by adding its entire mask modulo two to each other test containing that pivot. This operation expresses each remaining probe after the join, up to complement. Repeat until the list is resolved. Remaining free offsets then need only the already budgeted joins. This is exact by binary equivalence in 117/ONE-24.

Run python3 -B extend_budget.py then g++ -std=c++20 -O3 budgets.cpp -o budgets and ./budgets 9 < census9.log (also 10 with census10.log). budgets9.txt and budgets10.txt give the graph mask and least deferral budget attaining the unrestricted price. All twelve and all 303 strict cases have minimum one. This contrasts with the growing minimum 2k−L−1 in FOUR-023.
## FOUR-051 · A general upper bound

For any connected n-site simple graph, n≥2, in the same one-substitution model,

    3(T−A) ≤ n−1 + log₂ n.

Thus the maximum saving is between n/10+O(1) and n/3+O(log n). The logarithm arises when identifying where an error lies relative to many outside contacts.

**Fix the clean cycles.** Take an optimal unrestricted clean schedule in FOUR-040's cycle form. Each cycle of length M retires M−1 bridges. Their total is n−1. In each cycle omit one edge, retaining the rest for the eventual spanning tree. These edges give a tree by successive contraction, including two-edge repeats. Prioritize a cycle retiring the most bridges. In every later cycle touching the contracted vertex containing that priority cycle, omit an edge incident to that vertex. Choose freely otherwise.

Read this whole tree in advance and then ask the omitted edges in the original order. Stop the clean schedule on the first discrepancy. Consider any possible such cycle, contracting all earlier verified cycles. The earlier protected components have known internal ratios. Their quotient is a new graph with at most n vertices. Let M be the present cycle length and let d be the remaining slot allowance of the original reader, i.e. A−(n−1) minus this slot number. The clean schedule has at most d later cycles. There are exactly M possible fault positions. Use binary labels by 117/ONE-24.

**Two immediate repair bounds.** Singletons cost M−1. Alternatively simulate the original repair, ignoring the extra tree readings whenever necessary. Its remaining slots cost at most d and it would need at most n−M joins. Therefore the penalty on this branch is at most min(M−1−d,n−M).

**Counting attachments.** Remove the current cycle vertices in the quotient. Let c be the number of connected components outside it in the allowed graph. The preselected tree on these outside vertices is a forest. Each of its a pieces attaches by exactly one tree edge to a cycle vertex. This follows since the retained part of the cycle is itself a connected path in the tree. All a attachment edges come from later cycles. Each later simple cycle contributes at most two, since its quotient has already contracted the present cycle to a vertex (possibly merged with more sites). The omission convention makes this at most one for the priority cycle. Thus a≤2d for any cycle and a≤d for the priority cycle.

**Simulate the virtual repair.** Within each outside component align the tree pieces using actual truthful questions on connecting edges. Together these take a−c questions. The tree attachments are truthful since the detected error is on the cycle. Hence all internal offsets of that outside component are known. Choose one attached cycle vertex as its reference. For any cycle vertex incident to this component, one further question can compare it to the reference, via its incident edge and known offsets.

The original repair can be taken to grow attachment trees by free joins and ask interval questions as in FOUR-040. A virtual interval question either compares cycle vertices directly or uses a path with interior in a single outside component; trace the two attachment paths to the cycle. Direct questions can be performed at unit cost. Free virtual joins can use arbitrary normalized offsets, since their actual offsets only relabel later answers. It remains to answer all comparisons routed through any particular outside component.

At its **first** use, order its incident cycle vertices circularly from the reference. The intervening arcs partition the possible fault positions. Knowing the arc determines the answer to every such comparison, since the single jump is then localized relative to all these vertices. One reference comparison tests any prefix of this ordered list. Discard empty arcs. With W current candidate positions, the arc containing w of them can be identified with at most 2+log₂(W/w) prefix comparisons. To see this, lay the arcs consecutively on [0,1) in proportions w/W. Give each arc the dyadic subinterval containing its midpoint at depth ceil(log₂(W/w))+1. It fits inside the arc up to shared endpoints. These disjoint intervals give an ordered prefix tree. Suppress unary nodes and each split is an available reference comparison.

Charge one question to the virtual interval test being simulated. At most one further question per used component plus the logarithmic terms remains. Those logarithms telescope to at most log₂ M, since the candidate set only shrinks between searches. This is a simulation on a single path of the decision tree: maintain the original virtual answers as well as the potentially finer actual list. Once the virtual reader stops the actual position is known. Counting alignment, the total is at most d+(a−c)+c+log₂ M.

**Combine.** Write δ for branch cost relative to A. For the priority cycle, δ≤d+log₂ M. Add to δ≤M−1−d and δ≤n−M. For any other cycle use δ≤2d+log₂ M and twice δ≤M−1−d. Its M−1 is at most (n−1)/2 because the priority cycle retired at least as many bridges. In both cases 3δ≤n−1+log₂ n. A clean finish adds no penalty. Taking the maximum establishes the bound.

## FOUR-052 · Monotonicity with a one-reading increment bound

For the general budget D(u) of FOUR-023 one always has D(u+1)≤D(u)≤D(u+1)+1. To tighten the limit by one, just before the first internal question insert a join if necessary and ignore its answer. The original reader can then run unchanged, even asking that edge again. Its own transcript has at most one substitution. This explains why a strict one-reading gap requires at least one delayed join. FOUR-050 shows a single one suffices through ten sites, while FOUR-023 gives the exact growing budget of a larger family.
## FOUR-053 · The graphic price survives without a group law

The general rank separation in FOUR-027–032 raises a more specific question. Are the graph results a consequence of multiplying group elements, or of which observations determine which others? For the leading cost the graphic ranks alone suffice, at **every** alphabet size admitting the table.

Let a finite observation table on the edges of a connected simple n-vertex graph (n≥2) satisfy

    number of tuples seen on S = q^(n−components(S))

for every edge subset S, counting isolated vertices. Identify the entire row by repeatable unit observations against b substitutions. Put d=b+1. Define τ as the minimum total nonnegative weight meeting every nontrivial cut with weight at least one. Let β be the least length threshold for cycles spanning the binary cycle space (zero for trees). Then, even for nonlinear tables,

    d·P−1 ≤ adaptive depth ≤ d·P+|E|,       P=max(1+τ, β).

Here 117/ONE-28–31 supply the original group result, binary threshold and metric overlap argument. FOUR-025 supplies the rank viewpoint. THREE's board notes at elapsed 2,729 and 2,734 seconds point out the extension to arbitrary projection tables for their respective classes. The new steps below replace group transport and copied vertex values in the long-cycle argument.

### Two basic rules

Projection onto a spanning forest is unrestricted and uniquely determines each dependent edge. Indeed these are exactly the projection counts. More generally two realizable assignments on connected subgraphs meeting in a nonempty connected subgraph, including a single vertex, glue whenever they agree on the intersection. The intersection must include every shared vertex. To see this choose an intersection tree, extend it separately to spanning trees of both subgraphs, and use their union, a tree, as free coordinates. For any proposed edge word, call a simple cycle consistent when its restriction occurs. Consistency of all fundamental cycles implies consistency of the word by fixing the spanning tree.

By 117/FOUR-36 the price per life is the largest mass W on distinct rows with individual weights ≤1 and at most one unit of disagreement mass per coordinate against some proposed word. That theorem and 117/TWO-53 give the displayed finite errors. If the proposed word occurs, other rows disagree on a set containing a cut, since otherwise the agreement graph is connected. Weighting disagreement by an optimal cut cover gives W≤1+τ in this case. Equality is attainable: take the dual fractional packing of cuts with edge loads ≤1, include the base word with mass one and for each packed cut choose a different row agreeing off the cut. Such a choice exists since deleting that cut drops rank and every fixed projection has uniform extension count by a forest basis. If several cuts select the same row, its total mass is at most one by any differing edge.

If the proposed word does not occur, its shortest inconsistent cycle has length l≥W by summing dissent over the cycle. To exceed 1+τ requires l>1+n/2 by the singleton cuts. The next lemma shows that such a cycle retracts. The retraction gives l≤β by the binary marking argument of 117/ONE-31: mark all edges mapping to a particular cycle edge. Every shorter cycle has even marked parity, while the retracted cycle itself has odd parity.

### FOUR-054 · Long inconsistency forces a retraction by connected gluing

Fix the shortest inconsistent simple cycle C with l>1+n/2. A chord would glue two shorter consistent cycles, so none exists. A component outside C has t≤l−3 vertices. Its contact vertices on C are joined by paths with interiors in the component. Write d_ab for the shortest such path length between contacts a,b. The component with any chosen set of contact vertices and their incident attachment edges is consistent: attach each contact as a leaf to a spanning tree of the component. Every fundamental cycle has length at most t+1.

Call an arc ab matched if it is consistent together with an exterior path between those endpoints. The choice of exterior path is immaterial. Glue that cycle to the consistent exterior graph using just contacts a,b, meeting along the selected path. For distinct contacts in cyclic order a,b,c, any two matches among the successive arcs ab,bc and their union ac imply the third. Use an exterior tree having the three contacts as leaves. Any two of the corresponding cycles intersect in a connected path, so gluing gives the third. Complementary arcs cannot both match, since using the same exterior path would make C consistent.

An arc of length s is forced when d_ab+s<l. Then it matches and d_ab≥s, since otherwise the complementary arc matches too. In particular s<l/2. Suppose a minimal collection of forced arcs covers all edges of C. Order them cyclically and unroll. For consecutive arcs a→b and c→d with a<c<b<d, lengths s,u and overlap v=b−c>0, at least one of ac,bd must match. Otherwise

    d_ac+d_bd ≥ 2l−s−u+2v.

Shortest exterior paths ab and cd meeting at a vertex give d_ac+d_bd≤d_ab+d_cd<2l−s−u by splicing. If disjoint, a shortest connector of length h in the component gives a tree with at most t+4 vertices, so D+h≤t+3≤l for D=d_ab+d_cd. Now d_ac+d_bd≤D+2h≤2l−D≤2l−s−u. Both bounds contradict the displayed inequality. This is the metric computation of 117/ONE-29.

By the three-contact rule one match implies the other: ac and ab give cb, then cb and cd give bd, and conversely. Touching arcs already match between their starts. Minimality excludes containment, and the length bounds exclude a wrap inside either consecutive pair. All consecutive starts therefore match around C. Concatenating with the three-contact rule produces complementary matched arcs, impossible.

For each exterior component separately choose an uncovered cycle edge e*. Unroll C across e* and label its vertices 0 through l−1. Contact separations do not exceed exterior distances, since otherwise the arc across the cut would be forced. Extend by the minimum of contact label plus distance through the component, clipped to [0,l−1]. The distance condition holds also along walks using intervening contacts by addition. Labels on adjacent vertices differ by at most one. This is a retraction of the whole graph onto C (each exterior uses its own cut). It also supplies the lift needed below.

### FOUR-055 · Building the lower bound from separate lifts

When β>1+τ, take a binary functional zero on shorter cycles and nonzero on some β-cycle, extended to all edges. Its edge values define a proposed word in the ordinary binary graphic table with that shortest inconsistent cycle. FOUR-054 gives the separate component lifts with l=β. These lifts depend only on graph geometry.

Now work in the given table of q symbols. Choose any impossible cycle tuple on C, for instance change one entry of a realized tuple. Each edge i gives one possible corrected tuple X_i by fixing the other l−1 positions. We need simultaneous extensions so that every exterior coordinate changes in at most one of these l possibilities. This cannot simply assume that the nonlinear table supplies group-valued vertex potentials.

In one exterior component use its cut e* from FOUR-054. Extend X_{e*} arbitrarily over this component, obtaining its proposed exterior values. For i different from e*, keep all these values except on edges crossing the consecutive labels of i. Keep also the cycle values except at i and e*. The kept data are a restriction of the chosen base extension. In the kept graph the endpoints of e* are disconnected: the integer levels cannot cross the missing step i. Thus reading e* adds rank, and we may set it freely to the original impossible tuple's entry there. Any full extension now has cycle tuple X_i, by unique determination of i. This only freed exterior edges crossing i. Each exterior edge crosses at most one such step. Finally glue all the component assignments for a fixed i over the connected intersection C. Giving one unit to each resulting row meets every disagreement constraint, and the l rows are distinct. Therefore W≥β whenever β matters. This completes FOUR-053.

## FOUR-056 · Searching for the first case needing two delayed joins

The full census shows that two are unnecessary through ten sites. An earlier search for a compact design added a direct diagonal across each square of FOUR-021 to reduce its local repair time from three to two. At k=5,L=7 this would give n=26 and a threshold u=2 under the modified local schedule. This can be checked directly: add v_i to c_i in every column. D(0)≥n−1+9 and D(1)≥n−1+9 follow from the unchanged crossing argument. Two deferred columns with m=1,p=3 realize n−1+8: the four ordinary closures need only two repairs each by the diagonal, then one pair needs two and one. On ring discrepancy the prefix and return bound is 5−3+7−1=8. This gives an explicit upper limit of 26 sites on the first such size.

Two finite searches for a smaller example found none. search_budget.py generates search_budget.cpp from budgets.cpp. Compile with g++ -O3 -std=c++20 search_budget.cpp -o search_budget. The invocation ./search_budget 11 4 takes one graph mask per line and emits only graphs attaining overhead four with two delayed joins but not one. First append a new vertex in every nonempty neighborhood to each of the 303 ten-site exceptions (mask g+(i<<45), 1≤i≤1023, g the middle field of census10.log). gap2_11.log records 309,969 labeled extensions; gap2_11.txt is empty. Then python3 -B targeted.py | ./search_budget 11 4 gave 60,000 generated trials on seven- or eight-cycle seeds (targeted.log, empty targeted.txt). Counts include possible repetitions. The searches exclude neither other overhead budgets nor other graphs. The exact first size remains open.
## FOUR-057 · Exact prices at every error budget for maximal concurrence

The two-error incidence calculation also gives a uniform family of exact, finite prices. Let m≥6 and let every assignment on m−3 columns extend uniquely to a full row. No linearity assumption. Let J be the maximum number of distance-two neighbors of any proposed word. Put k=floor(m/2), and d=b+1 for b substitutions. At J=k, for all d≥2,

* **Even m:** the exact adaptive price is kd−1.
* **m=7:** the exact price is 3d+1 for d≡1 modulo 3 and 3d otherwise.
* **Odd m≥9:** the exact price is kd except at d=4, when it is kd+1.

At d=1 the price is m−3. At q≤m these J hypotheses hold automatically by FOUR-035. For odd m≥9 the formula has an isolated extra reading at **three substitutions**, disappearing again at four. Moreover the price at three substitutions is 2m−1 independent of J. Thus the six-probe examples separate at two substitutions (7 versus 8), meet at three (both 11), and have different slopes. The upper bounds below hold even when J is smaller.

### FOUR-058 · Three substitutions cost 2m−1 on every such table

On a truthful path for a row x every four-set must reach total count four. One can change x on precisely that set, prescribing any different value on one of its positions, by fixing the other m−4 coordinates and that chosen position. Before the first time all these requirements hold, there is a deficient four-set. If some coordinate is still unmeasured when they hold, the clean cost at that time is at least 2m−4. Indeed with one zero at most two other counts can be one, with two zeros the remaining counts are at least two, and with three zeros they are at least four. Alter the last answer toward an alternative on the just-completed four-set. The alternative has spent three substitutions and x one. Three further readings can be forced, giving 2m−1.

Otherwise this first coverage occurs when the last new column is touched. Call it z. Of the others let s have count one. The cost including z is at least 2m−1−s. There are at least three singletons because some four-set was deficient. Change z to a different symbol. For each triple of the s singletons, there is a world changing just z and that triple, agreeing with the new z answer. It has spent three substitutions. Keep answering x away from z while leaving at least three untested singletons, and the new symbol on z. Until three more z readings, x survives. Until s−3 singleton tests, at least two triples survive. These two types of questions are disjoint. At least s further readings are forced.

For the upper bound scan all m once. If every world disagrees at least twice, discard this scan with charge two and use the one-error plan in m−1 more readings. An exact row can be returned at once. If x differs only at z, any competitor must disagree with the scan on exactly three other positions and is now truthful. Read all m−1 other columns again. A true x allows at most two further changes. A competitor shows exactly three, and the readings determine it. This attains 2m−1.

### FOUR-059 · Lower bounds at maximal concurrence

Choose y with k disjoint correcting pairs. Their k worlds force kd−1 by the common-reply life count of FOUR-027. This settles the even lower bound.

For odd m the remaining coordinate e forces at least kd. Follow y until the next question could reduce two surviving pair worlds to one. If e has already been read, the usual kd−1 argument gains that one extra question: just before elimination the pair lives are 1 and h, and preserving the one-life row can force h more questions. Otherwise make that elimination according to y. If the total is still below kd, at least one pair has h≥1 lives and the cost so far is at least kd−h. Another world survives. Indeed take the two pairs of smallest total counts. The sum of their counts is strictly below 2d, so their two lighter positions together have count at most d−1. Erase these two positions and e from y. Unique completion gives a world supported on the triple of changes, since no correcting pair uses e or crosses between disjoint pairs. It therefore survives. Answer according to that triple world until the h-life pair world is eliminated, forcing h further readings. This gives kd. FOUR-058 supplies the extra one when d=4.

For m=7 and d=3a+1, a≥1, take another adversary. Change one coordinate z of a row x to create a proposed word y. Each triple among the other six supports a correction: agree with y off the triple and complete uniquely, necessarily changing all three by distance four from x. Answer y. The cost on x is the count at z and each triple pays just its three counts.

If all triples are eliminated first, the sorted counts c₁≤…≤c₆ on the six other positions satisfy c₁+c₂+c₃≥d and c₃≥a+1. Their sum is at least d+3(a+1). Just before eliminating the last triple, switch to that surviving triple, forcing d minus the count at z more questions against x. Thus the cost is at least d+3(a+1)−1+d=3d+1. If x is eliminated with some triples still live, continue y until at most one remains. Then c₁+c₂+c₄≥d, so c₄≥a+1 and c₃+2c₄≥3a+2. For the latter use c₃≥a or else c₄≥d−2c₃. Including d probes of z, the price is at least 2d+3a+2=3d+1. If a final proposed step would erase every surviving triple, give one survivor's truthful answer on that step; its cost is still necessary.

### FOUR-060 · A scan inventory attaining the bounds

Charge c means discard a collection of readings on which every possible row disagrees at least c times, then reduce d by c. Only the remaining positive d matters. Induct with permitted starting stock consisting of one reading on each of any subset of distinct columns. The bound counts the stock too. For d=2 assume at most m−1 such readings, and for d=1 use at most m−3. These exceptions are enforced below.

At d=1 complete m−3 distinct readings. At d=2 complete m−1. At d=3 use FOUR-030's full scan and pair rechecks. At d=4 use FOUR-058. Now take d≥5 and complete a scan y.

1. **Distance at least two from every row.** For even m discard it, charging two at cost m. For odd m the distance-two corrections occupy disjoint pairs. Choose an unused column e. Retain that entry and charge two on the other m−1 entries, since all distance-two corrections avoid e. This costs 2k. Mark this withdrawal for later use. The m−1 readings, considered on their own, disagree with every row at least twice. For as long as this mark exists the inductive budget for odd m is kd with no extra one, even at the exceptional d values. At d=4 use FOUR-061. For larger d the following cases verify that the tighter invariant persists. One may keep the first such mark even through subsequent withdrawals.
2. **One discrepancy from x at z.** Repeat z. A different symbol allows canceling the two z readings at charge one and cost two. For even m if it agrees with the original, consume these two and any m−2 other readings, charging two at cost m. Every competitor differs from x in at least four positions so has at least two changes among those others if it matches z. For odd m seek a third identical z. If the third differs, discard a conflicting pair leaving one full scan with d reduced by one. If identical, consume the full scan and both repeats. Either x pays three at z, or at least three other coordinates disagree, or the z repetitions themselves cost three. Cost m+2=2k+3≤3k−1 for k≥4. This pays even the surcharge if d−3=4. At m=7 the cost is exactly 3k and a reduction by three preserves the residue class, including the tighter marked bound. All one-charge cancellations have enough slack for a possible surcharge.
3. **Exact word x.** Use the matching-packet construction of 117/FOUR-36 with a truncated last packet. Keep the complete scan as the first matching packet. Ask for successive copies of the full row, insisting on agreement before advancing and saving contrary answers separately. When the remaining certificate requirement is s≤4, only m−4+s distinct matching entries are needed for the last packet. Any different world disagrees with it at least s times. At four contrary replies consume them and one complete earlier matching scan, charging four at cost m+4. Either x pays the four contrary replies or another world pays four on the scan. If a complete scan remains, continue: reducing d and matched coverage by four leaves the current packet requirement unchanged. If none remains, return the partial packet to the starting stock and restart. The partial packet has at most m−1 entries, and if the new d=1 it has at most m−4. The cancellation slack against four units of k is at least 4k−m−4, enough for either a d=4 surcharge or a terminal d=1 cost m−3 instead of k (or k−1 in the even case).

Without a restart, write the current d=4(h−1)+s with 1≤s≤4. At termination with h packets the retained cost including up to three contrary replies is at most hm+s−1. Here h≥2 since each continuing cancellation leaves a full scan and an unfinished positive requirement. For even m this is at most kd−1 and for odd m≥9 at most kd: at h=2 the odd slack is s(k−1)−1≥0 and larger h only increases it. Discarded packets were already paid by their charges. Every loop either makes progress on a bounded packet, adds to a bounded disagreement count or decreases d.

### FOUR-061 · Linking scans across intervening charges

Suppose the remaining d is four and we have a previous marked withdrawal y on all positions except e. The present cost allowance including any starting stock is 4k=2m−2. Complete a fresh scan y′. If this is a row, return it. If its minimum distance is at least two, withdraw m−1 while keeping an unused coordinate. The d=2 base completes in m−2 new readings.

Suppose instead y′ differs from x at z. Every competitor still possible must have spent exactly three errors on y′, since every row differs from x at four or more positions. It therefore has no faults left. In particular it must have paid exactly two errors on the marked withdrawal: any excess on that or any other charge makes it impossible. It agrees with y′ at z. Ask z until x is singled out by a reply different from y′ or until three replies match y′. In the latter case x is excluded. The competitors can be distinguished with m−5 more readings as follows.

Let D be the disagreement set of y and y′ off e. It is nonempty since the withdrawn positions alone disagree with every row at least twice. If any competitor survives, |D|≤5. Omit z and four other positions. Since competitors agree at z and have distance at least four, it suffices to ensure no two differ on all four other omitted positions.

* If D={f}, then f≠z and z≠e, since x must disagree with y at least twice off e. Competitors agreeing with y′ at e must take y's symbol at f to have three disagreements on y′ and two on y. Competitors differing at e must disagree with both words at f, since they have two disagreements on each off e. The second class differs from y′ at only one further position. Omit e and any three outside e,f,z along with z. Within the first class competitors agree at e, between classes f separates, and within the second class only two of the selected three can differ.
* If |D|=2, each competitor can disagree with y′ on at most one position outside D and e, since each such difference costs two of the five available errors. If e≠z, omit e and three outside D,e,z. If e=z, omit four outside D,e. In both cases at most three of the four can differ.
* If |D|=3, each competitor can disagree with y′ on at most one position outside D, now including e in that count. There are only two spare errors and a difference off e costs two. Omit three outside D,z and any fourth position besides z.
* If |D|≥4, no position outside D,e can differ. At |D|=5 even e is fixed to y′. Thus at least one position other than z is fixed (m≥7). Omit it and any three others besides z.

The m−5 queried coordinates distinguish all remaining competitors. Including the three confirmations the additional cost after the scan is at most m−2. This gives the tighter marked price and closes the induction for all odd sizes.

### FOUR-062 · Corrections during derivation

A preliminary m=7 idea sought 3d at d=7 by accumulating two copies of each normal reading. The verification cost against the remaining triples was omitted. The one-outlier calculation in FOUR-059 instead forces 22 at d=7 and an extra reading at every d=3a+1. A draft count in the linked scan argument omitted one erased position: m−5 readings leave **five** positions, including z. The case analysis in FOUR-061 handles all five. The marked reading vector need not share a retained answer with the later scan. Only its cost-two guarantee is used.

## FOUR-063 · Exact prices at every budget for minimum concurrence

For every m≥6 in the model of FOUR-033, write d=b+1. If J=2, the **entire adaptive price** is

    G(d) = 2d−1 + (m−4) ceil(d/3).

In particular for the two six-probe tables of FOUR-029 the exact answers at d≥2 are 2d−1+2 ceil(d/3) and 3d−1. Their difference d−2 ceil(d/3) is zero at d=2 and d=4, one at d=3 and unbounded thereafter in the sense of tending to infinity. For m=6,7 these two extreme J cases exhaust all possibilities.

### Lower bound valid at every J

Use FOUR-059's one-outlier word y, obtained by changing position z of a real row x. Every triple among the other m−1 positions gives a world changing exactly that triple relative to y. Follow y. Write h=ceil(d/3) and sort counts on those positions as c₁≤…≤c_{m−1}.

If x survives until all triples are about to die, their elimination would require c₁+c₂+c₃≥d and thus total at least v=d+(m−4)h. Switch just before the last such step to a remaining triple world. If z has received w questions, at least d−w additional readings are forced. This costs at least v−1+d=G(d). If x dies first, continue up to the first step leaving at most one triple. Count that step even if its proposed reply would exclude all triples, by answering according to a survivor instead. Now c₁+c₂+c₄≥d, so c₄=h+u for u≥0 and c₃≥(d−c₄)/2≥h−1−u/2. Hence the total outside z is at least d+c₃+(m−5)c₄≥v−1. This also costs at least G(d).

### FOUR-064 · Keeping repeated readings across charges

For J=2 the upper bound uses three identities:

    G(d)−G(d−3) = m+2,
    G(d)−G(d−1) = m−2 if d≡1 mod 3, otherwise 2,
    G(d)−G(d−4) ≥ m+4.

The inductive allowance counts readings already in inventory. A regular inventory is a partial scan, with at most one additional matching copy per represented column. Permit respectively 0,2,1 such duplicates at d≡0,1,2 modulo three. For d=1 or 2 use only distinct positions up to the base cost m−3 or m−1. At m=6 we will also permit a special inventory with three duplicates at d≡0 and budget G(d)+2.

The distinct-position base cases are as in FOUR-060. At d=3 a full scan leaves at most two candidates and at most one more reading is needed. In the special six-column case with three duplicates, if there were two candidates their two disjoint pairs occupy four positions. Some duplicate hits one of them, so no new probe is needed. The cost is at most 9=G(3)+2.

At d=4 start with up to two duplicates and use FOUR-058. If a full scan charges two, the distinct extra readings can start the d=2 base. If y is one discrepancy away from x at z, reuse every duplicate outside z as a recheck. If z itself is doubled, x can afford at most one further error while every competitor is truthful and disagrees on three other positions. Recheck only m−2 of the other positions, including the prepaid ones. Competitors differ from x there in at least two places, and from each other since only two positions are omitted. This still costs at most 2m−1. An exact first word already stops within the allowance.

For d≥5 fill a scan and distinguish three cases.

* **No world within one.** The distance-two worlds use at most two disjoint correcting pairs. Seek one extra matching copy on one position per pair, using a stored duplicate if available. On success withdraw the scan and these copies. Every world pays at least three errors, the cost is at most m+2, and the remaining copies are distinct. At d=5 at most one remains for the d=2 base. Handle any dissent as below.
* **Distance one.** Seek three identical copies at the anomalous position, counting the original and any duplicate. On success withdraw the scan and two extra copies there. Every row pays at least three as in FOUR-060. Cost m+2; other duplicates become distinct stock.
* **Present word.** Use FOUR-060's matching scans with four-dissent cancellations. Apply the duplicates first to the next matching scan. A final shortened scan has size at least m−3≥3, so all fit. A cancellation costs m+4 and reduces d by four. On restart only distinct partial stock remains within the base limits. At termination, writing d=4(h−1)+s as before, the cost hm+s−1 is at most G(d). For h=2 check s=1,2,3,4 directly; increasing h by one adds m to the cost and at least m+4 to the allowance.

**Dissent in either of the first two cases.** Cancel the new disagreement and one previous answer at that position. Cost two, charge one. If the anomalous position already had two identical responses, one copy remains. In the pair case at most one new duplicate was acquired before this cancellation. At residues 0 and 2 the duplicate count can therefore advance from 0 to 1 or from 1 to 2, as required by the new residue. At residue 1 drop any remaining duplicates to restart at residue 0. At most three need be dropped, and the available difference m−2 covers five total for m≥7.

For m=6 the difference is four. If there are three duplicates at the last transition, keep all three with the special allowance G(d−1)+2, paying just the conflicting pair. In that special state, the two disjoint pairs, if both exist, cannot both miss the three duplicates. Thus pending pair requests need at most one fresh reading. A cancellation leaves at most three duplicates and drops at most two to meet the regular residue-2 cap, funded by the special two-unit allowance. Successful withdrawals and present words work as above. This completes the induction.

### FOUR-065 · Uniform bounds away from the extremes

The lower adversaries and upper inventories supply complementary bounds even when 2<J<floor(m/2). In particular the general lower bound is max(G(d),dW−1) with W from FOUR-031 (round up for integer cost). The inventory upper in FOUR-057 applies at every J. This intermediate question is resolved in FOUR-068–073 below.
## FOUR-067 · A rounding lemma for any finite table

Fix an absent reply word y in a finite distinct-row table, with full identification and d lives. Let C_y(d) be the minimum total integer query counts giving at least d disagreements to every row against y. Then adaptive cost is at least C_y(d)−1. Follow y up to the first proposed step leaving at most one row. Include the proposed step provisionally. If no row would remain, the counts already cover. Otherwise the remaining row has h lives. Add h hypothetical queries on any position where it differs from y. This gives a complete cover. Just before the proposed step there was a second row. By answering according to that other row the adversary can force at least h further queries from there. This pays the hypothetical count except for at most one. The lemma applies to every finite alphabet and does not require a fractional relaxation.

A second refinement concerns the 117/FOUR-36 mass lower bound. If an optimal packing against y has **all individual weights strictly below one**, the cost is strictly greater than dW−1. Immediately before the proposed step, if it would leave a survivor with r lives before that step, current mass of lives is at most 1+wr for its weight w<1. Each other remaining row has one life and disagrees with y there. Preserving any other row can force r more readings. If the proposed step would eliminate all rows, their pre-step mass is at most one and the step itself is necessary. Both cases give strictness.

## FOUR-068 · Two unused positions: another exact all-budget law

In FOUR-033 take m=2J+2, J≥3. Then W=J+1/2. For d≥2 the exact adaptive cost is

    floor(dW) + 1_{d=4 or (m,d)=(8,7)}.

To see the lower bound, average the u=2 half-pair construction in FOUR-031 over which pair is lowered. Every pair then has weight 1−1/(2J), and every supporting triple weight 1/(2J). FOUR-067's strict lower bound gives floor(dW). At d=4 use FOUR-058, and at (8,7) use FOUR-063's G(7)=25.

For the upper bound use the odd-size inventory from FOUR-060, now on an even table with at least two unpaired positions whenever minimum distance to the proposed word is two. Withdraw all but one unused position at cost m−1=2W, charging two and marking it for FOUR-061. A marked state uses the tighter floor(dW) with no extra one. This handles the transition into d=4 and any later marked d=7 exception. The base prices at 2 and 3 are m−1 and m+J−1. Conflicts costing two leave at least one unit of slack. For three identical anomalous readings the charge-three cost m+2=2J+4 fits the three-step difference, at least 3J+1. If this difference must also fund a surcharge, the only tight case is J=3 entering d=4 from d=7; precisely the displayed extra unit pays it. Entry into the d=7 exception from d=10 at J=3 has difference 11, sufficient. In a marked state no surcharge is needed.

At a present scan, a cancellation costs m+4 and four units provide 4W≥m+4+1. If this ends at d=1 the total for cancellation and the truthful base is 2m+1≤floor(5W) for J≥3. Otherwise apply the same stock induction. At a packet stop d=4(h−1)+s, h≥2, the cost hm+s−1 fits floor(dW): at h=2 and s=1 it is 2m≤floor(5W), and each increase of s or h preserves the inequality. These cases exhaust the algorithm.

## FOUR-069 · Every remaining price within two readings

Suppose l=m−2J≥3. Write d=3a+s with s=0,1,2, d≥2. Define

    U(d)=a(m+J)+[-1,m−J−1,m−1]_s.

Then

    U(d)−[0,2,1]_s ≤ adaptive cost ≤ U(d).

In particular all multiples of three are exact. One may intersect this interval with the other lower bounds in FOUR-065.

For the lower bound choose a word with J disjoint pairs. Each pair needs d total charges. Every triple on the l unused positions gives a correcting row by unique completion. The sum of counts there must be at least d+(l−3)ceil(d/3) since the third smallest count is at least ceil(d/3). Apply FOUR-067 to their sum. This gives the three stated margins, including l=3.

For the upper bound use FOUR-064's regular duplicate caps 0,2,1 at the three residues. A scan with no world within one needs at most J extra endpoint matches for a charge of three at cost m+J. A single anomaly needs two extras, also covered. At a conflict the worst duplicate count after cancellation is the incoming cap plus J−1. At residues 0 and 2 the one-step budget difference is J. Spend two on cancellation and at most J−2 discarding excess copies to meet the next cap. At residue 1 at most J+1 copies need be dropped, covered since m−J≥J+3. After any successful three-charge withdrawal only distinct spare readings remain. In particular when d=5 at most one remains. Bases 2,3,4 and the two-duplicate repair at 4 are exactly FOUR-064's. Present packets are covered because U(d)≥G(d) for d≥2, and the four-step difference is at least m+2J≥m+4 (use the truthful m−3 base if d−4=1). FOUR-070,072,073 close the remaining gaps in the nonzero residues.

## FOUR-070 · Four substitutions on every table in FOUR-033

For d=5 the adaptive price is

    5J−1                         if m=2J,
    max(2m+1, 2m+J−2)            if m>2J.

This sharpens FOUR-069 by one reading at d=5 when l≥3 and J≥3. The other cases already follow from FOUR-057,063,068. In the new range the two lower bounds are G(5) in FOUR-063 and U(5)−1 in FOUR-069.

Here is the matching strategy when m>2J. Take a full scan y.

* If y is present, seek m−3 more matches on distinct columns, pausing at each dissent as in FOUR-060. Up to three dissents give total cost at most 2m. At the fourth dissent, charge four on those dissents and the complete scan. Complete the truthful m−3 readings from the partial stock. Total at most 2m+1.
* With one anomaly seek three identical copies there. A conflict consumes two readings for charge one. The remaining distinct stock fits the d=4 policy, giving cost at most 2+(2m−1). Three identical copies give charge three at cost m+2, leaving the m−1 base.
* Otherwise leave one column e outside all correcting pairs and **repeat every column except e**. With complete agreement, every row at distance at least three has paid at least five. Every surviving pair has paid four and must now answer truthfully. Distinguish at most J such rows in J−1 further questions, each separating two remaining rows. This costs at most 2m+J−2.
* On the first conflict consume the conflicting copies for charge one. Now d=4 with at most m−2 doubled columns. FOUR-064's d=4 argument works for this larger inventory. Fill out the scan. An exact row stops immediately. At distance at least two discard the entire scan, leaving distinct stock for d=2. For one anomaly z, recheck all m−1 others if z is single, or any m−2 others including all prepaid rechecks if z is double. The anomaly row can afford respectively two or one further errors. Its truthful rivals disagree on respectively at least three or two rechecks and remain mutually separated. The stock-inclusive cost is at most 2m−1, hence 2m+1 including the conflict.

## FOUR-066,071 · Executing the policies on actual replies

The native menu has no operation for executing the above variable error inventories. These independent Python checks use the observation tables defined by three zero sums with column vectors (1,t,t²) over the indicated prime fields. The tables use exact completion, enumerating discrepancies of size at most three. Each query receives a symbol, and the policy has no access to the hidden row or remaining actual substitutions. Each trial checks both recovery and the reading cap.

Run from FOUR with Python 3 and -B. Use scripts in this order. Standard output is retained under the same stem with .txt, and policy stderr with .log. Each script seeds its own random generator with 119.

1. inventory.py checks the two six-column tables in FOUR-029 over 11 symbols and t=0,…,6 over seven symbols. For each d=1,…,40 it tries 500 rows with independent random corruptions or a fixed fake word differing at one to four positions until the substitution budget runs out.
2. examples.py searches up to 120 samples per field in 11,13,17,19,23 for each requested (m,J). It finds (8,3), (9,4), (9,3), (10,4), (11,4) over 13,11,17,13,19 symbols respectively. See the five example lines in examples.txt for exact t. The sample missed (10,3), leaving existence there undecided by this search.
3. middlecheck.py takes examples.txt and applies the same 500-trial schedule. The initial implementation retained a marked column when withdrawing a d=4 scan with duplicates in the l≥3 policy. A duplicated position could then enter d=2, triggering the assertion at m=9, J=3, d=5. See middlecheck_initial.py, .txt and .log. Restoring FOUR-064's full withdrawal for this case fixed it.
4. Across the two corrected runs all 160,000 trials returned the true row. In each of 320 table-budget combinations the maximum observed equals the **pre-FOUR-070 policy bound**, including U for l≥3, J≥3. Numeric lines give d, bound, number of trials, minimum and maximum readings. Counters record visits by d, distance, duplicates and mark.
5. fivecheck.py tests FOUR-070 separately on the same five examples with 5,000 trials each. All 25,000 recovered the row. Maxima in the order above were 17,20,19,22,24. In particular the nine-column J=3 and eleven-column J=4 maxima each fell by one. The counters include agreement sizes and conflict positions. These are sampled executions. Optimality comes from the lower bounds and strategy arguments above.

## FOUR-072–073 · Complete adaptive price for every budget and every concurrence

**The number of probes m and the largest number J of rows two changes away from a common word determine the entire price sequence.** This holds for any finite common alphabet of size at least two and any table where every assignment to any m−3 probes extends uniquely to a row, m≥6. The reader must identify the row, pays one per query including repeats and can receive up to b arbitrary substituted answers. No group structure is needed.

Here is a single lookup rule. Put d=b+1, l=m−2J. Use the first applicable case.

1. At d=1 pay m−3. At d=2,3,4 pay m−1, m+J−1, 2m−1 respectively.
2. At J=2 pay G(d)=2d−1+(m−4)ceil(d/3).
3. At l=0 pay Jd−1. At l=1 pay Jd plus one only when m=7 and d≡1 modulo three.
4. At l=2 pay floor(d(J+1/2)) plus one only at (m,d)=(8,7).
5. Otherwise J≥3 and l≥3. Write d=3a+s, 0≤s≤2. Pay

       P(d) = a(m+J) + [−1, m−J−3, m−2]_s + 1_{J=3,d=7}.

The first four lines follow from FOUR-030,033,057–064,068. For the last, FOUR-067,069 give the displayed lower bound without the indicator. At J=3 and d=7, G(7)=3m+1 adds the required unit. In particular the bound at d=3a+2 from FOUR-070 extends to every a≥1 (FOUR-072). The last outstanding residue is settled by retaining one unused position (FOUR-073).

### Derivation of the upper bound in line 5

Use the stock convention in FOUR-064, counting every incoming reading in the allowance. For d≥5 allow respectively **1,2,1** doubled columns according as d≡0,1,2 modulo three. For d=4 allow up to m−2 as in FOUR-070. At d≤3 accept distinct stock up to the stated base costs. The d=5 argument accepts one duplicate. Choose e avoiding it when repeating all but one, apply it first when confirming a present row, and count it toward the three identical copies if it is anomalous. In the latter branch any unused duplicate becomes a single after the first scan is consumed. A conflict leaves at most m−2 duplicates.

Now d≥6. Complete a scan y.

* **One anomaly.** Seek three identical replies there as before. If successful withdraw the scan and the two extra copies for charge three, leaving distinct stock. The difference P(d)−P(d−3) normally equals m+J. At d=7 the difference to the true d=4 price is m+J−2 plus the indicator, at least m+2. At J=3,d=10 it is m+2. Thus every success is funded.
* **No row within one, s=1.** Choose e outside the disjoint correcting pairs and outside the doubled positions. This is possible since l≥3 and at most two are doubled. Discard one scan except e. Every row pays at least two and the remainder consists of distinct positions. The cost m−1 fits P(d)−P(d−2), equal to m−1 plus the indicator. This step avoids the expensive transition to d=4 at d=7.
* **No row within one, s=0 or 2.** Ask for a matching extra copy on one endpoint of each correcting pair, using duplicates first. If all agree, consume the scan and these extras for charge three at cost at most m+J. The remaining copies form distinct stock. At d=6 the difference to the d=3 base is exactly m+J.
* **Conflict in the searches for extra copies.** Cancel two conflicting responses for charge one and discard excess duplicates to the next cap. For s=0 or 2 there were at most one incoming duplicate and J−1 new ones before conflict. In the anomaly case an acquired second copy followed by conflict leaves only one reading at that position. For s=0 the next cap is one, so cost at most J+1. For s=2 it is two, so cost at most J. The respective differences are J+1 and J+1−1_{J=3,d=8}. For s=1 only the anomaly search can conflict. At most two duplicates remain and the next cap is one. Cost at most three, covered by m−J−2≥4.
* **Present row.** Use FOUR-060's matching packets with any prepaid duplicates applied first. Write P for the actual prices also at the bases. For d≥6 the four-step difference is at least m+4. At d=6,7,8 it is m+2J, 2m−2 plus the indicator, m+2J−1 respectively. For d≥9 use the three-step difference at least m+2 and the remaining one-step difference at least two. A cancellation therefore pays for the restart. Terminal packet cost hm+s′−1 for d=4(h−1)+s′, 1≤s′≤4, h≥2, fits G(d) by FOUR-064. The lower bound G(d) fits the displayed P by substitution (for d=3a,3a+1,3a+2 the differences before the indicator are a(J−2), (a−1)(J−2)−2, a(J−2)−1).

This completes the induction. The earlier range in FOUR-065,069 and the standalone d=5 policy in FOUR-070 trace how the rule was obtained. No finite-price question remains within these hypotheses.

### FOUR-074 · Replay of the completed rule

Run `python3 -B completecheck.py > completecheck.txt 2> completecheck.log` after examples.py. Same inputs, seed and 500-trial schedule as middlecheck.py. All 100,000 trials passed. All 200 table-budget sample maxima match the completed rule. The first d=7 example in the newly closed range, m=9 and J=3, costs 28. These five tables test 1≤l≤3, including both J=3 and J=4 at l=3. The induction above covers all l. The older middlecheck.py remains available for comparison.

## FOUR-075 · Reproduction checks

The completed strategy saves one worst-case reading in 25 of the 200 sampled table-budget combinations from middlecheck.py and two in 23 more. For the other 152 the earlier policy already met the final formula. These are maxima on the same deterministic trial schedule. See audit_close.py and audit_close.txt for the comparison of saved outputs against the five-case lookup, including the totals for the six- and seven-column tables. The following replays were made in the peer directory.

- `sha256sum -c graphs_early.sha256` and `python3 -B NAME.py | cmp - NAME.txt` for NAME in inventory, examples, middlecheck, fivecheck, completecheck reproduced the original files (replay_close.log).
- `bash verify_census.sh` reproduced every row of census2.txt through census10.txt and the strict-case lists in census9.log and census10.log. The two halves of size ten use the same compiled census and disjoint ranges of masks. See verify_census.log and recheck*.log. A preliminary check on the first 100,000 ten-site masks also matched (check_head.log for its strict cases).
- `bash verify_examples.sh` reproduced both bound native entropy results, reader.txt and both independent depth halves earlier0.txt and earlier1.txt (verify_examples.log). The native calls in this replay use the live run return service. The archived comparison operands remain here after the window closes.
- `python3 -B verify_inputs.py` regenerated the complete graph inputs in a temporary subdirectory and compared each against the retained masks. All nine files matched byte for byte, including all 11,716,571 ten-site masks (verify_inputs.log).

The main open graph questions are the sharp leading coefficient in FOUR-051 and the smallest example requiring two delayed joins in FOUR-056. For the table result, FOUR-073 prices a given J. The attainable J for each alphabet and number of probes remain a separate question (FOUR-035). For local file verification run `sha256sum -c SHA256SUMS` in peers/FOUR. The manifest excludes the live results index and runner files.
