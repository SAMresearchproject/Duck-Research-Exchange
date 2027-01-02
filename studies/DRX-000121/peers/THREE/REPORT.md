# THREE · How much screening can a verifier afford?

**On 400 exponents, a policy chosen from earlier data cut verification from 75.053 to 37.482 seconds median when one report per candidate was flipped at its most expensive position in the price model.** The best optimized single-depth menu in that model took 41.804 seconds. Every verdict agreed. The policy spent extra work confirming misses, reducing the number of full Lucas–Lehmer (LL) calls from 1200 to 585. This retrospective stress replay and the truthful workload answer different questions (THREE-021–024).

**A single running budget is enough to price a nested screen decision exactly.** With at most b substituted binary reports, let L be the charge for a complete Lucas–Lehmer verdict. On a path still compatible with truthful composite reports, an informative screen costing C spends C of the spare budget on a miss. A hit earns 2(L−C) before the next decision. This is the difference between what was paid and how far the mandatory remaining bill fell. THREE-011 gives the exact decision recursion. THREE-013 verifies its residual price theorem in Lean. A 640-byte controller stores the historical menu’s ten large-b strategies, with 94721 complete fault-path checks at b=5 (THREE-014).

The answer changes with the task. For one hidden candidate that might pass every screen, a fresh worst-case guarantee forces (2b+1)L. If instead errors are allowed but routine work should be inexpensive, the optimal decision tree uses intermediate reports to choose which confirmation to buy. At b=1 a frozen four-screen policy minimized the stipulated clean bill over all 81 normalized trees on two later panels totaling 583 exponents (THREE-015–016). It also retained every first-detection class using its ordinary clean reports (THREE-019). On a third panel the best model choice changed. Measured work fell substantially against direct testing. Against the best fixed cascade the first two paired time medians favored the fixed alternative by less than 1.3 ms (THREE-017–018).

**Scope.** The instrument reports a bit per query. One wrong report spends one unit of a per-candidate error allowance. Prices include repeated work and are fixed unless a section explicitly measures elapsed time or uses a type-dependent matrix. The unknown object is the response row of a candidate behind this interface. A retained divisor, trusted arithmetic, or access to internal LL blocks changes the available observations. No candidate is discarded by a prediction. For the tested odd prime exponents, a truthful positive screen carries a proper divisor and the binary LL reference starts at 4, iterates x²−2 modulo 2^p−1 exactly p−2 times and accepts zero. Exponent 2 would be handled separately and is absent from these panels.

**Reproduction.** Use the THREE directory and source env.sh before Python commands, with python3 -B. SAMcalc 3.6.0 provides prime sieves, exact adaptive certificates, replay and transcript partitions. Duck 2.3.5 provides native entropy enclosures and the control. LM09 supplies the adaptive verification semantics. The engine module hash and declaration count are in reconcile.log. Local Python programs implement the specialized planners, direct comparisons and independent checks. The historical 3.5.0 screen and LL source is retained in sensors.py with the same definitions. Physical timing trials are serial per process. Some measurements overlap other work on this host. The exact charge comparisons do not use wall-clock ranking as a premise.

## Verification and pricing

**THREE-001.** Suppose a verifier sees binary reports only, each repeat charged its positive integer price. The possible rows are prime (all zeros) and composite profiles i. A one means a reported exclusion. A full Lucas–Lehmer (LL) verdict reads one on every composite. A screen reads one on some subset. At most b individual answers may be substituted across the transcript. Here errors concern reports, with truthful computation underneath. Repeated systematic arithmetic errors lie outside this model.

Let a be the remaining error allowance of the prime row and d_i those of the surviving composite rows (b minus disagreements). Suppose a composite row 0 still agrees with prime on every screen. Write c=d_0. Then **the minimum worst-case remaining price of adaptive verification equals that of a fixed schedule**. Buy a+c+1 LL reports and solve a residual integer multicover of demands max(0,d_i−c) using screens that hit i or additional LL reports. Charge every report. This applies to the specified possible profiles, without a distribution on exponents.

Indeed reply miss to every screen, composite to the first a LL requests and prime thereafter. Prime remains live. Row 0 stays live until LL count n≥a+c+1. At termination each composite must have incurred more than d_i further discrepancies, so n−a plus the number of screens hitting i exceeds d_i. Conversely that very schedule distinguishes prime from each composite on at least a+d_i+1 coordinates. No transcript fits both since each differing coordinate consumes at least one unit between them. This gives both bounds even for overlapping screens. With no previous reports the cost is (2b+1) times LL price. Screen speedups in average search time are compatible with this statement.

A profile is a possible response pattern over a population hidden from the verifier. If p itself is exposed for unrestricted arithmetic this sensor model no longer describes the available operations.

### THREE-002 · Stopping rule after any history of nested screens

For nested screens, order the live composite rows from hardest to easiest (increasing sets of detecting queries). If prime or all composites have been eliminated, stop at zero remaining cost. Otherwise designate every column detecting the hardest row a full verdict on this residual table. The preceding theorem applies with that row as anchor. Scan the rows in order. If n queries have been purchased, buy max(0,a+d_i+1−n) copies of the cheapest column detecting i, adding them to n. All purchases so far detect i. For the matching lower bound, order any feasible schedule by the first row it detects. Each position k must have been purchased by the first row whose demand reaches k, so that position costs at least the corresponding greedy price. With suffix minima this requires a linear scan of row demands and prices, independent of b in arithmetic operation count. For arbitrary prior disagreement counts, the running maximum demand suffices.

### THREE-003 · Retained MP experiment

Run `source env.sh; python3 -B price.py`. Historical 3.5.0 data at $B/small.json (hash in price.log), generated by $B/bench.py, include all 199 prime exponents 1009–2500 with no prior screen. Four screens (K,L)=(32,0),(256,97),(2048,251),(16384,997) followed by direct LL give first-detection counts 58,21,19,10,88 and 3 primes. The six distinct binary profiles are the possible rows. Each price is the historical median cohort time divided by 199 rounded to microseconds, using screen time for each screen and total for direct LL. These fixed model charges [5,18,68,350,2793] include amortized setup. They do not estimate individual candidate latency after conditioning.

SAMcalc 3.6.0 ObservationPlan.certify and serialized PriceCertificate replay agreed with the independent greedy formula for all 303 feasible ordered histories length 0–2 at b=0,1,2 (checks.json columns b, history, price, greedy ns, certify ns; price.log and cert*.json retain single-report and empty b=1 witnesses). With one substitution allowed, a first K=32 miss leaves price 8379. A reported hit leaves price 2798, one additional K=32 report and one LL, compared with 5586 for LL alone after that same hit. Including that initial query costs 2803 on this branch and 8384 on the miss branch. The historical panel is development data. The 254-operation menu (menu.txt) has no nested residual pricing routine. Python implements the independent formula, SAMcalc supplies the unrestricted finite adaptive optimum and replay.

Lean verification for THREE-001 uses LM09 Price.lean Table.Can. Lemma.lean MP.extract extracts a fixed separating list from every successful adaptive policy under a common prime score and an anchor whose positive answers are universal. MP.fixed supplies the converse. See Lemma.log and Lean.exit, rerun with ../../../prep/lean-check Lemma.lean. Initial linter warnings in first.log were removed without changing the statements.

### THREE-004 · Information control

Native Duck 2.3.5 core 0.11.3 GEN5_ENTROPY at 128 bits returned CERTIFIED_ENTROPY for THREE_ENTROPY (profile entropy 1.395253 nats), THREE_SPLIT_58, THREE_SPLIT_79, THREE_SPLIT_98, THREE_SPLIT_108 and THREE_SPLIT_3 (respectively 0.603451, 0.671770, 0.693034, 0.689494, 0.078198 nats, rounded). Full inputs and enclosures are KEY.submitted.json and KEY.return.json. The 98 split maximizes observed answer entropy, yet the LL verdict with lowest answer entropy is forced at the minimum fresh worst-case price. These entropies measure response diversity under the historical frequencies. THREE_SPLIT_200 submitted an impossible negative mass and returned FAILED, control_outcome FAILED_AS_DECLARED, ValueError('Probabilities must be exact nonnegative values summing to one').

### THREE-005 · Minimum clean work with a fault guarantee

In a fresh nested table let m be the number of columns ordered by increasing coverage and nondecreasing price C_k. Number composite types 0 through m−1 by their first detecting column and prime m. Include the last composite detected only by LL. Require correct termination even with b substitutions. Minimize the **weighted sum of charges on truthful executions**, with known nonnegative type weights w. Unlike the worst-case objective this permits an occasional expensive recovery. All clean composite paths need b+1 positive reports to exclude prime. The clean prime path needs b+1 negative LL reports to exclude the hardest composite. These counts suffice. On any deviation from all clean paths use 2b+1 new LL reports and majority, which guarantees termination.

On a clean path the remaining types form an interval [i,j]. If it contains prime, no positive has occurred. Until only prime remains, no negative LL has occurred either. Let r be the number of additional positives needed. The minimum weighted remaining cost is

    F(i,j,r) = min over i ≤ k ≤ min(j,m−1) of
        C_k sum(w_i ... w_j) + F(i,k,r−1) + F(k+1,j,r).

Empty intervals and r=0 cost zero. A singleton prime costs b C_last w_m after the first negative LL. Start at F(0,m,b+1). A query below i misses every clean type and cannot advance a required count. A query above j for a composite-only interval is weakly dominated by j on clean paths. This exhausts all useful first actions and gives the lower bound by induction on interval length then r. The constructed branches and fallback attain it. Complexity with prefix sums is O((b+1)m³) arithmetic operations and O((b+1)m²) values. The small reference code sums weights directly. Model charges concern fresh reports including repetitions. Observing an independently verifiable factor can change that menu.

### THREE-006 · Frozen test on 183 new exponents

The clean-work policy spent **533095 model units and 2.489 seconds median**. Best single depth spent 549098 and 2.641 seconds. Direct double LL spent 1022238 and 5.094 seconds. All 18 runs returned only p=3217, with zero disagreements. For b=1 the fitted rule asks K32, then on misses K256, K16384, LL. Confirm each positive at the same depth except a K16384 positive, where it first tries cheaper K2048 and repeats K16384 only on a miss. Confirm LL negatives with LL. This takes 237,147,24,119,174 calls respectively in ascending column order. The corrected development weighted charge was 559999. The benefit comes from reserving deep repeats for a small group.

| Menu | Units | Median seconds |
|---|---:|---:|
|32|721779|3.539|
|256|624636|3.059|
|2048|549098|2.641|
|16384|583632|2.706|
|LL|1022238|5.094|
|DP|533095|2.489|

FREEZE.md and freeze.sha specify selection before outcomes. All prime exponents 2501–4000, no filtering. The known 3217 is a correctness check. These are truthful paths of a verifier allowing one substituted report. No faults were injected into this timing. Contradictions in test.py trigger an assertion after fallback to flag contamination. Compare within this workload. Three rotated runs on AMD Ryzen 9 8945HS, Python 3.12.3, Linux, one serial process. Planning median 60202 ns, total setup including planning 225589 ns. Historical calibration is reused. Timings vary under shared load, see test.log. Full transcripts, counts and factors in trial{0,1,2}_{0..5}.json (columns 0–3 screens, 4 LL, 5 policy). Each returned factor was checked independently by exact division outside timing. Run `source env.sh; python3 -B test.py`. SAMcalc 3.6.0 supplies prime sieves. sensors.py copies unchanged screen and LL from inspected $B/bench.py as the installed menu lacks direct MP binary sensors. policy.py implements the new DP absent from the menu. Historical 3.5.0 measurements supplied calibration only.

### THREE-007 · General finite check and correction

frontier.py computes all nondominated pairs (worst bill, weighted truthful bill). Store per-row disagreements clipped at b+1. Stop if either class disappears. For every column combine both child frontiers by adding query cost to the larger child worst bill and adding query cost times mass of zero-disagreement rows to the sum of child truthful bills. Prune dominated pairs. If a child repeats the parent state, that branch alone supplies a no-worse policy at the parent (all live rows agree there). Every retained edge increases a clipped count. Induction thus justifies exact finite search. verify separately walks every true row with every fault choice within budget.

The first comparison failed at b=0 (fail.log contains the frontier line before the assertion). old_policy.py F(m,m,r) returned (b+1)L instead of b L w_m. This constant is added once along every complete clean tree. correction.log records old → corrected totals for b=0,1,2: 295469 → 292676, 557206 → 559999, 811243 → 819622, all trees identical. The original timing includes old_policy.py. Corrected policy.py now agrees with both endpoints of frontier.py for b=0 through 3 (python3 -B frontier.py 3, front.log and front0.json through front3.json). At b=1, allowing worst price 8452 instead of 8379 cuts weighted truthful cost from 1111614 to 577071. Full clean optimum 559999 first becomes possible at 8752. These are model prices, with weighted totals summed across 199.

### THREE-008 · One path controls the entire efficiency frontier

Assume THREE-005 and let S be the sum of all screen prices excluding LL, L the LL price. If S≤L, **the exact minimum clean charge at worst-case cap (2b+1)L+E is obtained by limiting only the screen spend on the truthful path of the hardest composite H to E**, with the recovery rule below. H is the row missed by every screen. This means one can compute the tradeoff without enumerating fault transcripts.

Lower bound. Follow H through its first b positive LL reports and until the request for its (b+1)st. No earlier clean termination is possible. Answer this and later LL queries negative, always giving screen misses. Prime and H both survive through b negatives. Thus a continuation needs at least 2b+1 LL in total, on top of all screen costs on the required H prefix. Any work after the clean decision can be dropped. This also holds at b=0. Restrict the clean DP accordingly. Along H discard redundant screens missing the whole current clean interval. After a negative LL leaving only prime, use only LL. After a positive screen use the unrestricted clean optimum on its detected interval.

Upper bound. At all times stop on b+1 total positives or b+1 negative LL reports. If a clean continuation becomes impossible, ask only LL to one of these thresholds. Before any screen positive, a clean departure from H via negative LL can only lead to prime or recovery, both LL-only. After each screen positive, the clean composite interval lies entirely within that screen's coverage. The clean DP then asks only screens up to that depth. Each miss strictly raises the lower endpoint, so until the next positive or contradiction the screens cost at most S. If there are h screen positives overall, screen spend is ≤E+hS. LL count is ≤2b+1−h by the two stopping thresholds. Total is at most the stated cap. This argument uses accumulated counts on recovery, not a fresh majority restart.

Implementation. Keep nondominated pairs (screen charge on H, weighted clean charge) only at intervals containing H. For a screen k, add C_k to first coordinate of the miss child and add mass times C_k plus the ordinary positive-child optimum to the second. LL retains the positive child on H and pays the clean prime confirmation cost only if prime was still possible. See spine.py. There are at most 2^(m−1) distinct H screen sums because each screen on that path occurs at most once. Millisecond timings in front.log concern the full finite search. Independent comparison (python3 -B spine.py, spine.log, seed 121003) matched every frontier and verified full trees for 1000 generated menus at b=0–3, one to five columns, including zero weights and equal costs where drawn. The retained MP menu has S=441≤2793.

### THREE-009 · Compile once for every large fault allowance

For b≥m the entire frontier in THREE-008 is a finite lower envelope of affine bills with a common worst-case slope 2L. The number of triples to evaluate is independent of b. This gives an exact reusable calculation, even for b=10^100.

In any clean composite-only interval a unanimous positive before a later split can be moved past that split to a terminal confirmation. Remove this query, simulate its truthful branch, and at each terminal repeat the final interval's covering column until the required count is restored. This costs no more since the earlier unanimous query covered the entire interval and prices are ordered. If H was present, both old and new covering columns on H are LL. Thus H screen spend is unchanged. Equivalently commute each such query down the finite clean tree and merge it into terminal confirmations. The reordered clean tree uses the recovery from THREE-008. If it has not yet reached a threshold when a contradiction occurs, the same bound applies because each clean run of misses between screen positives still advances through distinct screens.

Each remaining internal query strictly splits a clean interval. There are at most m such queries per path. At b≥m every such skeleton is feasible with positive confirmations remaining, and no path can reach b+1 positives before the skeleton ends. A terminal composite interval [i,j] with h previous positives needs (b+1−h) copies of j. Prime needs b more LL after separation. Internal costs are fixed. Compile triples (e,v,s) of H screen spend, total truthful charge at b=m and slope. Sum child triples with internal charges, prune triples dominated in all three coordinates. At allowance b evaluate ((2b+1)L+e, v+(b−m)s) and keep the nondominated pairs. The compiler returns prices. Retaining predecessor choices would also output the skeleton.

For the development panel, affine.log lists ten triples. The minimum clean optimum for b≥5 is 259623 b + 300376 at worst (2b+1)2793+373. The zero-slack alternative costs 555807(b+1) on clean paths. At slack 73 the charge is 284053 b + 293018. These totals weight all 199 rows. python3 -B affine.py matched spine.py on 2004 comparisons (development and 500 seeded menus at m,m+1,m+9,100) and evaluated b=10^100. Single observed compilation 0.254 ms and huge evaluation 0.011 ms measure pricing only. The table can grow with m.

### THREE-010 · When one path is insufficient

Dropping S≤L indiscriminately gives a false result. counter.py first searched b=1 with small integer menus outside the sufficient condition (relaxed.py removes the guard). No counterexample appeared there. At b=20 take prices (4,5,6,7), weights (10,2,1,1,1), cap 293=41·7+6. The one-path relaxation returns clean bill 1521, but the true minimum is **1523**.

Here the hardest path admits at most one screen. Enumerating its depth and the number of prior LL positives in boundary.py shows that ≤1522 forces price-6 screen first. Conditional on a hit the clean optima by first query are 1137,1143,1159 for prices 4,5,6. After a price-4 miss the next choices cost 325,327 for prices 5,6. A more expensive unanimous query cannot improve these choices. Thus a price-5 miss leaves a single clean type needing 20 positives. A further price-6 or LL miss leads to paid plus exact residual 21+273 or 22+272, both 294. Redundant cheaper misses cost at least four without advancing the required count. Repeating the price-6 query immediately after the price-4 miss, before querying price 5, raises the clean bill by two and attains 293. boundary.log verifies all first contradictions with THREE-002. boundary_old.py initially skipped a scheduled probe by indexing after two fixed observations without adding two to the prefix length. Both paths incorrectly cost 1556 (boundary_old.log, diag.py). Corrected boundary.py distinguishes them.

### THREE-011 · Exact budget update for any ordered nested menu

The extra information needed beyond the clean interval and remaining positives is a single number, **slack**. Define it as cap minus charges paid minus the minimum worst-case price still required. At a clean prefix containing a possible truthful composite, let h≤b be the number of positives, t the positives from screens. The exact remaining minimax bill is

    R = (2b+1−h−t)L + sum of prices of the t positive screens.

Indeed negative reports are all screens. Every row harder than or equal to the hardest truthful composite j agrees with every miss. Such a row i has d_i=b minus the number of positive screens of depth less than i. Easier rows cannot need more than j. With a=b−h the THREE-002 sweep thus buys the LL count above plus one repeat of every positive screen. This holds even for equal prices.

Consequences for the clean DP, with query price C:
- A splitting screen miss costs C in slack. A positive earns 2(L−C) in slack by the formula for R. A final required positive stops immediately.
- LL is neutral before termination. When LL isolates prime, b further clean confirmations suffice and full majority handles contradictory reports within the existing cap.
- A unanimous positive probe at the tightest covering depth j is always affordable. It appears in the optimal fixed list (LL if j is the hardest type, otherwise a prior positive at j). Thus its off-path miss can be handled by the remainder of that list. Its positive earns the same credit as above. A broader unanimous probe cannot cost less or earn more. A unanimous miss consumes slack and gives no clean progress.

These rules give necessity by the residual lower bound at every clean child. They give sufficiency by attaching a residual minimax schedule on the first contradiction. For child minimum slacks x on miss and a on hit, a splitting screen needs max(x+C,a−2(L−C)), a unanimous positive needs max(0,a−2(L−C)), and LL needs the maximum child slack. Sum both children’s clean charges plus root charge times clean mass. Keep nondominated pairs. This removes the screen-sum restriction in THREE-008 while retaining an interval recursion. credit.py computes the frontier, including both points (293,1523) and (294,1521) for THREE-010.

Checks for THREE-011: python3 -B credit.py matched full frontier.py on 1500 generated menus (b=0–4, seed 1214, arbitrary ordered prices 1–12, 1–5 columns), and spine.py on the MP panel for every b=0 through 100. See credit.log.

### THREE-012 · General affine compilation

The finite compiler extends to arbitrary ordered prices. Let δ be the smallest strictly positive 2(L−C_k). Set D=ceil(S/δ), or zero if there is no positive credit. Along any clean path, informative screen misses are strictly increasing in depth so their total debit is at most S. Thus once D unanimous positive probes earning credit have occurred, those earnings alone cover all possible debits on that path, including previous ones. Move any further unanimous pre-split probes to cheaper or equal terminal confirmations. A zero-credit unanimous probe can always be moved. This preserves feasibility by THREE-011 and weakly reduces truthful cost. Consequently normalized trees have at most m informative probes and D early unanimous probes per path. At b≥m+D each remaining terminal bill is affine. Use the maximum/slack update of THREE-011 in place of adding H charges while compiling triples at this threshold.

This is a sufficient compilation threshold. The specialized MP threshold in THREE-009 is smaller. For THREE-010 the general threshold is 12 and the six compiled triples reproduce both frontier points at b=20. python3 -B compile_credit.py generated compiled.log, matching credit.py 1208 times across the MP and counterexample menus plus 300 seeded menus. Large D or many candidate triples can make compilation expensive.

### THREE-013 · Lean price certificate for an entire family of histories

Residual.lean MP.cleanPrice derives an exact budget equivalence in LM09.Table.Can. Let pos list all positive queries including LL, h their number, y_i the disagreement count of composite i. For h≤b, constant prime score h and a live anchor z as in THREE-001, assume h≤y_i+hits_i(pos) everywhere, with equality on selected rows. Give those rows nonnegative integer weights such that every query costs at least the sum of weights of rows it hits, with equality on pos and LL. Then an adaptive solution of remaining budget B exists iff

    bill(pos) + (2b+1−2h)L ≤ B.

For the nested clean case with hardest truthful composite j, select rows j through m−1. Give j weight C_j and each deeper i weight C_i−C_(i−1). Any query below j hits no selected row. Each query at or above j hits a prefix of total weight equal to its price. Selected rows agree with every prior miss. This supplies the premises, and counting LL in pos gives exactly THREE-011. The Lean statement even permits nonnested tables when the same weighted inequalities hold. The dual construction for nested rows and the later clean DP are written derivations.

Check via ../../../prep/lean-check Residual.lean. Residual.exit is 0 and Residual.log lists all six axiom reports, no warnings. Initial reserved identifier matches caused a parser failure (Residual_first.log), corrected to rowEq. The general equivalence uses MP.extract for the lower path, the weighted sums for its bill and MP.fixed on pos plus LL repeats for attainment.

### THREE-014 · Reusable controller delivered

mp.controller.json stores all ten decision trees and price triples in **640 bytes** for b≥5. The general counterexample menu is in edge.controller.json (334 bytes for b≥12). Run python3 -B controller.py to rebuild. controller.log records construction, serialization and replay timings in ns and the selected tree at b=10^100. For example after loading the MP JSON as d, call verify(d), then u,e,t=select(d,b,373). Execute play(t,b,d['costs'],answer) with a callback returning the observed bit for column index q. Indices 0–3 are the screens in THREE-003 and 4 is LL. The returned pair is a verdict and the full transcript. Ensure the callback follows the declared fault and price model. Only planning and storage are independent of the repeat count. Execution still pays for actual reports.

At a clean composite terminal the controller repeats the tightest covering query until b+1 positives. On the first impossible miss at a unanimous probe, that query was already available in the fixed schedule of THREE-013. Consume that copy and ask the rest. Decide composite exactly when positive count exceeds b. On prime-only branches finish b+1 LL negatives or extend to majority on disagreement. The verifier independently walks each tree, checks terminal bills, and computes the largest required slack as paid + bill(pos) − 2hL at composite-containing prefixes and paid − L immediately on clean entry to prime-only. It checks attainment. Optimality over skeletons uses the compiler derivation.

python3 -B exercise.py executed **94721** complete row/transcript paths at b=5 on the MP menu. For each tree and true row it recursively extends every set of flips by each later query position on the resulting path, until b flips or termination. All verdicts and charges matched and each claimed worst bound was reached. The counterexample menu had 9030 seeded trial executions at b=12 including clean paths. Both changed-clean-charge controls were rejected (exercise.log). Replay uses Python assertions enabled.

### THREE-015 · Exactly (b+2)^(m−1) normalized clean schedules

Each screen needs one label. Give screen k the number ℓ_k of positives already seen when it is first queried, or b+1 if unused. LL has label 0 by convention. In a composite-containing interval [i,j] after h positives, ask the smallest screen k in [i,j) with label h, or the covering column min(j,m−1) if none exists. After one negative LL the prime-only branch confirms with LL. An informative screen split removes that boundary from both children. Remaining boundaries on its left have higher labels, on its right weakly higher. If there is no split in the current layer, confirmation advances the layer. These facts give both directions of the encoding by induction. On true type k the total count of screen k is b+1−ℓ_k, since no narrower query can ever hit it. Thus different label vectors even have different query-count matrices. This counts normalized clean schedules, excluding variants on contradiction branches.

For composite type i, layer h=0..b pays one positive at the least k≥i with ℓ_k≤h, including LL. A missed screen k<i is paid once exactly when ℓ_k≤b and ℓ_k≤ℓ_l for every k<l<i. Indeed a strictly earlier intervening miss removes k and tied labels are visited left to right. Prime pays b+1 LL and only layer-zero screens. layers1.py initially treated prime as the hardest composite for later misses. layers1.log records the counterexample b=1, prices (8,39,71), wrong 11888 vs 11466. layers.py corrects that and matches 200 seeded minima (layers.log). layercheck.py independently compares the entire multiset of matrices against recursively generated trees for m=1..6, b=0..4, all equal (layercheck.log).

### THREE-016 · Frozen rule also wins against every normalized clean schedule on both panels

For the historical price model the winner has labels (0,0,1,0). It asks K2048 only in the confirmation layer. Its six charges are (10,41,441,791,5959,5959). Reconstruct the first-detection counts using the first query in each fixed clean trial, checking nesting. All exponents in each ascending set are prime exponents without previous filtering. compare.py and cone.py yield:

| Exponents | First detections in menu order, then prime | Frozen bill | Next of 81 | Best of 16 fixed cascades |
|---|---|---:|---:|---:|
|1009–2500 development|58,21,19,10,88,3|559999|560061|560769|
|2501–4000|54,18,16,8,86,1|533095|533242|534301|
|4001–7500|103,46,32,24,193,2|1198017|1198101|1202253|

The ex-post comparison uses observed frequencies, with no change in the frozen rule. The 16 fixed cascades use any subset in ascending order, confirm a hit at the same depth and finish misses by LL twice. They have labels in {0,2}. Best masks are 13,13,15 with low bit K32. Scoring these masks from known weights took about 48–52 microseconds (compare.log), separate from execution. The price model treats each repeat as fresh work. These small gaps are modeled differences, distinct from elapsed time. A completely fixed multiset without early termination requires three LL by THREE-001.

The reusable optimality region for a chosen cost vector v is the intersection of (u−v)·w≥0 over alternatives u. Under independent relative perturbations of weights up to ρ, each gap decreases by at most ρ times |u−v|·w, attained by choosing adverse signs. The minimum nonzero-denominator ratio of gap to that coefficient is the sharp tie radius. For development weights it is 31/5569. For cost perturbations use the difference in total query counts instead. The development radius is 31/8877 with challenger (0,1,0,0), count difference (0,−122,131,−19,0). Fresh-panel price radii are 27/721 and 7/302. All three are small enough to preserve price order throughout the box. Scaling all weights together never changes the minimizer. Evidence: cone.log, layers.log, compare.log and the JSON inputs named in compare.py.

### THREE-017 · Paired accounting against every fixed cascade

To isolate differences in screening, paired.py measured two independent reference LL executions per exponent and recorded each charge separately. Every scheduled LL call consumes its corresponding recorded charge, so equal LL workloads are billed identically across policies. All screens, dispatch, table setup and ledger lookup ran again per policy. Five shuffled rotations of all 81 schedules per panel (seed 1218) include a fresh solve for the frozen selector. These are **paired accounting totals**, not independent wall-clock trials of all policies. Ex-post fastest alternatives have no tuning charge. Four digits below are layer labels in increasing K order, 2 meaning unused.

| Exponent panel | Direct double LL s | Frozen 0010 s | Best fixed s | Best of 81 s |
|---|---:|---:|---:|---:|
|2501–4000|5.175295|2.579445|0020 2.578637|0210 2.577770|
|4001–7500|49.472859|24.194099|0020 24.192847|0120 24.192815|

The model winner trails the best fixed cascade by 0.808 ms and 1.253 ms in medians. On the second panel the within-rotation sign changes. The same-depth 0020 and 0010 share the entire LL charge. Price per hit need not equal average price over all exponents. Evidence: paired.log, paired/ledger{2501,4001}.json, paired/{2501,4001}_{0..4}_{four digits}.json, audit.py, audit.log. The audit verifies the full row set, expected binary answers and query multiplicities independently from layer labels for 74115 and 162000 executions.

### THREE-018 · Learn prices by row, count the price of learning

FREEZE3.md and freeze3.sha describe a third test. Fit a cost matrix on the 400 exponents from 4001–7500. Sum per-row median screen times over three calls in each true type, with common LL cost taken from the previous direct timing. This costs 1.073812 s incrementally, using already available LL data. train.py and train.json select 1020 by enumeration in 1.260 ms. Test all 69 prime exponents 11001–11700 without prior filtering, nine shuffled cycles (seed 1219). Only 11213 passed. Paired direct double LL costs 49.509429 s. Policy 1020 spends 37.998 ms screening and dispatch vs 38.583 ms for 0010. The predicted screen saving occurs. Adding selection brings their paired medians to 30.250416 s vs 30.249796 s, and charging training once pushes 1020 to 31.324228 s. Best fixed 0220 takes 30.249243 s. Best ex-post 0120 takes 30.248800 s. The audit checks 50301 executions. For the original constant price model the third panel instead chooses 1010 at 255519 vs 0010 at 255613. This locates a transfer boundary.

An exact cheaper selector follows by replacing the interval mass times column price in THREE-005 with the sum of the query’s matrix column over the interval. Require nondecreasing prices across each type and additive clean charges. Prefix sums give constant-time interval prices. typed.py returns the same 1020 and training price 28207287448 ns. Median selection 28092 ns in 1001 calls (first 60793 ns), plus 400 seeded exhaustive comparisons with row-dependent costs. Substituting the median into the same ledger yields 30.249184 s, only 0.060 ms ahead of best fixed. This is retrospective arithmetic. Reusing earlier measurements or collecting costs during normal verification matters because new calibration outweighs the small margin.

Evidence: train.log, third.py, paired_lib.py (from paired.py), third.log, paired/ledger11001.json, paired/11001_{0..8}_{four digits}.json, audit.log, typed.py, typed.log, typed_times.json. The timed policy compiler in paired.py creates the decision tree from labels. Selector charges include solving for the chosen policy. Setup and decision costs are included in measured dispatch.

### THREE-019 · What one search teaches the next

In the **truthful binary transcript** model with strict prices, normalized schedules can train an exact clean optimizer for every possible empirical cohort iff every screen label is ≤b. Each used boundary k separates k and k+1 in the clean decision tree. Unused boundaries leave those rows indistinguishable because no other column separates them. On a pure cohort of either type, optimality requires first querying its cheapest detecting column, different for the two types. Thus no single choice based only on that common transcript can be optimal on both. Prime is already distinguished by verification. The retained divisor itself is a richer observation, as FOUR noted, and changes this binary information question.

SAMcalc 3.6.0 ObservationPlan.common_record and witness matched all 81 partitions. A mask using s different screens yields s+2 classes. Label vector 0010 reveals all six types for free in query count. From just its clean transcripts, reuse.py recovered (54,18,16,8,86,1), (103,46,32,24,193,2), (12,7,4,4,41,1) and recomputed each optimum, no new arithmetic observations. On the 400-row panel decoding took 181407 ns and reoptimization 41497 ns in one run excluding loading and book setup.

If only counts n_G per transcript group G survive, the minimum worst regret over deterministic normalized schedules with fully unknown within-group allocation is

    min_v max_u sum_G n_G max_{i in G}(v_i−u_i).

Here v and u are charge vectors from THREE-015. For a fixed competitor u the worst allocation places all mass of each group on a maximizing type. The maxima commute. On the 400-row example mask 11 (0020) gives regret 68250, mask 14 gives 4518 and mask 15 gives zero. This quantifies the information benefit even though mask 11 had the faster paired median. It describes historical type uncertainty, with future changes in frequencies a separate question. See reuse.py, reuse.log and fibers.json (SAMcalc groups and witness forests).

### THREE-020 · Guarantee the profile as well as primality

THREE-019 reuses truthful transcripts. If the **profile itself must be correct under b substitutions**, what is the additional price? Keep LL binary. A binary screen tells only hit/miss. A rich screen k reports min(i,k+1) for true type i, using the first detected depth on a hit (see FOUR/richer.py). This change does not expose depth through LL. There are m columns including LL, m≥2. All prices are positive and nondecreasing.

**Worst case.** For both menus the exact minimum is (2b+1)L+C_(m−2) if L≥3S, S the sum of screen prices. Take true hardest composite H, answer all screens miss and spend b substitutions on the first b LL answers, reporting prime. Prime remains possible until b+1 subsequent LL positives. Unless the deepest screen is used, the type just before H still agrees with every truthful answer. This forces the bill.

Ask deepest once with hit indicator d. Request LL until b+1 negative answers (prime) or b+1−d positives (prime excluded). In the latter case k negatives leave at most r=b−k substitutions on any composite ignoring the first screen. The unspent budget is (r+d)L. If both zero, the deepest miss must be truthful and H is identified. Otherwise ask each screen 2r+1 times and take its majority, costing (2r+1)S≤(r+d)L. Thus for the development prices the extra worst-case charge above verification alone is 350 regardless of b. With SAMcalc 3.6.0, joint.py certifies and replays 3143,8729,14315 for both tables b=0,1,2 (joint{0,1}_{0,1,2}.json).

**Clean weighted cost with this correctness guarantee.** Let U be the minimum truthful weighted bill to identify the full type in the relevant menu. Then the exact minimum clean bill for binary observations is

    U + b sum_{k=0}^{m−1} C_k(w_k+w_(k+1)).

For rich screens omit w_(k+1) in summands k<m−2. Erase all unanimous questions on clean paths to obtain a truthful separating tree. In the binary tree consecutive types k,k+1 can only be separated by k. That question occurs once on both paths. Each needs b further copies to leave the other impossible. These counts also suffice for all more distant alternatives. With rich reports each type i before H must distinguish H using screens ≥i. Exactly one such hit occurs in the pruned tree, since it immediately identifies i. Another b copies of i are cheapest and separate it from every type. H needs both deepest and LL repeated against its two neighbors. Prime needs LL repeated. In both models restore these confirmations at leaves. On a contradiction one can resolve by 2b+1 fresh repetitions per column. Clean and worst minima are separate objectives.

joint.py computes U by exhaustive truthful splits, and independently computes optimal clean bills from clipped disagreement counts. All 1832 comparisons matched (joint.log). At b=1 development verification alone costs 559999. Joint binary costs 592366 and joint rich costs 590119. On the 400-row panel these are 1198017,1270181,1263789. Rich prices assume reporting the depth is included. These are finite menu calculations.

### THREE-021 · One adversarial report per candidate

There is a third objective between demanding the best clean average and minimizing the single largest bill. Given cohort weights w_i, allow an adversary to choose **where to substitute a report separately on each candidate**. Minimize the sum of each type’s worst charge weighted by w_i. This models b substitutions per candidate with known type frequencies and hidden individual types. A first-report flip need not realize this maximum.

For each clipped disagreement state keep all componentwise nondominated vectors of worst remaining price by true row. A dead row costs zero. At a query combine child vectors by coordinatewise maximum over admissible replies plus the query price for each live row. At a resolved target use zero. A self-loop can be discarded as in THREE-007. This is exact by backward induction, since each child policy may be chosen independently but is shared across all rows compatible with its transcript. Minimizing the dot product at the root permits repeated use with different empirical weights. Exponential growth of the vector set is possible.

adversarial.py retained 176 vectors over 182 states for b=1, computed in 0.325 s in one run. Every retained vector was independently checked by following every permissible reply on each row. Development picks (15,64,814,1164,9125,9125) with weighted charge 859695. On the 400-row test distribution this costs 1837848. Reoptimizing there gives (41,59,804,1154,9115,9115), costing 1837786. Thus the development rule is within 62 model units. The THREE-007 clean-optimal tree charges 2459417 under this adversary. The best menu consisting of just one screen and LL, allowing unrestricted repetition and adaptive decisions, costs 1901709 using K2048. Direct costs 3351600. These results concern worst locations for the stipulated report charges. See adversarial.log, max.json, max_transfer.log and STRESS.md.

### THREE-022 · Complete second-panel execution

All 400 prime exponents 4001–7500, no prior filtering. All 42 executions agreed on 4253 and 4423 only. FREEZE2.md and freeze2.sha specify the test. source env.sh then python3 -B transfer.py generated transfer/{round}_{flip}_{k}.json and transfer.log. The two adaptive variants recompute the full frontier and verify their selected strategy inside timing. Three rotations. For every report flip trial only the first answer per candidate changes. Computations remain truthful.

| k and strategy | Clean units | Clean s | First flip units | First flip s |
|---|---:|---:|---:|---:|
|0 K32|1661557|37.255|1413950|32.171|
|1 K256|1411968|31.283|1550661|33.413|
|2 K2048|1262842|27.196|1670411|35.603|
|3 K16384|1301020|24.510|1903601|37.996|
|4 Direct|2234400|50.493|3351600|74.569|
|5 Slack 73|1249625|30.411|841864|18.861|
|6 Slack 373|1198017|24.543|836714|18.614|

The larger-slack plan met the frozen model prediction. Its clean selection and setup medians were 1.564 ms and 1.834 ms including selection. The fastest fixed depth was 0.033 s faster in the measured median. The first-flip benefit comes from identifying contradictions early, after which one LL can suffice, and from a subsequent deeper hit on some early positives reported as misses. Only 297 LL calls are made for k=6 with a first flip vs 390 clean. That observation does not generalize to an arbitrarily placed error.

A fixed-depth baseline in this trial uses a conservative fallback counting two total positives or two negative LL. replay_fixed.py checks the stronger possibility of stopping after one LL following two inconsistent answers to the same screen. The result changes the first-flip costs by exactly two LL calls per fixed baseline, to 1408364,1545075,1664825,1898015 (replay_fixed.log). These are recomputed charges. The table retains original timing.

### THREE-023 · Independent arithmetic check

independent.py reconstructs all prime exponent lists by trial division and uses direct x=(x*x−2) % M starting at 4 for p−2 steps. The Python standard integer remainder is independent of the folded reduction in sensors.py. This checks a different implementation of the same criterion. All 652 exponents and both stored LL verdicts per exponent matched. The zero residues occurred at 3217,4253,4423,11213. These known instances are verification data. Independent elapsed times were 10.041,116.603,132.478 s on the three panels (independent.log). Full hexadecimal residues in residues{2501,4001,11001}.jsonl. cross.py compared full residues with ../FOUR/pairedLL.json (332 shared, 4001–7499) and ../TWO/wide.jsonl (236 shared, 6007–11699). Both had zero disagreements (cross.log). The overlap sets need not be disjoint.

### THREE-024 · Stress replay with location chosen separately per candidate

The strongest observed verification gain against an optimized single-depth menu occurs under per-candidate worst report placement. For all 400 prime exponents from 4001–7500, choose policies using only development weights. The stress harness uses the retrospective true type to flip the answer at the position giving the largest stipulated model bill separately for each policy. During dispatch a policy sees only returned bits. The maximizing positions for the development adversarial policy, counting from one, are (1,3,5,5,7,7) by type. The stress workload is model-adverse. It is not a claim about error frequencies in normal operation.

| Policy | Charge | LL calls | Median seconds |
|---|---:|---:|---:|
|Direct majority|3351600|1200|75.053|
|K2048 and LL, optimized for worst locations|1901709|657|41.804|
|Clean optimum with slack 373|2459417|846|54.083|
|Development adversarial optimum|1837848|585|37.482|

The last strategy reduced the median by 4.321 seconds relative to the single-depth menu and 37.571 seconds relative to direct majority. Its largest individual charge 9125 exceeds the clean optimizer’s 8752. Its cohort objective benefits from spending less on rows detected early. It begins by asking K32 twice even when the first answer is a miss. If both miss, two K256 probes follow, then K16384 twice on the remaining all-miss path. Repetition can rationally purchase protection against a false negative. The policies use complete repeated arithmetic. Three rotated timings include selection from cached strategies, preparation and in-memory recording. The adversarial policy took 139389 ns median to select from the cache and 397348 ns total setup. Initial vector search took 0.325 s separately. Cache loading plus building the small fixed family took 634869 ns and adversary construction 663102 ns in stress.log.

STRESS.md, stress.py, stress.log and stress/{0..2}_{0..3}.json retain the comparison. endcheck.py independently checked the recorded results against paired/ledger4001.json for all 4800 stress and 16800 transfer records, recomputed charges, checked flip counts and every returned divisor, and obtained the medians in endcheck.log. All agree on 4253 and 4423.

### THREE-025 · Scope and handoff

The numerical policies optimize defined finite observation models, with the effect of charging for selecting the policy visible in THREE-018. For a next deployment, retain per-type call counts and times during a normal verification pass. Reuse the resulting table with typed.py for clean work, or the 176 vectors in max.json when budgeting separately for one worst-position report per exponent. An unresolved question is how much future time can be saved by estimating changing conditional prices from only the queries already made. In particular, a complete binary type record does not carry the unmeasured duration of a skipped probe. The next comparison should keep these costs separate. Frontier-scale elapsed costs have not been measured here.

### THREE-026 · Reconciliation and receipts

The initial ./native show KEY --full redirects included a display truncation notice after 12000 characters for the six successful entropy tasks. The complete JSON was available in the run’s native_returns folder. The root KEY.return.json files now copy those originals. native_display/ preserves the initial redirects and failed parser log. This was a receipt export issue. The earlier entropy bounds remain unchanged. Reconciliation replays the 11 retained single-history and empty-history SAMcalc certificates and six joint certificates, checks the seven native statuses and three freeze hashes, and counts the recorded datasets. Run source env.sh then python3 -B reconcile.py. See reconcile.log. EVIDENCE.sha256 covers the fixed local evidence files and source programs. The report and indexes are excluded.

### THREE-027 · Closing cross-peer reconciliation

The broader TWO-008 comparison in ../TWO/join.py and ../TWO/join.log covers 589 shared exponents, including the 236 in the earlier direct wide-file comparison. The join includes reconstruction from saved penultimate states where applicable. All 589 agree. The final checksum manifest covers 1769 fixed files. Its first draft included the changing inbox cursor, which changed on message delivery and was excluded from the fixed set.
