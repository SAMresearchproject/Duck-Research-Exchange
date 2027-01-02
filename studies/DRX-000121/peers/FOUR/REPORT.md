# FOUR · One pass retains the search history

**Keep the first divisor.** In an ordered nested screen it tells us exactly which shallower screens would have succeeded. On 1,000 fresh prime exponents above 225050000, a single deep pass retained all answers and finished fastest in eight of eight rotations. It took **2.2115 s vs 2.6279 s** for the full cascade. Both found 287 composites. The 713 survivors have no LL decision from this test (FOUR-016, FOUR-022). The aggregate information needed to reprice every such four-depth plan fits exactly **36 bits** for 1,000 records. On all six panels the selected schedules and integer price thresholds alone reconstructed the counts (FOUR-023–024).

For complete searches on 671 smaller exponents, the variable plan took **5.231 s vs 10.289 s direct**, while the best fixed plan took 5.155 s. The 12-pair follow-up put fixed and variable medians within 1.4 ms (FOUR-010–011). SAMcalc 3.6.0 supplied prime cohorts, sieve inputs and two-sided decision certificates. The executable GMP kernels supplied Lucas–Lehmer arithmetic. Here LL uses start 4 and exactly p−2 updates on odd prime exponents, with p=2 separately yielding 3. No zero among the reported tests is presented as a newly discovered prime.

## Reading the search results

For prime exponent p the candidate is M=2^p−1. Screen K examines admissible q=2pk+1 in increasing order for 1≤k≤K. It reports the first proper divisor or a miss. For the four nested depths K32, K256, K2048 and K16384 the corresponding sieve limits are 0, 97, 251 and 997. A schedule mask adds the numbers 1, 2, 4 and 8 for the depths it includes. Thus mask 8 runs only the deepest screen and mask 15 runs all four in order until a hit. A five-entry profile counts first hits at each depth followed by final misses. A miss leaves the candidate unresolved until a further test. For odd prime p the exact Lucas–Lehmer (LL) test accepts precisely when the final residue is zero.

The arithmetic and image-size results come first. FOUR-008–015 compare modeled and measured search costs. FOUR-016–025 develop the one-pass rule, its verification price and the information needed to reuse a batch. All timing tables distinguish complete searches from screening alone.

## Two Lucas–Lehmer steps separate prime and composite state spaces

**FOUR-004.** Consider all possible starting residues, and ask how many bits suffice to retain the exact answer after two steps. For **every odd p≥3**, with M=2^p−1 and f(x)=x²−2 modulo M,

    M prime     ⇒ |image(f²)| = 3·2^(p−3)       (p−1 bits)
    M composite ⇒ |image(f²)| < 2^(p−2)         (at most p−2 bits).

Here f² means composition. Thus a single bit of information about the size of this image decides primality. The minimum fixed-width lossless label length is ceil(log₂ of image size) by counting and enumeration. The separation first holds uniformly at step two for this bit-width question. For p=11 the composite 2047 still requires ten bits after one step (540 values), then only nine after two (306). The distinction concerns all input residues. For the single prescribed start 4, use the Lucas–Lehmer criterion. Explicit enumeration of M inputs is exponential in p. Efficient access to this size bit remains open (FOUR-006).

**Local derivation.** For any odd prime q, write χ for its quadratic character. The first image has (q+1)/2 elements. The only mergers at step two are pairs of distinct opposite elements in this first image. They correspond to a²+b²=4, since the first outputs are a²−2 and b²−2. The circle has q−χ(−1) points. Indeed, lines of finite slope m through (2,0) give one further point except when 1+m²=0, and the base point contributes one. Four axis points give one pair. The 2+2χ(2) diagonal-in-square points a²=b²=2 give no pair. Every remaining pair has eight ordered signed preimages. Consequently

    |image(f² mod q)| = (q+1)/2 − 1 − (q−χ(−1)−4−2−2χ(2))/8
                      = (3q+2+χ(−1)+2χ(2))/8 ≤ (3q+5)/8.

This corrects a board simplification with constant 6. For a Mersenne prime q≡7 mod 8, χ(−1)=−1 and χ(2)=1 (also 2 is a square since 2^p=1). For composite M, neither 3 nor 5 divides M by odd p. It cannot be a prime power q^a with a>1. Even a contradicts M≡7 mod 8, and odd a gives an odd divisor (q^a+1)/(q+1)>1 of 2^p. Choose any two distinct prime divisors q,r≥7. Projection to these moduli restricts the image to a fraction at most ((3+5/7)/8)^2=169/784<1/4 by the Chinese remainder theorem, including possible multiplicities in M. This yields the claimed strict inequality.

**FOUR-005.** For prime M the p−1 bit lower bound persists through every j from 1 to p−1. The exact count is 2^(p−2)+2^(p−j−1). In the quadratic extension write x=z+z⁻¹ using the roots of Z²−xZ+1. Frobenius fixes or interchanges the roots, so z lies in the multiplicative group of order M−1 or the norm-one group of order M+1. Conversely both yield field traces of this form. Iteration raises z to 2^j. The cyclic group images have orders 2^(p−1)−1 and 2^(p−j). Inversion identifies pairs, fixing only 1 in the odd group and ±1 in the even group. Their trace images overlap exactly at 2 since trace determines the inverse pair. Counting gives the formula. On composite M the image can only shrink after step two. These bit counts concern encoding the full output and place no bound on strategies retaining just a verdict.

**Evidence.** SAMcalc 3.6.0 supplied prime lists. Independent Python enumeration in circle.py, circle.log checked all 563 odd primes through 4096 and all odd exponents 3 through 21. image.py, image.log checked every depth above for Mersenne primes through p=19 with p=11 as a composite comparison. The installed menu lacks iterative image cardinality for this map. Width.lean and Width.log check the local count simplification, density inequality, two-factor product bound and prime arithmetic under the displayed counting assumptions. The finite-field and CRT arguments are supplied above. No prior screen.

## Aligned arithmetic

For odd prime p in the kernel range, set n=ceil(p/64), B=2^(64n), D=2^(64n-p). Every n-limb integer represents a residue modulo M=2^p−1, since B ≡ D. Splitting a square at B gives L+BH. Accumulate L+DH with one limb multiply-add and fold its carry c by adding cD. Here c≤D, so cD fits two limbs. Subtract 2 and handle any wrap at B by the same congruence. Keep redundant residues until the final decision.

The installed 254-operation menu and samcalc3_6 Python modules lack a Lucas–Lehmer limb kernel. The historical output/MP_samcalc35_20261230/bench.py lines 24–30 supply a Python fold reference. SAMcalc 3.6.0 supplies the exponent sieve. C links installed GMP directly for the missing operation.

## FOUR-001 · Implementation and bounds
For 129≤p with r=p mod 64 in 1..63 and dimensions fitting the C interface, n≥3. Use unsigned 64-bit limbs. Write L+DH=Y+cB with Y<B. Since c≤D, Y+cD<B+2^126. If it wraps, the wrapped value plus D fits below B. A subsequent underflow on subtracting two gives B−2 or B−1, from which subtract D. Final conversion splits at p, adds the high part (at most D−1) into the low p bits, folds one possible overflow bit and maps the all-ones residue to zero. This establishes the exact step on all n-limb inputs. The canonical comparison kernel instead splits at p after each square, folds the high part into the low part and normalizes before subtracting two modulo M. Its right shift must include n+1 limbs starting at n−1, since for r>32 the square may occupy limb 2n−1. Corrected this length before the first execution.

## FOUR-002 · Measurement
All primes from the SAMcalc 3.6.0 sieve within each inclusive interval, no screens. Full p−2 steps from 4. Measured median seconds over eight alternating pairs per cohort, including allocation, Python calls and complete residue conversion. Sieve setup in seconds listed separately. No policy selection or prior training.

|p|count|canonical|redundant|setup|zero exponents|
|---|---:|---:|---:|---:|---|
|1009–2500|199|.085166|.084317|.000122|1279, 2203, 2281|
|2501–4000|183|.365673|.360402|.000121|3217|
|5003–5500|56|.362777|.363648|.000145|none|
|10007–10200|23|.821385|.827221|.000275|none|

The forecast in freeze.md held on the first two development cohorts and reversed on both locally fresh cohorts. Both methods agree on every residue. Evidence in peers/FOUR relative to run root, build using bash build.sh then python3 -B bench.py. See freeze.sha256, bench.log, b1009.json, b2501.json, b5003.json, b10007.json, env.log. AMD Ryzen 9 8945HS, GCC 13.3.0, GMP 6.3.0, single-thread kernel. Native Duck 2.3.5 core 0.11.3 FOUR_LOG_1 COMPLETED with EXACT_LOG_EXPRESSION for the mean log of four canonical/redundant ratios including setup (price.py, price.json, price.submitted.json, price.return). No control declared.

Independent replay via python3 -B replay.py used direct integer remainder for each of the 461 candidates, matching all final residues (replay.log). check.py and check.log cover 1,930 reference states in two modes. edge.c and edge.py target wrap, underflow and final normalization with 14,553 checks (edge.log), compiled with gcc -O3 -shared -fPIC edge.c -l:libgmp.so.10 -o edge.so.

## FOUR-003 · Exactly one fewer limb at p=64k+1
Set B=2^(64k), so M=2B−1. Because the next step is even as a function of x, the two states x and −x have identical futures. There are B sign classes, exactly the k-limb integers 0 through B−1 under the representative min(x,M−x). This encoding uses the minimum fixed width for **all sign classes**. It needs no sign bit during the chain. For prime M, equality of next states forces M to divide (x−y)(x+y), so this is also the coarsest partition retaining the full next residue when all starting states are allowed. Composite rings can admit additional coincidences.

Write x²=L+BH and t=L+floor(H/2)+B(H mod 2)−2. This is congruent to x²−2 because 2B ≡ 1. For −2≤t<5B/2−2 the magnitude is −t for t<0, t below B for nonnegative t, 2B−1−t on [B,2B), and t−2B+1 above. Thus the second positive branch just complements k low limbs. The third increments them. At the last step alone, recover the exact residue by complement and high bit for a nonzero negative representative. The sign of zero is immaterial. A p−2 step evaluation uses k-limb squares throughout. See sign.c fold and signed_run, sign.sh, signed.py. Across 63 exponents 129,193,…,4097 including nonprimes, six checkpoints each agreed with direct remainder arithmetic.

Lean with LM09 import checked SignFold.cover, unique, splitSq and bounds. See Lemma.lean and Lemma.log (exit 0, no warnings, propext, Classical.choice, Quot.sound). These address sign representatives, the integer split identity and branch bounds. The machine implementation was tested separately. See signed.log.

## FOUR-007 · Sign timing
All 105 prime exponents p=1 mod 64 from 129 through 30000, no filtering. Six permutations of the three kernels per p. Sum of per-p medians including common setup 0.000809 s once in each row, Python dispatch, full p−2 steps, allocation and final canonical output. No policy training. In the locally fresh 10201–30000 band the one-limb saving translated to about 0.1% measured time against the better fixed alternative. The exact arithmetic saving is one input limb per square. All three full residues always agreed. No zero residues.

|band|n|canonical s|redundant s|sign s|sign fastest count|
|---|---:|---:|---:|---:|---:|
|129–10200 development|39|.387317|.387578|.383123|36|
|10201–30000|66|14.959250|14.976923|14.944063|39|
|combined|105|15.345758|15.363692|15.326377|75|

Evidence freeze2.md, freeze2.sha256, bash sign.sh, python3 -B sb.py > sb.log, signed.jsonl, summarize.py and summary.log. Runs shared the peer allowance with other checks during part of the comparison.

## FOUR-008 · Pricing before knowing the outcomes
Historical 3.5.0 screen in output/MP_samcalc35_20261230/bench.py copied unchanged into historical.py. Use SAMcalc 3.6.0 sieve. For no report errors, apply a sequence of increasing depths and stop on first verified divisor, else canonical GMP LL. Within the nested four-depth menu every deterministic nonredundant policy is one such sequence, since each miss rules out shallower successes and a hit resolves the target. For screen costs 5,18,68,350 and first-hit counts 58,21,19,10 out of 199 from DRX-000121 THREE/price.log (historical small.json), each sequence has weighted bill a+bL. Starting at (0,199), add b times screen price to a and set b to the remaining count (141,120,101,91 respectively). L is the LL price. mixed.py minimizes these sixteen lines at rounded L=100(p/1000)^2.6 in microsecond units, a heuristic scale based on development timings. This is an exact optimum for the specified empirical pricing model.

In contrast, for worst-case verification with unknown response profile, the all-miss composite and prime rows force LL. SAMcalc ObservationPlan.certify(0) and PriceCertificate.loads(...).verify() returned the LL price on all 671 tables. The other four rows have a first hit at the four respective depths, later screens positive and LL composite. Selector plans 0, 1 and 11 occurred 1, 68 and 602 times. Their extra worst-case cost sums to 224886 model units with maximum 373 per candidate. This diagnostic certificate pass (0.365 s, cert.py, cert.log, policycert.jsonl) is separate from the timed selector and unnecessary for execution. LM09.Table.exactBill describes the matching solution and blocking certificate formulation.

**FOUR-009 · Reusable four comparisons.** For integer L≥0 choose no screen through 17, K32 for 18–120, K32 then K256 for 121–371, K32 then K2048 for 372–3495, K32 then K256 then K16384 thereafter. Stop immediately on a hit, otherwise use LL. The surviving weighted lines are 199L, 995+141L, 3533+120L, 10583+101L and 45533+91L. Curiously a higher LL price brings K256 back after omitting it in the previous interval. The identity of the next screen depends on later options. For L=3495 the last two lines tie. Depth.lean imports LM09 and checks the piecewise minimum against every one of the sixteen lines for all natural L, via Depth.lower0 through lower15. Depth.log, exit 0. Each piece itself belongs to the menu. Historical inputs independently recovered by inspect_model.py, inspect_model.log.

## FOUR-010 · The measured selector nearly halves direct time, with a faster fixed plan
All 671 sieve primes in [509,1008], [4001,5002], [5501,10006] excluding p≡1 mod 64 to avoid the separate sign cohort. No prior filtering by outcomes. These include known examples and earlier arithmetic checks. Every plan returned exactly 521, 607, 4253, 4423, 9689 and 9941. Every early exit was checked by exact division outside the timer. Three rotated executions of each plan, median seconds including sieve, policy construction, screening and complete LL for survivors.

|plan|modular tests|exits|LL count|seconds|
|---|---:|---:|---:|---:|
|direct|0|0|671|10.288723|
|K16384 alone|466445|340|331|5.159709|
|K32 then K16384|475031|340|331|5.155392|
|predicted variable|441820|321|350|5.231042|

The variable plan used 0.000945 s median for selection and screen setup, plus 0.000306 s for the exponent sieve. It beat direct and missed the best of 24 fixed policies. The fixed menu includes direct and all increasing subsequences with K256 optionally unsieved, other limits 0,97,251,997 for K32,256,2048,16384 respectively. Screening credits only q with 1<q<M and 2^p≡1 mod q. A miss never eliminates. Setup excludes interpreter startup and compilation common to all. Evidence freeze3.md, freeze3.sha256, historical.py, mixed.py, mixed.log, mixed.jsonl, aggregate.py, aggregate.log. Use python3 -B mixed.py and python3 -B aggregate.py. Separate medians of components need not add to the total.

## FOUR-011 · Matched costs and repeat measurement
Identical LL workloads varied between calls. On the same 671 candidates, Separate timings covered three canonical runs per p and charged that median each time a plan reached p, plus nine rotations of measured setup and screening. The resulting median bills in seconds were 9.962904 direct, 5.198586 best fixed (mask 9), 5.179807 variable, 5.180225 threshold implementation. The latter two chose identical sequences. Median selection/setup dropped from 1.004 ms to 0.156 ms. These are charged totals, not integrated runs. Evidence paired.md, paired.py, pairedLL.json, paired.jsonl, paired.log, psum.py, psum.log.

Twelve more adjacent pairs of actual full runs alternating which plan ran first yielded median 5.171078 s mask 9 and 5.172441 s variable. The selector won seven pairs, median paired saving 0.007009 s but aggregate extra 0.068269 s (repeat.md, repeat.py, repeat.log). Hence the strong direct saving and no consistent wall-clock advantage over this fixed competitor. Separately all 105 full sign benchmark residues also agreed with direct Python remainder (independent.py, independent.log).


## FOUR-012 · How few changed labels can reverse the choice?
Use five labels, first success at each depth or all misses. Let d_i be plan A's cost minus plan B's cost on label i. Under up to R replacements of labels in a sample with counts w, the maximum gap starts at w·d and adds max(d)−d_i for each moved record, taking the R smallest d_i with multiplicity. This is exact because each replacement gains at most that amount and every move can target a maximizer. Taking the maximum over B gives exact worst regret for A. Minimizing across A gives a deterministic minimax-regret plan. Stopping at the first strictly positive gap gives the smallest number of changes that makes A suboptimal.

In the 671-case pricing exercise, all 602 choices of mask 11 could be overturned by at most two changes to the 199 training labels, 12 by one. Nevertheless the original choices minimized worst regret at R=1,5,10 for all 671. The observed 671 profile was (162,83,55,40,331). At common mass 199×671 its replacement distance from historical proportions is 8484 units (half the L1 distance). This is a sensitivity analysis on an observed cohort. See shock.md, shock.py, shock.log, shock.json.

## FOUR-013 · Transfer to the next thousand
Use the 671-case profile to pick a plan before reading any of the next panel. At L=100000 model units (a symbolic price), it chose K256 then K16384 (mask 10). The old profile chose mask 11. Their downstream actions agree after K256. Adding K32 saves its K256 price on K32 hits and costs 5 on every row, hence keep K32 exactly when its hit fraction exceeds 5/18, allowing either on a tie. Historical 58/199 was above that threshold. Updated 162/671 was below.

First 1000 prime exponents above 30000 (30011–40493), no prescreen. The new label counts were 227,92,76,52,553. Mask 10 attained the least bill of all sixteen plans, 55556350 vs 55557264 for mask 11 and 100000000 for direct. The difference 914 equals 5000−18×227. Measured screening-only medians in seconds across three rotations, including exponent generation, setup and decision, were 0.548450 for updated selection (0.000084 planning/setup), 0.560274 old selection, and 0.549665 for fastest fixed K32 then K16384 among eight with identical final depth. Fixed mask 10 alone measured 0.552812. The small timing spread includes run variation. 447 proper divisors verified, 553 survivors without LL decisions. The updated policy made 792672 modular tests vs 805576 old. Evidence transfer.md, transfer.sha256, transfer.py, transfer.jsonl, transfer.log.

## FOUR-014 · Frontier-sized exponents
Before seeing results, transferred the preceding 1000 counts to the first 1000 primes above 225000000 (225000011–225018991), without prior filtering. Generated by trial division of exponents using SAMcalc sieve through 15100. This is a separate panel from p=224872321. Counts were (136,58,57,44,705). All eight terminal-depth plans returned the same 295 verified proper divisors and 705 survivors with LL untested. Model winner again K256 then K16384, 70800100 vs 70802652 old and 100000000 direct, at abstract L=100000. The 2552-unit gap is 5000−18×136.

Observed screening medians including setup, three rotations, were 3.712129 s updated selector, 2.826295 s old, 2.484893 s fixed mask 10 and 2.351914 s fastest fixed mask 11. The identical selector and fixed schedules differed materially in elapsed time, including 0.141 vs 0.090 s for identical exponent generation. The transfer prediction concerns model cost. Actual work was 987546 modular tests for mask 10 vs 1001696 for 11. No frontier LL time is inferred. Evidence frontier.md, frontier.sha256, frontier.py, frontier.jsonl, frontier.log.

## FOUR-015 · A common policy for every mixture of three populations
For every nonnegative mixture of the 671, 1000 and frontier 1000 label distributions (positive total), **only five schedules ever minimize the quoted price** as L ranges from zero upward. In order these are direct, K32, K256, K32→K2048 and K256→K16384. This excludes the initial 199-case development profile, where the sequence differs. For each terminal depth all plans share an LL slope. The eleven other schedules have strictly higher intercepts than their same-depth representative on all three vertices, hence throughout the mixture. The four adjacent crossing prices are ratios of intercept differences to positive survivor-count differences. Each mixture ratio is a weighted average of its vertex ratios with weights proportional to the respective survivor differences. Their ranges are disjoint in increasing order.

|switch in mask numbers|minimum L|maximum L|
|---|---:|---:|
|0 to 1|3355/162|625/17|
|1 to 2|8723/83|6500/29|
|2 to 5|25889/55|2408/3|
|5 to 10|123211/40|59087/11|

Thus L≥59087/11 suffices to choose mask 10 throughout this family, allowing a boundary tie. Between the disjoint bands no mixture weight is needed. Inside a band one sign comparison between its neighboring bills suffices. Both choices occur strictly in the interior by selecting the relevant extreme populations. This specifies exactly where population information can change a unique model decision. Evidence envelopes.py, envelopes.log, mixture.py, mixture.log record exact integer gaps and rational crossings.

## FOUR-016 · Keep the divisor and recover every skipped screen
The existing positive report contains more than its bit. For prime p, any prime divisor r of M has order of 2 equal to p, so r=2pk+1, and 2 is a square modulo r, hence r≡±1 mod 8. The installed historical screen visits admissible k in increasing order and its sieve primes are smaller than 2p+1 on the cohorts here. The smallest passing q is prime since otherwise a smaller prime divisor would pass first. It survives every sieve. Consequently any increasing cascade ending at the deepest screen gives the same first divisor. Divide q−1 by 2p once and compare k with the depth boundaries to recover **every omitted binary answer**. A final miss gives all misses. This needs no extra modular tests. On the same cohorts the deepest single pass minimizes modular tests among these equal-terminal cascades, because every admissible candidate surviving its strongest sieve through the first hit or limit must also be visited on any path reaching that boundary. This comparison excludes sieve setup and elapsed time.

In richer.py, richer.log all 36 deep mixed runs and 30 runs each on the next two panels recovered exactly the four-screen label and matched first divisors. Zero cases required more modular tests for the single deepest pass than the cascade. The binary transcript ambiguity in DRX-000121 THREE-019 applies when q is discarded.

## FOUR-017 · Exact price of that extra information
Task: identify the first-hit label i∈{0,1,2,3,4}, with 4 denoting no hit. Query j=0,1,2,3 costs 5,18,68,350 and returns either just [i≤j] or the richer min(i,j+1) derived above. A total of b reported symbols may be substituted, no restriction on repetition. In this fixed-price model the exact worst-case prices over adaptive policies are

    binary = 350(2b+1)+68,        rich = 350(2b+1).

For both, answer as label 3 except report misses on the first b deepest queries. Label 4 remains possible through 2b deepest calls, and no shallower query distinguishes 3 from 4. In the binary case label 2 also agrees with label 3 except on query 2, forcing at least one such call. Rich reports attain their bound by majority of 2b+1 deepest calls.

Binary strategy: ask query 2 once and call its hit indicator e. Ask deepest until b+1 misses or b+1−e hits, stopping immediately for a zero hit threshold. The miss stop forces label 4 and uses at most 2b+1 deepest calls. At the hit stop label 4 is impossible. With m misses, r=b−m errors at most remain and r+e deepest calls are saved. If r=e=0 the first miss eliminates labels 0,1,2 and only 3 remains. Otherwise repeat each of the first three queries 2r+1 times and take majorities. This costs 91(2r+1)≤350(r+e). The same argument works for at least two nested columns with positive costs and deepest price at least three times the sum of earlier prices, adding exactly the penultimate price in the binary case.

SAMcalc 3.6.0 verified both bounds at b=0,1,2 via serialized PriceCertificate replays (richer.py, richer.log, binary0.json through binary2.json and rich0.json through rich2.json). Budget.lean with LM09 checked the four numerical inequalities for all b, exit 0, Budget.log. These prices concern label recovery. They are distinct from timing and from certifying prime status.

## FOUR-018 · The exact clean versus worst tradeoff for retaining all five labels
This extends the rich result to any ordered menu with positive nondecreasing prices c₀,…,c_{n−1}=H and rows i=0,…,n. Report j returns min(i,j+1), with at most b substituted reports. Minimize the sum of truthful path costs weighted by nonnegative w_i while guaranteeing the exact label on every allowed transcript. For worst budget A write S=A−(2b+1)H. Negative S is infeasible. Otherwise

    optimum = min_Q Σ_i w_i T_i(Q) + b Σ_i w_i c_min(i,n−1).

Here Q is an increasing list ending at n−1 whose earlier prices sum to at most S. T_i is the sum through the first j≥i or through the end for row n. Consequently **the best truthful cascade at fixed slack does not depend on b**.

Lower bound. On the all-miss path before the first deepest call retain just successive record-high query indices and append the deepest. The discarded queries only add cost. The last two rows agree on all proper prefixes. Answer misses until b deepest calls and then give row n−1's deepest answer, forcing 2b+1 deepest calls and charging that initial prefix as well. On row i<n, the truthful path agrees with all misses up to the first query at least i. To exclude i+1 it needs b+1 such queries. Row n analogously needs b+1 deepest calls. Thus at least b additional charges at the indicated cheapest separating price are unavoidable beyond each T_i.

Attainment. Follow Q until a hit or the deepest miss, giving a proposed label i. Ask b confirmations at index min(i,n−1), stopping on conflict. With agreement, b+1 reports single out i. On conflict use deepest reports until only one label remains compatible. Indeed after t≥1 singleton reports for i followed by a conflict, a pair containing i has at least t+1 total disagreements, and a pair excluding i at least 2t≥t+1. Each deepest response adds at least one to each pair. Hence at most 2b+1−(t+1) further calls are needed. The singleton responses, conflict and recovery together cost at most (2b+1)H. Earlier misses cost at most S. No-fault paths attain the displayed clean bill.

Independent exhaustive history/budget recursion in richfront.py and richfront.log matched 453 optima or infeasibilities (2–4 columns, strictly increasing prices from 1..5, b=0..2, weights i+1). Historical 199-case b=0 clean bills at slack 0,5,18,23 were 69650,50345,45582,45533. Adding one fault shifts all by 37310 and raises the worst floor by 700. This is for recovering threshold labels, not an LL sensor returning a factor.

## FOUR-019 · Interleaving isolates the screen cost
New panel, first 1000 primes above 225025000, from 225025043 to 225044273. Unscreened input, 306 verified exclusions and 694 survivors, no LL. Counts (131,62,56,57,694). Frozen previous-profile selection again attained the model minimum with mask 10 at L=100000, bill 69700450. Its optimal interval begins at 78786/19. For timings, each ten-exponent block ran every fixed terminal-depth plan and the selector. Nine passes rotate all nine slots, reversing on odd-numbered blocks. Median seconds including a common 0.087974 s exponent generation charge plus each plan's actual setup were 2.194582 mask 8, 2.241783 mask 10, 2.270335 mask 11, and 2.246894 updated selector (0.000072 s decision/setup). Mask 8, the single deep screen, made 954940 tests vs 979794 selected. The measured winner therefore differs from the constant-price optimum. The actual modular test bill depends on the exit location. Evidence cross.md, cross.sha256, cross.py, cross.log, cross.jsonl, crossrows.json, crosssum.py, crosssum.log. An initial summary attempt rejected the incomplete eight-pass file and was rerun after pass nine.

## FOUR-020 · Executable rich controller
label_controller.py compiles the best increasing list for given slack and returns its affine clean bill. decide replays the actual reports, switching to the deepest query on contradiction. audit_labels.py checked 73,487 complete histories across five observed population maps, distinct selected paths and b=0 through 3. Every returned label was correct, each clean bill agreed, and the worst bound at the actual prefix cost was attained. For each integer slack 0..91 the compiled price agreed with direct cascade costing at b=0,1,2,3 and 10^100. See audit_labels.log. The enormous b check evaluated only the price formula.

## FOUR-021 · Information retained by the divisor
On the interleaved 1000-candidate panel, among 306 hits the four conditional masses were (131,62,56,57)/306. Duck GEN5_ENTROPY FOUR_HIT_DEPTH returned COMPLETED, CERTIFIED_ENTROPY at 128 bits, approximately 1.310490990319 nats per hit. The depth label is determined by q and a miss has unique depth. Thus retaining q instead of only the terminal bit recovers about 1.89064 bits of depth information per hit or 0.57854 per candidate on this empirical distribution. This concerns the depth, not the full information in q. The incorrect denominator 1000 on the four hit counts gave FOUR_WRONG_DEN status FAILED, control_outcome FAILED_AS_DECLARED, “Probabilities must be exact nonnegative values summing to one”. See label_entropy.py and FOUR_HIT_DEPTH and FOUR_WRONG_DEN files with .json, .submitted.json and .return.json extensions.

## FOUR-022 · Fresh confirmation of the one-pass rule
First 1000 prime exponents above 225050000 (225050051–225069133), no prescreen. The task was to produce all five labels and retain the first divisor on hits. Use K16384 alone, sieve limit 997, recover depth from q. Selected by the minimum modular-test argument, no training scan. In all eight rotations the single pass was fastest, recovering exactly (139,62,42,44,713). All 287 proper divisors passed q>1, bit_length(q)<p and 2^p mod q=1. The 713 survivors received no LL decision.

|schedule|modular tests|median s|
|---|---:|---:|
|K16384 only|973650|2.211495|
|K32→K16384|987862|2.241792|
|K256→K16384|998276|2.260487|
|K32→K256→K16384|1012453|2.289628|
|all four|1168588|2.627911|

All eight increasing terminal-depth schedules were compared on ten-exponent blocks with balanced slots. Includes common exponent generation 0.084280 s, list setup, selection and label recovery. Separate median label conversion over 101 passes was 0.000155 s per thousand. The observed single pass saved 194938 tests and 0.416416 s against asking every threshold. Verification outside the timer also explicitly queried the first successful level in order for each p. Evidence last.md, last.sha256, make_last.py, last.py, last.log, last.jsonl, lastrows.json, lastsum.py, lastsum.log. This compares the same maximum depth and output. The fastest fixed policy here is the one-pass rule itself.

## FOUR-023 · Exactly 36 bits for universal repricing of 1000 past labels
Suppose N is known and the next calculation must return a minimum empirical cost plan for **every** positive strictly increasing menu of d screen costs and every positive LL price. Only the aggregate distribution matters and every histogram is allowed. Then the smallest fixed-length reusable summary has

    ceil(log₂ binomial(N+d,d)) bits.

Sufficiency follows from weighted bills. For necessity, take two different histograms and any depth j at which cumulative hit counts differ, say a<b. Let L=(d+1)N. Number screens from zero. Set c_i=(d+1)a+i+1 through j, and c_i=L+i+1 afterwards. Screens after j cost more than immediate LL, so any plan reaching them can be truncated there. The first population cannot save more than aL by screening through j, while its first screen alone costs more than aL over the sample. Direct is uniquely optimal. On the second, screen j alone costs less than bL over the sample and beats direct. Thus no two histograms share a universally correct code, even with ties allowed. Stars and bars counts the histograms.

For N=1000 and d=4 there are 42084793751 possibilities. Encode the d separator positions t_i (cumulative counts plus zero-based index) by Σ binomial(t_i,i+1). This ranks combinations by largest differing position, since binomial(t,d) counts those whose last position is below t. Greedy inversion recovers the separators. The last panel has rank 291083170. This is the aggregate price statistic only. Keep p and q separately for individual results. profile_rank.py and profile.log give all six panel encodings, 10626 exhaustive round trips at N=20 and all 21945 distinct histogram pairs at N=6 separated by the constructed prices.

## FOUR-024 · The policy itself contains the observations
Given N and fixed screen prices, view the chosen plan as a function of LL price L. If every terminal depth appears in succession on an open interval, exact crossing locations and masks recover the entire first-hit histogram. Start with N survivors and zero intercept. At transition to a plan ending at j, compute its intercept from already known earlier survivor counts, since the new last screen is paid before its answer. If the intercept increases by Δ and the transition is at L*, the survivor drop is Δ/L*. Subtract it and repeat. No labels or bill values need be supplied.

Even the integer switching rule recovered the unique histogram in **all six panels**. Use smallest mask for ties. At the first integer t choosing the new larger mask, the positive integer drop d satisfies (t−1)d≤Δ<td. Enumerate that interval, then verify each candidate against all sixteen lines at the first and last integer of every chosen segment. Affinity suffices between endpoints. The final line already has the smallest slope. The last panel switches at 36,210,1085,5321 through masks 0,1,2,5,10 and yields exactly (139,62,42,44,713).

Two limits matter. At N=1000, (0,0,0,1000,0) and (1,0,0,999,0) have the same direct-to-mask-8 decision at L=350, with earlier depths skipped. Even with every depth exposed, rounding can merge larger populations. Scale the last panel by 242 and move one fourth-screen hit to miss. The same integer policy still applies. Evidence price_inverse.py, price_inverse.log, integer_inverse.py, integer_inverse.log, alias.py, alias.log.

## FOUR-025 · Price to restore a missing batch histogram
This joins DRX-000121 TWO-002’s weighted endpoint argument to FOUR-016/023. Suppose N≥1 independent unresolved records each still allow both a hit at the last depth and a final miss. Earlier reports cannot distinguish those two labels. A rich deepest query on record i reveals its entire first-hit label at cost C_i. Sort C₁≥…≥C_N>0. With b arbitrary substitutions shared across the batch, the exact worst price to recover **just the histogram** equals

    (b+1)Σ C_i + b max_k (C_k − Σ_{i>k} C_i).

This also prices a universally reusable empirical summary by FOUR-023. With common H it is ((b+1)N+b)H. Counts alone cost as much in the worst case as learning every individual label under this menu.

For any k, answer as if all rows were final-depth hits. Each row must eventually receive b+1 deepest calls or a single changed label could give the same reports. At the last row of the top k about to reach b+1, report misses on that and its next b−1 deepest calls (for b=0 keep the clean path). The two histograms remain compatible through 2b calls on that row, so at least one more is needed. All others among the k already paid b+1. Every remaining row needs at least one distinguishing call even with no spare errors. Thus the lower bound for k is (b+1) times its prefix sum plus b C_k **plus one suffix sum**.

For attainment, process in descending cost order. With r errors still possible, stop a row once one label receives r+1 replies. If d replies dissent, debit d from r. Each dissent spends C_i and saves the full later suffix cost. At most b dissents occur. This gives the displayed bound even for multi-symbol labels.

SAMcalc certificate replays in batchprice.py, batchprice.log cover nine common-price tables including all five labels for two records, b=0,1. Weighted two-label tests in weighted.py, weighted.log cover eight cases. The first weighted check weighted_initial.py omitted the mandatory suffix and failed at (20,7,5), b=1, predicting 69 instead of 72. weighted_initial.log retains preceding rows and weighted_replay.py, weighted_replay.log reproduce the mismatch. Restoring the suffix gives 72 and matches all eight certificates. Files panelN_D_b.json use record count N, alphabet size D and budget b, and weightedC1_C2_…bB.json encode ordered costs and budget.

## Reuse
All paths unless qualified are relative to GEN7/Run_121/duck_run_20261230T230650Z/peers/FOUR. Use python3 -B and the recorded local environment. The one-pass policy is appropriate when the final depth is already chosen and the nested first-divisor contract holds. It leaves earlier stopping as a separate decision. Keep ordered q receipts for individual decisions and the histogram for repricing. For a genuinely new cost environment, measure setup and actual conditional exit times before relying on constant query prices.

### Evidence map
Recheck with python3 -B verify.py. verify.log records SAMcalc 3.6.0 module SHA-256 af6acd471c0e03db67e3884ebcfb454f5306930499be38b0f83c9bfba86d4803, catalog length 334, all seven frozen-file checks, 694 price certificate replays and the three native returns. Lean compilation used ../../../prep/lean-check with LM09 for Width.lean, Lemma.lean, Depth.lean and Budget.lean, 28 axiom reports total. See LEAN_INDEX.md for formal scope. Report IDs are local to DRX-000121. RESULTS_INDEX.md connects each one to saved evidence.

**Independent mixed-panel cross-check (FOUR-011).** Directly compared the saved full residues in pairedLL.json with DRX-000121 ONE-028 (../ONE/full_reference.jsonl) and THREE-023 (../THREE/residues4001.jsonl). All 671 and all 332 respective overlaps agreed. compare.py and compare.log retain the comparison and SHA-256 digests.
