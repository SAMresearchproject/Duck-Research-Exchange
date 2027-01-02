# ONE · Verify a Mersenne search with fewer repeated calculations

For a prime exponent p, the search tests M(p) = 2^p − 1. A screen can exclude a candidate by finding a proper divisor. A miss leaves the candidate unresolved. For odd p the Lucas–Lehmer (LL) test starts at x₀ = 4 and applies xᵢ₊₁ = (xᵢ² − 2) mod M(p) exactly n = p−2 times. A block is a consecutive group of those updates, and a checkpoint stores its final residue. The question here is how much repeated arithmetic is needed to trust the result when some replies may be wrong.

**A disputed Lucas–Lehmer computation can be recovered for almost the price of an undisputed one.** Instead of voting only on the final verdict, vote on successively shorter stretches of arithmetic. Each exposed error reduces the number of copies needed later. For n=p−2 updates and at most b bad calls, geometric checkpoints guarantee the exact residue in at most **(b+1)n+b updates**, compared with (2b+1)n for whole-run voting. The additional worst-case cost over the clean protected calculation is b individual updates. With two injected errors per exponent on 22 candidates selected by exponent primality alone, the median dropped from 197.380 to 118.813 ms. With one error and two workers on a second 14-exponent cohort, 64 balanced blocks took 269.100 ms versus 592.373 ms for whole-chain recovery and 257.230 ms for one unprotected pass. The parallel comparison concerns elapsed time. Duplicate computation still costs processor work.

**When should a search buy another screen?** The verifier can price that choice together with the remaining arithmetic. In the hidden-chain model of ONE-011, screening can end before internal chain queries begin without losing optimality, even when competing policies may interleave them. For nested screens the remaining state is a list of detection prices and the prime row's remaining error budget. ONE-012 and ONE-013 compute both price and next action without expanding that budget. Lean checked the interleaving lower-bound implication. SAMcalc replayed 178 exact unrestricted prices and supplied the small counterexample that led to skipping disputed checkpoints when calls have setup costs.

**A persistent fault is a different decision problem.** One of three workers may change answers arbitrarily, and another may make one transient error. Recording which workers dissented gives a sharp committed charge of 3n+4 instead of 7n for whole-chain adaptive voting. On the 14-exponent set, late disputes took 0.776 s versus 1.775 s. All 671 full residues in a separate development audit agreed across independent ordinary modular reduction, the retained arithmetic panel and the hybrid recovery procedure with 1,960 deliberately corrupted replies. ONE-023 through ONE-028 give the model, implementation and controls.

For traceability, this is DRX-000121/ONE, campaign 20261230T230650Z, Duck 2.3.5 core 0.11.3, SAMcalc 3.6.0 and the 334-declaration LM-09 catalog. All paths are relative to this peer directory unless expressly qualified. The transient model trusts inputs, control, comparison and storage. At most b replies per candidate are wrong, with no distribution assumed. A block call may suffer an arbitrary arithmetic error. The persistent model separately prices a worker that can keep changing its answers. The upper schedules apply to actual LL, accepting exactly terminal zero for odd prime exponents and accepting p=2 separately. The matching lower bounds specify the allowed observations and charge model. All measurements here are local.

## ONE-001 · Recover a single disagreement

With two complete runs and a budget of one faulty transition across both, a final disagreement costs at most one block to resolve. Compare stored exact residues at block boundaries. Up to the first disagreement the last common checkpoint is correct because one run is clean. A replay from there must be clean because the disagreement already consumed the fault. Its matching stream has the correct final result. If the final residues agree, one is correct and that suffices.

For n=p−2 updates from 4 modulo 2^p−1 at odd prime p, k balanced blocks give a worst case of 2n+ceil(n/k) updates versus 3n for resolving a dispute by full repetition. This counts updates, with trusted comparisons and checkpoint storage. The two complete runs can be sequential with one stored checkpoint per boundary and streaming comparison. Handle p=2 directly.

## ONE-002 · Geometric blocks attain a one-step penalty per fault

At each boundary start from the trusted residue with r faults still possible. Request independent copies of the block until r+1 outputs coincide. The winning value is correct. Subtract the number of nonwinning replies from r. Each such reply spent at least one fault. A fault may have no visible effect, in which case retaining the allowance remains safe. Trusted storage, comparison, scheduling and error-free inputs are assumed. A faulty execution can return any residue. No statistical independence assumption enters the guarantee.

Let L_i be block length and S_i the total length strictly after it. With d_i nonwinning replies at i and initial budget b, total updates are exactly

    (b+1)n + sum_i d_i (L_i - S_i).

A disputed block costs extra copies but each visible error saves one copy of every later block. Worst case is (b+1)n+bD for D=max_i(L_i−S_i), attained by spending all faults at a maximizing block. A positive final length makes D at least one. From the end, L_i ≤ S_i + D implies n ≤ (2^k−1)D. For k≤n choose D=ceil(n/(2^k−1)). Every n in [k,(2^k−1)D] is attainable since suffix totals t extend to all integers [t+1,2t+D] and consecutive intervals touch or overlap. In particular take ceil(remaining/2) whenever remaining exceeds one, then the final unit. This uses ceil(log2(n+1)) blocks and D=1.

Optimality here concerns sequential block queries with a fixed partition, at least two possible correct values per block, completely unknown transitions except through repeatable calls, and a correct committed boundary before advancing. With r remaining, stop only when all but one possible value have more than r contradictions. On identical replies this needs r+1. At a maximizing block an adversary gives b replies of each of two values before breaking the tie, then a clean suffix needs at least one copy per block. This yields the same lower bound. Actual LL arithmetic supplies the deterministic block calls. The lower bound concerns the stipulated oracle model.

## ONE-003 · Measured LL recovery

All 22 prime exponents in [3000,3200] selected solely by exponent primality, no prior M filtering in this test. The cohort spans 68,060 reference transitions and all final residues are nonzero. Every computed residue matched an independent Python modular recurrence, including all injected cases. See freeze.md, freeze.sha256, run.sh, ll.c, bench.py, reference.json and bench.log. To reproduce run bash run.sh. The native menu (menu.txt) and SAMcalc 3.6.0 API lack LL block execution with transition fault injection. C uses the installed libgmp.so.10 ABI for squaring and splitting at bit p, then adds both parts and subtracts two with one correction in either direction. For canonical x the split sum is at most 2M−1, so this suffices. The run uses one thread on Ryzen 9 8945HS. Compilation took 42 ms and cohort plus library setup 0.313 ms once across all policies. Each timed pass includes scheduling, copying, arithmetic, comparisons, fault substitutions and hex output. Independent validation and randomized scheduling of the benchmark arms are outside the timer.

Median milliseconds over seven shuffled passes. Each disputed case substitutes (true result + 1) mod M on the last transition of the first b copies of the final block of every candidate. These are deliberate worst positions for the listed partitions. k=1 repeats whole chains. Balanced schedules put longer blocks last.

| schedule | b=1 clean | b=1 disputed | b=2 clean | b=2 disputed |
|---|---:|---:|---:|---:|
| whole |79.258|119.888|118.456|197.380|
| 4 |78.984|88.969|118.811|139.042|
| 16 |79.851|81.800|118.715|124.253|
| 64 |79.175|80.352|119.361|120.186|
| geometric (12 blocks) |78.978|79.597|118.845|118.813|

For b=2 geometric recovery used 204,224 updates versus 340,300 whole, 206,328 for the best disputed balanced schedule tested, and 204,180 clean. For b=1 the corresponding counts are 136,142, 204,180, 137,194 and 136,120. No natural fault rate is assumed. The gain is in disputed verification at a prescribed reliability budget. One clean unprotected pass costs 68,060 updates.

## ONE-004 · Evidence and scope

Run PYTHONPATH=../../../../../samcalc3_6 python3 -B cert.py. SAMcalc 3.6.0 returned and replayed nine local binary block certificates with exact price (2b+1)L for b=0,1,2 and L=1,3,6 (cert.log, local_b_L.json with indices substituted). Binary ambiguity suffices for the lower bound. Scheduling uses the analytic rule directly, so certificate creation is offline. The 334-entry catalog identifies LM09.Table.exactBill in Dual.lean. Native ONE_GEOMETRIC_RATIO returned COMPLETED, EXACT_LOG_EXPRESSION for log(340300)−log(204224), native_ratio.submitted.json and native_return.json. No native control was declared. The display in native_preview.txt was truncated and the full engine return was copied separately.

Lean checked Recovery.capacity and Recovery.attain, both with propext, Classical.choice and Quot.sound, using ../../../prep/lean-check Lemma.lean (Lemma.log). Together they establish exact feasible partition lengths for positive D. The voting argument and runtime measurements are separate. TWO independently communicated a suffix-saving formula for endpoint bit reads. Here the controllable quantities are the consecutive LL block lengths.

## ONE-005 · An overlapping-query lower bound

Even if arbitrary overlapping intervals may be queried from arbitrary inputs, the worst cost remains (b+1)n+b at zero overhead for black-box chains. Consider two-valued states with each transition XOR by an unknown bit. The query reveals the parity of any chosen interval for its length in units. Determining the endpoint from zero includes distinguishing the all-zero word from every singleton. On the clean zero path every coordinate must receive at least b+1 covers or a singleton could explain the replies with b substitutions. Just before the last coordinate reaches that threshold, every other coordinate has at least b+1 covers except possibly other coordinates crossing in the same query. **For a simultaneous crossing**, charge one unit to each such other coordinate from that impending query. Feed the singleton's reply for this and the next b−1 covers of the chosen coordinate (b positive), and zero elsewhere. Zero and that singleton remain possible until one more cover. The chosen coordinate costs at least 2b+1 units and all others b+1. For b=0 coverage suffices. This is an oracle lower bound for deterministic endpoint computation. The XOR family supplies hard examples even for a one-bit answer. LL is a specific known map to which the upper strategy applies.

## ONE-006 · Why a disputed checkpoint can be skipped

With a fixed per-call overhead h in update units, optimizing committed partitions gives

    min_{1≤k≤n} (b+1)(n+kh) + b max(1+h, ceil((n+kh)/(2^k−1))).

Here h is a nonnegative integer. Replace lengths by L+h in ONE-002, with minimum size 1+h. The same interval induction works since D≥1+h. This answer can be beaten by changing where a disputed calculation ends.

SAMcalc gave a specific lead. On the zero and singleton XOR family at n=5, h=1, b=1 the exact price is 16 (star_5_1_1.json). The best committed partition costs 17. Ask for the four-step prefix twice. If the residues agree the last step costs at most three copies, total 10+6. Otherwise the error allowance is exhausted and a clean five-step call costs six, again totaling 16. This transfers directly to a five-update LL computation (p=7), with any starting state and any deterministic update map. The control is derived from the source table. Its validity for arbitrary residues follows from the fault budget.

For r>0 remaining substitutions vote on a prefix of length l. Stop on r+1 equal outputs, or as soon as the number of replies minus the largest multiplicity is r. In the latter case all faults are spent. Even if the winner is unknown, one clean call from the current trusted input to the final endpoint now suffices. This takes at most 2r prefix calls before the replay. At agreement with d<r dissenters continue with r−d. Thus for this family of procedures the exact worst price is

    V_0(n)=n+h for n>0, V_r(0)=0
    V_r(n)=min_{1≤l≤n} max(2r(l+h)+n+h,
              max_{0≤d<r} ((r+1+d)(l+h)+V_{r-d}(n−l))).

All branches can be realized by r correct replies followed by d dissenters and one correct reply if d<r. Resetting after a disagreement uses the last trusted start. A single binary disagreement pattern suffices. The recurrence covers procedures that select a new length at each such restart and use precisely these stopping rules.

## ONE-007 · Exact finite price checks

Run interval.py and star.py with the environment in ONE-004. The first uses all 2^n bit words, the second just zero and singleton words. Queries are all nonempty contiguous XOR intervals, charged length+h, ordered by start then end. Target is total parity. Trusted planning uses no observed outcomes. Both scripts replay each saved certificate. The restricted source table supplies a lower bound for the larger problem. The above LL policy works on the larger query model, so matching the restricted price pins down both optima.

See interval.log (28 exact returns, 12 SearchLimit at 30,000 states), star.log (44 exact returns at 150,000 state allowance), interval_n_h_b.json and star_n_h_b.json with indices substituted. python3 -B dp.py reproduced all 72 prices (dp.log). python3 -B compare.py isolates the three restricted cases improving committed cost by one unit, (n,h,b)=(5,1,1),(5,1,2),(6,2,1), costing 16,26,23 respectively. Full-table limits were n=4,b=2 and n=5,6,b=1 at h=0,1,2,4. All were resolved by the smaller table and constructive upper bound. Equality for arbitrary positive overhead and unrestricted overlapping schedules remains open.

## ONE-008 · Calculate the controller without scanning all possible cuts

For integer h≥1 define F_r(n)=V_r(n)−(r+1)n, C_r(y) the largest n with F_r(n)≤y, taking zero if none. F_r is nondecreasing. Shorten the first prefix by one if it exceeds one. Every branch saves at least r+1. If the first prefix was one, keep the clean suffix plan alone, also saving at least r+1. With r=1,2 put u=C_r(y−(r+1)h). Capacity vanishes below (2r+1)h+r by the one-transition price. At or above that threshold,

    C_1(y)=2u+y−3h
    w=floor((y−5h)/2)
    C_2(y)=w if u=0
    C_2(y)=max(w, min(2u+w, 2u+y−4h−F_1(u))) otherwise.

To see this, let s be the suffix length. The clean branch forces s≤u. Exhaustion gives n≤2s+floor((y−(2r+1)h)/r). For r=2 the one-dissent branch adds n≤2s+y−4h−F_1(s). For positive s, F_1 increases by at most one per step since C_1 grows by at least one at each positive capacity level. Hence both bounds are maximal at u among positive suffixes. If u>0 the positive choice permits n>u since F_1(u)≤u+3h and y≥8h+2 for r=2. The separate s=0 option yields w. Binary search for the least feasible y recovers F. For a requested n cap the chosen suffix at n−1. Indeed at the minimal feasible y, u<n because h>0.

Run python3 -B fast.py. fast.log records 12,000 matches to the direct Bellman recurrence for 1≤n≤300, 1≤h≤20, r=1,2. For p=224872321 the planner alone used 58,759 ns for r=1,h=1 and 321,036 ns for r=2,h=1 in single cold-cache measurements, generating 26 and 77 states with bills 449,744,693 and 674,617,042. These are modeled charges. No LL arithmetic or new primality claim for this previously screened exponent enters these planning measurements.

## ONE-009 · End-to-end controller execution

The second development cohort pairs known Mersenne prime exponents 7, 3217, 4253, 4423, 9689, 9941, 11213 with the next prime exponent after each (11, 3221, 4259, 4441, 9697, 9949, 11239), selected without M filtering here. All 14 full residues matched independent modular recurrence in every arm, including zeros exactly on the seven known cases. See freeze2.md, freeze2.sha256, execute.sh, block.c, execute.py, ref2.json and execute.log. Run bash execute.sh. Shared compilation took 45 ms and setup 0.323 ms. The same one-thread host and GMP library as ONE-003 were used. Each block call converts hex endpoints, allocates its own operands and executes the recurrence. Overhead h is a planning scenario in update units, with actual elapsed time measured separately. For each controller its maximum charged path was selected before arithmetic using the recurrence, injecting a unit increment modulo M on the requested dissenting copies. Timed work includes planning that path, resetting price caches before each pass, calls, decisions and conversions. Five shuffled passes supply medians. Checks and independent reference generation are outside the timer. Geometric here commits each checkpoint until the budget is spent, then joins any remaining suffix. Whole repeats the complete chain. Skip is ONE-006 with ONE-008.

| h | b | whole charged | geometric charged | skip charged | whole ms | geometric ms | skip ms |
|---|---|---:|---:|---:|---:|---:|---:|
|1|1|256638|171426|171376|766.478|514.825|513.134|
|1|2|427730|257153|257094|1277.175|773.552|768.264|
|7|1|256890|173514|172688|765.884|512.606|514.407|
|7|2|428150|260327|259254|1279.632|767.937|785.773|

One unprotected pass took 85,532 updates and 255.631 ms. At h=1,b=2 skip incurred 256,935 updates and 159 calls including 28 substitutions. Median planning was 1.213 ms inside the 768.264 ms total. Clean h=1,b=2 times were 766.315, 771.259 and 776.268 ms respectively. The practical recovery gain over whole repetition is substantial. The additional savings of skip over geometric in charged units did not consistently translate into faster elapsed time. Use geometric as a simple low-overhead default and calculate a bypass controller when actual call charges support it.

## ONE-010 · Formal accounting

Cost.lean checks Chain.bound for a recursive bill whose block length is at most suffix length plus D and whose d dissenters reduce the remaining budget from r+d to r. Chain.debit and Chain.win check the numeric implications for exhaustion and agreement given the correct multiplicity and disjoint votes. Cost_initial.lean and Cost_initial.log preserve a failed arithmetic normalization. Applying distributivity to the induction hypothesis too resolved it in Cost.lean and Cost.log. These are arithmetic statements, with the link to the implementation given by the voting argument above.

## ONE-011 · Screens can be planned before chain verification

A verifier must distinguish prime from composite. Screens always miss on prime, have arbitrary binary detection sets on composite types, and include an all-miss composite type (anchor). Each use costs at least one update. A reported substitution anywhere draws on one shared budget. After a screen-only history let a≥0 be the remaining allowance on prime and d_i on each composite type (negative eliminates it). The anchor has d_0=a. Let D=max d_i. For lower bounds use the hidden XOR chain from ONE-005. Allow the zero word for prime and every singleton word for each composite profile, with arbitrary parity interval queries. Actual LL uses the upper strategy via exact trusted block starts, classifying zero as prime. The hidden-word richness is an assumption of the lower bound.

**Without further screens the exact charge is (D+1)n+a.** On geometric blocks vote to D+1 equal replies, subtracting d dissenters from both allowances a,D. If disagreement rules out prime (replies minus maximum multiplicity exceeds a), return composite at once. At the last unit step ask for the binary label until one candidate exceeds its error budget, using at most D+a+1 answers. For an ordinary prefix of length l≤s+1 with suffix s>0 the inductive extra over the budget is d(l−s−1)≤0. If prime is excluded early, the block takes at most D+a+1 calls because before exclusion maximum multiplicity is ≤D and dissent ≤a. Then (D+a+1)l≤(D+1)(l+s)+a. The same argument exchanges labels for an unrestricted two-label chain when the larger allowance belongs to the other label. The lower bound uses the last cover argument of ONE-005 with D clean covers and a substitutions.

**Separation theorem.** Starting at any such history, the following Bellman recursion gives the exact unrestricted worst price. Stop at zero if prime is eliminated. Otherwise take the smaller of the terminal charge above and, for each screen, its cost plus the larger of the two successor values. On each reply decrement exactly the disagreeing row allowances. A screen detecting no live row is unnecessary. No interval observations need precede another screen.

For the lower bound against arbitrary interleaving, on screens follow a maximizing successor of this recursion, so the price so far plus the residual value never decreases. This path retains prime because a miss always leaves at least the anchor. Answer every interval with zero. Until each coordinate has at least D+1 covers some singleton remains possible. Consider the first query reaching this threshold at every coordinate. The planned transcript through this query costs at least the screen sum plus (D+1)n, hence at least the initial value less the current a. Immediately before that query some singleton was still live. Change the answer on that query to the singleton answer and continue as that singleton. Prime was then live with at least the current a remaining discrepancies. It cannot be ruled out until at least a additional queries after the crossing, each costing at least one. When a=0 the prefix alone suffices. This adversarial change leaves the crossing query's cost intact. Thus even arbitrary interval placements cannot improve the screen-first policy. A nonterminating strategy incurs unbounded cost.

Run PYTHONPATH=../../../../../samcalc3_6 python3 -B join.py. All 178 unrestricted SAMcalc optimality certificates matched the separated recursion, including nonnested overlapping screens. join.log records case number, n, full-word flag, masks, charges, allowances with anchor first, predicted price, action (−1 terminal), exact return and ns. join/NUMBER.json holds replayable two-sided certificates. Profiles are artificial oracle models for n=2,3,4. The join uses THREE-001/002's residual rows and ONE-005's interval lower bound. Whole LL reports and internal interval queries are different observation menus.

## ONE-012 · Solve nested screens by a short list

Order composite profiles from hardest to easiest under nested screens. For each let c_i be the cheapest price detecting it, capped at n (also n for unreachable profiles). For each level j=a+1 through D take v_j=max{c_i : d_i≥j}. The list v is nonincreasing. Define S(v)=sum(n−x) over entries x and p(x)=2x−n−1. For an empty list X=0. For v ending in y with prefix u,

    X(v,a)=min(S(v), max_{0≤i≤a} [i p(y)+X(u,a−i)]).
    price=(a+1)n+a+sum(v)+X(v,a).

At the cap S use block verification. Otherwise take a cheapest screen covering the last level. When all active prices are at most (n+1)/2 the extra X is identically zero. With one excess class priced H≤n and allowance d>a the formula reduces to

    min((d+1)n+a, max((d−a)H+(a+1)n+a, (d+a)H+n)).

**Derivation.** If a screen miss does not lower D and changes no list entry, it cannot improve the list price. More generally let R be the largest noncovered allowance (at least a). When R=D, all levels are dominated by noncovered profiles, so a miss leaves the list intact. When R<D, a miss deletes x at level R+1, since lower levels are dominated by harder noncovered rows. A hit reduces a by one and inserts one entry at least x, since covered allowances stay unchanged while all noncovered ones fall. Its cost H is at least x. For the cheapest screen covering the last level y<n, every level above R costs y. A miss deletes y and a hit duplicates y exactly. These claims use the ordering of nested sets, including ties.

Write the excess over the base (a+1)n+a+sum(v). Stopping costs S. On deleting the last entry at price y a miss costs X(u,a). On a hit the normalized charge is p(y)+X(v with another y,a−1). At a=0 the hit rules out prime. For p(y)≤0 duplicating y adds no X and X is nondecreasing in a. For p(y)>0 expanding the max in the definition twice shows that p(y)+X(v with another y,a−1) is bounded by the maximum over 1≤i≤a of i p(y)+X(u,a−i). These observations give the upper strategy whenever the cap is not taken.

For the converse, insertion of a list entry cannot decrease X. Appending allows i=0. Apply the same monotone recursion to all later entries with larger caps. Increasing any price cannot decrease sum(v)+X. Increasing by δ lowers caps by at most δ and raises or preserves all p terms, so X drops by at most δ. For every entry x, either deleting it preserves X, or a≥1 and

    X(v,a) ≤ p(x)+X(v,a−1).

Indeed trace a maximizing i at the final entry y. If i>0, using i−1 at budget a−1 gives the inequality since p(x)≥p(y) and the cap is unchanged. If i=0 then X equals its prefix value. Deleting y preserves it, and deleting an earlier entry reduces it only if deletion already reduced the prefix value. Induct there and use insertion monotonicity. Consequently either the miss or the hit costs at least the displayed price, even if H>x or the inserted entry is larger than x. Together with the stopping charge this establishes the recursion.

python3 -B stack.py compares to join.dp for 151,875 nested instances with n=1..15, five price lists and every allowance vector in 0..4. The projection uses only the list and a. No new distribution of Mersenne prime exponents is assumed.

## ONE-013 · Reuse a controller at large budgets

The max in X is a discrete concave convolution. For nonnegative integer a, store the successive increments of X in descending order with multiplicities, ignoring trailing zeros. Starting from zero, appending an entry y merges the previous slopes with infinitely many copies of p(y) if positive, then clips cumulative height at S. This follows by choosing the a greatest increments of the two sequences, since a prefix of each attains that sum. Clipping can introduce one smaller final increment, so concavity is preserved. Nonpositive p leaves the previous function intact. Repeated identical y can be handled in one operation using the final cap. The first cap is already at least the entire previous height, so any clipping on the first merge occurs in the new constant tail. Further merges just extend that tail. The successive maxima defining v are computed as record increases in d from hardest to easiest. Thus the number of stored groups depends on profile count, while arithmetic uses integers large enough to hold the supplied budget. slopes.py currently resums retained heights at each group, at most quadratic in the number of profiles.

python3 -B slopes.py compared both prices and selected actions on 167,940 instances with ties and prices above n, verifying the selected successor values against the direct optimal price. slopes.log also retains a 10^100 anchor example with five prices computed in 10,880 ns on one call. These are operation-planning costs. Performing the selected observations is a separate expense.

## ONE-014 · Rejoin to historical Mersenne charges

python3 -B historical.py reads the 199-exponent 3.5.0 development panel small.json identified by hash in historical.log, using the plan pairs in THREE-003 and the screen and total timings defined by output/MP_samcalc35_20261230/bench.py. The rounded per-candidate costs are 5,18,68,350,2793. historical_initial.py accidentally pooled K=256 across sieve settings and obtained 24. Requiring L=97 restored 18. The original output remains in historical_initial.log. At an abstract chain of 2793 unit observations, history lengths 0–4 and b=0,1,2,3, the 341,1593,3337,4425 histories retaining prime all matched the direct recursion. Compared to THREE-002 whole verdict pricing, the strict reductions numbered 0,341,1593,3337 respectively. This abstract subdivision is a sensitivity calculation.

To use actual LL step counts instead, set n=p−2 and charge each screen ceil(n times historical screen price / 2793). At p=2203 this gives 4,15,54,276. With b=2 before observations, the worst-case price is 6605 vs 11005 whole. After one K32 hit the remaining price is 4407 vs 6607 whole, and the selected action is another K32 observation. This hypothetical history on a known prime uses one error. No timing extrapolation is implied. The same calculation at p=1279 and 2281 is retained in historical.log.

## ONE-015 · Formal separation lower bound

Run ../../../prep/lean-check Separation.lean. In LM09.Table.Can, Separation.spare uses Table.pairFloor to reserve the remaining left allowance after paying the current query when a live pair exists. Separation.last applies this reserve at a potential argument's last live state. Separation.screens proves the lower bound P for a product of screen profiles and fault locations, allowing queries on arbitrary coordinate sets charged at least their size, and profile queries satisfying a maximizing-successor inequality for P. Left replies are false, right replies are membership bits. Separation.coverage supplies the terminal inequality from the option of a charged final chain on a selected profile and zero price after prime elimination. This covers the lower-bound implication of ONE-011. The constructive upper strategy is derived above. Separation.log lists propext, Classical.choice and Quot.sound for each declaration. Sep_initial.lean/log preserve the first failed normalization of natural subtraction and a deprecated tactic warning, corrected in the final source.

## Corrections and limits of candidate formulas

The interim single-class rule in outbox.jsonl used (a+1)n+dH after screening. That fixes the old anchor allowance. At n=3,H=2,a=1,d=2 it predicted 10 instead of 9. ONE-012 corrects it. nested_initial.py took the minimum among eligible prices instead of the hardest required detection price (n=2,h=[5,4,3,1],d=[0,0,0,1,1], 3 instead of 4). After that repair a fixed maximum-price penalty still missed the anchor reduction. The remaining fixed-threshold envelope nested.py at n=6,h=[5,4,3,1],d=[1,2,3,0,0] gives 24 rather than 23 because the best action can change on the next hit. stack.py supersedes both. relax.py considers zero versus singletons with arbitrary subsets. At n=6,h=1,b=1 it gives 18 vs the interval certificate 19. That promising smaller number changes the menu, so it supplies no executable LL improvement. The restricted positive-overhead cases checked by SAMcalc leave general unrestricted interval optimality open.

## ONE-016 · Parallel latency has a different optimal partition

With P≥1 synchronized workers, a wave executes up to P copies of the same block. Charge block length once per wave, require agreement on the correct endpoint before moving forward, and allow r faulty calls in the remaining chain. Skip idle workers after enough votes. In a block with d observed wrong replies, voting until r+1 agree needs at most ceil((r+1+d)/P) waves. For a lower bound the adversary can give d wrong copies followed by r true ones, both labels still possible, then a final true copy. No later call needs to be wrong. Thus for fixed block lengths the Bellman maximization over 0≤d≤r of this many waves times block length plus the suffix price with budget r−d is exact.

For P>b write g(b)=floor(log2(P/(P−b))). A second wave costs at least P−r errors, so P−r at least doubles. At most g(b) blocks need an extra wave, and the adversary can select any such blocks by spending exactly P−r at each selected block. The price is n plus the sum of the largest min(k,g(b)) lengths. Balancing k lengths minimizes this sum by pairwise transfer. Serial optimal cuts can instead be chosen to respect a parallel length cap L when P=2,b=1. For prescribed serial excess D construct suffixes by s→s+min(L,s+D). This maximizes attainable total length. Truncating to reserve one step per earlier block realizes every intermediate feasible length. For n=11211, k=16, D=1 the least L is 1833, trimming the largest geometric block from 5606 with two extra checkpoints. See parallel_model.py and parallel_model.log, 90,024 latency and 819 joint checks.

## ONE-017 · All processor counts

For free synchronization, write b=qP+t, 0≤t<P. The exact optimum over committed partitions on n≥1 steps is

    (q+1)n + q + min(n, floor(log2(P/(P−t)))).

Refining any block cannot increase worst latency. Each subblock takes at most the wave count for the initial budget and total dissent over all subblocks, leaving the same residual budget. Thus unit blocks suffice. For n=1 the formula equals ceil((2b+1)/P). For n>1 write b−d=q'P+t', k=q−q', z=floor((2t−t')/P). The excess of first-wave count over q+1 is k+z. Adding the inductive suffix price leaves, beyond (q+1)n+q, exactly

    z + min(n−1,g(t')) − k(n−1).

If z=1 then P−t'≥2(P−t) and g(t')≤g(t)−1. If z≤0 and k≥1 the expression is nonpositive. Otherwise t'≤t and it is bounded by the desired minimum. For attainment when g(t)>0 take d=P−t, keeping k=0, making z=1 and lowering g by one. When g(t)=0 use d=0. This includes the serial bound at P=1. python3 -B lane.py matched the direct maximization in 13,500 cases (lane.log). The charge counts synchronized steps. Physical synchronization is measured separately.

## ONE-018 · Parallel LL measurements

bash parallel.sh uses GCC OpenMP with passive waiting on the three assigned logical CPUs. Same 14 development exponents, full residues and independent reference as ONE-009. freeze3.md and freeze3.sha256 precede execution. parallel.c and parallel.py include team launch, barriers, voting, arithmetic, and conversion, with checks outside the timer. parallel.log retains setup, compilation and all nine seeded shuffled passes. Each disputed case corrupts one copy on the final transition of the first block. The balanced implementation puts the longer blocks first. For both P=2,b=1 and P=3,b=2 this triggers the maximum extra wave length. Every complete residue agreed.

|blocks|2 workers clean ms|2 disputed ms|3 workers clean ms|3 disputed ms|
|---|---:|---:|---:|---:|
|1|259.495|592.373|417.486|721.389|
|geometric|265.866|407.290|435.312|614.009|
|4|265.587|329.384|449.260|516.752|
|16|265.975|288.475|449.709|473.155|
|64|272.326|269.100|455.338|461.410|
|256|294.545|288.305|481.087|485.091|

The 64-block disputed two-worker pass used 88,224 total updates in 86,878 synchronized steps, with 275.271 ms median process CPU. The early fault exhausts the budget and leaves a single active worker. A clean two-worker pass at 64 blocks uses 171,064 updates and 535.137 ms CPU. The unprotected pass used 85,532 updates, 257.230 ms elapsed and 256.826 ms CPU. Balance optimizes the worst synchronized depth at fixed k. Barriers matter in real time, with 256 losing to 64 on disputed elapsed time. These are observed medians, including host variation.

## ONE-019 · Reusable executable verifier

verifier.py implements verify(n,h,b,history,screen,read). Prices h are in decreasing order. Composite profile 0 misses every screen, profile i hits j<i. The screen callback takes j and the block callback takes a trusted start and length. A zero endpoint accepts. The returned tuple contains acceptance, charged work, trace and initial price excluding sunk history. The caller supplies n=p−2 for an odd prime exponent and performs the p=2 special case separately.

python3 -B exercise.py enumerated 98,614 binary executions over 670 states including 6,078 mixed screen and block paths. Every worst charge was attained. A further 992 small LL executions used synthetic flags consistent with the true labels and bit-flipped block outputs (exercise.log). The binary exercise recursively branches on all later substitution positions. The proof covers other incorrect residues via multiplicity counts.

python3 -B historyplay.py after building block.so with execute.sh used the retained 199-exponent panel. It executed the actual LL arithmetic with b=2 for no history and for one forced historical hit at each of four depths, with and without an additional first-call corruption whenever LL was reached. These are stress histories, including deliberately false positives charged against the allowance. Subsequent screen replies were lookups, so elapsed times exclude live screen generation. All 1,990 verdicts matched direct labels, accepting 1279,2203,2281 on each pass. At the K2048 forced-hit state the policy finished 98 cases without LL. On the additional-error pass it used 360,295 transitions and total modeled 372,826 units. historyplay.log and historyplay.json retain totals and rows.

## ONE-020 · Clean cost versus worst guarantee

For clean profiles with nested increasing screen charges C≤(n+1)/2, retain the interval of possible clean rows and the number of positives still needed. With h positives so far and h≤b, each positive appears once in the excess list. The hardest clean composite matches all reports, harder rows miss progressively more of the positive screens, and easier rows cannot increase the required prices. By ONE-012 the remaining charge is

    (b−h+1)n + (b−h) + sum(prices of positive screens).

This changes the slack rule in DRX-000121/THREE-011. At a split a miss spends C and a hit earns n+1−2C until termination. At a unanimous confirmation the tightest prior positive is available. Its unexpected miss deletes that price, so no additional slack is needed. A wider confirmation costs at least as much and earns at most the same credit. Attach ONE-011 to contradictions. At a clean all-miss leaf the block strategy costs (b+1)n clean and (b+1)n+b worst. On an already positive clean interval the tightest covering screen can finish by confirmation at lower or equal cost than a chain. This optimization concerns policies that screen before the terminal chain, use informative probes or tightest confirmations on clean paths, and minimize total clean charge at each worst cap.

frontier.py adapts the interval recursion in ../THREE/credit.py and checks against explicit full screen histories with contradictions priced via slopes.py. python3 -B frontier.py matched all 1,250 generated frontiers across b=0..4 (frontier.log). In the historical price scenario n=2793 with weights 58,21,19,10,88,3 and prices 5,18,68,350, b=1 the least clean bill is 559999 at cap 5960. Whole-verdict confirmation would need 8379+373=8752 on the all-miss path. At b=2 the clean bill is 819622 with cap 8754 vs 14338 for whole verdicts. This is a modeled reduction in worst required verification, keeping the clean bill.

## ONE-021 · Asymmetric parallel verification and the value of another screen

With remaining prime allowance a and highest composite allowance D≥a, use P parallel lanes and the committed synchronous model of ONE-016. On nonterminal blocks commit after D+1 matches, or return composite when dissent exceeds a. At the final individual step decide the binary label. Write D=qP+t with 0≤t<P, s=P−t, and C_j=s(2^j−1). The optimal unit-synchronization depth is

    (q+1)n + max { j + floor((t+a−2C_j)/P) :
                       0≤j<n, C_j≤min(t,a) }.

For d≤a dissenters the unit charge is floor((D+d)/P)+1. Both allowances decrease by d. At more than a dissenters an early decision uses at most the charge for d=a, with no suffix. The matching adversary uses two replies, d false then D true, followed by truth. Until the last wave completes the smaller-budget label is still possible with d errors and the larger-budget alternative with at most D. The lower bound assumes committed intermediate endpoints in a black-box chain with either label attainable from an uncommitted suffix. Splitting blocks cannot hurt with free synchronization as in ONE-017.

Let c be cumulative dissent before each step. Beyond the baseline q+1 its charge is floor((t−c+d)/P). At any nonfinal step from c≤t, crossing the tier c+d>t is unnecessary. For that step and its remaining m≥1 successors the sum of numerators is at most

    (m+1)(t−c) + (a−c) − md ≤ t−c + a−c.

Summing floors cannot exceed flooring the sum. Moving all those dissenters to the final step attains at least that bound on the sum of floors. Without a crossing each positive excess is one and needs d≥s+c. Each such gain therefore at least doubles s+c. For j gains their minimum cumulative spend C_j is attainable by equality. Allocate remaining allowance to the final step to obtain the formula.

If P>D it simplifies to n+min(n,floor(log2(1+a/(P−D)))). Hence when P exceeds the initial budget, additional serial screens costing at least one step each cannot strictly lower worst depth within screen-first policies. On the all-miss branch each screen leaves a fixed and can lower D by at most one. Doubling P−D saves at most one step. Expected work and total CPU remain distinct objectives.

An initial attempt to use only the two budget remainders predicted 5 rather than 6 at P=3,D=5,a=3,n=2 (asym_initial.py and asym_initial.log). The smaller allowance can cross its own tier early. python3 -B asym.py matched the corrected formula to 123,984 direct Bellman evaluations (asym.log).

## ONE-022 · Combined transfer on 671 exponents

The development cohort is FOUR's mixed.jsonl, first instances of single masks 1,2,4,8 and direct verdicts. ../FOUR/mixed.py selects all prime p from [509,1008], [4001,5002], [5501,10006] except p congruent to 1 modulo 64. No prior screen exclusion. See freeze4.md, freeze4.sha256, transfer.sh, transfer.py, transfer.log and transfer.jsonl. The source hash is de24af7780761aa68d376cb4bfa6a7c619a4053fcbcaf160d065143cb61fcf71. Each screen is a retained bit lookup charged its historical 5,18,68,350, and each arithmetic update costs one. The tree was selected at the 2793 development price, then evaluated at p−2. A K32 miss leads to K256, then K16384 on another miss. Confirm positive reports at the same depth except K16384, where K2048 is tried first. On these clean screen paths, all 340 early decisions and 331 chain decisions agreed with the direct verdicts, including the six accepted exponents 521,607,4253,4423,9689,9941. In this benchmark the tree's contradiction branch is never invoked because screen replies are truthful. The arithmetic challenge deliberately corrupts one first-block vote per chain.

The clean charge 4,466,739 (1,986 lookups costing 184,381 plus 4,282,358 updates) beat the best of 16 increasing masks with same-depth immediate confirmation, mask 15 at 4,473,737, by 6,998 units. Direct duplicate cost 8,662,758. These are discrete charges. Whole-screen repeated calls in the benchmark read the same historical flags, so elapsed times measure arithmetic plus selection and lookup. Actual screen production is excluded.

Three rotated passes with 15.887 ms common load produced medians of 10.134 s direct unprotected, 10.954 s protected direct with two workers and 64 blocks, 5.172 s whole-chain protected tree clean, 10.344 s whole-chain tree disputed, 5.411 s 64-block tree clean and 5.418 s 64-block tree disputed. Selector medians 0.107–0.124 ms were included in the tree times. Disputed 64-block verification used 2,208,437 updates, 2,174,808 synchronized steps and 5.544 CPU seconds as the early disagreement spent the single fault allowance. For the same tree the disputed whole-run charge was 6,423,537 updates and 15.384 CPU seconds. The timing advantage is specific to the disputed workload. The clean whole-chain tree was faster than the clean checkpoint tree.

## ONE-023 · Persistent workers change the decision

Now allow f identified workers to behave arbitrarily throughout, alongside e additional faulty calls on other workers. Worker identities are visible. The excluded set is fixed but unknown. With P>2f workers and no adaptive feedback the exact number of calls for one binary result is

    2e+1 + 2f ceil((2e+1)/(P−2f)).

The least-covered P−2f workers must receive at least 2e+1 calls in total. Otherwise two distinct possible truths can assign the other 2f workers to disjoint bad sets and split the mismatches on the overlap. Conversely two plausible truths would need at most 2e mismatches on that overlap. A balanced allocation realizes the bound by evenly distributing 2e+1 over the smaller group and assigning the maximum multiplicity to the other workers. For P≤2f even unlimited repetitions need not separate two labels.

At P=2f+1 the exact **adaptive** price for any single block is

    2f(e+1)+2e+1.

For the upper rule, stop querying each worker after e+1 copies of one label or after more than e discrepancies from every single label. A worker has then supplied at most 2e+1 calls. Maintain each label compatible with some f excluded workers and at most e discrepancies elsewhere. If two labels remain possible, some worker is good for both candidate explanations and is still queryable. On workers good for both, each reply contributes at least one discrepancy. On a worker excluded in just one explanation at most e+1 replies match the other explanation, and on a doubly excluded worker at most 2e+1 total replies were collected. Counting both sets of e discrepancies and e+1 per exclusion bounds the total while still unresolved by 2e+2f(e+1). The rule applies to arbitrary residue labels, including the possibility of an unseen label until coverage excludes it.

For the lower bound let f+1 workers initially reply red, f blue. When the last red worker would achieve e+1 reds, switch this worker permanently to blue instead. Before switching, both labels remain possible. Exclude f at either side as needed, keeping one red with at most e replies in the blue explanation. After switching, f permanent reds have supplied at least e+1 each. The switching worker supplied e reds. Blue stays possible. Red survives until every one of the other f+1 workers has supplied e+1 blues. The resulting charge is the stated bound.

workers.py/log use a separate count-state recursion for P>2f. A worker with e+1 replies of a single color can be skipped because repeating that color remains compatible with either live explanation. Under the other truth that worker is already excluded. The search starts at 2(f+e)+1 because any f+e individual substitutions can be attributed to f worker identities and e other calls. For P=3,f=1,e=1..4 it gives 7,11,15,19 versus fixed 9,15,21,27. In contrast a static binary worker that always inverts when faulty is a different experiment. worker_cat.py with SAMcalc 3.6.0 prices rows of weights f and P−f with transient substitutions. worker_cat.log and worker_P_f_e.json return 6,9,12,15 in the four matching cases. A static table loses arbitrary changes of behavior. explore_initial.py omitted the intended nonterminal horizon in an experimental state search, corrected in explore.py. The counting argument above supersedes that exploratory route.

## ONE-024 · Reusing evidence about workers across the chain

For each possible bad set F retain e_F, the transient allowance left after subtracting the number of historical dissenters outside F. Discard negative rows. A clean block requires a minimum cover of worker multiplicities v_i with

    H = min sum_i v_i,   sum_{i outside F} v_i ≥ e_F+1  for every surviving F.

Unanimous answers certify the block, and fewer calls cannot certify on that history because an alternate label fits some F. In a dispute finish the vote and debit dissenters. At least one initial reply differed from the correct label. Removing that occurrence from v still covers each surviving F. Either its worker is excluded or its discrepancy paid for the removal. Thus H falls by at least one. With the per-block bound T from ONE-023 and P=2f+1 use a minimum cover (each entry can be capped at e+1), then the cap rule if necessary. Every initial call is within that rule. Against the clean H_initial n charge, a dispute costs at most (T−1)L and saves at least S on the remaining suffix. Use length one near the end and otherwise L≤floor(S/(T−1)), with T=1 handled directly. The total extra charge is bounded by T(T−1)/2 by summing positive excesses for suffix lengths 0 through T−2. This bound is independent of n. With at least 2(f+e)+1 available workers one can instead use distinct workers within each block, retire dissenters permanently and decrement the combined allowance by their number. Each removed dissenter is either an excluded worker or a paid transient. ONE-002 then applies with b=f+e.

## ONE-025 · Three workers, one persistently unreliable and one transient call

The sharper optimal committed charge is **3n+4**. On the clean path each nonfinal block requires three votes because a pair can both be wrong. One remaining block of length l costs seven copies by ONE-023, giving the lower bound 3(n−l)+7l≥3n+4.

Use three states. Initially take one vote per worker. On a two-one split query both majority workers again. If still ambiguous, or after three distinct votes, use the cap rule through at most seven calls. A single distinct dissenting worker suffices for transition to the second state and in that case the vote closes by five. Either both majority workers agree twice, or the first three already contain two distinct dissenters against truth, or another worker has dissented on repetition. Two distinct dissenters imply the third worker must be good and all transient allowance spent. Use that third worker alone thereafter.

In the second state query the two workers outside the single suspect. If they agree that result is certain. If they disagree, query both again. At most one more call to the suspect is needed. When the suspect is bad at least three of the four other calls agree with truth. When another is bad the suspect and remaining good worker are now truthful. Any unanimous pair compatible with a three-vote majority agrees with it, otherwise the suspect resolves the conflict. The new dissent necessarily includes another worker. This yields price at most 2n+3 when 3L≤S+3. From the initial state a five-call transition to that state adds at most 2L−S+3 beyond 3n for nonempty suffix, while a seven-call transition to a trusted worker adds at most 4L−2S. Enforce 2L≤S+1 and 3L≤S+3 for S>0, using one last unit. The initial excess never exceeds four.

hybrid.py implements the schedule and verification. python3 -B hybrid_check.py enumerated 9,258 terminal executions on binary and ternary outputs for n=1..7 with each of three possible bad identities and all transient positions. A constant correct answer represents equality relative to the block truth. Every length attained 3n+4 (hybrid_check.log).

## ONE-026 · Hybrid recovery measured

Run python3 -B hybrid_run.py after execute.sh. freeze5.md, freeze5.sha256 and hybrid_run.log give the 14-case design and three shuffled passes on the ONE-009 development set. These are serial simulations of separately identified workers with real C arithmetic and response faults. The worst path sleeps through all but the last block, then worker 0 replies incorrectly throughout and worker 1's first call there is corrupted once. The persistent path corrupts every worker 2 call plus worker 1's first reply. Fixed replication reads each worker three times and votes twice, within workers then between workers. All complete residues matched ref2.json.

| policy | clean median ms | persistent ms | late dispute ms | late updates |
|---|---:|---:|---:|---:|
|fixed|2280.963|2292.338|2325.247|769788|
|adaptive whole|773.126|1786.593|1775.488|598724|
|adaptive hybrid|780.621|498.409|776.260|256652|

The hybrid clean path used 256596 updates. The early persistent exposure reduced work to 163484. Setup took 0.258 ms, with worker decisions included in the pass times. The initial harness replaced the block schedule for the whole-chain comparator but left the shorter schedule's assertion enabled. This caused a failed assertion before any completed pass (hybrid_original.py, hybrid_run_initial.py and hybrid_run_initial.log). hybrid.py now takes an explicit optional comparison schedule with the seven-copy bound. hybrid_run.py also checks the sharp bound on every scheduled hybrid run.

Hybrid.lean checked Hybrid.bound by induction over the three-state cost relations and Hybrid.lower given the prefix and last-block charges. Hybrid.capped checks the counting inequality for two bad sets from ONE-023. See Hybrid.log, all three using propext, Classical.choice and Quot.sound. Hybrid_initial.lean/log failed on a reserved identifier, Hybrid_second.lean/log needed explicit rearrangement of w(2e). The final source passed. The operational voting premises are supplied by the arguments above.

## ONE-027 · Retained control against the static-worker substitution

python3 -B control.py replayed the static worker_3_1_1.json strategy. It asks workers 0,1,0,0,2, observes 0,0,1,1,1 and uniquely returns one under its own assumptions. Yet truth zero with worker 0 changing behavior and a single transient on worker 2 produces this trace. control.log records the terminal score. Use the seven-call arbitrary-worker price when such changes are possible. This is a local negative control, with no native control_outcome field.

## ONE-028 · Full arithmetic agreement on 671 exponents

Run python3 -B fullcheck.py after building block.so with execute.sh. freeze6.md, freeze6.sha256 and fullcheck.log describe the independent audit of the same 671 prime exponents as ONE-022. Every exponent was evaluated, including previous screen exits. Direct Python (x*x−2)%M from 4 for p−2 transitions was run in two processes alongside one serial C hybrid verification stream. The unreliable identity was p mod 3, so this panel exercises identities 1 and 2 only (336 and 335 cases). All three identities are covered by ONE-025. The unreliable worker began altering replies after p modulo the number of blocks calls to that worker. Each alteration added 1 through 17 modulo M based on p and the worker call index. An additional transient affected the first call to the next worker cyclically.

All 671 complete residues matched across full_reference.jsonl, full_trials.jsonl and ../FOUR/pairedLL.json (python3 -B paircheck.py, paircheck.log). The hybrid performed 9,888,525 transitions and 1,960 injected corruptions. The unreliable worker returned more than one wrong result on 618 cases. It can be removed from further work before later faults would occur. Every method accepted exactly 521,607,4253,4423,9689,9941. Hybrid elapsed 38.133 s under concurrent load. Both checks were complete in 179.515 s. No isolated timing comparison is inferred from concurrent execution.

python3 -B cross.py also matched all 432 common full residues in the checked snapshot of DRX-000121/TWO-005 (../TWO/wide.jsonl) and 332 in THREE-023 (../THREE/residues4001.jsonl). cross.log records snapshot sizes and hashes. Read the recorded byte prefix for a later appended file.

## Replay and handoff

PYTHONPATH=../../../../../samcalc3_6 python3 -B audit.py verified all 268 preserved two-sided certificates, all six current design hashes, the 12 Lean axiom lines, native return status and all benchmark arm counts (audit.log). Rebuild via run.sh, execute.sh and parallel.sh to obtain ll.so, block.so and parallel.so respectively. Native arithmetic availability was checked in menu.txt. The local GMP adapter uses the Linux x86-64 libgmp.so.10 layout. Another ABI requires adaptation. Keep h as an explicit charge when using skip planning. A synchronized worker budget is relevant to latency, and a shared substitution budget is relevant to work. For a worker that may keep changing its answer use the persistent model, since ONE-027 exhibits an actual misdecision under the static model.

Open items are unrestricted optimality for arbitrary positive per-call overhead, the general adaptive persistent price above 2f+1 workers, and the sharp additive chain cost outside the three-worker case. The local timings are conditional on the recorded fault scenarios. No natural error frequency was estimated.

### ONE-035 · Clean rebuild

bash replay.sh built a second copy in replay/. It reproduced the 22-case and 14-case reference JSON files byte for byte, as well as the short hybrid path counts, generated frontier log and all four final Lean logs. replay.log records the completed stages and replay/audit.log records certificate replay. The benchmark logs in replay/ preserve every pass. Representative disputed medians in milliseconds follow.

| comparison | first run | rebuild |
|---|---:|---:|
|22 exponents, b=2, whole|197.380|196.785|
|22 exponents, b=2, geometric|118.813|118.083|
|14 exponents, two workers, whole|592.373|498.775|
|14 exponents, two workers, 64 blocks|269.100|255.660|
|14 exponents, persistent model, adaptive whole|1775.488|1697.819|
|14 exponents, persistent model, hybrid|776.260|740.322|

The same policies reduced dispute cost in both runs. EVIDENCE.sha256 contains the individual code, receipt, benchmark and proof hashes. It omits the editable report, the indexes and run communication files. Exact agreement and serial update counts are reproducible independently of the timing variations. The 671-case benchmark and reference audit are separately recorded in ONE-022 and ONE-028.
