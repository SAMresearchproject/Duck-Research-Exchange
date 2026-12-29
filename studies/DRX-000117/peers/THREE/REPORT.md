# Pricing a search without listing the possibilities

Either one of n hidden lamps is on or exactly k are on. The goal is to tell which count is correct, even when some readings are wrong. For a broad range of n and k, a short list of integers gives the exact number of readings needed in the worst case. **One integer per extra light is enough for each trial price**, even in the thousand-lamp example with more than 10³⁶ possible records. The formula works at all sufficiently large fault budgets under the explicit condition in THREE-51. It also checks its own applicability at any smaller budget.

Seven lamps are hidden. Either one lamp is on or four are on. You can ask about any lamp repeatedly, and four answers may be false. **Seventeen questions suffice, and no strategy can guarantee success in sixteen.** For this game every additional 40 permitted false replies costs exactly 134 additional questions, from any starting budget (THREE-51–52).

The surprising step is to let the answer pattern change while keeping both explanations possible. On the other side, the questioner can track the balance of yes and no replies at each site and ask about a particular rank in that list. Matching the two strategies reduces a branching search to a short list of integers. Run `python3 -B certified.py 7 4 5` offline from the THREE folder using Python 3.12 and the supplied SAMcalc 3.3.0 copy. All file references here are relative to that folder unless otherwise indicated. The last argument counts the permitted errors **plus one**. See the final sections for the proof and a thousand-lamp example. For a replayable transcript of the shared seven-site problem, see TWO-82–90 in the companion report.

Keywords — adaptive observation, substitutions, minimax queries, fixed weight, common information, alternating samples, circular runs, ObservationPlan, confusability.

These are discoveries within this run. Historical priority was not investigated. The route began with a different puzzle about two observers who never see the same sites.

## What two observers can read between the gaps

Two observers see alternating sites of a circular binary record. Sometimes each can reconstruct the entire record alone. In the balanced 16-site ring with two runs of ones there are 392 records. The observers can independently agree on **35 distinct labels**, even though counting ones on either side gives only three possibilities (THREE-01).

A shared label is an answer each observer can determine from their own readings alone. Records that look identical to either observer must share a label, and this requirement propagates along chains of such pairs. The experiment fixes the number of ones and of circular one-runs in advance. Sites are indexed, so rotations count separately. I expected the even count to dominate because the odd count determines it. The extra labels prompted a closer look at how runs start and end. See rings.py and rings.txt for the first enumeration.

## When either half gives everything (THREE-02)

Number sites from zero. If the even ones sit at 0,6,8 then the odd zeros must sit at 3,11,13, and the implication works backwards. At this extreme of the count imbalance every even one must avoid every odd zero. Each observer can fill the gaps. There are 16 such individually identifiable rows of even weight three, and their complements contribute another 16. The three remaining labels pool all other rows by even weight. The counting and connectivity argument for arbitrary extreme weights is in extreme.md.

## A slide connects the interior (THREE-03)

Write k for the even weight. For |n−2k|<r<n, **the count is the entire common record** within the specified n,r,k, meaning that no two rows of that weight can have distinct shared labels. Replace any block of even ones by its one-step translate toward the next block. The odd half can be chosen to work for both positions. This step only changes the number of neighboring even ones at up to four odd sites. The possible sums on the remaining sites fill precisely the needed range (slide.md). Repetition merges blocks until only one remains, and a single block can rotate. These chains force one label.

## One substitution (THREE-04)

For any r<n one substituted reading per observer suffices to erase **all** nonconstant common information. In fact every feasible even word of weight k slides to a single block through feasible words. To see this even at the extremes, the feasible interval for the number of adjacent even-one/odd-zero pairs expands whenever the block count drops (slide.md). Successive even views differ in just two places, so some received word fits both. Within each weight all blocks therefore connect. The feasible k form the integer interval |n−2k|≤r. Choose nested single blocks at consecutive weights. They differ by one and connect the entire interval. At r=n only the two alternating records remain, at distance n in each view, hence distinct exactly when n>2f for f allowed faults. These conclusions hold for n≥2 and f≥1.

## Evidence (THREE-05)

Run `python3 -B audit.py` locally with the supplied calculator and rings.py. The output audit.txt compares every zero-fault group count and singleton count by weight, and every one-fault total, for all indexed balanced circles of lengths 4 through 20. All 54 (n,r) cases match. The calculation uses SAMcalc 3.3.0 sampling_error to count runs and ObservationPlan.common_record for the two partitions, with Python generating rows and checking the formulas. Version and source digest are in version.txt.

## Unequal weights and an exact census (THREE-06, THREE-07)

The same classification works at any total weight W. Take the even and odd ones and count adjacent selected pairs, t=W−r. By exchanging views and complementing either set we may arrange sizes 1≤a≤b≤n−a unless a side is constant. Complementing one set replaces t by twice the other size minus t. Constant sides give a single label at fixed weights. For 0<t<2a the slides connect everything at those weights. At t=2a complement the second set to reduce to t=0. Now g=n−a−b is positive in a feasible fiber. The exact number of singleton labels is

    I = n binom(a−1,g−1) binom(b−1,g−1) / g.

There is one additional label precisely when g≥2. The derivation in arbitrary.md includes the unequal slide argument and the one-fault collapse. Every binary string of even lengths 4 through 18 was included in unbalanced.py, with no discrepancies (unbalanced.txt). general.py and general.txt preserve the earlier exploratory scan of nontrivial classes in normalized coordinates.

## How much is hidden in the gaps? (THREE-08, THREE-09)

Under uniform sampling of the 392 example rows, the three count labels have sizes 64,64,264. The shared labels split each group of 64 into 16 singletons and one group of 48 (sizes.txt). The entropy gain is (128 log 64 − 96 log 48)/392 nats. Live GEN5_ENTROPY returns THREE_RING_FULL and THREE_RING_COUNT put the gain between 0.409953412303 and 0.409953412304 nats (entropy.txt). Omitting the mass 264/392 in THREE_RING_BAD gave control_outcome FAILED_AS_DECLARED.

## Restoring the shared labels (THREE-10–13)

Fix both weights in the disjoint endpoint case above with a,b≥g. Each observer can now repeat readings to protect the original common label. In the 16-site example with three even ones, a=b=3,g=2. One observer needs **15 fixed readings** to tolerate one substitution. Seven sites are read twice, the eighth once. Any two sites can be the only difference between a singleton and a differently labeled word. Thus their combined repetitions must be at least three.

For f≥1 substitutions the general optimum on the a side is n(f+1)−1 for g≥2 and n>3g. At n=3g it falls to nf+2g. For g=1 the one-block case depends on gcd(n,a) when 1<a<n−1. At a=1 every single-site swap matters, so the cost is n(f+1)−1 (THREE-61). See repeat.md for the full formula and argument, swaps.txt for the exploratory distances, fixed.txt for replay checks through n=12. The adaptive comparison in adapt.txt reaches the default state limit for some n=9,10 one-fault cases. Those entries record a search ceiling.

## A new question from the exception (THREE-14–18)

At n=3g and a=b=g, the only isolated patterns are the three residue classes. Every choice of g sites is feasible. So imagine three boxes with g switches each. Exactly g switches are on. Which box is full, or are they mixed? With f≥1 wrong answers allowed, a fixed schedule costs 3gf+2g. **Adaptive sensing costs exactly g(f+1)+f+2** for every g≥2. At g=3,f=1 the price falls from 15 to 9. The adaptive formula also holds at f=0.

Why must nine sometimes be necessary? Answer no twice, then choose an untouched box and answer as if it were full. A swap of one of those switches for an outside switch is mixed. To rule out all swaps requires at least eight readings on this path. Just before the last separation, switch to the surviving mixed story. The full box could have suffered one false answer, so another reading is needed. See adaptive.md for the general adversary, the representative rule and the six-site variant.

A single sweep works much more broadly. With m boxes of g switches, exactly g on, f≥0 and 3≤m≤g+1, the optimum is

    g(f+1)+f+m−1+max(0,m−g) min(f,g−2).

Visit one fresh site in each group per round. On hearing a yes, seek enough confirmations to exclude every other pure group. A contradiction cancels a pair of readings and spends one fault. When only one pure group remains possible, test it against mixed alternatives. With two boxes the optimum is g(f+1)+f. A full argument is in sweep.md, with executable strategy in sweep.py. SAMcalc infer checks every feasible leaf in 29 settings (sweep.txt). The additional Python minimax in symmetric.py groups histories by net votes up to permutations of boxes and sites. It independently reaches nine for the g=3 one-fault case where the default state budget was exhausted.

## Knowing which group is full comes free (THREE-19–23)

The number of groups can be arbitrarily large. For m>g let A(f)=g(f+1)+f and take the maximum of the applicable terms below to get the adaptive price B(f).

    A(f)+m−1+(m−g) min(f,g−2)
    A(f)+g(m−g)                    if f≥g−1
    mg+B(f−g)                      if f≥g

A full sweep of negatives uses g substitutions because exactly g sites are on. That explains the restart term. The last round has its own shortcut. Test the remaining outsiders for a negative each, reducing the confirmations needed inside the group. The proof in wide.md shows why the corresponding adversary sometimes has to switch stories one reading earlier. The executable policy in wide.py matched its prediction on all feasible branches of 40 additional settings (wide.txt).

Every lower bound here only needs a full group versus a single swap. So deciding the **one-bit question** “is any group full?” costs exactly as much as also naming the group (binary.md). A fixed plan costs mg(f+1)−g. The built-in fixed and adaptive searches matched both prices on 12 binary examples (boolean.txt), including 15 versus 9 in the three-by-three case. The separate symmetry calculation symmetric.txt also gives nine, using 3,086 states compared with 166,213 in the binary built-in search. These are different search methods and target encodings.

## How large can the saving be? (THREE-22)

For g equal groups of g sites, g≥3, the ratio of fixed to adaptive cost is

    [g²(f+1)−g] / [g(f+1)+f+g−1].

For each fixed f this grows as the square root of the number of sites. That order is sharp among **all nonconstant binary properties of complete fixed-weight binary tables invariant under a transitive group of site permutations**. In plain terms every site can play the role of every other site. The proof in symmetry_bound.md combines the all-zero answer path with a random translation of two opposite-label certificates. It gives A²≥n(f+1)/2 for adaptive cost A. This bounds the savings because repeating every site 2f+1 times suffices. The best constants remain open.

## Same number of marks, exponentially more shared readings (THREE-24–29)

Return to two observers. Each marks g positions on a circle of n=mg sites (m≥3,g≥2). Each mark of the first observer forbids m−1 positions for the second. With consecutive forbidden offsets 0 through m−2, the observers can independently identify exactly **m** records in full. These are equally spaced marks, with the second observer one step behind. Everything else pools under one label. This realizes the entire box problem, including the square-root separation, directly through shared observations (shadow.md).

Keep the same numbers of sites, marks and forbidden offsets. Spread the offsets out in steps of g instead. Now **m^g** records can be independently identified in full. This is the maximum over all regular exclusion patterns of that degree, even without circular symmetry. For example at m=g=4 the consecutive rule gives four singletons on 52,948 records, the spaced rule gives 256 on 58,828 (shadow.txt, transversal.txt). At m=12,g=10 the spaced rule gives 61,917,364,224 singletons. Each observer is reading ten independent twelve-way choices on that subset.

The key is to connect two sites when their forbidden neighborhoods overlap. Every singleton selects a maximal independent set of g sites in this graph. Branching at a minimum-degree vertex and applying arithmetic-geometric mean bounds their number by (n/g)^g. Equality forces g disjoint boxes, with every cross-view pairing within a box forbidden except a matching. The full argument is in maximal.md, the remaining labels at equality in transversal.md. An initial scan of 225 affine representatives appears in offsets.txt. The large counts use SAMcalc polynomial convolution, with a deliberately undersized radix showing how smaller examples can miss aliasing.

## Can a different pattern win by pooling records? (THREE-30–34)

Even counting **every** label, the same geometry is optimal. Under the regular exclusion assumptions above, the largest common alphabet is m^g+1 for g≥3 and m²+2 for g=2. Only the matched boxes attain it. Counting singletons alone leaves a gap because a pattern might trade individually readable rows for more shared groups. Two facts close it. Away from the matched boxes at least a fraction 1/m of the singleton allowance disappears for m≥4. And each pooled group grows. If one side has several possible partners, choosing among them exposes yet more choices back on the first side. A convex averaging argument quantifies that growth. The full derivation in total.md includes degree two and an exact finite check of 304 small parameter inequalities (packcheck.txt).

## Why a changing answer pattern matters (THREE-35–39)

An exchange with the other peers led to a second question. In a game with false replies, can the difficulty of identifying a property always be priced using just one fixed answer pattern? With seven bits and either one or four ones, the proposed single-pattern packing formula gives 3 per unit d, where d is one plus the fault budget. **A switch forces at least 23d/7−4/3 probes.**

Answer as if only site 1 is lit until floor(6d/7) readings **outside** it. Then also light the least queried outside site. This apparent two-light record is neither possible answer. It leaves enough conflicting histories to raise the asymptotic lower bound strictly above three. The exact packing inequalities and the first, weaker all-zero prefix appear in switch.md. The first handoff counted all queries toward the singleton prefix and was corrected to count outside queries only.

SAMcalc verifies depths 5,7,11 at zero through two substitutions and the two packing load profiles in verifyseven.txt. An initial check used half weights instead of whole weights on the two singleton rows with cap B (verifyseven_first.txt). The corrected check recovers total mass three. Two independently coded sorted searches agree through d=10; the compact C++ version reaches d=26 with depth 88 (seven.txt, deeper.txt). These finite values alone left the leading cost open. THREE-44 and THREE-52 resolve it below.

## Learning to ask by rank (THREE-40–44, 49–50)

Throughout this part all binary rows of weights one and k on n sites are possible. Each question reads a single site at unit cost. The same site may be read again. There may be up to d−1 substitutions anywhere. V(d) is the smallest worst-case cost to decide the weight. A changing answer pattern is legitimate while there remains a fixed row consistent with the transcript within that budget.

On 2k−1 sites the switch from a singleton to a pair already forces a leading cost of at least 3+(k−2)/(k²−3k+3) for k≥3. With five sites this gives 10/3. To find a matching strategy, give each site a vote equal to yes replies minus no replies. Canceling a yes with a no at that site spends one error under either explanation. After C cancellations the price paid is 2C plus the sum of absolute votes. A row with w lights that fits best puts its lights on the w largest votes. These rules compress a whole history.

On five sites ask the second largest vote until it reaches −ceil(d/3), then the third until it reaches zero, always stopping when one label disappears. Finish by testing the three leaders. An initial finish wasted a question at d=3,6,9 and later multiples of three (rank.txt, rankpath.txt). With just one life left and a strictly positive leader at that finish, only one singleton is possible. Reading another leading site once settles the question. This saves the final unit and gives **V(d)=ceil(10d/3)**. See five.md, five_exact.md and two separate checks through d=44 in rank_exact.txt and five.txt.

Two whole families admit particularly short answers.

* For k=2, n≥3, V(d)=nd. Always ask the second rank (adjacent.md, adjacent.txt).
* For k=3, n≥5 put M=n−3. Minimize max(3d+(M−1)h, 2d+M(d−h)) over the two integers bracketing (M−1)d/(2M−1). This gives V(d) exactly. The two expressions budget the early and late parts of the strategy. A matching adversary switches on another lamp after (M+2)ceil((M−1)d/(2M−1))−1 outside probes. See triples.md and triples.txt for checks at n=5 through 12 and d=1 through 13.

## What switching buys (THREE-44–48)

Set w=k−1≥2, M=n−k≥2. Define

    c = M / [w product from i=2 to w of (1−1/(Mi))].

Whenever c≥1, including every n≥2k−1, **V(d)=(2+c)d+O_n(1)**. When M≥w, the best single-pattern packing price is 2+M/w. The excess from switching decreases with M but tends to (1/2+1/3+...+1/w)/w, strictly positive for every fixed k≥3. This is a gap in the leading coefficient itself (product.md).

Here is how the two strategies meet. Choose increasing levels G_i summing to one so M G_i+(1−G_1−...−G_i)/i=c. The adversary starts with one lit site, then adds a least-read outsider after each quota of outside readings. With i sites lit that quota is approximately (n−i)(G_i−G_{i−1})d, starting at G_0=0. Each new light inherits few earlier contradictions. The questioner starts with rank two and moves from rank j to j+1 when rank j reaches −ceil(G_{j−1}d), finishing at rank k. Both strategies balance the possible stages at which a label disappears. The proof in family.md tracks the largest vote and the cost of returning from a negative vote. For seven sites the levels are (7,15,18)/40, giving 67/20.

Short tables can require different tactics. At n=6,k=5 the exact leading coefficient is 13/5. Begin with either sign able to become the leading answer. Track the two extreme votes, choosing rank three or four according to which extreme leads in magnitude, retaining the leader on ties. When one reaches ceil(2d/5), orient the votes so the winning extreme is negative and query rank five. The lower construction starts with three lights and chooses its orientation after seeing the queries. See fork.md. At d=25 the strategy costs 66 while minimax costs 65 (fork.txt and mirror6.txt). The leading law leaves a finite rounding question. The five-site weight-four data in mirror.txt also remain a separate finite observation here.

## Pricing the entire game with integers (THREE-51–55)

For c>1 try an integer price T. Compute signed thresholds without clipping, starting with S_0=0.

    h_i = floor((i(T−2d+1)−1−d+S_{i−1})/(Mi−1)),    1≤i<w
    h_w = floor((T−2d)/M)
    S_i = S_{i−1}+h_i.

Find the smallest T with S_w≥d by binary search. Each trial needs O(k) integer operations. At seven sites with d=5, price 16 gives (0,1,2), totaling three. Price 17 gives (1,2,2), totaling five.

Why does crossing this threshold settle the game? At the lower trial the adversary activates sites in groups whenever consecutive thresholds coincide. Activating them individually would put some deadlines in reverse order. The earlier negative replies inherited by the selected sites total at most the corresponding partial sum. If singletons disappear, a surviving completion can force enough further readings by keeping the last two alternatives alive. If the larger weight disappears, all its completions must have absorbed d contradictions. Counting those contradictions either exceeds the current stage deadline or forces the larger price. The early handoff using the final level alone missed the deadline case (THREE-56).

At the upper trial the questioner uses the integer thresholds in place of rounded real levels. Within a phase the tail votes differ by at most one. If the largest vote grew recently, the tie that permitted its rise bounds its size. Otherwise cancellations bound it, yielding a linear inequality that only needs checking at two endpoints. The complete proof and finite conditions are in staircase.md and guard_proof.md. The lower levels must be nonnegative and nondecreasing. The basic upper test also requires increasing separation from the final level and, on shorter tables, enough price to pay for a negative coefficient in the bound. The stronger test uses the actual endpoints or a fixed schedule when applicable.

### How to play the opening example

For seven lamps and four possible wrong answers, write seven zeros. Re-sort after each reading while retaining site identities. A yes adds one and a no subtracts one. Ask for the second-highest score until it falls to −1. Then ask for the third-highest until it reaches −2. Then ask for the fourth-highest. Resolve ties in any order. After every reading check both weights and stop as soon as one is impossible.

To do the check by hand, cancel opposite pairs at each lamp. For each of the two candidate weights, mark that many highest scores as lit. Add the remaining no votes on marked sites and yes votes on unmarked sites to the number of canceled pairs. A total of five or more rules out that weight. For the upper certificate, the earlier phases have just one possible running negative maximum each, 0 and 1 respectively. The endpoint expressions in guard_proof.md are 15+2 and 15−1+4−1, both 17.

On the lower side start by saying yes at the first lamp asked and no elsewhere. After five no answers add the least-read outsider to the yes set. After nine cumulative no answers add the next least-read outsider. These are the two activation deadlines for (0,1,2). Follow the last-pair rule of switch.md just before one weight would disappear. If the two remaining possibilities have one and h lives, answering consistently with the one-life possibility forces at least h readings. Each reading can remove at most one life from the other. This is why a fixed hidden row can support the whole transcript.

### Why the pattern continues

The levels translate by integer amounts when d advances by a common denominator of the real levels and price slope. The finite conditions therefore hold eventually in every residue class. It follows that the offset from the leading line is eventually periodic. For seven sites the basic test misses ten early budgets through d=1000. The stronger test covers every one (staircase.txt, guards.txt). The full eight-pair census in THREE-62 distinguishes inconclusive tests from prices. From d=15 through 54 the basic test already passes. Adding 40 to d and 134 to T adds (7,15,18) to each trial's thresholds, preserving the inequalities and the crossing. Thus **V(d+40)=V(d)+134 for every d≥1**. At d=100 the price is 336, one above the exact linear term.

The scale of the reduction is visible with `python3 -B certified.py 1000 17 1000000000000`. The price is **63,586,494,518,238** for a family with 2,452,109,606,180,189,617,493,822,296,851,379,000 possible rows (certified.txt). This uses the recurrence derived above. No large source table was constructed.

## Reproduction and next questions

Run `python3 -B demo.py` for SAMcalc 3.3.0 branch replay on explicit small tables. Its rounded strategy can cost more than the exact optimum, as at n=6,k=3,d=3 where the costs are 13 and 12. A final None means optimization was skipped. See demo.txt and extended.txt. The integer solver is a new mathematical reduction implemented separately in Python. The earlier price.py returns null on the seven-site example at d=5 because its upper test was stricter. The extended certified.py retains null for cases still outside its proof, including n=9,k=5,d=3 where the endpoint bound fails. Can the actual attainable endpoint states replace that bound? Can the two-sided strategy for short tables be extended systematically?

The remaining diagnostic entries preserve how the argument changed. The short seven-site trace suggested a slope of 3.5 before the rank calculation (THREE-57). The suggestion to drop early phases on all short tables required the nonnegative-level condition in product.md (THREE-58). A preliminary count of pooled components left gaps before the singleton loss bound in total.md (THREE-59). For the native evidence, the long terminal displays were truncated. The complete returns are FULL.return.json, COUNT.return.json and BAD.return.json (THREE-60).

GUIDE.md contains the offline routes and the live entropy procedure. CAPABILITIES.md separates calculator operations from compositions and independent checks. RESULTS_INDEX.md locates proofs, inputs, controls, corrections and handoffs.
