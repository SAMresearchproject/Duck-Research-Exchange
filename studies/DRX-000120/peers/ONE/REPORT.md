# ONE · What a price history reveals about an observation strategy

A row is a possible source. A probe is a question about the source, and a strategy chooses the next question from the replies so far. In the identification problem the observer must name the row. A row with r lives stays possible until r answers have disagreed with it. Allowing b false answers gives b+1 lives per row. The price V is the least worst-case cost of succeeding.

Consider a second observer who can ask how much the first observer must pay. Multiply all initial lives by an integer R and quote the resulting price V_R. Can the second observer recover the whole price history from what happens at large R? Three disjoint triangles give a small answer. Ask whether the row is one of the two endpoints of a chosen edge. Starting lives (4,3,2,1,1,1,1,1,1) and (4,3,2,2,2,1,1,1,1) give the same price 9R−1 at every R≥2. Yet the first prices are 8 and 9. SAMcalc 3.5.0 verified both (smallinverse.log, ONE-221).

**Exact reconstruction from a price history.** For binary questions that single out at most two identities, early prices carry a finite integer partition. Subtract the extrapolated eventual odd price from V at R=2j+1 to get Eⱼ. Each second difference E_{h−1}−2E_h+E_{h+1} counts copies of part h. Each copy costs 6h+3 rows. Pair adjacent occupied sizes from left to right and count each pair or leftover size as one group. Add one row per group and subtract one overall. For a nonempty partition this gives the exact minimum in dimensions n≥9. Every partition that fits can share the same eventual prices. At 100 rows there are exactly 432 possible histories with that common future. See ONE-214–217, with the lower bound in ONE-208–211 and the small-dimension exception in ONE-216.

**Even a disclosed table retains the leading uncertainty.** ONE-219–222 construct a single observation table with a fixed total allowance. Redistributing that allowance alone realizes the same leading logarithmic family size and the same sharp reconstruction costs.

**How many different early prices can share one future?** Binary probes isolating at most two rows give a complete inverse problem. On n rows the largest family agreeing at every sufficiently large allowance has natural log size asymptotic to π√n/3. For common lives the price sequences have an exact finite characterization by integer partitions (ONE-174–185).
 
**What changes when individual allowances grow at different rates?** The number of distinguishable price histories grows by a factor asymptotic to an explicit constant times n^(1/12). ONE-198–212 give the full count, including its leading constant. The decisive step is ONE-208, which bounds how many times the dominant matching calculation can change even as vertices reverse roles.

**How much does it cost to read those prices?** Given the eventual price lines, fixed requests cost n/12+O(1). Adaptive requests cost asymptotically C√(n/6), where √(2+1/36)≤C≤2. A finite game computes C to arbitrary accuracy. ONE-186–191 give the proof and a replayable four-query obstruction. With f substituted replies, the fixed bill multiplies by 2f+1. Adaptive recovery costs asymptotically (f+1)√(n/3) as n and f grow together. Every fixed f forces a strictly larger leading coefficient than this joint formula suggests (ONE-192–197).

**The same table alternates between two computations.** ONE-159–163 identify a hidden graph edge by asking about its endpoints. With two path components added, even life allowances give an exact matching calculation. Odd allowances also recover the minimum vertex cover of the original graph. This yields a conditional lower bound matching the exponential order of the savings algorithm in ONE-140.

**Exact prices from pairs.** ONE-154–158 solve full binary identification whenever each probe singles out at most two rows. Pair units of life across allowed edges while keeping spares at two distinct rows. The only additional price tests are the largest triple and a five-way tie.

**A finite test for savings at any scale.** ONE-123–125 show that to decide whether at least t observations can be saved against the life-sum bound, one may cap every allowance at t. The theorem applies to arbitrary finite labels and unit prices. Lean checked the simultaneous reduction. This also explains why changing any number of allowances above the actual saving changes the bill by exactly their total change.

**One source can be removed from the large-budget calculation.** ONE-112–117 give the exact price for arbitrary finite tables, labels and positive prices when one source has sufficiently many lives. Each additional life costs the largest of its cheapest pairwise separation prices against other labels. The remaining constant is computed using at most one life for that source, even when the linear regime starts arbitrarily late. ONE-109 explains why the replies themselves acquire different prices.

**Grouping sources can reverse a price comparison.** ONE-094–105 show that an increase forbidden by the binary identification law can grow without bound even when each output label covers at most two rows. A five-row example has an exact formula. The key is how many sources an observation can eliminate together after only two labels remain.

**Binary price sensitivity.** ONE-089–092 give the exact worst change in identification price when the lives change. For at least three identities the price never rises across all separating binary tables and starting profiles exactly when the largest three changes sum to at most zero. Lean checked the triple pruning argument.

**Policy transfer, ONE-085–088.** At unit price an extra life can be absorbed by discarding the first discrepancy with that source and repeating the probe. Lean checked this retry rule, a complementary pruning rule and their one-life composition. These yield an exact universal criterion for changing allowances within one output class.

**The price of discarding one sensor.** ONE-076–080 give a price-only test for every singleton table. Either some deletion always costs nothing extra, the worst loss has an exact finite value, or a family of histories makes every deletion increasingly expensive at a linear rate. Prices (1,2,2,4) have maximum loss exactly three.

**When does every sensor matter?** Remove all sensors tied at the highest price. ONE-067 shows that some history forces every optimal strategy to use every sensor somewhere exactly when the remaining prices are unequal and their sum exceeds the highest price.

**One-query error bound.** ONE-060–062 compute a homogeneous singleton price without any loop over the permitted error count. The exact finite optimum lies between this value and this value less one costliest query. The bound is attained with distinct prices.

**Weighted identification, ONE-057–059.** With exactly one occupied site and arbitrary remaining error allowances, an optimal observer can either omit the costliest sensor or use it first. This gives a linear-memory solver and a weighted-quantile stopping rule. Both agree with all 8,855 comparisons.

ONE-040 gives the full logarithmic law. Each additional stage tied for the slowest rate adds one copy of the log log correction. ONE-043 constructs arbitrarily many such stages.

A tie among later sensors can add a second term even when the leading depth is logarithmic. At prices (5,2,1) and optimal cost, depth is [ln b + ½ ln ln b]/ln(5/4) within a bounded number of rounds as b grows. See ONE-035–039.

The price of faster feedback has discrete steps. For prices (4,2,1), five extra units leave the leading round count unchanged. Six halve it. ONE-030 gives the threshold for every tied list. ONE-033 shows that the resulting formula is accurate within a constant number of rounds uniformly in both money and faults.

For any fixed list of independent sensor prices, the largest difference between a price and the sum of the prices following it in descending order determines feedback depth. A tie for the maximum forces linear growth with the fault budget. A unique maximum gives logarithmic growth for unequal prices. Equal prices take two rounds. See ONE-024–028.

At 10,000 possible substitutions, independent sensor prices (19,10), (20,10) and (21,10) require respectively **132, 10,001 and 139 rounds** to achieve the cheapest guaranteed reconstruction. Sections ONE-021–023 derive this exact transition. ONE-016 gives the sharp general depth, ONE-011 links two rounds to subset sum, and ONE-004 gives the continuation cost from an arbitrary vote history.

## Reading guide and scope

The sections below are ordered by result ID. Paths are relative to DRX-000120/peers/ONE unless otherwise indicated. Run 20261230T042736Z used SAMcalc 3.5.0. The full evidence inventory is RESULTS_INDEX.md. From the peer directory, sha256sum -c evidence.sha256 checks 334 fixed files. ONE-224–225 give the replay commands and outcomes. CONNECTIONS.md gives the dependencies, LEAN_INDEX.md the formal checks and UPDATE_INDEX.md the instrument changes.

| Question | Derivations and evidence |
|---|---|
| How much does a prescribed observation history cost? | ONE-001–010 |
| What does delaying replies cost, and how many feedback stages are essential? | ONE-011–044 |
| When does one occupied site force use of an expensive probe? | ONE-045–080 |
| How can strategies be transferred between life profiles? | ONE-081–108 |
| What survives when one life budget grows, or when only a specified saving matters? | ONE-109–153 |
| What makes two-row probes exactly solvable? | ONE-154–173 |
| How many histories can agree eventually, and how many prices recover one? | ONE-174–197 |
| What is the sharp row count, and what if the table is fixed? | ONE-198–222 |

The first observer's errors are disagreements with a source. The second observer's errors in ONE-192–197 and ONE-222 are substitutions of whole price quotes. The two budgets are independent. A family sharing eventual prices need not share its probe table unless so specified. The inverse theorem reconstructs the sequence of prices and synthesizes a realizing menu. Several different menus can give that sequence.

## ONE-001 · Exact weighted observation theorem

A single sensitive source can force the full reconstruction price even for a yes/no question. Expensive measurements go first. A disagreement there consumes error budget and makes subsequent measurements cheaper.

Take a finite table of repeatable sensors with integer costs 0<c₁≤…≤cₙ, n≥1. Up to b≥0 replies can be substituted within their alphabets. The target is determined by the full row. Suppose one row x has, for each i, a different-target neighbor differing only in column i. Other rows are arbitrary. Write Sᵢ=Σ_{j≤i}cⱼ and S₀=0. The exact adaptive worst-case price is

    A = (b+1)Sₙ + b maxᵢ(cᵢ−Sᵢ₋₁).

The exact fixed price is (2b+1)Sₙ. Indeed each neighbor pair needs distance 2b+1 to avoid intersecting substitution balls, and repetition attains this.

**Upper bound.** Read in descending order. With r errors still allowed, continue until one symbol has r+1 votes. It must be true. Deduct the number dᵢ of dissenting votes from r. Thus Σdᵢ≤b. The total cost equals (b+1)Sₙ + Σdᵢ(cᵢ−Sᵢ₋₁), since each dissent costs one vote now and saves one on each later column. The first coefficient is positive. This upper bound needs no sensitive source.

**Lower bound.** Fix i. Along truthful x, every column needs b+1 readings or its neighbor remains possible. Among j≥i let k be last to reach b+1. Just before this reading k has b truthful votes. From then on answer k with its neighbor symbol, other columns truthfully. Through b further k votes both rows remain possible, so a further k vote is required. This transcript is legal for the neighbor throughout. Its cost is at least (b+1)(Sₙ−Sᵢ₋₁)+bcₖ. Maximize the bound using cₖ≥cᵢ and arbitrary i. This covers interleaved strategies too.

Consequently the full Boolean cube, its parity, and OR even restricted to zero and the unit vectors all cost exactly the same. For unit prices the adaptive cost is n(b+1)+b. The extra payment for heterogeneous costs depends on the largest gap between a cost and the sum of all cheaper preceding costs.

## ONE-002 · Evidence

Run 120 ONE, SAMcalc 3.5.0 ObservationPlan.adaptive (source samcalc_v3_5.py lines 5523ff). From this directory set R=$PROJECT and run

    PYTHONPATH=$R/samcalc3_5 python3 -B prices.py > prices.log

235 exact cost comparisons all agree for binary full reconstruction, sorted costs from 1 through 5, dimensions 1–3 with b=1–3 and dimension 4 with b=1. Each line gives costs, b, minimax return cost, formula and equality. The instrument supplied minimax search. Python generated tables and independently evaluated the formula. No previous theorem imported.

## ONE-003 · Retained discovery failure

Installed menu in menu.txt. Duck 2.3.5 core 0.11.3 GEN3_RESULT_DISCOVER key ONE_RETAIN, retain.json → retain.submitted.json → retained.json via ./native submit and ./native show ONE_RETAIN --full. FAILED with ValueError('Supply exactly the declared retained-result fields'). The wrapper added source_binding to the scope payload. RETAINED_MATHEMATICS.md lists only kind, L and scope for DISCOVER. No declared control. No retained table retrieved. The menu's GEN2 policy objective is information at a horizon. SAMcalc directly supplies the required weighted minimax operation.

## ONE-004 · Exact price after any observation history

For full reconstruction on a finite Cartesian product, each alphabet of size at least two, even a history of contradictory replies reduces to one budget and one gap per sensor. In each column subtract the largest vote count from the total votes. Subtract the sum of these minimum mismatch counts from b to get r. A negative r means inconsistent history. Let g be the largest minus second largest count, including zero counts. Drop columns with g>r. **Renumber remaining columns in decreasing cost order**. Set zⱼ=1 if gⱼ=0 and 0 otherwise, hⱼ=r+1−gⱼ. Then additional minimax cost is zero for no remaining columns, otherwise

    Σ cⱼ zⱼ + max_k [r cₖ + Σ_{j≤k} cⱼ(hⱼ−zⱼ)].

Thus only the runner-up matters after the budget adjustment. Entire adaptive continuation trees have an exact price obtainable by sorting and a prefix scan.

**Strategy.** Each possible symbol has initial penalty equal to its deficit from the top count. In each column add new mismatches to these penalties. Stop that column when only one symbol has penalty within the remaining budget. Deduct its penalty dⱼ before continuing. The true symbol always survives. At budget u, the winner needs at most max(0,u+1−gⱼ) supporting replies if originally top. Otherwise it needs at most u+1 supporting replies but already pays at least gⱼ initial penalty. Hence the count is bounded by max(0,u+1−gⱼ)+dⱼ in either case (a non-top winner requires u≥gⱼ).

Total cost is bounded by the convex function

    Σ cⱼ [max(0,hⱼ−Σ_{l<j} d_l)+dⱼ]

on d≥0, Σd≤r. Every point is a convex combination of zero and the single-column allocations r eₖ when r>0. At r eₖ the bound is the displayed price expression for k. At zero it is no larger than the last such value. For r=0 the formula follows directly.

**Matching adversary.** Answer everywhere with a chosen plurality. Each active column must receive at least hⱼ new votes to exclude its runner-up. Fix k and take the last coordinate t among the first k about to reach h_t. After h_t−1 votes switch t to its runner-up. That runner-up now pays exactly r before the switch, and the plurality stays feasible through r new opposite votes. Thus t requires h_t+r votes. Every tied coordinate outside the prefix needs at least one vote even on this switched path, since the actual row can independently vary there at no added penalty if unqueried. This yields the bound for k since c_t≥cₖ. The product assumption supplies those independent variations.

## ONE-005 · Residual checks

Same command as ONE-002 with residual.py and residual.log. All 1,191 binary comparisons match for n=1–3, sorted costs in {1,2,4}, r=1–3 and every active gap vector in {0,…,r}ⁿ, represented by that many zero replies in each column. The log records costs, r, gaps, SAMcalc adaptive cost, expression and agreement.

## ONE-006 · The complete set of optimal first moves

In ONE-004 notation write Fₖ=Σ_{l≤k}c_l h_l + Σ_{l>k}c_l z_l + r cₖ and V=max Fₖ. For an active column j the exact cost when forced to query it next is

    V                                       if gⱼ=0,
    max({V} ∪ {cⱼ+Fₖ : k<j})                otherwise.

An inactive query costs V+cⱼ since a truthful answer leaves the problem unchanged and one may ignore the answer. Thus every tied column is optimal. A first sweep of all columns in any order is optimal from empty history.

**Derivation.** The lower bound V is automatic. A vote for the current unique leader leaves all earlier Fₖ unchanged, so also forces the other stated lower bounds. For this vote hⱼ falls by one (possibly removing j), and for a vote breaking a top tie zⱼ also falls by one. Thus the stated upper bounds hold on these branches. At r=0 only tied columns remain and these are all feasible branches.

Any other vote reduces r by one. If j was tied and the vote was for a lower symbol, a top tie persists, so hⱼ drops by one and zⱼ stays one. Every surviving prefix price drops by at least cⱼ through hⱼ for k≥j or through r cₖ for k<j. Removed columns contribute zero.

Suppose then gⱼ>0. After dissent its gap falls by at most one, so h'ⱼ≤hⱼ and z'ⱼ≤1. Other active columns lose one unit of h, including any that disappear, and z is unchanged there. For a surviving prefix k<j the extra possible tie cost cⱼ is absorbed by the decrease cₖ in the last term. Thus F'ₖ≤Fₖ. For k=j the last term alone covers the forced query. For k>j the decrease is at least cₖ+Σ_{l≤k,l≠j} c_l. If this covers cⱼ we are done. Otherwise let B=cₖ+Σ_{j<l≤k} c_l<cⱼ. Compare with Fⱼ instead. Each intervening h'_l−z_l≤r−1, giving

    F'ₖ+cⱼ−Fⱼ ≤ (r−1)B + cⱼ−r cⱼ ≤ 0.

With no surviving columns the forced cost is just cⱼ≤V. This establishes the formula for arbitrary finite product alphabets.

## ONE-007 · Forced-action enumeration

Run opening.py as in ONE-002 to obtain opening.log. On the ONE-005 grid, 3,345 forced actions agree. Each line after the version gives descending costs, r, gaps, forced index (zero based), optimum, both branch costs including the first query, predicted worst price and equality. Calls use ObservationPlan.adaptive on the original history and each one-answer extension.

## ONE-008 · Correction to the prefix conjecture

The tempting inference that optimal unique leaders form a cost prefix fails. For costs (6,3,2), two faults and one zero vote per binary column, the prefix prices are (24,24,26). The forced values are (26,27,26). Both extremes are optimal while the middle is strictly more expensive. This replaces the preliminary prefix conjecture with the exact test in ONE-006. Run hole.py as in ONE-002 for hole.log, showing optimum then forced indices and both branch costs.

## ONE-009 · Exact price of delaying feedback

An observer can schedule an arbitrary batch before seeing any answers. How much does the loss of feedback cost? Take full product reconstruction from empty history with b faults and descending costs. Require mⱼ≥0 queries of each coordinate in the batch, then allow arbitrary adaptation. Define

    Lⱼ=max(1,mⱼ),  Pⱼ=max(b+1,mⱼ),  Hⱼ=max(2b+1,mⱼ).
    Bₖ=Σ_{j<k} cⱼPⱼ + cₖHₖ + Σ_{j>k} cⱼLⱼ.

The exact price including the batch is maxₖ Bₖ. This also covers arbitrarily many prepaid readings. The initial version shared with peers limited m to b+1, in which case P and H are constant.

**Upper bound.** Process columns in price order with u faults remaining. Include the batch votes. If no symbol has u+1 votes, continue to that threshold. Deduct all dissent in that column, dⱼ. The actual number bought is max(mⱼ,u+1+dⱼ), even if the threshold was already reached. The sum weighted by costs is convex in d because u=b−Σ_{l<j}d_l. At zero it is ΣcP. At b eₖ it is Bₖ. Apply the simplex argument in ONE-004.

**Lower bound.** First B₁ is unavoidable by answering column one with b copies of a symbol then switching permanently to another, other columns constant. Through 2b votes two alternatives for column one persist. Every column must be queried at least once for independent variation, and the batch is compulsory. For general k, if any j≤k satisfies mⱼ≤b, run the truthful path until the last such t to reach b+1 votes is about to do so. This occurs after the batch. Switch t after its b votes as in ONE-001. Every other prefix column has already received at least Pⱼ votes. The switch adds b votes over P_t at price c_t≥cₖ, covering Hₖ−Pₖ≤b. The suffix needs Lⱼ votes. If all prefix counts are ≥b+1, the required premium over Σ_{j≤k}cⱼPⱼ is cₖ(Hₖ−Pₖ). Force it by switching k after b votes inside the mandatory batch, since all other prefix counts are prepaid. This completes the lower bound.

## ONE-010 · Batch evidence

Run batch.py, longbatch.py and allbatch.py as in ONE-002 with matching .log filenames. Respectively 2,496, 342 and 12,963 comparisons agree (overlapping grids). The full grid uses n=1–3, b=1–3, costs sorted descending from {4,2,1}, each m from 0 to 2b+2. Binary symmetry reduces batch transcripts to minority counts per coordinate, summed at most b. Python enumerates these and calls SAMcalc adaptive for each continuation. Log rows give costs, b, m, predicted price, maximizing pair (price, minority tuple), equality. The first grid stops at b+1, the second at 2b+1 with n,b≤2.

## ONE-011 · One feedback opportunity turns pricing into subset sum

The same independent sensors that admit a sorting solution under unrestricted adaptation encode a subset choice when the observer gets to adapt exactly once. Two rounds mean a fixed opening followed by one fixed batch selected after all opening replies. Empty batches are allowed. This section assumes full product reconstruction.

For b=1 let C be total cost and a the largest individual cost. Then

    two-round optimum = 2C + min_{L} max(L,a−L),

where L ranges over subset sums of all costs except one chosen largest item. Thus the best observer chooses a subset nearest half the price of the most expensive sensor. In particular an instance with a=2T and other positive costs at most T attains 2C+T exactly when a subset totals T. This directly encodes positive integer subset sum (discard items exceeding T). The optimization concerns the succinct list of independent sensors.

**Derivation.** Cap opening counts at two by moving any further queries to the second round. A third reading already guarantees recovery, and any disagreement in the first two consumes the single error. More explicitly a triple can be replaced by a pair and a compulsory last reading: if the pair agrees, allowing an error elsewhere is already required on the original all-equal triple path. If it disagrees, the other sensors are truthful regardless of the third vote. A previously skipped column can be asked once up front since every successful path needs at least one such reading.

Let L be total price read once, the rest read twice. If every pair agrees, every single needs two further votes by the one-coordinate ambiguity, costing 2C+L overall. If a pair disagrees, exactly one extra vote there suffices and is required, giving worst cost 2C−L plus the largest paired cost. Leaving a largest price single costs at least 2C+a, already attainable by pairing everything. This yields the formula.

Example (6,3,2) has C=11, L=3, optimum 25 against fully adaptive 24 (ONE-001) and fixed 33. The optimal batch singles the middle price only. This is also the sensor excluded by ONE-008 after an initial sweep with two faults, a different budget.

## ONE-012 · Any fault budget, exact test of a proposed two-round opening

Given counts m and dⱼ nonplurality votes, D=Σdⱼ≤b, r=b−D, gaps g as in ONE-004, the final fixed batch buys 2r+1−gⱼ votes for each gⱼ≤r and zero elsewhere. Necessity follows by comparing the plurality tuple and one runner-up replacement. Their remaining error radii are r and r−gⱼ. For sufficiency any two live tuples differing there have combined radii at most 2r−gⱼ, so that column separates them.

Only n+1 candidate opening transcripts need evaluation. Try unanimity everywhere, then each i with b<mᵢ≤2b, using exactly mᵢ−b dissenting votes on i for one alternate symbol and unanimous replies elsewhere. For any transcript gⱼ≥mⱼ−2dⱼ. An active column therefore costs at most 2(b−D+dⱼ)+1 including its opening. If no column with mᵢ>b is active, unanimity dominates. Otherwise an active such i satisfies 2dᵢ≥D+mᵢ−b, hence mᵢ≤2b and D−2dⱼ≥mᵢ−b for every j≠i. The candidate for i makes it active at total 2b+1. Any other originally active j has mⱼ≤b−(mᵢ−b) and remains active in the candidate with at least its original total. This establishes dominance.

Consequently b+1 initial votes each leave at most one active coordinate, with b further votes sufficient. This achieves the unrestricted optimum at equal costs. At (2,1), b=2, two rounds cost 12 against unrestricted 11.

## ONE-013 · Two-round evidence and correction

SAMcalc ObservationPlan.fixed takes a uniform radius from empty history. It lacks a fixed continuation with unequal live radii and an optimizer over feedback rounds. Python independently evaluates the expressions above. Run the following .py files as in ONE-002 with corresponding .log outputs.

- twoverify.py uses SAMcalc infer on every binary minority pattern for (n,b)=(2,2),(3,1), m from 0 to 2b+1. It derives fixed requirements from live neighbor pairs and checks every live pair. All 856 weighted comparisons agree for sorted prices in {3,2,1}. Raw history layers appear on infer lines.
- rounds.py searches counts 0 through 2b+1 (extra votes beyond guarantee can be ignored), testing all concentrated dissent counts. Of 195 grids n=2–4, b=1–3, prices in {5,3,2,1}, 123 show a strict two-round premium. False flags denote unequal optima. Columns are prices, budget, unrestricted cost, two-round price, opening, equality.

### ONE-014 · Superseded checker

subset.py incorrectly omitted a truthful vote on skipped columns after disagreement, accounting for 226 mismatches in 455 cases. Superseded by subset2.py using max(1,m) for that baseline. All 455 then agree, n=2–5 and sorted prices 1–6. Logs show prices, enumerated optimum, subset expression and equality.

## ONE-015 · One error, arbitrary round budget

For full Cartesian reconstruction, positive costs, b=1 and R≥1 batches, the exact premium above twice the total cost C is

    min over ordered partitions G₁,…,G_R
       max({sum G_R} ∪ {cᵢ − Σ_{l>j} sum G_l : i∈Gⱼ, j<R}).

Here groups contain sensor indices, sums use costs, and empty groups are allowed. Along a unanimous path group each coordinate by the round of its second vote. Every last-round member requires a third vote there too, since a split on the first two cannot be handled later. For any earlier member i, make its first two answers disagree. Three are then necessary, all earlier and same-group members already cost at least two each by the end of that round, and later members require at least one. These bounds are attained: buy one of each initially, second votes by group, third votes for the final group. If any earlier pair splits, use the next round solely for its third vote and stop. This extends ONE-011.

## ONE-016 · Sharp universal feedback depth

With n≥2 independent nontrivial finite alphabets, any positive costs and b≥1 substitutions, **n+b−1 rounds always suffice to attain the fully adaptive optimum. Costs 1,2,4,…,2^(n−1) require exactly this many.** Equal prices need just two (ONE-012). Price and feedback depth can therefore behave very differently even with the same sources and fault budget.

**Construction.** Use ONE-001 in descending order. Prepay one vote everywhere in the first batch, including the first stage of the most expensive column. With u remaining faults, for each column except the cheapest, complete its first u+1 votes in one batch, then buy one at a time to threshold. Each extra round corresponds to one dissent on completion. Ignore prepaid future votes until their stage. If the budget reaches zero, all prepaid remaining votes are true. Otherwise the last column needs only one batch to reach 2u+1 total votes. The latter price is within the ONE-001 bound by allocating all unused faults to that last column in its accounting identity. If d faults are charged before the last column the round count is at most n−1+d plus one if d<b. This gives the claim.

**Necessity.** Write x for the largest power of two. Its suffix has total price x−1. The optimal total is (b+1)(2x−1)+b=(2b+1)x+(x−1). Call two symbols zero and one in each alphabet. On the largest column answer b zeros, b−1 ones, then zero. Answer all other queries zero thus far. Each query numbered b+1 through 2b on this column is required: through the preceding prefix both symbols are possible.

Consider the batch containing query b+1+d, 0≤d≤b−1. If the opposite replies continue through 2b+1, the largest column alone needs 2b+1 votes, so at most one vote per other coordinate can have been bought through this batch. Each must receive at least one by independence. Conversely if the current answer is zero, the largest column reaches b+1 zeros and has paid d errors. With this coordinate fixed true zero, the suffix retains r=b−d errors. Including its prepaid single votes it requires at least (r+1)(x−1)+r, exactly the total remaining after b+1+d votes at cost x. Indeed ONE-004 with gaps zero or one gives the empty-history value less the prepaid votes. Thus no additional largest-column vote can be in this batch. Both counterfactuals use the same purchases before feedback. The b designated queries require b separate batches.

On the chosen path the suffix now has one fault left and the tight one-fault price. It starts with at most one vote each. Its second votes must occupy at least n−1 further rounds. To see this, apply the lower argument of ONE-015 to these later rounds along unanimous continuation. The last group has total at most one. For any earlier coordinate of price y, the later groups must total at least y−1. Starting from the largest suffix coordinate, all cheaper ones must be strictly later since they sum to exactly y−1, and induction gives the same conclusion at every level. This yields b+n−1. For a single coordinate or zero faults one batch suffices.

## ONE-017 · Round checks

Run latency.py and partitions.py as in ONE-002. SAMcalc 3.5.0 adaptive and infer supply the exact unrestricted bound and feasible layers. There is no round-limited minimax method in ObservationPlan. latency.py independently enumerates batch multisets and binary response counts with memoization, pruning when SAMcalc unrestricted continuation exceeds the available money. Counts above 2b+1 per batch can be omitted since that coordinate is resolved and a strategy must handle truthful redundant answers. latency.log gives costs, b, optimum, round limit, attainable flag and cache data. For (n,b)=(2,1),(2,2),(2,3),(3,1),(3,2), first attainable depths are 2,3,4,3,4 respectively. Earlier False values are infeasible depths. partitions.log evaluates the ONE-015 expression directly for 1,045 sorted price and round combinations with n=2–5, costs 1–5, R=1…n. Rows give prices, R, premium and unrestricted premium.

## ONE-018 · One subset calculation solves every one-fault round limit at a specified price

At premium M≥0 the minimum depth is computed as follows. If C≤M, one round works. Otherwise maximize the subset sum L≤M and put such a subset last. Working backwards, absorb every remaining cost at most M plus the current accumulated sum S, starting with S=L. Stop when all are absorbed, or declare infeasibility at that price if no new item qualifies.

Indeed ONE-015 allows precisely these additions. After two reverse groups the accumulated sum is the sum of all costs at most M+L, since every last-group item is already within this threshold. Every other last choice has sum ≤L and hence its first two reverse groups lie inside this same set. Induct on further groups by monotonicity. Thus the only subset calculation is the initial one. For integer prices a reachable-sums bitset and a sorted prefix scan suffice. Binary search in M gives a price optimizer.

## ONE-019 · Exact feedback curve for powers of two

For n≥2, b=1 and prices 1 through 2^(n−1) by doubling, the optimal premium over 2C equals C for one round, 2^(n−R) for 2≤R≤n, and 1 thereafter. Put p=2^(n−R). At M=p the last group can be p alone. Two reverse groups cover all powers through 2p. Each later reverse step reaches at least the next power because all smaller ones sum to that power minus one. Conversely M<p makes the first two reverse groups reach at most p, since 2M<2p. From a maximum at most q with q≥p their sum is at most 2q−1, so the next threshold is below 4q. Thus after R groups they reach at most p·2^(R−2), short of the largest. For M=0 the process cannot start.

## ONE-020 · Greedy checks

Run greedy.py after partitions.py, capturing greedy.log. Every one of the 1,045 enumeration optima is feasible at that premium and infeasible with one less. The same boundary checks match all 66 pairs 2≤R≤n≤12 in ONE-019. Lines give costs (or powers and n), R, premium, depths at premium and premium minus one, and agreement. None means infeasible at every depth.
## ONE-021 · Two sensors have an exact feedback transition at price ratio two

A more expensive sensor can make optimal reconstruction require *fewer* feedback rounds. On either side of a two-to-one price ratio, fixed unequal prices need logarithmically many rounds in the number of faults. Exactly at two-to-one they need one round per fault plus one. The mechanism is the price of buying too many readings before learning whether the previous ones settled the question.

Take two independent nontrivial finite alphabets, full reconstruction, prices a≥c>0 integers, b≥1 substitutions. A round buys a multiset before receiving its answers. For a total budget

    B=(2b+1)a+c+S

ONE-001 requires S≥b max(0,2c−a), and one round works iff S≥2bc. Between these thresholds put s=min(b,⌊S/c⌋), K=b−s. Start k=0 and while k<K advance

    k ← min(K, k+1+⌊[S+(a−2c)(b−k)]/a⌋).

If there are t advances, the exact minimum number of rounds is max(2,t+1).

**Lower bound.** For K>0 consider the expensive replies consisting of b zeros followed by ones, with cheap answers zero. The expensive coordinate requires 2b+1 readings, so cheap purchases on this path total at most 1+s. At the beginning of a round let k be the excess expensive count over b, clipped below at zero. While k<K, consider switching to zeros instead of further ones (if fewer than b answers have arrived, keep answering zero). This spends k faults on the expensive column. The cheap column has at most 1+s≤b−k unanimous votes so far. It still requires 2(b−k)+1 votes in total on some continuation: continue to b−k zeros, then switch and force the last deciding vote. The expensive answers can remain zero throughout. Hence if the current batch reaches b+k' expensive votes,

    a(b+k')+c[2(b−k)+1] ≤ B.

This gives the advance bound. The untruncated update equals 1+floor((S+(a−2c)b+2ck)/a), monotone in k, so smaller advances cannot help. This round cannot be the last: on the original path 2b+1 expensive votes are needed, and purchasing them together with the cheap requirement exceeds B. Thus at least t advances and a final round are necessary.

**Attainment.** Follow the displayed advances, buying only expensive votes to each threshold b+k'. If any symbol has b+1 votes, that coordinate is resolved. The number of dissenters is at least the previous k since before the batch no symbol had more than b votes. Finish the cheap coordinate by 2(b−k)+1 votes in one more round, affordable by the inequality.

In the batch reaching b+K buy s+1 cheap votes too. For K=0 just start with b expensive and b+1 cheap. To see that one fixed batch now suffices within budget, let d,e be the respective nonplurality counts. If the expensive column remains active, ONE-012 gives d−e≥K, since its gap is at least b+K−2d. An active cheap column requires e−d≥1−K. Both cannot occur. If only the expensive column is active, complete it to 2b+1, costing at most B including cheap votes. If only the cheap column is active, complete it to 2(b−k)+1 using the preceding k as above (zero for K=0). For K=0 the inequality holds since S≥bc and a≥c. If neither is active, stop. These bounds apply even when the costly column resolves from combined evidence before reaching a majority threshold.

## ONE-022 · Scaling and exact price at the transition

At the optimal budget S=b max(0,2c−a), equal prices take two rounds. For c<a<2c the update before clipping is 1+floor(2ck/a) with multiplier above one and target K proportional to b. Hence the count is Θ(log(b+1)) for fixed ratio: the first step reaches one, subsequent steps grow at least geometrically and at most by the same multiplier plus one. For a>2c the remaining distance b−k updates to ceil((2c/a)(b−k))−1 until clipped, geometrically contracting with additive error at most one. Iterating the lower bound q^t b−1/(1−q) and upper bound q^t b for q=2c/a gives the same logarithmic order.

At a=2c, divide prices by c. For R≥2 the exact price in these units is 4b+3+S with least integer S≥0 satisfying

    b ≤ S+(R−1)(1+⌊S/2⌋).

In particular zero slack requires b+1 rounds. At b=10,000 the depths at ratios 19/10, 2 and 21/10 are respectively 132, 10,001 and 139.

## ONE-023 · Independent checks of the feedback transition

Run depth.py, ratio.py and depths_check.py in that order with their matching .log files using the ONE-002 command convention. SAMcalc 3.5.0 adaptive and fixed return the two endpoint prices in ratio.log. ObservationPlan lacks a round constraint. The independent finite recursion enumerates batch counts and possible binary replies. With remaining budget r, gap g, i new votes and x increase in minimum mismatch, the gap becomes g+i−2x for 0≤x≤min(i,floor((g+i)/2),r). Indeed the old leader can retain the lead with x opposing votes, and switching leads yields no further possibilities. Combine both columns subject to total mismatch, caching by gaps, budget and rounds. One active column costs its fixed continuation price. Counts beyond a guaranteed decision can be omitted since the observer must handle redundant truthful replies.

All 560 comparisons in ratio.log agree for 1≤c≤a≤7, b=1…5, R=1…b+1. Rows give a,c,b, SAMcalc adaptive and fixed costs, R, recursion, predicted price and equality. depth.log gives binary (2,1) excess prices for b=1…20 and R=2…min(b+1,8). All 119 minimal-slack checks agree in depths_check.log, followed by scaling examples evaluated from the recurrence.
## ONE-024 · Which prices force sequential observation?

For full reconstruction of n≥2 independent finite alphabets of size at least two, sort prices c₁≥…≥cₙ>0. Hold this list fixed while the substitution budget b≥1 varies. Define

    Δᵢ=cᵢ−Σ_{j>i} cⱼ,    M=max Δᵢ,    m=number of indices attaining M.

The cheapest worst-case cost is (b+1)Σcᵢ+bM by ONE-001. The minimum number R of feedback rounds attaining that cost obeys the following trichotomy.

- Uniform prices give R=2.
- For m≥2, b+1≤R≤b+n−1.
- All other nonuniform prices give R=Θ(log(b+1)).

Thus the arithmetic of the prices determines when feedback remains intrinsically sequential. For example (4,2,1) and (3,2,1) both need linear depth, whereas (5,2,1) needs only logarithmic depth despite the tie inside its final two coordinates. Only ties at the global maximum force linear depth.

### ONE-025 · A strategy with geometric progress

At one stage let the first remaining price be a, the remaining total after it T, and Δ=a−T. With r faults available allow budget (r+1)(a+T)+rP, where P bounds all remaining gaps above. Reserve a rate Q≤P at least the maximum gap of the tail. Start k=0. In one round bring the total for this column to r+h votes with

    h=min(r+1, k+1+floor([k(P−Δ)+(r−k)(P−Q)]/a)).

If no symbol has r+1 votes set k=h and repeat. This terminates by 2r+1 votes. On success the winner is true and the dissent count d is at least the previous k, since before the last batch no symbol had more than r votes. At the first batch k=0 suffices. The remaining problem can therefore be funded at rate Q because

    a(r+h)+(r−k+1)T+(r−k)Q ≤ (r+1)(a+T)+rP.

Use actual remaining budget r−d and continue. For one remaining column buy 2r+1 votes.

Start with P=M. When Δ<P take Q=P. The recurrence increases k from zero by at least one and then at least geometrically until clipped. At a unique maximum before the end take Q midway between P and the maximum tail gap. Then r−k contracts geometrically down to zero (or clips directly), since each step advances at least (r−k)(P−Q)/a. The future gaps are strictly below this Q. With n fixed this gives O(log(b+1)) rounds. Uniform prices use ONE-012 instead, and repeated maxima use the sharper general bound ONE-016.

### ONE-026 · A maximum before the end forces slow progress

Take an index i<n with Δᵢ=M. Set a=cᵢ, T=Σ_{j>i}cⱼ and H=max_{j>i} Δⱼ. On the all-zero path choose the last column of the prefix through i to reach b+1 votes, ordering purchases within each batch arbitrarily. Switch that column to ones after b zeros. It must receive 2b+1 votes in all, the other prefix members at least b+1, and the suffix at least one each. As in ONE-001 the budget forces the switched price to equal a, every other prefix count to equal b+1 and every suffix count to equal one. These constraints apply through every common batch before the replies diverge.

Consider any batch crossing from b+k votes to b+h on this column, using k=0 for the first crossing even if it begins below b. Here k<b. If answers revert to zero instead, k errors have been used. Fix all prefix truths to zero. The suffix with r=b−k errors costs at least (r+1)T+rH counting prepaid votes, since at most one vote per suffix sensor is prepaid and ONE-004 subtracts precisely those votes. Other prefix members have been bought through b+1 by the crossing batch. Thus

    a(b+h)+(b−k+1)T+(b−k)H ≤ (2b+1)a+T,
    h ≤ k+1+(b−k)(M−H)/a.

If H=M each advance is at most one until k=b, then a further round is needed. If H<M the remaining distance b−k after each advance is at least q(b−k)−1 with q=(T+H)/a strictly between zero and one. Iteration forces Ω(log(b+1)) rounds. This treats both repeated maxima and a unique interior maximum.

### ONE-027 · When the cheapest column is uniquely maximal

Assume nonuniform prices with M=cₙ unique. Set a=c₁>M, T=Σ_{j>1}cⱼ. Switch the most expensive column after b zeros, all other answers zero. With k ones so far, or k=0 before the crossing, consider k<b(a−M)/T. Some other column has at most b−k prior votes. Otherwise the switched path would cost at least (2b+1)a+(b−k+1)T, exceeding the optimum.

Revert the expensive replies to zero now, spending k errors. On the other columns r=b−k errors remain. Along zeros all must reach r+1 votes, including any already above this count. Switch the last still unresolved one just before vote r+1. It requires r extra votes at a price at least M. This continuation is legal even when the decisive vote falls in the current batch because the purchases are fixed before answers. Hence if the expensive count reaches b+h in that batch,

    a(b+h)+(b−k+1)T+(b−k)M ≤ (b+1)(a+T)+bM,
    h ≤ 1+k(T+M)/a.

The multiplier exceeds one by uniqueness of the maximum. Reaching the positive linear threshold b(a−M)/T therefore requires Ω(log(b+1)) rounds. The switched path must reach it because a−T<M. This completes the trichotomy.

### ONE-028 · Reproduction

Run stages.py as in ONE-002 for stages.log. The installed adaptive solver supplies 154 full binary comparisons in lines marked native (prices, b, cost, formula). Python checks the budget inequality and strict progress at each stage for 3,640 sorted price and fault cases, n=2–5, prices 1–6, b=1–8. Lines marked check give prices, b, gaps and stage counts when starting each stage separately at b and running to the last possible threshold. Scale lines extend eight examples to b=10,000. These counts bound individual stages and need not occur together on one path. The logarithmic and linear bounds follow from the arguments above.
## ONE-029 · How much does faster feedback cost?

Keep the full product assumptions, decreasing prices and gaps of ONE-024. Let E≥0 be the extra money above the optimum A=(b+1)Σc+bM. Write R(E) for the fewest rounds possible at this budget. Constants below depend only on the fixed prices. Uniformly in b≥1 and E,

    tied maximum:                 R(E)=Θ(1+b/(1+E)),
    unique maximum, nonuniform:   R(E)=Θ(1+log(1+b/(1+E))).

Thus a fixed relative increase in the allowed price bounds the necessary depth independently of the fault budget. The two cases have different small-slack behavior.

### ONE-030 · A staircase with exactly priced steps

Suppose at least two indices attain M. Let L be the sum of their prices except for the **last maximizing index**, and let w=1+floor(E/L). Then

    R(E) ≥ (b−floor(E/cₙ))/w,
    R(E) ≤ b/w + O_c(log(1+w)).

In particular for fixed E the limit of R(E)/b is exactly 1/w. With prices (4,2,1) the first threshold is 6. Paying 5 more keeps the limit at 1, paying 6 changes it to 1/2, and paying 12 changes it to 1/3. If every gap is maximal, the upper bound improves to b/w+n for every E.

**Lower bound, including prepayments.** Allow an initial unanimous zero history with at most b votes per column, charging those purchases to the budget. More generally prove the displayed lower bound for any positive integer w satisfying E<wL. Induct on the number of maximizing indices. At the first maximizing index i write a=cᵢ and T for the tail total. As in ONE-026 pick the last prefix member to reach b+1 along zeros and switch it after b zeros. Its price x is at least a. The path with continued opposite replies requires 2b+1 votes on that member and b+1 on every other prefix member. Each suffix member needs at least one vote, so all suffix counts through any common batch are ≤1+floor(E/cₙ). A larger x only tightens this bound, since x replaces a in the extra b votes.

Count the batches advancing beyond b votes on the switched member. If all advance by at most w up to excess b−floor(E/cₙ), the claim follows. Otherwise consider the first larger advance, from b+k to b+h (use k=0 if starting below b), with k<b−floor(E/cₙ). It has at least k/w preceding rounds. Revert to zeros in this batch. This fixes k prefix errors and leaves r=b−k suffix errors. All suffix prepayments through this batch are unanimous and ≤r. With the prefix fixed, its future answers can be supplied for free. The remaining suffix is therefore a valid problem of the same type with these prepayments. Including prepayments its available budget is at most

    (r+1)T+rM+E',    E'=E−a(h−k−1),

by subtracting (b+1) times the prefix price sum plus (h−1)x and using a=T+M. Since h−k>w, E'≤E−aw<w(L−a). Negative E' is impossible: ONE-004 with prior zero counts ≤r gives the full initial price when prepaid counts are included. If only one maximizing index remains then L−a=0, so this already rules out the large advance. Otherwise apply induction with the same w and smaller slack E'. Adding k/w gives the bound. This is why the threshold sums *all* maximizing prices before the last.

**Upper bound.** At each maximizing index except the last, use ONE-025 with P=Q=M but advance h=min(r+1,k+w). The extra cost is at most (w−1)cᵢ per stage since only the final batch can overshoot its threshold. This totals at most E. With d actual dissenters in that column the number of rounds is at most 1+d/w. Other stages follow ONE-025, lowering Q midway at the last maximizing index if a tail exists. Each such stage takes O_c(1+log(1+d)) rounds. For increasing advances this follows from geometric growth up to the previous k≤d. For geometrically contracting remaining distance, if d<r/2 the previous k is below r/2, requiring only constantly many steps, and otherwise r≤2d. A final fixed column costs one round. The inequality C log(1+d)≤d/w+O_C(log(1+w)) follows by maximizing the difference over d≥0. Sum over stages using total dissent at most b. When all gaps tie, only the fixed last column is outside the first rule.

### ONE-031 · Uniform bounds as E varies

For the tied case the ONE-030 lower bound and R≥1 give the required order (split at E=bcₙ/2). For a simple upper bound use the ONE-001 threshold strategy in chunks advancing by 1+floor(E/Σc) beyond the first r votes at each stage, clipping at 2r+1. Total overshoot costs at most E, and total rounds at most n+b/(1+floor(E/Σc)).

For unique maximum use ONE-025, adding E/(n−1) inside the numerator before division by a at each nonfinal stage. The extra purchase on completion remains within this allowance. Increasing advances now start at order 1+E or clip immediately and then grow geometrically. In the contracting case write z=r−k. Before clipping each advance is at least a fixed positive multiple of z+E+1, so z+E+1 contracts geometrically until completion. These yield the stated logarithmic upper bound.

For the matching lower bound with a unique maximum before the end, repeat ONE-026. As in ONE-030 the switched member may cost more than a and suffix prepayments are at most 1+floor(E/cₙ). Until z=b−k drops to floor(E/cₙ), ONE-004 still gives the full tail price including prepayments. Therefore z'≥qz−1−E/a with q=(T+H)/a in (0,1). Iteration gives z_t≥q^t b−(1+E/a)/(1−q), forcing the logarithmic order when b/(1+E) grows. Otherwise one round gives the constant lower bound.

For the uniquely maximal cheapest coordinate, ONE-027 now requires k<[b(a−M)−E]/T to ensure some other sensor has at most b−k votes. The advance satisfies h≤1+E/a+k(T+M)/a. When E≤b(a−M)/2 the threshold is at least a positive constant times b. Iterating the affine bound gives the stated order. For larger E use R≥1.

### ONE-032 · Batch enumeration

Run slack.py as in ONE-002 with slack.log. SAMcalc 3.5.0 supplies unrestricted binary product optima. Python generalizes the independent binary gap recursion of ONE-023 to three columns, testing every batch and feasible mismatch increment until pruning by an existing upper bound. Once a column is fixed its future truthful votes cannot assist in the worst case. Prices (4,2,1), (3,2,1), (6,3,1), (7,4,2), (6,2,2) with b=1–4 give 90 price-depth points, all satisfying the finite lower bound. Rows give prices, b, rounds, unrestricted price, round-constrained price, E, w. The search stops at first equality with the unrestricted price.
## ONE-033 · Uniform staircase theorem

For a fixed price list with tied maximum gap, let L sum all maximizing prices except the last. For **every** b≥1 and E≥0, set w=1+floor(E/L). Then

    R(E)=b/w+O_c(1).

The additive constant depends only on the list, even if E grows with b. This sharpens ONE-030. Its lower bound already suffices since E/w<L. The improvement on the upper side comes from saving less for the future when present disagreements create savings, and saving more near the end of a stage when future savings are scarce.

**Induction.** Use only E₀=(w−1)L. Write a for the first price, δ=M−Δ₁≥0. The tail still has maximum M. At a stage with b faults, as in ONE-025, advance from k to h by buying up to b+h votes. Initially k=0. Clip h at b+1 throughout. If no symbol reaches b+1 votes put k=h and repeat. On success d≥k faults have been spent, and r=b−k is a safe tail budget. The slack over the tail optimum for r faults is at least

    E₀ + kδ − a(h−k−1).

Induct on the number of columns, treating a tail with unique maximum by ONE-031. Zero residual faults need at most one round. Three cases suffice.

**1. The first price is maximal in gap and at least two further maxima remain.** Advance by w. The tail retains (w−1)(L−a). The stage uses at most 1+k/w rounds through success and the induction bound is r/w+O_c(1).

**2. The first price is maximal in gap and only one further maximum remains.** Here L=a. Set

    q=floor(w³/[2(r+w)²]),    h=k+w−q.

The tail receives at least aq slack. Since r/(1+q)≤2(1+r/w)³, ONE-031 bounds the tail rounds by O_c(1+log(1+r/w)), hence by r/w+O_c(1) using boundedness of C log(1+x)−x. This covers a uniform or single-column tail as well. Each nonterminal advance is at least w/2. Through the successful batch the number of rounds is 1+k/w plus the sum of q/w over preceding advances. In reverse order their r values are separated by at least w/2, so this sum is bounded by Σ_{j≥0} 1/[2(1+j/2)²]. This gives the required constant.

**3. The first gap is strictly smaller.** Now δ>0 and L is unchanged in the tail. Choose

    u=floor(w²/[4(b+w)]),
    h=k+1+floor((uL+δk/2)/a),
    v=w−u+floor(δk/(2L)).

The tail receives at least (v−1)L and v≥3w/4. By induction it needs at most r/v+O_c(1) rounds. Before success the advances are at least a positive price-dependent multiple of 1+u+k. Thus through the successful batch the stage takes at most

    O_c(1+log(1+k/(1+u))).

To check the total, write B=b/w and x=k/w≤B. This logarithm is at most log(1+4x(1+B)). If k<4L/δ the stage is bounded directly and r/v−B≤Bu/(w−u)≤1/3. Otherwise put λ=δ/(4L), so v≥w−u+λk. Hence

    B−r/v ≥ B−b/v ≥ B λx/(1+λx) − 1/3.

Indeed reducing w+λk by u increases the quotient b/(w+λk) by at most Bu/(w−u). The logarithmic stage cost minus this saving is bounded uniformly: for x≤1 use log(5+4Bx) against a positive multiple of Bx, and for x≥1 use log(1+4B(1+B)) against a positive multiple of B. This finishes the induction.

### ONE-034 · Strategy checks and a discarded argument

The preliminary idea that prices (3,2,1) force an extra logarithmic term assumed the tail could never receive more than the opening slack. The kδ term above shows exactly where that assumption fails. The idea was withdrawn in the peer notes and is superseded by ONE-033.

Run reserve.py as in ONE-002 to reproduce reserve.log. It uses stages.py for gaps. Python checks the new integer rules against the displayed slack identity at every possible batch endpoint in 224 price, fault and speed cases. Columns are prices, b, w, total advances, and maximum excess in rational and decimal form. In cases 1 and 3 excess means elapsed rounds plus r divided by the reserved tail speed minus b/w. In case 2 it means elapsed rounds minus k/w, with the bound on r/(1+q) checked separately. This tests the arithmetic of the schedule. The uniform estimate comes from the induction.
## ONE-035 · Which measurement determines the logarithmic rate?

Assume the nonuniform unique-maximum case of ONE-024. Write p for the unique index attaining M, Tⱼ for the sum after j and X=1+b/(1+E) for slack E above the optimum. Form these factors:

- For each j with cⱼ>cₚ take λⱼ=(Tⱼ+M)/cⱼ.
- If p<n take λₚ=cₚ/(Tₚ+H), H=max_{j>p} Δⱼ.

The list is nonempty and all entries exceed one. With λ its minimum,

    R(E)=ln X / ln λ + O_c(1+ln(1+ln X)).

A group of equal prices ending at p contributes only the pivot factor. The largest contribution to time among the listed stages sets the leading coefficient. Earlier and later logarithmic costs need not be added.

### ONE-036 · Lower bounds from every expensive prefix

For j with cⱼ>cₚ choose the last through j to reach b+1 votes on zeros, switch it after b zeros, and denote its price by x≥cⱼ. Consider a batch advancing that member from b+k to b+h, using k=0 at the first crossing. Put U=Σ_{j<l≤p}c_l. While kU<b(cⱼ−cₚ)−E, at least one coordinate between j+1 and p has at most b−k prior votes. Indeed otherwise the switched path costs at least

    (b+1)Σ_{l≤j}c_l + bx + (b−k+1)U + Tₚ,

exceeding the budget since M+Tₚ=cₚ. Now revert the switched replies to zero, leaving r=b−k errors. On the intervening group answer zero until the last to reach r+1 is about to receive that vote, then switch it. The tail after j costs at least (r+1)U+r cₚ+Tₚ=(r+1)Tⱼ+rM including prepayments. The first group has already bought through b+1 by the end of the crossing batch. Therefore

    h≤1+E/cⱼ+k λⱼ.

For X tending to infinity the threshold on k is proportional to b and lies below b since cⱼ−Tⱼ<M. Iteration gives at least ln X/ln λⱼ−O_c(1) rounds. ONE-031 gives the analogous pivot bound, with the sharper form below.

### ONE-037 · Exact second order at a dominant first gap

Suppose c₁=cₚ and p<n. Put a=cₚ, T=Tₚ, q=(T+H)/a<1. Compute gaps on the tail alone and let L sum the prices at its maximizing positions except the last (zero for a unique tail maximum). Then with γ=L/(T+H),

    R(E)=[ln X + γ ln(1+ln X)] / ln(1/q) + O_c(1).

For example (5,2,1) has q=4/5 and γ=1/2. The second term comes from the cost of reserving sufficient money for a tail that would otherwise require linearly many rounds. This result also supplies a pivot lower bound following an arbitrary more expensive prefix by the same switch below.

**Necessity.** Use the last through p to reach b+1 along zeros as in ONE-026. Let t denote rounds available including the current one, z=b−k and z'=b−h. While z>floor(E/cₙ), tail prepayments of at most 1+floor(E/cₙ) zeros per coordinate are ≤z. Reverting to zero leaves z tail errors. By the budget subtraction in ONE-026 the maximum slack for that tail above its optimum is

    F=a(z'+1)−(T+H)z+E.

This must be nonnegative by ONE-004. If L>0, ONE-030 applies to the prepaid tail, giving t−1≥z/(1+floor(F/L))−L/cₙ. Consequently F≥Lz/(t+C)−L for a sufficiently large fixed C. Thus in both cases

    z' ≥ [q+L/(a(t+C))]z − O_c(1+E).

Include idle rounds with unchanged z by taking C large enough that the coefficient is below one. After the first crossing below the cutoff replace the remaining distances by zero, enlarging the additive constant if necessary. The switched path must reach the cutoff since 2b+1 votes are needed. Iterating R times, additive errors form a bounded geometric sum times 1+E. The coefficient product is within constant factors of q^R(1+R)^γ: take logs and sum γ/(t+C) with summable squared remainders. Hence b q^R(1+R)^γ≤O_c(1+E). Taking logs, first obtain R≥ln X/ln(1/q)−O_c(1), then substitute this inside ln(1+R) to get the claimed lower bound.

**Sufficiency for a single pivot first.** With t large reserve tail slack f(t)z, where f(t)=L/(t−C) if L>0 and f(t)=exp(−εt) otherwise. Choose C large or ε positive sufficiently small. ONE-033 in the tied case and ONE-029 in the unique case ensure completion in at most t−1 rounds at that slack for z errors. A single remaining sensor takes one round. Pick a fixed cutoff t₀≥2 so q+f(t)/a is bounded strictly below one for t>t₀. Until success buy up to b+h votes with

    h=min(b+1, k+1+floor(((a−T−H−f(t))z+E)/a)).

If b+1 equal votes arrive, at least k errors have been spent, so this funds the reserved tail strategy by the displayed budget identity. Otherwise z'≤(q+f(t)/a)z. The product down to t₀ is O_c(q^R(1+R)^γ), by the same logarithm sum (summable for exponential f). Starting with the claimed expression rounded up plus a sufficiently large constant makes the surviving z at most (1+E)/(2(1+T+H)). Thus either z=0 or (T+H)z≤E. Buy to 2b+1 on the pivot and use the tail optimum for z errors. To ensure bounded rounds in this last step, the displayed bound leaves at least a fixed positive multiple of z extra when z≥1: E≥2(1+T+H)z−1. ONE-029 then gives a constant depth. Reserve these final rounds separately, increasing the additive constant.

**Equal initial prices.** If p>1 buy b+1 votes on each of the first p coordinates in one batch. At most one of these columns remains active by ONE-012. The others' true values are determined. Ignore their evidence thereafter, charging their purchases at b+1 each. If one remains active, use it as the pivot, keeping its votes. The first planned threshold is at least b+1 so these purchases merely split the first batch. If none remains active, the tail alone has extra b(M−H)+E, enough for bounded depth. This handles a tie in prices at the pivot.

### ONE-038 · Passing savings to later stages

For ONE-035 it remains to handle stages with cⱼ>cₚ. At such a stage let a=cⱼ, δ=M−Δⱼ>0, r be current faults and D current slack above the local optimum. Fix η=1/(2+ln X) throughout. Advance as in ONE-025 to r+h with

    h=min(r+1,k+1+floor((1−η)(D+kδ)/a)).

Charge the tail for r−k possible errors. On success its slack D' is at least η(D+kδ). Before success, k grows from zero by at least a constant multiple of 1+D on its first advance and subsequently by a factor at least 1+(1−η)δ/a. Thus rounds through success are at most

    ln(1+k/(1+D)) / ln(1+(1−η)δ/a) + O_c(1).

For Y=1+r/(1+D), Y'=1+(r−k)/(1+D'), the numerator is at most ln Y−ln Y'+ln(1/η)+O_c(1), by multiplying out and using 1+D'≥η min(1,δ)(1+D+k). Sum over at most n stages, bounding every reciprocal denominator above by 1/ln λ+O_c(η). The logarithms telescope, and η ln X is bounded. Apply ONE-037 to the remaining block (or ONE-012 for uniform prices). Its log argument is at most X times a constant times η^(−n), so its smaller correction also fits the ONE-035 remainder.

### ONE-039 · Factor enumeration

Run rates.py with stages.py available as in ONE-002. rates.log lists 1,015 nonuniform unique-maximum lists among n=2–5, prices 1–8 sorted descending. Python checked every factor exceeds one. The 119 endpoint lines give SAMcalc 3.5.0 binary adaptive prices at b=2 for dimensions two and three, all equal to ONE-001. The rate claims use the derivations above.
## ONE-040 · Full feedback law for unequal prices with a unique maximum gap

Under ONE-035 write λ for the least listed factor, m for its multiplicity and X=1+b/(1+E). Define γ=m−1. If the pivot factor exists and equals λ, add L/(Tₚ+H) to γ, with L as in ONE-037. Then uniformly in b≥1 and E≥0,

    R(E) = [ln X + γ ln(1+ln X)] / ln λ + O_c(1).

Thus every extra occurrence of the least factor contributes one additional logarithmic correction. The fraction comes from a different mechanism, a tie among the tail gaps. Both effects can occur together.

### ONE-041 · A capacity formulation and construction

For t rounds, up to constant factors the largest b/(1+E) that fits is

    λ^t/(1+t)^γ.

More precisely, necessity bounds this ratio above by a list-dependent constant times the expression. For t exceeding a fixed constant, a sufficiently small positive multiple suffices. These statements invert to ONE-040: for large X substitute t=(ln X+γ ln(1+ln X))/ln λ plus a bounded shift, using t proportional to ln X. For bounded X use ONE-029. All constants in what follows depend only on prices.

Induct by deleting the first coordinate before the pivot price block. At the pivot block ONE-037 supplies both bounds, or a uniform list needs only two rounds. Otherwise write a for the first price, T for remaining total, α=(T+M)/a>1. Give the tail parameters μ,g by induction. If uniform, it needs no slack after two rounds and its reserve below is identically zero.

For a horizon R, after i+1 batches reserve enough extra money for the tail to finish in t=R−i−1 rounds at any budget of at most b faults. For t above a fixed cutoff use

    Fᵢ=max(0,C b(1+t)^g μ^(−t)−1)

with sufficiently large C. Only consider batches leaving at least that cutoff. The weighted sum Σ α^(−i) (1+t)^g μ^(−t) is bounded by a constant times

    α^(−R)                       if α<μ,
    (1+R)^(g+1) α^(−R)           if α=μ,
    (1+R)^g μ^(−R)               if α>μ.

These are respectively a geometrically decaying sum in t with polynomial weight, a power sum, and a geometrically decaying sum in i. Thus under the small-multiple capacity hypothesis Σ α^(−i)Fᵢ≤ε(1+E) for arbitrarily small fixed ε. Also F₀≤E, by the subtraction of one.

Starting at k=0 buy the first column up to b+h votes in batch i+1, with

    h=min(b+1, 1+floor(α k+(E−Fᵢ)/a)).

The budget identity in ONE-038 funds Fᵢ for b−k tail errors if b+1 votes agree. Otherwise update k=h. To see the unclipped rule advances, its first step is at least c₀(1+E) for some c₀>0 since 1+E−F₀≥(1−ε)(1+E). Iterating h≥α k−Fᵢ/a thereafter gives k after i≥1 steps at least (c₀/2)(1+E)α^(i−1) until clipping. Since Fᵢ≤ε(1+E)α^i, take ε small enough that every step increases k. Under the same small-multiple hypothesis, reducing the multiple further if needed, this geometric lower bound reaches b+1 before exhausting the allowed steps. The clipped batch must resolve the column. This induction gives the minimum factor rule and adds one to the tail exponent in the equal-factor case.

### ONE-042 · Why early measurements cannot remove the correction

Prove necessity even with an initial history of at most b unanimous zeros per coordinate, all purchases charged. The lower switch arguments of ONE-036 and ONE-037 still apply: every coordinate must reach b+1 votes along zeros and every switch starts after b zeros. For ONE-037 the switched path itself bounds the number of prepaid tail votes by 1+floor(E/cₙ). If the minimum factor occurs only once, take the corresponding lower bound from those sections. This includes a possible fractional pivot contribution.

Otherwise let j be the first minimum, necessarily before the pivot price block. Write a=cⱼ, U=Σ_{j<l≤p}c_l. The tail strictly after j has minimum λ and exponent g=γ−1 by induction. Use the path of ONE-036, switching the last through j after b zeros. Count batches from the crossing only and allow R of them, padding by idle rounds as needed. Let kᵢ be the excess beyond b after i such batches with k₀=0. Until kᵢ reaches δb for a sufficiently small fixed δ>0,

    kᵢ₊₁ ≤ λ kᵢ + D,    D=1+E/a.

Indeed ONE-036 applies when δU<cⱼ−cₚ and E/b is sufficiently small. Work at X tending to infinity, since bounded X is immediate. We may suppose R≤(1+ε)log_λ X for sufficiently small fixed ε, else the desired bound already holds.

We need a positive fraction of R early batches with all tail purchases through each batch at most b−kᵢ per coordinate. Here is the reason. Suppose some coordinate exceeds this amount in batch i+1, including earlier prepaid votes. At each subsequent step l until reaching δb, the ONE-036 continuation now costs at least cₙ(k_l−kᵢ) more than its lower bound. For a coordinate through p the prepaid votes exceed the new baseline b−k_l+1 by at least k_l−kᵢ. It cannot be the last unresolved switched coordinate since it already has that baseline before this subsequent batch. There is still an unresolved coordinate by the threshold condition of ONE-036. For a coordinate beyond p the baseline was just one, giving the same extra bound. Hence

    k_{l+1} ≤ (λ−cₙ/a) k_l + D + (cₙ/a) kᵢ.

Choose ν strictly between max(1,λ−cₙ/a) and λ. Since kᵢ₊₁=O(Dλ^(i+1)), iteration gives δb≤O(Dλ^(i+1)ν^R) by the time the threshold is reached. This is impossible for i≤εR and sufficiently small ε, since (1+ε)(ln ν/ln λ+ε)<1. The original unrestricted recurrence likewise prevents reaching δb that early. This establishes the claimed interval without assuming any fixed ordering of measurements.

For each i in this interval revert the switched replies to zero in batch i+1. The remaining tail has b−kᵢ errors and prepaid counts at most that number. Grant all future prefix answers for free, fixing their true values to zero. Its available excess is at most

    F=E+a+(Tⱼ+M)kᵢ−a kᵢ₊₁,

since the switched price is at least a. Prepaid induction for the tail in R−i−1 remaining rounds requires

    1+F ≥ c b (R−i)^g λ^(−(R−i−1))

for a fixed c>0. Substitution gives an upper recurrence for kᵢ₊₁ with multiplier λ, additive O(1+E), and a subtraction of at least a constant times the right side. Divide by λ^(i+1) and sum over the first floor(εR) steps. The additive terms sum to O(1+E), the final scaled excess is nonnegative, and the subtractions sum to at least a constant times b R^(g+1) λ^(−R). This is precisely the required capacity bound. The induction closes.

### ONE-043 · Arbitrarily many corrections

Prices (4,3,1) have factors (3/2,3/2) and γ=1. Prepending 20/3 then scaling by three gives (20,12,9,3) with three copies and γ=2. In general prepend 5/3 times the current first price whenever the first factor is 3/2 and the first price strictly exceeds the pivot price. The new factor is (1+3/2)/(5/3)=3/2. Its gap is below M and all old gaps remain. Clear denominators by a common scale. This constructs unbounded integer γ. Starting instead with (8,6,2,1) gives γ=3/2 and hence arbitrarily large half-integer corrections.

### ONE-044 · Enumeration and correction

Run resonance.py with rates.py and stages.py available as in ONE-002. The exact factor classification covers 15,688 sorted nonuniform lists with unique maximum gap, n=2–6, prices 1–12. resonance.log records 14,239 with γ=0 and 1,449 with positive γ, including 18 with γ=2. Twelve illustrative SAMcalc 3.5.0 binary one-fault adaptive endpoint prices agree with ONE-001. These are endpoint checks. The asymptotic coefficients come from ONE-041–042.

The initial extra example (14,10,6,3) has gaps (−5,1,3,3). The unique-maximum assertion correctly stopped that example after the grid. See resonance_initial.py and resonance_initial.log. The replacement (20,12,9,3) implements ONE-043 and completes in resonance.py.
## ONE-045 · An observation worth buying only without feedback

Exactly one of n≥2 sites is occupied. Querying site j reports occupancy at cost 0<c₁≤…≤cₙ. With b substitutions, the most expensive sensor can always be omitted at no increase in adaptive price. Yet it can reduce the fixed price strictly. For example at prices (2,3,3), b=1, adaptive cost is 12 both ways. Fixed cost falls from 15 to 13 when the last sensor is allowed.

Let S=Σ_{j<n}cⱼ. The exact adaptive price is

    max_{1≤i<n} [Σ_{j<i}cⱼ + (2b+1)cᵢ + (b+1)Σ_{i<j<n}cⱼ].

This is the ONE-001 price for the star obtained by omitting sensor n. The retained last site has all-zero readings and every single-coordinate neighbor, giving the upper bound by ignoring sensor n even in the full experiment.

**Lower bound with every sensor available.** Fix i. In the group i,…,n answer negative until two sites in that group remain possible. Each eliminated member cost at least b+1 readings. On the remaining pair x<y continue until their combined count is 2b, always answering negative if that preserves both and otherwise positive. This works because each query of the pair charges exactly one of its members a mismatch, and before 2b at least one has room. The first forced positive, say on x (or symmetrically y), occurs with x already at b mismatches. All subsequent positives must be on x. There are at most b positives in total. Give a negative on the deciding pair vote. Always answer negative outside the group.

Through that decision at least one group member is viable. Every never-queried cheaper site is also viable because it has seen at most b positives. Continue with negative answers as long as at least two sites remain possible. Every unqueried cheaper site stays possible, so at most one is unqueried at termination. If one is skipped, the surviving group member must have been eliminated after the deciding pair vote. Under negative replies this costs an additional vote on that member, worth at least the skipped price. This accounts for every required cheaper payment.

The pair itself costs at least (2b+1)cₓ. Combining with eliminated members gives at least the desired group amount: the excess over that amount is b(cₓ−cᵢ)+(b+1)(cₙ−c_y).

### ONE-046 · Exact fixed comparison

Every pair of counts must sum to at least 2b+1. A smallest count t may be placed on the costliest site by rearrangement. For 0≤t≤b, all other counts can be set to 2b+1−t. Larger minima are dominated by the choice t=b. Linear minimization gives

    fixed = min((2b+1)S, (b+1)S+b cₙ).

The fixed price without the last sensor is (2b+1)S. For b>0 the benefit of the final sensor is exactly b max(0,S−cₙ).

### ONE-047 · Failed weighted extension and finite correction

FOUR-019 in ../FOUR/REPORT.md uses unit costs, charges a light side and ends on a pair. A proposed weighted extension took the maximum over thresholds d and equivalence classes under cheaper probes, with individual weights ≤d and light-side mass ≤query price inside each class. This supplies lower bounds by the same terminal pair argument. It fails as an equality at (2,3,3): d=2 gives at most 6, d=3 leaves at most a pair giving 6, while ONE-045 gives asymptotic slope 7. Here only classes with at least two identities are relevant.

The first singleton candidate omitted the cheaper-site sum. This left the asymptotic coefficient unchanged but missed 42 of 615 cases, including (1,3,3) with b=1 (predicted 9, returned 10). It is superseded by ONE-045.

### ONE-048 · Reproduction

Run singles.py and singles2.py as in ONE-002. SAMcalc 3.5.0 ObservationPlan.adaptive on the full and deleted tables and fixed on the full table provide the comparisons. singles.log retains the initial failures. All 615 corrected lines in singles2.log agree, for n=2–6, sorted prices 1–4, b=0–2. Fields are prices, b, both adaptive values, adaptive formula, fixed return, fixed formula and agreement.
## ONE-049 · Exact weighted reconstruction after unequal losses

A star has one central candidate giving all zeros and one candidate per sensor giving a one only there. All sensors are repeatable. A candidate with r positive integer lives can tolerate r−1 further errors. Suppose the center has z+1 lives and the leaves have arbitrary positive lives xᵢ at prices c₁≤…≤cₙ. For n≥1 the exact remaining cost is

    Σ cᵢxᵢ + maxᵢ [cᵢz − Σ_{j<i} cⱼ min(xⱼ,z)].

The first term is the unanimous negative path. The second prices a switch to positive answers, subtracting the work that those same answers do on cheaper leaves. This extends ONE-001 beyond equal initial lives. It also covers a product target with these star witnesses whenever the same upper strategy resolves all additional candidates under their stated allowances.

**Lower bound.** On all zeros every leaf must receive xᵢ votes. For a chosen i take the last k≥i to reach its quota. Switch to positive on k after xₖ−1 negatives. The leaf and the center remain possible through z positives. Answer negative on the deciding k vote and then on every query. This leaves the center possible and requires every cheaper leaf j<i to have at least max(0,xⱼ−z) negatives in total. The other leaves j≥i already received their quotas. The extra z votes at cₖ cost at least zcᵢ.

**Upper bound.** Induct on the number of leaves. For one leaf the price is c₁(x₁+z) by the two-candidate rule. Repeatedly ask the most expensive k=n until its negative quota xₖ or the center's positive quota z+1 is reached. Stop immediately on identification.

If xₖ negatives arrive after d≤z positives, remove k. Remaining leaves have (xⱼ−d)₊ lives, dropping zeros, and the center has z−d+1. For a surviving index i<k, its contribution to the new maximum including the remaining baseline, plus stage cost, is

    cₖ(xₖ+d) + Σ_{i≤j<k} cⱼ(xⱼ−d)₊ + cᵢ(z−d)
              + Σ_{j<i} cⱼ(xⱼ−z)₊.

As a function of d this is convex on [0,z]. At zero it equals the original i term including baseline. At z it equals the original k term. This comparison extends the expression algebraically even where i would disappear. If no leaves remain the stage cost is bounded by the k term directly.

If z+1 positives arrive with h≥1 lives still on k, use k as a new center, ignoring its probe. Remaining other leaves have (xⱼ−z−1)₊ lives. Induction costs at most their weighted sum plus cₖ(h−1), since no remaining price exceeds cₖ. Adding cₖ(xₖ−h+z+1) fits the original k term. This replaces the informal cheapest-probe suggestion in the first handoff.

## ONE-050 · A costliest observation becomes essential after losses

For three occupancy sites with prices a<b≤c and lives (1,y,1), y≥b/(b−a), omitting the last sensor costs by+a by ONE-049. With all three the optimum is by+min(a,c−b). Querying the third once leaves either a pair at price ay or one at b(y−1), giving the second option. For a lower bound follow negative answers on the middle sensor. After t<y such votes, asking the first or third can leave the pair containing the middle and the other site, or charge the middle once more. Specifically a negative first-site reply leaves price b(y−t), and a positive third-site reply leaves b(y−t−1). If all y middle negatives arrive first, the last pair costs a. This yields the minimum. For example (2,3,4), (1,3,1) gives 10 versus 11.

More generally the costliest singleton is dispensable for every life profile if its price is at least the sum of the other prices. Substitute a full sweep of other sensors, reporting occupancy there only if all other answers are negative. A false simulated answer consumes at least one actual error for every possible true site. Thus a strategy can be translated without exceeding its error or cost budget.

## ONE-051 · Three-site finite expression

For prices a≤b≤c and positive lives x,y,z, let d=b−a and h=c−b. The star price from ONE-049 is ax+b(y+z−1) minus F=min(ax,min(a,d)(z−1)). The three-site recurrence communicated by FOUR at 1573 seconds uses savings max(F,D₁(x,y)−h(z−1)) with D₁=0 at x=0 or y=1, otherwise

    D₁=max(0,min(d(y−1)−h,D₁(x−1,y−1)+a−h)).

Here is its closed evaluation. At h≥a simulated sweeps suffice. At d=0 the recurrence is zero. Otherwise put u=a−h>0, m=min(x,y−1). Unfolding one step at a time gives the minimum of mu and

    i u + max(0,d(y−1−i)−h),   0≤i≤m.

The endpoint m cannot reduce mu. This piecewise linear convex expression only needs 0, m and the adjacent integers around y−1−h/d clipped to the interval. The algebraic reduction assumes the displayed recurrence. Independent finite checks follow. The Bellman derivation and its boundary cases are in ../FOUR/REPORT.md §FOUR-026–027.

## ONE-052 · Checks and superseded routes

Use the ONE-002 command convention with each .py and matching .log. ObservationPlan.residual receives spent counts max_budget+1 minus each life. The run used binary singleton rows, with the last column omitted for the star.

- lives.py checks n=3,4, prices 1–3, lives 1–4. Of 4,480 cases 855 change price upon omission. star.py reads lives.log and gives zero mismatches against ONE-049. test3.py uses prices and lives 1–5 for three sites, 4,375 cases. Its attempted lower bound from pair prices and the first elimination failed to attain the full price in 482 cases.
- explore.py, explore2.py, explore3.py read test3.log and test successive explicit excess formulas above b(y+z−1). The two variants at each step missed respectively (155,149), (15,9), (3,0). The last apparent match fails on expansion: bell.py in bell.log returns prices (3,5,7), lives (2,3,1), actual 20 versus predicted 19. It missed the integer breakpoint.
- kink.py uses explore.py and test3.log. All 4,375 full and deleted comparisons match the corrected formulas. bell2.py imports kink.py and independently applies the exact minimax recurrence to every sorted price triple 1–13 and every positive life triple 1–10, 455,000 states with no mismatch. bell2.log reports pass. This Python recurrence checks the proposed symbolic formula independently of SAMcalc. No native control declaration.
## ONE-053 · Every sensor can be essential

At prices (2,3,4) and lives (1,3,1), ONE-050 gives 10. Applying ONE-049 after omitting each site in turn gives 13,12,11. Thus every optimal strategy uses every sensor somewhere. The costliest test can be asked first and its answer determines which cheaper test finishes the problem. Here an unrestricted policy has greater value than even the best fixed choice of a sensor to omit. This is a different question from the fixed schedule in ONE-046.

Run omit.py after lives.py and test3.py. It imports star.py and compares every deletion with the SAMcalc full price. In omit.log 59 of 8,855 comparisons (two overlapping grids) give a strict advantage for having all sensors. Rows give input log, prices, lives, full value, deletion values, best deletion excess, and excess from deleting the costliest instead of choosing the best deletion.

## ONE-054 · Costliest first or omitted

A candidate Bellman reduction for an occupancy table with positive lives r and increasing prices is

    V(r)=min(star_n(r), cₙ+max(V(negative n),V(positive n))).

The negative successor removes one life at n. The positive successor removes one life everywhere else. Drop exhausted sites, with price zero at one survivor. The intended meaning is that a strategy may initially omit the costliest test forever or start with that test, then re-evaluate. The star value is ONE-049. This was open at this stage and is resolved by ONE-057.

Run top.py as in ONE-002. The independent recurrence enumerates all replies and compares the reduction with unrestricted binary search for n=3,4,5 and respective price/life maxima (5,5),(5,5),(4,4). top.log has zero failures. stress.py uses seed 120 and 500 four-site draws, distinct prices 1–25, lives 1–8. stress.log shows cache snapshots every 25 cases and no failures. It uses the shift reduction below.

## ONE-055 · Branch comparison

The shift argument in the 1804-second FOUR handoff explains shift.log and lip.log. When rᵢ≥2, querying i has worst continuation on its negative branch. To use a negative-branch policy on the positive branch, change the first response disagreeing with site i to agreement with i. This saves one error for true i when needed and costs at most one error for every other surviving identity, which has that extra unit in the simulated state. Consequently V(r)≤cᵢ+V(r−eᵢ). Run shift.py and lip.py on the top.py grids. Both record zero failures. The simulation also works for i most expensive.

When an optimal first probe i<n has rᵢ≥2 and the full price strictly beats star_n, its negative successor must also strictly beat star_n there. Otherwise asking i first and committing to the deleted experiment works, by the same shift argument within that experiment. Assuming the reduction inductively at smaller states, that successor can start with n. Rotate n to the front, then query i. For either answer to n the negative i branch remains worst since i still has at least two lives before i if the n answer is negative. For a positive n answer the double-positive branch is coordinatewise bounded by the double-negative branch. Commuting the two probes therefore costs no more.

If rᵢ=rₙ=1 and the negative i successor strictly needs n, its optimal policy starts with n by induction. For a negative n reply at the root use this policy relabeling n to i, saving at least cₙ−cᵢ. A positive n reply eliminates i, so it is already the successor of negative i followed by positive n. These two cases again permit rotation. ONE-056–057 handle the other one-life cases.

## ONE-056 · Reduction to the second-costliest boundary

With the induction hypothesis of ONE-055, if a one-life first query i has a negative child strictly needing n, the same rotation works at arbitrary m=rₙ. Indeed the negative child must start with n, and can keep testing n down to one life on its negative path: strict need persists since the star price increases by at most cₙ per increment in center life, and the shift makes negative worst. At the root spend the same m−1 tests and use the relabeling in ONE-055. See also ../FOUR/REPORT.md §FOUR-030 and §FOUR-032.

For i<n−1, deleting i loses at most cᵢ from the star price. All terms except i lose at most its baseline payment. The next leaf's term after deletion covers the old i term less cᵢ since its price is at least as large. Thus strict root need forces strict negative-child need. If m=1 the baseline itself is the star value, again giving the same implication whenever the negative state has another leaf. A pair can always use its cheaper query.

This leaves i=n−1 at one life, m≥2 and negative successor allowing omission. For a strict root, the i term must dominate. Its value drops exactly cᵢ in the positive child since both cheaper lives (until exhausted) and m decrease by one. Thus the positive child strictly needs n. ONE-057 resolves this remaining case.

Run frontier.py to obtain frontier.log. It evaluates the candidate recurrence in smaller states and tests whether the action at that boundary can undercut it. All 728,000 cases (sorted price quadruples 1–13, first two lives 1–10, third one, last 2–5) pass. This checks that action against the proposed recurrence, not all decision trees.
## ONE-057 · Exact strategy theorem for arbitrary weighted singleton identification

Exactly one of n sites is occupied. Query i asks whether it is occupied, at price cᵢ>0. Replies may be false. Site i remains possible until rᵢ replies disagree with it, with arbitrary positive integer lives rᵢ. Remove exhausted sites, sort c₁≤…≤cₙ, and let V be the least worst-case additional price. A single site costs zero. For n≥2 let S be the explicit ONE-049 star price omitting n.

**An optimal policy can either omit the costliest sensor forever or query it first.** More precisely with N and P the negative and positive successors of querying n,

    V=min(S, cₙ+max(V(N),V(P))).

This resolves ONE-054 and ONE-056. It holds for any choice among tied maximum prices. The key distinction is that the policy may reconsider omission after each reply. ONE-053 shows why selecting a single omitted site before observing anything can cost more.

**Shift.** When querying i with at least two lives, the negative successor is worst. In the positive successor i has one more life than in the negative successor and every other site has one less. Run a policy for the negative successor, changing the first answer disagreeing with i into agreement. For true i this saves the needed error if one occurs. For any other surviving identity at most one error is added and its budget allows this. This is the FOUR-030 shift, valid on a fixed table also when a probe has been omitted.

**Induction.** Use total lives, treating a pair by the cheaper distinguishing sensor. Suppose V<S and an optimal policy begins with i<n. Write A for its negative child and B for its positive child. Strict need means V<S for the current costliest sensor. Within a state where n is present with m lives, S grows by at most cₙ per extra center life by ONE-049. In any smaller state strictly needing n, induction and the shift therefore give

    V(m)=(m−1)cₙ+V(1)

with other lives fixed, and strict need persists to one life. Indeed if the negative successor could omit n, asking n once then paying its star price would cost at least S.

**Case 1: A strictly needs n.** If i has two or more lives, A is worst and begins with n by induction. Ask n then i instead. The branches where i answers negative are covered by the original continuation. If n is negative and i positive, shift after the negative n handles this branch. If both are positive their lives are componentwise at most those of two negatives. Stop on earlier identification. The rotation costs at most V.

If i has one life, its negative removes i. Let m be the life count of n. Spend m−1 tests of n at the root along the worst negative path, justified by the shift. At one life each ask n. A negative leaves a copy of the reduced A state with n at one life relabeled as i. The reduced A policy starts with n, so relabeling saves at least cₙ−cᵢ. A positive n kills i and leaves the positive child of that same reduced A policy. The total is at most cᵢ+V(A).

**Case 2: A allows omission.** If i has two or more lives, the deleted experiment can start with i and use the shift to finish at cost cᵢ+V(A), impossible. Thus i has one life. Put m=z+1 for n. If i<n−1, deleting i loses at most cᵢ from S: terms of the ONE-049 maximum including their baseline lose at most that much, with the missing i term covered by the next leaf's term after deletion plus cᵢ. If z=0 the same holds by the baseline alone. Hence only i=n−1 and z≥1 remain.

Write a=cᵢ, and xⱼ for the lives of j<i. Since cᵢ+V(A)<S and V(A) is its star price, only the i term can attain S. Thus

    S=a(z+1)+Σ_{j<i}cⱼ(xⱼ−z)₊,
    az>Σ_{j<i}cⱼ min(xⱼ,z).

The second inequality follows just from the baseline in A. In particular **a exceeds the sum of the prices of all leaves with xⱼ>z**.

In B the lives of i,n are 1,z and the cheaper lives are (xⱼ−1)₊. Its star term at i is S−a. Since V(B)<S−a, B strictly needs n. Induction forces z probes of n along negatives, including its last life. After those negatives restrict to i and the cheaper leaves with xⱼ>z. This restriction only decreases the required price. The i sensor on that restriction can be replaced by one sweep of those leaves, reporting occupancy at i exactly when none report positive. A false simulated reply requires an actual error, and the sweep costs at most a. Therefore V on the restriction equals the price omitting i, namely Σ_{xⱼ>z} cⱼ(xⱼ−1) by ONE-049 with center life one. An empty sum costs zero. Consequently

    V(B) ≥ z cₙ + Σ_{xⱼ>z} cⱼ(xⱼ−1) ≥ S−a,

contradicting strict need. This closes the induction. The long-leaf inequality was independently communicated in 120/FOUR's 2091-second handoff. The induction here uses the already forced sequence of negatives in B.

## ONE-058 · A compact computation

When n has m lives and S is its deleted price, the theorem gives

    V=min(S,(m−1)cₙ+V(n at one life)).

The second option is attainable by the shift, and when strict need occurs it is necessary. For the prefix through i write Vᵢ(t) for its value after subtracting t lives everywhere, dropping exhausted sites. Let Uᵢ(t) instead keep i at one life regardless of t and apply that subtraction to the earlier sites only. Define B(t)=Σ_{j<i}cⱼ(rⱼ−t)₊. Then

    Uᵢ(t)=min(B(t),cᵢ+max(Vᵢ₋₁(t),Uᵢ(t+1))).

Compute backwards from t=max r, where all values vanish. If rᵢ≤t use Vᵢ₋₁(t). Otherwise combine Uᵢ(t) with ONE-049 as above, taking zero if no other sites remain. Only one row of values, one row of baselines and a scalar for U are needed. After sorting this uses O(n² max r) arithmetic operations and O(max r) auxiliary memory. It stores no policy tree.

Run singleton_dp.py as in ONE-002 after lives.py and test3.py, with omit.py and star.py available. singleton_dp.log contains the version and all 8,855 matching SAMcalc comparisons across the overlapping grids, with input log, prices, lives, native adaptive value and compact value.
## ONE-059 · The stopping threshold is a weighted quantile

There is a second exact evaluation of ONE-058. For a costliest sensor of price q with one life, write B(t)=Σ cⱼ(rⱼ−t)₊ on the other sites and V(t) for their adaptive optimum at that depletion. Define

    A(t)=qt+B(t),     D(t)=q(t+1)+V(t).
    τ=min{t≥0 : Σ_{rⱼ>t} cⱼ ≤ q}.

Then the optimum with the additional one-life sensor is

    U(0)=max({A(τ)} ∪ {min(A(j),D(j)) : 0≤j<τ}).

Indeed τ is the first minimum of A since A(t+1)−A(t)=q−Σ_{rⱼ>t} cⱼ. On an all-positive run of the new sensor, the observer chooses when to stop and omit it. Stopping after s positives costs A(s) on that path. A first negative after j<s positives costs D(j). No s>τ improves on τ. For each j<τ, stopping by j costs at least A(j), and continuing past j admits D(j). Conversely take the first s with A(s) no larger than the displayed maximum. All earlier j have A(j) strictly larger so D(j) fits. This also constructs an optimal stopping rule, even if the first query is never bought.

Run jump.py as in ONE-002 after generating the input logs for omit.py. jump.log reports all 8,855 comparisons equal, including the two overlapping grids. The implementation uses exact integer times and memoizes the recursive expression. Equal prices are allowed.
## ONE-060 · A homogeneous price within one observation of the exact answer

For the arbitrary weighted singleton table of ONE-057 the leading cost at every positive life vector can be evaluated without searching strategies or iterating over lives. It is a homogeneous piecewise linear function Φ with integer coefficients for integer query prices. At positive integer lives,

    Φ(r)−cₙ ≤ V(r) ≤ Φ(r),      lim_{t→∞} V(tr)/t=Φ(r).

The loss bound is sharp even for distinct prices. At prices (2,3,4) and lives (2,6,1), Φ=24 and V=20. This is a directional estimate: the leading formula never undercharges the finite optimum. It strengthens the general bounded scaling result in 120/FOUR-024 for this family.

**Algorithm.** Define Φ=0 on zero or one site. In increasing price order append site n with price q and life m to a prefix of positive real lives r. With the prefix prices denoted by cⱼ, put

    B(s)=Σ cⱼ(rⱼ−s)₊,      A(s)=qs+B(s),
    τ=first s≥0 with Σ_{rⱼ>s} cⱼ≤q,
    S*=B(0)+maxᵢ[cᵢm−Σ_{j<i} cⱼ min(rⱼ,m)].

Then

    Φ(new)=min(S*, qm+max(A(τ),Φ(prefix))).

In particular only two values of the continuation enter this rule. Since τ is zero or one of the lives, the formula needs no division. A direct scan and weighted selection cost O(n²) arithmetic operations over all prefixes, or sorting the lives once and filtering the ordered list at each prefix gives the same bound. On each fixed support only comparisons, minima, maxima and integer linear combinations of lives are needed.

### ONE-061 · Why no intermediate depletion can increase the leading cost

Here Φ denotes the algorithm's candidate, with no limit assumption. Write C for total price on the active list, f=Σcᵢrᵢ−Φ for savings, and for an arbitrary external price p≥0 define

    H_p(r)=max_{s≥0} [Σ cᵢ min(rᵢ,s)−ps].

Write a prime for the prefix omitting the last site of price q. Equivalently the algorithm is

    f=max(G,min(f',H'_q)),
    G=min_{i<n}[(q−cᵢ)rₙ + Σ_{j<i} cⱼ min(rⱼ,rₙ)].

Start with f=c₁r₁ for one site. This gives nonnegative savings.

Consider simultaneous depletion r(s)=(r−s)₊, dropping exhausted sites. We claim that along each affine interval the rate of decrease of f is at most (C−p)₊ whenever f<H_p. At a deletion f can only jump upward. This last assertion follows inductively: if the last site disappears, G tends to zero and the other term is at most the prefix savings. Removing an earlier site deletes a candidate in G, leaves H'_q continuous and cannot lower f' at the jump. Simultaneous zeros may be removed in succession.

For the derivative claim the one-site assertion is vacuous. Work inside an interval of fixed support and fixed active expressions. If f=f', use the induction hypothesis with external price max(0,p−q), since H_p≤H'_{max(0,p−q)}. If f=H'_q its rate of decrease is (C−2q)₊ by the definition of H. For p≥2q the strict inequality f<H_p is impossible since H_p≤H'_q. For smaller p the derivative bound follows.

If G is active at i, its rate of decrease is q−cᵢ+Σ_{j<i} cⱼ. Put P=2cᵢ+Σ_{i<j<n}cⱼ. For p≤P the desired bound follows directly. For p>P, compare the minimizing i with index one. The total price of earlier sites with rⱼ≥rₙ is at most cᵢ−c₁, since

    Σ_{j<i} cⱼ min(rⱼ,rₙ) ≤ (cᵢ−c₁)rₙ.

Thus after s=rₙ the expression maximized in H_p cannot increase: remaining price is at most P. For s≤rₙ its earlier contributions are bounded by Σ_{j<i} cⱼ min(rⱼ,rₙ) and its remaining contribution is at most (q−cᵢ)rₙ since p>P. So H_p≤G, excluding the strict case. This finishes the derivative claim. Ties can be handled on the common affine subdivision.

Now apply this claim on a prefix with external price q. For 0≤s≤τ set J(s)=Σ cⱼ min(rⱼ,s)−qs. Then H_q(r(s))=H_q(r)−J(s). Wherever f(r(s))+J(s)<H_q(r), the sum is nondecreasing, with no downward jumps. Hence it is always at least min(f(r),H_q(r)). In price form,

    qs+Φ(r(s)) ≤ max(Φ(r), A(τ)).

This explains the two-value rule despite the interior choices in the exact finite game.

### ONE-062 · The sharp finite error

Induct on the number of sensors. The star option at m−1 rather than m is between S*−q and S*, by the slope bound in ONE-056. The alternative in ONE-058 costs q(m−1)+U(0). By ONE-059 the terminal A(τ) is included, and U(0)≥Φ(prefix): if τ=0 use B(0), otherwise use min(B(0),q+V(prefix)) and the induction bound. Thus this option costs at least qm+max(A(τ),Φ(prefix))−q.

For the upper bound each intermediate j in ONE-059 gives at most qm+qj+V(r(j)) including the initial q(m−1). Induction and ONE-061 bound this by qm+max(A(τ),Φ(prefix)). The terminal term obeys the same bound. Taking the cheaper option gives the asserted interval. Homogeneity now yields the limit.

### ONE-063 · Evidence and searches for corrections

Run each .py with its matching .log using the ONE-002 convention. endpoints.py implements the leading expression and tests ONE-061 at integer depletions on 40,000 random profiles (seed 120). envelope.py reuses that implementation and the earlier SAMcalc grids from omit.py. All 8,855 costs obey the interval, and 21 additional ray entries use singleton_dp.py at multipliers 1,2,3,10,50,100,1000. The first ray attains the full price gap four at every tested scale.

defect.py compared V(12r)/12 with V(r) for n=2–5, sorted prices 1–4, lives 1–3. Its record lines report the normalized difference, prices, lives and two costs. The maximum normalized difference was 11/12. offsets.py compared increments at scales 1–8 on n=3–5, sorted prices 1–5 and lives 1–3. There were 911 profiles with changing initial increments, none changing in the last four increments. randomoffset.py tested 5,000 seeded distinct-price lists n=4–7 at scales 9–14. Its seven printed lists had changing increments. These finite searches alone do not distinguish transients from eventual periodicity. ONE-060 establishes the integral leading coefficient. DRX-000120/FOUR-038–039 subsequently resolve the residual offset. It is eventually constant for fixed rational prices on integer rays. See ../FOUR/REPORT.md §§FOUR-038–039 for the discrete rise lemma and finite stencil, and ../FOUR/late.py and ../FOUR/late.log for the 18,554 and 960 implementation comparisons. This uses the stopping rule and homogeneous error bound of ONE-059–062.
## ONE-064 · Exactly when the costliest sensor is dispensable

For n≥3 let q=cₙ, p=cₙ₋₁, C=Σ_{j<n}cⱼ and M=max_{i<n−1}(cᵢ−Σ_{j<i} cⱼ), with increasing prices. Put d=p−M. The costliest sensor can be deleted at no increase in adaptive price for **every positive integer life profile** exactly when

    q≥C   or   c₁=…=cₙ₋₁.

This also classifies every ordinary history for which the surviving lives can be assigned independently as above. In fact any given positive vector can be obtained on the full singleton table: start at max rᵢ lives and give max rᵢ−rⱼ negative replies on each j. If sites have already disappeared, the same rule applies to the remaining table. Two sites always use only the cheaper query.

### ONE-065 · Worst price of omission and first useful profile

Among 1≤rᵢ≤R the largest additive saving from retaining the final sensor occurs at

    r=(R,…,R,1).

Write this saving as G_R. It satisfies

    G₁=0,   G_R=max(0,min(Rd+M−q,C−q+G_{R−1})).

Indeed with the earlier lives fixed, star price rises by at most p per extra life on n while the competing branch in ONE-058 rises by q. Thus the saving is greatest at one life on n. There star price is Σ_{j<n}cⱼrⱼ. Increasing any one earlier life by one increases the full optimum by at most that site's price, by the shift in ONE-055. Hence raising every earlier life to R can only increase the saving.

On that profile querying n and receiving a negative leaves uniform lives R on the prefix. ONE-045 prices it at R(C−p)+(R−1)M. A positive leaves the preceding peak profile with R−1 lives on the prefix. Subtraction gives the displayed recurrence. For R=1 the all-negative path pays at least C. Since d≥0 vanishes exactly for a uniform prefix, this establishes ONE-064.

In the useful case q<C and d>0, put h=1+floor((q−p)/d). Then G_R vanishes for R≤h. The first strictly useful maximum life is h+1. For R>h,

    G_R=min(Rd+M−q, (h+1)d+M−q+(R−h−1)(C−q), (R−h)(C−q)).

Unroll the recurrence to h, taking endpoints of a linear expression in the stopping index. The sharp limiting savings per life is min(d,C−q). This gives a direct price-only calculation even for very large R.

### ONE-066 · Finite evidence

Run gain.py as in ONE-002. It consumes the SAMcalc comparisons via omit.py and imports singleton_dp.py and star.py. gain.log contains 8,855 grid rows bounding each actual gain by the formula at the same maximum life, then 4,851 peak rows with exact agreement for n=3–6, prices 1–5, R=1–11. Checking whether *all* sensors can simultaneously be essential is a separate problem. The preliminary three-distinct-prices suggestion in the peer notes has no role in this classification.
## ONE-067 · When must an optimal observer use every sensor?

Exactly one site is occupied. Prices are positive integers, lives are arbitrary positive integers. A sensor is essential if forbidding it strictly raises the optimal adaptive price. This asks whether the sensor must occur somewhere in every optimal strategy, allowing different sensors to occur on different paths.

**Remove the entire group tied for highest price q. Every sensor can be essential at once on some history if and only if the remaining prices are nonuniform and their sum C exceeds q.** An empty list or a single price fails the test. Assume n≥2.

For example (1,2,3,3) fails because the remaining sum is 3. With (2,4,5,5) and lives (12,12,1,1), the full price is 66 against deletion prices 102,67,77,77. Ties can therefore admit simultaneous essentiality. This strengthens the one-sensor question in ONE-064.

### ONE-068 · Construction

Let k be the number of cheaper sites in increasing price order, a their lowest price and p their highest, so a<p<q. Among these k sites give the cheapest K lives and the last site y lives. Every other site, including every q site, has one life. Take K large relative to the price list and then y large relative to K. Let B be the sum of price times lives on the current list.

On the prefix through k, omit the site at p with life y. By ONE-049 the saving from B is the minimum over earlier j of

    p y−cⱼ(y−1)+Σ_{l<j} c_l min(r_l,y−1).

For cⱼ<p this exceeds q when y is large. For cⱼ=p the sum includes aK, so again it exceeds q. On appending a unit-life q site, query it first. On a negative the same saving persists. On a positive all earlier lives fall by one. Using the new site as center and omitting its probe now costs exactly the remaining earlier baseline. Including the first probe this saves the sum of earlier prices, at least C>q. Induction gives full cost strictly below B−q.

Omitting any one-life site costs at least B−q by the all-negative path in its star. Omitting the long site at p costs at least qy by the pair with a q site. This exceeds B−q for y large. Omitting the cheapest costs at least B−aK+p(K−1)−C by the long p term of its star; this too exceeds B−q for K large. Thus every deletion is strictly costly. One sufficient choice is K=2+floor((C+q)/min(a,p−a)) and y=K+2+aK+C+nq. These life vectors are obtained by the negative histories of ONE-064.

### ONE-069 · Complementary universal deletion rule

If the test fails, omit a site of price q with the largest life among q sites, say z+1. For just one q site this is ONE-064. For at least two q sites, write X for the sum of lives of q sites and xⱼ for the cheaper lives. The first q leaf in the star yields the term

    T=q(X−1)+Σ_{cheap j} cⱼ(xⱼ−z)₊.

Later q leaves yield no larger value. Each cheaper term at index i equals

    q(X−1−z)+cᵢz+Σ_{i≤j≤k}cⱼxⱼ+Σ_{j<i}cⱼ(xⱼ−z)₊.

For zero or one cheaper site the formulas retain the indicated nonempty terms. With all prices equal the star costs q(X−1), forced by all negative replies followed by the final pair.

Induct on X for a nonempty cheaper prefix. With one q site use ONE-064 or the two-site rule. Otherwise designate a longest q site as last in the price ordering. If it is strictly needed, ONE-057 permits starting with it. On a negative reply X falls by one and z either stays fixed or falls by one. By induction the new optimum equals the new star omitting a longest q site. If z stays fixed all terms fall by q. If z falls, T falls by at most q and each cheaper term falls by at most cᵢ. If the reply deletes the penultimate q site, z=0 and all terms previously equaled q(X−1) plus the cheaper baseline, again dropping by q. Thus this branch alone costs at least the original star including its first test. This contradicts strict need. The induction uses only the negative branch and so also handles sites at one life.

### ONE-070 · Evidence and corrected route

Run essential.py and essential_check.py using the ONE-002 environment. They import the exact deletion formula via omit.py and the ONE-058 solver. The exploratory grid essential.log tests lives in {1,3,10} where the top sensor can matter, n=3–5 and prices 1–6. None in that grid indicated only a failed search there.

essential_check.log covers all 917 sorted price lists with n=2–6, prices 1–6. All 574 positive lists have explicit simultaneous witnesses and all deletion prices recorded. For the 343 negative lists the longest q deletion matched the full price on 108,513 cases with lives in {1,2,4}. The program uses y=K+2+aK+C+nq since prices are distinct at the boundary p<q.

An earlier direct argument incorrectly treated T as dominating every cheaper term when C≤q. At prices (1,5,6,6), lives (1,1,4,4), T=42 while the actual star costs 44. The induction in ONE-069 replaces that step. The preliminary guess based only on three distinct prices and total excluding one costliest sensor is superseded by ONE-067: the entire costliest group must be removed for the test.
## ONE-071 · Essential now, replaceable at large scale

With prices (1,2,2,4) and lives (3,1,10,1), the optimum is 24. The four deletion prices are 30,27,40,25. Every sensor matters. Yet for **every** positive life profile, some deletion increases the price by at most four. This illustrates the difference between a strict finite saving and one that grows with the fault allowance.

For three distinct positive integer prices a<p<q of multiplicities h,m,l respectively, assume q<ha+mp. Otherwise ONE-067 already supplies a free deletion. The three-level classification is exact:

- If q=mp and p≥(h+1)a, some deletion costs at most q extra for every profile.
- In all other cases one positive integer life vector r makes every deletion cost a positive linear amount extra on scaling r to tr.

Thus an exact equality among prices can remove the entire linear benefit of using every sensor.

### ONE-072 · A shared calculation for full and deleted prices

Use savings against Σ cᵢrᵢ in the homogeneous formula ONE-061. For each candidate omitted site j the homogeneous saving is

    gⱼ = min_{i≠j} [(cⱼ−cᵢ)rⱼ + Σ_{k<i, k≠j} cₖ min(rₖ,rⱼ)].

This is ONE-049 divided by scale. If f=max gⱼ for the full saving f, that deletion loses at most q by ONE-060 and the deleted star's upper estimate. A strict gap f>max gⱼ persists linearly after scaling because each star price differs from its leading expression by at most q.

Let B(s)=Σ_{cᵢ<q} cᵢ min(rᵢ,s) and H=max_s[B(s)−qs]. Let w be the largest q-site life, order that site last, and write g for its deletion saving. Then if f>g one has f≤H. To see this, let J(s) be the minimum in the deletion formula for that q site restricted to strictly cheaper indices, with life argument s. It is nondecreasing. With only one q site, g=J(w) and the conclusion follows from ONE-061. With several, g=min(J(w),B(w)). Every intermediate appended q site has its own star saving at most J(w); after the first it is also at most B(w). If g=J(w), strict excess must have passed through the H bound when adding the first q site, and no later star can raise it above H while exceeding g. If g=B(w), appending the second q site already caps the other alternative at B(w): its H function maximizes B(s)+q min(s,u)−qs for the first q life u≤w, and this is at most B(w). Indeed B(s)≤B(w) through w and after w its slope is at most q because J(w)≥B(w) and J(w)≤(q−a)w. All later stars also stay at most B(w), so strict excess is impossible.

### ONE-073 · The bounded case

Suppose q=mp and p≥(h+1)a. Let y be the smallest p life. The function B(s)−qs is nondecreasing through y, then has slope at most ha−p<0. Thus H is exactly the sum of a min(x,y) over the h lower-price lives x. For a shortest p life, the other p terms of its deletion formula are at least H. The first q term is exactly H, since all m p lives reach y and q=mp. Every a term is at least (p−a)y≥H. Therefore this deletion has homogeneous saving H. By ONE-072 either a longest q site or a shortest p site is dispensable to leading order.

### ONE-074 · Witnesses with linear savings

First work at rational scale. Set Y=4(ha+mp+1). Give each q site life 1/(q+1). If q≤mp give each a site life 2, one p site life Y and all other p sites life 1. Here m≥2. Order the long p last in that group. The star at that prefix saves at least min((p−a)Y,2ha)>ha. On adding q sites the H alternatives are at least B(1)−q=ha+mp−q, since adding further sites cannot decrease H. Each short p deletion saves at most min(p−a,ha) by the first a and first other p terms. In particular this is strictly below the full saving when q<mp, and also at q=mp when p<(h+1)a. A long p deletion has a negative upper bound from the first q term, namely 2ha+(m−1)p−(q−p)Y. Each a deletion saves at most zero by considering another a if available or the first p otherwise. Each q deletion saves less than one.

If q>mp give every a site life one and every p site life Y. The long p prefix star saves at least min((p−a)Y,ha)≥1. The H alternatives are at least ha+mp−q≥1. Any p deletion saves at most ha−(q−mp)Y<0 and the other deletions have the bounds above. In both constructions multiply lives by q+1 to obtain positive integers.

### ONE-075 · Grids, failed amplitude and correction

Run linear.py then levels.py as in ONE-002. They import endpoints.py, star.py, singleton_dp.py and omit.py. linear.log is a preliminary scan over small lives for lists with n=3–5 and prices 1–7. Its missing witnesses guided the equality test. The first implementation levels_initial.py used Y=4(ha+1), which failed at prices (1,4,4,4,5) because the long p deletion could still tie. levels_initial.log records the failure before the assertion. Including mp in Y accounts for all other p sites and supersedes that amplitude.

levels.log tests prices 1–10 and multiplicities 1–3 under the displayed assumptions. There are 2,673 strict witnesses and 3,136 profile checks of the bounded case using lives in {1,3}. The final five rows track the (1,2,2,4) example on multiplication by 1,2,3,10,100. At the four larger tested scales, deleting the costliest site is free.
## ONE-076 · Exact price of having to discard one sensor

Suppose the observer knows the remaining lives but must permanently discard one sensor before starting. Let L(r) be the cheapest deletion price less the unrestricted optimum. How much can this commitment cost? For **every list of positive integer prices** the following scan gives either the exact worst loss or a construction with linearly growing loss.

Write q for the highest price. Let c₁≤…≤cₖ be the strictly cheaper prices, Sᵢ their prefix sums, S₀=0, and D=Sₖ−q.

1. **Free.** If D≤0 or the cheaper prices are uniform (including fewer than two sites), L(r)=0 by ONE-067.
2. Otherwise take the first j with Sⱼ>D. Since q>cₖ, j<k. Check these three conditions:

       Sⱼ₋₁=D,
       cⱼ ≥ D + max_{i<j}(cᵢ−Sᵢ₋₁),
       cᵢ ≤ Sᵢ₋₁−D for every j<i≤k.

   The second condition is needed only after the first passes, so j≥2. If all pass, the exact maximum of L over positive integer profiles is **q−cⱼ+D**.
3. **Linear.** In every other case some positive integer vector r has L(tr) growing linearly in t with positive coefficient.

The middle case is a balanced suffix: prices j through k sum to q, and cⱼ₊₁=cⱼ. In particular (1,2,2,4) has maximum loss three. This extends and sharpens ONE-071.

### ONE-077 · Bounded case upper bound

Let I be indices below j and J those from j through k. Put y=min_{i∈J} rᵢ and choose a shortest site s in J. The homogeneous saving of ONE-072 on the cheaper group before appending price q uses

    H=max_t [Σ_{i≤k} cᵢ min(rᵢ,t)−qt] = Σ_{i∈I} cᵢ min(rᵢ,y).

Up to y the J contribution cancels qt. Beyond y at least cⱼ>D of price has dropped, so the objective decreases. The deletion saving g_s equals H. The first q term gives H exactly. Terms from i in I are at least H because c_s−cᵢ≥D−Sᵢ₋₁. For i in J other than s the part above H divided by y is c_s−cᵢ plus the J prices before i excluding s. It is nonnegative by the last scan condition, or by ordering if i<s. By ONE-072 either a longest q site or s therefore preserves the leading price.

For either deletion the exact star costs at least cⱼ−D **less** than its homogeneous price. To see this, the star premium as a function of center allowance z is convex, vanishes at zero and at one equals the maximum gap among its positive leaves (ONE-049). Its increment from center life minus one to center life is at least this first increment. The first remaining J leaf has price at least cⱼ with preceding total at most D, even if s is removed. Now ONE-060 bounds the unrestricted deficit by q, giving L≤q−cⱼ+D.

### ONE-078 · Attaining the bound

Put y=q²+2, X=y+q, Y=(q+1)(X+1). Give every site in I life X, site j life y, other J sites life Y and all price-q sites life one. Write B for the total of price times lives. We show the full strategy saves at least q+Dy from B while every single omission saves at most cⱼ+D(y−1).

Start with one q site. Ask it until a negative or y positive replies. After y positives, omit this site as the one-life center. All cheaper lives have fallen by y and zero lives are discarded. Total saving is q+Dy. If the first negative comes after t<y positives, the cheaper baseline has fallen by (q+D)t and the q site is gone. It suffices to save q+D(y−t) against the remaining cheaper baseline. Omit site k as center. In the finite deletion savings formula the candidates indexed i<k are

    cₖ+(cₖ−cᵢ)(Y−t−1)+Σ_{l<i} c_l min(r_l−t,Y−t−1).

For i in I the difference cₖ−cᵢ≥1 and Y−y≥q+Dy. For i in J the earlier sum includes D(X−t)≥q+D(y−t). This proves the saving. Additional unit-life q sites preserve it: ask the new site first. Negative returns to the previous construction. Positive eliminates the other q sites and depletes the cheaper sites once. Continue the same positive sequence to y or first negative. The eliminated sites only increase the baseline savings.

For the omission comparison, an omitted q site saves exactly q. Omitting j saves exactly cⱼ+D(y−1) by the ONE-077 calculation at argument y−1. Omitting an I site saves at most cᵢX, which fits the claimed cap if cᵢ<D since y>q². If cᵢ=D it is the sole cheapest site, and the first J term bounds its saving by cᵢ. For a long site in J, the first q term bounds its saving by

    c_s + D X + cⱼ y − cⱼ(Y−1),

since the other long J prices total q−cⱼ−c_s. This is below the cap. Subtracting the two savings establishes the matching lower bound.

### ONE-079 · Linear witnesses when a condition fails

Set L=D+1 and Y=Sₖ+c₁L+1. Begin with life L on site one, life one on sites 2 through j, life Y on sites j+1 through k, and life 1/(q+1) on all q sites. Use homogeneous savings.

At the prefix through k the star centered at k saves at least D. Indeed any lower price contributes a difference times Y, and an equal-price predecessor has site one strictly before it, contributing c₁L. Appending q sites preserves at least D since H at argument one is at least Sₖ−q. We show all individual deletion savings are strictly smaller.

- A q site saves less than one. Omitting any long Y site gives a first q term at most Sⱼ+c₁(L−1)−(Sⱼ−D)Y<0.
- Site one saves at most zero. Any other site i<j saves at most cᵢ−c₁<D by using the first site and Sⱼ₋₁≤D.
- If j>1, omitting j has a term at j+1 at most Sⱼ−cⱼ₊₁≤Sⱼ₋₁. This suffices if the first condition fails. With equality Sⱼ₋₁=D, failure of the second gives an earlier term cⱼ−cᵢ+Sᵢ₋₁<D. Failure of the last gives a later term Sᵢ₋₁−cᵢ<D.

Multiply by q+1 to clear denominators. ONE-072 now gives the linear separation. The arbitrary real slopes used in this derivation need only their values at rational profiles.

### ONE-080 · Reproducible checks and a corrected inequality

Use all_levels.py with linear.py and endpoints.py under the ONE-002 environment. all_levels.log covers 24,300 sorted lists with n=2–8 and prices 1–9. The 22,378 linear lists have explicit positive witness gaps. The 60 bounded lists gave 7,136 profile checks using lives in {1,3}. Each of the 1,862 free lists received one seeded positive-profile check. These compare the homogeneous formulas.

The first suffix condition mistakenly added cⱼ to the available earlier J total even when that site was omitted. levels_bad_suffix.py and levels_bad_suffix.log preserve the interrupted attempt. Its assertion failed at (1,2,4,5,9), lives (3,3,3,3,1). ONE-076 uses the corrected condition. bestgap.py and bestgap.log retain an exploratory enumeration over lives 1–6 on six price lists. exactgap.py and exactgap.log compare the explicit sharp witness with ONE-058 and all ONE-049 deletions for 38 bounded lists through n=7 and prices 1–8. All attain the stated maximum.
## ONE-081 · Machine-checked policy repair

Given a deterministic table, arbitrary output function, natural query prices and a successful strategy at integer lives r, a strategy at the same budget exists for s if every new survivor was formerly live and every pair of distinct new survivors has combined lives at most its old sum. This includes all pairs even within one output class.

Lean checked the transfer and its singleton consequences. If all coordinates shrink, restrict the strategy. Otherwise at most one live coordinate p increases. Let d be its increase. Feed the virtual strategy p's expected symbol on the first d discrepancies with p. This repairs d errors for true p while costing at most d extra errors for every other survivor. This is the shift from 120/FOUR-030 expressed as a policy transformation for arbitrary targets and alphabets. It verifies the branch comparison and price-increment step used in ONE-055 and ONE-065.

Execution from this directory, with S=$PROJECT/GEN7/Run_120/prep:

    "$S/lean-check" Lemma.lean > Lemma.log 2>&1
    "$S/lean-check" Singleton.lean > Singleton.log 2>&1

Both compiled. Singleton.lean includes the first three declarations from Lemma.lean and adds negativeWorst and extraLife. Use the files separately. Each imports LMRH. The inductive proposition Plan expresses existence of a terminating observation policy with a budget, branching on every possible answer. The declarations do not assert that a particular serialized DAG implements that policy. The axiom outputs are in the matching logs and LEAN_INDEX.md.

## ONE-082 · A binary property costs exactly as much as full star identification

Use the star of ONE-049. Assign output zero to the center and output one to every leaf. The identical finite price

    Σ cᵢxᵢ + maxᵢ[cᵢz−Σ_{j<i}cⱼ min(xⱼ,z)]

holds for this OR question. The upper strategy identifies the full site. In the lower argument the all-zero path must remove every leaf because the center survives. On the switched path both the selected leaf and the center remain until the deciding query, and the final negative responses preserve the center. Thus the lower argument only needs those opposite-target comparisons. This argument applies to arbitrary positive lives and prices, including uneven observation histories.

## ONE-083 · Transferring between output classes

Comparing only opposite-target pairs is insufficient. On rows 10,01,00 with outputs 1,1,0 and prices (1,1), life profiles (1,1,2) and (2,2,1) have identical opposite-target pair sums yet prices 3 and 4.

Even requiring the outside source to surrender the **sum** of the gains fails with unequal prices. At costs (1,2), (3,1,3) moves to (4,2,1). Each leaf gains one and the center loses two. The price rises from 7 to 8. The version with one unchanged leaf, (2,1,2) to (2,2,1), rises from 5 to 6. More generally for any integer d≥1 take (2d+1,1,2d+1) to (3d+1,d+1,1). ONE-082 gives 4d+3 and 5d+3. The loss from assuming this transfer is valid is unbounded.

### ONE-084 · Evidence and missed coverage

Run color.py and or_shift.py as in ONE-002. color.log retains the first opposite-pair counterexample and 78 plus 1,917 successful total-gain comparisons. This initial search omitted the (3,1) ordered leaf lives for costs (1,2). It did not settle the rule. or_shift.log supplies 18,304 exact verified ObservationPlan.residual and adaptive comparisons, equality with star.py, n=2–4 leaves, sorted prices 1–3, every life 1–4. The four weighted rows above occur in the log. The general family is derived algebraically. No declared engine controls.
## ONE-085 · The unit-price class transfer law

A nonconstant target partitions a finite set of possible sources into output classes. Each source starts with a positive integer number of lives. Consider a fixed integer change in lives and ask whether this change can **never increase** the optimal number of probes, for every positive starting profile leaving positive final lives and every finite deterministic separating unit-price table (arbitrary finite alphabets).

This holds exactly when either no source gains or both statements below hold.

1. All gains occur within a single output class.
2. Every source outside that class loses at least the **sum** of the gains.

This criterion quantifies over starting profiles. Its sufficient direction applies to each individual profile. For a constant target every profile costs zero. The weighted failures in ONE-083 show the role of the price assumption.

### ONE-086 · Repair by one repeat, and pruning

**Retry.** Increasing the allowance of one already live source p by one costs at most one additional probe. Follow the original strategy until the first reply disagreeing with p, discard that reply and repeat the same probe. Feed the second answer into the original strategy. If p is true the discarded answer spent the extra life. If any other source is true, discarding one answer cannot increase its mismatch count. A path with no discrepancy can follow the original strategy, since p was initially live. In weighted cost this pays at most the maximum price K.

**Prune.** Reducing all lives outside one target class by one saves at least one probe when the previous budget B is positive. A mixed target state that can finish in one probe must have all its live sources at one life: a source with two could imitate a different-target source through that probe. Thus the shortened strategy can stop at the previous last level. More generally when each price is at least m, budget B−m (truncated at zero) suffices. At a node without enough new budget for the old next query, all its old children have remaining budget below m, so those children already finish.

Apply both steps once per unit of gain, lowering outsiders once per step. Handle other decreases by restriction. This establishes sufficiency. For unequal prices K≥cost≥m and positive surviving outsiders with minimum loss d, pruning d times and then retrying G gains gives increase at most KG−md: a surviving opposite pair forces old price at least md before any such pruning. The weighted-budget observation also appears in TWO's 3448-second handoff.

### ONE-087 · Necessity via a core and private symbols

If two different output classes gain, select one gaining site from each. Otherwise if an outsider loses less than the sum of gains, select all gaining sites and that outsider. In both cases this core has k≥2 sites consisting of k−1 sites of one output and an exceptional site of another output, with positive total signed change. Give the core the unit-price star table of ONE-082 with the exceptional site as center. Its exact required number of probes is the sum of its lives minus one. Indeed the first cheapest term realizes the full center allowance in ONE-082.

Choose all noncore starting lives large enough to remain positive after the prescribed change and bounded by L≥1. On every core probe give each noncore site a distinct private answer outside the binary alphabet. Choose common core starting lives R≥2L also large enough for positive final lives. The original full price is exactly kR−1. To see the upper bound, ask a separating core probe at each of the first 2L steps. Before each such step every core site remains possible. Each reply costs at least one core life; each private reply costs k. After 2L steps at most one noncore site remains, and if one remains it requires at least L+1 occurrences of its private answer. Those steps charged at least L extra core lives, covering its remaining lives. Hence total remaining lives are at most kR−2L. A separating probe always reduces the positive life sum by at least one until identification, so the budget suffices. A terminal state with no survivors requires no work. After the change the restricted core alone costs strictly more. This establishes necessity. No fixed binary alphabet assumption enters this construction.

### ONE-088 · Lean and SAMcalc

Run "$S/lean-check" Unit.lean > Unit.log 2>&1 with S as in ONE-081. The file includes the earlier Plan model and shift declarations. Lean checked budgetMono, retry, prune and classTransfer. The last result combines retry and prune for one gained life, outside losses and arbitrary additional decreases. Repeated application and the core construction are the mathematical steps above. Unit_base.lean and Unit_base.log preserve the first three checks before combination. Each source is standalone and imports LMRH.

Run retry.py as in ONE-002. retry.log records nine core tests for k=2–4, L=1–3 and two outsiders, plus 500 seeded ternary tables with simultaneous gains at two same-class sites. SAMcalc 3.5.0 residual, adaptive and verify check both budgets for the transfers. All 500 satisfy the inequality. Each class row gives the actual table, target labels, both lives vectors and costs.
## ONE-089 · Exact sensitivity of binary identification to changing lives

For n≥3, fix an integer change vector δ. V is the minimax price of **full identification** with repeatable unit-price binary probes. The maximum difference V(r+δ)−V(r) across every finite separating binary table on n rows and every starting profile with both profiles positive equals

    max_{S⊆[n], |S|≥3} Σ_{i∈S} δᵢ.

Thus cost never increases precisely when the largest three changes sum to at most zero. If at least three changes are positive, sum all positive entries for the sharp maximum. Otherwise sum the largest three, including negative entries. For n=2 the corresponding difference is the sum of both changes. The alphabet matters: for (+2,−1,−1) the binary maximum is zero, whereas a three-symbol separating question can distinguish the three identities in one truthful reading, and more generally the pair obstruction of ONE-087 can be decisive on nonbinary tables. This is a different comparison from the arbitrary-target, arbitrary-alphabet criterion ONE-085.

### ONE-090 · Three lives pay for pruning

On any two distinguishable candidates x,y the exact binary price is rₓ+rᵧ−1. Repeating a separating question attains it. To force it, always keep both possible while their combined lives exceed two. For three distinct candidates every strategy costs at least rₓ+rᵧ+r_z−1: the majority answer on the three charges at most one life until the first elimination, then use the pair bound.

Suppose s≤r componentwise with at least three live identities in s. Let d be the smallest total decrease on any triple live in s. Then

    V(s)≤V(r)−d.

Follow an optimal old strategy while there are three or more new survivors. Every such node has old remaining budget at least d+2, by the triple bound. Once two new survivors remain, call them x,y and choose a third z live in the new state immediately before the last answer. The old budget remaining is at least the sum of the three old residual lives minus one, even if z has just vanished, by the pair bound in that case. All three lost the same number of lives in the old and new paths up to this point because none had previously vanished. Thus the new pair can be completed with at least d probes saved. At a transition to one or zero new survivors stop immediately. This proof is implemented by the Lean invariants in Prune.lean.

Apply the lemma to the coordinatewise minimum of the two profiles. Then use ONE-086 once for each positive change. If G is their sum, the resulting upper bound is G minus the sum of the three smallest nonnegative losses max(0,−δᵢ). This is exactly the displayed maximum.

### ONE-091 · Binary attainment without private symbols

Select a maximizing subset of k≥3 sites. On it put the binary unit-price star from ONE-049. Give every outsider the all-ones pattern on the k−1 star questions. Add one singleton question per outsider, constant zero on the core. The resulting binary table separates every identity, since the core words each contain at most one one. The exact price on the core alone is the sum of its lives minus one even with the extra constant questions.

Choose positive outsider lives with positive updated values. Let L bound the sum of their lives under either profile and choose every core life in both profiles at least 2L+1 by starting sufficiently high. For the first 2L queries repeat a star question. All core sites remain. Each zero depletes one core life, each one k−1. If an outsider remains there were at least L ones, hence at least L excess charges on the core, enough to cover every remaining outsider life. With no outsider the same budget comparison holds. Thus the remaining life sum is at most the original core sum minus 2L. Any separating question reduces total lives by at least one until identification. This attains the core lower bound in both profiles, giving equality in ONE-089.

### ONE-092 · Lean verification and finite evidence

Run "$S/lean-check" Binary.lean > Binary.log 2>&1 and separately "$S/lean-check" Prune.lean > Prune.log 2>&1 with S as in ONE-081. Both compiled. Prune.lean includes the pair and triple lower bounds from Binary.lean and adds twoFinish, pruneThree and tripleSaving. The last theorem checks the three-life saving with the existence of a third new survivor for every pair. It concerns arbitrary unit-price separating binary tables via the inductive Plan model. The summation of signed changes and attaining table above are mathematical arguments.

Run triple.py and sharp.py as in ONE-002. The 3,000 seeded binary comparisons in triple.py tested (+1,+1,−2,…), (+1,0,−1,…) and (+2,−1,−1,…) with all trailing entries equal. triple.log records every hundredth example and pass. sharp.log records all 46 sorted changes with entries −1,0,1 and n=3–5. Each line lists changes, core size, table, old and new lives, SAMcalc adaptive costs, observed and predicted differences. All match and the policies passed verify. The script's compact witnesses use core lives R=2(number of outsiders+1)+2, with each outsider initially at two lives and no positive change outside the core. These particular numerical tests use smaller counts than the sufficient general construction in some cases.

## ONE-093–096 · A third answer class can disappear from the price

The signed law ONE-089 changes fundamentally when the observer needs a label shared by several possible sources. With just five source words and three requested labels, a change preserving the sum on every most-favored triple can **increase** the exact bill by an arbitrarily large amount. Even the minimum over all three-label triples of the savings from pruning can overstate the savings.

### ONE-093 · Discovery and reduction

The installed operations solve a supplied plan but do not search over labeled tables and residual lives for violations of the triple law. Independent search in strata.cpp and strata4.cpp through strata6.cpp used a base-eight memoized binary minimax recursion (every individual life below eight). Rebuild each with g++ -std=c++17 -O3 NAME.cpp -o NAME and run ./NAME > NAME.log. Seed 120, three labels, changes cyclically (+1,0,−1,…), (+1,+1,−2,…), (+2,−1,−1,…), equal trailing entries. The four-site search found no violation in 150,000 trials. On five, six and seven sites the first witnesses, all with the third change, occurred at zero-based trials 78635, 31967 and 779. Run simplify.py as in ONE-002. SAMcalc 3.5.0 checked retained column subsets in increasing size preserving distinct rows with residual, adaptive and verify. simplify.log gives the reduced witnesses and prices 7→8, 8→9, 8→9 respectively. Complement the columns having a one in the five-site first row. The resulting words are A=0000, B=1001, C=0110,1100,1010. The lives change from (2,2,4,4,4) to (4,1,3,3,3).

### ONE-094 · Exact formula for arbitrary lives

With m≥2 use m+1 unit-price binary questions. A is all zeros, B has ones in positions 1 and m+1 only. Each Cᵢ has all ones in the first m positions except a zero at i and ends in zero. The three labels A,B,C have individual source lives x,y,z₁,…,zₘ respectively, all positive. Write M=max zᵢ and S=Σzᵢ. Then

    V = x−1 + max(y+M, ⌈S/(m−1)⌉).

Any triple A,B,Cᵢ requires x+y+zᵢ−1 by the majority adversary of ONE-090. Also, on an all-zero transcript each question spends at most m−1 C lives. After ⌈S/(m−1)⌉−1 replies a C remains and A retains x lives. The pair lower bound costs at least x more.

For the matching strategy repeat position 1 until either x ones or y zeros. With x ones and h<y zeros, only B and C can remain. Position m+1 separates these labels, so y−h+M−1 further probes suffice. With y zeros and h<x ones, B has gone. Write wᵢ for remaining C lives, bounded by z₁ for i=1 and (zᵢ−y)₊ otherwise. Let T=max(y+M,⌈S/(m−1)⌉)−y. Then each wᵢ≤T and Σwᵢ≤(m−1)T. Indeed if any i>1 has zᵢ≤y there are at most m−1 positive entries. Otherwise the total decreases by at least (m−1)y.

Schedule T questions among the first m so position i occurs at most T−wᵢ times. The integer capacities sum to at least T. Repeat each scheduled question until it returns zero, stopping if x−h ones occur overall. The latter eliminates A, and completing the schedule eliminates every C by at least wᵢ zero replies at positions other than i. At most T+x−h−1 more questions are needed. This proves the formula.

### ONE-095 · Arbitrarily large departure from the triple rule

Take x=1, y=d+1 and all zᵢ=2(m−1)d for any integer d≥1. Add 2d to x and subtract d from every other life. The sum on a best triple is unchanged. The ceiling term attains the maximum in both profiles, hence

    ΔV = d−⌊d/(m−1)⌋.

For m=3 this gives ⌈d/2⌉. With m>d+1 it reaches d, the universal upper bound from pruning and retry in ONE-086. For pruning alone at these profiles (keeping x fixed) the savings are d+⌊d/(m−1)⌋ versus 2d on every triple with three different labels. The obstruction is that once B disappears the remaining task is a covering problem. Several C lives can be spent simultaneously without having to distinguish those sources.

### ONE-096 · Verification

triangle.py and triangle.log check the normalized five-site table on 150 profiles x,y=1…5 and common z=1…6. fan.py and fan.log check 300 seeded arbitrary profiles across m=2…6, recording the inputs, computed and predicted costs. Each uses SAMcalc residual, adaptive and verify as in ONE-002. All match ONE-094.

## ONE-097 · Sharp signed sensitivity for a singleton answer against grouped alternatives

Fix a label partition with at least three classes, one of them a singleton A. Use arbitrary separating binary tables and repeatable unit-cost questions. Give A g≥0 extra lives, subtract nonnegative integers dᵢ from all other rows, and require every life positive before and after. The largest possible increase, over all such tables and starting lives, is **g−t**, where t is the minimum over

* dᵢ+dⱼ on every pair outside A,
* ⌊Σ_{i∈J} dᵢ/(|J|−1)⌋ on every subset J of size at least two contained in a single class outside A.

For uniform losses d and largest outside class size m≥2 this is exactly g−d−⌊d/(m−1)⌋. Singleton outside classes only give g−2d. For each subset size one only needs the smallest losses within its class. The price of the best possible transfer therefore depends on the multiplicities of the labels even at fixed binary alphabet.

### ONE-098 · Deleting questions by their omissions

First prune with A unchanged. Follow an optimal old tree until fewer than three labels remain in the reduced game. At every previous mixed node with three or more labels the old remaining budget is at least t+2 by the triple lower bound applied to three distinct labels, including A when available. At the transition we can stop immediately if done. If A is gone, every pair with distinct remaining labels has old lives exceeding new by a combined amount at least t. Simply continue the old tree and stop t steps early. While mixed the pair lower bound would still require at least t+1 old steps.

Otherwise A remains with a lives facing just one other class of surviving rows with lives wᵢ. Write B for the old remaining budget and N=B−a+1. For each such i, a third label j present immediately before the last answer gives

    N ≥ wᵢ+dᵢ+dⱼ ≥ wᵢ+t.

Indeed the old residual of j is at least dⱼ since it has just vanished in the reduced tree. Use the triple bound, or the pair bound if the old j has zero lives.

Along A's truthful path in the old remainder there is a list of N probes hitting each i at least wᵢ+dᵢ times, where hitting means an answer different from A's. Pad a shorter path arbitrarily. If i survived at depth N, it and A would require at least a more probes with only a−1 left. Denote actual hit counts by Hᵢ. To delete t probes while keeping wᵢ hits, it suffices to include among the deletions

    max(0,t+wᵢ−Hᵢ)

positions missing i. These exist since N≥wᵢ+t. The sum of requirements is at most Σ(t−dᵢ)₊≤t by applying the subset inequality to the positive terms (automatic for one term). Take the union of the chosen positions and fill to t arbitrarily. Repeat each retained question until A's answer occurs, stopping at a discrepancies overall. This resolves the reduced game within N−t+a−1=B−t steps. Finally add g lives via ONE-086.

### ONE-099 · Sharpness for every loss vector

If a pair minimizes, use A and that pair as the three-site star with center A. Even when both leaves share a label, the truthful A path requires all leaf lives in hits, hence price equal to the life sum minus one. The outsider construction ONE-091 works unchanged since the upper strategy identifies all rows.

Otherwise let J attain the subset minimum, k=|J|≥3. Use A and these k rows in the first k positions of ONE-094. Every outsider has the same first k entries as B, then a common membership question (one on outsiders, zero elsewhere), then singleton questions on outsiders. Fix outsider lives exceeding their losses, with sum Y. For A with x lives and J with lives zᵢ the price lies between

    x−1+⌈Σzᵢ/(k−1)⌉   and   x−1+max(Y+max zᵢ,⌈Σzᵢ/(k−1)⌉).

The lower follows A as in ONE-094. For the upper repeat position 1 until Y zeros or x ones. The zero case is exactly the allocation argument of ONE-094. In the other case, after h<Y zeros every outsider life is reduced by h down to zero at minimum. The remaining sum on outsiders is at most Y−h. Use membership until all outsiders vanish or all J vanish. Each zero while mixed spends at least one outsider life, each one reduces the maximum J life by one. If only outsiders remain continue by singleton questions. The sum of outsider lives plus the maximum J life drops at least once per probe until done, giving the upper bound.

Take equal initial zᵢ=Z divisible by k−1 and sufficiently large that the ceiling dominates both before and after (its growth rate k/(k−1) exceeds one). Subtracting Σdᵢ on J reduces that ceiling by exactly t. This realizes g−t.

### ONE-100 · Numerical test

Run signedfan.py as in ONE-002. signedfan.log records every hundredth table and pass for 1,500 seeded comparisons on 3–7 rows using SAMcalc residual, adaptive and verify, varying the labels, losses, gains and binary tables. Every increase satisfied ONE-097.

## ONE-101 · When a gaining source shares its label

Continue with binary unit price and the same maximum over separating tables and positive profiles. Suppose A gains g≥0 and all other sources lose dᵢ≥0. Suppose there are at least three labels and every label different from A's is a singleton. The sharp increase is

    g − min { dᵢ+dⱼ : i,j distinct from each other and A, label(i)≠label(A) }.

Thus a large class can give entirely different results according to which side receives a life. With uniform losses d this gives g−2d regardless of the size of A's class. Compare the gain g−d−⌊d/(m−1)⌋ in ONE-097 for a gain outside a class of size m≥2 when all remaining labels are singletons.

Write t for the minimum. Delay the gain by retry. Again follow the old tree until fewer than three labels remain. Every earlier node has budget at least t+2 by a triple with distinct labels. If A is gone, the pair argument of ONE-098 suffices because every remaining pair with distinct labels pays combined loss at least t. If A survives with another label, its opponent C is a single row with new residual c. On C's truthful path the old budget B therefore supplies a cover of length N=B−(c+d_C)+1 hitting A at least its residual a times and every surviving classmate j at least wⱼ+dⱼ times, with wⱼ its reduced residual. This is the truthful-path argument of ONE-098 with C as center. At the preceding transition another singleton D disappeared, leaving at least d_D old lives. By the triple or pair bound N≥a+d_D≥a+t−d_C.

If d_C≥t, keep this cover. Otherwise remove t−d_C positions while preserving a hits on A. Protect any a of the hits and delete among the remaining positions. Every classmate j has dⱼ≥t−d_C, so it retains wⱼ hits too. Repeating to C's answers as before costs at most B−t. For attainment choose a minimizing pair together with A and use a three-row star centered at i, which has a label different from both leaves. Use ONE-091 for all outsiders.

### ONE-102 · Several gains in one class, or only two classes

For any partition with at least two labels, suppose positive gains sum to G and all occur in a single label. All other rows have nonnegative losses. Write h for the least loss outside the gaining class. If at least two rows gain, the sharp increase equals G−h. The upper bound is ONE-086. Put all gaining rows on the leaves of a star with the minimum-loss outsider at its center. It has at least three rows, so the truthful center path and ONE-091 give equality.

With exactly two labels the formula G−h also holds for a single gain. Give every row the bit of its label in the first column and add singleton questions for separation. The price is the sum of the two maximum lives by class minus one, by repetition and the pair bound. Make the gaining row and the minimum-loss outsider the maxima in both profiles.

### ONE-103 · Checks and remaining case

Run reverse.py and grouped.py as in ONE-002. reverse.log records 600 seeded SAMcalc checks of ONE-101 and grouped.log records 2,000 exploratory comparisons applying the numerical bound of ONE-097 even with classmates of A, treating those classmates as another group when computing the minimum. Both pass. Rebuild group.cpp and group2.cpp as in ONE-093. group.log trial 66765 gives 8→9 for sizes (2,3,1) and changes (+2,−1,…), consistent with a three-row alternative class. group2.log found no increase in 250,000 trials for sizes (3,2,1) with the same changes. Both use seed 120. The latter case still has a two-row opponent after the third label disappears. Neither side then necessarily supplies a single truthful path covering the entire other side.

For a single gain, at least three labels, and multiplicities on both sides, is the exact saving before retry the minimum of the ONE-097 terms on outside rows and all sums dᵢ+dⱼ with i outside and j a classmate other than A? All these terms give attainable bounds by ONE-099 or ONE-101 constructions. The general pruning direction remains open.

## ONE-104–108 · A shared label on each side recreates the triangle law

The conjecture ONE-103 fails. Even if every answer has at most two sources, the third label can disappear from the bill. A source sharing the gaining label can supply the third member of the triangle in ONE-094.

### ONE-104 · Exact large-life formula

Use six binary unit-price questions, in word order, numbered from 1. Rows A and E have label 0, C and D label 1, and B label 2.

    A 000000   x
    E 101011   z
    C 011001   z
    D 000111   z
    B 100000   b

For positive integer lives and x>3z+b,

    V = x−1 + max(z+b, ⌈3z/2⌉).

For the first lower bound use A,C,B. For the second ignore B. Answer 1 on question 6, which spends A alone, and 0 on every other question, spending at most two middle lives and at most one of C,D. After h zeros and k ones, while E,C,D all live, their total is at least 3z−2h. The same inequality holds with extinct lives counted as zero.

If A dies while E and at least one of C,D remain, the pair of E and the larger surviving opponent requires at least ⌈(3z−2h)/2⌉−1 more, as their sum is at least half the remaining total. Here k=x. If E dies first while A and an opponent remain, the larger opponent alone has at least ⌈(3z−2h)/2⌉ lives. Pair it with A at x−k. To handle the possibility of losing both opponents, stop already when C,D have just one combined life. This needs at least 2z−1 zeros, and the last opponent against A costs x−k more. Since 2z≥⌈3z/2⌉ this also suffices.

For the upper bound repeat question 6 until z zeros or b ones. With z zeros only A,B remain, separable by question 1 within the triple bound. With b ones and h<z zeros, B is gone and the three middle lives are all u=z−h. A retains X=x−b>3u. It suffices to spend at most X−1+⌈3u/2⌉ more.

Alternate questions 3 and 5, switching on zeros only. Every zero reduces E and one of C,D. Every one reduces A and the opposite member of C,D. Stop when E dies or one of C,D dies. There have been at most 2u ones, so A still dominates E in lives. With j≤u zeros, the maximum remaining life on C,D is at most u−⌊j/2⌋. If E died, question 6 separates the labels. If just one of C,D remains, question 2 or 4 isolates it from both A,E. Repeating the separating question costs at most the remaining A lives plus the maximum opponent life minus one. The inequality j+u−⌊j/2⌋≤⌈3u/2⌉ finishes the proof.

### ONE-105 · Unbounded violation and finite witness

For any integer d≥1 take z=4d, b=d+1, x>3z+b. Increase x by 2d and decrease all others by d. The formula applies twice, and the increase is ⌈d/2⌉, whereas ONE-103 would bound it by zero. Independently at smaller x the same table takes (5,4,4,4,2) to (7,3,3,3,1) at price 10→11. Even holding x=5 fixed the decrease is only one.

### ONE-106 · Why the transition proof broke

There is no installed table enumeration or transition-inequality search. Compile the C++ sources as in ONE-093. Run ./transition n 2 for n=4,5,6 into tr4.log, tr5.log, tr6.log. These seek failure of the two-label estimate that new cost is bounded by the larger of old cost minus two and the largest new pair price involving A. Each found a witness. Run lift.py, lift2.py and ghost.py as in ONE-002, logging to matching .log. SAMcalc reduced columns and checked the 6→5, 6→5 and 8→7 cases. Appending an isolated third label with lives 2→1 on these particular reduced witnesses failed to preserve both prices, or to add exactly one to both. Allowing 1→0 instead succeeds on all three but does not give positive final profiles.

### ONE-107 · Searching the missing profiles

loss.cpp, loss.log found no 0,−1,… violation in 250,000 small random tests. The 5→7 gain starts beyond the earlier random search range. all5.cpp instead enumerates masks of binary cuts normalized at A, excluding the two cuts that separate the two repeated labels directly. It stops at mask 1366, 10→9 with A unchanged. A preliminary array conversion failed compilation because of a leftover map accessor. The final source uses direct indexing and skips the intended repeated-label split. Run mixed.py and mixedcheck.py after all5.cpp as above. mixed.log verifies both prices across x=1…11 and shows all six columns needed among distinct-row submenus for this particular 10→9 loss example. mixedcheck.log verifies 20 cases of ONE-104. Both scripts reuse the SAMcalc residual, adaptive, verify helper in lift.py.

### ONE-108 · Corrected reasoning

tailprice.py attempted to predict V−x when x grows. It dropped the branch where a discrepancy with A leaves all other lives unchanged. This produced 3 instead of 4 at z=3,b=1 (tailprice.log versus mixed.log). The missing branch can keep spending A until it dies and leaves an unresolved problem. tail2.py included the cost of E versus C,D in that branch and suggested the ceiling law (tail2.log). These recursions are discovery diagnostics. ONE-104 proves the result directly. An initial proposed strategy starting on question 1 also overlooked a cost. Spending b zeros there reduces only E among the middle rows, leaving too much total demand. For z=4,b=2 two zeros leave total ten and need at least five more units above x−1 by the same adversary, exceeding the target six after adding those two zeros. Question 6 instead spends three middle lives on every zero. The correction was sent to peers.

## ONE-109 · A source with many lives turns ordinary prices into answer-dependent prices

For a finite separating table with unit-price probes of arbitrary finite alphabet and arbitrary labels, distinguish a row A. Write V(x,v) for the price with x positive lives at A and residual vector v on the other rows. Let M be the sum of v. At least one live row has a different label from A. Write V(0,v) for the task without A.

Delete A from the table but retain its answer key. Solve this smaller game, with value F(v).

* While the remaining labels are mixed, ask a probe splitting the remaining rows. Charge **one** if the reply matches A and **zero** otherwise. Spend the other rows' lives as usual. Allow A's reply even if absent on the remaining rows. Further absent replies delete the same lives at zero price and can be dropped.
* If every remaining label agrees with A, including when there are no rows, return minus infinity. This represents a branch that eventually costs less than the linear term in x.
* For just one remaining label different from A, return τ−1. Here τ is the minimum number of probes, counting repetitions, hitting each surviving row at least as often as its remaining life count. A hit means a symbol different from A's.

Then

    max(V(0,v), x+F(v)) ≤ V(x,v) ≤ max(M−1, x+F(v)).

In particular **x≥M−1−F(v)** suffices for exact equality V=x+F. The terminal cover has no branching. The rest of the directional game decreases M every step, regardless of x.

### ONE-110 · Proof and sharpness

For the single opposite label, exact cost is x+τ−1 by following A until just before completing a cover and then using a surviving pair for the lower bound. For the upper repeat a cover to matching replies and stop at x discrepancies. On a mixed v, F≥0 by following a live opponent's truthful replies.

A probe constant on v with symbol different from A's needs care. When such a probe exists and v is mixed, F(v)≤V(0,v). Follow a strategy optimal without A, dropping probes constant on its live rows by feeding the common symbol for free. When it first resolves to a single opposing label, the terminal τ is the largest remaining life, since the constant probe hits everyone. The residual budget covers τ−1 by considering that longest-lived row and a just-eliminated different label before the last answer. The pair lower bound there is at least τ. Other terminal branches cost minus infinity.

Induct on M to prove the lower bound simultaneously for every x≥1. At a splitting probe and x≥2, each branch has the required directional lower bound by induction after subtracting x. A match contributes one and a discrepancy zero. Branches resolving to A's label impose no constraint. Thus if no probe is constant on v and differs from A, we are done for x≥2 and x=1 follows by retry, V(1,v)≥V(2,v)−1.

If such a constant probe exists, induct also on x starting at one. Asking any such probe costs at least x+F(v) by taking its common reply and using induction on x or V(0,v)≥F(v) at x=1. At a splitting probe with x=1 only discrepancies need a further argument. A mixed child without A has price at least its F by the constant probe observation. A pure opposite child has F equal to its largest life minus one because the constant probe remains available. The parent already costs at least that largest life by the pair bound with A. This proves the lower bound in all cases.

For the upper bound play the directional strategy while A is alive and v mixed. On reaching a pure opposite label with A alive, pay the exact single-label formula. Discrepancies have reduced A lives, so only matches contribute above x. If A dies first or the game ends in A's label, each step so far has spent at least one other life. With A gone the remaining sum minus one suffices if any row remains. If no rows remain or the last step depleted every other row, one can stop before spending the very last unit of M unless there is still an opponent. More directly, every splitting probe starts with at least two other lives, hence at most M−1 such steps can occur. This proves the bound.

For sharpness take full binary identification with m≥3 other rows, the zero word and m−1 singletons, all at z lives, and A the all-ones word. Then V(0,v)=mz−1 by the star and F=2z−1. The lower on F follows from the triple bound at large x. For the upper in the directional game every match charges at least m−2 lives while all rows survive. More generally after z matches each singleton has at most as many lives as the number of matches on its own coordinate, and the center is gone. In implementing this count one must still split v. While mixed choose any splitting coordinate. If resolved before z matches the terminal penalty is at most z−1. Otherwise at most z total lives remain, and from there any splitting strategy plus terminal penalty costs at most z−1. Thus the threshold (m−2)z is exact, since smaller x cannot pay for the star alone.

### ONE-111 · Boundary controls

Run direction.py as in ONE-002. The installed solver handles ordinary probes but lacks reply-dependent zero prices with a terminal cover. The script computes F independently and compares SAMcalc residual, adaptive and verify over 500 seeded binary and ternary rows-of-words examples, from x=1 through at least one beyond the sufficient threshold. All inequalities pass. In 20 examples the lower bound alone fails to equal the answer. For example direction.log trial 104 has binary rows 0001,0011,0110,0100,0101 with labels 0,1,0,2,1 and v=(2,2,2,3). F=4 and V(0,v)=6, yet at x=2 the actual price is 7. The log records every fiftieth instance and selected failures of equality.

## ONE-112 · The eventual slope is the hardest pair, with a finite onset bound

Keep ONE-109's finite separating table, arbitrary label partition and a distinguished row A. Now give every repeatable probe a positive real price at most K. Among live rows of a label different from A's, take each row's cheapest probe separating it from A. Let p be the **largest** such minimum. Let δ be the distance from p to the nearest different price in the whole menu with zero adjoined. Write M for the sum of lives v away from A. Then for some constant F and all integer x≥1,

    0 ≤ W(x) = V(x,v)−px ≤ K(M−1),
    F−W(x) ≤ max(0, K(M−1)−δ(x−1)),
    W(x) = F whenever x ≥ 1 + K(M−1)/δ.

Thus differences between prices far from p need not enter the threshold. The bound applies even to incommensurable prices. It permits exact evaluation for arbitrarily large x using a bounded residual game. For unit prices ONE-109 gives a more informative threshold and the intercept by a smaller game.

### ONE-113 · Collapsing constant probes

The pair requiring p forces at least px, since replies common to the pair give no progress and separating replies spend at most one of their lives. Conversely while A is live choose a probe costing at most p separating it from some remaining opponent. A matching answer spends at least one other life and a discrepancy spends one A life. If A dies with other rows left, finish at cost at most K times their remaining life sum minus K. If the other rows die simultaneously with A on the last discrepancy, there were at most M−1 matches. If A survives, at most x−1 discrepancies and M matches occurred. These give the asserted range.

Call a question splitting if it is nonconstant on the live rows other than A. Let B(x) be the cheapest worst-case offset after asking a splitting question first, including its price and optimizing continuation. Use infinity when there is no such question. Every other useful probe has one common symbol away from A, different from A's. Write c for the cheapest such price, if any. Necessarily c≥p. For x≥2,

    W(x)=min(B(x), W(x−1)+c−p),

omitting the second term if absent. Indeed the common answer leaves (x−1,v), and the A answer leaves (x,(v−1)₊). The latter is no harder by ONE-081 since every pair sum on new survivors has not increased. The same argument works for real prices because it simulates the very same probes. Other replies only remove more lives.

Induct on M. At M=1 the pair price is px. Each splitting probe gives children with smaller other-life sum and slope at most p (use zero for a resolved child). At least one child preserves p by taking the truthful answer of a hardest opponent. For large x, after subtracting px only the children preserving p can maximize. Their constant offsets have the form

    price + F_child − p · [answer differs from A].

Hence B becomes constant, possibly infinite. The scalar recurrence above gives eventual constancy of W. For c>p the rising second term must eventually reach the constant cap, which is finite in this case since without splits all useful probes would have minimum p. For c=p the update takes a running minimum. Denote the eventual value by F. In particular F≤lim B.

### ONE-114 · How far can the transient run?

Prove the offset deficit bound by induction first on M, then x. It holds at x=1 by the range. If a splitting probe is optimal, use its slope-preserving child with largest eventual offset including the displayed adjustment. That offset is at least F. The actual deficit is therefore at most the child deficit, bounded by max(0,K(M−2)−δ(x−2)) because its slope and hence δ are unchanged. This suffices since K≥δ. If a constant probe is optimal and c>p, the deficit drops by at least δ from the preceding x. When c=p the offset is nonincreasing by the recurrence and cannot be below F.

For equality at the stated threshold, induct again on M. At and above threshold with M≥2 every slope-preserving child of a split has stabilized, even at x−1. A lower slope child of slope p' contributes at most

    K + K(M−2) − (p−p')x < 0

after subtracting px, by the range. A resolved child obeys the same upper bound with slope zero. Every split has a nonnegative limiting offset because even forcing a first probe cannot beat the hardest pair. Thus B has already stabilized. If c>p or absent, F=lim B, and the deficit bound gives equality. If c=p, from this first saturated B onward the running minimum is already constant. This finishes the proof.

### ONE-115 · Near-sharp onset family

Give A the zero word. Give each of M≥2 other rows its own singleton column of price p and a shared last one of price p+ε, where 0<ε≤p. These M rows share a single opposite label and each has one life. Then

    V(x)=min(px+p(M−1), (p+ε)x).

The two upper bounds use singleton probes alone or the shared column alone. Answer zero on singleton probes and one on the shared column. If A dies first this costs at least (p+ε)x. When just one opponent remains, at least M−1 singleton probes have been asked, and the pair requires p times the remaining A lives. This gives the other lower bound. The exact first permanent x is ⌈p(M−1)/ε⌉. With K=p+ε and δ=ε the ratio to the general threshold tends to one as ε/p tends to zero at fixed M. A fixed four-row table already allows arbitrarily late onset.

### ONE-116 · Compute the intercept without ever entering the long tail

The calculation needs no x above one. Recurse over v with p fixed, retaining only children still having a live opponent whose cheapest separator costs p. For each splitting probe take the maximum adjusted child intercept from ONE-113 over these replies, then minimize over probes to get B∞. Return B∞ unless there is a price-p probe constant on v and separating A. In that case return

    min(B∞, V(1,v)−p).

Indeed that same probe is available in every slope-preserving child. Hence its offset sequence is nonincreasing from x=1 by the constant-probe recurrence. For every x≥2 the slope-preserving branches alone force B(x)≥B∞. Therefore the running minimum giving F takes precisely the stated value. When M=1 there are no splits and the second option gives zero. This computation has at most ∏(1+vᵢ) residual vectors for each x layer, and ordinary games at x=0 or 1 may share their own caches. It avoids dependence on the magnitude of the onset bound in the state count.

### ONE-117 · Verification

Run weightedtail.py, localgap.py and intercept.py as in ONE-002. On the same 250 seeded tables with binary and ternary alphabets, prices 1…4 and other lives 1…2, the first two scripts test the deficit and equality bounds for every positive x through two beyond the threshold. weightedtail.log uses the smallest gap in the entire price list including zero. localgap.log uses only the closest distance to p, the improved statement above. Both also check twelve onset examples M=2…5 and p=2,5,9 at ε=1. The logs retain every twentieth table, the pass count and the onset offsets. The ordinary solver lacks the slope-preserving recursion. intercept.py independently implements ONE-116, using SAMcalc at x=1 for the constant option and checking the prediction against SAMcalc at threshold. intercept.log records trial, p, predicted and actual offsets, number of cached intercept vectors and number of constant-option evaluations. All matched. Ordinary calls use residual, adaptive and verify.

## ONE-118 · Two large allowances create a game with negative reply prices

Take two rows A,B with different target labels in any finite separating unit-price table. Give them x,y positive lives. Write v for the remaining lives, M for their sum and

    H(x,y,v)=V(x,y,v)−(x+y−1).

The pair alone gives H≥0. Retry ONE-086 makes H nonincreasing separately in x and y. Let L(v) be its minimum, attained because H is integral. Then

    L(v) ≤ H(x,y,v) ≤ max(L(v), M−min(x,y)).

Thus both allowances can be removed from the residual calculation once each is at least M−L. The bound is sharp. On M≥2 coordinates let A be all ones, B all zeros and the other M rows the unit vectors with one life each and A's label. The cover at B has size max(x,M), hence V=y−1+max(x,M) and H=(M−x)₊. No increase of y compensates for too small x.

### ONE-119 · Exact reduced game

For M=0 take L=0. Otherwise take the minimum of the following choices.

1. Use either edge value H(1,M,v) or H(M,1,v). These are the eventual values along the respective edges by ONE-109, computable by its directional game.
2. Ask a question. A reply costs the number of matches with A,B minus one, so it can cost **−1, 0 or 1**. Decrement v to w by the usual mismatches. Discard the question if a reply leaves w=v at nonnegative cost. Ignore replies leaving w=v at negative cost. For all remaining replies take the maximum of reply price plus L(w).

The recurrence reduces M. To prove it, first note L is no larger than either edge value. For any retained question take x,y arbitrarily large. Both anchors survive all replies. Subtracting the pair baseline gives precisely the indicated signed cost. An ignored self-transition gives L−1, which cannot alone bound L above, so the other replies must have maximum at least L. Conversely choose a minimizing pair x,y with smallest sum. At one life on either side we obtain an edge minimum. Otherwise an optimal first question cannot admit a positive self-transition, or a zero self-transition since that would give the same minimum at smaller sum. Its remaining replies cost at least their signed price plus the child minimum. This proves equality.

### ONE-120 · Proof of the finite threshold

Induct on M and then on x+y. If the minimum is an edge, say H(1,M,v), retry gives H(x,y,v)≤H(1,y,v). The latter is bounded by max(L,M−y) by ONE-109 applied to B, since the sum away from B is M+1. The other edge is symmetric.

Otherwise use a minimizing question. Write k=min(x,y). On replies keeping both alive, if the signed price is s and the new minimum is k′, the adjusted contribution is bounded by

    max(s+L(w), s+sum(w)−k′).

The first term is at most L, including an ignored self-transition. For s=1 at least one other life is spent and k′=k. For s=0 at least one other life is spent and k′≥k−1. For s=−1 we have k′=k−1 even if no other life is spent. In all cases the second term is at most M−k.

If a reply kills an anchor, k=1. With one other anchor left, the remaining life sum minus one suffices, since every informative probe spends at least one life. If the other anchor is unchanged then at least one life away from the pair was spent (zero self-transition excluded). Otherwise the other anchor has also lost a life. Thus including this probe and subtracting the starting pair price leaves at most M−1. If both vanish then x=y=1 and the contribution is at most max(0,M−1). This proves the bound.

### ONE-121 · Partition by free observations

Group the remaining rows by their complete answer vectors on probes separating A from B. Then L is exactly the maximum of the values for individual groups (empty maximum zero). Restriction gives one direction. While several groups survive, some separating question splits them, every reply costs at most zero in ONE-119 and spends at least one other life. By induction and monotonicity under restriction this gives the reverse direction. A group using a third symbol on any separating question contributes zero. That question has a negative self-transition and matching either anchor eliminates the group.

It would be incorrect to replace every remaining group by the better one-life edge. For binary words 1101,1100,1111,0011 with labels 0,1,2,1 and last two lives (2,2), only the last coordinate separates A,B and both other rows match A there. Both edge values are 3, yet H(2,2)=L=2. The third coordinate can process the two outsiders together. The edge-only claim in a peer handoff was corrected.

### ONE-122 · Evidence

Run pairtail.py then pairstrong.py as in ONE-002. No installed operation handles the signed reply price with ignored self-transitions. The scripts implement ONE-119 using SAMcalc residual, adaptive and verify for ordinary edge prices and each grid entry. pairtail.log checked the weaker L+(M−k)₊ bound in 150 seeded tables. In 91 the proposed improvement L+(M+1−x−y)₊ failed, and in 20 the diagonal at M−1 exceeded L. pairedge.py added the stronger absolute bound and an edge-only test that stopped on the ONE-121 counterexample. pairedge.log contains the preceding output. pairstrong.py records edge failures while continuing, in pairstrong.log. The grids use all positive x,y up to M and show rows indexed by x. The second run includes the original 150.
All 300 grids passed the absolute bound, 175 failed the sum replacement and 36 required the full diagonal M.

## ONE-123 · To detect t saved observations, cap every life at t

For **every** finite deterministic table with unit-price repeatable observations, finite alphabets, arbitrary nonconstant target and positive lives r, let

    D(r) = Σrᵢ−1−V(r).

Assume different labels can be separated. D measures the saving against spending the entire life sum except the last life. For every integer t≥1,

    D(r)≥t  iff  D((min(rᵢ,t))ᵢ)≥t.

One small box decides a given saving even if all the allowances are enormous. At a profile with D=d, any simultaneous changes of coordinates above d that keep them above d preserve D exactly. Use the test for d+1 and also for d if positive. The bill therefore changes by the sum of the changes on that whole region. One can find d by testing t=1,2,4,… until the first failure and then binary searching. The largest life needed is at most 2(d+1). This bound is useful when the savings are small, and the uncapped box may still be preferable when they are large.

### ONE-124 · Two proofs and a Lean certificate

From ONE-109 on one coordinate, D(x)≥min(x,D(∞)) and D is nondecreasing by retry. Thus reducing x to t preserves whether D≥t, and we can iterate over coordinates. Here D(∞) denotes the eventual value.

For a direct proof let a plan of budget B solve lives with one more life at p than desired. Let M be the sum at all other sites. Then the reduced game can be solved for any nonnegative budget C satisfying C+1≥B and C+1≥M. If p goes extinct, use the general sum-minus-one strategy. If the next probe is constant on the other live rows, feed that common reply for free. The old child still contains the reduced game, since p lost at most one life. Otherwise every reply spends at least one other life, and we can ask the probe and induct. A terminal plan simply restricts.

When the desired life at p is at least t, choose C equal to the reduced sum minus one minus t. This pays for the reduction whenever the original plan saved t. For the reverse implication use retry. For simultaneous reductions to s≤r with every changed coordinate retaining at least t, we need room Σs≥t+1. This is automatic if any row changed under the stated hypotheses since a second positive row remains. Otherwise the claim is immediate.

Run bash checkcap.sh and bash checksavings.sh. Cap.lean and Savings.lean extend Unit.lean's Plan model. Cap.log and Savings.log show sumPlan, removeLife and capSavings with only propext, Classical.choice and Quot.sound. The last theorem proves equivalence of the existence of plans saving t under simultaneous reductions with room as above. It requires separability only across different targets. The doubling algorithm and price interpretation are mathematical consequences.

### ONE-125 · Many anchors

On any nonempty set of rows with lives x, hold the remaining lives v fixed with sum M. Let H=V−Σx+1 and L be its infimum over positive anchor lives, allowing minus infinity. Then

    L ≤ H ≤ max(L, M−min x).

Indeed D=M−H. For t≤min x the test has exactly the same outcome as at any coordinatewise larger anchor lives. This proves the bound including L=−∞. It extends the finite threshold of ONE-118 to all anchor sets. A separate signed recurrence for more than two anchors is unnecessary for this inequality. For t=1 the cap theorem says the full price Σr−1 occurs on one positive profile precisely when it occurs on all of them, equivalently when the truthful depth is n−1.

### ONE-126 · Complementary lower bound on savings

For common R lives, simulate a truthful tree of depth d, repeating each question until R replies agree. Every threshold answer on a legitimate path is correct, and all extra replies combined cost at most R−1 errors. Hence V≤R(d+1)−1. The truthful simulation also appears in the FOUR handoff at 5267 seconds with a decreasing threshold. Retry gives D(r)≥min(r)·D(ones) for arbitrary positive profiles by monotonicity. Thus if the full-price condition fails, the saving is at least the smallest allowance. The test proposed to peers at 5259 seconds for uniform R is settled by this direct argument.

### ONE-127 · Checks and corrections

Run cap.py as in ONE-002. cap.log records every 25th profile and pass for 500 seeded binary and ternary examples using SAMcalc residual, adaptive and verify at every cap up to the largest input. All cap equivalences and the zero-or-at-least-minimum bound passed. Cap_failed.lean and Cap_failed.log preserve the initial failure to infer a read equality in sumPlan. An explicit equality supplied it. Savings_failed.lean and Savings_failed.log preserve an incorrect budget choice. A low input budget minus one need not meet the sufficient sum bound. Using the full permitted reduced budget as in ONE-124 resolves this. Only the successful logs cited above certify the final declarations.

## ONE-128 · Unequal prices and row-specific caps

Let K be the largest probe price. For finite positive real prices put

    D_K(r)=K(Σrᵢ−1)−V(r).

For each row i let pᵢⱼ be the cheapest separation price against each differently labeled row j. Define

    δᵢ=K−max({0} ∪ {pᵢⱼ : pᵢⱼ<K}).

Under the assumptions of ONE-123 except for prices, a threshold t>0 gives exactly the same truth value for D_K≥t before and after capping each rᵢ at ⌈t/δᵢ⌉. In particular one may use the common smaller gap δ from K to the largest probe price below K (zero if no lower price, giving δ=K). The distinction matters if a price close to K never supplies a cheapest separation.

### ONE-129 · Direct weighted deletion

Fix p as distinguished row and let L=K−δₚ. With x desired lives at p and other sum M, a plan costing B with x+1 lives implies a plan costing at most

    max(0, B−K, K(M−1)+Lx).

Induct on the original tree. A terminal tree restricts. For x=0, use the sum bound at price K. With no live opponent of p, stop. Otherwise a first question splitting the other rows can be used directly. Every answer reduces M by at least one and never increases x. After paying at most K, induction covers each child, including a discrepancy dropping x to zero. The budget suffices for the first probe since M≥2.

If all others agree, feed their common answer for free if the question costs K. This spends at most the extra life of p. If the probe is fully constant, use the same free simulation and induct on the shorter tree with the full extra life still present. In the remaining case it costs less than K and distinguishes p from all live opponents. Each such opponent therefore has a cheapest separator costing at most L. As in ONE-113, until p dies use questions of cost at most L hitting a live opponent. If p survives the total is at most L(x+M−1)≤Lx+K(M−1). If p dies the x discrepancies cost at most Lx and every match spent another life. Finishing any residual table at price K gives the same bound, since even simultaneous extinction on the last discrepancy permits at most M−1 matches.

Removing a life while retaining δₚx≥t therefore preserves a saving of t. The reverse direction follows by retry at cost at most K. Iterate row by row.

### ONE-130 · Sharpness and the role of the maximum

With two different labels, probes of prices K and K−δ both separating, lives x,1, the saving is exactly δx for 0<δ<K. Thus in general even one less retained life fails at the indicated threshold. The case δ=K includes the unit-price regime.

Replacing the benchmark K by the maximum of cheapest pair prices across labels may destroy monotonicity. In ONE-115 this alternative benchmark is p and the saving becomes max(0,p(M−1)−εx), decreasing to zero. Thus a cheap separating submenu can give a valid general upper bound and still fail to support the cap equivalence when additional expensive probes are available.

### ONE-131 · Verification scope

Run bash checkweighted.sh and bash checkws.sh. WeightedCap.lean and WeightedSavings.lean prove weightedRemove and weightedSavings respectively. The two logs show only propext, Classical.choice and Quot.sound. This Lean proof uses natural costs bounded by K with any sub-K cost at most L. It covers the common gap case. The theorem assumes room K+t≤KΣs for the reduced lives s, automatic for a changed positive profile retaining at least t/(K−L) on each changed row and having another live source. In this common gap case the Lean deletion can simply ask a cheaper probe which isolates p. A reply missing only p then spends L units of the reserve in the displayed budget. The row-specific improvement and real prices use the mathematical proof above.

Run wcap.py as in ONE-002. wcap.log records every 25th table and final counts. SAMcalc residual, adaptive and verify passed the row-specific test for 500 seeded cases, all positive integer thresholds through one beyond maximum row gap times maximum life. Some row gap strictly exceeded the common gap on 439 tables. That count measures the gap comparison, not the frequency of a smaller actual state space at a particular threshold.

## ONE-132 · Near the full price, adaptive observation reduces to a static cover

Consider n positive sources with unit prices and any nonconstant finite label task as in ONE-123. Pick a largest answer cell in every probe, breaking ties arbitrarily. Call its answer the default. A probe hits each row outside that cell. For a label A and an integer reserve u≥1 form a cover demand

    bᵢ = (rᵢ − u·[label(i)=A])₊.

Let τ(b) be the minimum number of probes, repetitions allowed, meeting these demands in hits, infinite if infeasible. Define the static price

    P = min_{A,u} (τ(b)+u−1).

For every t≥1 with **n≥2t+2**,

    V ≤ Σrᵢ−1−t   iff   P ≤ Σrᵢ−1−t.

Thus if the true saving is below ⌊(n−2)/2⌋ the price itself equals P. Even with several labels among the dissenters, no adaptive tree optimization is needed in this regime. Compare the one-label dissent formula in DRX-000120 TWO-047 (peer REPORT.md, proof by the default transcript and cover reserve).

### ONE-133 · Why a static certificate is enough

P≤V always. Follow defaults in an optimal tree until at most one label remains. If none remains, take u=1. Otherwise take that label A and u equal to its largest remaining life. Immediately before the last reply the row retaining u lives and a different-label row required at least u probes by the pair bound, leaving room for u−1 beyond the transcript. The probes taken cover b. A reply inconsistent with every surviving source simply ends the transcript.

Conversely fix a successful static certificate. On the default path, as long as some remaining certificate probe hits at least two live rows, ask one with the largest such count m. Remove this copy of the probe. After j previous probes let h be the sum of their hit counts on live rows minus j. If h≥t, finish by the life sum bound. Indeed at the first crossing, if even the last survivor disappears, the previous node still had at least n−2(t−1) live rows and at most t−1 steps had been taken, so the target budget covers the transcript. The same budget observation applies if a nondefault reply ends the game immediately.

For j=0, if m≥t+1 every reply spends at least t+1 lives by the largest-cell choice and we are done. Otherwise m+j≤t+1. For j≥1 with h<t, the descending hit counts give j(m−1)≤h≤t−1, hence m+j≤t+1. There are at least n−h−j live rows. A nondefault answer therefore spends at least

    n−h−j−m ≥ t−h+1

lives and permits completion within budget by the sum bound. Only the default path needs more analysis.

Once no remaining certificate probe hits two live rows, each live outside row can be tested individually against all other live rows. The remaining probe count is at least the sum of outside lives plus Σ_{i in A}(remainingᵢ−u)₊. Use the outside singleton tests. A default removes one outside life. A nondefault decreases every live A row. Hence outside sum plus maximum A life decreases at least once per probe until resolution. If A is empty, ask a singleton while mixed so every answer spends a life. This gives the required bound of remaining probe count plus u−1, since the maximum A life is at most u plus the displayed excess. This proves the equivalence.

### ONE-134 · The source threshold is sharp for t≥2

Use 2t+1 single-life identities, t binary probes for disjoint pairs leaving one center, and all singleton probes. The static price is t since each probe hits at most two rows and the pairs cover all but the center. True price is t+1. Zero answers for t−1 probes leave at least three candidates requiring two more binary answers. Asking the pairs in sequence and resolving a positive pair with one singleton attains this. With t=1 the pair becomes the majority cell, reversing the designated hit. Both prices are two, so this sharpness example starts at t=2.

### ONE-135 · A bounded computation in the number of observations saved

First cap lives at t by ONE-123. When n<2t+2, ordinary residual dynamic programming uses at most (t+1)^(2t+1) states. Otherwise use ONE-132. If a default hits more than t rows the test succeeds immediately. Greedily pair units of remaining lives from distinct rows co-hit by a probe until no such pair remains or t pairs are found. Each unit can be used once.

With t pairs the associated t probes supply at least 2t useful hits counted up to each original life. Extend to a cover by retaining as final label that of a never-hit row if any (all such rows agree in label by separability), or any remaining row otherwise. Cover each outstanding outside life by one probe. The reserve is the largest residual inside life, at least one if that label remains. This gives the static saving. If all lives were covered already, the t probes themselves fit the target since n≥2t+2.

Otherwise collect the fully paired rows into C. Their total capped lives are less than 2t. Every probe hits at most one row outside C, since two with unused lives would give another pair. Iterate over final label and u=1,…,t. Group probes by the one outside row hit, with an extra group for none. Track the unmet demands on C, using at most

    ∏_{i∈C}(1+rᵢ) ≤ 2^(Σ_{i∈C} rᵢ) < 4^t

states. Within each group add one counter up to t for its outside demand. A purchase reduces these counters down to zero wherever the probe hits. Ignore unchanged states and process in decreasing total demand, passing the minimum costs for zero outside counter to the next group. This is exact since purchases commute, and their multiset can be ordered by group. The large-n decision thus takes at most 4^t times a polynomial in table size and t. In combination these two routes give a fixed-parameter algorithm for arbitrary n.

### ONE-136 · Static control and computational evidence

The menu has no operation reducing a savings predicate by capacitated matching. kernel.py supplies this reduction and an independent unrestricted cover recursion for small tables. Run kernelcheck.py as in ONE-002. kernelcheck.log gives 210 seeded checks on 2t+2 rows with t=1,2,3 and 5 boundary cases. SAMcalc residual, adaptive, verify, direct static cover and the reduced test agreed on the predicates above threshold. There were 134 immediate successes, 5 matching successes, 38 remaining positive and 33 negative DP answers. At 2t+1 rows the paired example has actual savings 0,1,2,3,4 versus static 0,2,3,4,5. kernel_before.log preserves the first version pairing rows only, which agreed on 210 tests but stopped on a mistaken expectation for t=1. The majority reversal is accounted for in ONE-134. Pairing lives replaces the earlier row pairing, tightening the state bound.

### ONE-137 · A signed comparison for changing lives in several labels

With the same menu and labels, change lives from r to s (both positive). Suppose at least two labels gain somewhere. Let G be total positive gains and let d be the smallest of these quantities, one per label.

* For a label with gains, sum of its positive gains minus its largest gain.
* For a label without gains, its smallest loss, counting zeros.

Then P(s)−P(r)≤G−d. In particular V(s)−V(r)≤G−d whenever the **new** deficit is below ⌊(n−2)/2⌋. Without that restriction V(s)≤max(V(r)+G−d, Σsᵢ−1−⌊(n−2)/2⌋). This gives one regime of the signed question from the 5579-second handoff, DRX-000120 TWO-047.

Take an old minimizing A,u and cover. If A gains somewhere, raise u by the largest such gain and add at most one probe per gain unit outside A. Those rows are all hittable because the old cover met their positive demands. If A has no gains and u>d, lower u by d and add at most G probes. If u≤d, the old cover now meets all new demands of A without reserve. Switch the final label to any gaining label B and use its maximum gain as the reserve. Add at most one probe per gain unit outside B. The price increase is at most G minus the sum of B gains plus their maximum minus u. Each case gives the claimed inequality. The transition from P to V uses P(r)≤V(r) and ONE-132 only at s. The unrestricted signed comparison remains open here.

### ONE-138 · Reducing the signed problem by one question

For the unrestricted version of ONE-137 let Δ be the signed change, with gains on at least two labels and d>0. If a probe has no reply for which every dissenting **gaining** row has the same label, ask it first in the new game. Whatever the response, at least k≥2 gaining rows across multiple labels lose one life. Compare the resulting profile to the original, retaining all other changes and ignoring extra losses on nongainers. The gain sum drops by k. The allowance d drops by at most k−1 since at most k−1 of the affected rows are in one label and the within-label maximum cannot increase. If a class with gains becomes a nongaining class, its earlier redundancy was at most k−1 so the new required saving is already nonpositive. Thus either plain retry gives the desired comparison after paying for this question, or the same comparison with smaller total gain would do so.

A minimal counterexample must therefore admit a default on every probe with dissent on gaining rows confined to one label, exactly the structure of TWO-047 restricted to gains. This is a deduction about a possible counterexample. The nongaining rows need not respect these defaults.

### ONE-139 · Why prepaying gains did not complete the proof

An attempted extension was to follow the old all-default transcript, use its terminal label A, and prepay gains outside A with extra default hits. Nondefault replies on probes aimed at outside gains spend every gain allowance in A simultaneously, suggesting a reserve of the maximum in A. The difficulty is that after prepayment, an old probe aimed inside A can receive a nondefault answer consistent with the largest gain in A. Ignoring that answer need not lower the maximum. Feeding it through can reach a different old terminal label. A second attempt, delaying extra probes until a gaining row disappears in the old tree, loses the hypothesis of ONE-086 that the row receiving a life was already live. This is substantive: with an initially absent center at zero and m≥2 same-label star leaves at one life each, the price is zero. Restoring the center with one life makes it m. Neither argument proves the unrestricted comparison. The static regime in ONE-137 avoids both problems by the large saving on every off-default branch.

## ONE-140 · Single-exponential time for deciding a saving

The unit-price predicate D(r)≥t is decidable in time at most **56^t times a polynomial in input size and t**. This improves the small-n part of ONE-135 from (t+1)^(2t+1) states. The improvement comes from choosing which actions an optimal strategy needs to consider.

### ONE-141 · A repeated singleton can be compressed to one life

More generally let K be the largest price, with positive prices as in ONE-128. Ignore probes constant on the live rows. Call a probe special if it costs K and some answer spends just one live row p. On at least three live rows this is a binary singleton partition on the support.

There always exists an optimal first action of one of the following forms.

* Use an ordinary probe (one that is not special).
* Reduce the life of the isolated p to one, paying K per removed life in advance, and use a special probe isolating p in the reduced problem.

The prepayment means wrapping the reduced strategy with retry. Its actual first question is unchanged. With two differently labeled rows simply use their cheapest separating probe.

For proof, at a special optimum with p life at least two, ONE-081 gives the value K+V(r−eₚ). Indeed the common reply leaves r−eₚ. The isolated reply gives p one more life relative to this child but everyone else one less. Other replies cannot cost more. Thus D_K is unchanged on this reduction. Every optimal first question of the reduced game is still optimal before reduction, by retry at cost at most K. Continue descending whenever all optimal starts are special and none isolates a one-life row. Support never changes and the life sum decreases, so eventually some optimal start is ordinary or isolates a one-life row. In the first case it lifts to the original state. In the second, restore every reduced coordinate except this isolated row. D_K is constant throughout the interval by retry monotonicity and equal endpoints. The chosen probe remains optimal by retry, and restoring the final coordinate by the prepaid simulation proves the claim.

### ONE-142 · Counting states

Use the common gap δ of ONE-128 and T=⌈t/δ⌉. First cap at T. In the remaining decision recursion, if a reply spends k lives after any prepayment, its saving contribution is Kk minus probe price. Subtract this from the required saving. Terminate when the threshold is nonpositive, when the budget is negative, or when resolved. For an ordinary probe a one-life reply contributes at least δ. A reply spending k≥2 contributes at least K(k−1)≥δk/2. A free one-life reply under a special probe eliminates the compressed row. Thus on any path still needing positive saving, fewer than 2T lives have been spent in charged updates. The remaining coordinate values are each zero, one, or the initial value minus a nonnegative decrement. The sum of the decrements in this third category is below 2T.

For n≤2T+1 an upper bound on the number of profiles, by evaluating a generating series at z=0.63, is

    z^(−2T) (2+1/(1−z))^n ≤ (2+1/(1−z)) · 56^T.

In unit prices the remaining threshold has at most t positive values. Terminal transitions multiply work by at most a polynomial. For n≥2t+2 use ONE-135 instead. For unequal prices this count is on profiles. One may store the greatest remaining saving proved feasible and least proved impossible at a profile, or use a finite list of possible accumulated charges. The unit-price running-time statement above needs no hypothesis on the bit lengths of starting lives, apart from counting input access and arithmetic.

### ONE-143 · Verification

Run jump.py as in ONE-002. The ordinary menu has no compressed first-action savings search. jump.log records every hundredth table, with computed saving, tested threshold, equality check via predicate and state count. The independent compressed recursion matched SAMcalc residual, adaptive and verify for 1,000 seeded binary and ternary tables with unit or varying costs, at thresholds max(1,D_K) and D_K+1. It also processes two-live-row cases by direct recursion. In those states a special probe can isolate either row, and the cheapest pair formula proves compression is still valid.

## ONE-144 · Unequal prices also admit a bounded number of rows

Take rational prices with maximum K and gap δ as in ONE-128 and ask whether D_K≥t, t>0. Set T=⌈t/δ⌉. There is a decision algorithm taking time f(T) times a polynomial in the input length, for a computable function f. The reduction below leaves a number of rows bounded by T alone. Its cutoffs are intended to prove finiteness and need not be tight. It preserves **the predicate**, not the numerical saving.

Use distinct row words. Identical words necessarily share a label, so before capping one can keep only the largest life in each such group and reduce t by K times the discarded life sum. A nonpositive threshold succeeds. This cannot increase T. Apply the common cap of ONE-128. For n≤3T solve directly. For larger tables fix largest-cell defaults as in ONE-132.

### ONE-145 · A small core and a certificate ending with few sources

If a probe hits more than T rows, all replies spend at least T+1 lives. This suffices since even paying K per probe, including the remaining sum bound, saves KT. Otherwise every probe hits at most T rows on default. Whenever at least 2T+1 rows are live, any nondefault reply spends at least T+1 lives, sufficient by itself. If it exhausts all rows at once, the one probe costs at most K and 2T+1 starting lives at this node suffice. Along informative default steps hitting k≥1 live rows and costing c the accumulated saving increases by Kk−c≥0.

Call a row cheap if hit by some sub-K probe. If cheap rows have total life at least T, ask cheap probes hitting remaining cheap lives. Each step saves at least δ per life it spends, since Kk−c≥δk. Until success fewer than T lives have been spent, so nondefaults are covered. Also stop if the target resolves, since the remaining sum bound already pays for this strategy.

Next greedily match pairs of lives on distinct rows as in ONE-135. T pairs again suffice. Their at most T probes cover at least 2T life units. Choose largest current hit count first. Before reaching T units of unweighted saving (spent lives minus steps), there must still be a probe spending at least two, since otherwise the entire schedule cannot spend 2T. At step j after h units saved, the next m satisfies m+j≤T+1 as in ONE-133. Thus any nondefault saves at least T−h units and the same argument applies at benchmark K.

Otherwise let C contain all cheap rows and all rows exhausted by matching. Their total life is at most 3T−3. Every probe hits at most one outside row and any probe hitting one costs K.

For the remaining decision we can use exactly a prefix of default answers ending with 2T+1 through 3T live rows, followed by an optimal ordinary game on these survivors. More precisely there is a successful plan iff such a prefix plus continuation fits the starting budget K(Σr−1)−t. Necessity follows by following defaults until the first crossing of 3T, since a step loses at most T rows. Drop questions constant on the live rows. If the game resolves earlier, extend the prefix by informative probes until crossing, possible by distinct words. Each extension spends at least one life and the endpoint has at least 2T+1 lives, so even that extension fits the budget. Conversely a prefix spending at least one life per step works because all earlier nondefaults already guarantee the saving. Zero-hit steps can always be omitted.

### ONE-146 · Keeping representatives

For each outside row record its capped life and its set of available probe patterns. A pattern belongs to a probe hitting this row and records the equality partition of its default, its symbols on C in fixed order, and its symbol on this row. Every other outside row gives the default symbol. All these probes cost K, and symbol names are local to the probe. The number Q of possible row types is bounded, for example by T times two to the power (3T+2)^(3T+2). A row hit by no probe has an empty pattern set. Distinct words give at most one such row.

Retain C and up to 6T rows of each type, taking all when fewer. In addition, preserve all possible labeled terminal selections of up to 3T outside rows by this rule.

* For labels represented in C, keep up to 3T rows of each type with that label.
* For each multiset of at most 3T types, keep witnesses from up to 3T distinct labels not represented in C that realize that multiset. A witness consists of the specified rows of one label. Use all available labels if fewer.

A terminal selection can be moved to retained rows of the same types preserving label equality including with C. For labels off C which have fewer than 3T alternatives, use their original labels first. For the rest choose distinct witnesses greedily. This selection size, including auxiliary representatives, is bounded in T alone. The program enumerates bounded-size type multisets within each label after limiting the multiplicity of any type to 3T. Restrict the original columns to the retained rows, including projections of probes whose private outside row was removed. Keep the original benchmark K.

### ONE-147 · Why deletion works in both directions

If anything is deleted, at least 6T rows remain. Defaults are unchanged. For a successful original prefix as in ONE-145, move its final outside survivors to retained representatives. Also move to retained rows every outsider whose probes spent a live core unit on default during this prefix. There are fewer than 3T such outsiders, so 6T representatives per type suffice, and types with fewer copies were wholly retained. Extend the relocation to a permutation within each type. It need preserve label equality only on the terminal support. Probes can be relabeled along it by their patterns, so the answer partitions, costs and terminal game are preserved. Every discarded row is now dead at the endpoint and none of its probes spent a live core unit. Delete those probes from the prefix. Each such removed row cost K times its initial life in probes because it was hit only by these probes, and zero-hit steps had been omitted. This lowers cost by exactly the drop in budget. The same terminal game remains.

Conversely lift a successful reduced prefix using the original columns. Omitted rows may lose lives during this process. At the endpoint, every omitted type has at least 6T retained rows of that type. At most 3T are alive in total. Fewer than 3T rows had any probe spending a core life on this prefix. Hence some retained dead copy was eliminated by a private probe not spending any core life and in particular hitting no surviving core row. The omitted rows of this type have the same pattern available. Eliminate each by repeating this probe for its remaining lives. No retained survivor is affected, and this costs at most the additional starting budget. All proper prefix supports still have at least 2T+1 rows. Thus ONE-145 applies in reverse. The reduced table can be solved by ordinary residual recursion with a bounded number of states, scanning the original columns. Rational prices require only sums and comparisons over bounded paths in that game.

### ONE-148 · Evidence

The menu lacks this representative selection. Run weightedkernel.py and wkcheck.py as in ONE-002. weightedkernel.log records the reduction alone from 300 rows to 13,19,37 for T=2,3,6 respectively on singleton questions with one cheaper probe. wkcheck.log compares 154 small instances to SAMcalc residual, adaptive and verify. Each line gives n, route, retained count, threshold, original saving and reduced saving (threshold placeholder for automatic success). All comparisons passed. The 72 representative-route cases include 32 strict reductions, with both negative and positive predicates. The final two cases test binary and ternary co-hits on 15→14 rows. There were also 31 cheap-mass and 51 large-hit successes. wkbase.py and wkbase.log retain a preliminary 152-case suite with repeated rows-of-table examples across trials, superseded by the varied suite. No runtime claim for the worst-case type bound is inferred from these examples.

## ONE-149 · A faster weighted decision algorithm

For the same rational prices as ONE-144, the savings predicate can be decided in **2^O(T log(T+1)) times a polynomial in the input length**. This replaces the enumeration of all possible local probe patterns with a bound on the number of rows still coupled to the small core. The unit-price result ONE-140 has the stronger single-exponential bound.

### ONE-150 · Count the outside survivors

Perform the cap, immediate tests and initial core selection of ONE-144–145. Call the complement of C the outsiders. Each probe hits at most one outsider on default and if so costs K. Retain these default symbols for the entire argument. When at least T+2 outsiders survive, a nondefault answer spends at least T+1 of their lives, automatically paying for success as in ONE-145. If fewer than or exactly T+2 outsiders are present initially, at most 4T rows remain for direct solution.

Otherwise we can replace the earlier prefix stopping rule by **exactly T+2 surviving outsiders**. At most one outsider disappears per step. When a plan resolves early one can extend with probes hitting outsiders. Distinct words imply at most one outsider is never hit. These arguments remain valid if some core rows are removed, retaining the very same starting budget, because this is at least the benchmark on the smaller table minus t. Extension until T+2 outsiders spends at most K per lost unit, leaving at least T+2 lives.

### ONE-151 · Delete heavily connected core rows

An outsider is a neighbor of p∈C if some probe hits both on default. Delete **all** core rows having at least 6T distinct outside neighbors. Project every probe onto the remaining rows. Keep the original budget, equivalently reduce the required saving by K times the sum of deleted lives. Restriction proves necessity.

Conversely follow a successful projected prefix until exactly T+2 outsiders survive. Ignore zero-hit probes. Fewer than 3T distinct outsiders own any probe in that prefix that spent a remaining core life (ownership means it hits that outsider on default). The number is at most 3T−3 minus the sum R of deleted lives. For each deleted row p designate rₚ distinct neighbors, with no reuse across p, from the dead outsiders not in this owner list. There are enough since

    6T − (T+2) − (3T−3−R) ≥ R.

Each such outsider was eliminated using its own price-K probes. Replace one of these occurrences per designated outsider by a probe hitting both it and its assigned p. On default this costs exactly the same and spends the same outsider lives. No earlier planned core hit is lost, because the replaced occurrences spent no core life in the projected run. Any extra core reductions can only shrink the final task. All deleted rows disappear. The nondefault guarantee depends only on the outsider count, so this modified prefix followed by restriction of the projected continuation succeeds. The number of still coupled outsiders is therefore at most (6T−1)(3T−3).

### ONE-152 · Fill the remaining slots by matching

The only outsiders besides the coupled ones are pure singleton rows and possibly one never-hit word. Include the latter with the coupled rows for enumeration. A pure outsider owns at least one probe. Every probe it owns isolates just that row, at price K. Its answers on all other probes are default. Thus after the prefix, pure survivors matter through their residual lives and label equalities. Their original names and individual menu multiplicities are immaterial.

Enumerate the coupled survivors and their positive remaining lives for the T+2 final outsider slots. Fill the remaining slots with pure rows, specifying residual lives in 1 through T and a partition into labels. A label can be identified with a core or selected coupled label, or represent a fresh block. Within a prescribed label, feasibility is tested by sorting the available initial lives and desired residual lives in decreasing order and comparing positionwise. Match the fresh blocks to distinct remaining labels using this same compatibility test as edges. Any realizing assignment suffices. Indeed dispensing with an unselected pure row costs exactly K per life on default, and bringing a selected row to the specified life costs K per unit removed. The total depends only on the sum retained. The final label pattern and isolated probes are unchanged under a change of representatives.

For each filling compute minimum default-prefix costs for every attainable final core vector. Process groups of probes with a common outside owner, with one further group for probes without owners. In the group of i impose exactly rᵢ minus the desired life hits for a survivor, and at least rᵢ for a nonsurvivor. The dynamic program of ONE-135 applies with weighted edges and with further purchases forbidden in an exact group once its required count is reached. Track remaining core lives down to zero. Unchanged transitions can be discarded. The purchases commute. At all stages the T+2 designated survivors stay live. Add the ordinary optimal continuation price on the final support to this minimum and compare with the original budget.

There are O(T²) exceptional outsiders from which at most T+2 are chosen. Every slot has O(T) choices of life and of label index. Thus all enumerations together cost 2^O(T log(T+1)) times a polynomial. The core contributes at most 2^(3T) vectors. Final ordinary residual states number at most (T+1)^(4T). The algorithm does not require polynomially many representatives for all repeated pure labels. The polynomial bound announced initially applies to the coupled rows, as corrected in the handoff.

### ONE-153 · Verification

fastwk.py implements the reduction, matching, prefix dynamic program and calls SAMcalc 3.5.0 for its small residual solves. The ordinary menu lacks these reductions. Run fastcheck.py as in ONE-002. fastcheck.log records 152 comparisons to ordinary unrestricted SAMcalc residual, adaptive and verify, giving source count, labels, prices, original lives, threshold, true saving, decision and route. Prefix records append number of dense deletions, retained core size, slot fillings considered and endpoint comparisons. All agree. Of 86 prefix cases, 81 succeeded and five failed the threshold. The last case deletes one core row, and true saving one is below threshold two. The remaining routes were 38 cheap tests, 16 matching tests, eleven small outside sets and one large hit. These checks cover small parameters. The complexity result follows from the proof.

## ONE-154 · Exact price when a binary probe singles out at most two sources

For full identification on a finite separating table of unit-cost binary probes, suppose each column can be oriented so its ones occur on at most two rows. Fix any such orientations. Draw an edge for every column with two ones. We may ask a column repeatedly. Singleton columns need not be present.

Give each row i a positive integral number rᵢ of lives, with at least two rows. Put N=Σrᵢ, let H be the sum of the largest three lives (all if fewer), and let e=1 if at least five rows tie for the largest life, zero otherwise. Pair life units across edges, using each unit at most once. Multiple pairs may use the same edge. Let t be the largest pairing leaving **unpaired units at two or more distinct rows**. Then

    V = max(N−t, H+e)−1.

This eliminates the adaptive tree from the price calculation. The pairing term is a capacitated matching. Equivalently try every pair of rows to reserve one unit at each, then find a maximum matching on copies of the remaining units with adjacent rows joined completely. Only the triple and five-way tie tests can increase the price beyond that matching calculation.

### ONE-155 · Lower bounds

Follow zeros down any tree until two or three rows remain. Each answer spends at most two lives, and a step spending two supplies a pair for t. We cannot go from four or more rows to fewer than two in a step. The remaining price is exactly their life sum minus one by ONE-090. This gives N−t−1. The triple bound gives H−1 everywhere. With five equal leaders the zero reply preserves at least three of them, so even the first probe cannot reduce the triple bound. This gives H.

### ONE-156 · Choosing an edge despite ties

Use induction on N. Write F=max(N−t,H+e) and d=N−F. If d=0 use the sum bound. Otherwise d≥1 and there are at least four rows. Fix any feasible pairing of size d (trim excess pairs if necessary). Its two distinct spare rows imply N≥2d+2 or N≤2F−2.

We need a paired edge whose zero reply makes the new H+e at most F−1. First handle H=F, when every maximizing triple must meet the edge. Let h be the third largest life, a the number of rows strictly above h, b the number equal to h, and z the sum below h. Any edge incident to a strictly larger row meets all maximizing triples. If none is available, all pair endpoints lie on or below h. We need an edge touching at least a+b−2 of the b tied rows. Here d=(a+b−3)h+z.

* For a=2, the inequality 2d≤bh+z gives b≤2.
* For a=1, at least one spare lies outside the one larger row, so 2d≤bh+z−1 and b≤3.
* For a=0, b≤4 by absence of the five-way tie.

Thus a+b is three or four. At three, d=z>0 requires some edge meeting a tied row because the z units below h cannot supply 2d endpoints. At four, d=h+z>z requires an edge with both endpoints tied.

There is a further constraint only if F=3q+1 for an integer q≥1 and five leaders might tie at q after the zero. In that event at least five original rows have lives ≥q. If H=F, there is exactly one row at q+1 and the rest of these leaders have q. There are exactly four q rows since N≤6q. An edge from the high row to one of the four must exist. Otherwise, with z now denoting total life below q, at most 2q pairs lie among the four and every other pair uses one of the z lower units. But d=2q+z would force all four rows and all lower rows saturated, leaving spares only at the high row. Choose such a high-to-tied edge. It reduces H and prevents the new five-way tie.

If H<F, any edge suffices except for that same possible tie at q. Then all five or more original leaders have value q and there are at most six. For five, d=2q+z−1>z forces some edge touching a leader. For six, N≤6q gives no other rows and every edge touches two leaders. Either choice prevents the tie. This completes the selection.

### ONE-157 · Why either answer preserves enough pairs

Ask the chosen edge uv. On zero, remove one of its paired units at each end. The remaining d−1 pairs still have two spare rows. Together with ONE-156 this gives child price at most F−2 by induction. When considering a restricted table always keep surviving original edge columns with both endpoints live, and allow singleton restrictions.

On one, all rows except u,v lose one unit each. Every triple loses at least one, giving H′≤F−1. A tie at five new leaders of value q has at least three members that lost a life, so H≥3q+3 and H′+1≤F−1 as well.

Write n for the current support size and m=n−2 for the number of losses. We need d−m+1 pairs in the child when positive, with spares on two rows. If the number is nonpositive use zero pairs and the two endpoints. Otherwise allocate the m losses as follows.

* With at least two spare rows outside uv, spend a spare on each such row. Kill at most m−2 pairs by the remaining losses. Drop a further pair if necessary to guarantee two spare rows, retaining at least d−m+1.
* With no spare outside uv both endpoints have spares. Some paired edge lies wholly outside uv. If none did, the outside mass would be at most d−1 since uv itself is paired. But the mass outside even a triple must be at least d. Spend both units of that outside pair together. At most m−1 pairs die.
* With exactly one spare row w outside, spend one of its spares. Some endpoint, say u, also has a spare. If there is a paired edge wholly outside u,v,w use it for two losses and proceed as in the first case. Otherwise every row outside u,v,w is saturated with partners in that triple. Some such partner lies at v or w: if all lay at u, the outside mass would be at most d−1 because of uv. Choose one loss freeing that partner. This leaves spares at u and at v or w and costs at most m−1 pairs.

Discarding further pairs cannot hurt. The new life sum is N−m, so induction again gives price at most F−2. Paying for the first question proves ONE-154.

### ONE-158 · Discovery, corrections and checks

The menu solves a given plan but does not search for a matching formula across graph menus. Independent minimax recursion pairsparse.py (log of the same stem) started with disjoint pairs and a possible zero center, k=2…5 pairs, equal pair lives 1…6, center 0…6. Each row lists price minus (k times pair life plus center life minus one). blocks.py and blocks.log extended this to unequal pair lives 1…4, k=2…4 and center 0…4. For disjoint pairs with singleton tests, maximum pairing without the spare constraint uses every smaller side. If fewer than two rows then have spares, discard one pair. Thus for this family V+1 is the larger of H and the sum of larger sides plus center life plus one if fewer than two rows had spares. The five-way correction is redundant here: with at least five equal leaders either four blocks or more (counting the center as a block) carry that height, or three do, and in the latter case additional mass or the spare correction covers the extra one.

Run graph.py and five.py as in ONE-002. graph.log records every thirtieth case of 600 seeded binary menus with all singleton probes plus random pair probes. The formula without e survived those checks. The complete five-row graph at lives two gives price 6 against prediction 5, and lives three give 9 against 8. five.log shows complete graph tests n=4…7 at lives 1…3 and every fiftieth case of 1,000 further seeded comparisons enriched for ties. The corrected formula passed all. Each uses SAMcalc residual, adaptive and verify. The Python pairing routine maximizes pair count first and then the number of spare rows. If fewer than two remain it removes one pair, which always supplies two distinct spares.

## ONE-159 · Three-row probes can alternate between two different cover problems

Here the hidden source is an edge of a simple graph. Ask whether a chosen vertex is one of its endpoints. Every word has exactly two ones, every question costs one, and the goal is full identification. Take any simple graph G of maximum degree three, with no isolated vertices. Add two disjoint four-vertex paths as separate components. No probe hits more than three words. If G has no isolated edge, all columns are distinct.

Let a be the minimum vertex cover size of G. Let b be the minimum vertex cover size of its bipartite double, with left and right copies of every vertex and both directed copies of every edge going from left to right. For common R≥1 lives (R−1 errors) the exact bill is

    V_R+1 = 4R + ⌊R/2⌋ b + (R mod 2) a.

Thus at even R the entire price is determined by bipartite matching. At odd R it recovers the original minimum vertex cover size. The *same table* alternates between these regimes. The simple numerical example G a triangle gives a=2,b=3 and prices 5,10,16 at R=1,2,3. ONE-154 supplies a matching formula for arbitrary lives when columns hit at most two words.

### ONE-160 · Compiling a cover without a zero word

Consider a binary core of distinct nonzero rows with at most k ones in a column. Add g≥k independent rows, one per new private question. No all-zero source is added. With R common lives let τ(R) be the minimum number of core probes covering each core row at least R times in ones. Then

    V_R+1 = τ(R)+gR.

The lower bound applies with any added block on separate coordinates, replacing gR by its own cover number. Follow zeros until at most one row remains. If the surviving row has u lives, cover it with u additional probes. Immediately before the last reply a mixed pair cost at least u, hence the original budget pays for all except possibly one of the cover probes. If no row remains no additions are needed.

For the upper bound run a minimum core schedule, repeating each entry until zero. If the schedule completes with h<R positive replies then only guards can remain, each with R−h lives. Their singleton price g(R−h)−1 fits the remaining budget (a single guard needs zero). On reaching R positives during core work, guards vanish. With u planned core zeros still outstanding, each core residual is bounded both by received positive hits and by its remaining scheduled hits. Their sum is at most k min(u,R). The residual sum bound suffices since

    k min(u,R) ≤ u+(g−1)R.

This is the width argument of DRX-000120 FOUR-047 (see ../FOUR/REPORT.md, also FOUR-103 for depth), adapted to identification without an anchor. The same reasoning works for any disjoint block with cover gR and price at most gR−1 at **each** common allowance R, g≥k. For two four-vertex paths the cover is 4R by the end edges and the middle vertices. The six row identities form two three-row paths of allowed pair probes. At most R pair units can be used per component because all edges there meet its middle row. Using R on one edge in each component leaves two spare rows. ONE-154 gives V+1=max(4R,3R+1)=4R as needed.

### ONE-161 · Parity in the core

A cover assigns integer counts x to vertices with xᵢ+xⱼ≥R on edges. At R=2 the optimum is b. Summing the two copies of a bipartite cover is feasible. Conversely truncate at two, take both copies of weight-two vertices and just the left copies of weight-one vertices. For any R=2h, multiplying a double cover's counts by h is feasible. A matching of b edges in the double gives the lower bound by summing the 2h constraints, since each original vertex occurs at most twice. For completeness such a matching follows by growing alternating paths from unmatched left vertices in a maximum matching (use unmatched edges forward and matched edges backward). No unmatched right vertex is reached, or the path augments the matching. The unreached left and reached right vertices cover the edges with one vertex per matched edge. This gives equality and a polynomial procedure by successive augmentations.

For R=2h+1, vertices with count at least h+1 cover G. Subtract one there. Every edge retains sum at least 2h, even if both ends were selected. This proves the lower bound hb+a. Adding an ordinary cover to an even optimum attains it.

### ONE-162 · Direct linear-size reduction and a conditional running-time boundary

For a Boolean formula with m three-literal clauses, discard unused variables. For each variable with q occurrences make an even cycle of length 2q, alternating its two truth choices, using a single edge at q=1. Separate consecutive pairs index its occurrences. For each clause make a triangle, one vertex per literal. Join each such vertex to the corresponding occurrence vertex representing the assignment falsifying that literal. Degrees are at most three and there is no isolated vertex or isolated edge.

An independent set has size at most Σq+m. Equality requires an alternating maximum choice in each variable component (one endpoint for q=1) and one vertex per clause. The links then require the selected literals to be true. Conversely a satisfying assignment gives such a set. Taking complements, deciding whether a≤|vertices|−Σq−m is exactly satisfiability. For any fixed odd R this is a single price-threshold comparison by ONE-159 after computing b. Its equivalent saving threshold t is at most linear in m. The graph has 9m vertices and at most 12m edges before the two paths. Incidence lists have linear length, and an expanded table has polynomial length.

Consequently **under the hypothesis** that three-literal satisfiability on m clauses has no 2^o(m) polynomial-input-time algorithm, the unit-price savings decision admits no 2^o(t) polynomial-input-time algorithm, even on this restricted family with R=1. Together with ONE-140 this pins down the exponential order in t under that hypothesis. The reduction and alternating price formula are unconditional.

### ONE-163 · Evidence

Run parity.py as in ONE-002. parity.log records 186 price comparisons to SAMcalc residual, adaptive and verify on core graphs of orders two through four without isolated vertices. Rows give order, edge mask and list, R, guard variant (0 for three isolated edges, 1 for two four-vertex paths), a,b, observed and predicted cost. Tests include R=1 through 3 with a size cutoff in parity.py. The script separately checks all integer cover demands 1…5 by direct enumeration for these graphs. All pass.

The width estimate initially sent as a guard sharpening was already in FOUR-047. A nonuniform extension with anchor lives R, core lives at most R and guards of individual lives at most R with total G≥(k−1)R follows by the same proof. The anchor price is τ(core lives)+G+R−1, using the all-zero anchor path for the lower bound. In the guard phase stop at the R-th positive, with each guard residual at most its outstanding scheduled hits. During the core phase the guards all disappear at R positives and k min(u,R)≤u+G. The no-anchor construction above has its own budget calculation.

## ONE-164 · A single branch determines whether a probe is optimal

In the setting of ONE-154, an informative first probe is optimal **exactly when its zero child has strictly smaller price**. Here zero is the answer outside the designated set of at most two. The positive child may be more expensive than the zero child.

Necessity is immediate. With two or three live rows any informative probe attains the sum bound. With a single designated live row use ONE-081 to see that the positive reply is no harder if that row has life at least two. At one life a positive reply resolves the task. For a designated pair uv, write V=F−1 and d=N−F. If d=0 every informative action suffices. Otherwise a price drop forces the zero child to have a pairing with at least d−1 pairs and two spare rows by ONE-154. Add edge uv to obtain a feasible size-d pairing of the original lives. The positive branch proof in ONE-157 works for **any** such pairing containing uv, so its price also drops.

### ONE-165 · A finite formula on the original graph, even for enormous lives

Suppose every life is at least two. For a choice of distinct reserved rows subtract one from each to get weights w. For each subset S of original vertices define

    b(S,w) = Σ_{i isolated in G−S} wᵢ − Σ_{i in S} wᵢ
             + number of nontrivial components of G−S with odd total weight.

Write Δ(w)=max_S b(S,w). The matching term N−t of ONE-154 equals

    (N + 2 + min_{reserved pair} Δ(w)) / 2.

Indeed expand each vertex into wᵢ independent copies with all edges across originally adjacent groups. The number of necessarily unmatched copies is the Tutte–Berge deficiency, the maximum of odd components after deletions minus the number deleted. An optimal deletion can be taken to delete whole groups. If a group still has a copy, restoring one of its deleted copies decreases the odd-component count by at most one since the restored vertex is either isolated or joins one existing component, while the deletion count drops by one. Iterating proves the expression. Trying each reserved pair gives the formula.

For completeness here is a proof of the matching fact used here. Any matching misses at least the indicated deficiency since each odd component requires an unmatched vertex or an edge into the deleted set. First suppose that deficiency is zero. A graph with this property has even order. If there were a counterexample, add edges until it is maximal without a perfect matching. The property persists, since merging components cannot increase their odd count. Delete the universal vertices. Each remaining component must be a clique. Otherwise there is an induced path u,v,w with uw missing, and a fourth vertex z not adjacent to v. Adding uw or vz separately gives perfect matchings using the new edge. Their union decomposes into alternating cycles including doubled edges. If the two new edges are on separate cycles, choose the matching avoiding each new edge independently. On a common cycle, deleting the two new edges leaves two even-length paths, one starting at u and one at w, ending at v and z in some order. Join v to the endpoint among u,w on the other path. Removing these joined endpoints leaves even numbers of consecutive vertices on each path, which pair along the paths. Either way there was already a perfect matching. Now the remaining cliques have at most as many odd components as universal vertices. Pair one vertex from each odd clique to a distinct universal vertex, pair off the cliques internally and pair remaining universal vertices. This contradiction proves the zero case. For positive deficiency add that many new universal vertices. Order is even by parity. When any new universal survives, at most one odd component remains, giving the required condition (the empty deletion leaves even order). When none survives the condition holds by definition. Removing the added vertices from a perfect matching proves the general formula.

### ONE-166 · Uniform onset along every positive integral ray

For fixed positive integer base lives aᵢ, give row i exactly R aᵢ lives. At all integers

    R ≥ ⌊n/3⌋ + 4

the price has a common linear slope with an offset depending only on parity. This onset bound is sharp to within an additive constant uniformly over both the graph and the base lives.

For the upper bound use ONE-165. With a fixed reserved pair, each S contributes an integer slope
α(S)=sum of isolated base lives minus sum of deleted base lives. Its offset on either parity comes from the two reservations and odd components. We can restrict to S having no surviving two-vertex component of unequal base lives. In such a component delete the smaller-base vertex too. The larger becomes isolated. Their resulting weight difference is at least R−1≥1 and replaces a parity contribution at most one, increasing slope strictly. This change affects no other component. Equal-base pairs contribute zero unless a reservation changes parity. Thus for every remaining S the offset lies between −2 and ⌊n/3⌋+2: at most ⌊n/3⌋ components have three or more vertices, and each reservation contributes at most one across all other terms.

By the displayed threshold every smaller integer slope is dominated. Maximizing and then minimizing over the reserved pair therefore preserves a common leading slope. The term N−t has slope a half-integer and offset between zero and (⌊n/3⌋+4)/2. The competing H+e term has integer slope and offset zero or one. A nonzero slope difference is at least one half and hence the same threshold resolves this comparison. Equal slopes preserve the parity formula.

### ONE-167 · Triangles force a delay of order n/3

Use an odd number k≥5 of disjoint triangles with a common additional vertex joined to all triangle vertices. Take all edge probes and any desired singleton probes, and all lives R. Then n=3k+1. At odd R below k, the unrestricted matching on copies misses exactly k−R units. Each odd triangle must either use a hub unit or leave something unmatched. Match the hub to one vertex in each of R different triangles. Within a triangle with one such incidence the remaining sizes (R−1,R,R) pair completely. In each of the others leave one unit and do the same. This leaves spares in distinct rows when k−R≥2.

For odd R≥k the pairing can be perfect. Allocate one hub unit to each triangle except the first, and the remaining R−k+1 to the first, balancing these hits among its three rows. For even R allocate all R hub units to one triangle in balanced fashion. Every residual triangle then has even total, and largest size at most half the total (the remaining total is at least 2R). Such three sizes pair completely by taking half the sum of two sizes minus half the third on their joining edge. Thus in both cases dropping one pair supplies the two required spares. The matching term dominates H+e here. Eventually V=N/2, but at R=k−4 the four unmatched units give V=N/2+1. This proves the sharp leading coefficient. Combining these observations also gives the exact price N/2+max(0,(k−R)/2−1) on odd R and N/2 on even R.

### ONE-168 · Strategy and ray checks

The menu has no exhaustive pairing and opening comparison. Compile g++ -std=c++17 -O3 allpair.cpp -o allpair and run ./allpair > allpair.log. The independent dynamic programs cover n=2…5, all edge masks, once with all singleton probes and once adding singletons only for separation, residual lives 0…3 with at least two live sites. Overlapping menus and supports are counted with multiplicity. All 2,096,388 price checks and 13,844,952 informative-action checks passed. Of these actions 11,147,832 were optimal and 2,123,146 had a strictly costlier positive child (not necessarily optimal).

Run ray.py as in ONE-002. ray.log checks 100 seeded graphs on three through six rows with lives 2 or 3 and only separation-required singleton additions. SAMcalc residual, adaptive and verify matched the whole-group deficiency formula. Six consecutive evaluations of the formula from the stated onset also had constant two-step differences in each case. Every tenth example and the pass count are retained.

## ONE-169 · Exact transient length for the pair menu

The additive uncertainty in ONE-166 can be removed. For every separating binary identification table with probe sides of size at most two and every positive integral base vector a, scale the lives to Ra. The even subsequence is on its eventual affine formula **from R=2**. For the odd subsequence the latest possible R differing from its eventual affine formula, over tables and rays on n≥2 rows, is

* none for n≤5,
* the largest odd integer at most max(3,⌊n/3⌋)−2 for n≥6.

The two affine formulas have the same slope.

### ONE-170 · Remove the reservations from the matching problem

Let d be the number of unmatched units in an unrestricted maximum matching of life copies. Set Dᵢ=rᵢ−Σ_{j adjacent to i} rⱼ. The exact correction to the half-sum price in ONE-154 is

    2(V+1)−N = max( d, 2+(N mod 2),
                        maxᵢ [Dᵢ+2−((N−Dᵢ) mod 2)], 2H+2e−N ).

Indeed d≥Dᵢ. If d=0 or 1, obtaining two distinct spare rows requires losing one matched pair, which suffices. If d≥2 and a maximum matching cannot leave two distinct spare rows, all unmatched units of any chosen maximum belong to one row i. Every unit of every neighbor must then be matched to i. Otherwise switch a neighbor's partner to an exposed i unit. This frees its previous partner while still leaving a spare at i, a contradiction. Hence Dᵢ=d. Conversely equality forces every unmatched unit to lie at i. Thus the extra two in the doubled expression is required for d≤1 or for equality with some Dᵢ. When Dᵢ<d, the parity adjustment makes the corresponding term at most d since N and d have equal parity. This proves the display, even with initial lives one.

### ONE-171 · A maximum of lines with short intercepts

Apply the unreserved deficiency formula proved in ONE-165, now with weights Ra for all R≥1. Isolated surviving copies and deleted groups contribute an integer slope times R, while nontrivial odd components contribute an offset on odd R only. Equal-weight pairs contribute no offset. A two-vertex component with unequal base weights can be replaced by deleting its smaller group, gaining at least R in place of at most one. Thus only components of size at least three need count toward offsets.

On each parity the expression in ONE-170 is therefore a maximum of integer affine functions. The slope list is common to both parities. All offsets lie between 0 and B=max(3,⌊n/3⌋) on odd R and between 0 and 2 on even R. Each candidate has the parity of N. At even R≥2 any strictly smaller slope is dominated. At odd R a strict excess over the eventual line is at least two, hence requires R≤B−2. For n=2,3 use the sum formula. For n=4 the triple term has slope ≥2 and at R=1 cannot be beaten by two by a smaller-slope line of intercept at most three. The same holds for n=5 unless the triple slope is one. In the latter case all five lives must have base one, so e=1 already contributes two to the leading intercept. This proves the upper bounds.

### ONE-172 · Attainment at every dimension

For 6≤n≤8 take the complete graph with base vector (n−4,1,…,1), so H at R=1 is n−2 and N=2n−5. There are no five equal leaders. The complete graph pairs all but the parity remainder, since its largest group is at most half the total. Pair the largest two groups repeatedly, leaving at most one unmatched unit (the bound by the ceiling of half the total is preserved). Thus on odd R the correction is max(R,3), strictly larger than its eventual line at R=1.

For n≥9 take the largest odd k≤⌊n/3⌋ and put s=n−3k. Use k disjoint cliques initially of size three and enlarge the second by s vertices. All except the first have base lives one, except that if s is odd increase one row of the second to two. Each of these k−1 cliques has odd total and largest base weight at most half its total. Let W be their combined base mass and m their maximum base life. Use (a,a,1) on the first triangle with a=W/2+1−m. Then a>m, and 2H−N at base lives is 2a+2m−1−W=1. The first clique also has odd total and maximum below half. Each component pairs all but its parity remainder. Thus d=k for odd R and zero for even R. All Dᵢ≤0. On odd R the displayed correction is exactly max(R,k), so k−2 is the last deviation, as claimed.

### ONE-173 · Checks

Run exactray.py as in ONE-002. It reuses the definitions of ray.py, evaluates the unreserved envelope and compares against SAMcalc at R=1 and the reserved deletion formula at R≥2 through ⌊n/3⌋+4. exactray.log records every fifteenth case and pass for 150 seeded tables. The onset and parity checks use the maximum slope and then the greatest intercept on that slope. The sharp constructions are proved above.

## ONE-174 · Exactly how much information disappears into the early prices?

Consider the binary pair menus of ONE-154. Compare tables on n rows and positive integer base lives, using the entire sequence R↦V(Ra). Require them to agree for all sufficiently large R. Write M(n) for the largest number of distinct sequences in such a family. Then

    log M(n) = (π/3 + o(1)) √n                  (natural logarithm).

The same leading constant holds if all base lives are one. Only the odd-indexed prices carry the hidden information. There is also a precise sense in which the information can be made individually readable. With a fixed eventual law, one can store (1+o(1))√(n/6) independent bits, each changing exactly one distinct price and leaving every other price fixed. That leading constant is optimal.

### ONE-175 · The excess is a partition

Write Eⱼ for the price at R=2j+1 minus the value extrapolated from the eventual odd line, j≥0. By ONE-171 the excess is a nonnegative, convex, nonincreasing integer sequence eventually zero. Put

    m_h = E_{h−1} − 2E_h + E_{h+1}       (h≥1).
    Eⱼ = Σ_{h≥1} (h−j)₊ m_h.

These formulas are inverse by telescoping. For n≥9,

    Σ_{h≥1} (6h+3) m_h ≤ n.

Indeed let the eventual doubled correction line in ONE-170 have slope λ and intercept b. A line with slope λ−s attaining the maximum at R=1 has intercept b+2E₀+s. At R=3 this same line gives E₁≥E₀−s. Hence 2E₀+E₀−E₁≤⌊n/3⌋ by ONE-171. This is the stated bound after multiplication by three. Equality of tails determines the extrapolations, so these weighted partitions distinguish the entire sequences.

### ONE-176 · A graph realizing prescribed curvature

Every nonnegative integer vector m with Σ(6h+4)m_h≤n−10 can be realized with **the same** eventual prices ⌈nR/2⌉. Use unit base lives and a graph with one binary pair probe per edge. Include two disjoint triangles. For each copy of part h use 2h+1 disjoint triangles and one additional hub joined to one vertex of each triangle. This component uses 6h+4 rows. Fill the remaining four or more rows by a cycle. The graph separates all vertices by incidence.

Each component contributes independently to unmatched copies. The cycle has just its parity remainder (pair around the cycle in each sheet when even, or use equal half-counts around an odd cycle for even R and leave one unit on the last odd sheet). A triangle is the same. For a hub component with k=2h+1, odd R<k forces at least k−R unmatched units, one on each odd triangle receiving no hub. Pair one hub unit to each of R different triangles, then pair the triangle units with just these remainders. For odd R≥k allocate one hub unit to each triangle except the first, giving the rest to the first. For even R allocate every hub unit to the first triangle. The remaining sizes (R−a,R,R) with a hub hits have even total and largest size at most half the total, so are perfectly pairable. This uses just one hub edge per triangle, refining the construction of ONE-167.

Thus at odd R the two baseline triangles give the two distinct spares, and the hub components contribute 2Eⱼ in all. At even R there is a perfect matching, so drop one pair. The triple bound is dominated. The resulting prices are ⌈nR/2⌉+Eⱼ on odd R and nR/2 on even R. A component with h=0 is allowed for padding, contributes no curvature, and uses four rows.

### ONE-177 · Counting the sequences

For b=3 or 4 let P_b(N) count multisets of weights w=6h+b, h≥1, totaling at most N. Then

    P₄(n−10) ≤ M(n) ≤ P₃(n).

Here is the asymptotic calculation to fix the constant. Let Z(u)=∏_w(1−exp(−uw))⁻¹. As u decreases to zero, log Z(u)∼A/u with A=π²/36. This follows by Riemann summation with spacing 6u of −log(1−exp(−x)). The function decreases with integrable logarithmic singularity and exponential tail, so integral comparison controls both ends. Its integral is Σ_{k≥1}1/k²=π²/6 by the positive series expansion and the classical Basel identity. Now P_b(N)≤exp(uN)Z(u), giving log P_b(N)≤(2√A+o(1))√N at u=√(A/N).

For the reverse, sample independent geometric multiplicities with probabilities proportional to exp(−uwm) for count m≥0. Total weight W has mean ∼A/u² by the same integral comparison with x/(exp(x)−1). Its variance is O(u⁻³) by summing w²exp(−uw)/(1−exp(−uw))², since the corresponding rescaled integrand is bounded near zero and decays exponentially times a polynomial. The finite mean ensures finite weight almost surely. Take u=√(A/((1−ε)N)) for fixed 0<ε<1/2. Chebyshev's inequality puts probability tending to one in [(1−2ε)N,N]. Each configuration there has probability at most exp(−u(1−2ε)N)/Z(u). Taking logs and then sending ε to zero yields the matching lower bound 2√A=π/3.

### ONE-178 · Independent bits and the price of reading them

For j=1,…,q reserve two hub components. Choose their indices either j,j or j−1,j+1. These choices use the same 12j+8 rows and the same number of questions. The hinge formula changes by one exactly at Eⱼ. Thus 6q²+14q+10 rows suffice, including baseline and padding. Conversely suppose q independent binary choices each change a different single price by a nonzero amount, with no effect elsewhere. For j≥2 a unit change at Eⱼ changes m at j−1,j,j+1 by (1,−2,1). For each h, over uniform choices its average m_h is at least half its range because it is affine in independent bits and nonnegative. The range adds the absolute changes across all bits. Weighting by 6h+3, each bit at j≥2 costs at least 12j+6 on average. Discarding the at most two positions j=0,1 in this count, the smallest possible total is 6q²−O(q). Apply ONE-175.

In this bit family exact reconstruction under f adversarial substitutions of returned prices requires and suffices to use (2f+1)q fixed queries. Adaptive worst-case cost is (f+1)q+f. Fixed schedules must separate each neighboring pair on at least 2f+1 queries. Adaptively, ask each bit until a response has f+1 occurrences, ignoring invalid replies. The extras are lies. For the lower bound answer truthfully until the last bit that still lacks f+1 probes has received f. A truthful transcript cannot yet finish because a flip there costs at most f substitutions. Keep all other answers truthful. Give f further answers on that bit favoring the opposite value. Until one more query there both values are possible. The other q−1 bits already required f+1 each. This also covers f=0. This comparison is within the constructed family, where all other prices are independent of the bits.

### ONE-179 · Recovering any pair-menu sequence with known eventual lines

In the worst case over fixed eventual laws, the minimum fixed quote count for exact reconstruction is n/12+O(1), while the minimum adaptive worst-case count is Θ(√n), with truthful replies.

For each j with 12j+8≤n−10 the two-component switch alone, padded to n rows, forces that index into any fixed list for the common tail ⌈nR/2⌉. Conversely query E₀ through E_J with J=⌊n/12⌋+1. The remaining multiset of indices h>J contains at most one part by ONE-175. E_J determines its index or its absence, thus determines every later quote.

For adaptive recovery take an interval of integer j from zero through a power of two beyond n, with right endpoint known zero. Query E₀ and bisect, testing each midpoint. If its value lies on the endpoint chord, convexity forces the whole interval to agree with the chord. Otherwise split, stopping at unit intervals. At any scale of length L≥2 every split interval contains a strictly interior h with m_h≥1. Among r such disjoint intervals the sum of the h is at least Lr(r−1)/2. Hence at most 1+O(√(n/L)) intervals split. Summing over powers of two bounds all queries by O(√n). The independent bits give the lower bound. More strongly, take m_h=1 for 1≤h≤k. For each 2≤j≤k−1, moving parts j−1,j+1 to j,j changes just Eⱼ. A deterministic strategy on that baseline must therefore ask every such index. The cost in rows is 3k²+7k+10.

### ONE-180 · Evidence

Run entropy.py as in ONE-002. The installed table solver checks prices, while partition counting and single-index difference tests require separate enumeration. entropy.log gives both integer counts for n=100,300,1000,3000,10000 and their logs divided by √n. At 1000 the bounds are 336,539,466,953 and 571,854,313,990. The script checks all 300 isolated switches j=1…300 on indices 0…302 (both hinge sums vanish thereafter). Six SAMcalc adaptive and verify tests include two 16-row graphs giving 9 versus 8 at R=1. The asymptotic and realization proofs apply beyond these small graph tests.

## ONE-181 · Exact list of possible price sequences for common lives

Here is an inverse theorem for all n≥9. The table is binary, separates identities and each question singles out at most two rows. Every row has R lives. Write the doubled correction as

    2(V_R+1)−nR = λR+c                     for even R,
                 = λR+b+2Eⱼ               for R=2j+1.

Use the finite nonnegative integer curvature vector m of ONE-175, so Eⱼ=Σ(h−j)₊m_h. Define its weight W=Σ(6h+4)m_h. Every possible sequence, and only a possible sequence, satisfies the following rules.

* λ,b,c are nonnegative integers, λ+b≡n mod 2.
* If λ=0, then c=2 and b≥2. If λ≥2, then c=0. At λ=1 either c=2 and b≥1, or c=0.
* Put u=λ except that u=3 when λ=1,c=0. Require n≥u+3b and W≤n−u−3b.
* **One exception.** When λ=1,b=0, require E₀≥1, and always permit the single part m₁=1 with no others, even if its weight exceeds the available budget.

For example, with common eventual price ⌈nR/2⌉, λ=0,c=2,b=2+(n mod 2). The necessary and sufficient budget is W≤n−3b.

### ONE-182 · Extracting the compulsory linear part

On the graph of pair probes, maximize |I|−|S| over vertex sets S, where I is the set isolated after deleting S. Denote the maximum by λ. This is the leading slope of the unreserved deficiency d in ONE-170–171. The empty deletion shows λ≥0.

There is a matching of S into I. Otherwise some subset U of S has fewer neighbors in I than its cardinality. Returning U to the graph loses fewer than |U| isolates, contradicting maximality. The matching follows by the alternating-path argument of ONE-161. Let G₀ be the induced graph after discarding S and I. Its own maximum surplus is zero. Any positive surplus there could be added to the original choice by deleting the corresponding vertices in addition to S, leaving I isolated. For every R,

    d(G,R) = λR + d(G₀,R).

For the upper bound match all S copies into I, then solve within G₀. For the lower bound take the maximizing deletion for G₀ in ONE-165's unreserved expression and additionally delete S.

The number of discarded vertices is λ+2|S|. If λ=1 and there is no isolated vertex in the original graph, this is at least three. A single row can have positive individual surplus Dᵢ only when it is isolated, then Dᵢ=R. The triple term in ONE-170 is negative for n≥9. The constant reserve term is 2 on even R and 2+(n mod 2) on odd R. Thus the formula for c in ONE-181 follows. For λ=1 an isolated vertex gives c=2, and on odd R forces b≥2 for odd n or b≥1 for even n. Without an isolate c=0. For λ≥2 the reserve terms can never strictly exceed the eventual line at odd R: the floor is 2 or 3 and has the required parity, and any single isolate contributes at most that floor at R=1 and grows at rate one. At λ=1 the only extra possibility is n odd, b=0, where the floor forces at least one excess unit at R=1. With λ=0 both floors are already included in the intercepts.

The residual graph at large odd R contributes the maximum odd-component count among its zero-slope deletions. These odd components each need at least three vertices. If a reserve term alone sets b then b≤3, and n≥u+3b still holds: for λ=0 use n≥9, for λ=1 with an isolate use u=1 and b≤2. Otherwise the count itself proves n≥u+3b.

When E₀>0 and the residual graph attains the correction at R=1, take its witnessing deletion of slope −s. Its odd component count equals b+2E₀+s, and at R=3 the same deletion implies s≥E₀−E₁. It deletes at least s vertices. Therefore

    n ≥ u + s + 3(b+2E₀+s) ≥ u+3b+Σ(6h+4)m_h.

If the floor alone supplies a strict excess, the exceptional case has E₀=1. This forces exactly m₁=1 unless E₁>0, impossible for a nonincreasing convex integer sequence starting at one and eventually zero. This proves necessity.

### ONE-183 · Constructing every permitted sequence

Use λ isolated vertices, except at λ=1,c=0 use a three-vertex path instead. These have deficiency λR in all cases. Use b disjoint triangles to supply the odd intercept. For each part use the hub construction in ONE-176. Complete the dimension with disjoint edges (the unused number of vertices is even). Add singleton questions at all vertices to ensure separation. In the exceptional case with just the single part, omit its hub component and let the floor supply its value. Otherwise when the exceptional case applies at least one unit of excess at R=1 is already present. The graph deficiency and ONE-170 now give exactly the specified prices.

### ONE-184 · Exact finite capacities

Let B=n−2−(n mod 2). Among all uniform tables with the same eventual law the maximum possible family size is exactly **P₄(B)** of ONE-177. The smallest overhead u+3b is 2 for even n, 3 for odd n. It is achieved by λ=2+(n mod 2), b=c=0, giving every multiset of weight at most B. The exceptional case cannot increase the count: if its extra single part needs an exemption then the omitted empty vector pays for it.

For the same uniform problem the maximum number of independent isolated binary choices is zero if B<10 and otherwise the greatest positive q with

    6q²+2q+2 ≤ B.

Indeed, each bit at quote j changes just Eⱼ. Its curvature variation for a unit flip has positive or negative weight of maximum 10 at j=0, 20 at j=1, and 12j+8 at j≥2. All bit orientations maximizing their individual weight contributions can be chosen simultaneously. More explicitly, write each curvature coordinate as its minimum over the cube plus the sum of the independently oriented nonnegative contributions of the bits. Its minimum is nonnegative. Maximizing the total weight therefore gives at least the sum of the larger of the two oriented weights for each bit. Larger integer jumps only increase this lower bound. The q earliest indices minimize it. The exceptional family for B<10 consists of at most one sequence. Conversely switch zero against one part of size index one, then for j=1 switch two parts of index one against one of index two. For each j≥2 switch j,j against j−1,j+1. Summing these independent choices realizes the claimed cube at the optimal tail. Every menu can be padded with duplicate questions if common menu length is desired.

The exact worst fixed truthful quote count with eventual law supplied is zero if B<10, otherwise

    1 + floor((B−8)/12).

Write J=floor((B−8)/12). Reading E₀ through E_J suffices since at most one part has index greater than J and E_J reveals that index if present. Each of those quotes is forced by its own switch separately. The same switches and majority repetition give exactly 2f+1 times this count for a fixed schedule with up to f substitutions.

### ONE-185 · Verification and corrections

Run spectrum.py as in ONE-002. spectrum.log records 180 random graphs on 9…13 vertices, every fifteenth example and the observed tail parameter histogram. Four additional path-plus-cycle graphs exercise λ=1 with c=0 and both odd intercept cases. These are checks against the ONE-170 envelope, with SAMcalc adaptive and verify at R=1 for n≤10. The first source loader split an embedded string prematurely and a loop variable then shadowed the solver import. The final source selects the last delimiter and renames the variable. The initial peer sketch conflated a one-unit surplus at an isolated row with the same surplus at a three-vertex path. The even intercept distinguishes them. The corrected cases were sent to peers and are incorporated above.

## ONE-186 · A computable leading constant for adaptive reconstruction

Give the observer the two eventual price lines of a binary pair menu with n rows, as in ONE-179. The observer may request exact prices at adaptively chosen integer scales R. Let Q(n) be the worst, over such tails, of the least worst-case number of requests needed to identify every price. For common lives, and also allowing arbitrary positive integral base lives,

    Q(n) ∼ C √(n/6),          √(2+1/36) ≤ C ≤ 2.

The following finite games define C with a guaranteed error bound. The strict improvement over √2 matters: counting just the individually indispensable early quotes in the baseline construction of ONE-179 misses a cost of adaptive identification.

### ONE-187 · Block games

Let b(L,h) be the maximum, over supplied sums, of the decision depth for a nonincreasing length-L integer vector with entries in [0,h] and that sum. Each request gives one prefix sum. Set

    f_L(u) = max_{0≤h≤L+1} ( b(L,h)−u h ),      I_L = ∫₀² f_L(u) du.

For every L≥2,

    2√(I_L/L) ≤ C ≤ 2√(I_L/L) + 4/√(L I_L).

The games are finite and their envelopes are piecewise linear with rational breakpoints. The interval length is O(1/L). Indeed b(L,h)≤L−1, attained at h=L+1. On the vector (L,L−1,…,1) increase one entry by one and decrease its immediate successor by one. Every interior prefix admits its own such alternative. This proves the height truncation and I_L≥(L−1)²/(2(L+1)).

Another bound is b(L,h)≤2h. Regard the vector as column heights along a diagram and let x₁,…,x_h be the lengths of its horizontal levels, allowing zeros. Its suffix after j entries is Σ(xᵢ−j)₊. Given the sum and count, let j be the floor of the mean length. Query this suffix at j and j+1 to find how many lengths exceed j and their total. Contributions from the lower group vanish at higher thresholds, and those of the upper group are known affine functions at lower thresholds. Thus recurse independently on the two groups using the same oracle. If no length exceeds j then all equal j. Otherwise both groups are nonempty. A singleton group is known, so the procedure costs at most 2(h−1) for h≥1. This proves f_L vanishes from 2 onward. Also f_L(u)≤L(1−u/2) for 0≤u≤2 by combining the two bounds, so I_L≤L.

### ONE-188 · Upper bound by local reconstruction

Put A=n/6. By ONE-175 the differences dᵢ=E_{i−1}−Eᵢ for i≥1 form a nonincreasing nonnegative integer vector with finite support and sum E₀≤A. A quote at R=2j+1 gives its suffix Eⱼ. Pad with zeros as needed. Fix L, put p=√(I_L/(AL)) and J=⌈2/(pL)⌉. Read E_{jL} and E_{jL+1} for 0≤j≤J. These give the first entry of every block and each complete block sum. For block j<J subtract the first entry of the next block as a constant floor. The residual height bound is hⱼ=d_{jL+1}−d_{(j+1)L+1}. Treat the remaining tail as one block of height h_J=d_{JL+1} and known sum, ending no later than index ⌈A⌉. By telescoping or counting columns,

    Σ_{j=0}^J jL hⱼ ≤ A.

Each complete block costs at most f_L(pjL)+pjL hⱼ, including heights above L+1 by saturation. The last block costs at most 2h_J≤pJL h_J. The decreasing integral comparison gives a total including the initial quotes at most

    2(J+1) + pA + I_L/(pL) + f_L(0).

Divide by √A and let n grow for the stated upper estimate. All observations required inside a block are available by subtracting the known boundary offsets.

### ONE-189 · Matching lower estimate and existence of the limit

Use disjoint length-L blocks indexed from j=0. For each u choose a maximizing height h(u) for f_L(u), zero when u≥2. Ignore finitely many ties in integrals and fix a consistent choice at them. Since h=−f′ almost everywhere,

    ∫ u h(u) du = I_L,           ∫ b(L,h(u)) du = 2I_L

over [0,2], by integration by parts. Put p=(1+ε)√(I_L/(AL)) for any fixed ε>0. Choose hⱼ=h(pjL). In each block independently allow all vectors for a hardest supplied sum at this height. Add the total of later height bounds as a constant to each entry of a block. This preserves the global nonincreasing order and fixes all block boundary sums.

The area of the assembled vector is at most Σ(j+1)Lhⱼ, which is asymptotic to I_L/(p²L) by Riemann summation with fixed L. Its first entry is O_L(√A). Hence the curvature weight 6Σdᵢ+4d₁ is below n−10 for all sufficiently large n. ONE-176 realizes the whole product with one common tail, even using only common lives. A quote depends on at most one unknown block because every other block contributes a fixed total or nothing. An adversary in each block can answer so as to decrease its remaining minimax depth by at most one at each query there. Therefore the cost is at least Σ b(L,hⱼ) ∼ 2I_L/(pL). Let ε decrease to zero.

The lower estimate holds for the liminf and the upper for the limsup, with the same bounds for both kinds of base lives. The shrinking interval proves existence of the common constant without needing monotonicity in L. In particular C=lim_{L→∞} 2√(I_L/L).

### ONE-190 · A finite obstruction exceeding the baseline

At L=22 and h=4 with sum 44, four quotes do not suffice. The verifier in ONE-191 checks this finite assertion. Tiling any number of these games by adding the later heights as in ONE-189 gives b(22m,4m)≥5m. Together with the full-depth benchmark this implies, along multiples of 22,

    liminf f_L(u)/L ≥ max(0, 1−u, (5−4u)/22).

The integral of this maximum is 1/2+1/144. Indeed the extra triangle above the first two lines has height 1/22 at u=1 and base 1/18+1/4. The lower lines converge uniformly, yielding C≥√(2+1/36).

### ONE-191 · Exhaustive games and a checkable adversary

The menu solves observation plans but lacks this prefix-sum minimax family, including aggregates larger than an individual probe alphabet and the adversarial certificate format. Python 3 independent exact enumeration was used. Run blockgame.py with a 45-second exploratory limit. blockgame.log records completed L=2…10, the b values from h=0 through first saturation, rational I_L and the implied lower endpoint. At L=10 the integral is 17/4. The exploratory run stopped at the time limit. tallgame.py switched to testing only whether four queries suffice with four levels. tallgame.log covers L=8…39. The first failure found was L=22 with supplied sum 44 and 410 possibilities.

Run makefork.py then checkfork.py. makefork.log records 410 candidates, 3006 stored nodes, root 3005. fork22.json holds an adversary directed acyclic graph. Each internal node gives a response and a child for each of 21 interior prefix positions. Leaves are two distinct candidate indices. The independent checker generates the sorted level-length tuples by a Cartesian product, evaluates each suffix by counting occupied cells, and verifies that **every** descendant leaf pair is consistent with every ancestor response on its path. The endpoints supply no information. checkfork.log reports 2627 reachable nodes and 355 distinct leaf candidates at the root. Thus after any four requests at least two prices remain possible in this game. This check certifies only the local obstruction. The passage to a leading constant uses ONE-187–190.

## ONE-192 · Reconstructing the entire price sequence with corrupt quotes

Keep the eventual lines supplied correctly. Permit f arbitrary substitutions among replies to adaptive price requests, counting repetitions separately. Write r=f+1 and Q_f(n) for the worst optimal cost as in ONE-186. For both common lives and arbitrary positive integral base lives the following hold.

* For fixed f, Q_f(n) ∼ C_f √(n/6), with **r√2 < C_f ≤ (r+1)√2**. The constant is computable with explicit intervals below. ONE-186 sharpens the upper bound for f=0.
* As n and f both tend to infinity, at any relative rates, **Q_f(n) ∼ r√(n/3)**.

The finite game governing the constant requires only truthful paths. A terminal path must separate its candidate from each alternative on at least r requests. This removes a large part of the computation involved in handling lies.

### ONE-193 · Verification costs at most one sample per gap

In the game ONE-187 with supplied sum, sort the h level lengths in increasing order x₁≤…≤x_h, including zeros and lengths L. A candidate has a certificate of at most max(0,h−1) requests. For each consecutive pair a≤b query a+1 if b≥a+2, otherwise a. Omit endpoints 0,L and duplicate positions. Use suffix prices S(j)=Σ(xᵢ−j)₊.

Indeed, between two adjacent sampled positions including endpoints, at most one knot xᵢ lies strictly inside, with multiplicity at most one. Thus the intervening column heights for this candidate differ by at most one. Among nonincreasing integer vectors with the same block sum this gives the smallest prefix sums. To see it, successively transfer one from a maximum to a minimum and resort until balanced. No sum of the largest k entries can increase, by comparing each k-subset with its original or with the recipient replaced by the donor. Hence every agreeing alternative has suffix curve T≤S there. A maximal consecutive component of S−T>0 has zeros just outside, say at a and b. Both a and b must be true knots by the positive second difference at each zero. This includes boundary knots by extending both curves by their identical affine continuation left of zero and zero right of L. There is a sampled point strictly between such knots whenever b−a≥2. Indeed any wide gap supplies one, and a chain of unit gaps samples an interior knot. This contradiction proves uniqueness.

Conversely, if the knots are all distinct with gaps at least two, moving each end of one gap inward by one changes precisely the suffixes strictly inside it. All h−1 requests are then necessary. This argument also shows why querying a knot itself can be costly.

### ONE-194 · The finite truthful game for f substitutions

Let b_r(L,h) minimize worst truthful depth with the terminal requirement in ONE-192, taking the maximum over supplied sums. This is a finite calculation by tracking candidate distances truncated at r and retaining all zero-distance possibilities as truthful branches. For h≥1,

    b_r(L,h) ≤ min(r(L−1), (r+1)(h−1)).

Read every prefix r times, or solve once by ONE-187 and add r−1 copies of the certificate in ONE-193. For h=0 cost is zero. Saturation r(L−1) holds at h=L+1 by the same isolated changes as in ONE-187. Define

    F(u)=max_{0≤h≤L+1}(b_r(L,h)−uh),    I=∫₀^{r+1} F(u) du.

Then

    2√(I/L) ≤ C_f ≤ 2√(I/L) + 4r²/√(LI).

Indeed the tiling proof ONE-189 uses p=(1+ε)√(I/(AL)), A=n/6, with the new endpoint r+1. Every truthful terminal transcript must meet the separation requirement within every block, since otherwise an alternative in that block could simulate it. The adversary can answer truthfully in the sense of preserving a nonempty set of possible candidates while decreasing the remaining truthful depth by at most one in the block queried. The common-tail realization and area estimate are unchanged.

For the upper bound use ONE-188 with p=√(I/(AL)), J=⌈2r/(pL)⌉. Ask each boundary question until r identical replies are obtained. Extra requests across all such votes cost at most f. Run each complete block's truthful game. If a response is impossible on the current truthful path, restart that block. Each restart consumes a substitution and costs at most r(L−1) wasted requests. A completed path certifies the correct answer even if substitutions occurred. In the final tail use the mean split with votes costing at most 2rh_J+f. Since pJL≥2r this costs at most pJL h_J+f.

Thus the upper cost is at most 2r(J+1)+pA+I/(pL)+F(0)+2f+fr(L−1). As in ONE-189 the shrinking interval proves existence. Saturation gives I≥r²(L−1)²/(2(L+1)). The height bound gives F(u)≤rL(1−u/(r+1)) for 0≤u≤r+1, hence even C_f≤√(2r(r+1)).

### ONE-195 · Every fixed number of corruptions leaves a strict excess

There is a finite game with b_r(L,h)>rh for every r. Set k=r+1, h=3k, D=4^(rh+2), L=3kD. Use k disjoint triples of lengths with centers c=(3i+1)D, 0≤i<k. Each sums to 3c. Within a triple maintain all sorted triples of that sum in [c−d,c+d] with gaps at least two, initially d=D.

On each query within an unresolved triple's interval but outside its central closed quarter-radius interval, divide d by four. All remaining triples give the same reply there. On a query c+t with |t|≤d/4, fix the triple to

    c−d/2, c+t, c+d/2−t.

The last two can coincide at t=d/4. To keep gaps strictly positive **use instead** c−3d/4, c+t, c+3d/4−t throughout. These lie in the allowed interval with both gaps at least d/4. This query hits a true knot. Outside any active interval the triple's contribution is already fixed by its sum and count. The radius stays at least 16 for rh requests. A truthful terminal transcript must resolve every triple, since each unresolved one still offers distinct choices. Therefore at least k requests hit true knots. Independently every one of the h−1 open gaps requires r requests by ONE-193. This totals k+r(h−1)=rh+1, a contradiction.

Tile the game as in ONE-190. Along multiples of L the limiting lower envelope per column dominates both (r−u)₊ and (rh+1−uh)/L. The latter is positive at u=r, so the integral strictly exceeds r²/2. This proves the strict inequality in ONE-192.

### ONE-196 · Uniformity even for a growing error allowance

For the lower bound use the final baseline of ONE-179, requiring r repetitions at each indispensable position. For the upper bound set L=⌈A^(1/4)⌉, J=⌈√(A/L)⌉ and vote on block boundaries as before. The last tail has height at most A/(JL), so mean splitting with votes costs O(r√(A/L)+f). There are O(√(A/L)) boundary votes.

In each complete block, acquire a candidate by a truthful strategy of depth b₁(L,h_j). Test its certificate from ONE-193, or all L−1 interior points if shorter, in successive rounds. Retain a count of successful rounds **per candidate**, even across restarts. Accept at r successes for that candidate. Restart acquisition upon an impossible acquisition transcript or a failed round. Empty certificates give immediate acceptance. A wrong acquisition that reaches verification consumed at least one lie. A correct acquisition followed by failure consumes a lie in that failure. Thus restarted attempts cost at most f extra acquisitions and f failed rounds overall. Successful rounds on incorrect candidates consume at most f rounds overall as each takes a fresh lie. Each of these extra items costs at most L. Only the true candidate can ever reach r successes.

Put z_j=min(L,h_j) and Z=Σ_{j<J} z_j. The total clean acquisition cost is at most 2Z and the successful correct rounds cost at most rZ. Filling earliest blocks first gives

    A ≥ Σ jL z_j ≥ Z(Z−L)/2,

by summing the full blocks and one partial block. Thus Z≤√(2A)+L. All together the bill is at most

    (r+2)√(2A) + O(r(L+√(A/L))).

This proves the joint limit without any upper restriction on f.

### ONE-197 · Certificate checks

The installed observation solver has no certificate generator for a candidate in the sorted prefix game. Independent Python enumeration cert.py, cert.log checks 43,705 vectors over 2≤L≤9 and 1≤h≤7. Each row gives L,h, vector count and largest number of distinct interior requests used. Sampled replies distinguish each candidate within its supplied sum class. This checks the certificate construction, with the general argument in ONE-193.

## ONE-198 · The polynomial gain from nonuniform lives

Let M₁(n) be ONE-174's maximum family size for common lives, M(n) allowing arbitrary positive integer base lives. Both count distinct full price sequences with the same eventual lines on n identities. Then

    M₁(n) ∼ P₄(n),      (2^(−1/6)−o(1))P₃(n) ≤ M(n) ≤ P₃(n).
    P_b(n) ∼ Γ(α) 6^(α−1/2) (π/(6√n))^α exp(π√n/3) / (2√(2π)√(πA)),
    α=1+b/6,     A=π²/36.

In particular **M(n)/M₁(n)=Θ(n^(1/12))**. The first-order logarithms in ONE-174 coincide, yet the ratio diverges. The two constants bounding the nonuniform count differ by a factor of about 1.1225.

### ONE-199 · One hub can encode two adjacent part sizes

For curvature m let W=Σ(6h+3)m_h. Let g count the minimum number of singletons and adjacent pairs covering its positive support. On each maximal run of length l this costs ⌈l/2⌉ by pairing from the left. All vectors with W+g≤n−16 are realizable together at sufficiently large n, with the same base mass 2n and eventual price nR.

For a group containing p copies of h and q copies of h+1, use a hub of base life m=p+q and K=(2h+1)p+(2h+3)q disjoint unit triangles, one edge from the hub to a vertex on each. Here p>0, q≥0. The group uses 3K+1 rows. Its total mass 3K+m is even. At even R it matches perfectly. At odd R exactly (K−mR)₊ units remain unmatched. Indeed each untouched triangle needs one spare, and if mR<K one can hit mR distinct triangles once each. Otherwise hit all once at odd R and none initially at even R. Distribute the remaining hits in pairs up to R hits per triangle. The parity and total capacity permit it. The residual triples pair as in ONE-176. At R=2j+1 the remainder is precisely 2p(h−j)₊+2q(h+1−j)₊ because no sampled scale lies strictly between the two breakpoints.

Add two triangles with base sizes (1,1,1), two with (1,1,2), then a clique on the remaining at least four vertices with lives one except one two if needed for even mass. The mass is even and at most n+n/9+3 since K≥3m. To reach 2n distribute the required additional pairs evenly among the four added triangles, adding one unit to each of their first two vertices per pair. They retain the balance condition for pairing and give exactly two parity spares at odd R. Each base life is at most max(n/9,2+⌈n/4⌉), so the triple term is dominated for large n. All individual surpluses are nonpositive by balance and K≥m. The two spare requirement at even R costs one removed pair. Hence ONE-170 gives V_R=nR at even R and nR+E_j at odd R. Use one question per edge, which separates all identities. This verifies common eventual lines even though the base vectors vary.

### ONE-200 · Exact asymptotic counts by coefficient extraction

Here are details for the constants in ONE-198. Put u=√(A/n), w=6(k+α) for k≥0 and Z=∏_w(1−exp(−uw))⁻¹. First,

    Z ∼ Γ(α)(6u)^(α−1/2) exp(A/u)/√(2π).

To derive it write t=6u and subtract the function −log x on 0<x≤1 (zero beyond) from −log(1−exp(−x)). The remainder is continuous with zero endpoint value and piecewise integrable second derivative. Its sum at t(k+α) equals its integral divided by t plus o(1), by the trapezoid estimate on each mesh interval (the single corner costs O(t)). For the subtracted term with N samples through 1 the sum is −N log t−log Γ(N+α)+log Γ(α). Stirling with N+α=1/t+O(1) gives 1/t+(α−1/2)log t+log Γ(α)−log(2π)/2+o(1). Combine the integrals as in ONE-177.

Take independent geometric counts with ratios exp(−uw), and an independent slack of weight one with ratio exp(−u). Write Y for their total weight including slack. Then

    P_b(n) = exp(un) Z Pr(Y=n)/(1−exp(−u)).
    Pr(Y=n) ∼ u^(3/2)/(2√(πA)).

For the second line, the mean is A/u²+O(1/u) and the variance is asymptotic to 2A/u³ by the Riemann sums in ONE-177. The integrals follow by expanding in exponentials. The mean error uses monotonicity. Center the characteristic function at n and set θ=v u^(3/2). It tends to exp(−Av²) for fixed v. Indeed expanding its logarithm to second order has remainder bounded by a constant times |θ|³ Σ_w w³ Σ_{l≥1}l² exp(−luw)=O(|θ|³u^(−4)), with the slack term also covered. The sum estimate follows by Riemann comparison since x³Σ l² exp(−lx) is bounded at zero and decays at infinity.

For completeness, the Fourier tails can be bounded using only weights in [1/u,2/u]. Each factor has modulus at most exp(−c(1−cos(wθ))) there for an absolute c>0. Outside fixed large multiples of u around the six points 2πj/6 modulo 2π, the sum of the cosines is at most 1/|sin(3θ)| by geometric summation, hence less than half the number of terms. Inside such a neighborhood put θ=2πj/6+uz. After multiplication by 6u the sum of 1−cos converges uniformly on bounded z to the integral on [1,2] of 1−cos(2πjb/6+xz). It is positive except at z=0 with jb divisible by 6. Near these exceptional points the sum is bounded below by a positive constant times z²/u by the quadratic cosine bound. Thus only Gaussian-width neighborhoods matter. At all such points other than zero modulo 2π the slack factor contributes O(u). Fourier inversion and Gaussian integration at zero prove the displayed probability. Substitution yields ONE-198's P_b(n). In particular a bounded shift of n has ratio tending to one, so ONE-184 gives the uniform assertion.

### ONE-201 · Typical number of required hubs

Use the geometric model of ONE-200 with b=3. Site h≥1 is occupied independently with probability exp(−u(6h+3)). Then

    u g → (log 2)/6

with probability of any fixed positive deviation exponentially small in 1/u. To see this, truncate after ⌊D/u⌋ sites. The omitted count has expectation O(exp(−6D)/u), and its exponential moment at one is bounded by exp((e−1) times that expectation). For fixed large D the truncated cover changes by at most one on flipping a site. Exposing sites successively gives bounded martingale differences and exponential concentration at scale 1/u. Explicitly each conditional difference lies in [−1,1] with mean zero, so its exponential moment at t is at most cosh(t)≤exp(t²/2) by convexity. Iterate and optimize t.

For the expectation divide the truncated range into blocks of fixed length l. Suppressing pairings across boundaries costs at most one per boundary. Freezing occupation probabilities to their left values costs O(ul) per site in expectation by coupling with common uniforms. Within a homogeneous block of probability p, the chance a site starts a group obeys a_i=p(1−a_{i−1}), a₀=0. Its sum is lp/(1+p)+O(1) uniformly by the alternating geometric series. Take u to zero, then l and D to infinity. The integral of exp(−6x)/(1+exp(−6x)) over x≥0 gives the claim.

Conditioning on Y=N gives the uniform distribution on all multisets of weight at most N, since slack is unique. The exponential bound survives this conditioning by ONE-200. Write c=(log 2)/6 and u_n=√(A/n). For N=n−⌈(c+ε)/u_n⌉−16 almost every such multiset fits ONE-199 because u_N/u_n→1. The ratio P₃(N)/P₃(n) tends to exp(−c−ε). Conversely among multisets of weight at most n only a vanishing fraction use fewer than (c−ε)/u_n hubs. Thus the construction itself attains asymptotic fraction exp(−c)=2^(−1/6) as ε decreases to zero.

### ONE-202 · Finite counts and remaining question

The menu lacks generating functions with this adjacent-pair cover statistic. Python 3 independent integer dynamic programming in compress.py and compress.log counts P₄, P₃ and the W+g≤n family at n=100,1000,3000,10000. The two states remember whether the last site began an unpaired group. At 10000 the ratios to the corresponding asymptotic estimates for P₄,P₃,P₃ are respectively 0.9900, 0.9919 and 0.8855, using the raw budget before reserving 16 rows. The exact limiting factor for all nonuniform menus is settled below in ONE-207. A useful sufficient step would be a bound forcing at least g−o(√n) rows beyond W for typical curvature vectors, or a construction that combines more changes of slope per extra row.

## ONE-203 · Sharp constant when the odd envelope uses component counts

Consider the subclass in which the doubled correction at every odd R equals

    max( b, max_S [ q(S) − R a(S) ] ),

where a(S) sums base lives on the deleted set S, q counts remaining components with at least three vertices and odd base mass, and b is the eventual constant correction. This condition can be checked by ONE-170–171. Each component-count term is always a lower bound by the deletion formula. The subclass includes the compressed construction, since deleting exactly the hubs with K>mR attains the correction at odd R. Among such menus, the largest common-tail family is asymptotic to

    2^(−1/6) P₃(n).

Thus ONE-199 attains the optimal constant throughout this subclass.

### ONE-204 · Competing deletions lose cardinality

At odd scales below the constant plateau (meaning the value is strictly above b), choose a maximizing deletion of largest cardinality. Between any two such scales R<R′, if the choices A,B differ, then |B|<|A|. This conclusion allows nonnested choices.

Write T=B∖A and Y=A∖B. A component after deleting A is touched if it meets T. There are at most |T| touched components. Restoring Y after deleting A∪B can give at most |Y| components containing a restored vertex. Every other component counted by q(B) is either a piece of a touched component after deleting T, or an untouched component with no edge to Y. The latter is also counted after deleting A∩B. Consequently

    q(B)−q(A∩B) ≤ q(A∪B)−q(A)+|T|+|Y|.

If T is nonempty, optimality at R′ gives a lower bound R′a(T) on the left. Maximal cardinality at R gives q(A∪B)−q(A)<R a(T). Thus 2|T|≤(R′−R)a(T)<|T|+|Y|. If T is empty the desired strict decrease is immediate for different choices.

### ONE-205 · Charging one row per group

Let m,W,g be as in ONE-199. For positive excess, use the chosen deletion A at R=1. Its intercept is at least b+2E₀+(E₀−E₁) by ONE-175, so

    n ≥ |A|+3q(A) ≥ |A|+W.

Take alternating positive curvature indices beginning with the leftmost of each run. Their number is g and they have pairwise distance at least two. At each selected h the active lines at j=h−1 and j=h+1 cannot agree, since convexity would then force equality along the line at j=h as well. These intervals have disjoint interiors. Assign cardinality zero to the plateau and note that a deletion on the strict excess has positive cardinality. ONE-204 therefore forces at least g drops from the initial size. This proves W+g≤n, also true for empty support. ONE-201 supplies the matching asymptotic upper bound.

### ONE-206 · Boundary of the argument

For general menus an isolated survivor contributes its base weight times R. The slope change from adding T to A need no longer equal that from adding T to A∩B. For example, on a three-vertex path with unit weights let A consist of one endpoint and T consist of the other, B=T. Adding T alone costs a unit of slope. Adding it to A creates an isolated middle vertex, costing zero net slope. This is a control on the additive proof step, independent of optimality. ONE-208–210 provide a general replacement for the cardinality argument.

## ONE-207 · The exact nonuniform constant

The open factor in ONE-202 is resolved for all separating binary pair menus. With the notation and explicit equivalents of ONE-198,

    M(n) ∼ 2^(−1/6) P₃(n),           M₁(n) ∼ P₄(n).

In ordinary terms, almost the entire counting problem reduces to paying one extra row for every adjacent pair of occupied part sizes, and one for every unpaired occupied size. The lower construction needs W+g+16 rows or fewer. Every realization needs at least W+g−O(1) rows. Here W and g are defined in ONE-199. The key is to count how many odd components the deleted vertices can still affect, allowing vertices to change from deleted to isolated or vice versa.

### ONE-208 · A potential for signed deletions

Work first with just the unreserved matching deficiency d at odd R. Write w for base mass. Use three states per vertex. The deleted set A has negative sign. The exposed set has positive sign and every neighbor of each exposed vertex must be deleted. Other vertices are neutral. Maximize

    R(w(exposed)−w(A)) + number of neutral components of odd mass.

This equals d by ONE-165 and ONE-171. Any singleton neutral component can be exposed at no loss. Break ties by maximizing the total number of signed vertices. Then no neutral singleton remains. Also every odd neutral component has at least three vertices, since an unequal pair could be signed by deleting the smaller and exposing the larger.

For each U⊆A let Q_A(A∖U) be the number of odd neutral components touching at least one vertex of A∖U by an edge. Define the integer

    p_R = min_{U⊆A} ( |U| + floor(Q_A(A∖U)/R) ).

It is between zero and |A|. We prove that at consecutive odd scales R,R′=R+2,

* p₃≤|A| when R=1,
* for R≥3 the potential never increases and strictly falls if the maximizing affine line changes.

Any tie choices as specified above work.

### ONE-209 · Comparing two signed optimizers

Use the following labels for the nine vertex classes, reading the old state by row and the new by column.

| | deleted | neutral | exposed |
|---|---|---|---|
| deleted | X | Y | F |
| neutral | T | L | H |
| exposed | K | J | I |

Thus A=X∪Y∪F and the new deletion is B=X∪T∪K. Write t for the number of old neutral components meeting T and y for the number of new neutral components meeting Y. Put

    D_T=w(T)−w(H),    Δ=w(F)−w(K),    D=D_T−Δ.

Each H has all neighbors in X∪T, hence lies in a touched old neutral component because it had a neutral neighbor. The analogous fact holds for J and Y. Within each touched old component C one could delete its T vertices and expose its H vertices, keeping the old signs elsewhere. Let q'_C count odd pieces left in C and D_C be the local contribution to D_T. By optimality and the tie rule,

    R D_C ≥ q'_C − 1_{w(C) odd} + 2.

Indeed the old and trial values have the same parity, and the trial has more signed vertices. In particular D_T≥t and Σ q'_C≤R D_T−t.

In the old solution unmark F and K, leaving them neutral. This is feasible since F can touch old exposed vertices only in K. Among old neutral components only touched ones can be joined by this operation, since F is newly exposed and K was exposed. Consequently RΔ≤t. In particular D≥0.

At the new scale compare B with the choice deleting X and exposing I alone. Any new neutral component missing Y contains only L vertices. If inside an untouched old component it persists under this comparison, since it has no edges to Y, K or F and no old neutral neighbor in T or H. Otherwise it is one of the pieces counted by q'_C. Hence

    R′ D ≤ y + Σ q'_C ≤ y+R D_T−t,
    2D ≤ y−t+RΔ ≤ y.

These comparisons use all neutral components when counting t,y, including the even ones.

### ONE-210 · Paying for new components

Fix U⊆A. Write Q=Q_A(A∖U), u=|U∩(Y∪F)|, and y₀ for the number among the y new components with no Y vertex in U. Then y₀≥y−u. Use U′=U∩X in the new potential and write Q′=Q_B(B∖U′).

In the old solution unmark F,K and also the Y and J vertices in those y₀ components. The remaining exposed vertices still have every neighbor deleted. In each selected component w(Y)−w(J) restricted to it is at least one, by the same local signed trial used in ONE-209 with the roles reversed. Thus the slope increases by at least y₀+Δ. Let Z count the untouched old odd components adjacent to the selected Y vertices. Only these and the t touched components can lose their old contribution. Therefore

    Z ≥ R(y₀+Δ)−t.

These Z components are counted in Q and merge into components meeting Y. Every new odd component counted in Q′ and missing Y either comes from a touched piece or is an untouched old component counted in Q outside Z. In the latter case it can touch a free deletion only in X∖U, since K was exposed and T would make it touched. Thus

    Q′ ≤ Q−Z + y + R D_T−t ≤ Q−R y₀+R D+y.
    Q ≥ Z ≥ R y₀−y+2D.

At R=1 choose U=A. Then Q=0, y≤u and Q′≤D+y≤3u/2. This gives p₃≤|A|.

For R≥3 take U minimizing the potential and k=floor(Q/R). If y=0 then D=0, and D≥t(1−1/R) forces t=0 and Δ=0. Both slopes are identical (Y,T,H,J are empty), so the active lines agree by optimality. Also Q′≤Q.

If y≥1 then k+u≥D by the second bound for Q, since Ry−y+2D≥RD. For y=1 one even has k+u≥1. Here D=0 forces t=Δ=0 and Z≥Ry₀. Now

    Q′ ≤ R(k+u+1−y+D)+y−1 < (R+2)(k+u).

For y=1 strictness follows from k+u≥1. For y≥2 use D≤y/2≤y−1 and (R−1)(y−1)>(R−2)D together with k+u≥D. Thus the new potential falls by at least one. This proves ONE-208.

### ONE-211 · From potential to entropy (finite question ONE-213)

Write A₁ for the initial deletion. The unreserved envelope changes active line at most |A₁|+1 times by ONE-208. The full correction in ONE-170 adds a constant floor, a triple line, and the individual surplus lines. Among the latter there are at most two relevant lines because their intercepts are one or two, so retain only the largest slope for each. Each added line can increase the number of active pieces on the sampled scales by at most two. Indeed its dominance region is an interval by convexity, and ties may be settled in favor of the added line. Thus the same disjoint-interval argument as ONE-205 gives g≤|A₁|+9.

If the initial unreserved line attains the full correction, its intercept is at least W/3 by ONE-175. Its odd components use at least three vertices each, so W+g≤n+9. Otherwise the initial winning intercept is at most three and W≤9 by the same slope argument. Then g≤1. Hence W+g≤n+9 for n≥9 in all cases. ONE-201 and the bounded-shift estimate of ONE-200 prove ONE-207. ONE-214–216 resolve the finite minimum as well.

### ONE-212 · Potential checks

The menu has no operation for this potential over tied deletion optima. Independent Python enumeration potential.py and potential.log uses all deletion masks with all available isolates exposed, then all free subsets of the chosen deletion. It checks 2130 consecutive odd comparisons through R=11 on 420 seeded graphs with 4…10 vertices and six weighted hub examples with 3…5 triangles. Eleven comparisons changed the selected line. This tests the inequalities on those cases. ONE-208–211 give the general proof including sign reversals.

## ONE-214 · Exact finite inverse for arbitrary base lives

The additive gap in ONE-213 closes. For every **nonzero** finite nonnegative integer curvature vector, the minimum possible number of rows among separating binary pair menus with arbitrary positive integral base lives is exactly

    n_min = W + g − 1,
    W = Σ_{h≥1}(6h+3)m_h,
    g = Σ_{runs of occupied indices} ⌈run length / 2⌉.

Here n_min refers to n≥9. The smaller dimensions are treated below. For all n≥9 the maximum family sharing eventual prices is **exactly**

    M(n) = #{ m : W+g ≤ n+1 }.

Every vector in this set, including zero, can use the very same eventual price **14nR−1** for both parities. This sharpens ONE-207 and establishes an exact inverse for curvature independently of the uniform inverse in ONE-181. Here W uses 6h+3 per copy as in ONE-199. The uniform criterion in ONE-181 uses 6h+4 per copy. The graph and the base vector can both vary. The constructed menus need no inputs besides binary pair tests.

### ONE-215 · Two sharpenings in the lower bound

First, at R=1 in ONE-210, the witness U=A gives Q′≤3u/2, so if u>0 then p₃<|A|. If u=0 then Y and F are empty, y=0, Δ≤0 and D=0. Thus T,K are also empty and the signed sets agree. Hence the entire sequence of unreserved maximizers changes line at most |A₁| times including the first transition.

Second, at odd R≥3 the full correction can strictly exceed the eventual line **only** via the unreserved deficiency. Indeed every other line has intercept at most three, and at strictly smaller slope loses at least R. If the initial unreserved line also attains the full correction, follow unreserved lines at every strict excess, then switch once to the eventual line. The disjoint intervals of ONE-205 then show g≤|A₁|+1. Since W≤3q(A₁) as in ONE-211, n≥W+g−1. If the initial correction instead requires a different term, W≤9 by ONE-211, so a nonzero vector must have one part of index one. This also fits whenever n≥9.

### ONE-216 · Replacing the last hub by the three largest rows

Group parts left to right as in ONE-199. For each group except the last use exactly that construction with one hub. Write m for the total multiplicity of the last group, K for its sum of 2h+1 over all copies. Allocate K disjoint cliques initially of size three for it, with **no hub**. This saves one row. They contribute K unmatched copies at odd R and none at even R, assuming each has odd mass and is balanced. The three-largest-rows term of ONE-170 supplies the missing threshold mR.

Here is an explicit way to do this for any n≥W+g−1. Use base sizes

    (5n,5n,1),   (4n,4n,1)

on the first two of these K cliques. Enlarge the third by every padding row. Keep the fourth through Kth triangles at unit sizes. Let L denote the mass of all rows outside the first three cliques, including earlier hub groups. Set the mass of the third clique to

    z = 10n−2−m−L,

distributed as evenly as possible over its vertices. Indeed K≥3, m≤n/9, L≤10n/9 since each earlier hub has one life per at least nine triangle rows in its group. Thus z exceeds n, and z<10n. Its vertices have positive sizes at most 4n and no vertex exceeds half its mass. Also z is odd since L has parity K−3 and K≡m mod 2. The prescribed cliques therefore have the required matching behavior by ONE-172.

The total base mass is 28n−m and the largest triple sums to 14n with just two maximum rows. All individual surpluses are nonpositive. At even R the triple correction mR dominates the floor and matching terms. At odd R the floor is 2+(mR mod 2)≤K. Write D for the unmatched copies from all earlier hub groups. The doubled correction is

    max(mR, K+D) = mR + (K−mR)₊ + D.

For if D>0 the earlier group still active has its crossing at a smaller scale than K/m. By ONE-199 the last two summands give precisely 2E_j. This proves the claimed common tail and realizes every specified curvature. For the zero vector use the complete graph with base sizes 5n,5n,4n and all others one. Its triple dominates throughout, again giving 14nR−1. This proves the exact count by injectivity of second differences. For n≤5 only zero occurs, and for 6≤n≤8 the only additional possibility is one part at index one by ONE-171–172. Thus when minimizing over *all* dimensions, this one vector alone has a smaller minimum, six.

### ONE-217 · Exact enumeration

The installed table solver has no inverse compiler from curvature to weighted menus. Python 3 independent arithmetic check optimal.py and optimal.log enumerates the 1112 nonempty vectors of W≤121. For each it tests the third-clique constraints, mass and price expressions at minimum size, one row larger and twice minimum, through R=2 max(h)+5. These are checks of the formulas, with pairing existence proved above. In particular M(100)=432 including zero, versus 396 before the one-row improvement in compress.log at budget 100. The same two-state DP with budget n+1 now computes M exactly for every n≥9.

### ONE-218 · Lean checks for the exact inverse

Run ../../../prep/lean-check Potential.lean > Potential.log 2>&1 in this peer directory. The earlier incorrect relative path did not invoke Lean (Potential_path.log). The corrected run imports LMRH and checks SignedPrice.strictStep, firstStep and lastGroup. The first takes the integer inequalities from ONE-209–210 with y≥1, R≥3, D_T=D+Δ≥t and the two required sides of the floor bounds, and yields k′<k+u. The second checks the initial strict decrease for u>0 in ONE-215. The last checks the final maximum identity of ONE-216. All three axiom reports list propext, Classical.choice and Quot.sound. These are the integer arithmetic steps. The signed graph comparisons, construction and counting arguments are proved in the text.

## ONE-219 · All the leading information fits in one fixed observation table

Let M_fixed(n) count the largest number of distinct price histories with a common eventual law, now requiring the **very same binary pair probes on the same rows**. Only the individual base allowances may change. Then

    log M_fixed(n) = π√n/3 + O(n^(1/4)).

Even the total base mass can be identical throughout the family. Thus the leading entropy of ONE-174 can be stored in the distribution of the error allowances alone.

### ONE-220 · Fixed nested neighborhoods

Let B=⌈n^(1/4)⌉. Use as many consecutive blocks of B disjoint triangles plus a hub and its private leaf as fit in n−16 rows, say l blocks. The leaf touches only the hub. Each hub touches one designated vertex of **every** triangle in its own and every later block. Include one pair probe per edge. The remaining rows form the four padding triangles and clique of ONE-199. All incidences distinguish vertices.

Allow every curvature vector with W≤n−30n^(3/4) for sufficiently large n. Make one group for each distinct index h, in decreasing order. Its multiplicity m requires K=(2h+1)m triangles. Assign ⌈K/B⌉ consecutive blocks to this group, using the first K triangles for the group. The unused triangles, including those in leftover blocks, are padding. There are at most √n distinct h by the weight constraint. Hence fewer than B√n triangle slots are lost to rounding inside groups (zero for the empty list). The block hardware has 3Bl≥n−16−(3B+2)−2l rows in triangles, enough since l≤n/(3B). This proves fit.

Set all private leaves to base one and all hubs to one except that the first hub in each group receives m additional units. Group triangles have base sizes (1,1,1), unused triangles (2,1,1). Match each leaf fully, canceling the one base unit on its hub. The remaining hubs can implement ONE-199 independently, with the additional cross edges unused.

For sharpness at odd R take the prefix of groups with 2h+1>R. Delete every hub in their blocks. Their private leaves become isolates, canceling the one-unit part in the deletion cost. Group triangles in the prefix all become separate odd components since later hubs cannot touch earlier blocks. Thus the unreserved deficiency on the hardware is at least Σ(K−mR) over that prefix. The independent matchings attain this, and are perfect at even R. This proves that no use of cross edges improves the matching bill.

To equalize base mass, begin with the padding sizes of ONE-199. Total mass is even by group parity. It is at most n+n/9+n/3+3 since unused triangles each add one, and at least n. Add pairs to the four padding triangles as there to reach 2n. The largest size is at most max(1+n/9,2+⌈n/4⌉), and individual surpluses are nonpositive since every hub has at least its own group's triangles or its leaf to balance it. Therefore ONE-170 gives exactly the common price nR with addition E_j at odd scales. Every vector is recovered from prices. Apply ONE-200 to P₃(⌊n−30n^(3/4)⌋) and the upper bound of ONE-198 to finish ONE-219.

### ONE-221 · A small fixed-table check

Already on nine rows the entire maximum M(9)=2 can use a single menu. Take three disjoint triangles and base sizes (4,3,2), (u,u,1), (1,1,1) with u=1 or 2. Their total is 13+2u, largest triple nine, correction max((5−2u)R,3) at odd R and (5−2u)R at even R. Hence both bills equal 9R−1 except that u=2 adds one at R=1. This small example varies total mass. The large construction fixes it.

Run smallinverse.py as in ONE-002. SAMcalc 3.5.0 adaptive and verify at R=1 with initial mismatch counts four minus the base sizes and budget three give 8 True and 9 True respectively in smallinverse.log. The menu and base vectors are printed there.

### ONE-222 · The reconstruction costs persist even with the table disclosed

In ONE-186 and ONE-192 the optimal leading constants are unchanged if the observer knows the entire observation table and the total base mass, with arbitrary integral individual base lives still unknown. Take the worst case over such disclosed inputs. The lower bound games in ONE-189 and ONE-194 use strict slack from fixed ε>0, so all their vectors fit ONE-220 on the very same table with mass 2n for sufficiently large n. The growing-f baseline of ONE-196 also fits after reducing its size by a factor tending to one, for example using k=floor(√((n−40n^(3/4))/3)) for the ONE-179 baseline. Upper bounds apply unchanged by ignoring the additional information.

Likewise the worst fixed schedule with f substitutions needs asymptotically (2f+1)n/12 queries, even under this disclosure. Each isolated switch of ONE-179 with 12j+8≤n−30n^(3/4) fits separately in this shared family and forces 2f+1 probes there. Repeat the upper schedule of ONE-179 and take majorities. These statements use the unknown profile of base lives as the source of uncertainty, while the supplied eventual law and the cost of each request remain unchanged.

### ONE-223 · Additional retained boundary search for ONE-056

The original cases.py tests the same one-life boundary with a different grid and the star as benchmark. Run python3 -B cases.py for cases.log. Among 643,500 tuples (sorted price quadruples 1…10, first two lives 1…15, third one, fourth 2…5), it found no case in which the negative child allows omission and the third query beats the root star under the candidate child recurrence. Its literal return is none. The separate frontier.py comparison tests the full recurrence on its own grid. ONE-057 supplies the general optimal policy.

### ONE-224 · Closeout replay of decision and proof logs

From this directory run bash replay.sh and bash replay_tables.sh. Their outputs replay.log and replay_tables.log record 18 and 14 byte-identical comparisons respectively. Each Python invocation uses the installed samcalc3_5 directory on PYTHONPATH and the -B option. The selection includes the weighted sensitive-source check, the singleton boundary grids, graph price and ray checks, the spectrum test, both coefficient counts, the finite adversary verifier, certificate and potential checks, and the 9-row example. It also includes nine Lean sources. Prune and Unit_base were checked additionally by running the following in Bash, as recorded in replay_extra.log.

    set -eo pipefail
    for f in Prune Unit_base; do
      ../../../prep/lean-check "$f.lean" 2>&1 | cmp - "$f.log"
      echo "$f match"
    done

These comparisons test repeatability of the recorded outputs. The mathematical assertions checked by each source are specified at the corresponding result and in LEAN_INDEX.md. ONE_RETAIN remains FAILED, and retained.json contains no control_outcome field.

### ONE-225 · Replay of the failed edge test

Run bash replay_other.sh > replay_other.log 2>&1. Of 27 additional comparisons, 26 succeeded directly. The line “pairedge DIFFERENCE” comes from the shell's pipefail option. The source deliberately tests the edge-only hypothesis of ONE-122, so its process exits with status one at that counterexample. The output comparator exits zero. To distinguish the statuses, use the PYTHONPATH of ONE-002 and run in Bash without errexit

    python3 -B pairedge.py 2>pairedge_replay.err | cmp - pairedge.log
    echo "${PIPESTATUS[@]}" >pairedge_replay.status

The return pair is 1 0. The assertion in pairedge_replay.err gives target 2, both edge values 3. The corrected pairstrong replay matches. Across ONE-224 and ONE-225 all 61 selected stdout or combined logs reproduce, including this failed hypothesis. This comparison used local sources and no new native task.

### Closing synthesis

The first observer can compute a strategy from remaining lives. For pair probes, the price itself can be computed by matching those lives. The second observer sees only prices and can reconstruct the integer curvature, enumerate possible histories, or compile one back to a table. A single published table can still hide the full leading amount of information in how its lives are distributed.

The strongest finite result is ONE-214. ONE-222 explains why publishing the table need not reduce the leading cost of learning the history. The arithmetic of the decisive bound is checked in ONE-218. The graph argument is in ONE-208–211 and ONE-215. For implementation the first useful operations are the one-call matching reduction in ONE-170 and the inverse compiler in ONE-216. The earlier general algorithms continue to apply to larger probe supports and grouped targets under their stated hypotheses.

The singleton offset question in ONE-063 was resolved in DRX-000120/FOUR-038–039 using ONE-059–062. The unrestricted signed comparison in ONE-139 remains open with further finite evidence in DRX-000120/TWO-066, ../TWO/REPORT.md and ../TWO/extras.log. The open entries at ONE-202 and ONE-213 are historical stages resolved here by ONE-207 and ONE-214.
