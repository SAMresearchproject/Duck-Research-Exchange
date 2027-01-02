# FOUR · How much information does a strategy remember?

**Exact binary capacity (FOUR-130,134).** For every positive integer b and T≥1025b questions, the largest recoverable population with at most b false replies and unrestricted binary subset questions is the integer transcript bound or exactly one less. A scalar recursion on binomial coefficients decides which. See exactsparse.md for the recursion and explicit.md for the finite induction, both reproduced below.

An identity is one row of a table. A binary question asks whether the row belongs to a chosen subset. An adaptive strategy may choose the next subset after seeing the previous replies. For a fixed row, choosing the positions of up to b false replies specifies the whole answer string, called a transcript. Different choices give different transcripts, and exact recovery requires disjoint transcript sets for different rows. With T questions the resulting counting bound is

    W = Σ_{j=0}^b binom(T,j),    A = floor(2^T/W).

What can prevent all A rows from fitting? Each branch must have room for a whole number of rows at each error allowance. That arithmetic can force a difference between the unused spaces in the two branches. Following the branch with less space for just b steps computes a required reserve L. The exact capacity in the stated range is A when 2^T−A W≥L and A−1 otherwise. The proof constructs a strategy that needs no additional reserve after this prefix.

For example, with two false replies in 2507 questions, counting possible transcripts leaves 1374 spare words. The first split can be even. On the second, the two child slacks must differ by at least 2505 in the tighter branch. That requires 5010 spare words at the root, so one identity has to go. With two false replies in 2920 questions, the corresponding split fits by just 36 words. The deciding computation uses only a small remainder even when the population has billions of digits. FOUR-163–166 give the algorithm, examples and an executable decoder. FOUR-167 reports the Lean checks of the arithmetic.

**Arithmetic information (FOUR-136,145–146).** The b split decisions in the prefix encode exactly a low-bit residue of the population. For power-of-two b, every count from one to b bits occurs as question length varies, with mean loss tending to one bit. The fraction of lengths carrying at most k bits is k/(b·2^(b−k)). See bitprefix.md and spectrum.md below.

The calculation itself is an observation. At each split the two branches may have to carry unequal slack. Recording whether they differ gives a binary string. As the initial population varies, that string determines exactly its residue modulo a power of two. For each budget b, FOUR-148 computes the complete distribution of how many bits have been learned at every step, over question lengths T. At b=64 only 2017 such histories occur.

**Information loss and binary addition (FOUR-155–162).** The mean number of lost bits differs from the number of ones in b by a bounded amount. More precisely, the loss tracks the number of carries in adding b to independent fair bits. If b has increasingly many separate runs of ones, the centered and scaled loss approaches a normal distribution. With a bounded number of runs, groups of nearby bit changes give the discrete limit laws. Here the distribution is over T. No randomness assumption about the sphere floor is used.

**Sharp binary capacity (FOUR-120–123).** Write N(K) for the largest population recoverable for every b with 3b+K questions, allowing the strategy to depend on b. The transcript counting bound is asymptotically attainable with relative error O(log K/K) by FOUR-122. With p=φ^(−2)/2 and C=(1−φ^(−3))√(2πp(1−p)/(1−3p)), the capacity is asymptotic to C√K φ^K. Here φ=(1+√5)/2. The strategy keeps adjusting the available counts while one identity leads. See sharp.md, interpolate.md and critical.md below for the sharp estimate and the single-budget transition.

FOUR-117–119 explain the Fibonacci word count behind this strategy. FOUR-113 gives exact prices through 64 identities. For example, 29 through 50 identities each require exactly 3b+6 questions for every b≥1. Even a single additional identity raises that price by one.

**Three independent price records (FOUR-102).** A single binary table can store three arbitrary q-bit strings in its adaptive, fixed and one-erasure fixed bills. With either dimension as small as logarithmic the table needs only Θ(q) binary entries. Exactly 2q paired price quotes recover the three strings. The construction is in compactguard.md and the corresponding section below.

**Hidden information (FOUR-093–098).** Two observation tables can agree on every ordinary optimal price, both adaptive and fixed, while hiding an arbitrary q-bit record. Allowing one visibly erased answer reveals one bit per fixed-price quote. This takes O(log q) identities and O(q/log q) sensors, optimal in order for both identity count and total binary storage. See even.md below for the proof and two tested complementary records.

**Price learning (FOUR-083–088).** A reconstruction strategy can have a price that looks affine at every error budget except one. Even the entire adaptive price function can be identical across these examples. If the truthful fixed price is at most S, deciding whether the fixed bill is affine, or learning it completely from exact quotes, takes 2^(2^Θ(S)) queries in the worst case. The lower bound allows queries at arbitrarily large budgets. The upper bound comes from an explicit finite horizon for every binary table. See oracle.md and the concluding price-learning sections.

**Storage theorem (FOUR-063–065).** A single binary observation table can store two independently chosen periodic records in its optimal reconstruction prices. For periods p,q≥2, choose one or two freely at every nonzero adaptive residue and at every fixed residue, taking zero at adaptive residue zero. After subtracting the respective affine baselines, the exact prices reveal these choices at (b+1) mod p and b mod q. The table needs only O(√p+√q) identities and sensors. Its worst-case storage order Θ(p+q) binary entries is optimal by counting. The construction and proof appear in square.md and below, building on FOUR-047,056,062.

## Reading and replay guide

The sections use stable result numbers and are grouped by topic. For the exact sparse theorem read FOUR-130 through its one-row lemma, then FOUR-134–136 and FOUR-163–167. The weaker sufficient ranges of FOUR-129–133 retain the route to the finite result. For the other binary regimes start at FOUR-107 for the game and FOUR-120 for the sharp limit. For the inverse problem, FOUR-001–010 design what is visible, FOUR-011–039 study cost as histories accumulate, and FOUR-040–106 design information stored in prices. The first construction below gives a short example of how changing the available observations relocates a periodic record.

All unqualified FOUR IDs belong to DRX-000120. Evidence paths are relative to peers/FOUR. The companion RESULTS_INDEX.md lists the results and controls, CONNECTIONS.md links the derivations, LEAN_INDEX.md records the formal scope and UPDATE_INDEX.md lists instrument improvements. The calculations use SAMcalc 3.5.0 with PYTHONPATH=$PROJECT/samcalc3_5 and python3 -B unless specified otherwise. Duck 2.3.5 core 0.11.3 supplied the native menu and returns. The native tasks in FOUR-002,006,018 had four completed returns and one admission rejection. No native task declared a control, so there is no control_outcome to report. The mathematical counterexamples and search caps are labeled separately.

**With only binary observations and full identity reconstruction, the cost of feedback can carry an arithmetic record.** Two constructions put the same exponentially long cycle into opposite parts of the price table. In one, adaptive cost cycles around an integer slope while fixed cost is exactly affine. In the other, fixed cost cycles while adaptive cost is exactly affine. The hidden incidence structure is the same. What changes is how identities are represented to the observer.

| Binary representation | Adaptive cost | Fixed cost |
|---|---|---|
| Private copies | τ(R)+9R−1 | (2N+8)(2R−1) |
| Address and payload | (t+2)R−1 | t(2R−1)+τ(2R−1) |

Here R=b+1 with b false replies, N=6m−5 points, t=ceil(log₂ N), and τ(h)=2mh+Eₘ(h) from FOUR-043. For m≥3 the least correction periods in the first and second rows are respectively 2^(m−1) and 2^(m−2). Thus allowing the next question to depend on the answers can introduce or eliminate the cycle. The adaptive price is still at most the fixed price in both cases.

## FOUR-047 · Compiling a multicover into binary identification

Take a finite core of distinct nonzero binary rows, one all-zero anchor and h new rows called guards, each detected by a private singleton sensor. Core sensors are zero on the anchor and guards. Let d≥1 bound the number of core rows positive on any query, and let τ(R) be the minimum multiset covering each core row with at least R positives. If h≥d−1 then the exact unit-price adaptive cost to identify every row is

    τ(R)+(h+1)R−1.

The all-zero lower bound of FOUR-040 applies to the anchor with multicover size τ(R)+hR. For the upper bound ask a minimum core cover first, then R planned singleton tests per guard, repeating each query until zero. Stop this phase on the R-th positive. If all scheduled zeros arrive first only the anchor survives. If the R-th positive arrives during the guard phase, core rows have died. Each surviving guard then has lives at most the number of corresponding zeros outstanding. Thus the total remaining lives fit in the outstanding schedule length, and one fewer query suffices.

If the R-th positive arrives during core work, guards have died. Let u be the number of core zeros still outstanding. Each core row has at most as many lives as positive replies on queries containing that row, giving total lives at most dR. Each also has at most as many lives as the number of remaining covering occurrences, giving total at most du. Hence

    total lives ≤ d min(R,u) ≤ u+(d−1)R ≤ u+hR.

The remaining schedule length again pays for identification, with one reading saved. Distinct rows guarantee an informative test whenever two survive. The guard price is exact, not an assumed allowance for the algorithm.

The universal count d−1 is sharp. On d core rows allow the full core test and all singleton tests. Restrict to the anchor and core. Every nonconstant test singles out one member, so the price is (d+1)R−1 by the singleton adversary. If h<d−1 this exceeds the anchor prediction. In fact the exact price for this example is max(d+1,h+2)R−1 by adding guards up to d−1 for the upper bound and using the two lower bounds. For d=1 the claim simply uses zero guards. If the input hypergraph has repeated incidence rows, singleton queries can separate them without changing the multicover number because they are dominated by existing covering sets.

For the combined chains in FOUR-043 the core has distinct nonzero rows. Each pair of rows at a level differs in the following probe, the terminal row uses just the last two, and chains have disjoint sensors. Two guards suffice. Thus a binary identity table on just 6m−2 sources realizes the adaptive price (2m+3)R−1+Eₘ(R).

## FOUR-048 · Private copies put the cycle only in the adaptive price

Start with any coverable N-point system, every set of size ≤3. Replace each point by three rows with that point's incidence readings. Give the three copies private two-bit labels 01,10,11 in two columns reserved to that point, zero elsewhere. Add an anchor and eight guards. The core queries have size at most nine. The private bits do not change τ: any use can be replaced by an incidence probe covering the entire corresponding triple. Thus FOUR-047 gives τ(R)+9R−1.

Every private bit is forced 2R−1 times in a fixed schedule by two copies differing only there. The guards force the same multiplicity for their singleton columns against the anchor. Those columns alone distinguish all identities, so the fixed price is exactly (2N+8)(2R−1). Substituting the chain system gives the first row above.

## FOUR-049 · Addresses put the cycle only in the fixed price

Number the N points from 0 through N−1, N≥2, using t binary address bits. Give each address a blank row with all payload bits zero and a second row with the point's incidence vector as payload. All tests read one bit. A fixed schedule must repeat each address bit 2R−1 times by comparing blank address zero with its unit neighbors. Within each address distinguishing its two rows costs a (2R−1)-cover on the payload. Together these suffice.

Adaptively, resolve the t address bits in order. Once known, one payload bit suffices as the last logical question. With r lives left vote until one answer reaches r, then deduct the number of dissenting replies from r. The chosen answer is correct because at most r−1 further errors were possible. Across t+1 stages the winning votes cost at most (t+1)R, and all dissent at most R−1. The matching lower bound restricts to the blank zero row, its t blank unit neighbors, and its payload twin. Every informative probe singles out one of the t+1 noncentral rows. A negative path must charge every such neighbor R times. Just before the last one's last charge, force R−1 positive answers on tests isolating that neighbor while keeping all other replies negative. The anchor and that neighbor both survive until another distinction. This gives (t+2)R−1 exactly. The argument also applies to other nonzero payload systems.

## FOUR-050 · Binary policy verification

Under the SAMcalc 3.5.0 path used below run python3 -B binary.py > binary.log and python3 -B dual.py > dual.log. coverlib.py contains the covering and policy functions from compile_names.py without its execution loop. The run uses the same ObservationPlan state transition and verify route as FOUR-046. binary.pkl.gz and dual.pkl.gz retain exact tables, plans and schedules. Verification certifies attainable prices. The formulas give the matching lower bounds.

* binary.log contains nine verified chain policies, including m=12,R=3 with 70 sources, 72 sensors, cost 81 and 1151 reachable states. Three small cases at m=2 also match direct adaptive optimum search. The 36 tests of the sharp guard example from d=2 through 5, h=0 through d and R=1,2 all match and verify.
* dual.log checks both policies on each of ten tables. For m=8,R=3, private copies have 138 sources and adaptive/fixed costs 75/470. The address table has 86 sources and costs 23/114. Every verification returned True. These finite cases exercise the compiler. The exact cycles arise from the incidence recurrence below.

## The cost of reconstruction can itself be decoded

An observer pays a predictable leading price to identify a source despite false answers. **The remaining integer correction can carry a complete arithmetic record.** In the family below each question has at most four possible answers. As the number of sites grows, the correction repeats over an exponentially long cycle, even though the leading coefficient is an integer. Each additional level records one more binary digit in base −2. This is a different regime from the weighted singleton tables of FOUR-039, whose correction eventually becomes constant.

## FOUR-040 · Full identification from a covering problem

Take an anchor and a finite collection of other identities. A unit-price query names the actual identity if it belongs to a specified set and returns zero otherwise. Assume every nonanchor is covered. Let R=b+1 where b is the number of allowed false replies. Let τ(h) be the minimum multiset size covering every nonanchor h times. Then

    adaptive identification price = τ(R)+R−1,
    fixed identification price    = τ(2R−1).

The fixed requirement against the anchor is necessary and sufficient because a query naming one identity separates it from every other. The adaptive lower bound is the exceptional-source argument of 120/THREE-035 (../THREE/REPORT.md). Follow the zero branch through τ(R)−1 queries. Some identity still has a life. Imitate it thereafter. The anchor can survive another R−1 replies so a further R queries are necessary.

For the matching full identification strategy, work through an optimal R-cover. Repeat each entry until it yields zero, unless the R-th nonzero reply arrives first. Completing the cover identifies the anchor. Otherwise the anchor has died. If u cover entries still need zero replies, the number paid is τ(R)−u+R. Each identity i was named hᵢ times, with Σhᵢ=R. It suffered R−hᵢ nonzero mismatches and at least max(0,R−u) zero mismatches. Its remaining lives are at most

    max(0,hᵢ−max(0,R−u)) ≤ hᵢ u/R.

Thus total lives are at most u. Any test distinguishing two survivors spends at least one life on every reply, so at most u−1 further questions suffice. In particular this construction adds no worst-case cost for distinguishing every nonanchor from every other instead of merely testing for the anchor.

## FOUR-041 · Arbitrary periods with integer leading price

Take d disjoint groups each of d+1 nonanchors. In each group allow the sets missing one member of that group, with no outside elements. Each query covers d. Per group the optimum for h-fold coverage is h+ceil(h/d), by total coverage and distributing the omissions as evenly as possible. Hence the adaptive price is

    (d+2)R−1 + [d ceil(R/d)−R].

Its correction has least period d because it vanishes exactly at multiples of d. The next construction achieves long periods with a bounded answer alphabet.

## FOUR-042 · A chain with four replies per query

Make 2m queries with multiplicities xᵢ,yᵢ for i=1,…,m. Specify the covered identities by their incidence inequalities, one identity for each left side.

    xₘ+yₘ ≥ R,
    xᵢ+yᵢ+xᵢ₊₁ ≥ R,   xᵢ+yᵢ+yᵢ₊₁ ≥ R   (1≤i<m).

Each query names at most three identities, with zero as the other response. The table including the anchor has 2m sources. The first two query columns are identical and one may be dropped. Let Tₘ(R) be the optimum multicover size. Define

    u₀=R,    uⱼ₊₁=R−floor(uⱼ/2),    Tₘ(R)=Σ_{0≤j<m} uⱼ.

To justify the last identity, fix totals xᵢ+yᵢ. Splitting evenly maximizes their minimum and never harms a constraint. Begin at the last total, reducing it to R. Each unit removed requires increasing the preceding total by at most one, which cannot hurt earlier constraints. Proceed backwards, reducing each current total to the least feasible value given the next. This never raises cost and yields exactly the stated recurrence. The slope of Tₘ is aₘ=m−aₘ₋₁/2 with a₁=1, obtained by summing the linearized recurrence. Its reduced denominator is 2^(m−1) by odd numerators. The cost correction has this exact period: shifting R by that denominator changes each uⱼ by its unrounded slope times the denominator, an integer even until the last level. A smaller period would force a smaller denominator by integrality.

## FOUR-043 · Integer slope, exponential period, exact frequency law

Use disjoint chains of lengths m,m,m−1 with a shared anchor, m≥2. There are 6m−4 sources, 6m−2 listed sensors and at most four answers per sensor. Let eⱼ=uⱼ mod 2 and Eₘ(R)=Σ_{0≤j<m−1} eⱼ. From 2uⱼ₊₁+uⱼ=2R+eⱼ we get

    2Tₘ(R)+Tₘ₋₁(R)=2mR+Eₘ(R).
    C_adaptive(R)=(2m+1)R−1+Eₘ(R).
    C_fixed(R)=2m(2R−1)+Eₘ(2R−1).

Thus the leading price has no fractional part. Yet the adaptive excess above (2m+1)R−1 has least period 2^(m−1). Over one cycle its value k occurs exactly C(m−1,k) times. The fixed excess has distribution one plus a binomial count on m−2 bits and least period 2^(m−2). This follows from the decoder below since odd arguments have first digit one. The arithmetic effect appears in the optimum cost itself, independently of which optimal policy realizes it.

## FOUR-044 · Reading the record back

Let L=m−1. Multiply eⱼ=uⱼ+2uⱼ₊₁−2R by (−2)^j and telescope. This gives the inverse

    R ≡ 3 Σ_{j=0}^{L−1} eⱼ (−2)^j   modulo 2^L.

The remainder modulo 2^L determines all L digits, since increasing R by 2^L preserves them by the recurrence. The inverse shows that these digits run through every binary string once. Equivalently, they are the base −2 digits of R/3 modulo 2^L, where 3 is invertible. The zero correction occurs exactly at residue zero. This establishes both the period and the frequency counts above.

The individual correction Eₘ reveals the digit sum. The nested corrections E₂,…,Eₘ give all digits by successive differences, starting from E₁=0. Each correction column is necessary: exchanging adjacent 01 and 10 changes just the intermediate partial sum, and toggling the last digit changes only the last sum. This is a reconstruction statement for the correction sequence. Computing an excess from raw cost by subtracting its baseline presupposes that baseline.

## FOUR-045 · Instrument evidence and limits

From this directory export PYTHONPATH=$PROJECT/samcalc3_5. Use python3 -B on names.py, combo.py and bill.py, redirecting to names.log, combo.log and bill.log respectively. SAMcalc 3.5.0 ObservationPlan.adaptive, fixed, verify and minimal_sets test the constructions. Python constructs incidence operands and checks the derived recurrences, period counts and inverse residue identities. The menu has no parameterized hypergraph design or negabinary price decoder.

* names.pkl.gz retains 17 successful adaptive plans and inputs for single chains and missing-one groups. names.log also checks chain denominators through m=15.
* combo.pkl.gz retains 10 verified fixed and adaptive plans for combined chains. At m=2,R=1,2,3 the adaptive prices are 5,9,15 and fixed prices 5,13,21. At m=3,R=1,2 the respective values are 8,14 and 8,19. Both m=3,R=3 searches reached the chosen 80000-state ceiling. These are search limits, with no engine control declaration. combo.log checks the arithmetic through m=16.
* bill.log records the full correction histogram by level through m=16, where all 32768 residues were checked. At m=8 the SAMcalc minimal_sets return is ((0,1,2,3,4,5,6),) on the 128 rows. This independently tests the joint necessity of every correction column.

## FOUR-046 · Closing the search-limit case by compiling a strategy

The m=3,R=3 full search in FOUR-045 reached its chosen 80000-state ceiling. A direct construction needs only **189 reachable policy states**. The incidence recurrence supplies the query multiplicities. compile_names.py implements FOUR-040 on the SAMcalc state representation, skipping tests constant on the surviving rows. While the anchor survives such a test would give zero on every live identity, so dropping its planned zero requires no physical reading. After anchor elimination choose any informative test. Where a residual state admits more than one continuation, keep a lower-cost one, then recompute the reachable DAG costs. SAMcalc ObservationPlan.verify checks the resulting policy and the fixed multiset against the full table. Attainability is checked by verification, optimality by FOUR-040 and FOUR-042.

Run python3 -B compile_names.py > compiled.log under the same PYTHONPATH. compiled.pkl.gz retains m,R, incidence sets, zero schedule, adaptive DAG and fixed plan. All six verifications returned True.

| m | R | adaptive states | adaptive cost | fixed cost |
|---|---|---|---|---|
| 3 | 3 | 189 | 21 | 32 |
| 4 | 3 | 282 | 27 | 42 |
| 5 | 3 | 375 | 33 | 53 |

## What does a false observation cost?

## FOUR-019 · A universal price for adaptive observation

**For every fixed finite separating binary table, the optimal adaptive price against b false replies is Wb+O(1).** The coefficient W is computed directly from the table without building any decision tree. It can be fractional. It answers how costly it is to protect a reconstructed identity as the permitted corruption increases. The same table gives both the adversary's strategy and a finite library of response blocks for the observer.

Let there be n≥3 possible identities, all required to be distinguished, with repeatable unit-price deterministic binary queries. For query j let Aⱼ and Bⱼ be the two sets of identities. Give each identity a weight between zero and one. Impose one condition per query. At least one side has total weight at most one. Then

    W = max Σᵢ wᵢ subject to 0≤wᵢ≤1, min(w(Aⱼ),w(Bⱼ))≤1 for every j.

Equivalently choose one side per query to constrain, solve the resulting rational linear program and maximize across orientations. The table is fixed while b varies. Constants can depend on the table. Three unit masses always work, so 3≤W≤n. One identity needs no queries, two need 2b+1.

### Lower bound and finishing rule

A survivor with c disagreements has r=b+1−c lives. At each step answer to charge a side of weight at most one. The sum of weighted positive lives falls by at most one. Continue while the proposed answer leaves at least two survivors. Just before a proposed jump to at most one, all but a possible survivor would lose their last life, so those eliminated sources together have weight at most one. If R is the largest current life count, total weighted lives are therefore at most R+1. Restrict to a source with R lives and any other live source. Their remaining worst price is at least R since the adversary can keep both possible for R−1 more queries by always mimicking the other source. The total price is at least W(b+1)−1. A finite correct policy must reach such a proposed jump, since it cannot stop with two possible identities.

Conversely, any informative query on surviving sources decreases the sum of unweighted lives by at least one, so that sum minus one always suffices.

### Upper bound by fractional triples and finite blocks

Let X be the polytope of vectors x with entries in [0,1] summing to W. Its vertices consist of floor(W) ones and at most one fractional remainder (two fractional coordinates would allow opposite perturbations). These vectors take the role of the triples in FOUR-018.

For any chosen orientation of replies, let Dⱼ be the side disagreeing with the selected reply to j. There is a finite nonempty block of queries such that every x in X incurs total disagreement mass at least the block length if all replies follow the orientation. Indeed

    min over x in X of maxⱼ x(Dⱼ) ≥ 1.

Otherwise every bound has slack and some coordinate can be increased, contradicting maximality of W. When W=n use a nonconstant query. Finite minimax on the vertices gives a probability mixture of queries achieving at least one against every vertex. A rational mixture exists by rational linear constraints. Clear its denominators to obtain the block. Take L₀ to be the maximum chosen length over finitely many orientations.

Weight each vertex by q raised to x·c, with c the vector of cumulative disagreement counts including eliminated identities and q rational just below one. Normalize and take the mean vector. If a query has both mean side masses at least 5/4, ask it alone. Otherwise every query has a unique light side below 5/4. Use the block for the orientation charging these light sides. All prescribed replies charge every vertex at least the length L. Each reversed reply increases expected charge by at least W−5/2≥1/2. Thus for Y equal to total vertex charge minus L, either Y≥0 pointwise or E Y≥1/4. Because |Y|≤nL₀, a fixed q works uniformly for E q^Y≤1. For example put q=1−1/(16(nL₀)²). With η=−log q we have η≤1/(8(nL₀)²), so exp(−ηY)≤1−ηY+η²Y² suffices.

At block boundaries after t queries, the least x·c is at least t−log(|vertices|)/η by comparing its contribution to the total potential. Inside blocks subtract at most L₀ more. Stop when fewer than ceil(W) sources survive. At that crossing the ceil(W)-th smallest count is b+1. For m remaining sources the least x·c is exactly

    Σ_live cᵢ + (W−m)(b+1).

Indeed all missing places up to ceil(W) just crossed and carry count b+1. Finish by the unweighted lives rule. The two phases cost at most W(b+1)−1 plus the constant potential and block terms. This includes the fractional case. If replies are inconsistent, stop with that diagnosis. Under the assumed fault limit a survivor always exists.

For the unrestricted parities of FOUR-017 the balanced query lemma implies W=3. If W>3 divide its optimizer by W, contradicting a balanced split. FOUR-018 gives a smaller explicit block description for this geometry. For the centered table the five-source restriction and FOUR-014 give W=5. The earlier bounds are therefore instances of a single observation law.

## FOUR-020 · Fractional capacity and finite checks

For n≥4 and all membership tests on pairs, W=max(3,n/2). Half a unit at each point is feasible. If W>3 then each pair's complement weighs more than one, forcing every pair sum ≤1. Summing gives W≤n/2. Singleton tests alone give W=n. Thus fractional slopes occur with elementary binary readings.

In this directory with PYTHONPATH=$PROJECT/samcalc3_5 use python3 -B fractional.py > fractional.log. SAMcalc 3.5.0 ObservationPlan.adaptive with max_states=300000 followed by verify returned True for all 19 policies. Full input tables, b and returned plans are stored in policy_n_r_b.pkl.gz with n the source count, r the queried set size and b the budget. The costs from b=0 in order are

| n | r | W | costs |
|---|---|---|---|
| 7 | 2 | 7/2 | 4,7,11,14 |
| 8 | 2 | 4 | 4,8,12 |
| 7 | 1 | 7 | 6,13,20 |
| 6 | 2 | 3 | 3,6,9,12 |
| 5 | 2 | 3 | 3,6,9,12,15 |

The pair rows suggest ceil(W(b+1)) on these examples. Exact small-budget behavior is separate from the leading coefficient.

## How many identities can survive before a chosen merger?

**Four successive binary reading budgets support exactly 4, 14, 42 and 113 identities, plus one isolated source.** Spend 12, 13, 14 or 15 readings. Through two substitutions every identity survives. At three substitutions the finest recoverable label groups all those identities together while keeping the isolated source separate. At five even that distinction disappears. One construction realizes all four capacities. The last jump requires an exceptional identity that is farther from the isolated source than every ordinary identity. Its presence makes the first merger simpler.

## FOUR-007 · Exact capacity staircase

Let the view be a fixed sequence of binary readings. Require the common_record partitions above for all integer budgets. The capacities also hold for multiple views with the indicated maximum length, since every single view must obey all lower distance constraints, and a single view suffices. Append parity as in FOUR-004 and flip columns to make the anchor zero. For extended length v=13,14,15,16, the zero sets of leaf words have size at most v−10 and of parity v. Distinct sets have symmetric difference at least six.

* v=13. Triples must be disjoint. A singleton cannot coexist with any other leaf. Thus at most four.
* v=14. Four-sets meet in at most one point, so each point belongs to at most floor(13/3)=4 blocks. This gives 14 blocks. A two-set excludes its points from all four-sets and is unique, reducing the count to at most 1+12·3/4=10. An empty set must stand alone.
* v=15. Each pair occurs in at most four five-sets as the remaining triples are disjoint. Every three-set excludes its three pairs from all five-sets, and these smaller sets are mutually disjoint. With m triples, at most m+4(105−3m)/10 ≤42 leaves occur. A singleton excludes its point and cannot coexist with triples, giving at most 1+4·91/10.
* v=16. Each triple belongs to at most four six-sets. A four-set excludes four triples, and a two-set excludes all fourteen triples containing it. These exclusions are disjoint because two four-sets meet in at most one point and a two-set is disjoint from every four-set. There is at most one two-set. For m four-sets and p two-sets the nonempty count is at most m+p+4(560−4m−14p)/20 ≤112+m/5−9p/5. To sharpen this for four-sets, count their pair restrictions as follows.

For any fixed pair the six-sets through it leave four-sets on fourteen points meeting in at most one point, so at most fourteen such six-sets occur. For a pair inside a four-set the other two points of that four-set are unavailable, leaving at most nine such six-sets by the twelve-point count above. For a pair equal to a two-set none occur. All charged pairs are distinct. Hence the number of six-sets is at most

    [120·14 − 6m·5 − 14p]/15 = 112 − 2m − 14p/15.

Adding m+p and rounding down gives at most 112 nonempty sets. The empty set adds one, and attaining 113 requires it alongside 112 six-sets. This pair count corrects the initial triple-only argument, which loses less than a full block per four-set.

## FOUR-008 · One construction and all 696 descendants

Index sixteen points by the four-bit words 0,…,15. Take the following seven sets and all translates under bitwise XOR.

    0 1 2 4 8 15
    0 1 2 5 10 12
    0 1 2 6 11 14
    0 1 2 7 9 13
    0 1 4 6 9 10
    0 1 4 7 12 14
    0 1 8 10 13 14

They form 112 distinct six-sets. Each four-set with nonzero XOR occurs once and each with zero XOR occurs zero times. This finite certificate is checked over all 1820 four-sets by lift.py. It was found by partitioning the 105 translation classes of nonzero-XOR four-sets using seven of the 28 classes of zero-XOR six-sets. An earlier construction in caps.py partitions the 420 nonzero-XOR triples on fifteen nonzero points with 42 five-sets. The lift makes all point deletions work simultaneously.

Use the six-sets and the empty set as zero sets. Alternatively choose one, two or three points, keep only blocks containing them all and delete those points from the universe and the blocks. Every triple occurs four times because precisely one fourth point completes it to XOR zero and each containing block supplies three other points. Double counting gives fourteen blocks per pair and forty-two per point. Thus the descendants reach the other three bounds. All distances are at least six between leaves and at least ten to the anchor, with ordinary leaves exactly ten from it. At distance six the empty set links all six-sets. In a point descendant each five-set meets 10·3=30 others in two points, giving a connected graph on 42 vertices since each component needs at least 31. In a pair descendant each four-set meets 4·3=12 others in one point, enough for connectivity on 14. Triple descendants are disjoint triples, all at distance six. Puncture one arbitrary coordinate. All thresholds survive by parity.

For smaller counts ≥2 take connected prefixes of a spanning tree, beginning with an ordinary leaf. Thus the minimum lengths for 2–4, 5–14, 15–42 and 43–113 leaves are respectively 12,13,14,15. At length 11 the parity extension allows only zero sets of size at most two, so cannot retain two leaves. This explains the 20-leaf optimum in FOUR-006 by a second route.

Evidence from this directory with PYTHONPATH=$PROJECT/samcalc3_5 exported, run python3 -B caps.py > caps.log and python3 -B lift.py > lift.log. The native menu lacks translation-orbit exact cover. Python constructs the inputs and checks incidences. SAMcalc 3.5.0 ObservationPlan.common_record verifies 697 punctured designs at budgets 2,3,4,5 with full returns in lift.log. No declared controls.

## From capacity to general cost


Six sources come in three pairs. Twelve binary readings suffice to keep all six distinct through one substitution, retain precisely the pair label at two and three substitutions, and leave a single common class at four. For exact distances 4 and 8 this length is minimal. The distinction between prescribed distances and observed merger times matters since distances 7 and 8 merge together.

## FOUR-001 · Two levels

Use m≥2 groups of r≥2 sources. Require Hamming distance d inside and D between groups, rational 0≤d≤D, with nonnegative rational column lengths. The minimum total length is

    L = max(C(m,2)D / floor(m²/4),
            [m C(r,2)d + C(m,2)r²D] / floor((mr)²/4)).

Both bounds hold even for lower limits on distances. Each binary column splits at most floor(s²/4) pairs of s sources. Apply this once to one representative per group, once to everyone.

For attainment average a binary column over all group permutations and independent permutations within groups. Its two separation probabilities are its split counts divided by the respective pair counts. Begin with floor(m/2) pure one groups and the rest pure zero. For odd m change one zero group to floor(r/2) ones. This preserves the outer split count since the other groups are equally divided, and reaches global balance. For even m the initial column is already globally balanced. Finally balance every group individually, rounding up in floor(m/2) groups if r is odd, down elsewhere. This retains global balance. Its inner probability is floor(r²/4)/C(r,2), at least the overall balanced probability, hence at least the outer probability. Interpolate consecutive orbit averages to the desired inner/outer ratio. Along the first segment the representative bound is tight, along the balanced segment the full bound is tight. Scaling gives L. Clearing denominators implements integer copies, with distances scaled together.

## FOUR-002 · Instrument evidence

From this directory run PYTHONPATH=$PROJECT/samcalc3_5 python3 -B paired.py > paired.log. SAMcalc 3.5.0 ObservationPlan.common_record computes the finest label separately recoverable under b substitutions by joining pairs within distance 2b and taking components. The installed menu (menu.txt) lacks inverse synthesis of a specified merger hierarchy. Python builds orbit operands and independently checks all distances. paired.log records full returns on both sides of each merger for 15 designs. In the unscaled m=3,r=2,d=4,D=8 case use all 12 permutations of one pure one pair, one pure zero pair and one split pair. Under uniform sources the intermediate record has entropy log 3 nats. Duck 2.3.5 core 0.11.3 GEN5_ENTROPY key FOUR_MID3, entropy.json, entropy.submitted.json and entropy.return record the 128-bit CERTIFIED_ENTROPY return.

## FOUR-003 · Exact inverse design at arbitrary depth

A regular observation hierarchy is a product of digit alphabets of sizes q₁,…,qₕ ≥2. A pair first differing in digit j must have distance Dⱼ, where D₁≥…≥Dₕ≥0 are rational. Put N₀=1, Nⱼ=qⱼNⱼ₋₁ and S₀=0,

    Sⱼ = qⱼ² Sⱼ₋₁ + Nⱼ₋₁ C(qⱼ,2) Dⱼ.

The minimum fractional binary length is **maxⱼ Sⱼ/floor(Nⱼ²/4)**. The recurrence counts distances among representatives of all length-j prefixes. Thus every prefix gives a necessary binary cut bound, even with only lower distance constraints. Sufficiency means the whole hierarchy can be designed from these counts alone.

Normalize length to one, allowing constant padding. Consider the bounded polytope of decreasing nonnegative D with all prefix bounds. At a vertex merge adjacent equal positive levels by multiplying their alphabet sizes, and omit trailing zero levels. The resulting k positive blocks have k free values before imposing tight count bounds.

A tight level j with positive Dⱼ must end its block. Indeed if Nⱼ is even, the recurrence forces the next distance to vanish. If odd, the next bound gives Dⱼ₊₁ ≤ floor(qⱼ₊₁²/4)/(Nⱼ C(qⱼ₊₁,2)) ≤ 1/Nⱼ. Meanwhile tightness and the preceding bound give Dⱼ ≥ floor(qⱼ²/4)/(Nⱼ₋₁ C(qⱼ,2)) > 1/Nⱼ since qⱼ is odd and at least three. A tight trailing zero level requires the last positive prefix count even and already tight, by the recurrence (a squared multiplier ≥4 expands even a quarter unit of slack to ≥1). Thus trailing equalities add no rank. All k block ends must be tight, else a small perturbation in the nullspace of the tight constraints in both directions contradicts extremality.

Construct a random column at such a vertex. Start with one flexible root. At each collapsed digit of size q give half the children of the flexible node pure zeros and half pure ones, reserving one flexible child for odd q (use floor(q/2) of each). Randomize their order uniformly. Pure children transmit unchanged. A final flexible leaf may use a fair bit. Even branching can only occur last by tightness. Copy bits through omitted levels. At every block end any transversal is balanced, since outside the one possible flexible cell the pure cells divide equally. By symmetry pair separation depends only on first differing block. The tight recurrence therefore fixes every separation probability to its requested value. The zero vertex uses a constant. Rational convex combinations of these finite distributions give every rational point (split along rational null directions until vertices). Rescale and clear denominators. This establishes the full formula including FOUR-001.

The construction permits a single view. With any number of independently decoded views giving the same prescribed lower distances in each, no view can evade the prefix bounds. For actual merger times bⱼ≥1 use Dⱼ=2bⱼ−1 for a lower bound, since any closer cross pair merges prematurely. Integer rounding of the fractional design deserves separate treatment.

## FOUR-004 · The one-reading saving

The minimum for the opening merger schedule is **11**. More generally let L be FOUR-003 at even distances 2bⱼ. If a family of views realizes the desired partitions for every integer fault budget, each view has length at least ceil(L)−1. Append one parity bit to that view. Every pair distance is now even, and each was already ≥2bⱼ−1. Apply the prefix bound. Conversely puncture any one column of an integral exact 2b design of length L. Every pair now has distance 2bⱼ or 2bⱼ−1, so the threshold graph at every budget is precisely the desired union of cliques. This attains L−1, even with just one observer. In particular every rational design scaled to even integer distances and integer multiplicities yields an infinite family of exact optima by repetition followed by one puncture. paired.log includes 60 punctured returns checking the full groups, including the unscaled 11 case.

For general integer times and fixed branching the optimum at times t b is tL+O(1). Clear denominators once at scale T. For t=aT+c use a complete copies of that design plus c copies of an elementary exact even design. For that elementary design give each depth-j prefix its indicator column repeated bⱼ−bⱼ₊₁ times with bₕ₊₁=0. A pair first differing at j splits on two indicators at each depth from j on. Puncture once. Since c<T the excess is bounded independently of t.

## FOUR-005 · An isolated source changes the counting rule

Let r≥2 leaves have mutual distance d and distance D from an anchor, 0<d≤D rational. Set x=r−(r−1)d/(2D), k=floor(x), a=2k+1−r. The exact fractional binary length is

    L = [C(r,2)d + arD] / [k(k+1)].

Count the anchor a times (a≥1), so 2k+1 records contribute to a binary cut. This gives the lower bound for all distances at least as prescribed. Conversely set the anchor to zero. Use symmetric columns of weight w among leaves, allocating total lengths rD(k+1−x)/k at w=k and rD(x−k)/(k+1) at w=k+1. The sum of weights with these lengths is rD, the sum of squared weights is rDx. Hence the internal distance sum is rD(r−x)=C(r,2)d. Symmetry distributes both sums correctly and each column saturates the counted bound. For r=5,d=4,D=6 this gives 25/3. Ordinary subsets with anchor and 1 through 5 leaves give only 6,8,15/2,8,70/9 respectively. Without anchor the bound is at most 4. Repeated representatives matter.

For d=2b, D even >d and D≥(r−1)b, take length D+b with disjoint sets of b zeros in the leaf words. This meets the count bound (use k=r−1), and puncturing is optimal by parity extension. anchor.log checks r=4,b=1,D=6.

## FOUR-006 · A rank obstruction that costs exactly one reading

Twenty leaves merge at budget three, and their group joins a lone anchor at five. FOUR-005 at d=6,D=10 gives x=14.3,k=14,a=9,L=14. The parity lower bound predicts at least 13. But extending a length-13 view by parity would force equality in every positive pair constraint. Flip columns to put the anchor at zero. All twenty leaf zero sets must have size four with pairwise intersection one. Their incidence Gram matrix 3I+J is positive definite, impossible with only fourteen coordinates. Duck 2.3.5 core 0.11.3 GEN3_COMPLEX_RANK FOUR_GRAM20 confirms EXACT_RANK 20 by EXACT_QI_ELIMINATION (gram.json, gram.submitted.json, gram.return). Thus every view needs at least 14.

For attainment take all cyclic translates modulo 15 of {0,1,2,5,12} and the first five distinct translates in lexicographic order of {0,1,6,8,10} as zero sets. Puncture the last coordinate. SAMcalc 3.5.0 reports 21,2,2,1 classes at budgets 2,3,4,5 both before and after puncture. The anchor is isolated until five since each leaf retains at least nine ones. This closes the integer optimum at 14. Run PYTHONPATH=$PROJECT/samcalc3_5 python3 -B anchor.py > anchor.log. Python supplies cyclic candidates and intersection filtering absent from the menu. ObservationPlan.common_record checks connectivity and returns full witnesses. A period-five orbit of five-subsets cannot supply the five extra blocks (invariance under adding five forces size divisible by three), hence the partial orbit. No optimization package needed.

## FOUR-009 · Reconstructing identities from common records

**Seven individually coarse records recover every identity, and six cannot.** Take FOUR-008 with coordinate 0 punctured. Omit one additional coordinate j and ask for the finest deterministic common label with two substitutions. Do this for j in {1,2,3,4,5,6,8}. The seven labels jointly recover all 114 sources. The cost here counts label queries on the same source. It does not count individual binary readings, and each query may have its own two substitutions.

More generally delete any two positions i,j from the extended sixteen. Every newly confusable pair of leaves had distance six and differed in both deleted positions. Thus the XOR of the two omitted bits is constant along every resulting confusion path. The anchor stays isolated. SAMcalc checks the converse on this design for every deletion pair. There are exactly three classes, the anchor, 56 leaves with unequal deleted bits and 57 with equal bits. Thus the class sizes identify the XOR label even without a naming convention. Six such labels can distinguish at most 64 leaves, also with adaptive selection. ObservationPlan.joint reports 114 singleton classes for the stated seven. With all fifteen omissions one can even recover the original normalized extended table without knowing its rows. The XORs specify each row up to complement, and the weights 10 or 16 choose the orientation for leaves. This uses the fixed anchor-zero normalization.

## FOUR-010 · Which seven queries work?

For an eight-element subset U of the sixteen points, query the seven pairs from any center in U to the others. Write z for the XOR of the point names in U. The exact criterion is

* If z=0, U must not be an affine hyperplane.
* Otherwise U must contain one element from each pair {i,i XOR z}.

There are 840 and 1920 choices respectively, giving 2760 successful sets out of 12870. For fixed puncture 0 there are 1380 by translation symmetry.

To see why, a collision means a leaf difference is constant on U, so its support or its complement lies in U or its eight-point complement. More precisely the support must be contained in one half or contain one half. The pairwise difference census in probes.log gives 448 distinct weight-six supports, exactly all six-subsets with XOR zero, 30 weight-eight supports exactly the affine hyperplanes, and 336 weight-ten supports whose complements already occur at weight six. Hence either half containing an XOR-zero six-set or being a hyperplane is exactly the obstruction. Both halves have XOR z, and dropping two elements makes XOR zero precisely when their difference is z. This yields the test. For each nonzero z, half of the 256 transversals have sum z because the sum modulo the span of z vanishes and toggling one choice swaps the sums. The zero-sum count follows by enumeration. The full census and the criterion agree on all subsets.

Evidence with the same PYTHONPATH as FOUR-008, run python3 -B erase.py > erase.log and python3 -B probes.py > probes.log. The former checks all 120 deletions and combines the seven records. An initial joint call passed column tuples and raised TypeError at samcalc_v3_5.py:5805. Supplying records with labels resolved it. Python independently enumerates difference supports and stars, for which the native menu has no census operation. probes.log also groups the sets by sorted absolute binary character sums. The two successful profiles have nonzero entries (2 seven times,6 once) or (4 four times). The failed profiles have (2 eight times,4 twice) or (8 once).

## FOUR-011 · When whole records can also be wrong

Treat the common labels of FOUR-009 as sensors on a single unchanged source. Within a record two raw substitutions are already allowed. Across records permit b whole answers to be replaced. The exact worst-case query counts for b=0,1,2 are **7,11,14**, even with adaptive choices among all deletion pairs. Restrict to leaves and binary replies. For n queries each leaf consumes at least sum_{i=0}^b C(n,i) distinct transcripts since every selected flip pattern generates a different reply path (pad early stops). At n=6,10,13 the required counts 113,1243,10396 exceed 64,1024,8192.

One nested star attains all three prices. Query the seven endpoints of FOUR-009, then 7,11,13,14, then 10,12,15 (positive point names, center 0). For the eleven-query set the four discarded points {9,10,12,15} have XOR zero. On the full star, a leaf difference support is the original support or its complement, whichever avoids 0. It has size 6,8 or 10 and XOR zero by FOUR-010. A six-set cannot contain the four discarded points as two distinct remaining names cannot XOR to zero. Thus minimum distance is at least three. Deleting only point 9 leaves at least five. Anchor labels differ throughout. outer.log gives the exact minima 1,3,5 and all 114 classes. A second application of common_record with fourteen labels at budget two therefore reconstructs the entire source instead of reproducing a three-class label. For the specific omission of endpoint 1 the classes coalesce to sizes 113 and 1 at budgets 3,4,5, also seen at budget 3 with all fifteen.

## FOUR-012 · All fixed repetition prices

Fix the fifteen star probes centered at 0. For d=2b+1=6k+r with r=1,3,5, minimum fixed count with repetitions is

    15k + (6,11,14) respectively, except b=0 costs 7.

The 280 XOR-zero six-subsets of the fifteen nonzero names all occur as support differences by FOUR-010. Write multiplicities as k+xᵢ, signed residual sum M. Every such six-subset must carry residual sum at least r. A fixed plan needs distance d since any closer pair shares a possible noisy transcript. Averaging over six-sets through i gives 9xᵢ+5M≥14r. The invertible binary linear maps fixing i permute the other fourteen points transitively. For a pair i,j write t=i XOR j. Its pointwise stabilizer permutes the other twelve outside {i,j,t} transitively by extension of independent triples to bases. Both types of six-set through i,j exist, containing or excluding t (examples {1,2,3,4,8,12} and {1,2,4,8,5,10} for i=1,j=2).

* r=5. If M≤13 the point inequality forces every xᵢ≥1, impossible.
* r=3. If M≤10 all residuals are nonnegative. Pad to ten. At least five points have zero residual. No two zeros i,j can have t also zero, since conditioning on all three then gives mean at most 3·10/12. Hence the zero set is sum-free, of size at most eight (a translate by one of its points is disjoint). Choose four zeros with nonzero XOR s, possible among five. They contain no pair differing by s and none equals s. Of eight pairs differing by s, discard the one through 0 and four through the chosen names. Each remaining pair must carry at least three units by completing the four to a six-set. That uses at least three units above one per positive point, so at most seven points are positive. Thus eight are zero. An eight-point sum-free set is a coset of a three-dimensional subspace H, since every translate by a member equals its complement, and pair differences stabilize the set. Any two distinct nonzero members of H have sum s obtainable as XOR of four zeros (translate 0 and a basis of H summing to s into the coset). Thus every positive pair must sum to at least three, requiring at least 13 units.
* r=1. Suppose M≤5 and pad to five. The point inequality permits only −1 or higher. Two negatives i,j are impossible: condition on i,j excluding t. The mean is at most −2+4·8/12<1. For nonnegative residuals none of the 3003 five-element supports hits all 280 sets. With one negative, normalize it to point 1. Of the 27132 multisets of six positive units on the other fourteen names, none meets all 112 sets through 1 twice. These finite steps use residue.py and residue.log. Exactly 105 six-element supports hit every six-set once or more, including {1,…,6}. This last choice suffices with k≥1 because the larger difference supports already receive at least 8k≥6k+1. For k=0 use FOUR-009.

For r=3,5 add the corresponding FOUR-011 plan after k full rounds. These constructions attain the bounds. With the same PYTHONPATH run python3 -B outer.py > outer.log and python3 -B residue.py > residue.log. The latter independently enumerates the signed lower-bound subcases, absent from the menu. SAMcalc 3.5.0 common_record checks the constructions through b=9. Adaptive prices are addressed in FOUR-014 and FOUR-015.

## FOUR-014 · Exact adaptive price for every centered budget

**At b≥2 the adaptive cost is 5b+4.** At zero and one it is 7 and 11. Compare b=3,4,5 with fixed costs 21,26,29 and adaptive costs 19,24,29. The common records themselves form a noisy decision problem. A small set of five sources determines its eventual adaptive price.

Restrict to leaves 0,43,44,45,46 numbered in erase.py order. Relative to binary transcript 7 (first three answers one, remaining twelve zero in the XOR representation), their discrepancies are five disjoint triples by adapt.log and minimum distance six. Each centered question singles out one of five leaves. Answer on the four-leaf side until the fourth distinct candidate is about to receive its (b+1)th dissent. Three are already eliminated. If the last candidate has t≤b dissents, at least 3(b+1)+b+t queries have occurred. When t=b give one more ordinary reply. Otherwise answer on the singleton side, leaving two candidates with budgets zero and b−t−1. They need at least b−t further questions, since a path mimicking the zero-budget source stays ambiguous through b−t−1 questions. Both cases require 5b+4. Constant questions can only delay resolution.

For b congruent to 2 modulo 3 use FOUR-012. Otherwise write b=3k or 3k+1 with k≥1 and read k complete passes. The anchor is recognized by more than b anchor symbols since 15k>2b. For leaves replace any anchor answer by binary zero, which cannot increase the disagreement count. A surviving leaf at distance w has residual budget b−w. A general finishing bound is sum of (residual+1) over surviving leaves minus one. Ask any query separating two survivors. Every answer decreases that sum by at least one until resolved.

Distinct repeated words have distance at least 6k. For b=3k any ambiguity requires all distances 3k with disjoint discrepancy sets. At most five leaves remain and four queries suffice. For b=3k+1 distances have common parity because all pair distances are even. If ambiguous with minimum 3k, again at most five survive, each with one fault left. Nine questions suffice. Otherwise distances are 3k+1 except possibly one at 3k−1. The larger discrepancy sets intersect pairwise in at most one point and avoid the exceptional set.

For k≥2, m sets of size w=3k+1 on v positions meeting pairwise in at most one satisfy m≤v(w−1)/(w²−v). Indeed the sum of squared point degrees lies between (mw)²/v and mw+m(m−1). With no exceptional set take v=15k, giving m≤9 after rounding down. With one take v=12k+1, giving m≤6. In the latter case add three potential units for the exceptional source. Both cases fit nine questions. For k=1,b=4 the finite recurrence below verifies nine more queries for all 32400 consistent binary histories. Thus the centered adaptive problem in FOUR-013 is closed.

## FOUR-015 · Changing centers saves two more queries at b=3

Allow any pair of omitted positions. The adaptive optimum is 17. At sixteen questions the binary transcript bound is 113(1+16+120+560)>65536. Ask fourteen distinct star questions and handle anchor answers as above. Projected leaf distances are at least five. In any ambiguity the discrepancy sets have sizes three except possibly one of size two. They are disjoint by the distance bound, so there are at most four triples. Without the two-set each candidate is spent and can be tested singly, requiring at most three questions. With it, query one position of the two-set, paired by XOR with a position of one triple if there are four triples. For fewer triples simply use the single star bit. Relative to the observed transcript this selects the two-set candidate alone or together with one spent leaf. That side can be resolved in two questions by the potential bound. The opposite reply leaves at most four spent candidates, including the two-set candidate. Split four evenly by XOR of one discrepancy position from each of two candidates. A last single bit resolves a pair. Every XOR here is a deletion-pair label by FOUR-009. The computation confirms all 16031 consistent histories.

### Finite evidence for FOUR-014 and FOUR-015

Run python3 -B adapt.py > adapt.log and python3 -B depth.py n b h m under the preceding PYTHONPATH. depth.log records arguments (14,3,3,1), (14,3,4,0), (13,3,5,0), (15,4,5,1), (15,4,9,0) in order. m=1 enables pairs, h is remaining depth. adapt.py imports the checked SAMcalc table and enumerates binary prefix balls. For each prefix depth.py tests the existence of a separating query with both successor states feasible at h−1, dropping sources whose residual is negative. Singleton states succeed, excess transcript volume fails. Queries constant on all survivors can be skipped because the unchanged branch consumes depth. The installed menu lacks a batched bounded-depth feasibility check across residual states with transcript pruning. This Python recurrence supplies that check. In particular prefixes of 14 and 13 distinct centered questions fail to reach total 18 at histories 8193 and 1 respectively. At b=4 a fifteen-star prefix followed by five unrestricted queries fails at history 7. These failures concern the indicated openings. FOUR-016 resolves b=4 and FOUR-017 gives the leading rate.

## FOUR-016 · Four faults, exact price twenty

The lower bound at nineteen is 113·5036>2¹⁹. With fourteen initial star probes and six adaptive deletion pairs all 16369 consistent binary histories pass depth.py (14,4,6,1), runs.log first three lines, with 2082188 cached states. Anchor replies are handled as in FOUR-014. The auxiliary run.sh loop was stopped after this successful opening, during the shorter-opening search. No conclusion from incomplete searches. Thus twenty suffices. An extra initial star reading prevents that price for this opening. At history 7 after fifteen, five candidates each have one unit left. In five remaining queries any first partition has a side of size at least three. On that reply the depth-four transcript demand is at least 3·5+2=17>16.

## FOUR-017 · Why changing centers saves a full query per fault

Allow all 120 deletion pairs. Fixed cost lies between 4b+2 and 120 ceil((2b+1)/60), while **adaptive cost is 3b+O(√b)**. Thus the limiting cost ratios for centered, unrestricted fixed and unrestricted adaptive are 5,4,3. The three-query rate is achieved by treating possible triples of identities as weighted computational objects. FOUR-018 improves the remainder to O(1). The exact unrestricted adaptive costs from b=5 remain open in FOUR-013.

The 120 binary labels on leaves are parities of all pairs among sixteen bits. A difference of weight w separates w(16−w) pairs. The only leaf distances in this label table are 60 and 64. Each of the 448 distinct distance-60 supports from FOUR-010 contributes a constraint requiring at least 2b+1 separating readings. Every query occurs in exactly 224 such supports (or use transitivity of affine transformations on pairs and invariance of zero-XOR six-sets). Summing gives the fixed lower bound. Repeating the entire table yields the upper bound. SAMcalc 3.5.0 split.py, split.log give 5488 pairs at 60 and 840 at 64, all 113 leaf classes at radius 29 and one at 30. Replay with the preceding PYTHONPATH.

### Balanced query lemma

For any probability distribution on leaves with every atom ≤1/3, some query puts mass at least 1/3 on each side. Otherwise all pair majorities are consistent. On any triangle the sum of the three disagreement probabilities is strictly below one, so some leaf agrees with all three. This gives a binary center up to complement by fixing one bit and using its pair majorities. Orient each leaf relative to this center by the smaller Hamming distance w≤8. The mean of w(16−w) is strictly below 40 by summing over queries.

Distinct oriented words still have mutual distance at least six. If minimum w=0, the mean is at least (2/3)60=40. At minimum one or two there is only one closest leaf. The respective lower bounds are (15+2·55)/3 and (28+2·48)/3, both above 40. Minimum four or more is impossible. At minimum three the triples are disjoint, at most five of them. Any two have combined mass below 1/3 by querying one point from each, since both disagree with the center. Thus their total mass is at most 5/6 (one alone is at most 1/3). The mean is at least (5·39+48)/6>40. This exhausts the cases.

### Adaptive construction and guarantee

At time t retain all binary disagreement counts cᵢ, including those beyond b. Give each unordered triple T weight exp(−η sum_{i in T} cᵢ), normalize, then sample a leaf uniformly inside the weighted triple in defining the marginal. No randomization is needed in the algorithm. Every marginal mass is ≤1/3. Select a balanced query. For either answer the expected number X of newly charged members of a triple is ≥1. Since 0≤X≤3, convexity bounds the total weight multiplier by 1−(1−exp(−3η))/3 ≤ exp(−η+3η²/2). Let N=C(113,3). Comparing the heaviest triple to the total weight yields

    sum of three smallest counts ≥ t(1−3η/2) − log(N)/η.

Stop this phase the first time at most two candidates have counts ≤b. The third smallest count then equals b+1, because every count rises by at most one per step. Until crossing the sum is at most 3b, so with η=1/√(b+4) the crossing time is O(b+1). If two remain, repeat a distinguishing query at most 2b−c₁−c₂+1 times. The total cost is at most 3b+2+3ηt/2+log(N)/η. The same bound holds for earlier resolution using the crossing time estimate from the preceding step. Pad to at least 2b+1 queries to identify the anchor by counting anchor symbols. As in FOUR-014 replace those symbols by zero during the leaf procedure. If all leaves are eliminated, declare anchor. Rational weights can be obtained by choosing exp(−η)=1−1/ceil(√(b+4)), which preserves the order of the bound.

Restricting to any three leaves gives the matching leading lower bound 3b+2 by the singleton argument of FOUR-014 with three candidates. FOUR-018 sharpens this estimate to bounded excess.

## FOUR-018 · Constant overhead by asking blocks

**For any b the unrestricted adaptive price lies between 3b+2 and 3b+3824.** This replaces the growing remainder of FOUR-017. The point is the bounded excess, not the size of this particular estimate. At small budgets take the better preceding construction. The same argument applies to any collection of 3 to 113 binary sixteen-bit words modulo complementation with minimum projective distance six, given all pair parities.

Give triples weights q to the power of the sum of their three cumulative disagreement counts, with q=299/300. Use the marginal distribution of FOUR-017. We choose a block of length L so for every reply string the expected q^X is at most q^L, X the total triple disagreement in that block under its starting distribution.

1. Put a=1/(1+q+q²). If some query has both masses at least a, ask it alone. The chord of q^X between 0 and 3 gives the required inequality since E X≥3a.
2. Otherwise every pair has minority mass below a. If the majority parities are inconsistent on a triangle, ask its three edges. With all majority replies every binary word disagrees at least once, so every triple incurs at least L=3.
3. Otherwise ask all 120 pairs. The consistent center must occur in the source table. Indeed its expected pair distance is below 120a. The cases of smallest radius 1,2,≥4 in FOUR-017 all exceed this value. At radius three the disjoint triples have total mass at most 5a/2 by the same two-point test (a single triple has mass ≤1/3). Thus mean distance ≥48−9·5a/2>120a. Consequently the center is a leaf, and the all-majority string charges at least 120 per triple since at most one member equals the center. The maximum charge is 192 by the 64 distance bound.

For cases 2 and 3 suppose k≥1 replies oppose the starting majorities. Write Y=X−L. Each reversal adds at least 3−6a in expectation and changes each individual charge by at most three. Hence

    E Y ≥ μ=(3−6a)k,  l=−min(3k,L) ≤ Y ≤ u=min(2L,H+3k),

with H=6 for triangles or 72 for full blocks. Convexity and the negative chord slope give

    E q^Y ≤ [(u−μ)q^l+(μ−l)q^u]/(u−l) ≤ 1.

The last rational inequalities are checked for L=3,120 and every k=1,…,L by python3 -B block.py > block.log. The native menu has no batch chord test. Earlier choices q=(n−1)/n at n=100,120,150,180,200,220,250 failed this sufficient inequality at full-block k=1,1,7,14,19,23,30 respectively. Values 300,350,400 passed. All these are parameter checks on the bound.

At block boundaries the sum of the three smallest counts is at least t−3703 since 234136 q^3703<1. At any intermediate step this loses at most another 119 by monotonicity. Stop at the first crossing to two or fewer survivors, even inside a block. If two remain the third smallest count is b+1, so the finishing argument of FOUR-017 gives cost ≤3b+2+3703+119. If fewer survive use the preceding step where the three smallest still sum to at most 3b. This establishes the stated constant.

Duck 2.3.5 core 0.11.3 GEN5_LOG_EXPRESSION FOUR_TRIPLE_CEIL supplied EXACT_LOG_EXPRESSION (additive.json, additive.submitted.json, additive.return). The first evaluation request FOUR_TRIPLE_SIGN (eval.json, eval.submitted.json) was rejected at admission with KeyError('result') because the reference needs the returned prefix. FOUR_TRIPLE_SIGN2 (eval2.json, eval2.submitted.json, eval2.admission, eval2.return) binds the previous expression at returned/result/output/expression and gives GEN5_LOG_EVALUATE, 128 bits, CERTIFIED_LOG_EVALUATION, NEGATIVE. No control was declared.
## FOUR-022 · Exact pair-membership price at every history

Ask whether the identity belongs to any chosen pair. Write r₁≥…≥rₘ>0 for remaining lives, discarding eliminated identities. With at least two survivors define S as the sum, T as the sum of the largest three (all if only two). The exact price is

    max(ceil(S/2), T−1, 3r₁ if at least five share the largest value).

The formula applies with at least three original sources. With one survivor stop. With at least four survivors ask about two with most lives. With two or three choose any informative test. In particular from n≥5 uniform sources the cost is exactly ceil(max(3,n/2)(b+1)), settling FOUR-021. The coefficient and all rounding are determined by the current list.

For the lower bound, on at most three survivors every nonconstant test singles out one. Answer to spend one life until only two remain. Their exact price is their total lives minus one. This gives T−1 by restriction. If five sources tie at the maximum, the first question leaves at least three of those untouched on the negative branch, requiring 3r₁−1 more. For the total bound answer negatively until two or three remain. Each query spends at most two lives and cannot jump from four or more to fewer than two. With s≥2 lives left, at least (S−s)/2 questions have been spent and s−1 more are required. A finite correct strategy must reach the indicated stopping point.

For the upper bound, on at least four survivors both replies reduce S by at least two. A positive reply reduces T by at least one since just two are untouched. A negative reply also reduces T unless three untouched identities already attain the full previous T, which requires at least five tied leaders. Then the old 3r₁ term covers the step. A positive reply cannot produce a new five-way lead. If a negative reply yields at least five tied at R, the prior maximum was R or R+1. In the former case at least seven were tied and S≥7R. In the latter case either both selected sources had R+1 and T≥3R+2, or one selected source drops below R, leaving at least six previous lives of size ≥R including one strictly larger, so S≥6R+1. Each permits the step. Hence the displayed maximum drops by at least one. On two or three it equals total lives minus one.

Evidence. With the same SAMcalc 3.5.0 path run python3 -B residual.py > residual.log. All 396 sorted profiles in the specified boxes passed optimal search and verification, including 36 five-or-more ties. The boxes (original count, maximum lives) are (4,5),(5,4),(6,3),(7,2),(8,2), allowing zero lives and requiring two survivors. residual.pkl.gz retains sequential tuples (n, lives, b, plan, verified). Every case with at least four surviving also checks the stated first-action recursion.

## FOUR-023 · The price after an arbitrary history

The full binary-table law also admits unequal lives. For each fixed finite separating binary table let F denote the feasible weights of FOUR-019 and define

    H(r)=max_{x in F} x·r.

**For every nonnegative integer life vector with at least two survivors, the exact adaptive cost lies between H(r)−1 and H(r)+K_table.** The additive constant is independent of the history and of all life ratios. A singleton has zero price and is explicitly excluded. The proof supplies a deterministic policy. One can use the residual disagreement accounts directly without expanding a history tree.

The lower bound is precisely the weighted-lives argument in FOUR-019. For the upper bound restart on the surviving rows after each elimination. Extending feasible weights by zeros shows that H on the smaller table equals H on the original with eliminated lives zero. Two rows have price H−1. Consider a stage of n≥3 live rows. Ignore constant tests. Let V be the finite rational vertex list of all orientation polytopes defining F. Maxima of H can always be selected from V with a fixed tie rule.

### Finite block library

For every nonempty subset U of V and orientation of replies write Dⱼ for the dissent side of query j. Compute the rational number

    g(U,D)=min_{x in conv U} maxⱼ x(Dⱼ).

If g≥1, finite minimax supplies a rational mixture of queries charging every member of U at least one on average. Store it as an integer block by clearing denominators. Let L be the maximum length of these blocks and 1. When g<1 choose a minimizing x. It has some coordinate below one, since the all-ones vector has maximum dissent mass at least one. Increasing that coordinate by min(1−xᵢ,1−g)>0 gives a feasible vector for orientation D. Choose δ>0 as the minimum of these selected increases over the finite list, or one if empty.

### Bounded offsets

Take integers R>8n²L² and K>L+n(R+2L)/δ. Smooth H by averaging H(r+z) over independent integer offsets zᵢ uniform on [K,K+R]. Denote this average by P(r) and the corresponding mean maximizing vertex by p. These are finite averages, with

    H(r) ≤ P(r) ≤ H(r)+n(K+R).

Include in U all selected vertices for offsets in the enlarged box [K−L,K+R+L]. We claim g(U,D)≥1 for every D. Otherwise the chosen mixture x could be increased by δ on some coordinate. At the common reference vector r+K·1 each vertex of U falls short of H by at most n(R+2L), because the competing and selected vertices differ by at most one per coordinate and optimality holds at a nearby vector. Their mixture satisfies the same bound. The feasible increase gains at least Kδ, a contradiction. Positive offsets are crucial here even for a source having only one life.

### Choosing and paying for a block

Every maximizing vertex at a strictly positive vector has total mass at least three, since any three unit weights are feasible and a smaller mass cannot reach the sum of the top three positive coordinates. Therefore p has mass at least three. If some query has both sides of p-mass ≥5/4, ask it. Otherwise use the stored block for the orientation charging the lighter sides. If the entire block follows this orientation, every vertex in U pays at least the length h. This includes each maximizing vertex at the endpoint r+z−d where d counts disagreements over the block. Hence P decreases by at least h, by comparing the endpoint maximizer at the two arguments.

For any other reply string, p·d≥h+1/4. This follows from the single-query threshold or because each reversal adds at least 1/2 in p-mass. The average endpoint maximizing vertex p′ differs from p by at most nL/(R+1) in each coordinate. Indeed the two offset boxes translated by d have that upper bound on the fraction outside their overlap, and the tie rule is fixed. Thus

    P(r)−P(r−d) ≥ p′·d ≥ p·d−n²L²/(R+1) ≥ h.

Complete blocks only while all sources stay live. Interrupt on the first elimination, charging at most L extra queries for that incomplete block. Monotonicity of H implies stage cost at most H(start)−H(end)+n(K+R)+L. No stage can continue forever since complete blocks decrease a nonnegative potential. Summing telescopes, with at most the original number of stages and finitely many possible row subsets. This gives the claimed table-dependent constant. The exhaustive block library establishes existence and a finite algorithm. Its size can be much larger than the direct search at small budgets.
## FOUR-024 · Scaling a policy without knowing the optimum

**A single finite observation policy can be transferred to every larger corruption budget with bounded storage per sensor, even when the sensor prices, alphabets and reconstruction targets differ.** In the opposite direction a policy for a much larger budget certifies a lower bound at the smaller budget. Together they show that every fixed table in this model has a linear price along each integer ray of remaining lives, with an explicit bounded remainder.

Assume finite deterministic repeatable sensors j, positive prices cⱼ, finite reply alphabets of size aⱼ, fixed hidden source, and any target function separated by the sensors. The adversary can substitute a reply within its alphabet. The live source i permits fewer than rᵢ substitutions. A zero entry excludes that source. Let C(r) be the minimax adaptive price and set

    A = Σ cⱼ(aⱼ−1),    B = Σ cⱼ.

For every integer t≥1,

    t C(r) − (t−1) B  ≤  C(tr)  ≤  t C(r) + (t−1) A.

### Transfer upward

Run the r-policy virtually. Whenever it requests sensor j, keep reading j physically until some symbol has accumulated t copies, then emit that symbol to the virtual policy and consume its t copies. Keep the other counters for the next visit to j, even if the virtual policy changes direction. Each virtual mismatch spends t distinct physical mismatches, so the virtual transcript is legal for the true source. At termination each used sensor has one empty counter (the last emitted symbol) and at most t−1 copies in each other counter. Charging all consumed and leftover replies yields the upper bound. The counters can store multiplicities, requiring O(Σ aⱼ log(t+1)) bits in addition to the policy state.

### Transfer downward

Simulate a tr-policy under permissions r. When it requests j with no copies available, pay once to query j, stocking t identical copies of the actual answer. Supply one on each virtual request. A source admitting rᵢ−1 physical mismatches incurs at most t(rᵢ−1)<trᵢ virtual mismatches. At the end at most t−1 unused copies remain per sensor. Multiplying the physical price by t therefore gives at most C(tr)+(t−1)B. Both transfers use only available answers and preserve the original target.

### Consequences

Compare C(mr)/m and C(nr)/n through the common multiple mn. Their difference in absolute value is at most max(A,B)(1/m+1/n). Thus Φ(r)=lim C(tr)/t exists and

    C(r)−B ≤ Φ(r) ≤ C(r)+A,
    [C(tr)−B]/t ≤ Φ(r) ≤ [C(tr)+A]/t.

The first inequality also reads Φ(r)−A ≤ C(r) ≤ Φ(r)+B. Any independent leading-rate result now has a constant additive error automatically. FOUR-019 and FOUR-023 therefore admit the explicit error B above, and FOUR-017 gives **3b+2 ≤ C ≤ 3b+123** using 120 unit-price queries. This sharpens FOUR-018 while retaining its explicit block policy. The two-source one-sensor case C(tr)=c[t(r₁+r₂)−1] attains the upper error B exactly. For a binary single sensor the upward simulation inequality is also tight there. A repeated identical virtual answer may follow a different sensor path from a majority-based scheme. Keeping unused replies across separated requests is essential to the overhead accounting.

## FOUR-025 · Transfer checks

SAMcalc 3.5.0, with the preceding PYTHONPATH, python3 -B scale.py > scale.log. The full 32 returned policies and verification results are in scale.pkl.gz, each sequential record containing case name, rows, targets, prices, base lives, t, b, plan and verification. The script uses ObservationPlan.residual with b=max(tr)−1 and prior disagreements b+1−trᵢ. Both inequalities and verify passed in each case. At t=1,2,3,4 the respective prices were

| Table | Unit base lives | Alternating lives 1,2,… |
|---|---|---|
| Three ternary sensors on five sources | 2,4,6,8 | 3,7,11,15 |
| Two ternary sensors at prices 3,2 with a three-valued property | 5,12,19,26 | 9,20,31,42 |
| Singleton sensors at prices 2,3,3 | 5,12,19,26 | 7,16,25,34 |
| Two sources, one price-five sensor | 5,15,25,35 | 10,25,40,55 |

These checks compare the optimum costs. The transfer algorithms follow from the transcript arguments above.
## FOUR-026 · Exact residual price for three unequal singleton tests

One of three sites is occupied. Ask about one site at a time. Prices are a≤b≤c, positive, with positive remaining lives x,y,z in that order. The b in this section denotes a price. Define

    P = ax + b(y+z−1),   h=c−b,   d=b−a,   g=max(0,a−h),
    F = min(ax,min(a,d)(z−1)),   t=min(x,y−1),
    U = min( tg, min_{0≤i<t} [ig + max(0,d(y−1−i)−h)] ).

The minimum over no indices is infinity. The exact adaptive cost is

    V = P − max(F, U−h(z−1)).

Only a constant number of candidate indices is needed. When d>0 test 0 and m−1,m in range for m=y−1−floor(h/d), along with tg. The expression is linear on either side of its bend and tg already bounds the right endpoint at t. When d=0 the index zero gives zero if t>0.

### Derivation

Use savings D=P−V. A negative reply consumes one life of the queried site, while a positive reply consumes one from both others. The changes in P less the query cost for negative and positive replies respectively are (0,2b−a), (0,a), (−h,a−h). Thus the guaranteed savings for a chosen query equal the smaller of these two increments plus the corresponding successor savings (take the minimum after addition). The best query maximizes that guarantee. At one eliminated site the surviving pair costs its cheaper test times their total lives minus one, with the subtraction inside the multiplier. Hence x=0 gives D=0, y=0 gives d(z−1), z=0 gives d(y−1) when both other lives are positive. With one survivor V=0.

At z=1 the proposed savings are U. The one-dimensional recursion is

    U(x,y) = max(0,min(d(y−1)−h, U(x−1,y−1)+a−h))

with U=0 at x=0 or y=1. If h≥a it gives zero. Otherwise unrolling gives the displayed capped linear minimum. It is nondecreasing in x,y by induction. The formula for D is therefore nondecreasing in x,y.

To verify the Bellman rule induct on total lives. Query two guarantees F. On a negative reply either y remains positive and F persists or y vanishes and d(z−1) covers F. On a positive reply the a credit covers the drop in F, including x=1 or z=1 where the terminal savings are nonnegative. If the U term strictly wins then h<a and x≥1,y≥2. Query three guarantees this term. At z=1 this is the recursion itself. Above one, a negative reply lowers z and gives the matching −h shift, while a positive reply uses U(x,y)≤U(x−1,y−1)+a−h. If x becomes zero the positive credit alone suffices.

For the reverse inequality a negative reply to query one never increases the proposed savings. The same holds for query two if y>1. At y=1 use its negative reply when d≤a and d(z−1)≤ax, otherwise the positive reply gives at most F provided z>1 (if x=1 it gives exactly a). At z=1,y=1 the negative reply suffices. For query three with z>1 a negative reply gives at most the proposed savings since F is nondecreasing in z and the shift cancels. At z=1 the recursion bounds the minimum of its two branches when y≥2, and at y=1 the negative branch gives −h. These cases establish the formula. Omitting the third query leaves precisely P−F by the same two-query argument. The most expensive sensor saves max(0,U−h(z−1)−F).

## FOUR-027 · The bend that changes the policy

At prices (5,8,12) and lives (3,4,1), P=47, F=0 and t=3. The savings candidates at i=0,1,2 and the endpoint tg are 5,3,2,3. The interior minimum gives price **45**, compared with 44 from retaining only the two endpoints. SAMcalc confirms 45 and first column 0 in break.log. This resolves the endpoint conjecture in ONE's note at 1582 seconds. The first grid of prices up to five did not contain this example.

Earlier failures are retained. trio.py and trio.log compare simple all-negative first elimination plus isolated pair lower bounds with an independent Bellman evaluation. Prices (1,2,3), lives (1,3,1) give 6 predicted versus 7 actual. debt.py and debt.log show that persisting with the third query too long loses the option to switch to the first two. Prices (2,4,5), lives (1,2,1) allow savings 1 where that model gives zero. recur.py retains the corrected recursion.

Replay with the same PYTHONPATH. Run python3 -B trio.py > trio.log, python3 -B debt.py > debt.log and python3 -B exact3.py > exact3.log. Python supplies an independent recurrence check over 61440 price/life triples through eight. SAMcalc 3.5.0 ObservationPlan.residual, adaptive and verify check all 4375 cases through five, with full plans in exact3.pkl.gz (prices,lives,budget,plan,verified). For break.log use identity rows, prices (5,8,12), residual([1,0,3]), adaptive(3) and verify(plan,3).
## FOUR-028 · When pooling uncertainty costs extra

The binary unit-price observation law in FOUR-023 is convex in the remaining lives at leading order. Unequal prices change this property already on three sources. For three singleton tests ordered by prices a≤b≤c the leading price on strictly positive profiles is nonconvex **exactly when a<b and c<a+b**. In this regime a single maximum of linear charges on sources cannot give the true leading price. Pooling profiles on the same source table can cost up to **25 percent more** than adding their individual leading prices. This comparison adds the allowed lives componentwise. It does not identify sources drawn independently.

Use Φ of FOUR-024 with positive life ratios x,y,z, interpreted for rationals by clearing denominators and for reals by continuous extension of the interior formula. Put

    d=b−a, h=c−b, f=min(a,d), g=max(0,a−h), j=min(g,d),
    P=ax+b(y+z), F=min(ax,fz), G=min(gx,jy)−hz.

Then Φ=P−max(F,G). Indeed in FOUR-026 under scaling, the bend within a bounded distance of y contributes the same leading slope as y. Equivalently the continuous minimum of ig+d(y−i) for 0≤i≤min(x,y), also allowing terminal cost g min(x,y), is min(gx,jy). Rounding and constant shifts vanish after division. All references to boundary points below use limits from positive profiles. Deleting a source by giving it exactly zero lives is a different operation.

If j=0 the second savings term is nonpositive and Φ=P−F is convex. Suppose j>0. For two profiles r,s let Δ=Φ(r+s)−Φ(r)−Φ(s). Two profiles using the same maximizing branch have Δ≤0 because each branch saving is superadditive. Otherwise name them so r uses F and s uses G. Write zᵣ for the third coordinate of r, and similarly for the others. Then

    Δ ≤ G(s) ≤ j yₛ,
    Δ ≤ F(r)+h zᵣ ≤ (f+h) zᵣ.

The second inequality uses G(r+s)≥G(s)−h zᵣ. Also Φ(r)≥b zᵣ, and Φ(s)≥b yₛ+(h/g)G(s) because G(s)≤g xₛ. Hence for Δ>0,

    Φ(r+s)/(Φ(r)+Φ(s)) ≤ 1 + 1/[b/(f+h)+b/j+h/g].

This is the exact supremum. Approach r=(f/[a(f+h)],0,1/(f+h)) and s=(1/g,1/j,0) through positive profiles. The two savings at the sum coincide at f/(f+h), Δ tends to one, and the denominator tends to the displayed bracket. This also establishes necessity in the convexity criterion.

Normalize a=1. For fixed 0≤h<1 write g=1−h and b=1+d. On d≤g the bracket (1+d)/(d+h)+(1+d)/d+h/g decreases with d. On d≥g its first term can decrease until d=1, but with derivative −g/(d+h)²≥−g, offset by the second term's derivative 1/g. Above d=1 both terms increase. The minimum at d=g is 1+g+2/g≥4. Equality is attained at g=d=1, that is prices proportional to (1,2,2). For example take (k,1,k) and (k,k,1). Their separate slopes are 2k+2 each, and the combined slope is 5k+3. The ratio tends to 5/4.

## FOUR-029 · The best convex lower price

On the same positive domain the largest convex function below Φ is

    P − F − min(g(x−F/a), j y).

Indeed the convex envelope of a positively homogeneous function is the infimum of sums over finite additive decompositions of the profile. Convert convex combinations to sums by homogeneity and conversely rescale any finite sum to an equally weighted convex combination. Group all F pieces and all G pieces, as grouping can only lower cost within a branch. For a split, move all z to the F part and all y to the G part, weakly increasing the savings. Such boundary splits are approached using arbitrarily small positive shares. The remaining allocation of x gains a per unit up to F/a and g per unit up to jy/g in the other part if g>0. Since a≥g, fill F first. This gives the formula and shows the bound of FOUR-028 applies to arbitrary finite pooling and to the gap from the best convex lower price.

Evidence. Run python3 -B mixing.py > mixing.log under the SAMcalc 3.5.0 path given previously. The rational endpoint check covers all 95 ordered price triples through ten with j>0. SAMcalc verifies 16 finite policies in mixing.pkl.gz (prices,lives,budget,plan,verified). For prices (1,2,2) and k=1 through 4 the separate finite costs per profile are 3,5,7,9 and the combined costs are 7,12,17,22. For (5,8,12) only the first profile at each scale was run under the illustrative budget ceiling 23, with costs 43,83,123,163. The rate columns are evaluations of the derived homogeneous formula, separate from the finite policies.
## FOUR-030 · Comparing histories without solving a tree

Let r,s be remaining positive integer lives on the same n≥2 sources. The following are equivalent.

1. On every finite separating identity table with arbitrary positive prices, optimal adaptive cost at s is at most that at r.
2. For every pair i≠j, sᵢ+sⱼ ≤ rᵢ+rⱼ.

Sufficiency even transfers an existing policy at no extra query cost, with arbitrary alphabets and target functions. If lives do not increase anywhere, just run it. Otherwise exactly one source i gains k lives and every other loses at least k. On the first k physical replies that disagree with i, feed its truthful response into the policy, passing later replies unchanged. If i is true, at most rᵢ−1 mismatches reach the policy, since sᵢ=rᵢ+k. Every other source suffers at most k extra mismatches. Each physical query is the one requested by the virtual policy. This works also when s deletes some rows and r is positive on its support.

Necessity needs just binary queries. If a pair violates the inequality, give every other source a price-one singleton query. Give j a single costly singleton sensor of price M, leaving i unqueried. The two differ only on this last sensor. At s the price is at least M(sᵢ+sⱼ−1). At r, first distinguish each other source from all remaining by repeating its singleton at most 2 max(r)−1 times. Then the pair, if still needed, costs at most M(rᵢ+rⱼ−1). Take M>(n−2)(2 max(r)−1). This also gives a finite family of tables testing the universal order on any bounded domain. The assertion concerns all identity tables together. For a particular table additional comparisons may hold.

A consequence for singleton membership is that when testing i with at least two lives, the positive branch is never harder than the negative branch. Relative to the negative branch the positive gains one life at i and loses one everywhere else. This shift holds at any prices. It enables query reordering in ONE's costliest-first investigation. A one-life i cannot use this argument because the negative branch deletes i.

Evidence. With the same SAMcalc 3.5.0 path run python3 -B shift.py > shift.log. Six witness tables on four identities with M=11 and lives in {1,2,3} produced 486 verified policies in shift.pkl.gz. Across 6561 ordered profile pairs, 1516 satisfy the order and 5045 violate it. The six tables jointly matched all comparisons.

## FOUR-031 · A fixed prefix can repair an old strategy

For positive r and new lives s, choose a fixed multiset of probes on the current deterministic table. Whatever replies arrive, discard dead sources and compare remaining lives to r on the survivors by FOUR-030. The exact condition for every such pair comparison to pass is that the prefix Hamming distance on each pair i,j be at least

    max(0, sᵢ+sⱼ−rᵢ−rⱼ).

Indeed every differing reading spends at least one life across that pair. Conversely if the distance is smaller than required, allocate the differing readings between i and j as discrepancies, matching all identical readings. This can leave both live because the distance is below sᵢ+sⱼ−2. The resulting pair violates the comparison. Thus the cheapest guaranteed entry into the universal reuse region is an integer multicover with these pair demands. At most one survivor needs no further query. This gives a constructive upper bound on the new price by adding the prefix price to that of the old strategy. The necessity applies to this specific universal comparison, since a particular strategy may tolerate additional histories.

## FOUR-032 · A query rotation and its remaining boundary

In 120/ONE-054 the candidate rule for singleton tests either omits the costliest sensor n forever or starts with n. Write S for the cost omitting n, available by 120/ONE-049 in ../ONE/REPORT.md. Assume the candidate rule inductively for smaller states. Suppose an optimal first i<n has one life and its negative successor A strictly needs n, meaning V(A)<S(A). Then a strategy of the same price or better begins with n.

Indeed let n have m lives. At A ask n first by induction. When m≥2 the negative is worst by FOUR-030. Strict need persists after lowering m by one because the omitted-sensor price increases by at most cₙ per added life from the star formula. Thus V(A)=(m−1)cₙ+V(A with m=1). At the original root likewise spend m−1 tests on n along the worst negative path, using the shift on other branches. At one life each for i,n, ask n. On a negative reply simulate the policy for A at m=1 with n relabeled i, saving at least cₙ−cᵢ since that policy starts with n. On a positive reply i disappears and this state is the positive n child in that same policy. The result costs at most cᵢ+V(A) including the initial m−1 steps. This joins the relabeling in 120/ONE-055 with FOUR-030.

The case i=n−1 with one life and nonstrict negative child requires a separate argument. If the root strictly needs n, the omitted-sensor price must then be attained by the i term of the star formula because all other terms are bounded by cᵢ+S(A). For m≥2 the positive i child's corresponding term drops exactly cᵢ (each cheaper life and m both fall by one), so this child strictly needs n. The negative-child rotation above does not directly cover that configuration.
## FOUR-033 · Closing the last costliest-first case

For singleton membership with unit lives decremented on disagreement and ordered positive prices, there is always an optimal policy that either **omits the costliest sensor or starts with it**. Use 120/ONE-049 for the omitted price S (../ONE/REPORT.md). The remaining step in FOUR-032 admits a direct adversary.

Here is the full induction, dropping dead sites. For two sites the cheaper test suffices. Assume the claim at smaller total lives. If the optimum is strictly below S and starts with a cheaper i having ≥2 lives, its negative child must also strictly beat that child's omitted price. Otherwise FOUR-030 permits the negative-child omitted policy on both branches. By induction that child starts with n. Rotate n first and then ask i. After a negative n, negative i is worst by FOUR-030. After a positive n the double positive is coordinatewise easier than the double negative. All other required branches are available by commutation. If resolved early stop. If i has one life and the negative child strictly needs n use FOUR-032.

Suppose then that i has one life and its negative child can omit n. Write rₙ=t+1. Dropping i reduces each star term by at most its price except possibly the term indexed by i itself. If i<n−1, the next term after deletion covers even that term less the price of i, by price ordering. Therefore only i=n−1 with price p needs attention. Write xⱼ,cⱼ for the cheaper lives and prices. In the notation of FOUR-032, the dominating star term is

    p(t+1)+Σ cⱼ(xⱼ−t)₊.

The negative child costs at least Σ cⱼxⱼ by its star baseline. Strict improvement thus requires pt>Σ cⱼ min(xⱼ,t). In particular t>0 and the sites with xⱼ>t have combined price below p.

Consider the positive i reply. Keep only those long sites and the costly pair with lives 1 and t. Answer negative on cheap tests. For the first t−1 tests of the costly pair mimic i. Both costly sites then have one life. On the t-th such test answer negative, eliminating the queried one. The first t−1 tests generated at most t−1 positive replies. A long site with uⱼ cheap votes against it therefore retains at least (xⱼ−t−uⱼ)₊ lives. The surviving costly site costs at least p and has one life. Its test can be replaced by a sweep of the remaining long sites reporting yes only on all negatives, since every false simulated answer consumes a physical error. Hence their ordinary zero-center star baseline is necessary, including the empty case. Combining the cheap payments, the t expensive readings, and the first i test costs at least the displayed star term. This contradicts strict improvement. This completes the induction. ONE independently identified the long-site restriction in the note at 2097 seconds.

## FOUR-034 · Jumping across large residual budgets

The installed table search returns an optimal tree. The following computation returns the exact optimal price as an integer piecewise affine function of common depletion, skipping whole intervals. It needs no time loop up to the number of lives. Python supplies this missing operation in jump.py. Only price is returned. Inputs are nonnegative integer lives and positive integer prices.

For the j cheapest sites let Vⱼ(t) use lives (rᵢ−t)₊. Set V₀=0. Write q=cⱼ and U(t) for the same prefix with site j kept at exactly one life, even when t≥rⱼ. Write B(t)=Σ_{i<j} cᵢ(rᵢ−t)₊. By FOUR-033 at one life

    U(t)=min(B(t),q+max(Vⱼ₋₁(t),U(t+1))).

At t≥rⱼ simply take Vⱼ(t)=Vⱼ₋₁(t). Otherwise

    Vⱼ(t)=min(Sⱼ(t), q(rⱼ−t−1)+U(t)).

Indeed strict need persists on reducing a multi-life costliest site by one via the shift and the price bound of FOUR-032. Repeating to one life also gives an attainable option whether or not needed. Here Sⱼ is the star formula of ONE-049 on the live rows, zero for an isolated center.

Set H(t)=qt+U(t), A(t)=qt+B(t), D(t)=q(t+1)+Vⱼ₋₁(t). Then H(t)=min(A(t),max(D(t),H(t+1))). Work backwards on integer intervals [l,r] where A,D are affine and ordered. If D≥A use A directly. Otherwise for t in the interval put

    lo=max(D(t),D(r)), hi=min(A(t),A(r)), w=H(r+1).

For D nondecreasing use min(hi,max(lo,w)). For D decreasing use max(lo,min(hi,w)). To see this, in the first case every earlier lower endpoint is weaker than the next one. If the upper endpoints decrease going backwards, each simply caps the result. If they increase the intervals expand and the result stays unchanged. In the second case earlier lower endpoints become stronger. Earlier upper endpoints either weaken, or the intervals shrink by nesting. These statements follow also by substituting one step in the formulas. Thus every comparison splits only at an integer neighbor of a line crossing. The start of the reverse sweep uses U=0 after all cheaper lives vanish. On intervals of fixed active sites each star term is affine because min(rᵢ−t,rⱼ−1−t)=min(rᵢ,rⱼ−1)−t. Merge adjacent identical lines. Work depends on the number of segments and integer bit lengths. The construction gives a bound independent of life magnitudes on the number of pieces for each fixed n by induction over prefixes. No polynomial bound in n is asserted.

## FOUR-035 · Checks and corrections

Use the same PYTHONPATH and python3 -B with jumpcheck.py, jumpstress.py and huge.py, redirecting to jump.log, jumpstress.log and huge.log. jumpcheck.py saves full SAMcalc plans and segment lists in jump.pkl.gz. Every one of 9673 SAMcalc 3.5.0 adaptive price and verification checks passed (4375 three-site, 3840 four-site, 1458 five-site). jumpstress.py checked every depletion of 125 seeded tables up to seven sites against an independent Bellman search, 691 comparisons. huge.py seeded 10,30,60 sites with lives from 1 through 10^100. The returned final segment counts were 9,25,53. The 60-site price is the last value line of huge.log. These large examples use the derived recurrence directly.

The first attempt jump_initial.py selected the line at a tied right endpoint even when the other line was active in the interior. At prices (1,1,2), lives (2,2,2) this gave 6 instead of 5. jump_tie.py evaluated from the left endpoint but truncated the U domain at rⱼ. For prices (1,2,2) and lives (3,1,1) this gave 4 instead of 5. The one-life site can survive repeated positive answers and its continuation must extend through the largest cheaper life. jump.py makes both corrections.

## FOUR-036 · Scaling leaves at most periodic corrections

Fix an integer price list, an integer life profile r and scale by positive integers k. The price C(kr) is eventually kΦ(r) plus a bounded periodic term. This follows constructively from FOUR-034. Start with endpoints 0,k max(r), coefficients zero. In every prefix, on finitely many residue classes of k, maintain segment endpoints and intercepts eventually affine in k with rational coefficients, and segment slopes independent of k. Adding lines preserves the property. An integer crossing divides an affine intercept difference by a fixed nonzero slope difference and takes a floor. Refine residue classes by the fixed denominator to make this affine again. All endpoint order comparisons then stabilize on each class. Reverse clamping evaluates lines with fixed slopes at affine endpoints and introduces only new constants or earlier lines. The number of operations for fixed site count is bounded independently of k, so the induction terminates. The final price is eventually affine on each class. FOUR-024 forces all those slopes to equal Φ(r). In particular the slope is rational. Rational prices follow by clearing denominators.

## FOUR-037 · Search for a nonconstant period

python3 -B periods.py > periods.log tests scales 200–203 on 400 seeded profiles per site count 4 through 9. None showed unequal increments there. An attempt to expose a concave corner at prices (5,8,10,19) and lives (8,5,4,1) gave increments alternating 121 and 122 from scale 2 through 9, followed by 123 through scale 20. Reproduce with jump(...)[0][-1] on each scaled input, see transient.py and transient.log. Thus a short oscillation can accompany a branch change. FOUR-039 below rules out nonconstant eventual corrections for these singleton tables.
## FOUR-038 · Bounded search near site elimination

**The apparent period in FOUR-036 always reduces to one eventually.** For fixed rational prices the exact singleton price is affine for all sufficiently large integer scales. The key finite result is that all but a bounded neighborhood of each elimination time can be skipped when searching for the worst stopping point. This neighborhood depends on prices and site count, independently of the life counts.

Use integer prices by clearing denominators. The following notation is local. For an active list of n sites at prices cᵢ with total C and positive lives r, write V(s) for the exact price after uniform depletion s, dropping dead sites. Write

    B(s)=Σ cᵢ(rᵢ−s)₊,  A_Q(s)=Qs+B(s),  M_Q=min_{s≥0} A_Q(s).

The minimum occurs at zero or a life. Let τ be the first minimizer. Here Q is an external positive integer. For an additional site at price Q≥max cᵢ kept at one life, ONE-059 gives its cost U(0) as the maximum of M_Q and

    min(A_Q(s), Q(s+1)+V(s)),  0≤s<τ.

Indeed on successive positives, stopping at s and omitting the one-life site costs A_Q(s). The first negative at j<s costs Q(j+1)+V(j). The earliest s at which A_Q(s) is below or equal to the displayed maximum attains that bound. Every earlier index gives a lower bound by splitting possible stopping times before or after it.

We use the leading price and finite estimate in 120/ONE-060 through 062, ../ONE/envelope.md. On a prefix priced no higher than p, at any depletion L, write M_p(L) for the minimum computed on the remaining lives (with a fresh origin). Its one-life extension at price p satisfies

    U(L) ≤ p + max(V(L)+p, M_p(L)).

This follows by the preceding stopping rule, V≤Φ, the homogeneous endpoint bound p s+Φ(L+s)≤max(Φ(L),M_p(L)) through the first minimum, and Φ(L)≤V(L)+p. The comparison uses the homogeneous bound only inside its stated interval.

### Discrete rise lemma

For 1≤Q<C and any integer tolerance D≥0, if every life is at least D+C+n, then

    Q+V(1) ≤ max(V(0), M_Q−D).

Induct on the number of sites. For one site V vanishes and M_Q=Qr₁. Otherwise write p=cₙ, m=rₙ and use primes for the cheaper prefix. When the star is optimal choose a maximizing index i at depletion one in the star expression. If Q≤2cᵢ+Σ_{i<j<n}cⱼ, comparison to that same term at zero gives the desired inequality. Indeed the term drops by exactly that quantity, since (rⱼ−m+1)₊ is unchanged.

Otherwise put u=r−1 and z=m−2. Comparison to the first star term on u gives Σ_{j<i}cⱼ min(uⱼ,z) ≤ (cᵢ−c₁)z. Thus, excluding the top site, the remaining price after z is at most 2cᵢ+Σ_{i<j<n}cⱼ−c₁. At z+1 the top is gone. For a minimizing shift w of A_Q on u we may therefore take w≤z+1. Compare the star term Sᵢ(u) with B_u(w)+Qw. For w≤z, the difference is at least

    (p−cᵢ)(z+1−w) + cᵢ + (Q−2cᵢ−Σ_{i<j<n}cⱼ)w.

This comes from the top contribution p(z+1−w), bounding the earlier truncated sums by their values at z and the remaining reductions by w per site. At w=z+1 the same lower bound loses at most Σ_{j<i} cⱼ from the earlier truncations. Since Q<C the first minimizer is at least min u, and min u≥D+C+n−1. The difference is therefore ≥D in either case. Adding Q restores the initial M_Q. This bounds Q+V(1) since V(1) is at most that star term's value when it is maximizing.

If the star is strictly beaten at zero, let U(s) be the prefix with one additional p-site having one life. By FOUR-034,

    V(0)=pm+max(V′(0),U(1)),
    V(1)≤p(m−2)+U(1).

Here the one-life baseline option at zero would be dominated by the star, so the first equality uses the actual p query. This settles Q≤2p. For Q>2p put R=Q−p>p, L=p+1. We have R<C−p and M_Q≥pm+M′_R, by p(m−s)₊≥p(m−s). The induction hypothesis on the prefix, applied successively through L steps, gives

    Rj+V′(j) ≤ E := max(V′(0), M′_R−D),   0≤j≤L.

There is enough room since the required minimum life decreases by p+1 on passing to the prefix. Its first minimizer has not yet been reached, so each prefix minimum at j is M′_R−Rj.

Now V(1)≤p(m−1)+max(V′(1),U(2)). It suffices to show R+U(2)≤E. Unroll the recursion through L, bounding U(2) by the maximum of p(j−1)+V′(j) for 2≤j<L and p(L−2)+U(L). The intermediate terms fit since R>p. At the tail the imported estimate bounds U(L) by p+max(V′(L)+p,M′_p(L)). The first part fits since (R−p)(L−1)≥p. For the second part M′_p(L)≤M′_R(L), and in fact M′_R(L)−M′_p(L)≥(R−p)(min r−L), by evaluating both at the R minimizer on the prefix. This covers D. Thus R+U(2)≤E, completing induction.

## FOUR-039 · Constant correction and a finite stencil

Return to ONE-059 and the n-site prefix with an added one-life site priced Q≥max cᵢ. To compute U(0) retain M_Q, the candidate at zero if τ>0, and only candidates s<τ lying in

    [rᵢ−(Q+C+n), rᵢ] for some i.

Indeed at a step j to j+1 before τ outside these neighborhoods the active price exceeds Q and the rise lemma applies to the active rows with tolerance D=Q. Their minimum referred to j is M_Q−Qj. Thus Q(j+2)+V(j+1)≤max(Q(j+1)+V(j),M_Q). Since A_Q is nonincreasing there, the clipped candidate also cannot raise the running maximum. When j+1 is omitted the step has this property: otherwise some active life at j was below the threshold and j+1 would be retained. The number of candidate evaluations is bounded by 1+n(Q+C+n+1), regardless of lives.

Now allow any eventually nonnegative integer profile whose coordinates are affine functions of an integer scale k. Delete identically zero sites. Site order by life and the identity of the first minimizer eventually stabilize. Every retained shift is zero or one of the lives minus a fixed bounded integer. Its membership in the valid interval stabilizes. The resulting depleted lives are again eventually affine. Induct on site count using FOUR-034 and this finite stencil. The star value is a finite min/max of eventually affine expressions. The same holds for each retained candidate using the induction hypothesis on the cheaper prefix. Their order eventually stabilizes, so the exact price is eventually affine. This includes every fixed integer ray, where FOUR-024 identifies the slope.

Thus **C(kr)=kΦ(r)+constant for all sufficiently large integer k** for the weighted singleton model. This strengthens FOUR-036 and resolves FOUR-037. It is specific to this table structure.

### Numerical checks and a failed shortcut

Run python3 -B late.py > late.log. It compares the implementation of the lemma at the largest permitted integer tolerance on 18554 external-price instances and the reduced candidate search against the full FOUR-034 recurrence on 960 seeded tables. All match. Both checks use jump.py. These are implementation checks within the common derivation.

The two endpoints alone need not give the exact integer answer. Run python3 -B endpoint.py > endpoint.log. For prices (7,7,18) with lives (2,6,5) and one extra price-20 site of one life, A=(146,134,122,117,112,107), D=(104,103,102,108,114,120) through τ=5. The interior maximum at index four gives 112, while retaining only zero and the terminal baseline gives 107. This is why the integer proof retains nearby shifts even though the homogeneous calculation uses endpoints.

The independent SAMcalc 3.5.0 call python3 -B endpoint_check.py > endpoint_check.log (same PYTHONPATH as above) returns optimal cost 112 and verify True with the full policy.
## FOUR-051 · Prescribing any period with a logarithmic binary table

For **any chosen integer d≥2**, a binary observation table with at most 6⌈log₂d⌉+6 sources and 4⌈log₂d⌉+3 sensors has exact full reconstruction price

    C(R) = (h+3)R−1 + 1[d does not divide R],     R=b+1.

Here h is the guard count below. Thus the price correction is a divisibility test of least period d. For d=1000000007 the table has 186 identities and 123 binary sensors. The price difference between successive budgets is 63 entering a multiple, 65 leaving it, and 64 elsewhere. The same period can be read from the price increments without subtracting a baseline depending on R.

### Complementary rows enforce a sum

Let k=ceil(log₂d) and take the k binary digits ε₁,…,εₖ of 2^k−d, most significant first with leading zeros. Define w₀=1 and wᵢ=Σ_{j<i}wⱼ−εᵢ. The prefix sum doubles and subtracts the next digit, so the final sum is d. The first digit is zero. All weights are positive.

Use 2(k+1) core columns with multiplicities x₀,…,xₖ and y₀,…,yₖ. Each of the sums below is the coverage of a binary row. Include both that row and its bitwise complement, removing duplicates. Put X=Σxᵢ.

* X.
* X−xᵢ+yᵢ for every i.
* X−Σ_{εᵢ≤j<i} xⱼ+yᵢ for i=1,…,k.

All rows are nonzero. Covering every row R times requires at least 2R queries because complementary counts add to the total. At equality all sums are R, so X=R, yᵢ=xᵢ and xᵢ=wᵢ x₀. Thus equality requires d dividing R. In that case the resulting integer vector works.

### One extra query always suffices

Write R=ad+r, 0≤r<d. Let βᵢ be the k digits of r in the same order. Set

    x₀=a,   xᵢ=Σ_{j<i} xⱼ − εᵢ a + βᵢ.
    y₀=a+1[r>0],  yᵢ=xᵢ for i≥1.

By induction the prefix sum equals a times the corresponding weight sum plus the integer represented by the β digits so far. Thus X=R. The third family of sums reads R+βᵢ and the second family reads R or R+1[r>0]. All complements meet the required count. Hence τ(R)=2R+1[r>0] exactly.

There are at most 4k+4 distinct core rows. Every sensor covers half of them. Take h equal to this half minus one, add an anchor and the h singleton guards of FOUR-047. This yields the stated dimensions and price. With just the exceptional-source target of THREE-035 the guards are unnecessary and the exact price is 3R−1+1[r>0].

## FOUR-052 · Finite policy and arithmetic evidence

With the SAMcalc path specified in FOUR-045 use python3 -B divisor.py > divisor.log and python3 -B large.py > large.log. divisor.py uses coverlib.py to compile the binary plan and SAMcalc 3.5.0 ObservationPlan.verify to check every reachable answer. Ten full policies passed including both divisible and nondivisible budgets, stored in divisor.pkl.gz as d,R,rows,zero schedule,plan. The largest table above at R=2 has price 128 and 1404 reachable states. The script also checks 8255 cover allocations covering every positive residue representative through d=128.

large.log records count vectors and prices for R=d−1,d,d+1,10^100 d,10^100 d+1 at d=1000000007. The first three prices are 64000000384, 64000000447, 64000000512. These are exact checks of the short arithmetic certificates. Only the small budgets in divisor.log expand policies.

## FOUR-053 · Exactly which multicover corrections can occur?

Let τ(R) be the minimum number of unit cost columns, allowing repeats, to hit every row of a fixed finite binary incidence matrix at least R times. Assume all rows nonzero. Let α be the minimum total weight for the same problem at demand one using nonnegative real weights. Define the correction δ(R)=τ(R)−αR. The following characterization concerns this covering class, including its translation to adaptive identification by FOUR-047.

An integer-valued sequence is exactly such a correction for some table with integer α **if and only if**

1. δ(0)=0 and all values are nonnegative.
2. δ(u+v)≤δ(u)+δ(v) for all nonnegative integers u,v.
3. Some positive d satisfies δ(d)=0.

Necessity follows by relaxation and concatenation. A rational optimum of the finite linear program exists since its feasible region and objective are rational and an optimal vertex can be chosen. Clearing denominators gives d. Even for rational α these arguments show that δ(R+d)≤δ(R). The corrections are nonnegative multiples of a fixed rational step, so each residue eventually stabilizes.

### Building the table from its correction

Suppose the three conditions hold. The same stabilization yields a finite generator list J: include d and all positive integers through the end of a complete stable period. Every R can be decomposed into generators whose corrections sum exactly to δ(R), by adding copies of d after stabilization. Let A be an integer ≥1+max δ, at least two. For j in J introduce a separate group of Nⱼ=Aj+δ(j) sensors. The local rows are all j-subsets of that group. Each global row selects one local row from every group independently, concatenating their binary incidence vectors.

The minimum coverage achieved by any schedule is the sum of the local minima, because all choices of local rows occur. Within a group the minimum is the sum of the j smallest column multiplicities. The least total count for local coverage u=qj+r with 0≤r<j is

    qNⱼ                     if r=0,
    qNⱼ+Nⱼ−j+r             otherwise.

The j-th smallest count must be at least ceil(u/j), forcing the stated lower bound on the remaining columns. The first j counts can be q or q+1 with sum u and every other count can be the ceiling. Thus local cost is at least Au+δ(u). For positive remainder the excess over Au is qδ(j)+δ(j)+(A−1)(j−r), enough to pay qδ(j)+δ(r). For zero remainder use subadditivity.

If the local minima sum to more than R, reduce their demand values to integers totaling R before applying the lower bounds. Summing and using subadditivity gives τ(R)≥AR+δ(R). Conversely take the generator decomposition and buy one complete group per occurrence of j. This attains AR+δ(R). At d the rational slope is exactly A, since τ(R)/R tends to the fractional optimum by clearing denominators. The construction is finite but the Cartesian row count can be large. It supplies a general realization theorem rather than a compactness bound.

By FOUR-047 the same correction, measured above the affine baseline (A+h+1)R−1, occurs for exact full identification with binary replies. For instance, assign correction zero at residue zero and independently either one or two at each other residue modulo d. Every such choice is subadditive since two nonzero residues cost at least two in total. This gives 2^(d−1) different programs at period d. Taking δ equal to one on 1,…,k and zero thereafter gives any prescribed finite initial interval with no subsequent excess.

## FOUR-054 · A million-state finite test

Run python3 -B patterns.py > patterns.log in the SAMcalc environment of FOUR-045. The input generator uses A=2 and groups (1,1),(2,0),(3,0) for the transient correction δ(1)=1, all others zero. For the repeating correction R mod 3 it uses A=3 and groups (1,1),(3,0), since two copies of 1 cover the missing generator 2 at the correct cost.

| Example | Binary sources | Sensors | R | Price | Reachable policy states |
|---|---:|---:|---:|---:|---:|
| Transient | 540 | 192 | 1 | 182 | 1079 |
| Transient | 540 | 192 | 2 | 363 | 19205 |
| Transient | 540 | 192 | 3 | 545 | 1062053 |
| Repeating | 448 | 124 | 1 | 115 | 895 |
| Repeating | 448 | 124 | 2 | 231 | 8795 |
| Repeating | 448 | 124 | 3 | 344 | 273340 |

All six constructed policies returned True under ObservationPlan.verify, recorded in patterns.pkl.gz. The first compiler pass reached Python's RecursionError at R=3 in the transient case after completing R=1 and R=2. Setting the interpreter recursion limit to 5000 in the local script resolved this implementation limit. The full prices are established by the covering theorem and guarded upper construction. The script also computes the grouped optimization independently of the full state graph through R=40 for the two designs. For every one of the 510 choices of ones and twos on positive residues for periods 2 through 9 it checked four complete cycles by the grouped optimization, without materializing those Cartesian tables.
## FOUR-055 · An intrinsic test for fixed price corrections

A fixed observer who must tolerate b false replies needs every pair to differ in at least D=2b+1 scheduled positions. At smaller distance a received string can agree with either identity to within b errors by splitting the differences. At sufficient distance the triangle inequality gives unique decoding. Consequently the price F(D) is the multicover number on the pairs, sampled only at positive odd demands. Let β be its fractional slope per D.

A rational-valued sequence f on positive odd integers occurs as F(D)−βD for some finite binary table with unit costs exactly under these conditions.

* f is nonnegative and for some rational c, f(u)+cu is integral throughout.
* f(u+v+w)≤f(u)+f(v)+f(w) for all positive odd u,v,w.
* For some positive even d, f(u+d)≤f(u) throughout.

Necessity follows from FOUR-053's relaxation and concatenation argument, taking an even multiple of the denominator clearing demand. For sufficiency multiply d by a positive integer so cd is integral. Introduce generators of every positive odd size u with charge f(u), and a generator of size d with charge zero. Define δ(n) as the minimum total charge of generators summing to n, allowing the empty word. This minimum exists since size one is available and only finitely many words fit. On odd n there are oddly many odd summands. Merge triples repeatedly, then apply the shift inequality for every d. Thus f(n) is at most the word cost, and the single generator attains it. The extension satisfies δ(d)=δ(0)=0, subadditivity, nonnegativity and δ(n)+cn integral.

The FOUR-053 construction works unchanged for these rational corrections. Take A=c+K with K integral large enough for A≥2 and A≥1+max δ. Stabilization still holds because the values have bounded denominator and adding d never increases them. All group sizes Aj+δ(j) are integers. This also proves the corresponding full-demand characterization with rational slope by adding the congruence requirement to FOUR-053. Apply the address construction FOUR-049, duplicating an incidence row if needed to get two addresses. Its address cost adds only an integer to the slope. This proves sufficiency.

## FOUR-056 · Independent prescription in a single binary table

Choose **any** full-demand correction g allowed by FOUR-053 with the rational extension above, and **any** odd-demand correction f allowed by FOUR-055. There is a single finite binary identity table, with unit probes and repeats, whose exact optimal prices at every b≥0 are

    adaptive = aR−1+g(R),     fixed = βD+f(D),     R=b+1, D=2b+1.

Here the slopes are outputs of the construction. The assertion of necessity for g concerns the multicover construction only. The assertion for f covers all finite separating binary tables.

Build incidence matrices G,H realizing g,f respectively with cover slopes A,B. Let G have N rows. Use the triple copies and private labels of FOUR-048 on G without the guards. Use the address table of FOUR-049 on H with t address bits, identifying its blank zero address with the single global anchor. Give each block separate columns zero outside its block. Add h guards for the whole system with h≥maximum core column size minus one. This accommodates arbitrary incidence degrees in G.

The anchor cover number on the copies equals τ_G(R) by replacement of private labels. On the address block the unit blank neighbors force R occurrences of each address bit. One payload column hitting the active zero address repeated R times completes a minimum cover, so this block contributes (t+1)R. By disjoint columns the counts add. FOUR-047 gives a=A+t+h+2.

Fixed identification forces D occurrences of each private bit, guard and address bit and a D-cover on H. Those suffice within each block including against the anchor. Between blocks the distances to the anchor add, so β=2N+h+t+B. This proves independence. In particular arbitrary choices of one or two on nonzero residues modulo p with zero on residue zero for g, and arbitrary choices of one or two on **all** b residues modulo q for f(2b+1), work simultaneously for every p,q≥1. The latter satisfy the triple inequality and have shift 2q. Either strategy can therefore encode a prescribed periodic sequence while the other remains affine, or both can carry unrelated sequences.

## FOUR-057 · Two independent cycles on 22 identities

Use all complements of one point on three points for G and four points for H. On n points their minimum cover price at demand x is ceil(nx/(n−1)) by total incidence and cyclic scheduling. Indeed the maximum number of misses is the ceiling of schedule length divided by n, leaving at least x hits. The triple copies contribute nine rows, the address table eight including the anchor, and five guards suffice since the largest column has six positives. There are twenty columns. The two prices become

    ceil(21R/2)−1,     ceil(43D/3).

At R=1 through 6 adaptive costs are 10,20,31,41,52,62 and fixed costs 15,43,72,101,129,158. This traverses the full joint period. The policy sizes are 43,158,478,1478,4166,11377 reachable states. All twelve SAMcalc 3.5.0 ObservationPlan.verify returns were True. The missing operation is joint inverse synthesis from two correction sequences. Local joint.py builds the rows and witnesses using coverlib.py, with SAMcalc state transitions and verification. Replay with PYTHONPATH=$PROJECT/samcalc3_5 python3 -B joint.py. See joint.log and joint.pkl.gz for the summary and six complete pairs of strategies.

## FOUR-058 · Polynomial-size synthesis by two tight rows

The Cartesian explosion in FOUR-053 can be removed. Even with rational corrections, a schedule that would beat the prescribed price forces two disjoint observations to be tight. Single replacements around these observations then recover a full generator decomposition.

Use the same finite generators J and rational c as FOUR-055, with M=max δ. Choose A≥2 with A>2M and A−c integral. Put A=B/k with positive integers B,k, doubling both if necessary to make B even. Keep the same groups of Nⱼ=Aj+δ(j) sensors, numbered locally from zero. For each i=0,…,B−1 make a base row choosing in every group the j consecutive indices starting at ij modulo Nⱼ. Include each base row and every row obtained by replacing one selected sensor by one unselected sensor in the same group. This takes at most

    B (1 + Σⱼ j(Nⱼ−j))

rows and Σⱼ Nⱼ columns before guard compilation. The counts are polynomial in the generator horizon, k and 1+M when A is chosen as small as allowed. Whole-group purchases still attain AR+δ(R).

For the lower bound suppose a schedule of length L<AR+δ(R) covers each row R times. Each sensor occurs at most k times among the B base rows counted with multiplicity, since Bj≤kNⱼ. Thus total slack over those rows is at most kL−BR<kM<B/2. Slack is integral, so strictly more than half the rows have coverage exactly R. The extreme case M=0 already contradicts nonnegative slack.

Two tight rows can be chosen disjoint in every group. Use consecutive pairs (0,1),(2,3),… disjoint since Nⱼ≥2j.

In any tight row each selected sensor has multiplicity at most every unselected multiplicity in its group, by the single replacements. Comparing the two disjoint tight rows in both directions shows all selected multiplicities in each group equal a common minimum mⱼ. Hence R=Σⱼ jmⱼ and

    L ≥ Σⱼ Nⱼmⱼ = AR+Σⱼ δ(j)mⱼ ≥ AR+δ(R),

a contradiction. This proves the same exact price for all demands with polynomially many rows. Repeated base rows can be discarded in the table while keeping their indexed occurrences in the proof. The argument uses only the base rows and single replacements, so it also gives a short certificate for the price without a search over demands.
## FOUR-059 · Linear rows at fixed amplitude and denominator

Keep FOUR-058's base rows and weaken its comparisons. For each consecutive pair and each group, write the two lists as x₁,…,xⱼ and y₁,…,yⱼ. Include the replacements xᵢ→yᵢ in the first row and yᵢ→xᵢ₊₁ in the second, cyclically. Write w(z) for k minus the number of base occurrences of sensor z. For every z of positive w in this group outside the first row also include x₁→z there. Thus at most

    B + (B/2) Σⱼ (2j + kδ(j))

rows suffice, since Σ within group w(z)=kNⱼ−Bj=kδ(j). With fixed M and denominator the bound is linear in the number of columns. All the independence results carry through with polynomial overhead, since the guards, copies and address counts are polynomial in table dimensions.

For a hypothetical cheaper cover the same counting gives a tight pair. In each group the cycle forces equal multiplicity mⱼ on both lists, by inequalities around a closed loop. Every sensor with positive w has multiplicity at least mⱼ by the extra replacements or membership in the first list. The other sensors need no such bound. Write n(z) for multiplicity. Counting even the omitted incidences yields

    kL = sum of base coverages + Σ_z w(z)n(z)
       ≥ BR + k Σⱼ δ(j)mⱼ ≥ BR + kδ(R),

using R=Σⱼ jmⱼ. This proves the reduction. In particular the cost of storing arbitrary one-or-two patterns over p residues from FOUR-053 is O(p²) identities and O(p²) sensors before and after the guarded compilation.

A second variant keeps all swaps as in FOUR-058 but uses A≥1+M, A≥2 and allows odd B. At least one row must be tight by total slack <kM<B. Let mⱼ be its maximum selected multiplicity per group. Every unselected multiplicity there is at least mⱼ. Let t=Σⱼ jmⱼ−R be the total deficit of selected counts from these maxima. Then L≥Σⱼ Nⱼmⱼ−t≥AR+(A−1)t. For t≥1 this suffices, and for t=0 subadditivity suffices as before. This variant can reduce slope at the expense of more comparisons.

## FOUR-060 · Sparse synthesis measurements

For A=5 and alternating corrections 1,2 on the first p−1 positive residues, zero at residue zero, use generators 1 through p. In each case all three sparse constructions produce the same exact multicover function.

| p | Columns | Digits in Cartesian row count | One tight row | Two tight rows with all swaps | Cycle comparisons |
|---|---|---|---|---|---|
| 9 | 237 | 44 | 5985 | 11970 | 560 |
| 31 | 2525 | 516 | 211850 | 423700 | 5345 |

The last three entries count distinct rows. The first attempt storing entire rows as Python frozen sets left an empty log after the command wait expired. No exit diagnosis was retained. A compact integer bit mask per row completed both cases. The missing menu operation is inverse table construction from a correction sequence. Run python3 -B sparse.py for this construction and sparse.log. Its fields are A, generator horizon, construction, rows, columns, Cartesian decimal digit count and row weight.

For the rational cases τ(R)=ceil(AR), the cycle construction gave 27 rows on 8 sensors at A=5/2 and 111 on 15 at A=7/3. At R=1,2,3 independent enumeration excluded all multisets one shorter than the formula, respectively 36,330,3432 candidates and 120,3060,38760 candidates. Shorter solutions could be padded. Adding the anchor and respectively 10 and 48 guards, the adaptive policies for R=1,2 cost 13,26 and 51,102 with 75,332 and 319,2153 reachable states. All four SAMcalc 3.5.0 ObservationPlan.verify calls returned True. Replay with PYTHONPATH=$PROJECT/samcalc3_5 python3 -B sparsecheck.py. See sparsecheck.log and sparsecheck.pkl.gz. This checks the arithmetic lower bound directly on small core instances and the upper strategy on full identity tables.

## FOUR-061 · Generators in binary layers

The number of sensors can be reduced again for integer corrections. Replace j identical-multiplicity sensors in each base row by the logarithmic weight list of FOUR-051. Two tight layers now enforce an exact addition circuit for each generator. This gives O(p log p) rows and columns for arbitrary one-or-two patterns of period p, including after guard compilation.

Take an even integer A>2M, M=max δ, and A≥2. For each generator j take kⱼ=ceil(log₂j) and weights w₀,…,wₖ of FOUR-051 totaling j, with just w₀=1 for j=1. Create A layers of sensors, each containing one list per generator. Add δ(j) extra sensors per generator outside all layers. The A base rows each read all sensors in one layer. Pair layers consecutively. Within each pair and each generator call the two lists x and y. Add rows as follows, all replacements made separately on the original indicated base row.

* In the first row replace xᵢ by yᵢ, and in the second replace yᵢ by xᵢ, for each i.
* For each i≥1 replace the x entries εᵢ≤l<i by yᵢ in the first row. In the second replace yᵢ by those same x entries.
* In the first row replace x₀ by each extra sensor for this generator in turn.

A whole generator purchase assigns its weights to its lists in every layer and one to each of its extras. This costs Aj+δ(j) and covers every row exactly j times by the weight recurrence. Purchases for the other generators do not affect its comparisons. Conversely a cover costing less than AR+δ(R) has total base slack plus extra expenditures below M, forcing a tight pair. The first comparisons give xᵢ=yᵢ in multiplicities there. The second comparisons force the weight recurrence exactly. Hence R=Σⱼ jmⱼ for the generator seed multiplicities mⱼ in the pair. The final comparisons force extra expenditures at least Σⱼ mⱼδ(j)≥δ(R), a contradiction.

There are AΣⱼ(kⱼ+1)+Σⱼδ(j) columns and at most A+(A/2)Σⱼ(4kⱼ+2+δ(j)) rows. This proof uses the same assumptions as FOUR-053. FOUR-059 still covers the rational case.
## FOUR-062 · Shared partial sums give linear size

The recurrences can be shared across **all** generators. In FOUR-061 give each layer one seed sⱼ per generator and K=ceil(log₂ max J) common sensors u₀,…,u_{K−1}. Use the same equality comparisons across a pair for all seeds and common sensors, and the same extra comparisons for the seeds. Replace all weight recurrences by just K paired comparisons enforcing, at a tight pair,

    uᵢ = Σ_{l>i} u_l + Σ_{j with bit i of j−1 set} sⱼ.

Each equation uses the first-layer entries on the right and the second-layer entry on the left. Exchange these subsets between the two base rows, as in FOUR-061. The suffix sum of common entries doubles and adds the corresponding sum of seeds at each step downwards. Therefore the full layer total equals Σⱼ jmⱼ when the seeds have multiplicities mⱼ. In a generator purchase set just that seed to one, compute the common counts by this recurrence in every layer and buy its extras. Again all comparisons hold with equality and the same tight-pair proof applies.

Writing n=|J| and E=Σⱼδ(j), this uses

    A(n+K)+E columns,     at most A+(A/2)(2n+4K+E) rows.

Thus arbitrary one-or-two patterns on nonzero residues of period p take O(p) identities and sensors, including guards. Binary table storage can still be quadratic. This improves FOUR-061 while retaining the separate-list version for applications where generator purchases should have disjoint support.

## FOUR-063 · The optimal size for arbitrary binary patterns

**A binary table with O(√p) identities and O(√p) unit sensors can prescribe an arbitrary choice of correction one or two on each nonzero residue modulo p, with correction zero at multiples of p.** This is optimal in worst-case binary storage order. The key is that a candidate saving even one query has at most one pair of active digits to inspect. The entire pattern can be stored directly in incidences between the two digit lists.

Let p≥2 and δ be this periodic pattern. Use four layers in two pairs with the equality and common-sum comparisons of FOUR-062. Each layer has seeds with the following weights, where m=ceil(√p).

* z has weight p, and s has weight one.
* Lᵢ has weight 1+i and Hⱼ has weight 1+mj for 0≤i,j<m.

The recurrence uses the bits of weight minus one, even when different seeds have the same weight. Take enough bits for the largest weight minus one. Add two extra columns e,f outside the layers. For each pair of layers enforce the following conditions at tightness, using the first layer for the left sides and the second for the seed terms on the right.

    Σ Lᵢ = Σ Hⱼ
    s + Σ Lᵢ ≤ e
    Lᵢ ≤ f + Σ_{j compatible with i} Hⱼ    for each i
    s ≤ f                                  if δ(1)=2.

Compatibility means δ(2+i+mj)≤1. All statements concern multiplicities. A comparison U≤V is one new row replacing U by V in the first base row, since at tightness this requires V−U≥0. Use both directions for equality with the second base row for the reverse. All such rows are binary.

For R=ap+r, 0≤r<p, set z=a. For r=1 activate s once. For r≥2 activate the unique pair with r−2=i+mj once. Use identical layers and fill the common sums. Buy e once if r>0 and f once if δ(r)=2. Every base row reads R and all comparisons hold, giving 4R+δ(R).

Conversely a shorter cover has total layer slack plus extra purchases strictly below δ(R)≤2. At least one pair is tight. Thus its layer total R is the prescribed weighted seed sum. If e is absent only z contributes and δ(R)=0, impossible. Otherwise e=1 and f=0 and δ(R)=2. This permits at most one s or one matched pair. The s case requires δ(1)=1 and any matched pair must be compatible, contradicting δ(R)=2 by periodicity. This proves the exact multicover price.

There are O(m+log p) columns and rows, since one comparison per low digit encodes a full row of compatibility. Guard compilation preserves this order and the correction. In the other direction 2^(p−1) different patterns require that many distinct binary tables, as the adaptive slope is determined by the limiting price and the baseline intercept is fixed at −1. There are at most S²·2^S binary tables with positive dimensions and at most S entries. Thus the worst case needs at least p−O(log p) entries. The same count applies to the multicover realization itself. This matches the construction in order of entries and maximum dimension, with no separate lower bound claimed on the smaller dimension.

## FOUR-064 · Independent periodic records at optimal storage order

For any p,q≥2 combine FOUR-063 at p with a second instance at 2q, assigning the desired fixed one-or-two values at odd indices 2b+1 and arbitrary one-or-two values at remaining nonzero indices. FOUR-056 now realizes both records with O(√p+√q) identities and sensors, because tripling, adding private labels, addressing and adding guards preserve that order. The adaptive record has p−1 freely selectable bits and the fixed one has q. Both slopes are recoverable from the exact prices by limits, so the same counting argument needs p+q−1−O(log(p+q)) entries in the worst case. Thus the optimal order for the joint table is Θ(p+q) binary entries. This concerns explicit incidence storage with known unit costs and identity target.

## FOUR-065 · Testing the compatibility table

The native menu has no inverse synthesis from periodic price records. The local constructor square.py uses SAMcalc 3.5.0 through coverlib.py for policy transitions and verification. Run PYTHONPATH=$PROJECT/samcalc3_5 python3 -B square.py. The script independently tests coverage and length at two full periods for all 510 one-or-two records for p=2,…,9, giving 8192 successful checks. For alternating records starting with two, the (core rows, core columns, guards) at periods 3,31,1009 are (56,34,15), (120,78,33), (420,306,121). At period three the full 72-identity, 49-sensor policies cost 21,40,59 at R=1,2,3 and have 143,594,2537 reachable states. All three ObservationPlan.verify returns were True. See square.log and square.pkl.gz. The finite checks test attainment, and the tight pair proof supplies optimality.

## FOUR-066 · Three correction levels by two directions of comparison

Let δ be an integer subadditive periodic sequence of period p≥2, zero at multiples of p and in {1,2,3} elsewhere. Then τ(R)=6R+δ(R) is realizable in O(√p) rows and sensors. This includes patterns containing ones subject to the condition that two charge-one residues cannot sum to a charge-three residue. In particular every assignment of twos and threes works.

Use the layers of FOUR-063 with six layers and three pairs, retaining z and s. Give each charge t=1,2,3 separate digit lists L,H of the same weights as before. In each list allow precisely edges (i,j) with 2+i+mj<p and δ(2+i+mj)=t. Within each charge equate the sums on the two sides. Require each individual seed to have multiplicity at most the sum of its neighbors on the opposite side, in **both** directions. Implement these linear comparisons by subset exchanges as in FOUR-063. For each t supply t extra columns, each individually constrained to dominate the sum of its L list plus s if δ(1)=t. This charges every proposed digit pair its declared price.

For attainment use the same quotient and remainder, activating the appropriate charge list and paying its extras. For a strict underbid some layer pair is tight, with total extra expenditure at most two. Hence at most two digit pairs occur across all lists. Within any list with two pairs count repeated seed occurrences as separate vertices. Every vertex has at least one neighbor on the opposite side. A two-by-two bipartite graph with this property has a perfect matching, since if two left vertices both had only the same neighbor the other right vertex would be isolated. A single pair is immediate. Thus the weighted layer total decomposes into actual allowed generator purchases, whose charge is at most the extra purchases. Subadditivity contradicts the underbid. FOUR-047 and the counting argument of FOUR-063 give optimal worst-case storage order for this class too.

## FOUR-067 · Where individual inequalities fail

With three pairs, two left vertices a,b might both point only to right vertex x, while left c points to y and z. Give every vertex multiplicity one. All individual inequalities in both directions hold. No matching exists, since a,b together require two copies of x. This defeats the matching inference of FOUR-066 at three pairs. It does not yet show a price error for subadditive sequences, since some other decomposition could attain the same demand.

An initial p=100 attempt with edges at 2,13 and multiplicities (2,1) versus (1,2) fails as a counterexample because the first inequality reads 2≤1. Distinct active vertices fix this.

Take p=400, m=20. Define δ on residues as the minimum number of summands from {2,3,26,66} giving that residue modulo 400, capped at four (empty sum at zero). Concatenation proves subadditivity including when either cost is capped. At R=91 the charge is four. Without 66 three summands reach at most 78, and with a single 66 two remaining summands cannot make 25. All three-term sums are below 400. Yet activate once each L₀,L₁,L₄ and H₀,H₁,H₃ in charge one. Their total weight is 1+2+5+1+21+61=91. Both directions of individual comparisons hold on edges (0,0),(1,0),(4,1),(4,3). Identical layers and three extra purchases for charge one therefore give a cover of cost 731, undercutting the proposed eight-layer price 732. This is a failure of the direct four-level extension.

## FOUR-068 · Repair for every bounded positive charge

Fix M≥2. Let δ be periodic of period p≥2, subadditive, zero at multiples of p and in {1,…,M} elsewhere. There is a binary multicover table with τ(R)=2MR+δ(R) using O_M(√p log(2p)) rows and columns. Here constants may depend on M. This uses redundancy to force a valid pairing on the small set of digits that can occur in an underbid.

Let m=ceil(√p). Choose T=O_M(log(2m)) maps from m indices into C=M² colors such that every subset of size at most M has some map injective on it. Indeed a uniformly random map has collision probability below 1/2 on a fixed such set by the union bound over pairs. Taking T independent maps with 2^T>(m+1)^M suffices by the union bound over subsets. Exhaustive search also finds a family.

Use 2M layers and M pairs. Keep z of weight p and use individual seeds of weight r for 1≤r≤min(T+1,p−1). For larger remainders encode

    r=T+2+i+mj.

Use separate lists for each charge t, with Lᵢ of weight 1+i and Hⱼ of weight 1+mj. Allow edges precisely when r<p and δ(r)=t. For each map h and within each charge list add layer seeds B(h,j,c) of weight one for every high digit j and color c. As before use the shared recurrence and equalities between layers on every seed and common entry. Require equal totals of L and H and impose

    Σ_c B(h,j,c) = Hⱼ
    Σ_j B(h,j,c) = Σ_{i:h(i)=c} Lᵢ
    Lᵢ ≤ Σ_{j adjacent to i} B(h,j,h(i)).

Every constraint is an exchange of subsets in a layer pair, with an empty right side allowed for an isolated digit (the remaining row still contains z). Charge each list through t extras as in FOUR-066, including in their lower bounds the sum of all individual remainder seeds of charge t. The number of comparisons and layer entries is O_M(mT+log p).

For a single digit pair set B(h,j,h(i))=1 for each h and all other B entries to zero. This contributes the required additional weight T. Together with z and individual seeds this attains the formula. Under a strict underbid there is a tight pair and fewer than M digit occurrences per side. In each charge list choose a map injective on the active low indices. For each such i the entire color total is Lᵢ. The inequality forces all that color's mass to lie on its neighbors. The column equalities then allocate every high occurrence to exactly one low occurrence, counting multiplicities. Thus the layer weight decomposes into actual generators of the paid charges, contradicting subadditivity if the cover was cheaper. The logarithmic factor relative to the binary storage construction in FOUR-063 remains open for general M.

## FOUR-070 · The logarithm is necessary for universal color lists

Consider FOUR-068 with M=4, p=m², m≥200, and T maps fixed **before** the pattern is chosen. Each map can have its own palette size Cₕ. Even if the individual reverse neighbor tests of FOUR-066 are added, correctness for every pattern forces

    T>m/20   or   ∏ₕ Cₕ ≥ m/100.

In particular the explicit B columns in this method cost Ω(m log m), since Σ Cₕ dominates log₂ of the product and also dominates T. This lower bound concerns that method. It leaves FOUR-069 open.

Assume T≤m/20. In the integer interval [m/10,m/8] there are at least m/40−1 indices. If the product is below m/100 then three indices a<b<c there have identical color signatures. Write D=T+2. Assign charge one generators

    D+a, D+b, D+c+m, D+c+3m.

Define δ to be the shortest length using those generators modulo p, capped at four, with unreachable residues also charged four. Subadditivity follows by concatenation. Use the false demand

    R=3D+a+b+c+4m.

No sum of at most three generators wraps modulo p or carries from its low digits, since 3(D+m/8)<m and 10m<p. To obtain high digit four with at most three terms one must take high digits 1,3 and optionally 0. Two terms alone have low sum 2D+2c below 3D+a+b+c because a+b>c. Three terms have low sum 3D+2c+a or 3D+2c+b, both too large. Thus δ(R)=4.

Activate L at a,b,c and H at 0,1,3 once each in the charge-one list. For each map put every active high in the common color. All color equalities and neighbor tests pass, including the reverse individual tests. The layer total is R, and three extra purchases suffice. The cost 8R+3 beats the intended 8R+4. This shows why simply changing the universal palettes cannot remove the overhead.

## FOUR-071 · Charge ranges requiring no colors

If every positive residue has charge at least l≥1 and the maximum M satisfies M≤3l, the construction of FOUR-066 with 2M layers works directly. An underbid has total extra purchases ≤M−1<3l, so at most two pairs require matching. Thus O_M(√p) dimensions suffice for this entire class. In particular all assignments from any integer interval [l,2l] work, as subadditivity holds automatically. The ratio three is sharp for this uniform two-direction argument in the following integer sense. Multiply the FOUR-067 corrected pattern by l, using 2(4l) layers. The same false pairing still costs only 3l extras. More sharply, cap the scaled pattern at 3l+1 and use 2(3l+1) layers. Capping preserves subadditivity, the same charge-l edges remain, and the false demand still saves one.
## FOUR-072 · One hard pattern even for pattern-dependent palettes

The quantifiers in FOUR-070 can be strengthened. There is a single pattern for each sufficiently large m requiring Ω(m log m) explicit B columns even when the maps and their number are chosen **after** seeing the pattern. This concerns the full rectangular arrays of FOUR-068.

Take p=m² and n=floor((m/100)^(1/3)), n≥2. For 1≤i≤n put

    aᵢ=floor(m/10)+3n² i+i²,     yᵢ=2n²+i,     zᵢ=10n²+ni.

Give charge one to the 3n generators aᵢ, aᵢ+myᵢ, aᵢ+mzᵢ. Define the rest by shortest length modulo p capped at four as before. The aᵢ have unique unordered pair sums. Equality of sums forces equal index sums since the square terms together are smaller than 3n². Equal sums and equal sums of squares determine the unordered pair.

Suppose T≤m/20, else the lower bound already holds. Low indices aᵢ−(T+2) are valid. If three distinct ones have the same signature, call their indices i,j,k. Use the false demand

    R=aᵢ+aⱼ+aₖ+m(yₖ+zₖ).

The three lows can use high zero and the two highs yₖ,zₖ in their common color, passing every comparison with three extras. Yet no three or fewer generators sum to R modulo p. Indeed 3 max aᵢ<m, 3 min aᵢ>2 max aᵢ and 3 max zᵢ+1<m by m≥100n³. Hence no carries or wrapping occur and exactly three terms would be needed. To make yₖ+zₖ one needs exactly one z and one y and one zero. Three y terms are too small, two z terms too large, one z alone too small and a z with two y terms too large. Equality yᵤ+zᵥ=yₖ+zₖ then forces u=v=k by reduction modulo n. This leaves 2aₖ+aₗ=aᵢ+aⱼ+aₖ, impossible by uniqueness of unordered pair sums. Thus the underbid is false.

Consequently ∏ Cₕ≥n/2 whenever T≤m/20, proving the claimed logarithmic factor. This example has few charge-one edges. A different constructor could encode such edges individually, so this result isolates a specific cost of the rectangular representation.
## FOUR-073 · Sparse cheap residues avoid that lower bound

Let I be the positive residues r<p with 3δ(r)<M that have no split r=u+v into positive integers with δ(r)=δ(u)+δ(v). Use an individual seed of weight r for each r in I. Include also the unit seed. Use ordinary two-direction digit lists only for charges t with 3t≥M. Pay each individual seed by adding its multiplicity to the corresponding charge total, as in FOUR-068.

Every cheap remainder can be purchased by splitting recursively until it is a sum of seeds in I, because each child is still cheap and strictly smaller. Expensive remainders have direct purchases. Any underbid has at most two pairs in each remaining list, so FOUR-066 proves optimality. This gives O_M(√p+|I|) rows and sensors. In FOUR-072 only the 3n charge-one residues are cheap for M=4, hence that very family admits O(√p) dimensions this way. The restriction to nonwrapping splits ensures exact demand without a negative quotient.

## FOUR-074 · Exact price of the failed four-level construction

Use the two-direction tests of FOUR-066 with eight layers, charges in 1..4, unit seed and quotient seed. Allow any integer radix m≥1 with low digits 0..m−1 and high digits 0..floor((p−2)/m). Use the weights 1+i and 1+mj. Let S be the charge-one residues. Form a graph with edge (i,j) for each 2+i+mj in S below p. Define two ordinary integer sets

    U={3+i+k+mj : i≠k, (i,j),(k,j) edges},
    V={3+i+m(j+t) : j≠t, (i,j),(i,t) edges}.

For R≥0, the exact price is 8R+δ(R), **less one precisely when**

    δ(R)=4 and R belongs to U+V+pℕ.

Indeed a strict underbid requires a tight pair and at most three extra purchases. Unless three pairs are all in charge one, FOUR-066 matches the lists and prevents any saving. With three such pairs and no matching, expand occurrences into individual vertices. Each vertex has a neighbor. Some two left vertices must jointly have only one right neighbor. To see this directly, take a maximum matching. It has two edges, since one would leave the unmatched vertices on each side pointing to opposite endpoints of the same edge, allowing two edges. From the unmatched left vertex its right neighbor must be matched. If both matched right vertices were its neighbors, one has a partner adjacent to the unmatched right vertex, allowing a full matching. Hence it has just one neighbor. That neighbor's partner cannot point to the unmatched right vertex or to the other matched right vertex, since in the latter case the other matched left vertex must be adjacent to the unmatched right one, again allowing a full matching.

The two left leaves must have distinct digits by the individual multiplicity inequality. The two remaining right vertices point to the third left vertex and likewise have distinct digits. Thus the layer total has the claimed form. Conversely combine any two such forks. Each leaf points to its center. On each side the leaves use distinct digits. If a center also occurs as a leaf on that side, its multiplicity two is supported by its own two distinct neighbors. Thus all individual comparisons hold, and three extra purchases attain the saving with identical layers. No larger saving is possible.

## FOUR-075 · Smallest failing period for the square radix

For m=ceil(√p) the first possible failure is p=14. Take charge-one residues 3,6,8,11 and shortest length capped at four. U contains 9 from (0,2,1) and V contains 12 from (1,0,2). The demand 21 has residue seven, requiring charge four. The price is 171 instead of 172. The same residue at R=7 has no such saving. The failed construction thus introduces a transient even though its input pattern is periodic. For this example radices 2,3,5,6 restore the formula at all demands. For FOUR-067 at p=400 all tested radices 17 through 23 except 20 restore it too.

To certify minimality, every failure uses four distinct edges. An overlap of edges between forks allows the combined demand to be purchased with three ordinary edges, by dropping the shared edge once from the four-edge sum (subtracting the weights of the two centers). Deleting all other generators and using shortest length capped at four preserves failure by subadditivity of the original charges. Thus four-element subsets of 2..p−1 suffice. The installed menu lacks this inverse fork enumeration. Run python3 -B forkcheck.py for the exhaustive smaller-period search and radix controls in forkcheck.log. The script computes reachable residues up to three summands directly.
## FOUR-076 · No short universal list of balanced radices

For all sufficiently large p and **any** list of at most p^(1/9) radices in [√p/2,2√p], there is a single four-level pattern defeating every radix on the list. The pattern can be chosen with at most four charge-one digits per listed radix. This leaves room for the alternate sparse constructor FOUR-073.

For each radix m choose six independent uniform integers a,b,c,x,y,z from 0 through N−1, N=floor(√p/10), independently across the list. Include in S the four edge labels

    2+a+mx, 2+b+mx, 2+c+my, 2+c+mz.

They lie in [2,p−1]. The target Rₘ=6+a+b+c+m(x+y+z) is the proposed sum of the forks. Exclude collisions among the three low or the three high indices within each radix. Also exclude every equality of each target with a sum of zero through three of the listed edges, allowing repetition. All these sums are below p for large p, so equality modulo p means ordinary equality.

Each excluded equation has probability at most 1/N. A summand from another radix introduces an independent variable with nonzero coefficient. Within the target radix, matching coefficients of a and b forces both first edges once, giving coefficient at least 2m on x instead of m. Conditioning on all but one variable with nonzero coefficient proves the bound. For L listed radices the total excluded probability is at most

    (6L + L(1+4L+(4L)²+(4L)³))/N = o(1).

A surviving selection with shortest lengths capped at four gives δ(Rₘ)=4 at every target. FOUR-074 then saves one at each of those demands for its corresponding construction. The exponent 1/9 is illustrative, since any fixed exponent below 1/8 works by the same count.

## FOUR-077 · One dense pattern defeats every balanced radix

For all sufficiently large p there is a **single** subadditive periodic pattern of period parameter p with charges 1 through 4 off zero for which FOUR-074 gives an erroneous underbid at every integer radix

    1000 ≤ m ≤ p/(log p)^4.

This includes every radix having both digit lists of size O(√p), even if selected after the pattern is known. The set of charge-one residues has linear size. Thus neither searching over balanced radices nor using one separate seed per cheap residue gives the desired square-root bound on this family. The result concerns those two particular methods.

### Construction

Let P=p/(log p)^4. Cover [1000,P] by K=O(log p) intervals [t,1.001t], starting at 1000 with successive left endpoints multiplied by 1.001, stopping at the last left endpoint ≤P. Use groups g=1,…,K, one per interval. Write

    H=ceil(100P),    C_g=floor(p/10)+H(4K²g+g²).

All centers are p/10+o(p) uniformly, since HK³=o(p). A sum of three centers equals 3C_g only if all three indices equal g. Indeed the coefficient 4K² first forces the sum of indices to be 3g because the sum of squares is at most 3K². The resulting equality of square sums forces zero total squared deviation from g. Any unequal sums here differ by at least H.

For each group use C=C_g, d=floor(t/20). Put into the charge-one set S the three integers C−d,C,C+d and both labels

    C+4d+m,    C+4d+3m

for every integer m of the interval that is ≤P. Also include all integers in [0.23p,0.24p]. Let δ be minimum summand count modulo p using S, capped at four with unreachable residues assigned four. Empty sum gives zero. Concatenation proves subadditivity and every element of S is an indecomposable charge-one residue.

### A false pair at every radix

Fix m in its group. Of C−d and C+d choose one, C+σd, sharing the high digit of C under the representation 2+i+mj. Such a sign exists since 2d<m. The other two labels C+4d+m and C+4d+3m share a low digit. Adding the four edge labels overcounts the two central vertices. Their combined weight is C+4d−em, with e=floor(((C−2) mod m +4d)/m)∈{0,1}. Thus the total fork weight is

    R=3C+(4+σ)d+(4+e)m.

The low residues of C,C+σd,C+4d are distinct, and the high indices of the last two labels are above that of C.

No sum of at most three S elements equals R modulo p. All such sums are below p. By the ranges of centers and the dense interval, only three group labels could sum to 0.30p+o(p). Their center sum must be 3C, because all deviations together and those of the target are less than H in absolute difference. Hence all belong to the same group.

Measure offsets from C in units of t. Each near label is within 0.001 of 0 or ±0.05. The other labels are within 0.007 of 1.2 or 3.2. The target offset is within 0.010 of 4.15,4.25,5.15 or 5.25. Among sums of three nominal offsets from {−0.05,0,0.05,1.2,3.2}, the only ones between 4 and 5.5 are 4.35,4.4,4.45. Even adding all rounding errors leaves a gap. Therefore δ(R)=4 while the individual comparisons admit three extras. FOUR-074 gives exactly 8R+3.

This supersedes the list size restriction of FOUR-076 in its balanced regime. The sparse random construction there remains useful when the number of cheap residues matters.
## FOUR-078 · Arithmetic progressions repair the entire family in polylogarithmic size

The same pattern of FOUR-077 admits a table with O(log² p) rows and columns. A long progression of generator choices can be purchased by one seed plus a short list of optional bits. The bits need no matching tests.

More generally suppose a bounded nonnegative integer correction δ satisfying FOUR-053 is generated by a finite union of progressions. Each has sizes a+hi, 0≤i≤b with a,h≥1 and b≥0, and a constant nonnegative integer price t. Generation means that the minimum total price of an exact sum R is δ(R). Let P₀ be the greatest size, J the number of progressions, M≥1 an upper bound on both prices and δ.

Use 2M layers as in FOUR-062. Per progression introduce one seed of weight a. Choose positive integer denominations d₁,…,dₖ totaling b whose subset sums cover 0 through b, where k=ceil(log₂(b+1)). For b=0 use none. Otherwise use powers 1,2,…,2^(k−2) followed by b−(2^(k−1)−1). The last denomination is at most one plus the sum of its predecessors, proving coverage by induction. Add a seed of weight hdᵢ per denomination, constrained at tightness to have multiplicity at most the base seed's multiplicity. Include t extra columns each dominating the base multiplicity, as in FOUR-061. All seed weights are realized by the single shared recurrence FOUR-062.

One purchase assigns one base and a subset of optional seeds. Conversely if base multiplicity is n, distribute each optional seed to that many distinct slots among n purchases, independently across denominations. Each slot then has an allowed size. An underbid again forces a tight pair, giving a decomposition costing at most the extras, impossible. Thus the exact price is 2MR+δ(R), with O_M(J log(2P₀)) rows and columns. A progression can even have step exceeding one without paying for missing intermediate values.

For FOUR-077 use the O(log p) progressions of S at price one, size p at price zero and the full interval 1 through p−1 at price four. Every sum costing less than four after ignoring size p uses at most three elements of S, hence has ordinary size below p. Therefore the modulo-p definition is realized by exact sums, and all remaining residues are available for four. This proves the stated O(log² p) bound, preserved by the guard compiler FOUR-047. In particular the simultaneous failure in FOUR-077 coexists with a much smaller realization under a different representation.
## FOUR-079 · Sharing optional bits gives logarithmic size

A further compression of FOUR-078 brings the entire family down to **O(log p)** identities and sensors. Let D count the distinct steps of nonsingleton progressions. For each progression choose k=floor(log₂(b+1)). Its index range is the union of [0,2^k−1] and [b+1−2^k,b], which meet or are adjacent. Use at most two base seeds, shifting the second base weight by h(b+1−2^k). Keep each base's original price.

For a fixed step h use just one optional seed of weight h·2^i per bit position i used anywhere at that step. Require its multiplicity to be at most the sum of base multiplicities at step h with k>i. This is a single subset exchange per bit in each layer pair. Each bit can be distributed independently to any distinct eligible slots, because all subsets of the available positions are legal in a slot. Thus the same decomposition proof applies even when the progression prices differ. The dimension bound improves to

    O_M(J+(D+1)log(2P₀)).

FOUR-077 uses only steps 1 and 3 outside singleton generators, with O(log p) bases. In particular both the recurrence that gives the base weights and the optional purchases for the offsets can be shared. This improves the dimension bound in FOUR-078 without changing the price.

## FOUR-080 · Exact onset of a programmed price cycle

A progression purchase has an ordinary size as well as a residue. A cheap combination can be too large to use at the first occurrence of a residue. This produces a second source of transients, distinct from the comparison failure of FOUR-075.

Take free size p≥2, a finite menu of sizes 1 to p−1 with positive integer charges, and a fallback of charge M≥1 for every nonzero residue represented by its least positive size. Let δ be the minimum charge for exact demand, and f the minimum modulo p. For each r choose the lexicographic minimum (charge,ordinary size) of a word summing to r modulo p. Write this pair (f(r),Tᵣ). In particular T₀=0. For R≡r the exact correction has stabilized to f(r) **if and only if R≥Tᵣ**. The smallest nonnegative onset N from which δ(R+p)=δ(R) always is

    N=max(0,1+maxᵣ Tᵣ−p).

Indeed the minimum word can be padded freely, and no smaller exact demand in that class can pay only f(r). If Tᵣ≥p the last failing transition begins at Tᵣ−p. This accounts even for residues with multiple earlier drops.

Writing k=min(p−1,M−1), the sharp maximum onset over these menus is

    max(0,1+max(p−1,k(p−1))−p).

At charge M the fallback suffices. Below M an optimal word uses at most M−1 letters, and at most p−1 because a repeated prefix residue would allow removal of a positive-cost cycle. Each size is at most p−1. For M≥2 use just cheap size p−1 at charge one and the fallbacks. At residue −k mod p exactly k cheap letters are needed, giving T=k(p−1). For M=1 all residues are immediate. The formula includes p=2. By FOUR-079 even these extremal families have logarithmic table dimensions for fixed M, with the exact adaptive price after guard compilation.

## FOUR-081 · Progression policies and a wrap correction

Local progression.py implements FOUR-079, sharing charge columns too. For each threshold i=1,…,M use one extra column dominating the sum of bases whose charge is at least i. Summing the inequalities gives the full charge, and a purchase uses exactly the initial segment of extra columns of that length. The missing operation is inverse synthesis from weighted progression generators. Independent dynamic programming minimizes over exact ordinary generator sums, then tests each compiled cover against every row. SAMcalc 3.5.0 ObservationPlan.verify tests the guarded policies. Run PYTHONPATH=$PROJECT/samcalc3_5 python3 -B progression.py. See progression.log, progression-first.log and progression.pkl.gz.

For p=14 and S={3,6,8,11} at charge one with M=4 the first implementation using only S, free 14 and fallbacks gives the first row below. It realizes exact sums, so it does not reproduce the cyclic target of FOUR-075 immediately. The minimal sizes Tᵣ from FOUR-080 for r=0,…,13 are

    0,15,16,3,18,19,6,7,8,9,24,11,12,27.

These follow by enumerating up to three terms from S and the fallbacks. Thus the onset is 14. Adding {1,4} at charge three and {2,5} at charge two supplies the missing generators. Now the remaining wrapped optima at residues 10 and 13 can use 8+2 and 11+2. All new generators cost their cyclic minimum, so no combination undercuts it.

| Generator menu | Core rows | Sensors | Guards | First corrections starting at R=0 | Guarded costs at R=1,2 | Reachable states |
|---|---|---|---|---|---|---|
| 14 exact | 176 | 108 | 25 | 04414414124124 | 37,71 | 403,1667 |
| 14 cyclic | 192 | 124 | 27 | 03213214123123 | 38,73 | 439,1927 |
| 47 mixed | 213 | 141 | 40 | 03132122122132 | 49,94 | 507,2460 |

The last menu has free 47, fallback three, sizes 2+3i for 0≤i≤6 costing one, and sizes 11+3i for 0≤i≤10 and 4 through 10 costing two. The two step-three progressions share bits across different prices. The three runs checked 56,56,188 positive demands, respectively, and all six full policies returned True.
## FOUR-082 · How many prices can disagree with their eventual values?

For the same menu let qᵣ=(Tᵣ−r)/p. This is the exact number of exceptional demands in class r. Sort the p values increasingly, indexed i=0,…,p−1. Then

    q_(i) ≤ max(0,min(i,M−1)−1).

For a lexicographically optimal word every prefix is itself optimal to its residue, since replacement would improve the whole word. Sort residues by increasing minimum charge with ties broken arbitrarily. A word ending at index i has at most i letters, as each proper prefix has strictly smaller charge. Free letters can be omitted. Its ordinary size is at most i(p−1), giving at most i−1 earlier occurrences for i≥1. A word at charge M uses its fallback and contributes zero. Otherwise there are at most M−1 letters. Sorting the q values preserves this increasing envelope, since the first i+1 residues already obey its i-th bound.

For M≥p the envelope is attained simultaneously by cheap size p−1 alone with fallbacks. Thus at most (p−1)(p−2)/2 demands differ from their eventual values, at most p−1−j residues still differ in the j-th block of length p (blocks numbered j≥1), and both counts are sharp for 1≤j≤p−1. This is also the unique extremal **size** in the following sense. For p≥3 equality in the total requires some q=p−2, hence T≥(p−2)p+1=(p−1)². The upper bound on size forces every letter of that word to have size p−1, so all its prefix residues have the same ordinary representatives as in the extremal example. The charges need not be unique.

## FOUR-083 · Exponentially many price quotes can be necessary

Suppose an observer can request both optimal prices at any chosen nonnegative integer error budget b, with exact answers and no limit on the magnitude of b. The task is to identify the entire pair of price functions from such quotes. Even when the dimensions, slopes and family are known, the worst-case number of adaptive quotes can be exponential in the number of identities plus sensors.

For any q≥2 there are q+1 binary tables with identical dimensions O(log q), full identity target and unit sensors. Write R=b+1 and D=2b+1. For a common integer t their prices are

    A(b)=(t+2)R−1,
    F(b)=(t+4)D+1+I(b).

One table has I identically zero. Each other table has I equal to the indicator of a single residue b mod q. Thus all adaptive quotes are identical and affine. A fixed observer can see an exactly affine sequence through the first q−1 budgets before the first deviation. The varying fixed prices have the same limiting slope and their corrections have least period q.

Take p=2q. For the null case use free size p, charge one on [1,p−1] and charge two on that interval as fallback. For the table indexed by j omit d=2j+1 from the charge-one interval, using the two remaining intervals if nonempty. FOUR-079 with M=2 gives multicover cost 4D+δ(D) where the correction is zero on multiples of p, two at residue d if omitted, and one elsewhere. This follows directly because cost one can buy only one paid generator plus free multiples. Every D queried is odd.

Pad the core incidence matrices to the same number of rows by duplicating an existing row. Take this common number to be the next power of two 2^t at least the maximum row count and at least two. Duplicate columns to the same width. Duplicates preserve every cover number by projection and lifting of multiplicities. Now use FOUR-049 with these 2^t addresses. The address bits keep all identities distinct even when incidence rows coincide. This proves the formulas and the dimension bound, with t=O(log log q) as q grows. Table access here is by price quotes. Reading the incidence entries themselves would be a different information model.

## FOUR-084 · Sharp exact and randomized quote counts

On this family determining whether the fixed price is affine, or identifying the whole price pair, takes exactly q deterministic quotes in the worst case. Follow the null transcript. An unqueried residue is indistinguishable from the null. Conversely one quote per residue suffices.

For 0≤ε<1/2 and a worst-case cap on the number of queries, the exact randomized counts for per-input error at most ε are

    affineness decision     ceil(q(1−2ε)/(1−ε)),
    full identification    ceil((1−ε)(q+1)−1).

For decision, fix the random choices and follow the null path. If the algorithm answers affine there, every unqueried residue causes an error on its exceptional table. Averaging over the uniform exceptional residue and the random choices gives error at least (1−ε)(1−s/q) for cap s. This bound is attained by sampling s distinct residues uniformly, reporting nonaffine on a hit and otherwise reporting nonaffine with probability ε.

For identification, at most s hit residues plus one default answer can be correct for each deterministic seed. Averaging over q+1 inputs gives the lower bound. To attain it choose s distinct residues uniformly. On a miss report null with probability 1−ε, otherwise guess uniformly among untested residues. Each exceptional input succeeds with probability (s+ε)/q if s<q, which suffices by the ceiling formula. For s=q use exact identification. Unbounded query magnitudes and joint adaptive and fixed quotes are already allowed in these lower bounds.
## FOUR-085 · A single exceptional budget in the entire infinite sequence

The obstruction can be made strictly local. In the exceptional construction of FOUR-083 add **one** generator of size p+d at charge one. This is a singleton progression. No smaller demand can use it. Every demand congruent to d modulo p beyond the first occurrence can now pay one. All other prices stay unchanged, since only multiples of p can be free. Repad the dimensions across the family.

The fixed bill now has I(b)=1 exactly at b=j and nowhere else. Every pair of tables agrees at every b≥q, and the entire adaptive bill remains identical. The deterministic and randomized counts of FOUR-084 apply verbatim, replacing sampled residues by positions in [0,q−1]. Even access to the complete tail from q onward leaves all q candidate positions to inspect. For any individual B≥1 this realizes two tables of O(log(B+1)) dimensions that differ at b=B and agree at all other budgets, by choosing q=B+1.

## FOUR-086 · An upper horizon for every fixed binary bill

The zero-error fixed bill itself bounds how long one must look. Let n≥2 be the number of identities in any finite separating binary unit table with repeats. Define

    r=n(n−1)/2,   H=r^ceil(r/2),   L=(2^n+1)H.

Write F(D) for minimum pair multicover cost at integer demand D≥0, observing only odd D=2b+1 in the fixed-error experiment. There is a d≤H and fractional slope α such that

    F(D+d)=F(D)+αd    for all D≥(d−1)L.

Here is a proof with explicit bounds. Remove duplicate and constant probes. The number m of remaining columns is at most 2^n. Let A be their binary matrix of differences on the r pairs. Consider the real cone x≥0, D≥0, Ax≥D·1. At positive demand each extreme ray normalizes to a vertex of the demand-one covering polyhedron. With s positive coordinates, s independent tight pair inequalities are needed on the support, else a small perturbation in both directions stays feasible. Thus s≤r. By solving that square system and clearing its determinant, the ray has an integral representative of demand at most s^(s/2)≤H by the determinant row norm bound. Zero-demand extreme rays are coordinate vectors. The minimum fractional cost at demand one is attained at a vertex, giving a representative of demand d≤H costing αd.

Every integral optimum (x,D) is a nonnegative combination of at most m+1 such representatives. For completeness, intersect the cone with the hyperplane of coordinate sum one. A point of the resulting bounded polytope is a convex combination of vertices by moving along any available two-sided direction to boundary faces and inducting on dimension. Affine dependence eliminates terms down to at most m+1. Rescale to the integral representatives. Peel off whole copies by flooring coefficients. The remainder is still feasible and integral, with demand at most (m+1)H≤L. Thus every optimum is a sum of feasible integer pieces with demands at most L. Any piece of demand zero with positive cost would contradict optimality.

If there are at least d pieces, two of the first d+1 cumulative demands coincide modulo d. Replace that nonempty block by copies of the optimal demand-d representative. Cost cannot increase by the fractional bound. Repeating on the remaining original pieces leaves fewer than d of them. Hence an optimum at demand greater than (d−1)L includes at least one such optimal copy. Removing one copy at D+d and appending one at D prove the stated equality.

## FOUR-087 · Doubly exponential quote complexity in the truthful price

Let S be an upper bound on the zero-error fixed price, S≥1. Then n≤2^S because distinct rows must have distinct truthful transcripts under a fixed optimal schedule. Use the bounds H,L above at n=2^S. Every fixed bill is affine plus a periodic correction of period at most H in b once b≥HL, by applying FOUR-086 twice. A constant bill for one identity is also covered.

Any two such bills agreeing at every integer b from zero through HL+H² agree forever. Beyond HL take a common period of their corrections of size at most H² by multiplication. Agreement at the endpoints one period apart forces equal slopes, and the included complete period then determines the rest. Consequently this many initial quotes determine the entire fixed bill even without table access. A reconstruction algorithm can enumerate candidate periods, infer slopes from one period difference and check the whole sampled tail. The same common-period comparison proves the chosen continuation unique.

Let Q(S) be worst-case exact quote complexity of deciding fixed affineness or of learning the whole fixed bill over this class, with both prices available at each query. Then in either case

    Q(S)=2^(2^Θ(S)).

The upper bound follows by substitution above. For the lower bound FOUR-085 has fixed price at zero at most t+6, with t≤log₂ log₂ q+O(1) because the core has O(log q) rows. Choose q=2^(2^(S−C)) for a sufficiently large fixed integer C and integer S>C. The single-exception tables then fit the truthful bound. At least q queries are necessary by the null transcript, including if the entire common tail is supplied. The same double exponential order holds for any fixed error probability below one half by FOUR-084. The lower bound already holds on tables sharing known dimensions and a common adaptive bill. It also holds with the exact same truthful fixed price by excluding j=0 and losing just one candidate position.
## FOUR-088 · Evidence for isolated quotes

The installed menu has no compiler for exceptional quote positions. Run PYTHONPATH=$PROJECT/samcalc3_5 python3 -B oraclecheck.py using progression.py. At q=4 all five padded tables have 256 identities and 57 sensors. For b=0,…,7 the null fixed prices are 12,34,56,78,100,122,144,166. Each other table adds one exactly at its selected position 0,1,2 or 3. All 40 fixed schedules returned True in SAMcalc 3.5.0 ObservationPlan.verify. See oraclecheck.log and oraclecheck.pkl.gz (eight schedule tuples then the table rows per case).

At q=65536 and q=2^64 the script checked compressed schedules by summing core multiplicities on every row at six budgets per case for the null and positions 0, floor(q/2), q−1. Padded dimensions for these four-case samples are respectively 1024 by 175 and 2048 by 560, without expanding the long fixed schedules. These are direct attainment checks. The lower bound and adaptive formula follow from the address and layer proofs.

## FOUR-089 · A smaller horizon from binary differences

The determinant bound in FOUR-086 counts many factors that cancel. Put r=n(n−1)/2, n≥2, and define the integer

    B=floor(max_{1≤s≤r} (s+1)^((s+1)/2) / 2^(s+max(0,s−n))).

Every positive-demand extreme ray has an integral representative with demand at most B. To see this, write C for the square s by s system of FOUR-086. A column of C modulo two is the vector of differences of a vertex labeling on s selected edges. Such vectors span dimension at most n−1 because constant labels vanish. Even after replacing a column by ones the rank is at most n. Thus the determinant of C and every Cramer numerator are divisible by 2^max(0,s−n). Indeed Gaussian elimination modulo two can be implemented by integral row additions and swaps, leaving at least s−n even rows when s>n. Divide all coordinates of the cleared ray by the common factor. For the remaining size bound, border C with a top row and first column of ones and use 1−2C in the lower right block. Subtracting the top row from all others gives absolute determinant 2^s |det C|. The row norm bound on this sign matrix proves the claim.

There is also no need to scale the remainder bound by the number of available probes. Set u=r+1 and K=4u ceil(log₂(2u)). At any given demand choose an integer optimum of minimum support size k. On those k probe types all subset sums of the columns augmented by a final one must be distinct. Otherwise delete the common part of two colliding subsets and move as many copies as possible from one side to the other. Coverage and cost are unchanged, and a positive coordinate disappears. Hence 2^k≤(k+1)^u and k<K. At K, 2^(K/u)≥(2u)^4>K+1, using ceil(log₂(2u))≤u for u≥2. The ratio 2^(k/u)/(k+1) increases thereafter, since 2^(1/u)≥1+(ln 2)/u>1+1/(k+1).

Apply cone peeling only on the support of this optimum. The positive-demand rays in the restricted system satisfy the same bound B. The fractional optimum used to replace blocks may still use the full menu. Thus FOUR-086 holds with H=B and L=KB, regardless of the original number of probe types. The coefficient count in the restricted cone is k+1≤K.

## FOUR-090 · Two short windows certify affineness

There is an inexpensive query test even when the budget horizon is long. Take B,K from FOUR-089 or any common upper bounds on those quantities. In b coordinates some period d≤B makes

    G(b)=F(2b+1)−2αb

nonincreasing along each step d, for **every** b≥0, and constant along those steps for b≥T=KB². This follows by appending two fractional-optimal integer blocks of demand d, then applying FOUR-086 in the tail.

Quote the first B budgets 0 through B−1 and the B+1 budgets T through T+B. The fixed bill is affine if and only if all 2B+1 answers lie on one affine line. Indeed the second window contains T and T+d, forcing slope 2α. Each residue of the unknown d has representatives in both windows. Its nonincreasing residual has identical endpoints, hence stays equal between them and forever by tail periodicity. This test is nonadaptive once n or its upper bound is available. It does not need the exact fractional solution.

For the truthful bound S one may use n=2^S. Thus the log₂ of the log₂ of worst-case deterministic affineness query complexity is between S−O(1) and 2S+log₂ S+O(1), by FOUR-087 and the expression for B. The same bounds hold for whole-bill learning by FOUR-087's prefix algorithm with FOUR-089's constants. These bounds leave a factor of two in the leading coefficient of the double logarithm.
## FOUR-091 · Recovering the eventual law and its first permanent budget

Quote T through T+2B. Take consecutive first differences, and choose the smallest p≤B that fits as a period of those 2B entries. This determines the entire infinite tail. Indeed the true differences have period d≤B. The comparison g(i)=g(i+p) for the first d positions is available since d+p≤2B. It propagates along d indefinitely. Thus p is the true least period of the tail differences and divides d, by division with remainder. Sum one p-block to get the price increment, then extend the tail law backward to every b by subtracting that increment per p steps. Denote the resulting affine plus periodic bill by W.

The nonnegative discrepancy F(2b+1)−W(b) decreases weakly at step d. This follows because the increment over d of W is 2αd, and equality with the actual bill holds in the tail. Hence for any x the test

    F(2b+1)=W(b) for x≤b<x+B

is equivalent to equality for all b≥x. Each later budget is reached by forward d steps from that window. Binary search over 0,…,T locates the first permanent budget in at most ceil(log₂(T+1)) such tests. This costs at most 2B+1+B ceil(log₂(T+1)) quotes. It also finds the earliest start of **any** affine plus periodic representation, since two such laws agreeing on an infinite tail agree everywhere by stepping forward by a common multiple. FOUR-085 implies a q-query lower bound on the corresponding isolated-position family even though its eventual law is known.

## FOUR-092 · Learning every transient with a supplied optimal denominator

If a valid fractional optimum clearing demand d is supplied, the entire bill can be learned in O(d(1+r log(2+T))) quotes. Use the tail to get 2α by a d-step difference. On each residue modulo d, the residual G changes by integral amounts since αd is integral. Its range has width at most r. To see this, round up each coordinate of a fractional optimum at demand 2b+1 supported on at most r columns. The excess over the fractional bound is then at most r. For each residue query its initial and tail values and use binary search for the first occurrence at or below each intervening integral threshold relative to the initial value. This determines the whole nonincreasing staircase, including jumps that skip levels. The same bound applies for a known multiple of d by using that multiple as the step, with the cost scaled accordingly. Knowing only the least tail period need not grant this monotonicity, as a single isolated positive exception away from zero in FOUR-085 has tail period one.

## FOUR-093 · How much information is lost by quoting only odd demands?

A flagged erasure is a reply replaced by a visible blank. With at most b substitutions and e erasures, the exact fixed price is F(2b+e+1), where F is the full pair-cover price. Indeed e deletions reduce any distance by at most e. Conversely erase up to e differing positions in a closest pair, then split the remaining differences if at most 2b remain. In the adaptive unit-price game with at least two target values the price is A(b)+e. Repeat each erased query for the upper bound. For the lower bound erase the first e queries, leaving an ordinary unsolved instance with no information. Thus one allowed erasure reveals the other half of the fixed sequence, whereas its adaptive price is already determined.

Let f(u) on positive odd u satisfy FOUR-055 with congruence parameter c. We work at the level of corrections above the fractional slope, allowing integer shifts of the slope as in that theorem. For positive even v define

    L(v)=max over odd u>0 of [f(u+v)−f(u)],
    U(v)=min over positive odd a+b=v of [f(a)+f(b)].

Every possible correction δ(v) has

    L(v) ≤ δ(v) ≤ U(v),     δ(v)+cv integral.

These inequalities are individually sharp, with **every** point of the indicated unit-spaced interval attainable. Moreover all lower bounds are simultaneously attainable, and all upper bounds on any finite prefix are simultaneously attainable.

Subadditivity gives necessity. The maximum exists by eventual periodicity and is nonnegative because shifts on the periodic tail permute its phases. Ternary subadditivity gives L≤U, and each expression has the required congruence. Use δ=L on the positive evens, δ=f on the odds and δ(0)=0. The even-even inequality follows by splitting a forward difference into two differences. Odd-even is the defining lower bound, and odd-odd follows from L≤U. A positive even nonincreasing shift d has L(d)=0. FOUR-055's full-demand realization now applies.

For the upper bounds, give every odd size its prescribed charge and make one even nonincreasing shift d larger than the entire prefix free, by taking a multiple. Minimize word costs as in FOUR-055. Odd totals retain their exact charges. At an even total below d every word reduces to two odd letters by triple merging, proving the bound is attained. For an intermediate value x at one even v, add a letter of size v at price x and choose d>v. At odd totals merge odd letters first, then insert the even letters one at a time. Each insertion increases f by at most its price. At v the only alternatives are the new letter and the two-odd optimum. This proves the interval assertion. All statements here are existence results over tables with output slopes. A specified small slope can impose further restrictions.

## FOUR-094 · Which denominators can be hidden?

Call Z the set of demands at which the fractional optimum is attained integrally. Given the odd correction f, the possible Z are **exactly** the additive submonoids of the nonnegative integers containing a positive element and satisfying

* Their odd members are precisely the odd zeros of f.
* Every positive even member v satisfies L(v)=0.

Necessity follows by concatenation and FOUR-093. For sufficiency make every positive even member free and every positive odd letter cost f. Odd totals retain their charges by triple merging and the shift condition. Every zero word uses only members of Z, hence its total belongs to Z. Conversely every positive member is available at zero charge. The congruence holds even on free sizes by L(v)=0 and the congruence of forward differences. Apply the full-demand realization. In particular the least positive member can be min(d,z), where d is any allowed even shift and z is the first odd zero (infinity if absent), by generating Z from d and the odd zeros. All possible minima arise this way by taking the smallest positive even member, which exists by doubling.

For f identically one this permits every even positive minimum and any nontrivial additive monoid of even sizes. The price law does not reveal when the fractional bound is attained. This explains the distinction in FOUR-092 between the visible period and a clearing demand.
## FOUR-095 · A full information channel with logarithmically many identities

An arbitrary q-bit record can be completely invisible in **all** ordinary adaptive and fixed quotes, then read out in order by allowing one flagged erasure. Only O(log q) identities and O(q) sensors are needed. The truthful fixed price is log₂ log₂ q+O(1). The key is to remove the per-generator comparison rows in FOUR-062.

Take q≥2, p=2(q+1), and k=ceil(log₂ p). Prescribe charge zero at residue zero, charge one on odd residues, and charge 1+bitᵢ at residue 2i for 1≤i≤q. Repeat periodically. These δ are subadditive, since two nonzero residues together cost at least two. Use four layers in pairs and two extra columns e₁,e₂. In each layer put one seed sⱼ of weight j for every j=1,…,p, and the k common entries u of FOUR-062. Include the four base rows. In each pair:

* Equate only corresponding u entries between layers by two opposite replacements per entry.
* For each i exchange the first-layer subset consisting of all higher u entries and all seeds whose j−1 has bit i set, with the second-layer entry uᵢ. Use both directions, enforcing the recurrence on the first layer.
* In the first row replace all first-layer seeds of charge at least l by e_l, separately for l=1,2.

There are 8k+8 rows counting duplicates and 4(p+k)+2 columns. A purchase of generator j sets its seed once in each layer, fills the recurrence and buys the first δ(j) extras once. Thus demand D is met at price 4D+δ(D) using free copies of size p and the remaining residue purchase. A strict underbid leaves at most one unit for total base slack and extras, hence some pair is tight. **Only its first layer needs to decode.** The shared entries there force D=Σ j sⱼ. Extras cost at least Σ δ(j)sⱼ≥δ(D), a contradiction. No equality between the two seed vectors is required. This saves a linear number of rows.

Apply FOUR-049 with t=ceil(log₂(8k+8)), padding to 2^t addresses with repeated core rows. For every one of these 2^q records the binary table has the same dimensions, the same adaptive bill (t+2)(b+1)−1 and the same fixed bill (t+4)(2b+1)+1. With one flagged erasure, b=i−1 for 1≤i≤q, the fixed price becomes

    (t+4)·2i + 1 + bitᵢ.

The entire record is therefore identifiable from q such quotes. Fewer cannot suffice even adaptively under exact identification, because every possible quote, allowing any number of errors or erasures, takes at most two values across the family. The adaptive quote is independent of the record by FOUR-093. No number of ordinary quotes distinguishes even two of the records.

## FOUR-096 · Sharp order of the hidden information

With n identities and arbitrarily many binary unit sensors, there are at most 2^(2^(n−1)−1) relevant menus. Each nonconstant column is a bipartition, with complementation merely exchanging reply names, and repeats make duplicates immaterial. Thus no independently recoverable record in the resulting price functions can exceed 2^(n−1)−1 bits. In particular the logarithmic identity count of FOUR-095 is optimal in order. With fixed truthful price at most S, n≤2^S. Combining with FOUR-095, the largest number of independent bits hidden from all ordinary prices but recoverable through an erasure is

    2^(2^Θ(S)) bits.

Here the size is measured by the base-two logarithm of the number of different erased bills in a family sharing its entire ordinary price pair. No complexity assumption on reconstruction is needed. The lower bound uses exponentially many columns in the identity count. FOUR-063 instead achieves optimal explicit storage order with both dimensions balanced.
## FOUR-097 · Optimal storage and logarithmic identity count together

The extra logarithmic storage factor in FOUR-095 can be removed. Use the compatibility construction FOUR-063 with a rectangular grid of m low digits and l=ceil((p−2)/m) high digits. Allow 1≤m≤p−2. Use the shared recurrence with K bits, enough for all weights minus one. Since high digit j weighs 1+mj, K=ceil(log₂ p) suffices. Copy all entries into each of four layers. In each layer pair enforce cross-layer equality **only for the common u entries and the m low digits**. Impose the shared recurrence by exchanges using the first-layer seeds and higher entries against each corresponding second-layer common entry. Call the layers X,Y.

Use the following additional comparisons, where each inequality replaces the subset at left by the subset at right in the corresponding base row. Equality uses both directions.

    Σ Lᵢ(Y) = Σ Hⱼ(X)
    s(X) + Σ Lᵢ(X) ≤ e
    Lᵢ(Y) ≤ f + Σ_{j compatible with i} Hⱼ(X)       for each low i
    s(X) ≤ f                                         if δ(1)=2.

Only the m low entries must cross between the two seed lists. In a tight pair the first layer then satisfies precisely the constraints of FOUR-063. All purchases are still made with identical layers. Thus the formula holds with at most

    4 + 2(4K+3m+4) rows and 4(K+m+l+2)+2 columns.

For m=K (or the smaller available width) and p=2(q+1), this gives O(log q) rows, O(q/log q) columns and therefore O(q) binary entries, even after the address padding of FOUR-095. Both the information lower bound in FOUR-096 and the linear storage lower bound now hold at once. More generally m between K and √p gives O(m) identities and O(p/m) sensors, realizing the whole range of balanced to logarithmic identity budgets at constant order of total storage. The construction works for arbitrary one-or-two corrections on all positive residues. The erasure example uses the restricted choice with odd charges fixed at one.
## FOUR-098 · Complementary hidden records

The installed menu lacks synthesis from a hidden record and the joint substitution-erasure policy test. Run PYTHONPATH=$PROJECT/samcalc3_5 python3 -B rectangle.py. The local constructor tests all periods 3 through 9, all one-or-two assignments and all widths 1 through p−2. Across 3076 tables and 28672 demand checks the compiled covers attain the predicted length and minimum coverage. These are attainment tests. The lower bounds use the tight-pair proof.

For two records 1011 and 0100, p=10 and m=4, the cores each have 66 rows. The padded identity tables have 256 rows and 57 sensors. At b=0 through 4 the ordinary fixed bills are both 12,34,56,78,100. With one erasure they become 24,45,68,90,110 and 23,46,67,89,110 respectively. The first four erasure quotes recover every bit. The fifth is the free residue. All ten ordinary fixed schedules passed SAMcalc 3.5.0 ObservationPlan.verify. Direct integer bit masks checked every pairwise distance for all twenty schedules, with minimum exactly D throughout. See rectangle.log and rectangle.pkl.gz, which stores the two records with rows and schedules.

## FOUR-099 · Logarithmically many sensors, linear storage

The hidden record can also be stored with just O(log q) **sensors**. In fact every aspect ratio with both dimensions at least logarithmic is available at linear storage order. The ingredient is a binary comparison for each possible low digit that becomes restrictive only when that digit is present.

Let p≥4 and prescribe arbitrary charges δ=1 or 2 off residue zero, with δ(0)=0, periodically. Choose m between 1 and p, l=ceil(p/m), k=ceil(log₂ l). Use four layers as in FOUR-062 and two extras e,f. Use equality across the two members of each pair for every seed and common entry, and the shared recurrence. The following seeds occur in each layer.

* A free seed z of weight p, and individual seeds sᵣ of weights r=1,…,k.
* Hⱼ of weight 1+lj for 0≤j<m.
* Two entries Bₐ₀,Bₐ₁ per bit position 0≤a<k, of weights 1 and 1+2^a.

Write h=Σ Hⱼ. Impose the following comparisons in each pair by subset exchanges between layers, with extras added on the right.

    Bₐ₀+Bₐ₁ = h                          for every a
    h+Σ sᵣ ≤ e
    Σ_{r:δ(r)=2} sᵣ ≤ f
    h ≤ f + Σₐ Bₐ,₁₋bitₐ(i) + Σ_{j:δ(k+1+i+lj)≤1} Hⱼ
                                             for every 0≤i<2^k.

In the last family the left and right H entries come from opposite layers. An active code with h=1 encodes a single digit i by the selected B entries. At all other indices the mismatching bit makes the comparison automatic. At i itself it tests precisely the stored set of allowed high indices.

To attain demand D=ap+r, use z=a. If r=0 take nothing further. For 1≤r≤k take sᵣ once. Otherwise write r−k−1=i+lj by division with remainder. Choose that high index and one entry per bit for i. Their weights sum to r. Use e once at positive r and f once at charge two. Conversely an underbid yields a tight pair and at most one extra purchase. If e=0 then h and all individual seeds vanish, the bit entries vanish and only free multiples remain. Otherwise f=0 and a single paid token at most can be active. The comparisons exclude every charge-two remainder, including remainders from codes outside the canonical digit range, because the tests use periodic δ. Hence the exact cover cost is 4D+δ(D).

This takes O(m+log p) columns and O(m+log p+p/m) rows. For log p≤m≤√p it gives O(m) sensors and O(p/m) identities after FOUR-049. The address bits cost only O(log p) additional sensors. Together with FOUR-097 this supplies the claimed range. Set p=2(q+1) and freeze odd charges at one as in FOUR-095. Include the comparison for individual charge-two seeds even when its left set is empty, and retain repeated rows when padding addresses. The ordinary bills remain identical throughout the family. Logarithmically many sensors are necessary, since n≤2^s for s sensors and a separating identity table is a subset of the 2^s possible rows up to relabeling. Thus at most 2^(2^s) different price profiles can be distinguished.

## FOUR-100 · The number of guards can track identification depth

In FOUR-047 let L≥1 be any upper bound on the ordinary truthful adaptive depth for distinguishing just the core rows. The price τ(R)+(h+1)R−1 also holds when h≥2L−1, regardless of the maximum number of positive rows per probe. Thus h≥min(d−1,2L−1) suffices.

Only the branch with R positives during core work needs a new argument. Each live core row has at most v=min(u,R) lives, where u is the number of outstanding core occurrences. If any survives then v≥1. Run the truthful core tree, repeating each node 2v−1 times to obtain its truthful answer, since at most v−1 further errors are possible. The cost satisfies

    L(2v−1) ≤ u+(2L−1)R−1.

This fits the same remaining schedule. A single core row can be handled without further tests. The improved count can be logarithmic when some probes cover half of a large core. In particular L can always be taken to be the number of separating core columns.

## FOUR-101 · Keeping the fixed price linear with few sensors

Start with an incidence table with n nonzero rows and m columns, with cover number τ(R)≥2R for all R. Replace each column by two identical copies on the original rows. Add the all-ones row and each row missing exactly one of the 2m bits, deleting duplicate rows. Add the zero anchor and h=4m−1 singleton guards. All rows are binary.

The core cover number stays τ(R). For the lower bound restrict and merge duplicates. For the upper bound a minimum original cover has every count at most R by truncation. Put all purchases on the first copy of each column. Every added row gets at least τ(R)−R≥R hits. The core is separated by 2m bits. FOUR-100 therefore gives the adaptive bill τ(R)+4mR−1. Every fixed schedule needs 2R−1 occurrences of each core column by the all-ones and missing-bit pairs, and of each guard against the anchor. They suffice, so the fixed bill is (2m+h)(2R−1).

For equal dimensions across a family one may pad the core to any common row count between n+2m+1 and 2^m+m when this range is nonempty. Use additional rows with all first copies one and any second-copy vector. All are covered by the same original schedule. The union of these 2^m candidates with the missing-first-copy rows already has at least 2^m+m distinct elements, which guarantees the proposed padding up to 2^m+m. The next construction only needs n≤2^m−m−1.
## FOUR-102 · Three independently programmable price records

One binary identity table can carry **three arbitrary q-bit strings** X,Y,Z. Read X from adaptive prices, Y from ordinary fixed prices and Z from fixed prices with one erasure. Any two entire price functions can be identical while the third carries all q bits. This includes joint adaptive and fixed prices with unit sensors and arbitrary error budgets.

Use period p=q+1 in an adaptive core G, assigning charge 1+Xᵢ at residue i=1,…,q, zero at residue zero. Use period 2p in a fixed core H with charge 1+Yᵢ at residue 2i−1 and 1+Zᵢ at residue 2i for i=1,…,q, charge one at 2q+1 and zero at zero. Call these corrections g and f. Both cores have cover slope four. Use the rectangular constructions with the same order of dimensions for both cores, taking fixed counts across choices by retaining redundant comparisons. Write a for the number of identities desired up to constant factors and c for the number of columns, with ac of order q and both at least log₂ q. FOUR-097 handles a≤c and FOUR-099 handles a≥c, adjusting widths by constant factors or rounding.

Use the address representation on H with t address bits and the blank zero row as anchor, padding to a power of two as in FOUR-095. For G when a≤c use the triple copies of FOUR-048, with P=2n private columns for n input rows. When a>c use the duplicated columns and added rows of FOUR-101 with P=2m forced columns for m input columns. Increase m by duplicate columns before the construction if needed to ensure 2^m≥n+m+1 for padding. This requires only O(log(n+2)) additional columns and preserves the cover. Use the block union of FOUR-056, with one common set of h guards. In the first regime take h to be the total core row count, in the second take twice the total core column count. The respective guard bounds FOUR-047 and FOUR-100 apply. Thus h=O(min(a,c)).

For R=b+1, D=2b+1 the formulas are

    A(b) = (t+h+6)R−1 + g(R)
    F(b,e) = (P+t+h+4)(D+e) + f(D+e).

Indeed the two anchor cover numbers are 4R+g(R) and (t+1)R, and the two fixed costs before guards are P(D+e) and (t+4)(D+e)+f(D+e). Disjoint columns and the anchor give exact additivity as in FOUR-056. The adaptive erasure bill adds e. All coefficients are independent of the stored strings.

The final dimensions are O(a) by O(c), with total storage Θ(q) by counting. In the oracle returning both optimal prices for a chosen (b,e), exactly 2q queries suffice and are necessary to recover all three strings. Query b=0,…,q−1 with e=0 and e=1. Conversely with X fixed each query reveals at most one bit about the 2q remaining bits. This proves the lower bound even when queries depend on earlier answers.

## FOUR-103 · Sharp guard count by depth

The bound 2L−1 in FOUR-100 improves to **L**. At the R-th positive during core work start with v=min(u,R) lives as before. At each node of the truthful depth-L tree with current common upper bound w on lives, repeat the probe until an answer occurs w times, then keep that branch and deduct the number of dissenting answers from w. No surviving row can give the other answer. Winning votes cost at most Lv, and all dissent together costs at most v−1. Thus

    (L+1)v−1 ≤ u+LR−1.

For a zero-depth core there is nothing to decide. In fact h≥min(d−1,L) suffices, and L is sharp as a universal bound based on depth alone. Take L+1 core rows with the full core test and singletons. Truthful core depth is L and FOUR-047 requires L guards. For disjoint column blocks sharing the anchor, finish their zero schedules one block at a time. If the R-th positive occurs during a block, earlier blocks are dead by coverage and later ones have seen only mismatches on positives. Thus the maximum block depth suffices as well.

## FOUR-104 · Three-record test and smaller guarded replay

Run PYTHONPATH=$PROJECT/samcalc3_5 python3 -B threeprice.py. The missing native operation is joint inverse compilation for three prescribed price records. The local constructor dual tests the bit comparisons of FOUR-099 on periods 3 through 8, all one-or-two patterns, every m from 1 through p, and demands 1 through p+1. All 14832 cover checks attained the predicted cost and minimum coverage. Period three uses the same formulas directly.

The joined instance uses X=10,Y=01,Z=11. The adaptive incidence block has 56 rows and 34 columns, doubled to 68 columns with the missing-bit construction. The fixed incidence block has 68 rows and 42 columns, with seven additional address bits. Thus W=117 columns suffice to separate the core. The script uses the first informative remaining probe after the anchor dies, which is a truthful tree of depth at most W with repeated probes until resolved. All four adaptive policies across the two runs returned True under SAMcalc 3.5.0 ObservationPlan.verify. All four ordinary fixed schedules also passed that verifier. The eight fixed schedules including erasures have respective minimum distances 1,2,3,4 in each run, checked by integer bit masks.

| Guards | Identities | Sensors | A(0),A(1) | Policy states | Ordinary fixed | One erasure |
|---|---|---|---|---|---|---|
| 234 | 615 | 351 | 248,494 | 1229,32245 | 314,941 | 628,1254 |
| 117 | 498 | 234 | 131,260 | 995,10483 | 197,590 | 394,786 |

See threeprice.log and threeprice.pkl.gz. The first run used guards=2*W in place of guards=W, retained as threeprice-original.log and threeprice-original.pkl.gz. The same three records are decoded by subtracting the respective affine terms and then one.

## FOUR-105 · Forcing fixed prices with logarithmically many tags

A cover with few columns at demand one permits a cheaper way to hide adaptive information. Suppose n≥2 nonzero incidence rows can be covered once by c columns. Assign each row to a covering column containing it. Assume c groups nonempty, discarding unused groups if necessary. For each group add k=ceil(log₂(n+1))+2 private bit columns, zero elsewhere. Give its rows distinct nonzero k-bit words, reserving the all-ones word and its k immediate neighbors. Add k+1 copies of any row of that group with these reserved labels. There is room since 2^k−1≥n+k+1. On old columns all copies agree with their original.

The anchor cover number is unchanged. Each private bit can be replaced by the covering column of its group. Conversely the old cover serves all copies. For fixed identification each private bit is forced by two copies differing in just that bit, and all private bits together identify every row and the anchor. The truthful core depth is at most ck. With h=ck guards, FOUR-103 gives

    A(b)=τ(R)+(ck+1)R−1,    F(b,e)=2ck(2b+e+1).

To make c constant across instances one can split a group, reusing its covering column, until there are c nonempty groups, provided n≥c. For the programmed τ(R)=4R+δ(R) always take c=6 when n≥6. This construction needs only O(log n) forced bits and guards regardless of the count of original probes.
## FOUR-106 · Doubly exponential information in each strategy at once

In FOUR-102 take the small identity side of the rectangle, with O(log q) rows and O(q/log q) sensors per incidence table. Replace the triple copies by FOUR-105 with c=6 and P=6k. Retain the separate address block with t bits. Use h=max(P,t+1) guards by FOUR-103, since the second block can be solved truthfully by address then payload. Pad the input incidence rows by repetition to common sizes at least six before these steps. The formulas of FOUR-102 are unchanged with these P,h. Both P and t are O(log log q), so **all three truthful prices are O(log log q)**, including the one-erasure price at b=0. The total identity count stays O(log q) and the table still has O(q) entries.

Consequently even adaptive prices alone, with every fixed price including all erasures held constant, can carry 2^(2^Θ(S)) independent bits when the truthful prices are bounded by S. The same holds for either fixed record while the other two are held constant. The upper bound is bipartition counting as in FOUR-096, since even a truthful adaptive depth S allows at most 2^S identities. An adaptive-only exact quote learner on the family with Y,Z fixed needs q quotes, since each quote has at most two possible answers, and the first q ordinary budgets suffice. This gives a doubly exponential query lower bound in S for learning adaptive bills. The matching general upper horizon of FOUR-086 is for fixed bills.

## FOUR-107 · A horizon game for adaptive prices

Consider a finite separating binary unit table with n≥3 identities. For an arbitrary integer vector x, including negative coordinates, let T(x) be the sum of its three largest entries. For a probe j and reply a write D(j,a) for its disagreement vector of zeros and ones. Use the operator

    P U(x) = 1 + min_j max_a U(x−D(j,a)).

Here every probe can be used and both replies are allowed even when some scores have become negative. Start with U₀=T and iterate Uₜ₊₁=P Uₜ. The resulting finite horizon game pays t plus the top three scores after t moves. No stopping or live-set checks occur. Each probe splits any selected triple with one possible answer costing at most one of those three, hence P T≥T. Thus Uₜ increases weakly. It also commutes with uniform translation of the input by adding three times that translation to the value.

Write V for the actual adaptive price on positive lives. Then for **every** integer offset vector x,

    lim_{R→∞} (V(R·1+x)+1−3R) = sup_{t≥0} Uₜ(x).

If the supremum is finite the equality holds exactly for all sufficiently large R. More explicitly for every positive profile r and t<min r,

    Uₜ(r) ≤ V(r)+1 ≤ U∞(r).

For the lower bound, no row can be eliminated in the first t steps. At a leaf of that prefix the price is at least the top three remaining lives minus one by the binary triple adversary of FOUR-019. For the upper bound a finite supremum at one point gives finite values everywhere by monotonicity in the coordinates and uniform translation. Finite minima and maxima commute with this increasing limit. Use a minimizing probe in P U∞=U∞ until at most two live rows remain, retaining negative scores. Each step reduces the potential by at least one. Before stopping it is at least three. On crossing, the top three scores are nonnegative since at least three were positive just before the step. With two survivors the third score is zero and the exact residual pair price is their sum minus one. With one survivor the potential is at least one and the price zero. A path with no survivors cannot be legal. This proves the upper bound. Translation and integer convergence now give the identity, including the divergent case by the lower bound alone.

In particular U∞ is the least supersolution U≥T, P U≤U by induction from T. This supplies a strategy certificate on the whole score lattice. It gives the same eventual uniform-shift stabilization suggested by triple pruning in DRX-000120 ONE-089, by a separate horizon argument.
## FOUR-108 · Exact computability of the eventual adaptive intercept at slope three

The supremum in FOUR-107 is finite exactly when W=3. For W>3 the lower bound FOUR-019 diverges after subtracting 3R. For W=3, FOUR-024 gives V(R·1)≤3R+m with m the number of probes, so U∞(0)≤m+1. The following finite certificate argument converts that bounded limit into a terminating exact algorithm without requiring a guessed convergence time.

Each Uₜ is nondecreasing and one-Lipschitz in each coordinate, properties preserved by shifts, maxima and minima. Its finite limit has the same properties. Choose any ordered triple of distinct indices a,b,c occupying the top three positions in that order. Normalize x_c=0 by translation and use nonnegative coordinates

    x_a=u+v,    x_b=v,    x_c=0,    x_i=−w_i for every other i.

The defect E=U∞−T is nonnegative and weakly decreasing in **every** coordinate u,v,w_i. Increasing u adds one to T and at most one to U∞. Increasing v adds two to T and at most two to U∞. Increasing a w lowers an outside score without changing T. Thus E≤E(0)≤m+1. For every integer level j from zero through m+1, the set E≤j is upward closed in the nonnegative coordinate lattice and has finitely many minimal elements. Indeed any infinite sequence in one natural coordinate admits an infinite nondecreasing subsequence, and repeating for all coordinates excludes an infinite antichain. Every member lies above a minimal one by descent.

Consequently the **exact** U∞ is describable by finitely many lists of nonnegative vectors. Enumerate all such lists for each triple and level, always allowing the full set at the highest level. At a score vector use a fixed tie rule, taking T plus the least level with a listed vector dominated by the normalized coordinates. Check P U≤U globally. This needs only finite comparisons: enumerate the weak order of the n input scores and the consecutive sorted gaps, truncating each gap above the largest listed coordinate plus three. Every comparison determining the triple and the list memberships at the input and each one-step successor is unchanged by this truncation. They compare differences to thresholds up to the largest listed coordinate after shifts by at most one. The change in T is also unchanged, since a change of top positions can only exchange scores within one unit of each other. Thus all inequalities can be checked with finite integer arithmetic. Every passing list gives an upper bound on U∞ by FOUR-107.

Dovetail this enumeration with computing the lower bounds Uₜ(x) at any desired x. Stop when an upper and lower value agree. A finite exact list exists and the integer lower values eventually attain it, proving termination. The matching horizon t certifies exact equality V(R·1+x)=3R+U∞(x)−1 whenever R+min x>t. In particular at x=0 a final finite initial search yields the least permanent affine onset. This is a computability result, with no small running-time bound assumed.

## FOUR-109 · Replacing certificate enumeration by a finite score game

The list search in FOUR-108 can be replaced by increasing a single truncation radius C≥1. Normalize integer scores by subtracting their third highest value. Clip each coordinate to [−C,C]. Write π_C for this map with labels retained. Candidate upper potentials have the form T(x)+E(π_C x). Start every E at zero and iterate the following finite operator. For each class z take

    max over x in z   min over j   max over a
        [1+T(x−D(j,a))−T(x)+E(π_C(x−D(j,a)))].

Inside the outer maximum it suffices to use normalized representatives clipped at C+1. Indeed the third order statistic decreases by zero or one and this change is determined by the coordinates at or above zero and the decrements there. Each coordinate beyond C+1 remains saturated after normalization at the child, and the change in T only depends on the high entries and their decrements. Values far above the third position contribute exactly their own decrements. The same proof applies with a minimum over representatives for a lower iteration.

Iteration from zero is nondecreasing since P T≥T. At stabilization the upper result is a global supersolution. Lower iteration at finite time t bounds Uₜ−T from below by induction, and is exact at the uniform origin when C>t, since no saturation occurs in those t moves. For W=3, once C exceeds every basis coordinate in FOUR-108, E∞ factors through π_C. Indeed the top two gaps from the third can themselves be used as coordinates, each decreasing the defect as it increases, with no requirement to order those two. The other gaps are downward distances from the third. Choose the triple by a tie rule independent of the ordering of its first two. Clipping then preserves all tests. The exact E∞ is a fixed point of the upper operator at such C. The increasing finite iteration must therefore stabilize below it and being a supersolution must equal it. Thus increasing C with dovetailed iteration and a matching lower horizon gives a terminating procedure. For a known probe count m one may abandon a radius when a value exceeds m+1 by FOUR-108.

## FOUR-110 · A finite certificate for all error budgets

For the binary menu containing every nonconstant subset question on n identities,

    V((b+1)·1)=ceil(log₂ n)+3b    for 3≤n≤12 and every b≥0.

The lower bound follows by the uniform pruning rule of DRX-000120 ONE-089. Directly, run the strategy for one more life per row on the reduced state until at most two reduced survivors remain. Before that moment the old budget must cover at least three extra lives by the triple lower bound. At the crossing select three formerly positive rows including all current survivors. Their old lives are exactly one larger than the new counts, even for rows just eliminated. Thus with two survivors the old budget covers the exact pair cost plus three. With only one it covers at least three. This saves three per reduction down to the truthful binary depth ceil(log₂ n), attained by balanced splits. At n=3 the triple bound and total lives suffice.

For the upper bound the local lattice.py implements FOUR-109 on permutation orbits, since the native menu has no unstopped score operator. A sorted vector is enough, and a question is determined by how many entries it selects at each distinct score. Complementation interchanges the replies, so sizes through floor(n/2) suffice. The fixed point at C=1 for n=4,…,12 has origin value 0,1,1,1,1,2,2,2,2. Adding 3(b+1)−1 gives the claimed prices. In latticecheck.log the respective iterations including the final equality check are 1,2,3,3,3,4,4,4,4. For n=13 through 16 this radius yields 3 after 14 iterations, one above the truthful lower bound.

Replay with PYTHONPATH=$PROJECT/samcalc3_5 python3 -B latticecheck.py. See latticecheck.pkl.gz for upper arrays and the eight independent finite SAMcalc 3.5.0 policies at n=4,…,7 and b=0,1. All returned True under ObservationPlan.verify. The n=7 checks visited 127 and 2186 states. The first run in lattice.log and lattice.pkl.gz also includes finite horizon lower values through n=11.
## FOUR-111 · The apparent break at thirteen disappears

At radius two the same certificate search stabilizes in five iterations with origin value two at **each n=13,14,15,16**. Thus the exact formula of FOUR-110 holds throughout 3≤n≤16. The one-unit gap in the radius-one certificate came from combining score states too aggressively. See latticetwo.py, latticetwo.log and latticetwo.pkl.gz, replayed using the same PYTHONPATH as latticecheck.py. This extends to every error budget by the supersolution comparison.

The first power of two after this range really does break the formula. At n=32, b=1 the proposed depth eight would need 32·9=288 transcript leaves but there are only 256. Pad short paths to depth eight and for each identity use the truthful path plus the eight choices of one flipped position. The first differing position distinguishes paths for one identity, and correctness separates identities. Thus the price is at least nine. The same count excludes n≥29 through 32.

## FOUR-112 · Checking one action per compressed state

The unrestricted binary game permits a faster certificate for the infinite score lattice. Sort the scores, subtract the third highest, clip to [−C,C], and let E be a nonnegative integer array on those representatives. Two finite checks suffice.

1. Moving any nonzero entry one step toward zero and sorting again must weakly increase E.
2. Each representative has a recorded partition. For each of the two replies subtract one on its disagreement side to get y. With π denoting normalization, sorting and clipping, verify

       T(x)+E(x) ≥ 1+T(y)+E(π y).

These checks work because an unclipped vector narrowing to x can use the recorded partition with individual labels carried along the sorting permutation. Entries made larger than C or smaller than −C in the original score stay respectively nonnegative or nonpositive relative to the new third score, since that score falls by zero or one. They cannot alter the change of T. Indeed all strictly positive entries count toward the top three, and the loss in T is the number of decremented positive entries plus the shortfall of surviving zeros needed to fill the three positions. After recentering, the clipped successor of the original vector is obtained from the tested successor by moving some coordinates weakly farther from zero on their respective sides. The first check therefore only lowers its E value. This proves the global supersolution inequality of FOUR-107. A constant partition cannot pass because one reply would leave x unchanged.

The missing menu operation is a finite quotient solver for the unstopped score game. In clamp.cpp each representative is stored by the counts in 2C+1 bins. Start with all zero defects. Try cuts of each bin, beginning near half. If no cut works raise the value by one. Propagate the first check as local inequalities. A whole sweep without updates gives the certificate. This procedure requires neither a horizon guess nor storage of all pairs of successors. An independent verifier in clampcheck.py reconstructs the sorted scores and checks both properties directly. The proof uses only the passing arrays. An abandoned radius is not a lower bound on the actual price.
## FOUR-113 · The unrestricted binary game through 64 identities

Let every subset question be available at unit cost. The truthful price is ceil(log₂ n). For every integer b≥1 and 3≤n≤64 the exact price is 3b plus the following constant.

| n | Constant |
|---|---|
| 3–4 | 2 |
| 5–8 | 3 |
| 9–16 | 4 |
| 17–28 | 5 |
| 29–50 | 6 |
| 51–64 | 7 |

For n=2 the exact price is 2b+1 and for n=1 it is zero. The lower half through 16 is FOUR-110,111. By pruning, a one-error bound propagates by three per additional error. For n≥29 the nine-query lower bound at one error is FOUR-111. For n=51 even nine fail. Whichever first question is asked, choose the reply leaving at least 26 identities with the error still available. With eight further questions these need at least 9 transcripts apiece. Each other identity needs one. The total is at least 51+8·26=259>256. Larger n inherit the obstruction. All remaining lower bounds come from truthful depth and pruning.

For each upper endpoint it suffices to verify a certificate there, since unrestricted strategies restrict to fewer identities. FOUR-112 gives the following values, with price at most 3(b+1)−1 plus root defect.

| n | Radius | States | Root defect | Files |
|---|---|---|---|---|
| 28 | 2 | 2106 | 3 | c28.2, c28.2.log, clampcheck.log |
| 50 | 3 | 196000 | 4 | c50.3, c50.3.log, verify50.log |
| 64 | 2 | 11718 | 5 | c64.2, c64.2.log, clampcheck.log |

Build with g++ -O3 -std=c++17 clamp.cpp -o clamp. Run ./clamp 50 3 5 > c50.3 with stderr in c50.3.log, similarly 28 2 5 and 64 2 7. Verify using PYTHONPATH=$PROJECT/samcalc3_5 python3 -B clampcheck.py c28.2 c50.3 c64.2. No compiler output is trusted by the proof without the finite comparisons. The n=50 upper bound improves by one over the radius-two result. In particular the one-error transcript boundary of 50 holds unchanged as the additive-overhead boundary for every larger error count.
## FOUR-114 · Controls around the boundary

The direct representative search latticemore.py at radius one returned defect 2 for 12 and 3 for 13 through 16. The runs at 17,20,24,28,32,33 had no stable array in 35 iterations, reaching 7,8,11,11,11,11 at the root (latticemore.log). No later results were retained from this pass. At radius two the independent checks in clampcheck.log cover cN.2 for N=17,20,24,28,29,32,40,44,48,50,51,52,64. The upper defects were respectively 3,3,3,3,4,4,4,4,4,5,5,5,5. For 80 and 100, the stopping cap seven was exceeded (c80.2.log, c100.2.log), without an upper certificate. At radius three n=49 has a verified array with 184240 states and defect four (c49.3, c49.3.log, verify49.log). At n=51 the same radius gives 208250 states and defect five (c51.3, c51.3.log, verify51.log, checked by python3 -B clampcheck.py c51.3).

Independent finitevolume.py uses integer histograms by remaining lives and transcript pruning. A node with t moves and xᵢ rows at i lives needs at least Σ xᵢ Σ_{j=0}^{i−1} binom(t,j) transcripts by distinct substitution positions. A subset split is specified by a selected count at each life level. Retain the matching counts and shift the others down by one on each answer. Both children must be feasible. This enumerates all subsets up to permutation. The log finitevolume.log lists additive overhead, error count, candidate upper size capped by the preceding count, feasible size and cache size. It independently attained 4,8,16,28 respectively for overheads 2 through 5 at one through three errors. At overhead six it reduced the one-error count from 51 to 50 and attained 50 again at two errors. These checks supplement the all-budget certificates.

## FOUR-115 · The golden-ratio window for unrestricted binary questions

Write K(n)=sup_b(V_n(b)−3b) for full binary subsets, n≥3. Let φ=(1+√5)/2. Then

    log_φ n − (1/2) log_φ log_φ n − O(1) ≤ K(n) ≤ log_φ n + O(1).

For the lower bound pad to depth K+3b=t. The transcript bound gives n·binom(t,b)≤2^t. Take Bernoulli mismatch probability p=φ^(−2)/2, so 1−p=φ/2. Then binom(t,b)2^(−t) equals φ^(−K) times the corresponding binomial point probability. Choose b nearest pK/(1−3p), which is nonnegative. The point is within a constant of the mean and Stirling's bounds give probability Ω(1/√K). Hence n≤O(φ^K√K). This tilt mirrors DRX-000120 TWO-038 with steps −1,+2 in place of −1,+1.

For the upper bound assign distinct length-L binary words without consecutive zeros, where L=log_φ n+O(1) suffices by the Fibonacci recurrence. Extend them by infinite ones. Maintain a received stack. Whenever appending a bit creates a suffix 00, remove both zeros and the preceding bit if present. Each identity requests its next target bit if the stack is a prefix of its extended word and requests zero otherwise. This defines a subset question at each step.

Here is a precise progress check. For each identity take progress to be stack length if on target. Otherwise simulate truthful correction by appending zeros until the stack first returns to a target prefix, and define progress to be that prefix length less the required number of steps. This correction terminates since repeated zeros remove wrong suffixes. A truthful step increases progress by one. From an on-target state, a wrong append of one can be undone by two zeros, losing at most two progress units. A wrong zero after a one can be erased along with that one by one more zero, losing two, and a wrong zero after zero immediately removes at most two previously correct bits. From an off-target state the wrong one is removed by the next two zeros, losing two. Empty-stack underflow only helps. Thus progress after t steps with at most b flips is at least t−3b. At depth L+3b the first L bits of the current stack must be correct, since a correction to a target prefix never adds permanent bits while off target. This proves the bound.

## FOUR-116 · The remaining half-logarithm

The suggested sharper bound is K(n)=log_φ n−(1/2)log_φ log_φ n+O(1). The following reduction isolates a sufficient invariant. Put x=K−t+3·mismatches for each identity. The controller must keep the sum of the three smallest x bounded below, by FOUR-107. Let A_j count scores ≤j. Split each exact score level equally for K−L moves with fixed L. Then

    A_j(t+1) ≤ (A_{j+1}(t)+A_{j−2}(t))/2 + 1.

At time K−L the linear evolution is bounded by O(n φ^(j−K)/√K) by the same tilt and a geometric sum. Rounding adds O(1+j−L) for j≥L. Indeed going back s steps the threshold is j+s−3Y with Y binomial(s,1/2), while the minimum score is L+s. Counting possible rounding times up to a fixed offset thus costs at most the expected waiting time for floor((j−L)/3)+2 successes. Hence for n≤c φ^K√K with sufficiently small c and large fixed L the scores at that time obey A_j≤φ^j, and earlier the minimum stays positive.

A permanent strategy from every such profile would close the gap. The difficulty is a single leader at score −k. If the same leader is tracked, let B(k,j) bound the number of other rows at scores ≤j. The two successors have leader indices k+1 and k−2. At thresholds j−1 capacity must accommodate every old row through j−3 in each child, and the exact level j must be divided. With levels in one congruence class modulo three a sufficient pair of conditions is

    min(B(k+1,j−1),B(k−2,j−1)) ≥ B(k,j−3),
    B(k+1,j−1)+B(k−2,j−1) ≥ B(k,j)+B(k,j−3).

Keeping all outsiders above k/2−O(1) would ensure triple safety. The simple bound φ^j has harmonicity but does not force this moving cutoff. A pure exponential in j−k/2 makes the leader branch easier, but imposes too large an envelope on return to normal play. A transition between these regimes, including integer rounding and entry and exit, remains open.

## FOUR-117 · A Fibonacci controller closes the binary capacity gap

**For unrestricted binary questions, the maximum number of identities identifiable in 3b+K questions for every error allowance b is Θ(√K φ^K)**, where φ=(1+√5)/2. Equivalently the least universal overhead is

    K(n)=log_φ n − (1/2) log_φ log_φ n + O(1).

The lower bound on K(n) and the initial balancing phase are FOUR-115,116. What remains is to prevent a single exceptionally plausible identity from disrupting the other scores. The controller below counts short binary words. Their lengths encode the score of a possible rival. The number of ones allowed in the word decreases as the leader pulls farther ahead. This change of capacity matches both possible replies exactly.

### Scores and safety

Use an integer starting score J and give identity i score xᵢ=J−t+3cᵢ after t answers with cᵢ disagreements. A match costs one score unit and a mismatch adds two. Scores are always congruent modulo three. We ensure the three smallest scores have sum at least three. This gives price ≤3b+J+1. Indeed for R=b+1 the top three lives R−cᵢ have sum at most 3R+J−t−1. Play until at most two identities have positive lives. At the crossing the third life is zero, so with two survivors the sum minus one pays for pair identification, and with one survivor the same time bound holds. The game must reach this crossing because the upper bound on three lives decreases with t. A constant question, if used, can be simulated by supplying its common answer for free, which introduces no extra disagreements with a true row.

Write F₀=0,F₁=1 for Fibonacci numbers. In ordinary play all scores are nonnegative and for j≥0 we require

    A_j ≤ 1+F_{j+2}, where A_j counts scores at most j.

At most two rows have score zero. Thus the triple is safe, since any other score when zero is present is at least three. It suffices to test thresholds congruent to the scores, since the bounds increase with j.

### Ordinary steps and entry to leader play

Split each exact level as evenly as possible between replies. At the new threshold j−1, both children contain all old rows through j−3, plus the matching part of level j. For j≥3 the new count is at most ceil((A_j+A_{j−3})/2), at most 1+F_{j+1} by the Fibonacci identity. At j=1,2 the upper bounds are respectively ceil(3/2)=2 and ceil(4/2)=2, both sufficient. At j=0 at most one row drops to −1. If this happens call that row the leader. All other scores are ≥2.

### Leader capacities

Let the leader have score −k with k>0. For every aligned threshold j≥0 cap the number of **other** rows through j by

    B(j,i) = number of binary words of length j without adjacent ones and having at most i ones,
    i=(2j−k)/3.

Set B to zero at negative i or negative length. Require the outsiders to be nonnegative. Entry at k=1 works because at j=2,5,8,… the allowance (2j−1)/3 is at least ceil(j/2), so all F_{j+2} words are counted. Subtracting the leader from the ordinary bound gives precisely this allowance. Every outsider has score at least k/2. If equality holds at some level, that level contains at most one outsider, because B(j,0)=1. Thus the three smallest scores have strictly positive sum and by congruence their sum is at least three.

For a threshold j the capacities of the two children at j−1 are B(j−1,i−1) on a leader match and B(j−1,i) on a leader mismatch. In each child every outsider through j−3 enters. These old rows number at most B(j−3,i−2), which fits either capacity by appending two zeros. Furthermore, for j≥3,

    B(j−1,i−1)+B(j−1,i) = B(j,i)+B(j−3,i−2).

To verify, let P_j(z) count the words by their number of ones. The generating series in length is (1+zt)/(1−t−zt²), by the last-bit decomposition. Multiplying numerator and denominator by 1−zt gives (1−z²t²)/(1−(1+z)t+z²t³). Compare length coefficients and sum powers of z through i. Thus the two residual capacities together accommodate the whole of level j. Each level can be assigned independently because the next threshold for the same child already includes that entire level whatever its split.

At j=1 the only nonempty case is k=2,i=0. The capacities are zero and one. At j=2 the possibilities are k=1,i=1 with capacities one and two, or k=4,i=0 with capacities zero and one. There are no outsiders at zero. Empty levels with negative allowance require nothing. This checks all boundary cases. When the leader rises to zero or one the outsider caps are at most F_{j+2} at threshold j, and adding back the leader returns the ordinary bound. Otherwise continue with k+1 or k−2.

### Completing the estimate

Start with n≤c√J φ^J, where c is sufficiently small. After J−L balanced moves of FOUR-116 all scores are ≥L, and the count at aligned j≥L is at most Cc φ^j + C'(1+j−L) for absolute constants and J≥2L. Since F_{j+2}≥φ^j, choose L large and c small to enter ordinary play. Earlier every score was positive. Taking J=K−1 proves the capacity lower bound. The matching upper bound is the tilted transcript count of FOUR-115. This resolves the controller question of FOUR-116.
## FOUR-118 · A stronger integer controller

Distinguish two colors for the first bit of a word when that bit is one, without changing its contribution to the count of ones. With P'_j now counting these words the initial polynomials are 1 and 1+2z. The same last-bit recurrence applies at j≥2. The generating numerator becomes 1+2zt over 1−t−zt². After multiplication by 1−zt its degree in t is still only two, so the crucial j≥3 equality persists. The support and the padding by two zeros are unchanged.

Use ordinary bound 1+P'_j(1), starting 2,4,5,8,12,19. At j=1 at most two reach zero. At j=2 at most three reach one, allowed by four. The leader boundary j=2,k=1 now has capacities one and three for four rows. The other boundary cases are unchanged. At entry the word length bound on the number of ones still applies. This proves the improved controller.

## FOUR-119 · Effective capacity bounds

The menu lacks the leader-capacity recurrence. Run python3 -B fibcheck.py and python3 -B fibplus.py to reproduce fibcheck.log and fibplus.log. The independent finite sums use binom(j+1−r,r) words with r ones by removing mandatory spacing. In the colored variant the extra term counts an initial 10 and a free no-adjacent-ones suffix, with the length-one exception handled separately. Each script checks 84168 leader parameter pairs through j=500, including the first empty cases and all ordinary transitions.

For integer overhead K start J=K−1. At time t store an upper array for cumulative counts through J−t+3i, starting at [n]. Pad on the left by zero and on the right by n, and take ceilings of consecutive pair averages. Whenever every entry meets the ordinary bound at the corresponding threshold, switch permanently. The search tries times 1 through J, so the warmup cannot have a negative score. Monotonicity in n permits binary search. The upper column is the smallest transcript bound tested over 0≤b≤K. Each lower column is sufficient for every b.

| K | Plain | Colored | Transcript upper |
|---|---|---|---|
| 4 | 12 | 16 | 16 |
| 5 | 17 | 24 | 28 |
| 6 | 32 | 40 | 51 |
| 7 | 49 | 65 | 89 |
| 8 | 88 | 128 | 154 |
| 10 | 232 | 321 | 451 |
| 12 | 640 | 896 | 1295 |
| 16 | 5056 | 6936 | 10249 |
| 32 | 15406395 | 21293504 | 31900832 |

At K=256 the ratios to the tested upper bound are approximately 0.47474 and 0.65608. These are finite ratios. The log fields are K, certified n, warmup length, selected upper-bound error count, upper n and ratio. In particular n=65 has price 7+3b by truthful depth and pruning. For 90≤n≤128 the price is 8+3b for every b≥2, by the two-error upper capacity 89 at K=7, pruning, and the K=8 colored controller.

## FOUR-120 · The binary transcript bound is asymptotically attainable, including its constant

Let N(K) be the largest n such that for each nonnegative integer b one can identify any of n identities by at most K+3b adaptive binary subset questions with b substitutions. All subsets are available, costs are one, and K tends to infinity through integers. Put

    φ=(1+√5)/2,   p=φ^(−2)/2,   v=1−3p,
    C=(1−φ^(−3)) √(2πp(1−p)/v).

Then

    N(K) ~ C √K φ^K ~ min_{b≥0} 2^(K+3b) / Σ_{i=0}^b binom(K+3b,i).

The permanent controller alone gave the order of growth. To reach the constant, continue accounting for the moving distribution of disagreement counts well after the first possible leader. Use the colored Fibonacci counts as a reserve. Fade out the moving part when the leader is exceptionally far ahead. The two possible changes of leader score give enough capacity to do that.

### Upper bound

Take b nearest pK/v, t=K+3b. Then t=K/v+O(1) and b=pt+O(1). With Y binomial(t,p),

    2^(−t) Σ_{i≤b} binom(t,i)
      = φ^(−K) Σ_{l≥0} φ^(−3l) Pr(Y=b−l)
      ~ φ^(−K) / ((1−φ^(−3))√(2πtp(1−p))).

Stirling gives the point asymptotic for fixed l and the same asymptotic for the largest point probability by the binomial mode. Geometric domination permits summation. Distinct legal transcripts give the upper bound.

### Moving capacities

Fix 0<ε<1/4. Take n=floor((1−ε)C√K φ^K), J=K−1 and the scores and level conventions of FOUR-117. Choose δ=ε/10 and T=floor((1−δ)K/v). Let

    E_t(j)=n Pr(J−t+3X≤j),     X binomial(t,1/2).

This is a real-valued array, independent of the answers. For every j,

    2E_{t+1}(j−1)=E_t(j)+E_t(j−3).

On aligned thresholds j≡J−t mod 3 the tilt of the upper bound gives

    E_t(j) = n φ^(j−J) Σ_{l≥0} φ^(−3l) Pr(Y=(j−J+t)/3−l).

There are three useful bounds.

* Uniformly, E_t(j)≤O(√K) φ^(j+1).
* At T the maximum tilted point probability gives E_T(j)≤((1−ε)/√(1−δ)+o(1))φ^(j+1).
* Choose a sufficiently small fixed η>0 depending on ε, and write m=floor(ηK). For t≤T and j≤m+3, E_t(j) is exponentially small in K. Indeed the tilted score has mean J−vt≥δK−1. For η<δ/4 and large K its lower-tail event requires a deviation of at least δK/6 in the binomial count. The elementary exponential bound exp(−2(δK/6)²/t) dominates the factor O(√K) φ^(m+4) for sufficiently small η. At t=0 the event is empty.

### Reserving integer slack

Let B(j,i) denote the **colored** counts of FOUR-118 and P_j their unrestricted total. Thus P_j=φ^(j+1)+(−φ)^(−j−1), by the initial values and recurrence. For ordinary thresholds put i=2j/3 (real), using the unrestricted count P_j. For a leader at score −k<0 use i=(2j−k)/3 and B(j,i), as before. Denote the relevant count by B and set

    h(i)=δ+(1−δ)·0.99^max(0,i−M)

for a sufficiently large fixed integer M. The base real capacity is h(i)B. Ordinary capacities have a further one added, as in FOUR-118. In the sum-of-children comparison this one cancels in ordinary play, including when a new leader appears, whose own place it then pays for. On exit from leader play use only the ordinary capacity minus that one for outsiders.

For clarity the following inequalities concern j≥3. Denote the old j−3 count by B₋, and the child counts at j−1 by B₁,B₂, before scaling. During leader play their allowance indices are i−1,i, except on exit where the ordinary index is at most the corresponding child index and the unrestricted count is available. At k=1 on exit the ordinary index is i−1/3 and the original i already counts every word at j−1. At k=2 the exit index is i. Thus one can use the original counts and the multipliers h(i−1),h(i) as lower bounds. We have B₁+B₂=B+B₋ and B₁≥(5/2)B₋ when j−3≥2. For the latter append 00 or 01 to each old word and also 10 to those ending in zero. At least half end in zero for length ≥2, by changing a final one to zero, preserving the first color. Only large j need this estimate. Each child count is at least twice B₋ there.

When i>M the surplus of child base capacities above the two parent base capacities is therefore at least

    [h(i−1)−h(i)] B₁ − [h(i−2)−h(i)] B₋
    ≥ (5/2−1−1/0.99)[h(i−1)−h(i)] B₋.

In ordinary play both children use multiplier at least h(i−2/3), since the possible entry index is i−1 and counts all words. The surplus is at least

    [h(i−2/3)−h(i)]·2P_{j−1} − [h(i−2)−h(i)] P_{j−3}.

Here 2P_{j−1}≥4P_{j−3} and the ratio of the two bracketed differences (larger over smaller) is at most 1+0.99^(−2/3)+0.99^(−4/3)<3.1. For i>M both surpluses exceed ten by choosing M sufficiently large. Indeed the smaller difference is at least a positive constant times 0.99^(i−M) because the minimum positive step is 1/3. Also B₋≥2^floor((i−2)/2) for large i by free choices at alternate positions, using no more than i−2 ones. Each child separately exceeds the scaled j−3 parent by more than ten as well, since each has at least twice the unscaled count and h(i)≥0.99² h(i−2). For i≤M the original integer inequalities apply without rounding loss. The small j boundary cases are unchanged.

### Adding the moving part

For ordinary play set k=0 in the following factor. Put k₀=floor(m/4), λ=K^(−3/4) and

    g(k)=max(0,1−exp(λ(k−k₀))),     a_t=(1+K^(−2))^(t+1).

Add to each real base capacity, before taking the floor,

    W_t(k,j)=a_t g(k) E_t(j)  if j≥m,     zero otherwise.

The ordinary extra one remains. Here are the checks needed to use the enlarged integer capacities.

1. At the start g(0)a₀≥1 for large K, so every initial count fits. At time T wherever W is present, j≥m and k<k₀. The allowance exceeds ceil(j/2) for large K, so B=P_j and h(i)=δ+o(1) uniformly. Since a_T=1+o(1) and δ+(1−ε)/√(1−δ)<1, the capacity fits inside the permanent colored controller. At all other positions it already fits.

2. In a leader step with k≥2 the two factors have sum at least 2g(k). Before truncation this is exp(λ)+exp(−2λ)≤2, and truncation only raises the children. At k=1 use g(0) on exit. In ordinary play both factors are at least g(1). The possible shortfall in these last two comparisons is O(exp(−λ(k₀−2))), smaller than K^(−2) for large K. The ratio a_{t+1}/a_t absorbs it since g(0),g(1) tend to one. By the heat identity, the sum of the two moving child terms is at least the sum of the moving terms at j and j−3. At j=m the children have been cut off, losing only an exponentially small amount. Removing a parent term does not hurt.

3. Each child separately must accommodate the old threshold j−3. When that moving term is positive, g of either child is at least g(k)−O(λ), since g is λ-Lipschitz on nonnegative arguments. Also E_{t+1}(j−1)≥E_t(j−3). The possible deficit is at most O(λ√K)φ^(j−2)=o(P_{j−3}). Here k<k₀ and j≥m+3, so both children have unrestricted word counts and the separate base slack is at least a fixed positive multiple of P_{j−3} by the factor-two estimate and h≥δ. This pays the deficit.

4. Whenever a moving parent term is positive we have i>M and the base surplus pays for both child floors and any cutoff loss. If only a child has a moving term it can only help. Thus every comparison in FOUR-117 remains valid. In particular no new outsider with 2j≤k appears from the moving part. Ordinary thresholds near zero and leader entry and exit at small j retain their original safety rules.

The level allocations therefore exist for the first T steps, and the permanent controller takes over afterward. Initial score J gives overhead J+1=K. Since ε was arbitrary the lower and upper constants coincide.
## FOUR-121 · Quantitative approach to the transcript bound

With the same constant C the relative error in FOUR-120 is O(√(log K/K)). The upper estimate follows even with O(1/K) from the adjacent binomial ratios at the selected t: for index b−l the ratio of its point mass to that at b is a product of l factors, the s-th equal to 1+O((s+1)/t) for s≤√t. Thus the product is 1+O((l+1)²/t) in this range, summable with geometric weights. The rest has exponentially small geometric weight. Stirling at b gives relative error O(1/t).

For the lower estimate use δ=A√(log K/K), ε=10δ in FOUR-120, with A a sufficiently large absolute constant. Use natural logarithms. Choose m=floor(B log K) and k₀=floor(m/4) with B sufficiently large first. The small-threshold heat bound remains o(1) uniformly through T by taking A large compared to √B, since its exponential probability factor is at most exp(−cδ²K) for an absolute c>0. At T the tilted maximum point estimate has relative error O(1/K), so the switch still fits with room of order δ. In the base estimates h(i)≥0.99² h(i−2) and the surplus bounds remain uniform since 1−δ≥1/2. For j≥m and k≤k₀ the decaying part of h is o(δ) by choosing B large. The separate child slack in this range is at least a constant times δP_{j−3}.

Replace the leader factor by

    f(k)=1/(1+exp((k−k₀/2)/10)),     g(k)=max(0,f(k)−K^(−4)).

It vanishes at and above k₀ for B sufficiently large. For k≥2 the increase over the preceding two steps of going toward zero in k dominates the loss on a single increasing step. Indeed the logarithm of |f'| has derivative of magnitude ≤1/10, so the integral over the preceding two units is at least 2 exp(−3/10) times the integral over the next unit. Truncation preserves the sum comparison. At k=0,1 the deficits are o(K^(−2)), absorbed as before. The initial factor g(0)a₀ exceeds one.

Only the individual child comparison needs a sharper argument. Write E=E_t(j−3) with j≥m+3, g(k)>0. If E_t(j)≥2E, each child receives heat at least 3E/2 before modulation. Both child factors are at least exp(−1/10)g(k)−K^(−4), so the deficit is O(K^(−4)E), negligible by the uniform bound. Otherwise either t is small or E itself is small relative to P_{j−3}.

Specifically choose a large constant D independent of B and take B large compared to D. For t<D log K a reachable leader has k≤t, so both changes in g are O(K^(−4)) and negligible. For t≥D log K put r=(j−J+t)/3. The inequality E_t(j)<2E forces r>t/3. Otherwise the sum of binomial coefficients below r is at most the coefficient at r by consecutive ratios at most 1/2. In the tilted representation of E, terms with l≤t/24 then use index r−1−l≥t/4 for large t, above the mean pt by a linear amount. Their total is exponentially small by the binomial tail bound, and larger l are exponentially suppressed by φ^(−3l). Hence E/P_{j−3}=O(√K exp(−c' t))=o(δ) for D sufficiently large. This proves the individual comparison on every reachable state and completes the rate estimate.

In particular the absolute uncertainty in the leading approximation is O(φ^K√log K). The asymptotic ratio in FOUR-120 is one even though the simpler finite warmup calculations in FOUR-119 had ratios below 0.66 at K=256.

## FOUR-122 · Interpolation improves the relative error to O(log K/K)

With C as in FOUR-120,

    N(K)=C√K φ^K (1+O(log K/K)).

The improvement uses the interpolation and second-difference idea in the DRX-000120 TWO notes at elapsed 6238 and 6273 seconds, adapted here to the two asymmetric binary leader steps. It dispenses with a hard cutoff on the heat. Around the switch the available heat can be nearly the entire Fibonacci capacity, so it is important to measure the small difference between them.

### Parameters

Keep J=K−1, p,v and E_t(j) as before. Let m=ceil(B log K) with a sufficiently large constant B, k₀=floor(m/4), T=floor((K−10m)/v). Use n=floor((1−A m/K) C√K φ^K) for a sufficiently large absolute A. Take δ=1/K and

    h(i)=δ+(1−δ)·0.99^max(0,i−m),
    a_t=(1+3/K)(1+K^(−3))^t,
    g(k)=max(0,1/(1+exp((k−k₀/2)/10))−K^(−8)).

Take B large enough that 0.99^(m−3)≤K^(−12), g(k)=0 for k≥k₀ and 1−g(0),1−g(1)≤2K^(−8). Use the same word count and index i as in FOUR-120. Replace the real capacity before flooring by

    h(i)·B_word + (1−h(i))·a_t g(k) E_t(j).

In ordinary play add one after flooring as before. The moving term can be nonzero only when i>m and k<k₀, where the word count equals the unrestricted P_j. This remains true at the adjacent thresholds used in any comparison involving a moving term, since j>1.5m−O(1), k≤k₀+2. To check the starting profile it suffices to consider j≥J. Now h(i)≤1/K+K^(−12) for j≥J at the start, so the moving term alone suffices. At time T the maximum tilted point bound gives a_T E_T(j)≤P_j for every j≥1.5m−3 by taking A large. Thus all capacities fit inside the permanent controller. The adjustment to a_t does not change its successive ratios.

### A narrow strip of small deficits

For aligned j between m and 4m and t≤T write e_t(j)=a_t E_t(j)/P_j. Uniformly there,

    e_t(j) ≤ 1−c m/K,
    |e_t(j)−e_t(j−3)|=o(1−e_t(j−3))

for the second inequality in the interior 1.4m≤j≤3.5m. Here c>0 is absolute. To see the first, use the tilted sum in FOUR-120. When t<K/2 these thresholds are below the minimum score. Otherwise let r=(j−J+t)/3, d=pt−r=(K−1−vt−j)/3≥m for large K. Below its mode a binomial(t,p) point at r or lower is at most

    (1+O(1/K)) exp(−c₀ d²/K) / √(2πtp(1−p))

for a constant c₀>0. This follows by multiplying ratios s(1−p)/((t−s+1)p) at successive downward steps from the mode, each at most 1−c₁(pt−s)/t when s≤pt, and applying Stirling at the mode. Negative indices contribute zero. Since K−vt≤3d+4m+1 and t≥K/2, the factor √(K/(vt)) costs at most exp(O((d+m)/K)). The quadratic term absorbs the linear d term up to O(1/K) in the exponent. Taking A large absorbs the m/K term and proves the first inequality, including the negligible relative difference between P_j and φ^(j+1).

For the second, replacing P_j by φ^(j+1) costs O(K^(−10)) here. The second difference in r of each tilted point probability is O(t^(−3/2)) uniformly. Indeed expanding (1−p+p exp(iθ))^t and integrating against the relevant exponential on [−π,π] extracts the coefficient. The second difference introduces a factor of magnitude ≤θ² and the polynomial has magnitude ≤exp(−c₂tθ²) by its squared modulus 1−2p(1−p)(1−cos θ). Integrating gives the stated bound. The geometric sum times O(√K) therefore gives second differences of e_t in steps of three bounded by O(1/K). A nonnegative sequence D=1−e_t with these second differences satisfies

    |D(x+1)−D(x)| ≤ D(x)/L + O(L/K)

in step indices when L steps fit on either side. Sum the first differences in the direction of decrease. Take L=floor(√m) and use D≥cm/K. This proves the relative estimate. Finally e_{t+1}(j−1) is a convex average of e_t(j),e_t(j−3) multiplied by 1+K^(−3), since P_j+P_{j−3}=2P_{j−1}. Accordingly its deficit also differs from that of e_t(j−3) by a relative o(1). These conclusions continue to hold for 1−g e at a common multiplier 0≤g≤1, by adding the constant 1−g to g times the old deficit.

### The two child inequalities

If no term moves, use the scaled base proof of FOUR-120 unchanged. Suppose i>m and some moving coefficient is active. Denote the old threshold j−3 by a minus sign and the two child thresholds j−1 by 1 and 2. Write h=h(i), h₋=h(i−2), h₁,h₂ for the corresponding scales. In all comparisons h₋≥h_l≥h for each child l. Put W=a_t g(k)E_t(j) without the factor 1−h, and use the analogous notation for W₋,W₁,W₂. Recall that k=0 in ordinary play. The argument of FOUR-121 gives

    W₁+W₂ ≥ (1+K^(−3)/2)(W+W₋).

Indeed when k≥2 the factor sum is at least 2g(k), and when k=0,1 the loss is O(K^(−8)). Here the initial constant in a_t cancels. Starting with all four h values equal to h, the real surplus of the two child capacities over the two old capacities is therefore at least (1−h)(W₁+W₂)/(4K³). Restoring the other h values adds exactly

    Σ_{l=1,2} (h_l−h) P_{j−1} (1−W_l/P_{j−1})
        − (h₋−h) P_{j−3} (1−W₋/P_{j−3}).

For m<i≤2m all thresholds are in the interior strip. The deficits are positive. The leader match child has g no larger than the parent, so its deficit is at least (1−o(1)) times the old minus deficit. This holds for both ordinary children as well. The other leader child need only have nonnegative deficit. Thus exactly the scale-difference comparison of FOUR-120 works with a factor 1−o(1) on the favorable terms. In particular in leader play P_{j−1}/P_{j−3}≥5/2 for large j beats 1+1/0.99, and in ordinary play 2P_{j−1}/P_{j−3}≥4 beats 3.1. The resulting reserve exceeds two because it is at least a positive constant times

    0.99^(i−m) P_{j−3} m/K,

which grows uniformly for j≥1.5i and i>m with our choice of B.

For i>2m, if both W_l≤P_{j−1}/10, the same scale comparison works with favorable terms multiplied by 0.9 and old minus deficit bounded above by one. The reserve again exceeds two. Otherwise the moving surplus alone is at least a constant times P_{j−1}/K³ as 1−h tends to one. The absolute scale restoration is O(K^(−12)√K P_{j−1}) by the uniform heat bound and choice of m. This proves the sum comparison after floors.

For each separate child, the base part h_l P_{j−1} already exceeds h₋P_{j−3} by at least a constant times P_{j−3}/K. The heat comparison of FOUR-121 gives W_l≥W₋−o(P_{j−3}/K) by the same proof with the new cutoff. Explicitly if E_t(j)≥2E_t(j−3), use g(child)≥exp(−1/10)g(k)−K^(−8) and the heat identity. Otherwise r>t/3 and the old minus term is exponentially small relative to P_{j−3} for t≥D log K, with D sufficiently large. For t<D log K reachable k≤t gives both factors within O(K^(−8)) of one by choosing B large compared to D. Since 1−h_l≥1−h₋ this proves the separate inequality after flooring too. Small j and the triple safety condition are unchanged. This completes the interpolated construction and the claimed rate.

## FOUR-123 · The transition in the cost of additional errors

Let N(K,b) be the largest number identifiable at the **single** error budget b with depth K+3b. Keep p,v,C of FOUR-120, write b*=pK/v, and let u=max(0,b*−b). Uniformly for b≥b*−D√K with any fixed D>0,

    N(K,b)/(C√K φ^K)
      = exp(v³u²/(2Kp(1−p))) · (1+O_D(log K/√K)).

For b≥b* the relative error improves to O(log K/K). The transition is flat on the high-error side. In this scaling window the pointwise count ceases to grow relative to the universal capacity even though the naive transcript bound begins growing again.

For b≥floor(b*) prune to allowance floor(b*) by FOUR-110. This gives the transcript upper bound there, within relative O(1/K) of C√K φ^K by the proof of FOUR-121. Use FOUR-122 for the lower bound, independently of how large b becomes.

Suppose instead b<b*. Put τ=K+3b=K/v−3u. At that horizon b−pτ=−vu. The tilted binomial point at b is

    (1+O_D(1/√K)) exp(−v²u²/(2τp(1−p))) / √(2πτp(1−p)).

This follows by Stirling and Taylor expansion of the binomial entropy to second order, the cubic error being O_D(K^(−1/2)). Summing the geometric weights as in FOUR-120 gives the stated upper estimate. For example truncate at l=O(log K) with the constant large, where shifting by l changes the exponent by O_D(log K/√K) and the omitted relative tail is O(K^(−2)).

For the lower estimate run the interpolated strategy of FOUR-122 only until τ, with no final switch. Use

    n=floor((1−A m/√K) C√K φ^K exp(v³u²/(2Kp(1−p)))),

where m=ceil(B log K) and A is sufficiently large depending on D. At τ the transmitted true identity has score at most −1 whenever it has suffered at most b errors. The controller admits at most one negative score. Thus the horizon suffices without any finishing cost.

Here are the changes needed in the proof of the strip estimate. The uniform heat bound gains only a constant depending on D. For t≤τ−D'√K, with D' sufficiently large depending on D, the point estimate exp(−c₀d²/K) in FOUR-122 gives a bound below 1/2 throughout the strip. Indeed d=(K−1−vt−j)/3≥vD'√K/3−O(m), and t<K/2 again contributes zero. Otherwise t=K/v+O_D(√K), with D' fixed. The highest tilted point permitted in the strip has displacement below its mean at least vu−O(m). Bound all points in the geometric sum by the point closest to the mode in that range. Its Gaussian exponent is at most

    −v³u²/(2Kp(1−p)) + O_D(m/√K),

including when vu≤O(m). Therefore the strip deficit is at least c_D m/√K by choice of A. The same second-difference estimate applies, and the remaining proof of FOUR-122 needs no change. All moving heat comparisons are required only up to τ. The single-budget estimate follows.

## FOUR-124 · Pointwise transcript efficiency throughout the approach to criticality

Let b*=pK/v as in FOUR-123. For b≤b* and b*−b=o(K), the exact single-budget capacity satisfies

    N(K,b) ~ 2^(K+3b) / Σ_{i≤b} binom(K+3b,i).

This includes the region where the ratio to the universal capacity diverges. A moving leader cutoff is useful here. See also the parallel q≥3 modulation in DRX-000120 TWO's notes at elapsed 6450 and 6469 seconds.

### Tilt at the requested budget

By FOUR-123 it remains to consider b*−b≥√K. Write τ=K+3b, z=b/τ, ρ=((1−z)/z)^(1/3), ν=log(ρ/φ) and λ=(ρ+ρ^(−2))/2. Then ν→0, ν≥c/√K, and log λ=vν+O(ν²) by differentiation. Use natural logarithms. Take m=ceil(B log(1/ν)) with a sufficiently large fixed B, J=K−1, and n the integer part of (1−Aνm) times the transcript bound with A a sufficiently large absolute constant. Continue using the fair heat E_t from FOUR-120. With r=(j−J+t)/3 on aligned thresholds and Y_t binomial(t,z),

    E_t(j)= n λ^t ρ^(j−J) Σ_{l≥0}ρ^(−3l) Pr(Y_t=r−l).

The sum at t=τ,j=−1 is (1+O(1/K))/((1−ρ^(−3))√(2πτz(1−z))) by the adjacent-ratio estimate of FOUR-121, uniformly for z near p. The largest point probability at any t≥K/2 is (1+O(1/K))/√(2πtz(1−z)). With s=τ−t, for j≥m we consequently have

    E_t(j)/P_j ≤ (1−Aνm)(1+O(ν²)) exp(ν(j+1)−vνs/2).

Indeed √(τ/t)≤exp(O(s/K)), P_j differs from φ^(j+1) by negligible relative error, and for t<K/2 a further factor O(√K) from the crude point bound is absorbed by exp(−vνs/4). This estimate also applies to any index within a bounded distance of m by enlarging B.

### Capacities and drift

Use the construction of FOUR-122 with these changes:

    δ=ν,    h(i)=δ+(1−δ)·0.99^max(0,i−m),
    g_s(k)=1/(1+exp(0.1(k−m/16−0.001νs))),
    a₀=1+3ν,   a_{t+1}/a_t=1+(s+1/ν)^(−2).

Write W=a_t g_s(k) E_t(j). For k≤j/3 use h(i)B_word+(1−h(i))W before flooring. For k>j/3 set W to zero in this formula. Add one in ordinary play as before. The inflation product gives a_t≤1+O(ν), by summing the inverse squares. At t=0 and j≥J the factor (1−h)a₀g_τ(0) exceeds one, so the initial profile fits.

For k≥2 the two child g factors sum to at least 2g_s(k). The logistic argument changes by 1+0.001ν and −2+0.001ν in units before multiplication by 0.1. The integral of the derivative magnitude over the backward interval exceeds that over the forward interval, since its ratio across the combined interval is bounded by exp(0.3). At k=0,1 any relative loss is O(exp(−m/160−0.0001νs)). This is o((s+1/ν)^(−2)) uniformly in s for large B, since (1+x)²exp(−0.0001x) is bounded on x≥0. Thus with uncut W the sum of the two moving child terms exceeds the old sum by at least a constant times (s+1/ν)^(−2) times the child sum.

Whenever a moving term is possible, i>m and k≤j/3 up to bounded adjacent shifts. All four relevant word counts are unrestricted there. Indeed i≥5j/9−O(1) exceeds the maximum possible number of ones for large j. Conversely near the cutoff k=j/3+O(1), all moving terms divided by their P values are O(exp(−0.02j)). If m/16+0.001νs≤j/9 this follows from g_s and ν→0. Otherwise νs≥(1/9−1/24)j/0.001−O(1), since j≥1.5m−O(1), and the heat estimate suffices. Therefore at the cutoff itself all perturbations, including the discarded ones, cost o(0.99^(i−m)P_{j−3}). The unperturbed base surplus of FOUR-120 absorbs them with room for floors, since i≤2j/3. Outside the cutoff only the base comparison is needed.

### Interpolation checks away from the cutoff

For m<i≤2m the active range gives 1.5m≤j≤3.6m, up to bounded shifts. On thresholds m through 4m the deficit 1−a_t E_t(j)/P_j is at least cνm by the tilt bound and large A. Adjacent differences of the normalized heat are O(ν) there. In fact for t≥K/2 the maximum first difference of the binomial mass function is O(1/t), by integrating its characteristic polynomial with one factor of magnitude ≤|θ| as in FOUR-122. After multiplication by O(√K) and including the variation in exp(νj), this gives O(1/√K+ν). At earlier times the heat vanishes in the strip.

It follows that the deficits at the matching child and old minus threshold differ favorably up to a relative o(1) as required by FOUR-122. To spell out the comparison, use the same multiplier g_s(k) on the two old terms. Passing from one old threshold to the other changes the deficit by a relative O(1/m). Averaging to obtain the child heat costs a further o(νm) by the inflation ratio. The leader match child has smaller g, and so do both ordinary children. All child deficits remain positive. Therefore the scale restoration calculation in FOUR-122 gives a surplus at least a constant times νm·0.99^(i−m) P_{j−3}, tending uniformly to infinity for B large. When i>2m and both moving children are below one tenth of the respective word count, the 0.9 version of the same argument applies.

Otherwise set Z=W₁+W₂, the sum of the two child moving terms. We have Z≥P_{j−1}/10. The absolute scale change from the common h is bounded by O(0.99^(i−m) Z), since W+W₋≤Z and the unrestricted Fibonacci terms are O(Z). The heat upper bound then gives s≤O(j+1/ν), as a normalized child heat is bounded below by a constant. Thus 0.99^(i−m)=o((s+1/ν)^(−2)) by j≤1.8i and i>2m. The drift surplus absorbs the change as well as floors.

Each separate child still covers the old minus count. A child g is at least exp(−0.11) times its parent. Thus E_t(j)≥2E_t(j−3) suffices for the moving part. If this fails, r>t/3. For t≥K/2 the old minus contribution is then exponentially small relative to P_{j−3}. For j≤2K use the upper-tail estimate of FOUR-121 with parameter z tending to p and extra factor exp(O(νK))=exp(o(K)). For j>2K use E≤n=φ^K exp(o(K)) directly. For t<K/2 the only reachable case is ordinary play with ordinary children because J−t is positive and large. There the inflation exceeds the tiny relative g loss and the child heat dominates the old minus heat. This proves the separate inequalities with the base slack and (1−h_l)≥(1−h₋).

As in FOUR-123 stop at τ when there is at most one possible true identity. This proves the claimed equivalence, with relative error O(ν log(1/ν)) in the range considered.

## FOUR-125 · Uniform rate from below up to the critical point

One can replace the split into two regimes by using a minimum tilt, as suggested in the DRX-000120 TWO note at 6484 seconds. For all b≤b* with b*−b=o(K) define

    η=max(1/K,(b*−b)/K).

The relative error to the transcript bound is O(η log(1/η)). In particular the bounded transition window of FOUR-123 now admits this sharper estimate against the exact transcript volume.

Use ν=max(D/K,log(((1−b/τ)/(b/τ))^(1/3)/φ)) for a sufficiently large constant D, ρ=φ exp(ν), z=1/(1+ρ³), and λ as in FOUR-124. Then ν is comparable to η, the tilt identity is unchanged and |b−τz|=O(1) in the lifted case. The denominator geometric sum still has relative error O(1/K). For t≥K/2 the heat upper bound in FOUR-124 holds with 1+O(ν) since D can absorb the factor √(τ/t) into λ^(t−τ) as before. For t<K/2 no uniform heat bound is needed. The strip is empty of rows, the cutoff k≈j/3 is unreachable at j≥1.5m−O(1), and the large-moving-child estimate s≤O(j+1/ν) holds since nonzero heat there forces j≥J−t−O(1). All comparisons need only hold at reachable times and leader indices.

In the strip replace the first-difference argument by the curvature calculation of FOUR-122. Specifically two differences on the geometric sum give O(1/K) after normalization, one difference on each of exp(νj) and the sum gives O(ν/√K), and two on exp(νj) give O(ν²). The total is O(ν) since 1/K≤ν and ν tends to zero. With deficit ≥cνm and L=floor(√m) the relative change is o(1). The other estimates of FOUR-124 apply verbatim. At the critical point the bound coincides in order with FOUR-122.

## FOUR-126 · A constant fraction of the transcript bound throughout the lower regime

For every fixed ζ>0, uniformly in 0≤b/(K+3b)≤p−ζ, where p=φ^(−2)/2, one can recover at least a positive fraction (depending only on ζ) of the full transcript volume bound. The proof uses the finite lifetime of a rival. Only score thresholds j≤s−1 matter when s questions remain.

Write τ=K+3b and z=b/τ. For b=0 the truthful bound is exact. Otherwise use ρ=((1−z)/z)^(1/3), λ=(ρ+ρ^(−2))/2 and the fair heat E_t of FOUR-124. Take n the floor of a sufficiently small fixed fraction c of the transcript bound. Here log λ≥d_ζ>0. Use J=K−1. A row remains possible at time t exactly when its score J−t+3·mismatches is at most s−1, s=τ−t. Maintain the capacities only through that threshold and discard rows above it permanently. Every child threshold j−1 that matters has its parent threshold j in range. At s=0 it is enough that at most one row is negative.

For t≥K/2 and aligned j≥0 in range,

    E_t(j)/P_j ≤ C₀ c (2(1−z)/φ)^(j+1) λ^(−(s−j−1)).

Indeed divide the tilted sum by its value at the terminal threshold −1, using ρ/λ=2(1−z). The numerator binomial sum is at most a constant times the largest tilted point probability. The denominator contains the point at its mean b. Their ratio is bounded uniformly, since the variance ratio t/τ is bounded below and the maximum point mass of binomial(t,z) is comparable to (1+tz(1−z))^(−1/2) by Stirling at the mode (when tz≤2 use the trivial upper bound and the mass at zero for the lower bound, as z≤p). Also P_j is comparable to φ^(j+1).

### The controller

Use the scaled base capacities of FOUR-120 with fixed δ=1/4 and a sufficiently large fixed M. Set

    γ=0.46 for z≤1/7,    γ=0.20 for z>1/7,
    L(s)=m/1000+κs,     g_s(k)=1/(1+exp(γ(k−L(s)))).

Here κ>0 is sufficiently small depending on ζ, then m is a sufficiently large fixed integer. For j≥m and k≤0.49j add W=a_t g_s(k) E_t(j) to the real base capacity before flooring, using k=0 in ordinary play. Else add nothing. Set a₀=2 and

    a_{t+1}/a_t = 1+10 exp(−γ L(s)).

The product is bounded by a constant since the exponentials sum geometrically in s. Initially the moving term alone suffices for all nonempty levels, by g_τ(0)≥1/2 and J≥m.

For k≥2 the two g factors of the children sum to at least twice the parent's. Indeed

    exp(γ(1+κ))+exp(γ(−2+κ))<2

for both listed γ and small κ. Apply convexity and monotone decrease of 1/(1+x) to the two exponentials in the logistic expression. At k=0,1 the child factors are at least 1−3exp(−γL(s)) and inflation absorbs the loss. Hence the sum comparison follows by the heat identity wherever no terms are cut off.

Around k=0.49j within a bounded number of units, t≥K/2 on reachable paths because a negative score requires t≥J+1. Here every moving term divided by P_j (or its adjacent counterpart) is O(exp(−0.009j)). To check this, if L(s)≤0.003j, use g_s(k)≤exp(−γ(k−L(s))). In the first range 0.487·0.46−log(2/φ)>0.011. In the second 0.487·0.20−log(12/(7φ))>0.03. If L(s)>0.003j then s>0.002j/κ for j≥m and the power of λ gives any required exponential decay by choosing κ small. Adjacent shifts only change fixed margins (choose κ with strict room and apply the same test separately to each term). The scaled base has relative surplus at least a constant times 0.99^(i−M) for i≤2j/3, which dominates this cutoff loss. Indeed at the cutoff i≥0.503j−O(1), so all adjacent word counts equal their unrestricted P values for large m. The same surplus pays the cutoff at j=m, since there the heat bound is O_m(c) for t≥K/2 and it vanishes for t<K/2 at these bounded levels. Take c small last.

### Individual child feasibility

Whenever the minus term at j−3 is active and the children are not cut off, the moving part on either child must cover E_t(j−3) times its parent multiplier, up to the separate base slack. At t<K/2 there is no leader and no entry to leader play. Inflation absorbs the g change and E_{t+1}(j−1)≥E_t(j−3). In fact the same holds whenever t<J−1.

For t≥J−1 put r=(j−J+t)/3≤b. When 0<r<t/2,

    E_{t+1}(j−1)/E_t(j−3) ≥ (t+1)/(2r).

This follows since the sum of binomial coefficients through r−1 is at most binom(t,r)·r/(t+1−2r) by bounding successive downward ratios by r/(t+1−r). For r≤0 the old minus term is zero. The child g factors are at least exp(−γ(1+κ)) times the old factor.

If z≤1/7 then b≤K/4, giving a heat ratio at least 2−o(1), enough for γ=0.46. If z>1/7 and r≤0.39t the ratio is at least 1/0.78, enough for γ=0.20. In the remaining case j>J+0.17t. Here n≤exp((0.5+o(1))K), since the transcript bound has natural log per K at most

    [log 2 + z log z + (1−z)log(1−z)]/(1−3z) + o(1).

The expression decreases on [1/7,p] (its derivative has the sign of log(8z(1−z)²), negative below p), and its value at 1/7 is below 0.5. Since 1.17 log φ>0.56, even the entire n is exponentially small relative to P_{j−3}. The individual base slack therefore covers the loss. These arguments use unrestricted counts whenever a term is active, as k≤0.49j leaves i≥0.503j. With large m the floors are covered by the same base slack as in FOUR-120. This completes the finite-horizon strategy.

## FOUR-127 · One transcript formula predicts every price to a bounded number of questions

Define S(K,j)=2^(K+3j)/Σ_{i=0}^j binom(K+3j,i) and U(K,b)=min_{0≤j≤b} S(K,j). For all n≥3 let K₀ be the least nonnegative integer with U(K₀,b)≥n. Then the exact adaptive binary subset price satisfies

    3b+K₀ ≤ V_n(b) ≤ 3b+K₀+O(1),

with a single absolute additive constant independent of n and b. Thus the strongest transcript bound over all smaller error budgets controls the full two-parameter price. The minimum is needed to account for the high-error plateau.

For necessity, pruning gives V_n(j)≤V_n(b)−3(b−j) for each j≤b. Apply the distinct-transcript bound. Conversely there is an absolute c>0 such that N(K,b)≥c U(K,b) uniformly for all large K. Otherwise take a sequence with ratio tending to zero and pass to a subsequence with z=b/(K+3b) converging. If the limit is below p use FOUR-126 and U≤S(K,b). If it equals p and the approach is from below, FOUR-125 gives even asymptotic equality to S(K,b). For z≥p use FOUR-122, since U is at most the transcript bound at floor(pK/v), asymptotic to the universal capacity. These exhaust subsequences. In the last two regimes U and N have ratio tending to one.

For fixed j, increasing K by one multiplies S(K,j) by at least 4/3. Indeed with t=K+3j, the new binomial sum is the old sum plus its partial sum through j−1. That partial sum is at most j/(t−j+1) times the old sum by comparing each term to the next, and this ratio is at most 1/2. The same factor holds for the minimum. Adding a fixed number of questions therefore pays for the constant c and reaches the large-K regime. This proves the price estimate. Moreover along any sequence with K₀→∞ and liminf b/(K₀+3b)≥p, **only K₀ or K₀+1** is needed above 3b by the same factor and the asymptotic ratio.

## FOUR-128 · At vanishing error fraction the full transcript volume is attainable asymptotically

There is also sharp efficiency at the opposite end of the lower regime. For z=b/(K+3b)→0,

    N(K,b) ~ 2^(K+3b) / Σ_{i≤b} binom(K+3b,i).

The strategy separates identities into two classes near the end. Those still able to absorb an error are solved by the permanent controller. Those requiring complete truth from now on can be placed individually in unoccupied transcript leaves.

### A completion observation

At a state with s questions remaining, suppose the identities with at least one error still available admit a depth-s strategy. Pad it to full depth, allowing the empty and full questions. For a row with d errors remaining the number of length-s transcripts where that row is possible is exactly Σ_{i≤d} binom(s,i), by bijection with the positions of substitutions. These transcript sets are disjoint. If their total plus the number of rows with zero remaining errors is at most 2^s, assign each zero-error row a different unused leaf. At every question prescribe its membership according to the bit of its assigned path, arbitrarily off that path. Unrestricted subset questions allow these choices simultaneously. Thus the volume bound is sufficient once the positive-error rows can be solved alone.

### Moving phase

Assume b≥1 and fix an arbitrarily small constant ε>0. Use n=floor((1−ε)S(K,b)), where S is the transcript bound of FOUR-127. Take the low-z controller of FOUR-126 with γ=0.46, stopping at s=L=floor((1/2)log₂(1/z)). Now L→∞, L=O(log K), and z·2^L→0. Use the scaled base h of FOUR-120 with fixed δ>0 sufficiently small compared to ε, large fixed M and then large fixed m. Replace the initial factor a₀=2 by 1+ε/10. Since all remaining times in this phase are at least L, the sum of the inflation increments is o(1). Thus a_t≤1+ε/5 for large K. The initial heat covers n because g_τ(0) tends to one.

The only place FOUR-126 required c small relative to the fixed controller constants was the threshold cutoff j=m. Here the bound at that fixed j tends to zero, since λ is bounded away from one and s≥L. At the leader cutoff all bounds of FOUR-126 hold uniformly for c≤1, using a sufficiently large m. The child heat ratio for z≤1/7 also holds. This proves the moving phase.

### Finishing

At s=L an aligned live threshold j corresponds to (L−1−j)/3 remaining errors. All positive-error rows have j≤L−4. On the nonnegative thresholds through L−4 the heat contribution tends to zero uniformly in absolute count. Indeed the unnormalized bound before division by P_j in FOUR-126 is

    E_t(j) ≤ C₁ (2(1−z))^(j+1) λ^(−(L−j−1)) ≤ C₂ 2^L z,

since λ^(−3)=O(z). The ratio constants are uniform even for bounded b. The scaled base never exceeds its integer unscaled counterpart, so adding less than one before flooring still fits the permanent rule. A negative leader is retained, and any threshold above the last positive-error level for that restricted set is harmless by monotonicity of the permanent bounds along the congruence class. The proof of FOUR-117 can start from these scores at time τ−L and run through τ. At most one negative score remains then. Thus the positive-error rows are solvable in L questions.

When the leader depth k exceeds 0.49(L−1), the moving part is absent at **all** remaining thresholds, so the entire state already fits the permanent rule. Otherwise a possible leader contributes at most

    Pr(Bin(L,1/2)≤(L−1+0.49(L−1))/3)=o(1)

as a fraction of all transcript leaves. For the ordinary case there is no negative leader. To bound the other positive-error rows, use summation by parts. The number of rows with at least d remaining errors for d≥1, excluding a possible leader, is at most

    2+h(i)P_j,      j=L−1−3d≥0.

For j≥0.9L we have i≥(1.8L−0.49L)/3, and more generally for j≥0.3L we have i≥0.11L/3. Consequently h(i)≤δ+o(1) throughout j≥0.3L. The contribution of 2 summed over d is o(1) after weighting by binom(L,d)/2^L for d≤L/3. The P_j terms are bounded by a constant times φ^(L−3d). Exactly

    2^(−L) binom(L,d) φ^(L−3d)=Pr(Bin(L,p)=d)

with the p of FOUR-120. Hence their sum costs O(δ)+o(1) on j≥0.3L. For smaller j the tilted probability tail d≥(0.7L−1)/3 is exponentially small because 0.7/3>p. Negative j contribute no outsiders. This bounds the volume beyond the first leaf per row by O(δ)+o(1), plus the possible leader already bounded.

Finally the total count at j=L−1, including a possible extra one for the leader, is at most

    1+P_{L−1}+(1+ε/5) E_{τ−L}(L−1)
      ≤ o(2^L)+(1+ε/5)(1−ε)2^L.

The last inequality follows directly from the unweighted binomial sums at τ−L and τ, both through b. Choose δ small compared to ε. The completion observation now gives the full strategy. This proves the claim including the case of fixed positive b. For b=0 ordinary balanced search is exact.

## FOUR-129 · A finishing lemma for many small residual classes

Consider binary subset questions with L moves left. There are n_d identities allowing d further substitutions, 1≤d≤L/10. For any fixed C₁ there is a constant c₀>0 such that all sufficiently large L admit a solution whenever

    n_d ≤ C₁ 2^L w^d + L^3,      0<w,   Lw≤c₀.

The issue is that even though most rows tolerate very few further errors, a small number can retain a substantial part of the original budget. The lemma makes no assumption on their earlier histories.

Initialize each score at L−1−3d, so at terminal time all surviving rows must be negative. Use the low-fraction controller of FOUR-126 with its fixed scaled base, γ=0.46 and sufficiently small κ. Replace the moving heat by the sum of fair evolutions from the real initial masses C₁2^L w^d at those scores. For s=L−t, j=s−1−3r, r≥0, this is

    E_t(j)=C₁ 2^s Σ_{1≤d≤floor(L/10)} w^d Σ_{a=0}^{d−r} binom(t,a),

where a negative upper limit gives zero. This array satisfies the identical heat recurrence. At the initial thresholds containing any rows the base alone covers all rounding terms L^4 because j≥0.7L−1. The initial moving multiplier exceeds one as before.

For r≥1, summing first over a bounds E_t(j) by C₁2^s w^r(1+w)^t/(1−w). For r=0 the corresponding factor after 2^s is at most C₁((1+w)^t/(1−w)−1). Hence for c₀ sufficiently small, some absolute d₀>0 and a constant C₂ depending on C₁,

    E_t(j)/P_j ≤ C₂ c₀ (2/φ)^(j+1) exp(−d₀(s−j−1)).

Indeed 2^s w^r=2^(j+1)(8w)^r. This is precisely the estimate used for the low-z cutoff in FOUR-126, with d₀ in place of log λ. Choose κ and m first, then c₀. Before t=0.7L−2 only ordinary steps occur, so the individual child inequality follows from inflation. Later every nonzero term in E_t(j−3) uses a binomial sum through d−r−1 with d−r≤L/10. The individual heat ratio in FOUR-126 is therefore at least (t+1)/(2L/10)>3 for large L, more than required. All remaining comparisons of FOUR-126 use just the heat recurrence, cutoff bounds, and individual inequalities already proved. This supplies the strategy.

## FOUR-130 · An exact arithmetic criterion through square-root error counts

Let T be the total available questions. For some absolute c>0 and all sufficiently large T, **every integer 1≤b≤c√T** has the following exact capacity test. It counts the binary identities recoverable with b substitutions, with all subset questions available. The arithmetic prefix uses the mechanism of DRX-000120 TWO at elapsed 6805 seconds (see ../TWO/poiss.py, function testmenu, with binary reply multiplicity one and T supplied separately). Sufficiency here uses the different binary tail lemma FOUR-129.

Write V(s,d)=Σ_{i=0}^d binom(s,i), zero for negative d. For a candidate n put

    G_t=gcd{binom(T−t,b−i) : 0≤i<t},
    m_{b+1}=0,
    m_t=2m_{t+1} + ((2^(T−t)−nV(T−t,b−t)−2m_{t+1}) mod G_t)
                                             for t=b,…,1.

Then n is feasible exactly when

    2^T−nV(T,b) ≥ 2m₁.

In fact only the integer sphere floor and its immediate predecessor need to be considered, as shown below.

### Why the residues are necessary

At depth t define slack as 2^(T−t) minus the sum over surviving identities of V(T−t,remaining allowance). It must be nonnegative by transcript counting and the two child slacks sum to the parent slack. At t≤b each row has 0 through t disagreements, so replacing its volume by V(T−t,b−t) changes the sum by a multiple of G_t. Thus by backward induction every depth-t slack is at least m_t. This proves necessity.

### Realizing the first b rounds

It suffices to prove sufficiency for the largest passing n, as one can restrict to fewer rows. For W=V(T,b) we have

    2m₁ < Σ_{t=1}^b 2^t G_t ≤ Σ_{t=1}^b 2^t binom(T−t,b−t+1) ≤ (2+o(1))W.

Successive terms in the last sum have ratio at most 2b/(T−b), and the first is ≤2W. Thus at least floor(2^T/W)−3 passes, and the largest passing n is 2^(T−o(T)). The sharper predecessor assertion will use the first split separately.

At a node of depth t−1 let x_i count rows with i disagreements. Choose y_i to match the first reply, the rest matching the second. The first child's volume is a fixed sum plus Σ y_i binom(T−t,b−i). Its slack at y_i=x_i/2 is half the parent slack. We want child slacks in their required residue, summing to the parent and each at least m_t. The two residues are compatible by evaluating any integer split and the slack sum rule. Since the parent is at least 2m_t we may choose the closest such pair to equal halves, each within G_t of half.

After rounding each x_i/2 to an integer the remaining adjustment is a multiple of G_t of absolute size at most (b+1)W. It can be made with coefficients of magnitude O((b+1)W²). Indeed reduce modulo the first weight. The remaining weights generate precisely the desired subgroup, so their coefficients can be reduced individually to nonnegative residues below the first weight. Then use the first weight to correct the exact total. This includes the one-weight case. Since W≤(T+1)^(b+1), the corrections are 2^o(T). At every depth through b each x_i differs from n·2^(−t)binom(t,i) by at most b times twice the maximum adjustment including rounding. This follows from the averaging update plus the two adjacent errors. Every available entry of the ideal array is at least n·2^(−b), exponentially larger than these errors. Consequently the chosen splits always lie in [0,x_i]. This realizes the required slacks.

### Why one row of slack always suffices

For n one below the sphere floor, the initial slack is at least V(T,b). If a parent at step t has slack at least V(T−t+1,b−t+1), split it as equally as possible in the required residue. The two slacks differ by at most G_t since their sum is compatible. The smaller is at least V(T−t,b−t), by Pascal's identity and

    G_t ≤ binom(T−t,b−t+1).

This induction produces nonnegative slacks through b, hence passes the scalar test. Thus the weaker initial estimate of three rows above improves to one. The argument uses only compatible slack residues, prior to their physical implementation.

### The intermediate rounds

Use L=10b+ceil(log₂ T). From depth b until T−L, split every positive-error class as equally as possible and use the rows with no remaining errors to divide the residual volume slack into equal halves up to one. Here are details ensuring this is possible. At depth t, s=T−t, write the ideal class sizes as

    X_i=n·2^(−t) binom(t,i),      0≤i≤b.

The ideal slack is 2^(−t) times the initial slack by averaging. At all depths under consideration the actual slack differs by at most O(bW) from that value, since closest compatible halves in the first b levels cost at most W per step, then at most one. For classes i<b the two adjacent rounding errors after depth b give an additional deviation at most T. Inherited errors from depth b evolve by the fair averaging rule, so their absolute contribution is at most

    2^o(T) · 2^(−(t−b)) Σ_{j=0}^b binom(t−b,j).

Here 2^o(T) can be taken to be the explicit prefix error bound above. This is exponentially small at t≥T/2. The inherited slack discrepancy likewise contracts by 2^(−(t−b)), with at most two additional units. The errors of the positive-error rows are thus at most T+1 in the second half.

For b≤t≤T/2 the ideal zero-error count X_b is at least 2^(T/2−o(T)). The error in this count is bounded by the slack discrepancy plus the sum of the other count errors times V(s,b), hence at most 2^o(T) in this range. For T/2≤t≤T−L we have

    X_b ≥ (1/2)·2^s binom(t,b)/binom(T,b) ≥ (1/2)·2^s exp(−4bs/T).

The first inequality uses W/binom(T,b)=1+o(1) and the near-sphere n. The second follows by multiplying the b factors 1−s/(T−i) and using log(1−x)≥−3x for x≤0.6. The actual zero-error count differs by O(1)+O(bT)V(s,b), which is too crude at the shortest s. Refine the per-class rounding error to **2(b+1)** for i<b. Indeed additive unit errors in the averaging recursion accumulate with weight at most

    Σ_{a≥0} 2^(−a) Σ_{j=0}^i binom(a,j) = 2(i+1),

by the geometric series and differentiation, or the mean time to i+1 successes. Include one more unit for the exponentially small inherited error. Now the final count discrepancy is O(1+b² V(s,b)). Since b≤s/10, the binomial theorem gives V(s,b)≤2^(H₂(0.1)s) with binary entropy H₂(0.1)<0.47. This discrepancy is negligible uniformly as s≥L→∞.

In both ranges the actual zero-error count therefore greatly exceeds (b+1)V(s,b). Rounding the other splits from exact halves changes one child's volume by at most bV(s,b)/2. Each zero-error row assigned to that child changes its volume by one. There are enough such rows to reach the desired integer half-slacks. These estimates apply by induction at each node, without assuming future choices.

### Terminal completion

At t=T−L and for 1≤d≤b the count of rows allowing d further errors is at most

    2^L (2b/T)^d + L³.

In fact the ideal count is at most 2^L binom(T,b−d)/binom(T,b) and the preceding uniform rounding bound fits the additive term. Now L(2b/T)≤20c²+o(1) for b≤c√T. Choose c sufficiently small for FOUR-129. That lemma solves every positive-error row within L moves. The full node has nonnegative slack, so FOUR-128 assigns the zero-error rows to unused leaves. This proves the criterion. No threshold for the phrase sufficiently large is asserted by the asymptotic estimates.

## FOUR-131 · Scalar checks

Run PYTHONPATH=$PROJECT/samcalc3_5 python3 -B residues.py. The missing native operation is the residue recursion. SAMcalc 3.5.0 floor_div computes the sphere floor and local exact integer arithmetic computes the prefix gcds and slack minima. For b=1,…,10 and T=max(30,6b),…,1000 the numbers of floors passing were respectively 486,479,470,471,516,471,510,478,499,449. Every remaining case passed one below. See residues.log. These are arithmetic tests of the criterion, not declarations that every sampled T has reached the asymptotic regime.

## FOUR-132 · Removing the square-root restriction

**The exact binary criterion FOUR-130 holds for a linear range of errors.** For all sufficiently large T and 1≤b≤2^(−45)T the maximum recoverable population is either floor(2^T/V(T,b)) or one less, decided by the same b-step scalar recursion. The explicit fraction is a convenient sufficient value. The proof also yields exact capacity for every sequence b=o(T), however slowly the fraction goes to zero.

The essential new observation is that a rare set of identities with many remaining errors can be assigned protected reply strings. To make space, temporarily enlarge each easier class. Once a strategy for the enlarged game is available, delete the identities whose possible transcripts touch protected strings. In the next stage the effect of the extra identities has already been diluted by nearly balanced splits.

### Reserving strings

Given s remaining questions, suppose some rows have predetermined length-s binary strings and their allowed Hamming balls are disjoint. Let H be the size of their union. A strategy for the other positive-error classes with H extra identities in **each** class suffices. Pad it to depth s. Each leaf is possible for at most one identity, so at most H identities have possible transcripts hitting the protected union. Delete all of those and any further surplus per class. At each node assign the protected identities according to their predetermined bits. Old answers on retained rows are unchanged. Decode protected transcripts separately. This operation uses unrestricted binary subset questions.

Zero-error rows can then be added back whenever the **original** total volume fits, by FOUR-128. The padded identities and any slack they needed impose no cost on this final volume check, because a remaining row of allowance d always occupies exactly V(s,d) leaves.

### Reference profiles and the first checkpoint

Let n be the largest passing population from FOUR-130, and W=V(T,b). It lies between the sphere floor minus one and the floor, by the Pascal argument. Use the same prefix through b. To check that its near-balanced splits still work, W≤2^(0.001T) by the elementary entropy bound at b/T≤2^(−45). The adjustment bound O((b+1)W²) per split and the resulting cumulative error O((b+1)²W²) are less than 2^(0.003T) for large T. Every available ideal class through the prefix has size at least n/2^b, so the implementation remains valid.

At any remaining horizon s≤T−b write

    X(s,d)=n·2^(s−T) binom(T−s,b−d),

with out-of-range binomial entries zero. These reference counts satisfy X(s−1,d)=(X(s,d)+X(s,d+1))/2. Their total volume is nW·2^(s−T)≤2^s by binomial convolution. The following bounds hold throughout 10000≤s≤T−b for large T:

    X(s,d)≤2^(s−44d) for d≥1,     X(s,0)≥2^(0.99s).

For the upper bound divide binom(T,b−d) by binom(T,b) and use b/(T−b+1)≤2^(−44). For s≥T/2 the lower bound follows from X(s,0)≥2^s/(2W). Otherwise use the product bound of FOUR-130, X(s,0)≥2^(s−1)exp(−4bs/T).

At a checkpoint of size s require nonnegative volume slack, positive allowances at most 0.048s, and counts n_d≤X(s,d)+2^(0.01s) for d≥1. The first checkpoint s=T−b satisfies these conditions by the prefix estimates. Zero-error counts need no separate bound.

### One reduction from s to u=ceil(s/2)

For s>20000 call rows with d>0.024s high. There are at most s(1+2^(0.01s))≤2^(0.013s) of them by the upper reference estimate. Assign centers greedily at distance greater than twice the largest allowance, since each previously placed center excludes at most V(s,floor(0.096s))≤2^(0.46s) choices. Their disjoint balls occupy at most

    2^(0.013s) V(s,floor(0.048s)) ≤ 2^(0.293s)

leaves, by the binary entropy bound H₂(0.048)<0.28. Remove the high rows and all zero-error rows. Enlarge every remaining positive allowance class through floor(0.024s) by ceil(2^(0.30s)) rows, more than sufficient for the reservation.

Now repeatedly discard zero-error rows after checking the current total volume and split each positive class as equally as possible. At an intermediate horizon v from s down to u, all positive counts and the newly created zero count (zero initially) are bounded above by X(v,d)+2^(0.31s). Indeed each child count is at most the average of the two adjacent counts plus one, and deleting zero rows only helps. All allowances are at most 0.024s≤0.048v. To see that the **whole** volume fits, use only the positive reference classes and treat any zero count carefully. At each split the new zero rows arise solely from allowance one, so the zero count is bounded by X(v+1,1)/2 plus the error. The reference zero count is larger by X(v+1,0)/2. Thus there is reference slack at least 2^(0.99v−1) at every step, including the initial deletion. The total excess volume is at most

    (v+1)2^(0.31s) V(v,floor(0.024s))
       ≤ (v+1)2^(0.90v) < 2^(0.99v−1).

This justifies every deletion via the completion observation, working backward once both child strategies are known.

At u the positive-class error admits a much smaller estimate. The initial positive deviations are supported on indices 1,…,floor(0.024s) after taking positive parts. Under s−u consecutive averaging steps any inherited excess at a positive index is at most

    2^(0.31s) 2^(−(s−u)) V(s−u,floor(0.024s)).

This is less than one, since 0.024s/(s−u)≤0.049 and H₂(0.049)<0.29. The accumulated unit rounding errors add at most s. Hence the checkpoint condition n_d≤X(u,d)+2^(0.01u) holds again. The maximum allowance and volume requirements have already been proved. This completes the induction step.

### Last checkpoint

At 10000≤s≤20000 solve the positive rows by greedy Hamming packing, in descending order of allowance. Each previous center of allowance d excludes at most V(s,2d) possible centers for the next row. The sum divided by 2^s is bounded by

    Σ_{d≥1} 2^(−44d)(s+1)^(2d) + s·2^((0.01+0.46−1)s) < 1.

Here (s+1)^2<2^30 and the exponential term uses the maximum allowance bound. Add back zero-error rows using the original volume. This closes the recursion. FOUR-129 is still an alternative terminal lemma for the square-root regime. The new argument avoids the smallness requirement on b²/T entirely.

## FOUR-133 · The exact range expands to one error per 4097 questions

For all sufficiently large T and **1≤b≤T/4097**, the binary capacity is exactly the sphere floor or its immediate predecessor as decided by FOUR-130. This improves the sufficient fraction of FOUR-132 by a factor exceeding eight billion. Instead of reserving one extra identity per protected leaf, translate the protected set uniformly by a binary vector. A low-error row is lost only if one of its possible transcripts intersects the translated set. The required extra population can now depend on the row's error allowance.

### Initial conditions

Reuse the prefix and reference counts X(s,d) of FOUR-130,132, where s is the remaining horizon. Since H₂(1/4097)<0.004, W=V(T,b)≤2^(0.004T). Thus the largest passing population n lies within one of the sphere floor and the rounding errors O((b+1)²W²) are negligible compared with n/2^b. For s≥72 and s≤T−b,

    X(s,d) ≤ 2^(s−12d) for d≥1,      X(s,0) ≥ 2^(0.99s−1).

The first bound uses b/(T−b)≤2^−12. For s≥T/2 the second uses n≥2^T/(2W). For smaller s use n binom(T,b)≥2^(T−1), since W/binom(T,b)≤4096/4095 and n≥2^T/W−2. Apply the product bound of FOUR-130.

We prove sufficiency at every s≥72 of the following conditions. Total volume fits, all positive allowances satisfy d≤s/12, and each positive class has size at most

    X(s,d)+E(s,d),       E(s,d)=2^(0.91s−10d).

This holds at s=T−b by the prefix estimates. In particular E(s,d)≥2^((0.91−10/12)s).

### Inductive split

Remove the zero-error rows for later completion. At a multiple of 12 above 72, set aside all rows with d=s/12. Otherwise set none aside. Enlarge each positive class d≤floor((s−1)/12) by floor(0.03E(s,d)) rows if a class was set aside. Split the enlarged classes as evenly as possible. For each answer, the count at d≥1 is at most

    X(s−1,d)+0.515(E(s,d)+E(s,d+1))+1 ≤ X(s−1,d)+E(s−1,d).

Indeed (1−0.515·2^0.91·(1+2^−10))·2^5.52>1, and the minimum E at all horizons ≥72 exceeds or equals 2^5.52. The child zero count is at most X(s,1)/2+E(s−1,0) by the same estimate. Thus relative to the reference it frees at least X(s,0)/2 before allowing deviations. All errors together at the child cost at most

    Σ_{d≥0} E(s−1,d)V(s−1,d)
      = 2^(0.91(s−1))(1+2^−10)^(s−1)/(1−2^−10)
      < 2^(0.99s−2) ≤ X(s,0)/2.

This follows by exchanging the binomial and geometric sums. The reference volume fits. Both child states meet the induction hypothesis, giving a strategy for the enlarged population.

### Inserting the set-aside rows

When a class is set aside put D=s/12 and H=H₂(1/12)<0.414. Its population is at most 2·2^((0.91−10/12)s). Greedy placement gives disjoint radius-D balls since this count times V(s,2D) is less than 2^s by H₂(1/6)<0.651. Their union has size at most

    U=2·2^((0.91−10/12+H)s).

Translate all centers by the same uniform bit vector. A given leaf of the enlarged strategy is hit with probability at most U/2^s. Mark a row if any possible transcript hits. If Z_d denotes the marked count at d<D, linearity and the union bound give

    E_random[Σ_{1≤d<D} Z_d/E(s,d)]
       ≤ (U/2^s) Σ_{1≤d<D} V(s,d)(2^(0.09s−2d)+1.03)
       ≤ 2[(4/3)·2^((H−10/12+log₂(5/4))s)
              + 1.03·1.2·2^((0.91−10/12+2H−1)s)] < 0.03.

For the first sum, Σ_{1≤d<D} V(s,d)4^(−d) is bounded by (4/3)(5/4)^s by geometric summation. For the second, successive backward ratios of V(s,d) are at most 1/11, giving the 1.2 bound. The right side is below 0.03 at s=84 and decreases thereafter. Hence some translation has Z_d<0.03E(s,d) for every positive lower class. Integer counts allow deletion of all marked rows. Remove surplus copies and insert the protected rows as in FOUR-132. Finally return the original zero-error rows by FOUR-128.

### Base case

At s=72 greedy packing in descending allowance order suffices because

    Σ_{d=1}^6 (2^(−12d)+2^(−0.09·72−10d)) V(72,2d) < 0.752.

All zero-error rows fit by completion. This proves the induction. The random translation is only an existence proof, and choosing a successful translation by enumeration gives a deterministic strategy.

## FOUR-134 · An exact finite theorem from 1025 questions onward

For **every positive integer b and T≥1025b**, with unrestricted binary subset questions, exact identification and at most b substitutions, the maximum number of identities equals

    A − [2^T − A W < 2m₁(A)],    W=V(T,b),   A=floor(2^T/W),

where brackets denote an indicator and m is the scalar recursion of FOUR-130. There is no unspecified starting threshold. The key change from FOUR-133 is to budget for rounding separately. A linear allowance absorbs the two nearest-integer errors and leaves at most three rows to protect at any one step.

### Prefix and ideal reference

Apply the necessary condition and the one-row slack argument of FOUR-130. The latter uses only Pascal's identity and compatible residues. For the largest passing n, A−1≤n≤A. Since H₂(1/1025)<0.012, W≤2^(0.012T). As W/binom(T,b)≤1024/1023 by geometric summation, n binom(T,b)≥0.99·2^T. In the modular construction of FOUR-130 each adjustment including rounding is at most 2(b+1)W², by summing at most b products bounded by W² and the initial (b+1)W adjustment, with rounding by at most half. Through depth b the maximum count error is thus at most

    4(b+1)²W² ≤ 2^(0.05T).

Indeed 4(T+1)²≤2^(0.026T) at T=1025 and the right side grows faster. Each occupied ideal class in this prefix has size at least n·2^−b≥2^(0.98T), so every adjusted split is available.

For 30≤s≤T−b write X(s,d)=n·2^(s−T)binom(T−s,b−d), with out-of-range binomial coefficients zero. This is the reference population at remaining horizon s and allowance d. Its volume is nW·2^(s−T) by convolution. The following estimates hold.

    X(s,d) ≤ 2^(s−10d) for d≥1,
    X(s,0) ≥ 2^(0.976s−1) for s≥T/2,
    X(s,0) ≥ 0.99·2^(0.994s) for s≤T/2.

The first uses successive ratios in the original binomial row at most b/(T−b)≤2^−10. The second uses n≥2^(T−1)/W and binom(T−s,b)≥1. For the last, multiply the b factors 1−s/(T−i) as in FOUR-130, obtaining a product ≥exp(−4bs/T)≥2^(−0.006s).

### Inductive claim

Require total volume at most 2^s, no allowance above D=floor(s/10), and positive class counts x_d≤X(s,d)+E(s,d), where

    f_s=(125/128)^s,    F(s,d)=2^(s−10d) f_s,
    E(s,d)=F(s,d)+(s−10d+10)/4.

At s=T−b these conditions hold since b≤s/1024 and F(s,b)≥2^(0.95s). We show they suffice at every s down through 30.

For s>30 temporarily remove the zero-error rows. If s is a multiple of ten, set aside the rows at D=s/10 and pad each class 1≤d<D by floor(F(s,d)/50) extra identities. Otherwise no reservation or padding is needed. Split each remaining positive class evenly up to rounding. Put v=s−1. Each child's count at 1≤d≤floor(v/10) is bounded by half the sum of the adjacent padded counts plus one. Reference counts average exactly. For the deviations use

    0.51(F(s,d)+F(s,d+1)) ≤ F(v,d)
    (51/50)(125/128)(1+2^−10)<1.

For l=s−10d≥1 the remaining linear margin equals exactly

    (l−1+10)/4 − ((l+10)/4 + l/4)/2 = 1.

This also covers absent adjacent classes because the unused terms are nonnegative. The new zero class similarly has count ≤X(s,1)/2+E(v,0), freeing X(s,0)/2 relative to the reference before deviations. All deviations together divided by 2^v cost at most

    Σ_{d=0}^{floor(v/10)} E(v,d)V(v,d)/2^v
    ≤ 1.002·2^(−0.032v) + (v+1)(v+10)2^(−0.53v)/4.

The geometric part uses f_v(1+2^−10)^v/(1−2^−10), the linear part H₂(0.1)<0.47. For s≤T/2 this bound is below 0.99·2^(−0.006(v+1)) from v=30 onward. For s≥T/2 it is below 0.5·2^(−0.024(v+1)) from v=511 onward. In both comparisons check the first value and observe each ratio decreases. Thus the freed volume pays for all deviations. The two child strategies exist by induction.

### Restoring the reserved class

At a multiple of ten s≥40 the number set aside is at most floor(1+f_s+2.5)≤3. Choose disjoint radius-D balls by greedy placement, possible since 3V(s,2D)<2^s by H₂(0.2)<0.73. Translate their union by a common uniform binary vector. Mark each padded population row whose transcripts intersect that translate. The expected sum of marked counts divided class by class by F(s,d) is at most

    (3V(s,D)/2^s) Σ_{d=1}^{D−1} V(s,d)((2^(s−10d)+E(s,d))/F(s,d)+1/50).

This quantity is below 1/50. For s=40,50,…,210 use FOUR-135. For larger multiples, l≥10 implies (l+10)2^−l/4≤5/1024. Thus the parenthesis is ≤2.1/f_s. Backward ratios of V are at most 1/9, giving Σ_{d<D} V(s,d)≤V(s,D)/8. Since H₂(0.1)<0.469 the resulting upper bound is

    (3·2.1/8)(128/125)^s 2^(−0.062s) < 1/50   for s≥210.

Some translation therefore marks at most floor(F(s,d)/50) in each class. Delete these identities and any surplus, relabel within each class, and insert the set-aside rows with prescribed answer words equal to the translated centers. Every remaining identity can keep its strategy since subset membership is independently assignable. Return the original zero-error rows by FOUR-128.

At s=30 place the positive classes greedily in descending allowance. Each earlier radius d forbids at most V(30,2d) centers for a later row. The sum of these bounds is below 0.73·2^30 by FOUR-135. Use FOUR-128 again to finish. This closes the induction.

## FOUR-135 · Exact checks for the finite cutoffs

Run python3 -B sharpen.py > sharpen.log. This independent rational check uses the envelope 2^(s−10d) in place of the ideal counts. The normalized base sum is 0.7268883194 rounded. The largest translation bound among the 18 tested multiples is 0.0116401328 rounded upward at 40. Assertions use 73/100 and 12/1000 respectively. The code also checks the split factor and the strict entropy inequality via 10^1000 < 2^469·9^900.

## FOUR-136 · How many population bits does the prefix use?

The same b rounds of arithmetic can remember every low bit of the population, or just parity. The information here concerns the entire sequence of split imbalances as the population varies at fixed T,b. A single pass/fail answer is only one bit.

Take T≥2b+1, b≥1. Keep W,G_t from FOUR-130. Define

    H_t=W−2^t V(T−t,b−t),      u_t=2^(t−1)G_t,
    L₀=0,    e_t=((nH_t+L_{t−1})/u_t) mod 2,    L_t=L_{t−1}+e_t u_t.

These divisions are exact before taking parity. The prefix passes exactly when 2^T−nW≥L_b. Thus FOUR-134 can use this forward test in place of the backward recursion for T≥1025b.

Indeed, split the slack as equally as possible subject to the child residues. The smaller child loses e_t G_t/2 from the mean. Follow that child. At depth t the resulting slack is (2^T−nW−L_t)/2^t. Requiring the correct residue gives nH_t+L_t divisible by 2^t G_t. Pascal gives

    H_t=Σ_{j=1}^t 2^(j−1)binom(T−j,b−j+1),    G_{j+1} divides G_j.

Consequently the preceding congruence at t−1 guarantees the division by u_t. This calculation allows negative slacks during testing. Taking the smaller child is decisive because the set of admissible parent slacks within a residue class is upward closed, with threshold m_t of FOUR-130. Equivalently both children reach their common threshold exactly when the smaller does. The final slack therefore decides the test. In particular L_b≤W−2^b by the displayed sum.

Two populations n,n' have the same digit string through depth j exactly when

    n≡n' mod 2^p_j,    p_j=max_{1≤t≤j} (t−v₂(H_t/G_t)).

Subtract the congruences with identical L_t for necessity and induct on t for sufficiency. Here v₂ is the exponent of two dividing a positive integer. Thus the complete string has exactly 2^p_b values on a full population period, and p_b bits of entropy on uniform n modulo 2^b. One new digit increases p by at most one, so every step either reveals the next population bit given the preceding digits or is determined by them. This statement concerns the ordered string. The weighted sum L_b is a distinct observable.

## FOUR-137 · Exactly when every bit survives

Since H_b≡G₁ modulo 2G_b, full information p_b=b is equivalent to G₁/G_b odd. Equivalently, in binary,

* every set bit of b occurs in T−1, or
* b is a power of two and T−b is divisible by 2b.

Indeed G_b is the gcd of binom(T−b,j) for j=1,…,b, with valuation max(0,v₂(T−b)−floor(log₂ b)). This follows from binom(N,j)=(N/j)binom(N−1,j−1), taking j the largest power of two dividing N that is ≤b (that is, 2^min(v₂(N),floor(log₂ b))). Binomial parity follows by expanding (1+x)^N over the two-element field as a product of 1+x^(2^k) at the set bits k. For odd G_b this gives the first alternative. For even G_b, binom(T−1,b−1) is odd and G₁=(T−b)binom(T−1,b−1)/b, giving the second. Hence the natural density of full information in T for fixed b is 2^(−popcount(b)) plus 1/(2b) if b is a power of two. The two alternatives are disjoint.

## FOUR-138 · A universal one-bit family

For every b≥1 put r=floor(log₂ b) and k=b+2r+4. All T≥2b+1 with T≡2b+1 modulo 2^k have p_b=1. The shortest proof uses the balanced reference length T₀=2b+1. At that length W=2^(2b) and

    H_t/2^(t−1) = 2^(T₀−t)−2V(T₀−t,b−t)
                  = Σ_{i=0}^{t−1} binom(T₀−t,b−i).

These are precisely the central t terms, so G_t divides the quotient. For transfer, every binomial of lower index ≤b changes by a multiple of 2^(k−r) under this shift by Vandermonde expansion and binom(M,i)=(M/i)binom(M−1,i−1) for the positive shift M. The reference v₂(G_t)≤v₂(G₁)≤r+1 because the valuation of binom(2b,b) is the number of ones in b, by counting factors of two in factorials. Thus all gcd valuations persist and H_t stays divisible by 2^(t−1+v₂(G_t)). This gives p_b≤1 and e₁ is always parity. The reference length is used only for arithmetic. Arbitrarily large representatives meet FOUR-134.

## FOUR-139 · A second route for odd allowances

For odd b, T≡−1 modulo 2^k with the same k also gives p_b=1. Evaluate binomial polynomials first at −1, where W=0. The absolute values defining G_t are binom(b+t−i,t) for 0≤i<t. Successive forward differences starting at b+1 give the same gcd as binom(b+1,j) for j=1,…,t. Its valuation is max(0,v₂(b+1)−floor(log₂ t)). Meanwhile

    V(−1−t,b−t)=Σ_{j=t}^b (−1)^(j−t) binom(j,t)
                = (−1)^(t+1) Σ_{a=0}^{(b−1)/2} binom(2a,t−1).

The last identity pairs even and odd j starting from zero. Expand the integer-valued polynomial in a in the basis binom(a,i) using its integer forward differences, 0≤i<t. Summing yields integer multiples of binom((b+1)/2,i+1), each divisible by 2^max(0,v₂(b+1)−1−floor(log₂ t)). Thus twice the displayed V has at least the gcd's valuation. The same shift argument as FOUR-138 applies, since the binomial series at a negative integer also obeys Vandermonde by formal multiplication. This gives the claimed one-bit collapse.

## FOUR-140 · Finite prefix checks

Run PYTHONPATH=$PROJECT/samcalc3_5 python3 -B digitcheck.py > digitcheck.log. The missing native operation is the prefix imbalance recursion. The check reuses residues.py and its SAMcalc 3.5.0 sphere floors. For b=1,…,12 and 64 successive lengths starting at 1025b, the forward and backward decisions agreed at A,A−1,0,1,2,3. Both full-information criteria agreed. Even the weighted sums had 2^p_b distinct values over the full population period in this sample. At b=12 the 64 lengths exhibit every information count from 1 to 12. Odd collapse was checked at T=2^k−1 through b=35. See digits.py, digitcheck.py and digitcheck.log. Whether the weighted sum always retains every bit of the string is separate from the period theorem.

## FOUR-141 · Closed gcd ratios and a linear arithmetic pass

Put B_j=binom(T−j,b−j+1) and append G_{b+1}=1. For 1≤t≤b,

    G_t=gcd(B₁,…,B_t),
    G_t/G_{t+1}=(T−t)/gcd(T−t,lcm(b−t+1,…,b)).

For the first identity, apply Pascal to express each B_j at horizon T−t. The resulting triangular change of basis has diagonal ones. For the second, write N=T−t, k=b−t. Divide each earlier B_{t+1−r}, 1≤r≤t, by B_{t+1}=binom(N−1,k). The ratio equals

    N·binom(N+r−1,r−1)/(r·binom(k+r,r)).

At any prime p, write h=v_p(N) and m=max v_p(i) over k<i≤b. The denominator has valuation ≤m by counting multiples of each prime power in (k,k+r] and subtracting their count in [1,r−1]. Each difference is zero or one. For m' = min(h,m), take r the distance from k to the next strict multiple of p^m'. This is ≤t and ≤p^m'. The denominator then has valuation at least m' because at each power up through p^m' the interval ends on a multiple. The numerator binomial is a unit since N+i and i have equal valuation for 1≤i<r. Taking the positive part of the minimum valuation of the ratios therefore gives max(0,h−m), as required.

This yields all G_t by updating one lcm and one exact quotient per round, starting with G₁=B₁. Alternatively update B by its adjacent ratio and use a running gcd. Thus the entire forward test takes O(b) integer arithmetic operations including construction of the sphere volume. Bit costs depend on T. The first formula alone suffices for the running implementation merges.py function fast, where an unused initial volume calculation can be omitted.

## FOUR-142 · How much does the weighted sum forget?

For two distinct strings with equal L_b let a=v₂(n−n'), q_t=t−v₂(H_t/G_t), and let j be the **last** index with q_j>a. Such j exists by FOUR-136, and j<b by the terminal congruence. Then

    d=v₂(G_j/G_{j+1})=q_j>a,
    b−j≥a+1,    2^d·2^floor(log₂ j) ≤ T−j.

Here is a derivation. Write g_t=v₂(G_t). The nonzero difference of the two L_j values has absolute value at least

    2^(j−q_j+a) G_j

by congruence modulo 2^j G_j and divisibility by G_j. For 1≤r≤min(2^d,b−j), g_{j+r}=g_{j+1} when d>0. Indeed N=T−j is divisible by 2^d and the ratio of B_{j+1+i} to B_{j+1} for i=r−1 equals binom(b−j,i)/binom(N−1,i) with odd denominator. The gcd cannot lose more factors of two there.

If d<q_j, then H_j has valuation j−q_j+g_j strictly less than j+g_{j+1}. Hence q_{j+1}=q_j−d+1, ruling out d=0. Throughout the plateau q_{j+r}=q_j−d+r. Thus b−j≤a+d−q_j<d, since any next index within the plateau would exceed a and 2^d>d. But all remaining weights sum to at most

    2^j (2^(b−j)−1) G_{j+1}.

This is strictly smaller than the required difference since G_{j+1}≤2^(−d)G_j.

If d>q_j, the term 2^j B_{j+1} has strictly lower valuation than H_j since the gcd loses factors of two at this step. Thus q_{j+r}=r on the plateau and b−j≤a. Again the remaining sum is too small. Therefore d=q_j. Now the same magnitude comparison forces b−j≥a+1. Finally FOUR-141 gives the last inequality because j consecutive integers include a multiple of 2^floor(log₂ j).

Consequently adjoining n mod 2^floor(log₂ T) to L_b always recovers the full string. There are at most 2^floor(log₂ T) possible strings per sum, even when b grows linearly. For fixed b the sum is injective on strings once T−b>4 lcm(1,…,b), since every weight then exceeds the sum of all later weights by FOUR-141. The least positive period of L_b as a function of n is always 2^p_b because L_b=0 requires all digits zero.

## FOUR-143 · A merger followed by separation

At (T,b)=(151,15), n=1,3 give different L₇ and L₈, identical L₉=194882451568236698624 and identical L₁₀, then different L₁₁. The difference at seven has magnitude 6360749563136, precisely the ninth weight. Thus the sum alone at an intermediate depth can forget a bit needed for later updates. This arithmetic example uses T≥2b+1. It makes no capacity claim outside FOUR-134.

## FOUR-144 · Terminal merger search

The remaining question is whether two distinct complete strings can have equal terminal sum. Run python3 -B merges.py > merges.log, python3 -B tailsearch.py > tailsearch.log and python3 -B ratios.py > ratios.log. These are independent integer checks for the prefix operation missing from the native menu. The first search found no collision among cases it tested with p_b≤13, b=2..44 and T=2b+1..2b+1999, or b=2..59 and T=1025b+1..1025b+1999. Empty output means no witness. Cases with p_b=q_b need no search by the final congruence.

The second search uses the necessary magnitude bound in FOUR-142 for the last differing congruence. At b=2..219 and T=1025b+1..1025b+1024 only three (b,T,a) pass this filter, namely (9,10248,0), (11,11530,0) and (15,16397,0). Explicit enumeration gives zero duplicate sums for each. Thus this entire rectangle has no terminal merger. In the parallel range T=2b+1..2b+1024, 253 triples pass the magnitude filter and no collision was returned among cases with p_b≤17. The parameter p used for this search is the final maximum because the chosen j is the last q_j>a. The ratio check covers 16160 pairs with b=1..80 and lengths specified in ratios.py. The numerical search leaves the general question open.

## FOUR-145 · Sphere volumes that preserve binary precision

Let h=2^r≤b<2h and c=b−h. Write T−1=2hX+s with 0≤s<2h. On **every residue class where all the set bits of c occur in s**, two different lengths T,T' in this class satisfy

    v₂(W(T,b)−W(T',b))=v₂(T−T')−r.

The independent variable here is question count. The resulting volume determines its position in the class to precisely the corresponding binary precision.

To see this, take M=T'−T>0. Vandermonde gives a sum of binom(M,i)V(T,b−i), i=1,…,b, for the volume difference. All terms have valuation at least v₂(M)−v₂(i). The unique maximizer of v₂(i) is h. At h the bound is attained since binom(M−1,h−1) is odd and V(T,c)≡binom(T−1,c) modulo two by Pascal. Thus the minimum valuation is unique. The proof works even if the smaller length is below b with zero extension of binomials.

For T≥2b+1 in these classes the information count of FOUR-136 is

    p_b = b                              if s≥h,
    p_b = max(s+1,b−v₂(W(T,b)))          if s<h.

The first follows from FOUR-137. For the second, B₁=binom(2hX+s,h+c) has valuation v₂(2hX)−r. Indeed in the factorial valuation sum the contributions through 2^r vanish by bit containment and the higher powers contribute once each through 2^v₂(2hX). For 1≤t≤s+1, B_t=binom(2hX+s−t+1,b−t+1) has valuation at least as large because at all these higher powers its bottom index exceeds the top residue. Thus g_t=v₂(G_t)=g₁ through s+1 and all those digits convey new bits. When s+1<b, B_{s+2}=binom(2hX−1,b−s−1) is odd. All later gcds are odd. At these t the value q_t=t−v₂(H_t/G_t) is t−v₂(W) for v₂(W)<t and nonpositive otherwise, yielding the formula.

For s<h on the specified classes, W is even. As X runs over a complete residue system modulo 2^m, W/2 does likewise by the valuation identity. Thus there are infinitely many lengths giving **each** information count from c+1 to b, by choosing s=c and varying X. This statement extends into the exact capacity range T≥1025b.

## FOUR-146 · Exact distribution for every power-of-two allowance

For b=h a power of two, the preceding classes exhaust all lengths. The natural density over T of lengths with p_b≤k is exactly

    k/(b·2^(b−k)),     k=1,…,b.

For k<b exactly k of the 2b classes are eligible, s=0,…,k−1. Within each the fraction with W divisible by 2^(b−k) is 2^(1−b+k). For k=b the claim is automatic. Thus the mass at k is (k+1)2^(k−1)/(b·2^b) for k≥2, with mass 2/(b·2^b) at k=1. Equivalently the same expression (k+1)2^(k−1)/(b·2^b) holds even at k=1. The mean number of bits lost relative to b is

    Σ_{i=1}^{b−1}(b−i)/(b·2^i) = 1−2/b+2^(1−b)/b.

So every bit count occurs and the mean loss tends to exactly one bit. This is an average over question lengths of the ordered digit information for uniform population residues, without any assumption on how the sphere floors themselves are distributed.

For b≥2 the least period of p_b in T is b·2^(b−1). The formula uses W only up through divisibility by 2^(b−1), so the precision identity gives that period. The count p_b=1 occurs at exactly one residue per period, namely T≡2b+1 by FOUR-138. This forces minimality. For b=1 the count is constant.

## FOUR-147 · Spectrum checks

Run python3 -B spectrum.py > spectrum.log. The formula was compared to the running gcd implementation in merges.py for eligible lengths among T=1025b,…,1025b+511 at b=1,…,64. Independently tally the formula over b·2^b lengths from 1025b for b=1,2,4,8,16. At b=16 the counts in increasing bit order are

    2,6,16,40,96,224,512,1152,2560,5632,12288,26624,57344,122880,262144,557056.

The cumulative count through k is k·2^k in each complete double period.

## FOUR-148 · Polynomial compression of the entire information history

For **every b**, the complete sequence (p₁,…,p_b) of FOUR-136 as T varies takes only O(b³) different values. One can compute its exact probability distribution under natural density in T in polynomial bit time. This includes all simultaneous marginal and conditional questions about how many population bits have been revealed by particular steps. There are a priori 2^(b−1) paths with increments zero or one after the first step.

### Cancel before analyzing

Let L=b+v₂(b!) and C_t=b!/(b−t+1)!. Divide the diagonal vector (B₁,…,B_t) by B_t and multiply by C_t. The result has entries

    P_{t,j}(T)=C_j ∏_{i=j}^{t−1}(T−i),     P_{t,t}=C_t.

Its minimum valuation R_t satisfies R₁=0 and R_{t+1}=min(R_t+v₂(T−t),v₂(C_{t+1})). The same normalization of H_t gives the monic polynomial

    Q₁=1,    Q_{t+1}=(T−t)Q_t+2^t C_{t+1}.

Hence q_t=t+R_t−v₂(Q_t) and p_t=max_{i≤t}q_i. Valuations of T−j may be capped at v₂(b!), those of Q_t at t+v₂(C_t), since larger values cannot improve the running maximum. A common precision L therefore suffices. The history has period dividing 2^L.

### Why a polynomial number of classes suffices

For a polynomial P of degree D with integer coefficients, consider its capped valuation on a binary residue class x=a+2^k y. Remove the common power of two from the coefficients after substitution. If already at the cap, stop. Otherwise reduce the remaining primitive polynomial modulo two and let d denote its degree there. Degree zero means the value is always odd after removal, so the class is settled.

For d>0 split at y=0,1 modulo two. At a bit e let m be the multiplicity of the root e in the reduced polynomial, zero for a nonroot. In the translated polynomial at e the coefficient at degree m is odd. Substituting e+2z thus contributes at most m further common factors of two, and after removal every coefficient above degree m is even. The child's reduced degree is at most m. The sum of both multiplicities is at most d. Thus at any depth at most D nodes need subdivision, and depth L suffices by integer congruence. For all the polynomials together the union of internal nodes has size at most

    L · ((b−1)+b(b−1)/2).

This yields one more leaf than internal nodes. All arithmetic can be done on coefficients modulo 2^L, with O(b)-bit representatives, by polynomial translation and shifts. Evaluate one representative T≥2b+1 per leaf. Each leaf at depth k has density 2^−k, unchanged if the domain is restricted to T≥1025b. Thus the algorithm yields exact profile probabilities and a polynomial-size decision tree reading low bits of T. Sibling leaves with equal desired outputs can be merged. For a scalar output, the deepest remaining split gives the least period as a power of two, since any period of a function already periodic modulo 2^L yields a period equal to its gcd with 2^L.

## FOUR-149 · A universal average information bound

For all b, let h be the greatest power of two at most b. In natural density over T,

    mean(b−p_b) ≤ popcount(b) − 1/h.

This follows from a second use of the same degree budget. For any monic integer polynomial P of degree D, the mean valuation capped at any finite precision is at most D. The root has no common factor of two. At depth i≥1 the sum over children of additional common exponents is at most D by the multiplicity calculation. Their probabilities are 2^−i. Summing gives at most D. In particular the increasing limit of these means is also ≤D.

Now b!(W−2^b) is a monic polynomial of degree b in T. Since b−p_b≤v₂(W−2^b)−v₂(G_b), the mean is at most b−v₂(b!)−mean(v₂(G_b)). Counting powers of two in factorials gives b−v₂(b!)=popcount(b). By FOUR-137 the subtracted mean is

    Σ_{k≥1} Pr(2^k h divides T−b)=1/h.

For precision in this averaging argument, take T uniform in compatible binary residues of increasing depth, equivalently use an infinite sequence of fair bits. Polynomial valuations are limits of the capped values, finite almost surely by the bound. The integer inequalities transfer by taking sufficiently large representatives of a residue once each finite valuation has stabilized. The left side already stabilizes at the finite period of FOUR-148. Thus at most logarithmically many bits are lost on average, even for large allowances.

## FOUR-150 · The finite distribution calculation

The native menu lacks a simultaneous capped polynomial valuation partition. Run python3 -B atlas.py 32 > atlas.log or python3 -B atlas.py 70 > atlas70.log. This independent integer implementation builds the union of split nodes, then evaluates the running gcd of merges.py at each leaf. It checks the full profiles against direct enumeration over 2^L lengths for b≤8 and the cumulative formula of FOUR-146 for each power of two reached. All assertions passed. Selected rows follow, with means rounded to five decimals.

| b | L | leaves | distinct histories | log₂ least period of p_b | mean lost |
|---:|---:|---:|---:|---:|---:|
| 8 | 15 | 72 | 29 | 10 | 0.75098 |
| 16 | 31 | 326 | 121 | 19 | 0.87500 |
| 31 | 57 | 1213 | 402 | 29 | 4.87500 |
| 32 | 63 | 1445 | 497 | 36 | 0.93750 |
| 64 | 127 | 6189 | 2017 | 69 | 0.96875 |
| 70 | 137 | 7308 | 2396 | 69 | 2.96875 |

All b through 70 realize every count 1,…,b. FOUR-151–154 extend this calculation to all odd budgets and isolate the remaining even cases. The mean is often very close to popcount(b)−2/h, but b=27 gives 3.85934 versus 3.875, and b=46 gives 3.92187 versus 3.9375. The power-of-two correction in FOUR-146 also shows the simpler expression is not an identity.

## FOUR-151 · Which amounts of information can be realized?

Every count from 1 to b occurs at arbitrarily large question lengths for **every odd b**, for **every b≤1,048,575**, and for **all but O(log B) budgets among b≤B**. These are counts of bits in the ordered prefix response to the population, in the sense of FOUR-136. This substantially narrows the open question in FOUR-150.

Here is the construction. Put r=floor(log₂ b), h=2^r and c=b−h. FOUR-145 supplies counts c+1 through b. To obtain the rest, start at x₀=2b+1 or, for odd b, x₀=−1. Write W(x)=Σ_{i=0}^b binom(x,i) as a polynomial and put

    d=v₂(W'(x₀)),   g_t=v₂(G_t(x₀)),   A=max_{t≤b}(t+g_t).

The valuation on nonzero rationals subtracts denominator valuation from numerator valuation. The following sufficient condition applies to either reference point.

    h > 2r + 2 max(1,d).

For any desired 1≤p≤c take T=x₀+M, where M is any sufficiently large positive integer of valuation k=A−d−p. Then k≥h−d, giving k≥2r+2 and k>2r+d. All g_t≤r+1 by FOUR-138,139. They persist because the binomial changes are divisible by 2^(k−r). The same holds for V(T−t,b−t). Since at the reference point H_t is divisible by 2^(t+g_t−1),

    H_t(T) ≡ W(T)−W(x₀)   modulo 2^(t+g_t−1).

Moreover v₂(W(T)−W(x₀))=k+d. Indeed in Vandermonde expansion replace binom(M,i) by its linear term (−1)^(i−1)M/i. The omitted part has valuation ≥2k−2r, by expanding the product of factors 1−M/j for 1≤j<i. The sum of linear terms is M W'(x₀), of strictly lower valuation. It follows that p_b=max(1,A−k−d)=p. This also works at equality p=1 since e₁ always conveys parity.

### The odd case

At x₀=−1 and odd b, the derivative from the linear terms is the sum of reciprocals of the first m=(b+1)/2 positive odd integers. Its valuation is exactly 2v₂(m). For odd m the assertion follows by parity. For even m write s=v₂(m) and pair a with 2m−a for odd a<m. Each pair sums to 2m/(a(2m−a)). Modulo 2^s the denominator reciprocals are −1/a². The odd a<m cover each odd residue modulo 2^s an odd number of times. Inversion permutes them, and the sum of their squares is 2^(s−1) modulo 2^s by pairing lifts from the preceding modulus, starting at s=1. The valuation is therefore s+1+s−1=2s. In particular d≤2r. For b≥64 one has 2^r>6r, giving the condition. The smaller cases are in FOUR-150.

## FOUR-152 · An exceptional budget has to be isolated

Write D_b=W'_b(2b+1), using the subscript to indicate the upper summation index. Applying Pascal twice gives

    W_b(x)=4W_{b−1}(x−2)+(x−2b−1)binom(x−2,b−1)/b,
    D₀=0,   D_b=4D_{b−1}+binom(2b,b)/(2b).

For large budgets b in [Y,2Y], failure of the condition in FOUR-151 at the central reference implies v₂(D_b)≥Y/8. Suppose both b and b−l in this interval fail, with l>0. Then

    S=(D_b−4^l D_{b−l})/binom(2b,b)
     = Σ_{i=0}^{l−1} 4^i binom(b,i)^2 /
         (2(b−i) binom(2b,2i) binom(2i,i))

has valuation ≥Y/8−O(log Y), by the factorial valuation formula. But S is positive and has a representation whose numerator has at most O(l log₂(2b/l)) bits. Here are details.

Write J(n)=lcm(1,…,n). Each binom(n,j) divides J(n) because every prime power contributes at most one to its factorial valuation difference. Each b−i divides binom(b,l)J(l), using (b−i)binom(b,i)binom(b−i−1,l−i−1)=l binom(b,l)binom(l−1,i), or directly by counting the multiples of each prime power in the final l integers through b and subtracting those in l!. Each binom(2b,2i) divides binom(2b,2l)J(2l) by choosing 2i within 2l. A common denominator is therefore

    2 binom(b,l)J(l) binom(2b,2l)J(2l)^2.

The elementary inequality log₂ J(n)=O(n) follows by doubling. J(2u)/J(u) divides binom(2u,u), because each prime power strictly above u and at most 2u contributes a carry. Bound general n by the next power of two. Also binom(n,j)≤(en/j)^j by the binomial theorem. Finally S≤l·4^l by its original central-binomial ratios. These give the claimed numerator bound. A positive integer of valuation at least Y/8−O(log Y) must have at least that many bits. Thus l/Y is bounded away from zero since x log(4/x) tends to zero. Only O(1) budgets can fail in each doubling interval, as claimed. Failure here means that this particular sufficient inequality is unavailable.

## FOUR-153 · Exact derivative survey and corrections

Run python3 -B derivative.py > derivative.log. The missing operation is the simultaneous valuation survey for the rational derivative recurrence. The independent check keeps 2^19 D_b modulo 2^128 through b=2^20−1. It uses the odd part of the central binomial updated by the ratio 2(2b−1)/b, tracking its exponent separately. Every residue was nonzero, so the reported valuations are exact. Through b=400 a separate difference at step 2^40 agrees, using the linear-term bound in FOUR-151. The maximum valuation reached was 38 at b=1,048,575. All b≥64 tested satisfy the displayed sufficient inequality.

The last term of the derivative recurrence alone can mispredict its valuation. At b=18 the last term has valuation zero and the sum has valuation two. At b=34 they are zero and −1. Also a preliminary peer note used d<b/4 as a sufficient threshold. The corrected inequality in FOUR-151 explicitly guarantees k>2r+d even near b=2h−1. The survey uses that corrected inequality. 

## FOUR-154 · Open question

Does every even budget beyond the survey also realize every count?

## FOUR-155 · The lost information follows the carries in binary addition

There is a simple proxy for the number of population bits the prefix forgets. Write b in binary, add it to a random string of independent fair bits, and count the carries. This proxy has uniformly bounded mean absolute error, and the error goes to zero when b is divisible by a high power of two.

More precisely, couple T under natural density with N=T−b−1 using the same low bits throughout as in FOUR-149. Let F=b−p_b and Z=v₂ binom(T−1,b). The factorial valuation formula identifies Z with the number of carries in N+b, since each carry decreases the digit sum by one. For the infinite random input, only finitely many carries occur almost surely. After the last bit of b, any remaining carry continues independently with probability one half per position. For h=2^floor(log₂ b) put

    ε_b = min(1,6·2^−v₂(b)) + 2/h + (h+2)2^−h.

Then

    popcount(b)−ε_b ≤ mean F ≤ popcount(b)−1/h,
    E|F−Z| ≤ 2ε_b−1/h.

In particular the discrepancy in means is bounded uniformly and the expected absolute error is O(2^−v₂(b)).

### Lower comparison

For 0≤j<b,

    B_{j+1}/B₁ = binom(b,j)/binom(T−1,j).

For j≥1, v₂ binom(T−1,j) is at most the maximum valuation of T−i over 1≤i≤j. This follows by counting multiples of powers of two in the numerator interval versus j!. Consequently every term 2^j B_{j+1} has valuation ≥Z−U, where

    U=max_{1≤j<b} (v₂ binom(T−1,j)−v₂ binom(b,j)−j)_+.

Use zero for an empty maximum. By the interval bound U≤max_{i≥1}(v₂(T−i)−i)_+. Since E(v₂(T−i)−m)_+=2^−m for integers m≥0, the mean is at most one. Also bound the maximum by the sum over j and its j possible maximizing positions. This gives

    E U ≤ Σ_{j=1}^{b−1} j 2^(−j−v₂ binom(b,j))
        ≤ 2^−v₂(b) Σ_{j≥1} j² 2^−j = 6·2^−v₂(b),

using v₂ binom(b,j)≥v₂(b)−v₂(j).

For the gcds put V*=max_{0≤i<b}(v₂(G_{b−i})−i)_+. When i<h, FOUR-141 gives

    v₂(G_{b−i})=Σ_{k=0}^i (v₂(T−b+k)−log₂ h)_+,

since every corresponding interval of denominator indices includes h. At most one term is positive because 2h divides the argument of any positive term. The expected maximum over i<h is thus at most Σ_{k=0}^{h−1}2^−k/h ≤ 2/h. For i≥h use G_{b−i} dividing B_{b−i}, whose valuation is at most the maximum of v₂(T−b+k) for 0≤k≤i. Subtracting i costs at least max(h,k). Hence the remaining expected maximum is at most Σ_{k≥0}2^−max(h,k)=(h+2)2^−h.

Now v₂(H_t)≥Z−U by the sum formula in FOUR-136. Thus F=min_t(b−t+v₂(H_t)−v₂(G_t))≥Z−U−V*. The mean of Z equals popcount(b), since the mean valuation of the numerator product of b consecutive integers is b. This gives the lower estimate. Combine E(Z−F)_+≤ε_b with FOUR-149 to obtain the stated absolute error.

## FOUR-156 · A limiting law at every fixed odd part

For fixed positive integer m and b=2^k m the distribution of F converges in total variation to the distribution of the carry count for m, with error O(2^−k). Indeed the first k positions produce no carries, so Z has exactly this law for every k. The probability that F differs from Z is bounded by E|F−Z| by integrality. For m=1 the limiting probability of exactly j lost bits is 2^(−j−1), j≥0, in agreement with FOUR-146. Each fixed m therefore yields a limit directly computable from its binary digits.

## FOUR-157 · A Gaussian law controlled by runs of ones

Let b vary through any sequence for which the number R of maximal runs of ones in its ordinary binary expansion tends to infinity. Write b_i for bit i starting at zero. Define μ₀=0 and μ_{i+1}=(b_i+μ_i)/2. Then

    σ² = Σ_{i≥0} |b_i−μ_i|,    R ≤ σ² ≤ 4R,
    (F−popcount(b))/σ  converges in distribution to N(0,1).

If R stays bounded the centered losses are tight. Here σ is the exact standard deviation of the carry count. This normalization needs no estimate of the variance of F.

### Derivation

Let C_i be the carry entering position i, C₀=0. It has mean μ_i. When b_i=C_i the next carry is determined. Otherwise it is a fresh fair bit. Thus

    D_i=2C_{i+1}−b_i−C_i

is a martingale difference, zero on a determined step and a fair sign on an active one. Its conditional variance is A_i=|b_i−C_i|. Summing D_i gives Z−popcount(b). Orthogonality gives Var Z=E A=σ² with A=Σ A_i. At each change of b_i, including initial and final changes relative to zero padding, the mismatch probability is at least half. Within each run it halves at every following position. There are 2R such changes, giving the stated bounds.

For concentration, Cov(C_i,C_j)=2^(i−j)Var C_i for i≤j by iterated conditional expectations. Since A_i is either C_i or 1−C_i, we get

    Var A ≤ 3 Σ Var C_i = Var Z = σ².

The equality follows by summing the same covariance formula for the carries themselves. These infinite sums can also be taken by truncation, since the final carry length has a geometric tail.

For completeness take a fixed real u and stop after ceil(2σ²) active steps or at the end if fewer occur. The exponential of iu times the stopped sum divided by σ, divided in turn by cos(u/σ) to the number of active steps used, has expectation one. This follows by conditioning on each fresh sign, first for finite truncations and then by bounded convergence. For large σ the cosine is positive and the reciprocal factor is bounded uniformly in the stopped path. The stop changes the final sum with probability O(1/σ²), and the used count divided by σ² tends to one in probability by the variance bound. The reciprocal factor thus converges in mean to exp(u²/2). The characteristic function tends to exp(−u²/2), giving the normal limit. FOUR-155 transfers the limit to F by the bounded mean absolute discrepancy divided by σ. For bounded R the same comparison and bounded carry variance give tightness.

## FOUR-158 · The correction is local in the low bits

Write X=T−1 with independent fair binary digits under the same density convention, and Z_b=v₂ binom(X,b). For nonnegative b define

    S_b(X) = W(X+1,b)/binom(X,b)
           = Σ_{j=0}^b 2^j binom(b,j)/binom(X,j),     Y_b=v₂(S_b).

The sum follows from the diagonal expansion including the final 2^b. For b=0 use W=1. All identities with random inputs can first be read on arbitrarily large integer representatives, then at stable finite valuations. The following estimates are uniform.

1. E|Y_b|≤2. Indeed the negative part is bounded by the U argument of FOUR-155 with endpoint j=b included, hence has mean ≤1. The monic polynomial b! W has degree b, so E v₂(W)≤popcount(b)=E Z_b by FOUR-149's degree argument. This bounds the positive part too.
2. With probability 1−O(1/b), F=v₂(W)=Z_b+Y_b. To see this take b large. The event v₂(W)≥b/4 has probability O(1/b) since E(Y_b)_+≤1 and Z_b is bounded by the maximum valuation in b consecutive integers, exceeding b/8 with probability O(b·2^(−b/8)). Outside this event H_t has exactly W's valuation for t>b/2. With probability 1−O(1/b) all v₂(G_t)≤b−t by the bound for V* in FOUR-155. Then the minimum loss expression for t>b/2 is exactly v₂(W), attained at t=b. For t≤b/2 use g_t≤g₁=Z_b<b/8 outside the same exceptional event for Z_b. The loss there is ≥b/2−Z_b.
3. If b,b' agree modulo 2^k and X,X' are both fair binary strings agreeing through the first k bits, then Y_b(X)=Y_{b'}(X') with probability 1−O(1/k). No independence between X and X' is needed. Take s=floor(k/8) large. For either string, with exception probability O(s²2^−s), all denominator valuations for j≤2s are ≤s and those for j>2s are ≤j−s. This uses the bound j·2^−m for the probability a valuation reaches m and a geometric tail sum. Higher terms can be ignored modulo 2^s. For j≤2s the corresponding binomials in both numerator and denominator agree modulo 2^(k−floor(log₂(2s))) by Vandermonde, including zero terms above an allowance. Division can cost at most 2s bits by cross multiplication. Thus the two sums differ by a rational of valuation ≥s. Except with probability ≤1/s, Y_b<s, ensuring equality of valuations.

These facts separate the correction, computable to high probability from the low bits, from the potentially many carries further up.

## FOUR-159 · Independent contributions from separated groups

Let b=l+2^k m with k≥1, 0≤l<2^k and m≥1. In total variation the distribution of F is within

    O(1/k + l/2^k + 1/b)

of the independent sum **v₂(W(T,l)) + Z_m**. Both summands use fresh uniform binary inputs. In particular this holds uniformly in the upper block however large it is.

Use subtraction of b from X to count Z_b. The factorial formula counts borrows just as it counts addition carries. Couple X' to the first k digits of X with a fresh independent upper part. With probability 1−l/2^k there is no borrow out of the low block. Then Z_b equals Z_l(X') plus the borrows for m on the high bits of X. The latter are independent of X'. By FOUR-158 the correction is Y_l(X') except with the stated small probability. Adding it to Z_l(X') gives the volume valuation. This proves the bound by coupling and strengthens FOUR-156 to separated blocks.

### FOUR-160 · Exact comparisons

Run python3 -B convolution.py > convolution.log. The program computes F by FOUR-148 and applies the same partition to l!W(T,l), with valuation capped after removing v₂(l!) at b. For m=1 the upper term is geometric. The total variation distance is one minus the sum of the smaller probabilities over 0 through b−1, so capping at b is exact. Selected rounded distances are below, with all 16 rational values retained in convolution.log.

| l | k=3 | k=4 | k=5 | k=6 |
|---:|---:|---:|---:|---:|
| 0 | .06250 | .03125 | .01563 | .00781 |
| 1 | .13086 | .06982 | .03467 | .01807 |
| 3 | .10437 | .11133 | .03584 | .02035 |
| 7 | .10767 | .09584 | .03975 | .00868 |

The increase from k=3 to 4 at l=3 rules out monotone convergence in general. At l=0 the exact distance is 1/(2b) for b=2^k, k≥1. Indeed FOUR-146 gives mass (b−j+1)/(b·2^(j+1)) at j=0,…,b−1, exceeding the geometric mass only at zero.

## FOUR-161 · All bounded-run limits by grouping the bit changes

The Gaussian regime of FOUR-157 has a discrete counterpart. For any sequence b→∞ with bounded numbers of one-runs, pass to a subsequence with the same number of bit changes. Include zero as an origin marker even if there is no change there. Use zero padding on both sides. Pass further so each successive gap between markers is either fixed or tends to infinity. This is possible by successive selection on finitely many integer gaps. Group markers separated by fixed gaps together. The limiting law of F−popcount(b) along this subsequence is the following independent sum, with convergence in total variation.

* For each group start with the bit immediately to its left as the incoming borrow, using zero at the origin. Use that group's bit pattern extended constantly forever after its last change. Subtract these bits from a fresh infinite fair binary string and sum outgoing borrow minus current bit over all positions starting at the first marker. This sum is almost surely finite because in a constant run the borrow settles to the bit with geometric waiting time.
* At the origin only, also add Y for the infinite pattern β obtained by extending that group constantly. Use the **same** string as the origin borrow computation. Define this Y as the probability limit of Y for finite truncations of β. FOUR-158 gives a Cauchy sequence in probability with integer values, so the limit exists and is finite. Equivalently use the valuation of the convergent sum Σ_{j≥0}2^j binom(β,j)/binom(X,j), interpreting eventual ones as a negative integer by its residues. The tail estimate in FOUR-158 gives convergence of the series in binary precision almost surely, and the positive-part bound excludes a zero sum.

To verify the law, couple each group to the actual digits of X from its first marker up to the next group, extending with independent bits. These disjoint strings are independent. Across every growing gap the chance of an unsettled borrow at its far end is at most two to the negative length of the constant run. On simultaneous settlement the centered borrow count equals the sum of the group contributions exactly. The low residue agreement before the second group tends to infinity, so FOUR-158 supplies the origin correction with probability tending to one. This accounts for every subsequential limit in the bounded-run regime, since any convergent subsequence admits this further selection.

### FOUR-162 · A long uninterrupted run

For b=2^k−1 the origin pattern is all ones and the remote group changes from one to zero. The first centered contribution equals −v₂(X+1), the number of initial ones in X before the first borrow. The remote contribution J has probability 2^(−j−1) at j≥0 and is independent of X. Thus F−k tends in total variation to

    J + v₂( Σ_{j≥0} 2^j/(T−j) ),    T=X+1.

Indeed write S(T) for the origin sum of FOUR-161 at β=−1 and X=T−1. The volume identity W(T,b)=2W(T−1,b)−binom(T−1,b) gives after normalization

    S(T)/T = 2S(T−1)/(T−1) − 1/T.

Here one may take the probability limit of finite b=2^k−1 in binary precision, since the factor binom(T−2,b)/binom(T−1,b)=(T−1−b)/(T−1) tends to T/(T−1). Iterating yields the negative of the stated series. The remainder tends to zero in probability in binary precision by stationarity of the shifted uniform bits and the factor 2^j. The series itself converges almost surely since v₂(T−j) exceeds j/2 only finitely often by summable probabilities. The sign has no effect on valuation. This also establishes finiteness of the displayed random valuation.

## FOUR-163 · Decide the exact one-row correction without constructing the population

For every T≥1025b and b≥1 the binary capacity has a succinct exact description

    floor(2^T/W)−δ,    δ∈{0,1}.

The digit test for δ can operate in polynomial time in b and log T. Compute R=2^T mod (2^b W) by repeated squaring. Dividing R by W gives both the low b bits of the sphere floor and the full sphere slack. The low bits suffice for every digit by FOUR-136. Compute B₁ from binom(T,b) by multiplication by (T−b)/T, use B_{t+1}=B_t(b−t+1)/(T−t), and update the running gcd, H and L. All integers have O(b log(T+1)) bits, including the products before reduction. This decides the correction without printing a number with order T binary digits. The polynomial dependence on b treats b itself as the parameter.

The missing menu operation is the binary correction test. In capacity.py SAMcalc 3.5.0 floor_div operates on the reduced numerator and residues.py supplies the direct backward comparison. Run both this and FOUR-166 from the peer root with PYTHONPATH=$PROJECT/samcalc3_5 and python3 -B. Use capacity.py > capacity.log. A small example shows why parity by itself can fail in either direction.

| T | b | floor mod 4 | slack | digits | L_b | δ |
|---:|---:|---:|---:|---|---:|---:|
| 2507 | 2 | 2 | 1374 | 01 | 5010 | 1 |
| 2920 | 2 | 3 | 4258857 | 10 | 4258821 | 0 |

The first correction is forced by the second round. The second floor passes by only 36 transcripts.

## FOUR-164 · Exact arithmetic survey

For b=1,2,3,4,8,16 and the 5000 lengths from 1025b, the numbers with δ=1 were 2451,2408,2561,2448,2559,2500. The direct sphere floor and backward recursion agreed on low bits, slack and debit at the first 30 lengths for every b and at every sampled length with a debit differing from parity. capacity.log also records the following exact large-length results.

| T | b | floor mod 2^b | digits | δ |
|---|---:|---:|---|---:|
| 10^30+1 | 8 | 224 | 00000011 | 0 |
| 10^50+3 | 16 | 7715 | 1011110101110101 | 1 |
| 10^100+5 | 32 | 1475586873 | 11110101100111001010001101101000 | 1 |

These are capacity decisions by FOUR-134. Only the reduced calculation was used at the three large lengths.

## FOUR-165 · Computing individual strategy actions and decoding

With a subset specified by its membership predicate, the strategy of FOUR-134 can be implemented along a path in time and space bounded by poly(T)·2^O(b), including decoding. This counts bit operations for a given identity or transcript. Explicitly listing every member of a large question can of course take longer.

Maintain an order inside each allowance class. Every split takes an initial segment of each class for the first answer. In a child, concatenate the matching interval at each allowance with the mismatching interval from the next higher allowance. Thus an individual row's class and rank advance by interval comparisons and additions. The map is reversible on survivors given the recorded parent counts, cut sizes and reply. The prefix can compute the modular adjustments of FOUR-130 in polynomial time by successive extended gcds and residue reductions. The counts and ranks have O(T) bits.

For s>max(30,10b) no protected row is needed. Use the even splits on positive classes, omitting padding whenever there is no protected population. The two child volumes before restoring the old zero class are feasible by FOUR-134. Fill their available slots with the old zero class, using as many as possible in the first child. There are enough slots by the parent volume identity. This leaves exactly the required hypotheses in each child. The ordering is thus implemented by counts all the way down to s=max(30,10b).

There are now at most 2^s rows. Construct the rest explicitly by the induction of FOUR-134. There are at most 2^(s+1) recursive nodes. At each, brute enumeration of the centers, common translation and transcript intersections costs polynomial time in 2^s and s. Retain the successful labeling, with designated answers even on dead identities if needed. Decode a leaf locally, then reverse the recorded interval maps to recover the original rank. Fewer original identities can use this same procedure on a restricted initial interval.

## FOUR-166 · Two-error rank implementation

The executable ranks.py specializes the strategy to b=2 and T≥2050. It uses an even simpler finish at s=12. Here are the bounds permitting that change.

Through the first two rounds use the smaller compatible slack on the first child and the explicit modular split in split(). Thereafter round positive classes down on the first child and up on the other, filling the zero class as above. Relative to X(s,d) in FOUR-134, the inherited positive-class count error after k=T−2−s additional rounds is at most

    2^(0.05T) (1+k) 2^−k.

This follows by iterating the two-class averaging matrix. New absolute rounding errors sum to at most 2 for d=2 and 4 for d=1 by Σ 2^−k=2 and Σ(1+k)2^−k=4. For child horizon v=s−1, before restoring the old zero class, its new zero count is at most X(s,1)/2 plus half the d=1 error plus one. The reference therefore frees X(s,0)/2 before deviations.

For s≥T/2 every deviation costs in total at most 3(T+1)²(2^(0.05T)+5), below 2^(0.976s−2) by T≥2050. For s<T/2 the inherited error is below one in both parent and child. Hence deviations cost at most 5(1+V(v,1)+V(v,2)), below 0.99·2^(0.994s−1) for v≥12 by checking 12 and comparing successive growth. The product lower bound on X(s,0) in FOUR-134 applies unchanged through s=12. Thus the children fit. At 12 there are at most nine one-error rows and three two-error rows, using X(12,1)≤4 and X(12,2)≤1/256. Descending greedy placement needs at most

    3V(12,4)+9V(12,2)=3093 < 4096

forbidden centers. The zero class takes arbitrary free words.

Run python3 -B ranks.py > ranks.log with the path of FOUR-163. At T=2050,2507,2920 the maximum populations have bit lengths 2029,2486,2898. Six ranks including both endpoints and seven error sets including prefix errors, late errors, mixed and truthful paths were used at each length. All 126 paths recovered the original identity. The log lists terminal histograms indexed by counts of one-error and two-error survivors. The decoder uses the observed final word and the interval path. The script checks individual paths, while the inequalities establish applicability to every rank and allowed error set.

## FOUR-167 · Lean verification of the arithmetic reduction

Run $PROJECT/GEN7/Run_120/prep/lean-check Lemma.lean > Lemma.log 2>&1 in this directory. The source imports LMRH. Exit 0, no final warnings. The seven #print axioms outputs in Lemma.log give [propext] for DRX120Four.weight and [propext, Classical.choice, Quot.sound] for each other theorem.

* cost_reduce and floor_decision check the forward cost and debit under replacement of P by P mod (K W) in the floor computation. Each row (u,H) requires 2u dividing KH. weight verifies this requirement when u=2^i G, i<b, G divides H and K=2^b.
* greedy checks the smaller-child criterion for integer slacks x≤y≤x+g and threshold m with g dividing m−x. round_test checks preservation under rounding twice the child threshold upward by r in [0,g) into the residue of the incoming slack. trace_test checks induction along any such Trace ending with zero threshold.
* reduced_trace combines these checks. Given a valid trace from slack P mod W with root bound B and terminal slack z, and scale·z = P mod W − cost(floor(P/W),0,rows) with scale positive, the reduced numerator triggers a debit exactly when B exceeds the initial slack.

For FOUR-163 use P=2^T, K=2^b, scale=2^b. The diagonal divisibility, construction of the particular trace, terminal balance and realization by a strategy are paper derivations in FOUR-130,134,136. Lean checks the stated arithmetic implications. Query.lean and Query.log retain the preliminary name search including an unavailable Nat.mod_mul_right. Reduction.initial.lean and Reduction.initial.log record the first three checks. Trace.initial.lean and Trace.initial.log retain the preliminary trace check and unused-name warning, resolved in the combined file. No other sections depend on execution of Lean.

## FOUR-168 · Closeout replay and evidence map

The retained strategies were checked again with SAMcalc 3.5.0. From this directory run PYTHONPATH=$PROJECT/samcalc3_5 python3 -B replay_plans.py > replay_plans.log. All 521 calls of ObservationPlan.verify returned true. They comprise 19 fractional policies from policy_*.pkl.gz, 396 from residual.pkl.gz, 32 from scale.pkl.gz, 48 from binary.pkl.gz, 20 from dual.pkl.gz including fixed schedules, and six from progression.pkl.gz. The same environment with python3 -B replay_more.py > replay_more.log checked 4463 more plans and schedules in eleven collections. The counts for combo, compiled, divisor, exact3, joint, mixing, names, patterns, sparsecheck, square and threeprice were 10,6,10,4375,12,16,17,6,4,3,4. The two one-erasure schedules of threeprice were separately checked by the minimum-distance formula. The final six collections were checked with python3 -B replay_remaining.py > replay_remaining.log in the same environment. For jump, latticecheck, oraclecheck, rectangle, shift and threeprice-original the counts were 9673,8,40,10,486,4, respectively. This final script also verifies 22 minimum distances. The combined total is **15205 successful SAMcalc verify calls in 23 collections**. These counts include related and repeated instances, since this is a replay of stored records.

The command gzip -t *.pkl.gz returned status zero across all 43 compressed files. This last test checks archive integrity.

The command bash replay.sh > replay.log compared recalculated outputs byte for byte to 13 stored logs. It passed for sharpen, ratios, capacity, ranks, derivative, digitcheck, spectrum, convolution, atlas70, verify49, verify50, verify51 and Lemma. This covers the rational margins, prefix computations, sampled paths, distribution calculations, three radius-three certificates and Lean's axiom reports. The reuse of stored inputs is explicit in replay.sh. Reproduction of the arithmetic checks and verification of supplied strategies have different scopes from the general mathematical derivations.

The index check python3 -B reconcile.py > reconcile.log checks result numbering, status and priority fields, body references and local native submissions. Empty .err files are retained stderr streams. The two empty certificate outputs c80.2 and c100.2 are explained by the stopping caps in FOUR-114. The empty merges.log denotes a completed search without a witness in FOUR-144.

Fixed evidence is listed in EVIDENCE.sha256. Run sha256sum --check --quiet EVIDENCE.sha256 from this directory. The generator evidence_manifest.py excludes the report and indices, working communication files and the run wrappers, so the joined report can be edited independently of its evidence. The manifest includes the program inputs, retained outputs, source sections and closeout logs.

## What to carry forward

For exact binary observation, a useful SAMcalc addition would be a capacity query returning the transcript bound symbolically, its one-row correction, and the ordered imbalance bits. FOUR-163 gives a short implementation that can decide the correction before constructing any strategy. The ordered bits matter because the partial cost can temporarily forget a distinction that affects later steps, as in FOUR-143. For action queries, ordered class ranks give an alternative to storing a complete decision tree. FOUR-166 tests that representation with populations requiring thousands of bits just to index a row.

For inverse design, the repeated common_record calls in FOUR-002 can share a weighted spanning tree of pair distances. Cutting it at each new budget recovers all threshold components. Keeping the minimizing view on each edge also preserves a witness when views are combined. This requires storing the pair comparisons, worthwhile when many thresholds are needed. For exact replay a common envelope for rows, targets, costs, prior disagreements, budget and strategy would let the 23 collections in FOUR-168 share one verifier entry point.

The most direct remaining arithmetic question is FOUR-144. Does the final weighted sum ever merge two distinct complete imbalance strings? The intermediate example in FOUR-143 cannot settle this. For a search, FOUR-142 gives a necessary last differing congruence and a bound on the remaining weight. For the distribution problem the remaining question is FOUR-154, whether any even budget beyond the survey omits an information count.
