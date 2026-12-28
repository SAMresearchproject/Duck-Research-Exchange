# A test that cannot read one more value can still protect another test

**Keywords** noisy ordered search, balanced ternary, threshold drift, minimal message, weighted count, feedback, error correction, transcript capacity, Fibonacci layouts, hidden Markov sensor.

You have seven yes-or-no comparisons left. Their thresholds are exact, but one answer may be wrong. They can distinguish 12 possible values. Add a preliminary comparison whose threshold can drift seven places either way. You still have 12. Add a sharp preliminary comparison instead and you reach 22. **Use both preliminary tests together and you reach 24.** The same single wrong answer is allowed anywhere, in addition to the hidden drift.

**How the experiment works.** A rank is an integer from zero through N−1. A sharp test compares it with a fixed threshold. A drifting test with radius d can use any integer threshold within d places of its stated setting. The preliminary tests run together, with independent hidden shifts. Each later question may depend on the earlier answers. Capacity means the largest N for which the receiver always identifies the rank, even with the allowed shifts and one flipped bit anywhere in the experiment.

**Try it.** The secret is 18 among ranks 0 through 23. Both first tests ask “at least 12?” The sharp one lies. The other has drifted to 19. Both say no. Keep twice the sharp answer plus the other answer, counting yes as one. That gives zero. Ask “below this number?” at 6, 9, 11, 12, 15, 17 and 18. Seven more no answers now identify 18. To see why nine no answers can do that, run `python3 -B tag.py` with jitter.py and the supplied samcalc_v3_1.py. The receiver initially has twelve candidates with their lie still available and seven that already need it. Each question changes those two populations.

**Why keep weights?** With n sharp tests and n drifting companions at radius seven, optimal placement distinguishes 12(n+1) values. A plain count, even with a redesigned instrument and permission to ignore tests, reaches only 10n+12. A counter that adds two for a sharp yes and one for a drifting yes restores the whole gain. Its 3n+1 possible messages are the minimum for any first encoder at full capacity. The receiver examines at most 36 ranks, even when n=3^4096. See THREE-165–175 for the design, the lower bound and the exact range over which it works.

**Beyond pairs.** For any mix of q first tests the optimal population with seven sharp follow-ups can be reached with at most floor(3q/2)+1 first messages. Some inventories require every one of them. THREE-177–184 give the price of each drift radius and a way to address the bank without storing it. Run `python3 -B instant.py bank4096.json` for forty recoveries of a 4,099-trit word. The bank is simulated. The shortcut saves receiver and addressing work, while the number of physical tests still grows with the population.

**If the next instrument is unknown**, keep a list of representative reports that cover all possibilities rank by rank. The worst length with one error is exactly 2q for q≥1. With two errors it is 6q−10 for q≥3. THREE-189 gives the formula for any fixed error budget. If the next instrument is known, THREE-185–188 and THREE-190 instead find short windows that certify a design or explain why it fails.

The investigation began with how much of a string of answers SAMcalc needs to keep. With exact thresholds a count suffices. Hidden motion of the thresholds changes that conclusion. Along the way several other questions became accessible. These are the shortest routes into the record.

| Question | Entry point |
|---|---|
| How many optimal instruments can one build? | THREE-125. Three simultaneous tests and seven follow-ups identify 42 values. All three best layouts are Fibonacci tilings. Run `python3 -B tiles7.py 3 2 23 0`. |
| Can we plan for more readings than we can enumerate? | THREE-131–140. A square root of 999 controls exact threshold positions. In the two-batch plus seven model 12 trits require 501 tests. Run `python3 -B minimum.py 12`. For report-only recovery of 4337 trits run `python3 -B instrument.py reports240.json`. |
| In what order should groups be used? | THREE-143–164. Three reversals of the preferred ending with three errors. For one error a million paired groups can be ordered by a single turning point. A family of square sizes reduces to one integer square root for every k≥18. |
| What is one wrong answer worth? | THREE-108 gives the full polynomial price for each fixed error allowance in sequential search. THREE-176 bounds the first excess constant to 2.337633–2.339818. Repeated batches instead leave a wave after two logarithmic corrections (THREE-120). |
| Can a sensor be wrong most of the time? | THREE-73–96. A different error model permits long stretches of reversed answers. The next example reads every trit from a seeded run with a majority of wrong reports. |

The SAMcalc experiments use the byte-identical 3.1.0 calculator. The comparison policies, finite-state optimizers and mathematical reductions are additions in this peer folder. The receiver examples are simulations. The 11 native SLC returns are retained for offline inspection. For methods and dependencies see GUIDE.md and CAPABILITIES.md. RESULTS_INDEX.md links 309 entries, comprising 234 unconditional entries, 37 controls and 38 open or diagnostic entries. The count includes intermediate results, corrections and separate checks. Paths and commands are relative to the peer folder. The text retains earlier bounds where a later calculation sharpened them.

# An unreliable sensor can still read a long word

**Keywords** signed balance, noisy search, error correction, feedback, thresholds, balanced ternary, hidden Markov sensor, ordered comparisons, entropy, transcript capacity, unranking.

A sensor answers yes or no. Sometimes it gets stuck backwards. **Even if more than half the replies are wrong, it can reveal every one of 4096 hidden trits.** In one seeded run 7591 of 15000 reports were wrong. The receiver used only those reports and the agreed question rule. It returned exactly the original word (THREE-78). A second construction guarantees recovery through 1253 arbitrary switches in polarity, with either initial orientation, and mean error below 8·10^(−40) when switches occur independently with probability 1/10 (THREE-96). The first run had 1481 switches. These are separate results.

**Try eight possibilities.** Hide an integer from 0 to 7. Toss one fair coin to decide whether all four answers will be reversed. The ordinary posterior median asks “at most 3?” forever. Either report leaves the hidden integer uniform. Instead ask “at most 7?” once. Its report reveals the reversal. Three ordinary comparisons now finish. Run `python3 -B polarity.py` for this effect and the signed rule that automatically handles it.

**The change of direction.** Starting with one query in SAMcalc, the first question was how little of a batch of unreliable answers had to be preserved. The number of yes answers was enough for a hard error budget. Changing the order of batches mattered. Allowing a change of reading channel then made some indivisible search sizes fit their exact information limits. The next surprise came from changing the meaning of a weight. Count agreement with a prospective answer positively and reversal negatively. Even if weights change sign, cumulative totals must cross halfway. The squared imbalance at that cut pays for the collisions left after all future answers. This provides a guarantee for any given joint law of the hidden word and the error string (THREE-74). Finally, one can deliberately use a different law to design the questions and protect especially important histories.

**Three starting points.**

* A working small receiver uses `python3 -B guarded_game.py 64`. A full demonstration is in THREE-78–86, THREE-89 and THREE-91–96. The algorithms add a search policy to SAMcalc 3.1.0. The first order alone suffices.
* If the aim is to count all solutions or choose a reading, THREE-66–70 skip whole stretches of unobserved trits. One 4096-trit posterior entropy reduces to six logarithms in the live SLC. The retained native returns are readable offline.
* For a single arbitrary wrong answer and one fixed order, THREE-34–45, THREE-72,87 and THREE-97–99 derive a limiting cost, a nearly exponential convergence rate and exact finite algorithms. For switchable signed orders, THREE-57 determines the optimal comparison count for every width through fourteen. Try `python3 -B pocket.py +0-+0-0-+00-++ 16`.

The account below keeps the early approaches and their controls. The result IDs are stable even where later calculations sharpen a bound. Commands run in the peer directory. The only calculator source used for new results is the byte-identical staged version in mappings.txt. The C++17 programs and added Python methods are separate instruments.

# What does one wrong answer cost?

**Keywords** ordered search, one lie, threshold questions, limiting constant, transcript capacity, error correction, integer arithmetic, balanced ternary.

A number is hidden among 0 through 21. You can ask eight yes-or-no questions, each of the form “Is it at most this number?” One answer may be wrong. You can always find the hidden number. A twenty-third possibility would require another question.

**The limiting cost.** With r questions, each possible truth needs r+1 distinct answer strings, one honest and one for a lie at each position. Ordered questions leave additional strings unused. The unused count per truth at optimal capacity tends to a constant γ, and

    2.337633 < γ < 2.339818 (THREE-176),
    N_r = 2^r / (r+1+γ+O_η(2^(−(1−η)r))) for every η>0 (THREE-98).

At 28 questions the maximum is 8,565,632 possibilities. This is a worst-case guarantee with feedback after each answer. It follows from a compact way to store the remaining uncertainty. When only one lie is allowed, candidates still consistent with every answer form an interval. Those on either side have spent their lie. Store the size of that interval, how many candidates precede it, and how much room remains after it. That last quantity removes one search dimension.

**Try it offline.** Run python3 -B reader.py beside the retained files with Python 3.11 or later. The example hides 16, lies on question three and ends with [16]. It then checks the two affine bounds on 318,493 retained rows and encloses both final rational endpoints with SAMcalc. The short replay uses the retained finite tables. To build them from scratch see THREE-38, THREE-39 and THREE-44.

**Reading routes.** THREE-34–36 derive the algorithm. THREE-37–41 establish the limit, including the replacement argument and two-sided rate. THREE-42–45 sharpen the numerical interval with compressed tables. Earlier, wider intervals remain with their derivations. For questions asked in groups, THREE-01–07 and THREE-12–22 give fixed designs, batch order effects and exact finite search. THREE-26 and THREE-28 cover large or numerous batches; THREE-32–33 give an exact conservation law and a 91-digit example. All results concern the stated question models. The run explores computational uses without asserting historical priority.

# A count replaces a string of unreliable answers

**Keywords** ordered search, feedback, batch capacity, bounded lies, variation, integer volume, balanced ternary.

Ask twice whether a hidden number from 0 through 3 is at most 1. If the answers agree, repeat the unresolved comparison three times. If they disagree, ask all three boundaries once. One lie is harmless. Five fixed questions could distinguish only two possibilities. All the feedback needed was the number of yes answers.

This generalizes even when the number of rounds and the error allowance both grow. A batch of q ordered questions supplies q+1 possible counts. Multiply those numbers across batches and divide by the number of signed integer error patterns of total magnitude at most b. The result is asymptotically the largest searchable population when b times the sum of reciprocal count ranges tends to zero (THREE-26). For one lie, save a batch of three questions for last but put four first in the large companion-batch limit (THREE-16). The order can matter by an arbitrarily large number of candidates.

The main constructions are Python compositions with the unmodified SAMcalc 3.1.0. Start with python3 -B gap.py, then python3 -B orderlaw.py. The preceding five-question example and the two-batch algorithm are in THREE-06. THREE-07 introduces the volume V and the upper bound used below. THREE-23 records an earlier construction and its limitations. See mappings.txt for byte-identical staging and GUIDE.md for reproduction.

## THREE-26 · A direct allocation with no grouping parameter

Take R≥1 batch widths q_j≥0 and b≥0 shared arbitrary flips. Write Q_j=q_j+1. Use the offset volumes V_r(k) of THREE-07, setting them to zero for k<0. Define C_1=Q_R. At r=2 through R, with j=R−r+1, set

    T = C_(r−1) − V_(r−1)(b)
    F = Q_j − (0 if j=1 else 2b)
    C_r = max(0,F) max(0,T).

Then floor(C_R/V_R(b)) is achievable. When this is positive, each stage has positive factors. For r batches left let k_i be the current allowances in candidate order, initially all b. Maintain total weight sum V_r(k_i)≤C_r and total variation ≤2b. The last batch packs disjoint intervals as in THREE-07.

For r≥2 place successive real intervals of lengths V_r(k_i)/T starting at zero. Leave gap |k_i−k_(i−1)| before each interval after the first. They fit inside [0,Q_j]. Give each candidate the integer label x_i=floor(left endpoint). The labels are realized by repeated threshold tests as in THREE-06. At report t the new residuals are k_i−|x_i−t|, dropping negative values. Since label increments dominate absolute budget changes, residuals increase weakly up to the crossing and decrease weakly after it. Either side of the crossing can contain the peak. Thus the survivors again have variation ≤2b. The gap cost does not accumulate across prior batches.

### Why the real intervals work

Write f_k(a)=V_(r−1)(k−|a|)/V_r(k) for integer a. These are probability masses. Their quantiles move at most one slot when k increases by one. To see this, put g(s)=V_(r−1)(s). It is log-concave on nonnegative integers. Indeed the initial constant sequence and [1,2,2,…] are log-concave. Convolution preserves this here because lower triangular Toeplitz matrices of such sequences have nonnegative two-row minors (compare successive ratios), multiplication convolves the sequences and the two-row determinant expansion sums products of minors. Finite truncations suffice for every entry.

On the support of f_k, the ratio f_(k+1)(a+1)/f_k(a) is constant for a≥0. For a<0 it is proportional to g(k+a+2)/g(k+a), nonincreasing with a and at least the constant on the right. Any extra support lies to the left. Thus the shifted law crosses the original from above to below and its cumulative distribution dominates. Reflection gives the other direction. Adding the same uniform fraction in [0,1) to coupled integer quantiles yields step densities whose coupled positions differ by at most |Δk| across any change of k.

Fix t. Integrate f_(k_i)(floor(x)−t) on each candidate interval. The sum is at most one: use a common quantile and common uniform fraction for all candidates, translated by t. Membership in two intervals is impossible because their gap is at least the allowed displacement (take half-open intervals). Taking expectations gives the bound.

Replacing each integral by interval length times its left value costs at most V_(r−1)(b)/T in total. Within each interval the numerator V_(r−1)(k_i−|floor(x)−t|) rises up to t, then falls. Its total downward variation after reaching t across all intervals is at most V_(r−1)(b), since gaps ensure it cannot rise across any subsequent boundary. Positive left-sampling error on each interval is at most its downward variation divided by T, using its exact length. Multiplying by T gives child weight ≤T+V_(r−1)(b)=C_(r−1). This establishes the construction.

### Both dimensions can grow

If b≥1 and b sum_j 1/Q_j tends to zero along any sequence of schedules, then

    N ~ product Q_j / V_R(b).

The padded upper factor is at most exp(2b sum 1/Q_j). The lost gap factors have product tending to one by the same hypothesis. For the recursive deductions, V_s(b)≤(2b+1)^s by enclosing the integer ball in a box. Relative to the product of the F factors (including Q_R), the total subtractions are at most the geometric sum over s≥1 of ((2b+1)/(min Q_j−2b))^s, tending to zero. The leading population diverges by the same box bound, absorbing the floor. At b=0 the exact noiseless product is achieved directly.

## THREE-27 · What the new allocation saves

python3 -B gap_initial.py uses the coarser 2(R−r)b variation bound. python3 -B gap.py uses unimodality. Both use fast.py and SAMcalc recurrence_stream. At three batches of 160 and eight flips, gap.log records 4,007 candidates versus the earlier 261, with every count branch explored through final packing. At four batches of 1,000 and 100 flips, the grouping scan certified zero, the initial gap construction 5,408 and the new one 7,294. At four batches of 31,000 and 1,000 flips the numbers are 8,296, 1,051,115 and 1,129,177. Large rows are population guarantees only. The second numeric field after population for the large examples gives parts per million of the volume expression. No local control_outcome returned.

For R batches of q questions each, one wrong answer eventually costs a factor of **2R+1** in the number of distinguishable possibilities as q grows. Independently protecting every batch would cost a factor of 3^R. The more general factor for b wrong answers is symmetric in R and b. This emerged from asking whether SAMcalc's bounded_replies needs to examine the full reply string. The answer for worst-case design is a single count per batch. The results below are derived here without a claim of historical priority.

## THREE-06 · Count compression and exact two-batch capacity

Questions test whether the ordered truth is at most a cut. Sort cuts within a batch of size q. The truthful answers have x zeros followed by ones. A report with t zeros costs at least |x−t| flips and the sorted report attains that simultaneously for every truth. A policy for sorted reports works for arbitrary replies by counting zeros and following that branch. Conversely an adversary can always send sorted reports. This preserves worst-case identification, not the exact posterior for an arbitrary transcript. A nondecreasing assignment of x in [0,q] is implementable by differences of consecutive x values in repeated cuts. Constant tests at either end can be simulated locally with truthful answers, using at most q questions.

With p questions left and a total allowance b, retain candidates with r_i=b−|x_i−t|≥0. Each consecutive surviving pair i,j requires r_i+r_j+1 separating tests, since otherwise their Hamming balls meet. The required cut ranges are disjoint and these spacings suffice also for nonconsecutive pairs by summation. Thus the exact minimum is the sum of these gaps. For each count x its multiplicity is at most 1+floor(p/(2b+1)) by considering t=x. Scan multiplicities left to right. Each t constraint uses only the 2b+1 counts centered on t. Pad with zeros, keep only the largest total for each suffix of length 2b, and reject windows exceeding p. Identical suffixes admit identical continuations. This derives batches.py capacity(q,p,b), a finite exact optimization independent of the original number of candidates. The window cost increases when adding a candidate, justifying early exit. State count is bounded by (2+floor(p/(2b+1)))^(2b).

## THREE-07 · Shared-budget capacity in any fixed number of batches

For fixed positive R, nonnegative b and prescribed sizes q_j, let N be the largest ordered population always identifiable with feedback only between batches and at most b arbitrary flipped bits total. Then as min q_j grows,

    N ~ product_j(q_j+1) / V_R(b)
    V_r(k) = sum_j 2^j binom(r,j) binom(k,j), 0 ≤ j ≤ min(r,k).

V counts signed integer offsets of total absolute value at most k. Choose j nonzero coordinates, their signs and positive magnitudes summing to at most k by partial sums. Equivalently V_0(k)=1 and V_r(k)=sum over |d|≤k of V_{r−1}(k−|d|). SAMcalc packed_product with [1,2,…,2] truncated after degree b computes each next row. The symmetry concerns the volume factor.

**Upper bound.** Allow padded reported counts from −b through q_j+b. Each candidate and offset vector generates a path by adding each offset to its truthful count given the previous feedback. Feed the policy sorted answers at the count clipped to [0,q_j]. Clipping can only reduce the required flips. The complete padded path determines the decoded candidate and hence all truthful counts and offsets. This injection gives N V_R(b) ≤ product_j(q_j+1+2b), including policies that stop early by padding unused questions.

**Construction.** With r batches remaining give each candidate of residual allowance k weight V_r(k). In the last batch total weight ≤q+1 suffices by allocating disjoint consecutive intervals of 2k+1 counts with the truthful count at the center. Set C_1=q_R+1. Working backwards for r≥2, let m=1 at the initial stage and 2b+1 elsewhere. Put

    F = q_(R−r+1)+1 − (m−1)(2b+1)
    C_r = F (C_(r−1) − V_r(b) + 1).

Use this bound when both factors are positive throughout. Suppose weight W≤C_r in at most m consecutive runs of equal k. Set T=ceil(W/F). Within each run place up to ceil(T/V_r(k)) successive candidates at each count, filling all but possibly the last group. The number of counts used is at most ceil(W/T)+m−1 by summing ceilings. Leave 2b empty counts between runs. This fits and ensures each report reaches only one old run. At most 2b+1 new constant-allowance runs survive. For an old run of type k the total child weight at any report is bounded by

    ceil(T/V_r(k)) sum_{|d|≤k} V_(r−1)(k−|d|)
    ≤ T + V_r(k) − 1 ≤ C_(r−1).

Induction gives N≥floor(C_R/V_R(b)). For fixed b,R all subtractions are bounded constants at each stage, giving the stated limit. With separately renewed allowances, instead each batch admits only floor(q_j/(2b+1))+1 reliable blocks by THREE-01. Apply the common transcript argument recursively to the largest block, or route equal subdivisions by repeated cuts, to obtain the product exactly.

## THREE-08–09 · Reproduction and correction

Run python3 -B batches.py and python3 -B volume.py. batches.log lists b,q,p,N,multiplicities,worst second length for b=1,2, q=1..5, p=1..7 where the selected assignment uses both endpoints. Each printed design checked every raw first and second reply with SAMcalc bounded_replies. The finite replay checks achievability. Optimality follows from the window argument.

The initial volume_initial.py rounding bound failed at assert r on [20]*3,b=1. Charging only the previous volume missed simultaneous neighboring counts. The corrected volume.py charges the full current volume and packs the final intervals directly. volume.log checks the binomial identity for r=1..8, b=0..8 and traverses count branches up to final packing for 747 candidates at [20]*3,b=1, 91 at [40]*2,b=2 and 2012 at [15]*4,b=1. The last printed column is summed terminal candidate occurrences across visited branches, with singleton stops. No control_outcome was returned for local checks. Exact finite capacity for general R beyond the two-batch algorithm remains a direction for extending this construction.

# How to make unreliable threshold questions reliable for free

**Keywords** ordered search, bounded lies, erasures, batch design, list decoding, Monge partition.

Six tests ask whether a hidden number from 0 to 6 is at most 0, 1, …, 5. One answer can be wrong. Replace the tests by three copies each of “at most 2?” and “at most 5?”. Whatever the truth, its worst remaining list cannot grow. The same transformation works with any number of tests, any prior and any cost that grows when candidates are added (THREE-01). The cost comparison is against the worst allowed transcript separately for each truth.

## THREE-01 · A simultaneous guarantee

For n ordered candidates and q fixed binary threshold tests with repetitions, allow at most b flips and e marked erasures, all budgets nonnegative integers. Sort the tests by cut and mark positions D,2D,… using one-based positions and D=2b+e+1. Ask each marked test D times, dropping the remainder. A strict majority among survivors always recovers every marked answer. The full feasible list equals the block between marked cuts because every member has identical new truthful answers.

Inside any such nonempty block, all old tests separating the extreme members occupy a contiguous run of fewer than D positions, since no marked cut separates them. Erase up to e of these, leaving t≤2b varying tests. On those sorted tests every member answers a string of zeros followed by ones. Choose a report with floor(t/2) zeros followed by ones and report the common bits elsewhere. Every member differs in at most ceil(t/2)≤b places. Hence one old transcript simultaneously admits the whole new block. This gives the guarantee for any loss L(i,S) increasing weakly under inclusion at fixed truth i. No probability distribution over errors is assumed.

## THREE-02 · Exact design

Consequently optimize over partitions into K=min(n,1+floor(q/D)) nonempty intervals. Fewer blocks can be refined harmlessly and every partition is achieved by repeated boundaries. Noiseless adaptive depth r gives the same partition problem with K=min(n,2^r) by recursively bisecting the ordered block list. Thus for powers of two the built-in decision_tree already optimizes robust fixed designs for prior-weighted worst list size. Refine early terminal blocks if necessary. For arbitrary K and nonnegative rational weights w of positive total W, minimize the sum of (j−i) times mass on [i,j), divided by W. In particular a balanced posterior split need not minimize list size.

Source map in mappings.txt records the byte-identical imports and version. See samcalc_v3_1.py lines 4818–4853 and 5018–5025. Run 115 F115-174 in ../../reading/11_RESULTS_INDEX.md concerns adaptive play with lies. Here the unreliable questions are fixed before answers arrive.

### THREE-03 · Computing the partition

Let P be prefix mass, C(i,j)=(j−i)(P[j]−P[i]). For a≤b≤c≤d the difference
C(a,d)+C(b,c)−C(a,c)−C(b,d) equals (b−a)(P[d]−P[c])+(d−c)(P[b]−P[a])≥0. Adding a previous row score to each start leaves this inequality unchanged. Thus in F(t,j)=min over i<j of F(t−1,i)+C(i,j), leftmost optimal starts never decrease as j increases. A reversal would permit exchanging the two starts without increasing cost, contradicting leftmost choice. Initialize F(0,0)=0 with no other reachable endpoint. Compute only t≤j≤n−K+t to leave room for future blocks. Solve the middle endpoint first and bound each half by its minimizing start. At each recursion level adjacent search ranges share at most their boundary, so with M=n−K+1 this takes O(n+KM log(2M)) exact arithmetic operations and O(n+KM) stored values including traceback, plus output. Bit costs depend on rational sizes. Python supplies the missing arbitrary-block planner. SAMcalc evaluates the actual feasible lists and the reference tree.

### THREE-04 · Checks and a failed shortcut

Run python3 -B robust.py beside the staged import. robust.log records 836 sorted designs for n=2..5, q=0..5 and b,e independently 0 or 1. All ternary transcripts (two answers and missing) within the erasure budget were decoded by bounded_replies after removing erasures. Every new list was contained in an old one. Minimum prior-weighted worst length across designs matched plan for weights 1 through n. All nonzero binary weight vectors through length eight matched decision_tree costs at depths 0..3. The seven-number optimum is 17/7 (30 candidate evaluations), using cuts 1 and 3 tripled. The opening transformation gives another optimum by symmetry.

The first median example [5,1,1,1] agreed with the tree. In example.py and example.log weights [4,3,2,1] instead give posterior_query cut 0 with expected length (4+18)/10, while cut 1 gives exactly 2. The split nearest half the mass can leave a long list too often. Tripling cut 1 attains 2 under one lie. These offline controls returned no control_outcome.

## THREE-10 · Information cost
Under a uniform choice of the seven padded offsets for R=3,b=1, the conditional entropy of the padded transcript given the truth is ln(7) nats by injectivity. Native GEN5_ENTROPY key THREE_OFFSET, ent.json and ent.return.json returned CERTIFIED_ENTROPY at 128 bits with lower endpoint 82769863917002272380164474925826145287/42535295865117307932921825928971026432 and upper endpoint 41384931958501136190082237462913072645/21267647932558653966460912964485513216. Uniformity is an auxiliary counting distribution. The adversarial capacity argument requires no stochastic assumption.

## THREE-12 · Exact capacity for any finite batch schedule (resolves THREE-11)

Take a finite ordered sequence a of remaining allowances, with each entry in 0..b. A subsequence with weakly smaller allowances is always easier since a policy can simulate omitted positions and constant tests. For a first batch of q tests assign nondecreasing count labels x_i in 0..q. For every t=0..q pass to the ordered sequence of nonnegative a_i−|x_i−t|. All these sequences must be feasible for the remaining batches and this condition suffices by THREE-06. With no batches at most one candidate may remain. This gives an exact terminating recursion.

finite.py assigns labels from left to right, checking a child only when the new candidate belongs to it. A bad prefix cannot be repaired by adding more candidates. After assigning count x, discard earlier (y,k) with y+k<x−max(remaining allowances including the current one), as no future affected child can include it. Memoize that suffix, the index and last count. Reflection preserves feasibility. Neighboring allowances u,v require at least u+v+1 total tests even with feedback: along a common path answer separating questions against the first until its allowance is spent and then against the second. Sorted reports can also be used, splitting each count gap between the two budgets. A noiseless branch bound is product(q_j+1). These cuts and binary search give cap(qs,b). The algorithm is finite mathematically, with recursion depth and memory practical limits in Python.

Run python3 -B finite.py. finite.log agrees with THREE-06 in 108 cases q,p=0..5 and b=0..2. Three equal widths 1 to 5 give 2,5,12,20,32 at b=1 and 1,2,4,8,12 at b=2. The file gives first count labels. No local control_outcome was returned.

## THREE-13 · A finite table answers arbitrarily large first batches

Fix b≥1 and any finite tail of batch widths. Write M for its capacity starting with b errors. In the first batch each count multiplicity is at most M. Use a graph starting at 2b zeros. Append multiplicity k in 0..M, paying weight k and shifting off the oldest entry. Allow the edge precisely when the window of 2b+1 entries, each expanded into as many copies of its residual budget b−distance from center, passes THREE-12 on the tail. Zero padding checks outside the count range are harmless because clipping the report to the nearest endpoint only increases residuals. A path back to zero of length L=q+1+2b therefore has optimal weight exactly N(q,tail;b) when maximized. Its final 2b symbols are forced zeros.

At each length retain the best weight at each state and subtract the maximum. This integer vector must repeat. Indeed let H bound the shortest distance from zero to any reachable state. In a maximum path of length L≥H+3b replace the last H+3b symbols by zeros. Every center up through the retained prefix was already tested and only loses candidates. Later centers within b of that prefix also were tested and only lose candidates. All others are empty. Thus after 3b replacement symbols we are at zero, with H steps available to reach any specified state by waiting and following a shortest path. The weight deficit is at most (H+3b)M. The normalized update is deterministic and adding a common constant commutes with it. A repeat at lengths i and i+p thus gives N(q+p)=N(q)+g for every q≥max(0,i−1−2b), where g is the difference of the two maxima. This includes graph states with no long outgoing path.

Run python3 -B periodic.py. periodic.log records b, tail, reachable states, i, p, g and initial values from q=0 until just before the repeat. For b=2 and tail (3,3), 43 states give i=15,p=6,g=5. Therefore for every q≥10, six more initial tests buy exactly five more candidates. For b=1 and tail (2,2) the increment is three per two tests from q=3 onward. The cycle is an exact equality of full normalized score vectors, not an extrapolation from scalar counts.

## THREE-14 · The best order reverses, with a growing difference

With one flip and a large batch q, put a batch of three **last**, but a batch of four **first**. In both cases putting the small batch last gives q+O(1) candidates. Putting it first gives respectively 10q/11+O(1) and 10q/9+O(1). This example arose from order.py (order.log records unequal permutations for two and three batches of widths 1..5 at b=1,2). THREE-13 supplies the small-last result directly. Both graph cycles in slopes.log have period and gain two and give q+2 for even q and q+1 for odd q, q≥0.

## THREE-15 · Harmonic weights for a fixed first batch

Fix h≥0 first tests and b≥1 flips across both batches. Define K on 0..h by K_ij=max(0,2b+1−2|i−j|). For u=K inverse applied to the vector of ones,

    N(h,q;b) = q sum(u) + O(1).

K is the sum of autocorrelation kernels of two all-one strings of lengths b and b+1. It is positive definite since convolution of either string with a nonzero finitely supported vector is nonzero. Extend u by zero outside the range. Taking twice a row minus its two neighbors in Ku=1 gives at every interior point

    4u_i = u_(i−b)+u_(i+b)+u_(i−b−1)+u_(i+b+1).

Both endpoints are equal by reflection. Interior values lie between zero and that common value by the maximum principle (an extreme propagates by steps +b until reaching a boundary or leaving the range). A nonpositive endpoint would contradict Ku=1. Thus u≥0 even when some entries vanish.

For multiplicities m, (Km)_t sums 2r+1 over surviving candidates at report t. The required last batch subtracts the two extreme residuals and one from this sum for any nonempty list. Hence Km≤(q+2b+1)1 is necessary and Km≤q1 sufficient. Multiply the first bound by u and use symmetry for the upper estimate. Taking m=floor(q u) componentwise gives the lower estimate, losing less than h+1 candidates.

For h=3,4 at b=1 the weights are (3,2,2,3)/11 and (5,3,4,3,5)/18. Run python3 -B slopes.py to check the interior coefficients of SAMcalc packed_product by [1,3,1] and reproduce the graph cycles. Live GEN3_COMPLEX_SOLVE keys THREE_SLOPE3 and THREE_SLOPE4 returned 192-bit enclosures. Run python3 -B readback.py on slope3.return.json and slope4.return.json to check all entries (readback.log). No control_outcome returned. The runner display clipped long returns even with --full, so these files and ent.return.json retain the original complete JSON from the return paths.

## THREE-16 · Three is the unique reversal for one shared lie

For each fixed positive h compare the slopes as the other width q tends to infinity. Here are the exact small cases from python3 -B orderlaw.py, with integer product certificates and normalized graph cycles in orderlaw.log.

|h|h first|h last|
|---|---|---|
|1|1/2|1/2|
|2|5/7|2/3|
|3|10/11|1|
|4|10/9|1|
|5|38/29|6/5|
|6|71/47|3/2|
|7|65/38|3/2|

For all h≥7 the first slope is strictly larger. Summing Ku=1 gives 5 sum(u)=h+1+2u_0, with u_0>0. For the other order let m_i count candidates at first label i. Every count is at most M=floor(h/3)+1. At a positive count t the load inequality gives (Km)_t≤h+1 plus one for each empty immediate neighbor (including missing exterior neighbors). At an empty count (Km)_t≤2M≤h−1, leaving at least two units of slack to compensate both adjacent rows. Summing over t=0..q gives 5 sum(m)≤(q+1)(h+1)+2+2M after allowing boundary losses. This compares slopes, not every finite q.

## THREE-17 · For any fixed lie budget, sufficiently wide batches favor the smaller batch first

Fix b≥1, h≥1, V=2b²+2b+1, c=(h+1)/V and M=floor(h/(2b+1))+1. Whenever c²>4bM, putting h last has slope at most c, with equality precisely when c is integral. Putting h first has slope strictly larger than c by summing Ku=1 and observing the missing exterior kernel mass at the positive endpoint. The sufficient inequality eventually holds as h increases at fixed b.

To derive the last-batch bound, take a periodic word of first multiplicities maximizing mean weight in the graph of THREE-13 with tail (h). Such a cycle can be taken on paths returning to zero: remove cycles from long optimal return walks, leaving bounded length, and repeat any accessible cycle with a return route arbitrarily often. Use cyclic convolution with K's stencil, counting repeated offsets even for short periods. Write s=(h+1)1−Km and Z for the number of zero sites per period. Each m_i≤M. The negative part of s sums to at most 2bZ: the two extreme residuals in a window are bounded respectively by the number of leading and trailing zeros among the first and last b positions. Each missing site occurs b times per side. Empty windows contribute no negative part.

Suppose the mean is at least c, so sum(s)≤0. With a=m−c1, the two box convolutions B_j summing j consecutive sites satisfy

    Z c² / 2 ≤ ||a||² / 2 ≤ aᵀKa
              = ||B_b a||² + ||B_(b+1) a||²
              = −mᵀs + c sum(s) ≤ 2b M Z.

The norm bound uses the difference of the two boxes, a shift of a. Thus Z=0. Now s≥0, forcing s=0 and a=0. Conversely constant integer m=c gives a feasible periodic word; truncation only removes candidates. This gives the equality case.

## THREE-18 · Periodicity when the second batch grows

When every entry of u in THREE-15 is positive and d u is integral, for sufficiently large q the exact capacity N(h,q;b) increases by d sum(u) on adding d second tests. To see this, for an optimizer the nonnegative slack z=(q+2b+1)1−Km satisfies uᵀz≤(2b+1)sum(u)+h+1 by the floor construction. Positivity bounds every slack, so m=q u+O(1) entrywise. Eventually both m and m−d u have full support. Adding or subtracting d u preserves the two extreme residuals of each report and changes each last-batch load by exactly d. Applying both directions to respective optimizers gives equality. This applies for b=1 since stepping by one propagates positivity.

For h=3,4 and b=1, fixed.py and fixed.log give conservative full-support thresholds 163 and 267 and small q tables before one period (these tables do not establish onset). In the tridiagonal case D_0=1,D_1=3,D_j=3D_(j−1)−D_(j−2) are leading determinants by expansion. The absolute inverse entries for i≤j are D_i D_(h−j)/D_(h+1) by splitting the deleted minor across its unit off-diagonal chain. The script multiplies the maximum absolute row sum by ((3 sum(u)+h+1)/min(u)), bounding |m−qu| entrywise since |3−z_i| obeys that bound. For q at least the threshold, m is positive; at q+d subtraction leaves positive entries by the same strict inequality.

## THREE-19 · An inverse bound reduces two lies to 87 widths

Keep the periodic multiplicities and notation of THREE-17 with b=2. In inverse.py a rational elimination supplies trial inverse coefficients. SAMcalc packed_product certifies their residual directly. For example take the symmetric stencil

    p = [−1,−24,77,−108,12,297,−704,699,520,−3240,5727,
         −3240,520,699,−704,297,12,−108,77,−24,−1].

The absolute coefficient sum of p*K−10235δ is 56, where * denotes convolution and K=[1,3,5,3,1]. Periodizing can only reduce this norm. The geometric series for the inverse thus bounds its absolute stencil sum on every cycle by ||p||₁/(10235−56)=633/377. See inverse.log row 20. Other trial lengths are retained there.

Suppose mean m≥c=(h+1)/13. Let z be the indicator of missing sites. Then

    c Z = zᵀ(c1−m) = (K⁻¹z)ᵀs.

Each entry of K⁻¹z lies between the sum of negative inverse coefficients and the sum of positive coefficients, since z is binary. Each sign part of s has mass at most 4Z by THREE-17 and sum(s)≤0. Thus c Z≤4Z·633/377. When h≥87, (h+1)/13>4·633/377 and no holes are possible. As before, h last has slope at most c, strictly below h first. Width 87 is included as an overlap check.

## THREE-21 · Exact integer range on the critical circle

A link to the rotation study (outbox.jsonl lines 8–9, TWO reply at 607 s) replaces a dense inverse by two neighboring reads and a total. Take D=2b+1, b≥1, V=(D²+1)/2. On this circle let K_i=D−2 min(i,D−i), A average the neighbors at ±b, J the all-ones matrix. Then

    K(I+A)=I+D J.

Indeed for 1≤i≤b the two neighboring kernel values are 2i−1 and 2i+1, and at zero both are 1. By reflection this covers the circle. Consequently integer loads y have an integer solution Km=y precisely when all y_i have common parity and V divides sum(y). Necessity follows from odd kernel entries and column sums. Sufficiency follows by taking N=sum(y)/V and m=(I+A)y−DN1, since 2V−1=D². This also gives uniqueness. The range has index V·2^(D−1) since V is odd and adding an even amount to one entry can realize every total modulo V without changing parity.

## THREE-22 · Exact packing in a repeating block

For first-batch multiplicities repeated with period D, all positive, the second batch width H−1 permits exactly the componentwise constraint Km≤H1 (both extreme residuals vanish). For H≥3V the maximum total per period is floor(DH/V), except subtract one when the remainder r=DH mod V is odd and smaller than D. Indeed the residual z=H1−Km must have common parity, so such a remainder cannot be its total. After the subtraction add V to r. Now realize r by entries of common parity differing by at most two, first reserving one at every site for odd r and then distributing pairs evenly. The inverse gives integer multiplicities. Their mean N/D exceeds 2 because N>DH/V−2. Their minimum exceeds zero: arrange the extra pairs in step-b order by differences of floor(i k/D), where k is the number of extras after equal distribution. Every two consecutive indicators differ in sum from 2k/D by strictly less than one by telescoping. Consequently each entry of (I+A)z differs from its mean by strictly less than two, adding the errors of the two adjacent pairs. This establishes positivity. Truncating a period train retains feasibility. This optimum is restricted to positive D-periodic designs.

Run python3 -B circle.py. SAMcalc packed_product folded by period checks the doubled operator identity for b=1..30 and validates the packing for 3V≤H<4V across that range. Example b=2,H=42 gives 16 candidates per period with counts 3,3,4,2,4 and slack 0,0,0,2,0 (circle.log). No control_outcome returned.

## THREE-20 · Complete two-lie order classification

With two shared flips and fixed positive width h, placing h last gives larger asymptotic capacity slope exactly for h=4,5,6,10. Widths 1 and 2 tie. All other widths favor h first. THREE-19 covers h≥87. For h=1..40 run python3 -B twolie.py and for 41..87 run python3 -B tail2.py. The retained logs give h, state count, first repeated-vector starting index, period, gain, first slope, last slope, winning placement. The first slope uses rational elimination checked by SAMcalc packed_product with [1,3,5,3,1]. The last is the gain over period from THREE-13. No control_outcome returned. The largest case had 39,827 reachable states. At h=5 the small-first slope 38/67 loses narrowly to 4/7 by exactly 2/469. At h=10 it loses by 2/41. This is an asymptotic comparison with finitely certified slopes for each exceptional width.

## THREE-23 · The error allowance may grow

The capacity equivalence in THREE-07 remains valid for fixed R and b=o(Q), Q=min q_j→∞. The earlier packing loses too much at large b. The replacement keeps actual residual budgets, but groups nearby values to allocate future tests. Only the proof of efficiency uses inflated budgets.

Take d=floor(sqrt(b³/Q)). At a node with r remaining batches the surviving allowances k_i lie in [0,b]. Their total variation in candidate order is at most 2(R−r)b: each earlier count is nondecreasing in the original index and its distance from that batch's report falls then rises, staying at most b on survivors. Greedily split the sequence into maximal successive runs of range ≤d. There are at most m=1+floor(2(R−r)b/(d+1)) runs, since each extension failure uses at least d+1 variation from the beginning of that run through the first point of the next.

Use weights V_r(k_i+r d). Let C_1=q_R+1. At r≥2 set

    T=C_(r−1)−V_(r−1)(b+(r−1)d),
    F=q_(R−r+1)+1−(m−1)(2b+1),    C_r=FT.

With positive factors and total weight ≤C_r, assign each run of mass W exactly L=ceil(W/T) count slots, separating runs by 2b empty slots. The ceiling argument of THREE-07 gives room. For n candidates in a run use local labels floor(jL/n), j=0..n−1. Every interval of slots contains at most its length times n/L plus one candidates, by subtracting two ceiling counts.

At a given report only one run can contribute. For its maximum k, put B=k+(r−1)d. At distance a from the report the child weight is at most V_(r−1)(B−a), taken as zero for negative arguments. This radial profile is a nonnegative sum of nested interval indicators with coefficients summing to V_(r−1)(B). Thus the child total is at most

    (n/L) V_r(B) + V_(r−1)(B) ≤ T + V_(r−1)(b+(r−1)d).

Here every parent in the run has inflated budget at least B. The final interval packing needs only true budgets. This gives floor(C_R/V_R(b+Rd)) candidates. The slot loss is O_R(b²/(d+1))=o(Q) for b≥1. Each subtracted volume is O_R((1+b)^(r−1))=o(Q^(r−1)). For growing b, d/b→0 so the volume ratio tends to one by the binomial formula. Bounded b eventually has d=0. The padded upper bound has the same leading term.

Run python3 -B growing.py. growing.log traverses count branches up to last packing at R=3, q=20b, b=1,2,4,8, with populations 795,1218,381,261. These are sufficient constructions. At R=4, q=b floor(sqrt(b)), b=10,100,1000, the stated choice of d gives zero certified population because of guard costs, even though one candidate is always possible. This motivated the following faster search.

## THREE-24 · Skip the volume array

For fixed k, the binomial formula gives generating function sum_r V_r(k)x^r=(1+x)^k/(1−x)^(k+1). Logarithmic differentiation and coefficient comparison give

    j V_j(k)=(2k+1)V_(j−1)(k)+(j−1)V_(j−2)(k).

Use symmetry to stream along the shorter coordinate, beginning at 1,2k+1. SAMcalc recurrence_stream checks divisibility. A single coefficient requires O(min(r,k)+1) exact arithmetic operations and two evolving integers independent of the larger index in count, though their bit sizes grow. This bypasses packed multiplication and the grid when only isolated volumes are needed.

python3 -B fast.py compares 3,333 entries against packed_product (fast.log). A 64-setting d scan at R=4 and q=b floor(sqrt(b)) raises the b=1000 lower bound from zero to 8,296 and b=10,000 from 5,199,860 to 8,104,344. At b=10^32 the best tested construction reaches at least 999,999 parts per million of (q+1)^4/V_4(b), the leading expression. This computes a guaranteed population without allocating its policy. No local control_outcome returned.

## THREE-28 · Many rounds, even single questions

Take a fixed integer b≥1 and R→∞, each batch offering M_j=q_j+1≥2 counts. Put P=product M_j and D=sum_j 2(1−1/M_j). Then

    N ~ P b! / D^b.

The constant comes from the average number of neighboring counts, one at an endpoint and two elsewhere. When every batch has one question, D=R. With two questions D=4R/3. When most widths grow the factor approaches that of THREE-26. Below, all error terms are uniform in the widths for fixed b.

### Upper estimate

Consider only sorted reports. Pad stopped policies and unused questions. Given a truth, prescribe a signed offset at each stage from its true count at that node. Every valid pattern of total absolute value ≤b gives a distinct path, because the truth and path reconstruct the offsets. Successful identification makes these sets disjoint across truths.

Fix a large constant J≥b. Divide rounds into J consecutive segments of D-mass D/J+O(1) by closest cumulative cuts. Call a path typical if in each segment its sum of neighbor counts differs from the segment mean by at most R^(2/3). Counting paths uniformly makes the digits independent. Bounded-variable concentration gives atypical proportion ≤2J exp(−2R^(1/3)): for a centered variable in an interval of length one the log moment generating function has second derivative equal to the tilted variance ≤1/4, hence is ≤t²/8. Multiply and optimize. Discard any truth having even one atypical valid path. This costs o(P/R^b) truths by disjointness.

For each remaining truth select b distinct segments and spend one unit shift in each. After earlier choices, extend truthfully to locate all options in the next segment. Typicality ensures at least D/J−O(R^(2/3)) options, since choices before the first shift there follow that extension. Thus at least binom(J,b)(D/J−O(R^(2/3)))^b paths belong to each such truth. Take R→∞ then J→∞.

### Lower estimate and the role of feedback

Reserve the final s=ceil((b+2)log₂ R) rounds with product B. Use every prefix word whose neighbor sum is within R^(2/3) of its mean, giving each the same number of consecutive candidates. Realize the prefix by ordinary ordered mixed-radix subdivision. Off a truthful branch all candidates outside its current interval answer extreme counts, so a wrong early answer does not necessarily preserve later digits of their intended word. To implement the following neighborhood count one must account for this dependence.

That static prefix attempt fails (THREE-29). For example with four candidates, first ask ≤1, then split the reported half. Truth 1 should answer yes then no. If the first report is no the second test is ≤2, and the truthful second answer is yes. Two positions of the intended transcript have changed at a cost of one. The corrected construction below uses local weights at each actual node.

### Corrected lower estimate

Reserve the shortest suffix with product B≥R^(b+2), of length O_b(log R). If no such suffix exists the construction is only needed for larger R. The cleanup lemma below gives a usable capacity B'~B in that suffix with candidate costs 1 at zero residual flips and at most R^o(1) at positive residual flips.

At each prefix node use z initially equal to D+4R^(3/4). After count t decrement z by d(t)+R^(−1/2), where d(t) is the number of immediate neighbors of t in its count alphabet. Stop an exceptional branch at the first prefix whose accumulated d exceeds its expected sum for uniform digits by R^(2/3). Thus z≥R^(3/4) even on the stopping step for large R. The exceptional condition can be checked from the transcript alone. Use weights f_k(z)=z^k/k! for residual k≥0 and zero for negative k.

For a candidate assigned truthful count x, the child payments over reports t are

    f_(k−|t−x|)(z−d(t)−R^(−1/2)).

Their sum is at most f_k(z). At k=0 this is equality. For k≥1, the truthful decrease is at least (d(x)+R^(−1/2)) f_(k−1)(z)−O_b(f_(k−1)(z)/z) by the binomial formula. Unit errors charge at most d(x) f_(k−1)(z), and all larger errors together cost O_b(f_(k−1)(z)/z). The cushion wins uniformly. Add the unused weight to the truthful payment for planning only. Off-diagonal payments are a fraction O_b(1/z) of the total.

**Balancing lemma.** Partition ordered candidate mass continuously into M consecutive bins by cumulative cut positions a_j. Allow a candidate to be divided, assigning proportional payments from each piece. The cumulative mass reaching the first j bins is a_j+E_j(a), with E net transfer across the cut. Only bins within b labels of the cut can transfer. On cut vectors within W/(4M) of the equal-mass grid jW/M, where W is total weight, |E_j|≤O_b(1/z) W/M. Changing all cuts by at most δ changes each relevant bin by at most 2δ in symmetric difference, so the sup-norm Lipschitz constant of E is O_b(1/z). Hence a↦grid−E(a) maps that closed box to itself and contracts for large R. Iterating converges to balanced child payments. Round cuts down to whole candidates. Each child's payment changes by O_b(max f_k(z)), since at most 2b+1 input bins matter. The resulting ordered labels therefore give actual child load at most W/M+O_b(R^b). Empty nodes require no action.

Dividing by remaining transcript count, the accumulated additive error through any prefix is O_b(R^b/B), since each earlier denominator grows by at least two. Start with floor((1−ε_R)P/f_b(z_initial)) candidates, choosing ε_R→0 larger than 1−B'/B plus this rounding error. Thus every prefix node has weight at most its remaining transcript count, and every normal suffix entry has weight ≤B'. These weights cover the cleanup costs. Delete all original candidates ever reaching an exceptional stopping node with nonnegative allowance. Their total number is at most P times the uniform probability of a stopping prefix, by the weight bound and disjoint prefix cylinders. The preceding concentration estimate and a union bound give at most 2P R exp(−2R^(1/3)), negligible compared with P/R^b. Remaining candidates can use the same policy with restricted cuts. Since z_initial/D→1 this gives the claimed lower estimate.

### THREE-30 · Cleanup lemma

Each stage below uses the remaining ordered sequence, including all survivors. Let a tail have available capacity C and weights w_0=1,w_k for positive residuals. This means any sequence of total cost ≤C is resolvable. A singleton is always resolvable. A block of successive rounds with product A can route any ordered partition into A bins by mixed-radix subdivision. Off its assigned bin a candidate must spend at least one flip. We use only that implication here.

For an ordinary block, when w_k≤3C/4 for all admitted positive k, use capacity AC and new positive costs

    W_k=2w_k+4A w_(k−1).

Set aside U=sum over positive candidates of w_(k−1), at most C/4. Pack the sequence greedily into bins of capacity C−U using old costs. Unused room at each overflow is strictly less than the next item's cost. With integer capacities and costs an item of cost 1 wastes nothing.  The extra w_k pays for this waste once per positive item, and A U pays for the reserves. Thus A bins suffice. Each child can include all wrong-bin survivors within its reserve.

**Integer convention.** Use integer costs throughout, rounding the special cost below down. The loss of one unit is absorbed by the strict margins below.

**Starting regular blocks.** Suppose the last run consists of many blocks each of length at least L=floor((log R)^(1/4)), with individual count alphabets smaller than K², K=2^L. Use blocks of L through 2L rounds. Starting from C=1 for no rounds, disallow k>0 until block number 2k counted from the end. At that block introduce k at cost floor(3AC/4). Smaller allowances use the ordinary rule. At most one newly admitted candidate occurs. If present it has a protected route. Use a middle prefix after four rounds (at least 16 count prefixes), leaving at least 3/8 of the A leaves on either side. Reserve its entire prefix subtree. Along the designated path ask the two comparisons isolating that candidate b+1 times each in the remaining rounds, ignoring unused counts as necessary. No other candidate can report that path. Any departure charges that candidate at least one flip.

For this special case w_(k−1)≤C/16 for sufficiently large R. The other candidates use at most AC/4+1 new cost, so their incoming reserve is at most C/16+1/(4A). Thus the two sides can be packed separately with bin capacity at least 7C/8−1. Each side needs at most (AC/4+1)/(7C/8−1)+1 bins by the same overflow accounting, less than 3A/8 for large R. Reports inside the reserved subtree other than the protected path contain only wrong-bin survivors and fit the reserve. At all later ordinary blocks the necessary smallness follows by dividing the cost recursion by AC: the new ratio is 2/A times its previous ratio plus four times the previous lower-allowance ratio. For each fixed k, one block after introduction its ratio is O_b(1/K) and remains so by induction on k. This uses the zero-allowance ratio 1/C after at least one block. No upper bound on the number of blocks is required for this ratio estimate.

**Arbitrary widths.** A large round has M≥K². If the last consecutive stretch of small rounds has at least (2b+1)L rounds, initialize from it as above. Otherwise it has product S≤K^(2(2b+1)L)=R^o(1) and a large round must precede it, by the suffix product condition. Initialize there with capacity MS and positive weights (2b+2)S. Each positive candidate gets a singleton label with b unused labels on either side. Consecutive runs of zero allowances use one label per S candidates, rounding up. With E positive candidates the clean labels number at most ceil(n_clean/S)+E by the ceiling sum, so this fits. The S suffix paths resolve each clean label and guards protect each singleton.

Proceed backwards. For another large round use G=floor(M/(K+2b)) groups of K successive labels separated by 2b unused slots. Any actual count identifies its group uniquely; clip it to the group, which cannot increase the error cost. Within each group apply the ordinary rule with A=K. Pack candidates into groups of capacity KC with these ordinary costs by charging each positive candidate twice its ordinary cost to cover greedy overflow, leaving clean cost one. Overall capacity GKC loses fraction O_b(1/K) and new positive cost is 4w_k+8K w_(k−1). This construction only needs individual ordinary costs ≤KC, satisfied for large R by the small ratios. The new ratios are O_b(1/K) or smaller.

Between large rounds break stretches of small rounds into blocks of length L to 2L, using a single shorter block when the stretch has fewer than L rounds. A short block still has A≥2, so it preserves O_b(1/K) ratios up to a constant factor. To see uniformity across many stretches, each large round reduces the maximum previous ratio by a factor O_b(1/K²) using G≥K/2 and the displayed costs. Each long ordinary block has self coefficient ≤2/K and cross coefficient four. Products over any number of consecutive long blocks have bounded norm depending only on b, by expanding and retaining at most b shifts down in allowance. At most one short block per stretch therefore has bounded effect before the next large round resets the estimate.

The number of large rounds is O_b(log R/L+1) because the reserved suffix excluding its first round has product below R^(b+2). The number of ordinary blocks is also O_b(log R/L+1). The retained fraction tends to one because K dominates log R. All positive costs are R^o(1): the initial finite introduction phase uses O_b(L) small rounds and hence product exp(O_b(L²)), and subsequent recurrences use a bounded self coefficient at each block and a cross coefficient exp(O_b(L²)) at most b times in any expanded term. There are at most polynomially many such terms in the block count for fixed b. This completes the cleanup estimate for variable alphabets.

### THREE-31 · Failure records and local checks

cleanup_initial.py gave a bin smaller than one admitted item (assert w[k]≤t, written without spaces in code). It had no admission phase. cleanup_unprotected.py then reserved a singleton bin without protecting it; the child cost assertion failed because other candidates can enter that bin by error. Their partial logs are cleanup_initial.log and cleanup_unprotected.log. The corrected abstract replay in cleanup.py checks the side-space bounds and the residual recursion with a protected branch. It checks length 1..5 sequences meeting the stated weights for the three equal block alphabets in cleanup.log (62, 363, 1364 cases). These counts test the abstract bin recurrence. The physical protected prefix separately uses enough actual rounds. protect.py tests a four-bit middle prefix and b+1 repeats of both comparisons at b=1..4 using SAMcalc bounded_replies; only index 6 survived among 13 in each case (protect.log). Neither replay executes the limiting construction at astronomical R. No control_outcome returned.

## THREE-32 · One recurrence connects binary questions and integer error balls

The prefix balancing estimate has an exact integer version. With r≥1 steps remaining in the prefix and integer z≥r−1, define

    F(r,z;t)=(1+t)^r/(1−t)^(z+1−r),    W_k(r,z)=[t^k] F(r,z;t).

For a count alphabet 0..M−1, M≥2, let d(y) be the number of adjacent counts. For every truthful count x,

    sum_y t^|x−y| F(r−1,z−d(y);t) = F(r,z;t).

The identity holds formally for integer z. To use nonnegative coefficients for all children take z≥r when M>2. Factor out (1+t)^(r−1)/(1−t)^(z+2−r). The truthful term leaves (1−t)^d(x). Each nonempty side of length l contributes (t+…+t^(l−1))(1−t)^2+t^l(1−t)=t(1−t). Thus the total is 1−t² in both cases. The coefficient identity accounts exactly for all possible reports, debiting only their neighbor counts.

At z=r−1 one gets binomial coefficients for binary reports. At z=2r one gets V_r(k). In general logarithmic differentiation gives

    j W_j = (z+1)W_(j−1) + (z+j−1−2r)W_(j−2).

SAMcalc recurrence_stream needs only the two previous entries. An intermediate integer proposal using binom(z+4k,k) was superseded by this identity. Its sufficient inequality follows since each unit of truthful decrement removes at least binom(z+4k−2,k−1), exceeding binom(z+4(k−1),k−1) by at least twice the sum of lower weights by two Pascal expansions and repeated expansion of the lower term. Equivalently the intermediate binom(z+k,k) variant leaves exactly [t^(k−2)](1−t)^(−z−1) slack by the same side calculation. The final version absorbs that slack into the remaining-round variable.

For THREE-28 start z=ceil(D+4R^(3/4)), decrement only d(y), and use the same stopping prefixes. Then z≥r+R^(3/4) along retained prefixes for large R. For fixed k the expansion of F gives W_k=z^k/k!+O_k((z+1)^(k−1)) uniformly there (expand the two factors by binomial coefficients, with r≤z). The off-diagonal fractions are O_b(1/z); the same cut contraction works directly. Thus no unused weight or square-root adjustment is needed.

## THREE-33 · Huge ordered populations without enumeration

Run python3 -B balance.py. Input is a list of (remaining flips, number of consecutive candidates) pairs in true order, alphabet size M, remaining prefix length r and z. The algorithm works in cumulative integer weight coordinates, rounding a cut inside a run down to a candidate boundary. It computes payments from the recurrence above, checking exact conservation on every occupied piece. Each pass subtracts cumulative branch errors from the cuts. The demo stops at at most twice the largest candidate weight in cumulative error, or signals an unordered update or iteration exhaustion. This finite implementation returns candidate boundary ranks (subtract one for inclusive threshold cuts). It solves one node. The limiting argument uses continuous contraction before rounding.

balance.log records 272 matches with packed volumes. With 10,000 one-flip candidates, M=3,r=10,z=18 the cuts are 3333 and 6666. With runs (0,10^24),(2,10^21),(1,10^18), M=5,r=40,z=75 the maximum cumulative error falls from 14677579764379764379711 to 3730 over 18 passes. With (2,10^80),(0,10^90),(3,10^76), M=7,r=100,z=179, two passes reach exact cumulative floor targets, hence optimal branch spread one. Each pass traverses at most number of runs plus M−1 nonempty pieces and at most 2b+1 destinations per piece; final rank conversion in this demo rescans runs per cut. Big integers still scale with input bit length. No control_outcome returned.

## THREE-34 · Exact one-lie binary search without storing both ends

How fast does the many-round formula approach finite capacity? For one question per round with one wrong answer, keep candidates in true order, removing impossible ones. Fresh candidates are an interval (intersection of truthful half-lines). Thus states consist of a spent candidates, n fresh and c spent. A spent candidate cannot afford another mistake. Each fresh candidate needs r+1 distinct future transcripts (no error or exactly one at a chosen step); each spent one needs one. Fill unused questions if necessary. This gives the bound a+(r+1)n+c≤2^r.

binary.py evaluates both children by threshold, reversing one. As the cut advances, the yes child only gets harder because each moving item gains one allowance or becomes newly feasible. The no child gets easier. Binary search with the transcript bound finds an admissible cut when one exists. binary.log reached 12,286 fresh candidates at r=18 against the counting bound 13,797. The cache reached its one-million-entry limit; the longer requested loop was interrupted during depth 19. This is a computation record, not a mathematical obstruction.

Instead let G_r(a,n)=2^r minus the largest admissible c, using any value above 2^r for infeasibility. With no fresh candidates G=a. At r=0 use a+n. Put H=2^(r−1). First reject a+(r+1)n>2H. For n>0:

1. If a+n≥H, place H−n leading spent items alone on the yes side of the cut. All n fresh can also reach that child as spent. No larger cut can help (at r=1 handle the singleton directly). Hence G=H+G_(r−1)(a+n−H,n).
2. Otherwise if g=G_(r−1)(a,n)≤H, put the whole core on the yes side. It can take H−g further spent candidates. The other side can take H−n because it receives n spent candidates by error. Hence G=g+n.
3. Otherwise choose the largest i<n satisfying G_(r−1)(a,i)+n−i≤H. Zero works and monotonicity permits binary search. The no side now begins with i spent then n−i fresh, so G=H+G_(r−1)(i,n−i).

These are exact because the largest cut that the yes branch can handle leaves the weakest possible no branch. If a cut is constant on the viable set then the unchanged state already fits one fewer question; any nonconstant cut can replace it, as both resulting states are easier. This matters for actual SAMcalc inclusive thresholds.

## THREE-35 · Finite designs and corrections

endpoint_first.py and endpoint.log record capacities for r=1..20:

    1 1 2 2 4 7 12 22 40 76 142 268 500 944 1788 3389 6444 12286 23464 44928.

The run stopped after 704,552 cached keys at depth 20 by its declared loop condition. At 18 it stored 143,898, with no eviction. This changes the retained state count, not the number of elementary operations per state. endpoint.py extends the depth-zero helper from a+1 to a+n for arbitrary positive n; the original caller's transcript bound allowed only n=1 there. Through r=6 both methods checked against finite.py.

Run python3 -B strategy.py. The initial strategy_initial.py asserted that a maximizing cut always separated the viable candidates. Its depth-five replay reached a constant cut and stopped. Clamping to a nonconstant cut as justified above resolves it. strategy.log checks 14,365 boundary states through r=8 against binary.py and traverses all branches with actual SAMcalc bounded_replies up to singleton termination for (r,n)=(5,4),(8,22),(10,76),(12,268). Node counts were 37,347,1515,6427. No control_outcome returned for these local checks.

## THREE-36 · Any ordered binary error profile

The trailing-room recursion applies to any finite ordered sequence a of nonnegative integer remaining allowances, even with several separated active groups. Let R_r(a) be the maximum number of additional trailing zeros, or −1 for infeasibility. Strip trailing zeros, subtracting their count from room and saturating at −1. The empty core has room 2^r. A single item of allowance k has room 2^r−sum_{j=0}^k binom(r,j), taking coefficients above r as zero: the transcript bound is attained by placing it on the yes side and distributing appended zeros by available room in the two children, inducting via Pascal's identity.

For a cut after i core items form Y_i and N_i by decrementing incorrect candidates and deleting negative allowances. If the whole core fits the yes branch, room equals R_(r−1)(a)+R_(r−1)(Y_0), since N_full=Y_0. Otherwise find the largest i with Y_i feasible; room is R_(r−1)(N_i). If no i works, N_0=a also fails, giving −1. This follows from the same monotonicity as THREE-34, including cuts into any appended tail. core.py also prunes by disjoint transcript volumes and adjacent pair budgets as in THREE-12.

Run python3 -B core.py. core.log agrees with the general residual algorithm for all 2,541 sequences of length 1..5 over 0,1,2 and r=0..6. With 13 questions the maxima for one, two and three flips are 500,62,12. No control_outcome returned. Run 115 F115-174 already describes small-population lie budgets. The contribution here is the reusable arbitrary-profile endpoint computation.

## THREE-37 · One lie costs r plus a bounded constant

With r adaptive binary threshold questions and one wrong answer, let N_r be exact identification capacity. Then

    floor(2^r/(r+136)) ≤ N_r ≤ floor(2^r/(r+1)).

This sharpens the relative error of the many-round estimate to O(1/r) in this case. The constant is a direct, deliberately simple bound. The next calculation reduces it. The main idea is to count the decisions where a losing search really has to split the fresh candidates.

**A tree of obstructions.** Write W=a+(r+1)n+c and D=2^r−W at a state with a exhausted, n fresh, c exhausted. Begin at any losing state (0,n,0). Stop whenever D<0. These terminal deficits are at most −1. Otherwise r≥1 and there is a first cut t+1 with losing yes child and a losing no child at t. Indeed at cut zero the yes child has only n exhausted, fitting H=2^(r−1) since W≤2H and r+1≥2. At the full cut the unchanged state loses with one fewer question. At the last yes-feasible cut the other child must lose. Allowing the two constant cuts cannot turn a losing state into a winning one.

If the pivot between cuts t and t+1 is exhausted, one child has no fresh candidates, hence negative deficit. The two child weights sum to W+1 (one repeated pivot). Parent deficit is at most the other child's deficit. Continue only there, with unchanged fresh count and neither exhausted end increased.

If the pivot is fresh, write t=a+i. Orient both children in the original order. The two losing triples are

    (a, i+1, n−i−1),     (i, n−i, c).

Child weights sum to W+r−1, so D=D_left+D_right+r−1. Continue on both. Their fresh counts overlap in one pivot, and **mass n−1 is conserved**. Each new inside exhausted end equals precisely the opposite child's mass. The other end is inherited. These statements also hold with zero mass.

**Counting expensive splits.** At remaining depth j put B=2^floor((j−1)/3), L=ceil(B/2). Any state with ≤B total candidates can be resolved in j−1 questions by repeating each binary decision three times. At a fresh pivot the losing children have total sizes a+n and n+c. If n−1<L then n≤L, forcing both a,c≥L. At most (n_root−1)/L pivots at that depth have mass ≥L by conservation.

For the other pivots trace the most recent fresh split supplying each end. Such suppliers exist since both root ends are zero. Each new end came from a sibling mass ≥L. The earlier supplier therefore split into two children of mass ≥L: one supplied its own end, and the other contains the later supplier. There are at most (n_root−1)/L such heavy splits in the entire tree: keep the nodes of mass ≥L; their terminal nodes are disjoint in mass, and their binary branch count is less than their leaf count. A fixed heavy split supplies at most two nodes at any specified later depth as their most recent source for the corresponding end. From each side exactly one child of a fresh split can inherit that end, and exhausted pivots continue along at most one branch. Thus at most 3(n_root−1)/L fresh pivots occur at depth j, including mass-zero states.

Summing deficits gives D_root≤135(n_root−1). Indeed sum over j≥1 of (j−1)/L equals 3+sum_{k≥1}(9k+3)/2^(k−1)=45. A positive n with (r+136)n≤2^r cannot lose. The upper bound is the disjoint transcript count. This argument uses no statistical assumption on errors.

## THREE-38 · The finite curve

For a fresh population first ask at the midpoint. This is optimal: the two child states are reversals with opposite split sizes, so the harder child is easiest when they are balanced. depth.cpp implements THREE-34 independently with this simplification, a previous-capacity bound and a direct-mapped 2^26-entry cache. Each slot holds a full key and value. A hit requires equality; eviction changes runtime only. The key is 2^(2r)+n 2^r+a on the cached domain a+n<2^(r−1). Compiled with g++ -O3 -std=c++17 depth.cpp -o depth. depth.log gives r, capacity, unused transcript count, cache probes, misses, and per-depth elapsed seconds excluding initial allocation. A resource-intensive continuation toward 31 was interrupted after the completed depth 28. Only completed rows are used. To replay just these rows change the loop endpoint to 28 in a scratch copy. This separate C++ implementation supplies dense integer search unavailable as a SAMcalc operation. SAMcalc replay is in THREE-35.

The two endpoint implementations agree through 20. At 28, N=8,565,632 and

    δ_r = 2^r/N_r − (r+1),     δ_28=156501/66919.

This is extra transcript space per candidate in units of leaves, not extra rounds. The exact fractions are in defect.log. Convergence near 2.339 is a question suggested by these rows.

## THREE-39 · Bounds uniform in all later depths

The following bounds are on lower and upper limits separately:

    2.27865 < liminf δ_r ≤ limsup δ_r < 2.39444.

**Upper levels.** The count in THREE-37 also works for a winning tree. Push cuts away from the fresh interval whenever all fresh items fit a single child together with the outer exhausted items on that side. For instance if a+n≤N_(j−1), a cut inside the fresh interval may move to its right edge: the yes child then fits by size, the no child only gets easier. Keep only branches with fresh candidates. A genuine split now conserves mass n and supplies the sibling's fresh mass as the inside exhausted end. A single continued branch cannot enlarge either end. Thus with L_j=ceil(N_(j−1)/2), the same argument bounds genuine splits by 3n_root/L_j. Winning child deficits add exactly to parent deficit, and discarded branches have nonnegative deficit. At a constant cut the unchanged child suffices. Early singleton stops can be extended with constant cuts.

Truncate at height t. Put C=sum_{j>t} 3/L_j, E=sum_{j>t} 3(j−1)/L_j, using upper bounds on the sums if needed. Winning frontiers have at most 1+C n_root nodes. Losing frontiers have at most 1+C(n_root−1) nodes. For the latter, continue any stops above t with negative deficit by crediting zero instead, dropping their mass. Use the following affine bounds at t=20, for n≥1:

    winning D ≥ 2.3208 n − 147.7728
    losing  D ≤ 2.3581 (n−1) + 106.1117.

The resulting winning bound is D_root≥(2.3208−147.7728 C)n_root−147.7728. For losses D_root≤(2.3581+106.1117 C+E)(n_root−1)+106.1117. Apply to N_r and N_r+1 and divide by N_r, which tends to infinity. At t=20, C≤0.000285221 and E≤0.006072638 by bound20.log. The quoted decimals for the limits use the exact fractions in its final row. For j−1=l>28, THREE-37 gives 3/L_j≤12(l+136)/2^l, summed by geometric moments. defect.py also evaluates the simpler untruncated upper estimate with capacities through 12,16,20; the last gives D≤50.951(n−1) for losing roots.

**Lower levels, reproducible finite certificate.** For any height s and fresh count n let X_s(n) be the least winning deficit, Y_s(n) the greatest losing deficit over all nonnegative ends. rows.cpp scans leading end a until the first infeasible core, computing G by THREE-34. For each feasible a the extreme c is 2^s−G and the first loss occurs one step later. Beyond the first infeasible a the maximum losing deficit only decreases. Increasing a cannot increase the largest compatible fresh pivot because the extra spent item can always be deleted. This allows a monotone scan. rows.log gives s,n,number of feasible a,X,Y through 17. Empty rows have an unused X placeholder. At n>N_s the greatest losing deficit is 2^s−(s+1)n. Thus the first empty row suffices for positive upper slopes.

For a larger table, exploit reversal so that only ends up to the preceding fresh capacity are needed. Set H=2^(s−1), m=N_(s−1), and clip impossible G_(s−1) to H+1. A winning fresh split into i+j=n has greatest exterior ends H−G(j,i), H−G(i,j) respectively. Hence its least deficit is

    G(j,i)+G(i,j)−(s+1)n

when both fit. For a losing pivot i+j+1=n the two smallest exterior ends forcing failure on either side of that pivot are H+1−G(j,i+1) and H+1−G(i,j+1). Monotonicity rules out all other cuts. Its greatest deficit is

    G(j,i+1)+G(i,j+1)−2−(s+1)n.

It suffices to scan i,j≤m. In the losing formula if i>m, the first G is already capped and remains capped on reducing i to m, while the second can only increase since more of a fixed-length sequence become fresh. The case j>m is symmetric. We only need n≤N_s+1≤2m+1 by noiseless first branching. For a cut through exhausted items the winning lower bound or losing upper bound propagates from height s−1 by the one-branch argument. Thus taking the corresponding extremum with the inherited bound suffices; no assumption of attainability of that inherited term is required.

triangle.cpp first tabulated the height-20 pivot terms. envelope.cpp retains intermediate terms for heights 18 and 19 as well, enabling merge.py to include inherited bounds. These programs store G−a−(s+1)n−floor(2.3386n) with a checked signed 16-bit range. The centering constant only compresses storage and is added back exactly. No fitted value enters a bound. Run in order:

    g++ -O3 -std=c++17 rows.cpp -o rows
    ./rows > rows.log
    g++ -O3 -std=c++17 envelope.cpp -o envelope
    ./envelope > envelope.log 2> envelope.trace
    python3 -B merge.py > merge.log
    python3 -B bound20.py > bound20.log

Use the retained depth.log for the upper-level capacities. The final script checks capacity agreement and maximizes the necessary affine intercept over every relevant row for each trial slope in units of 1/10000. Any of these slopes gives a valid inequality with its computed intercept. Earlier stages sandwich.py and deep.py used t=17 with capacity cutoffs 20 and 28, respectively, giving outer intervals (2.066,2.644) and (2.157,2.521). Neither the exact limit nor its existence follows from these intervals alone.

## THREE-40 · The extra cost converges

The missing comparison can be made in one direction. There is a constant γ with

    N_r = 2^r / (r+1+γ+o(1)),      2.27865 < γ < 2.39444.

Here N_r is the maximum number of ordered candidates identifiable in r adaptive binary thresholds with at most one wrong answer. The existence argument below is analytic and uses the coarse THREE-37 bound, independently of the finite calculation sharpening the interval.

### Replacing an edge of a winning population

In a winning t-question policy on N_t initially fresh candidates remove the first m and the last l, m+l≤N_t. Each removed candidate has t+1 distinct transcripts, allowing early stops to be padded. One can substitute exhausted candidates at the left and right ends, respectively, in amounts

    p_t(m)=(t+1)m−sum_{j=1}^t min(m,N_j),     p_t(l).

To see this, follow the original tree. At a node with both removed and retained fresh candidates, discard the option of lying at this step for every removed candidate still fresh there. Send replacement candidates down the removed candidates' truthful branches only. More precisely, allocate each side as many replacement candidates as the sum of its surviving transcript counts in these child subtrees. This is an ordered cut: each replacement copies a removed candidate's truthful branch while there is a mixed node, and the retained candidates, including any already exhausted ones, keep the old comparisons. At the first node with removed fresh but no retained fresh, every retained survivor is exhausted. Replace each remaining removed candidate by j+1 exhausted items at j rounds left. The total fits the available 2^j leaves by the original disjoint transcript bound. Ordinary binary search there suffices. Nodes without removed fresh need no replacements. The recursion defines replacement counts bottom up, so assigning them to branches does not require knowing the truth.

At fixed remaining height j, the original fresh intervals are disjoint and ordered. Only one can straddle the left boundary, with at most min(m,N_j) removed left candidates. Likewise for the right. Thus the displayed amounts are available simultaneously; surplus items can be dropped. This accounts for lost options without assuming that wrong paths behave like fixed codewords. python3 -B replace_check.py tested every pair m,l through t=12 against the endpoint recursion, including 36,315 pairs at 12 (replace_check.log). No control_outcome returned.

### A losing frontier cannot accumulate too many exhausted items

Take the losing root n=N_r+1, r≥t. Expand as in THREE-37, stopping at negative deficits and at remaining height t. Ignore negative deficits. Let F be the number of nonnegative frontier nodes at height t and S the sum of both exhausted ends there. Constants in the following estimates are absolute and uniform for r≥t. The previous pivot bound with N_(j−1) in place of the repetition bound gives

    F ≤ 1+O(n t/2^t),     total pivot charges above t = O(n t²/2^t).

Indeed THREE-37 gives 1/L_j=O(j/2^j). Also n≥N_t+1 so the 1 in the first estimate is absorbed for large t. At a fresh pivot the two newly created exhausted ends sum to the parent mass (fresh count minus one). An inherited end travels along at most one continued branch and cannot increase before replacement. In the d=ceil(3 log₂ t) levels nearest the frontier, at most n new units are therefore created per level. For higher levels a single pivot contributes at most two surviving ends each at most 2^t by nonnegative frontier deficit. Thus

    S ≤ dn + 2·2^t O(n(t+d)/2^(t+d)) = O(n log t).

### Compare all larger depths with one fixed depth

For large t write U=2^(t−d) and h=t+1−d. The replacement sum is at most dm+U, bounding the d largest levels by m each and summing 2^j below them. Thus p_t(m)≥hm−U. At a losing frontier triple (a_i,n_i,c_i) put

    m_i=ceil((a_i+U)/h),    l_i=ceil((c_i+U)/h).

Necessarily N_t<n_i+m_i+l_i, since otherwise replacement followed by deletion would resolve this triple. The total of m_i+l_i is bounded by (S+2UF)/h+2F=O(n log t/t). By conservation of fresh count minus one, sum n_i≤n+F. Hence F N_t≤n+O(n log t/t).

Now D_i=2^t−(t+1)n_i−a_i−c_i satisfies

    D_i ≤ δ_t N_t + d(m_i+l_i) + 2U + 2h.

Sum these bounds, add the upper pivot charges and use 0≤δ_t=O(1) from THREE-37. This yields

    2^r−(r+1)(N_r+1) ≤ (N_r+1)(δ_t+O(log²(t)/t)).

The difference in normalization between N_r and N_r+1 costs O(r/N_r), uniformly negligible here. Thus for every sufficiently large t,

    sup_{r≥t} δ_r ≤ δ_t + O(log²(t)/t).

Take t along a subsequence attaining the lower limit. The upper limit cannot exceed it, settling convergence. This one-sided comparison does not assign a matching two-sided convergence rate. The exact value of γ remains open.

## THREE-41 · Reverse replacement gives an effective rate

The earlier one-sided estimate has a converse. In fact

    |δ_t−γ| = O(log²(t)/t).

This settles the rate question in THREE-40c at the level of an upper bound on the error. The exact constant and optimal rate remain open.

**Promoting exhausted candidates.** Start with any winning state of height t with x fresh and A=a+c exhausted at the two ends. Write T=2^t. We will show

    (t+1)x+A ≤ (t+1)N_t + O(T log²(t)/t² + A log(t)/t).     (1)

Cut its policy after d=floor(log₂ t)−2 rounds, setting h=t−d, M=2^h, so 4T/t≤M<8T/t. In each prefix transcript cell i let x_i and e_i be the numbers of truthful fresh and truthful exhausted candidates reaching it. Let I_i count fresh candidates reaching it with a lie already spent. We have

    (h+1)x_i+e_i+I_i≤M,   sum I_i=dx,   sum x_i=x,   sum e_i=A.

Constant padding is allowed. Truthful prefixes are ordered, so at most two cells containing original exhausted candidates also contain truthful fresh candidates. All arrivals by error lie outside the truthful interval, on its two sides.

Tentatively promote p_i=floor(e_i/(h+1)) of those original exhausted positions to fresh and discard the other exhausted positions. Continue to use the original prefix tests on their positions, including after an error. This is permissible even on a previously impossible history by filling unused nodes with arbitrary threshold tests. Denote new erroneous arrivals by J_i, with sum J_i=d sum p_i. Since (t+1)x+A≤T, the total tentative population x+sum p_i≤T/(h+1)<M. Each particular candidate reaches a specified transcript in at most one way. Even if a cell loses all its truthful candidates during the following repairs, its exhausted arrivals alone fit. Deleting truths elsewhere only helps.

Put k=ceil(3 log₂ h), g=h+1−k and U=2^(h−k). The replacement rule of THREE-40 works also with exhausted candidates initially present: keep their comparisons until a subtree contains no retained fresh candidates, then include them in ordinary binary packing. Thus two additional exhausted ends totaling J can be accommodated by removing at most (J+2U)/g+2 truthful fresh candidates, rounded separately by side. If this requires more than are present, remove all, using the preceding population bound. Newly inserted exhausted candidates can be interleaved freely within each exhausted end because only their order type matters.

In cells with e_i=0 apply this rule to the old winning cell with J=J_i. In the other cells rebuild from a winning fresh population N_h and use replacement to pay I_i+J_i. Starting from y_i=x_i+p_i desired truths, the necessary deletions are at most

    135 y_i/(h+136) + (1/g−1/(h+136)) I_i
      + (J_i+2U)/g + 3.

Indeed N_h≥M/(h+136)−1 and M≥(h+1)y_i+I_i. If the number of retained truths is smaller than y_i, delete any excess including promoted candidates as needed and ignore the resulting reduction of arrivals elsewhere. This constructs a single policy, because the prefix tests are unchanged on retained positions.

Summing, the y_i term on rebuilt cells uses sum y_i≤(2M+A)/(h+1) by the two mixed cells observation. The I_i coefficient is O(log h/h²). The J_i term uses sum J_i≤dA/(h+1). Floor losses and per-cell constants cost O(2^d), and 2^d U=T/2^k. Consequently the resulting fresh population is at least

    x + A/(h+1) − O(T log²(t)/t³ + A log(t)/t²).

It cannot exceed N_t. Multiplying by t+1 and weakening A(t+1)/(h+1) to A gives (1).

**Apply to winning frontiers.** Use the normalized winning tree of THREE-39 at r≥t and n=N_r. As in THREE-40, the number F of fresh frontier nodes is O(nt/T), their total exhausted count S=O(n log t), and their fresh counts sum to n. Each has at most N_t fresh candidates by deletion, so F N_t≥n. Apply (1) at every frontier node and sum nonnegative deficits:

    δ_r n ≥ F δ_t N_t − O(F T log²(t)/t² + S log(t)/t)
           ≥ n δ_t − O(n log²(t)/t).

Together with THREE-40 this gives the claimed two-sided rate. No numerical extrapolation is used.

## THREE-42 · Store the changes in a row

The dense table was spending memory storing the same endpoint at consecutive arguments. In density.cpp the sampled height-19 rows (every 100th n starting at one, a capped at 23465) had 271,597 constant stretches across 5,394,527 entries. distribution.cpp tabulated successive width and jump pairs, saturating individual counts at 255. The largest 254 pair frequencies covered about 50.72%, so a one-byte dictionary with three bytes on misses barely improves two bytes per pair. The implemented alternative uses one byte each for width and jump when below 255, otherwise an escape and four bytes. Sorting the histogram for display produced a pipe-close diagnostic from head. The complete histogram and separate full frequency sum were unaffected.

For height r, H=2^(r−1), take a fixed n. Every nonconstant fresh split i+j=n supplies a corner

    (H−G_(r−1)(j,i), H−G_(r−1)(i,j))

in the plane of allowed leading and trailing exhausted counts. Skip a pair with a negative coordinate. In descending i the first coordinate increases weakly and the second decreases weakly by replacing fresh candidates by exhausted ones. Append these corners between two copies of the previous frontier at n shifted by H−n along the trailing and leading axes. The copies account for cuts through exhausted candidates. The left copy has right extent at most H−n since the old G is at least n; its upper portion dominates smaller crossings. The right copy extends from H−n horizontally and has trailing counts at most H−n. These observations justify concatenating in order and dropping dominated points. At a fixed n, i≤m and j≤m for prior capacity m, so each lookup needs at most the largest capacity of the preceding levels. As n increases each fixed row is queried at increasing arguments. Once n reaches m+i, row i can be released after use. The table stores lengths of the resulting constant stretches and the increments of consumed prefix. There is no numerical approximation.

stairs.cpp supplied the first implementation. tiles.cpp releases expired rows and evaluates the paired extrema in blocks of 128 rows. Both produced byte-identical pivot records to envelope.log through height 20 (stairs20.log and tiles20.log). The height-22 run with cut cap 86158 used 640,992,024 encoded bytes for its final stored height-21 frontier (stairs22.trace). This is encoded payload only, excluding the preceding layer and allocator costs. The additional C++ instrument is used for this table size; an ordinary Python reader can reuse the certificates.

For each executable compile with g++ -O3 -std=c++17 NAME.cpp -o NAME. For example run ./stairs 22 86158 > stairs22.log 2> stairs22.trace then python3 -B reduce.py 22 > merge22.log and python3 -B estimate.py 22 > bound22.log. The same two wrapper scripts read merge.py and bound20.py, respectively. The upper levels are unchanged. At height 21 the interval is (2.29838,2.37775), and at 22 it is (2.30871,2.36891).

## THREE-43 · Pay the intercept only for occupied space

The actual weight in the terminal subproblems permits a sharper combination of the same data. Let Q=2^t, and let S bound the total of both exhausted ends at the frontier divided by initial population (or initial mass n−1 in a losing tree). As in THREE-40 take

    S = min_d [d + 2Q sum_{l≥t+d} 3/ceil(N_l/2)].

Use any finite set of nonnegative d for the minimum. For l≥29, THREE-39 gives (2^l−l−1−106.1117)/(l+3.39444)≤N_l by the losing root bound, so N_l≥2^l/(l+4). The latter comparison follows by cross multiplication at 29 and the faster doubling of the exponential term than (l+4)(l+107.1117). Thus the count tail uses 6.01(l+4)/2^l, and E uses this times l.

Suppose D≥α n−K on winning rows. At a single row Q=D+(t+1)n+A with A total exhausted, so

    D ≥ α n − K ((t+1+α)n + A)/(Q+K).

Summing gives γ≥α−K(t+1+α+S)/(Q+K). For a losing row with D≤β(n−1)+J, the same identity gives Q−J−t−1≤(t+1+β)(n−1)+A. Hence the number of frontier rows charged J is at most initial mass times (t+1+β+S)/(Q−J−t−1) when the denominator is positive. Thus

    γ ≤ β + E + J(t+1+β+S)/(Q−J−t−1).

The search over slopes is only for convenient certificates. Check the selected intercept against every retained row with integer products. At t=22, python3 -B weighted.py 22 gives S=34209/3200 using d=9, (α,K)=(2.336346,341.345878), (β,J)=(2.338732,776.282352). The resulting interval (2.33341,2.34715) uses no additional endpoint search (weighted22.log).

## THREE-44 · Final depth-23 frontier in this calculation

Run the following after compiling tiles.cpp as in THREE-42 and retaining rows.log and depth.log. The main table is memory intensive. Its last frontier stored 2,267,968,730 encoded bytes (tiles23.trace); this excludes overhead and other live allocations.

    ./tiles 23 165518 > tiles23.log 2> tiles23.trace
    python3 -B reduce.py 23 > merge23.log
    python3 -B estimate.py 23 > bound23.log
    python3 -B weighted.py 23 > weighted23.log

The basic count bound gives (2.32070,2.36423). With occupancy weighting, Q=8388608 and d=9 give S=137437/12800. The selected coefficients (α,K)=(2.337009,431.210887) and (β,J)=(2.338631,902.238097) give

    250742698321278581 / 107379701899353600 ≤ γ
    γ ≤ 2243188395980146399138083306622498983925830590046253627 /
         957170867238472622202417133783890296645162520438374400.

Thus 2.33510<γ<2.34357. These slopes are convenient witnesses, not additional fitted terms in the search model.

## THREE-45 · Short offline replay

reader.py fixes those slopes, recomputes both intercepts from merge23.log, recomputes E and S with depth.log and uses precision_report to round outward. The lower enclosure starts at 8018006485892876504442142234064 times 3^−64 and the upper ends at 8047047778801589620901567656642 times 3^−64. The demonstration uses the exact planner to ask at cuts 10,15,18,20,19,18,17,16. SAMcalc bounded_replies returns list sizes 22,11,6,6,5,4,2,1. The false answer at cut 18 initially leaves the true number in the list with no error allowance left. See reader.log. No control_outcome returned.

## THREE-46 · Changing the direction of the question

A single threshold order is costly. In SAMcalc a high-first word has n signed cyclic readings. At every step choose channel j and ask whether its reading is at most an integer. Any one binary reply can be wrong. The whole word is unknown.

|trits|words|one fixed channel|any two fixed channels available|
|---|---|---|---|
|3|27|9|8|
|4|81|11|10|

A single channel uses a permutation of all the integer values and the ordered capacity table applies. The two-channel lower bounds follow from N(r+1)≤2^r for N words. For the upper bounds channels.py builds a decision tree for each pair and replays every word with no error and one error at each step. It also searches each singleton at the smaller depth (none succeeds) and all three channels at n=3. channels.log records the exact files and states visited. No local control_outcome returned.

The state consists of two disjoint masks of fresh and spent words. On an answer retain the correct fresh words as fresh and retain as spent both the matching spent words and the mismatching fresh words. Reject if more transcript volume is needed than remains. Enumerate cuts between successive active readings in each allowed order, merging only identical or complementary partitions. A constant question could be dropped and never improves the budget. This is an exhaustive decision recurrence with balance used only for search order. The implementation signals a state ceiling separately. None of the tabulated runs reached it.

## THREE-47 · One rare glance

How often is a second view actually needed? Reserve channel 0 as primary. With n=3 and depth 8, either second channel needs up to **four** appearances along a path. Eight alternate nodes suffice in the entire tree and fewer cannot work even with unrestricted per-path budget. With n=4 and depth 10, channel 3 need appear only **once per path**, at three nodes in the full tree. With two uses allowed it can be reduced to two nodes. Channels 1 and 2 each require two uses on some path; at this budget the minimum alternate node counts are seven and five respectively.

rareview.py and threeviews.py minimize alternate nodes by adding one for an alternate root and summing the two optimal child costs, decrementing both path allowances at an alternate root. The primary-only test is core.py room on the ordered residual budget vector. Primary-only completions are expanded and all paths checked against signed_readings. Results are rareview.log and threeviews.log. The earlier restricted search alternate.py uses the one-interval shortcut before the first alternate question and the general oracle afterward; its infeasibility sentinel is 2^r (alternate.log). alt4_3.json is a partial tree with primary-only subtrees left implicit. Full policy files rareN_J_K.json use n=N, second channel J and per-path allowance K. An internal node stores [channel,cut,yes,no], a terminal is the zero-based rank in channel-0 order. This differs from channels.py which uses lexicographic word rank.

**Newcomer example.** Run python3 -B tritgame.py. The word −+0+ gives SAMcalc readings [−37,23,−11,21]. On the second question the only alternate test asks if 21≤−7. Force the wrong answer yes. The rest of the tree uses channel 0 and still recovers the word. Compatible list sizes are 81,54,29,17,11,7,5,2,2,1 (tritgame.log). Supply another four-character word and a wrong step from 1 to 10, or 0 for none. These examples use no live service. No control_outcome returned.

## THREE-48 · One alternate reading scales to eight trits

All 6,561 eight-trit words can be identified in 17 binary questions with one wrong answer, using channel 0 except for at most one query to channel 7, and that query can wait until the tenth step. This is optimal: 16 steps would need 17·6561>65536 transcripts, and one order has capacity 6,444 at 17. Channel 0 alone works at 18. The depth curve in depth.log places widths 1,2,3,4,8,11,14 at a gap between the counting ceiling and single-order capacity at some r≤28. A gap does not automatically mean another channel can close it.

Here the useful shortcut is to stop building a decision tree as soon as an ordered completion fits. Before the alternate view use the three-count endpoint test. Afterward fresh candidates may be interleaved with exhausted ones, so use the arbitrary residual solver. pivot8.py tries the exceptional view only near the leaves, otherwise prioritizing a balanced weight split. A stored true terminal means complete by the corresponding ordered procedure. It does not mean that only one word remains.

Initial searches restricting the exception to the last seven questions reached 10,001 states at each other channel before stopping (pivot8.log). wider.py used a 120,000-state search budget and allowed the last eight, nine or ten positions. Channel 7 succeeded with 278,218,197 alternate nodes respectively. Channels 6,4,2,1 reached the search limit in those runs. These are computational ceilings. No optimum node count is inferred.

Run python3 -B play8.py on pivot8_7_8.json. The full branch traversal reaches 6,561 singleton truths and 118,098 complete truth/error transcripts. An early singleton with h steps left and its lie unused represents h+1 such transcripts; one already exhausted represents one. The 278 alternate nodes occur at steps 10 through 14 with counts 60,186,6,5,21 (play8.log). No local control_outcome returned.

## THREE-49 · Spaced error allowances

Suppose n fresh candidates are separated by exactly g exhausted ones per gap, with a leading and c trailing exhausted candidates. The endpoint recurrence generalizes because a threshold preserves the same internal spacing in each child. With H=2^(r−1) and r questions left, if the threshold selects i fresh and j of the following g exhausted, the yes side requires G_(r−1)(a,i)+n−i+j leaves. Choose the largest admissible i, then largest j. When 0<i<n the no side has n−i fresh and i+g−j leading exhausted. If i=0 after taking all a, the no side starts with no exhausted. The exterior cases of THREE-34 are unchanged. spacing.py includes the zero-depth and transcript bounds with g(n−1) internal spend.

Application outside SAM: send g unrestricted binary identifiers first, ordering candidates by repeated complete blocks of the 2^g labels. After the report, each block contains one fresh and g neighbors who have spent a lie. The same report has a fixed rank a among the g+1 active labels per block. Hence testing all a=0..g covers every order. Natural binary order realizes all these ranks by Hamming weight. The reported count is the number of complete blocks, not the population.

python3 -B spacing.py compares against core.py for n=1..5, a=0..3, r=0..6 where the volume fits, for each g listed in spacing.log. At 16 remaining questions, g=0,1,2,3,7 gives 3389,3238,3186,2913,2610 blocks. Subtracting 17+g from 65536 divided by blocks gives approximately 2.338,2.240,1.570,2.498,1.110 respectively. The extra cost does not decrease monotonically with spacing. No control_outcome returned.

## THREE-50 · Hitting the counting bound with a fixed prefix and an ordered finish

This construction permits fixed arbitrary binary probes before the adaptive threshold questions. It does not require those first probes to be signed-channel thresholds.

Write d=2^m−2 with m≥3, D=2^d, R=D−1 and k=D−d−3. Use four copies of every k-bit label, arranged along a line in eight blocks AABABABB. Each A is one copy of all even-parity labels, each B one copy of all odd labels. Ask the k label bits first. For any reply, each matching-parity block supplies one fresh candidate and each opposite block supplies k exhausted candidates. The two profiles are reversals. The population is 4·2^k=2^R/(R+1), the absolute transcript bound. Exactly d+2 ordered questions remain.

A singleton fresh with a exhausted before it and c after has perfect volume at depth r if a+c=2^r−r−1. It is resolvable at that volume precisely when a is a subset sum of 2^j−1, j=0..r−1. Follow the fresh truthful path. At a step leaving j questions the opposite branch receives that fresh candidate with its lie spent, leaving 2^j−1 places for exhausted candidates on the side cut away. Every slot must be used, and any subset assignment is realizable by successive cuts. Two consecutive fresh at the left edge can likewise use all space at depth r≥3 with 2^r−2(r+1) exhausted trailing. At r=3 repeat the comparison three times. To extend one step fit both fresh and their old trailing quota in the left branch and reserve two positions in the right branch for either lie.

In AABABABB orientation the profile is two fresh, k spent, one fresh, k spent, one fresh, 2k spent. Ask a prefix containing three fresh and 2D−3d−7 spent. The no branch has one fresh with d+4 spent before it and 2k after. Its depth is d+1. The yes branch has three fresh with the original k gap after the second and D−2d−3 trailing spent. Split this branch after the first two fresh and k−d spent. The left child is exactly the two-fresh case at depth d; the right has one fresh with d+2 leading spent at that depth. The singleton conditions hold because d+2=(2^m−1)+1 and d+4=(2^m−1)+3. The cut sizes lie in the indicated gaps for d≥6.

A smaller version works for every d≥3 with k=D−d−2 and two copies per label ordered AABB. Apply the two-fresh edge case immediately after the k probes. With k=D−d−1 and blocks AB the singleton edge suffices. These constructions explain why changing the arrangement can matter even with fixed prefix length and unchanged label frequencies.

## THREE-51 · Rank-only decoder and an eight-copy perfect family

Instead of storing a long binary string of allowances, store the number a_i of exhausted candidates before each fresh item, indexing from zero. At r remaining ordered questions, n fresh items and total volume 2^r, the exhausted count is 2^r−(r+1)n. Any perfect split taking i fresh to the left must take exactly

    j=2^(r−1)−n−(r−1)i

exhausted items there by the left child volume. Thus a_(i−1)≤j≤a_i with the exterior bounds zero and total exhausted. The two child rank arrays are the first i entries and the remaining entries shifted by i−j. The latter shift counts i new exhausted arrivals from the wrong side. For r≥2 incrementing the cut strictly increases left volume, so there is no branching search. A single fresh item can instead use the subset-sum rule from THREE-50; the positive terms 2^j−1 exceed the sum of smaller ones, so greedy subtraction is exact.

Set d=2^m−4 with m≥4, D=2^d, k=D−d−4. Ask k fixed label bits and finish with d+3 ordered thresholds. Use eight copies per label with blocks AABAABAABBABBABB. This again identifies 2^(D−1)/D candidates with one lie. By reversal it suffices to examine the eight fresh ranks

    (0,0,k,k,2k,2k,4k,6k).

Using the forced cut above take 6 fresh at the root, then 4 on the left and 2 on the left-left branch. These require respectively 4k−2d−4, 2k−2d−2 and k−d exhausted. The three resulting adjacent pairs have leading exhausted counts 0, d+2 at depth d and 2d+6 at depth d+1. The latter two are 2^m−2 and 2^(m+1)−2. An adjacent pair with 2^j−2 leading exhausted at full volume can be handled as follows. Keep both fresh on the left until depth j+1, cutting off full exhausted branches on the right. Then put both fresh on the right, cutting off the leading 2^j−2 plus two errors. Finish with the left-edge pair procedure. Here j≥3 and the stated depths allow those steps.

The original right child has ranks 2d+10 and 2D+2 at depth d+2. Take one fresh and 2D−d−3 exhausted. The singleton leading ranks become 2d+10 and d+6, respectively 2^(m+1)+2 and 2^m+2. Each is the corresponding Mersenne number plus three, and both satisfy the subset criterion. All cut counts are in their required gaps. traceperfect.log shows the splits for d=12,28. This uses an exact counting representation even when the population would be impossible to materialize.

## THREE-52 · Which parity layouts work?

For t extra ordered steps beyond d set k=2^d−d−t−1 and N=2^t copies. A layout is a word of N A and N B blocks. For A truthful the fresh ranks are k times the number of preceding B blocks, and conversely for B. blocks.py enumerates layouts starting with A up to t=3, d=3..6 with the general binary solver. perfect.py uses rank splitting for t=2,3, d=3..35. Both find AABABABB at d=6. At d=3..6 all three A-first patterns at t=1 work. No t=3 pattern worked there, but d=12 gives the eight-copy family. Additional successes for t=2 occur at d=21 and for t=3 at d=40 with a different word (grammar.log).

grammar.py reverses the decoder. In a subtree keep a common offset c so that each current rank is k v+c with integer v originally counting opposite blocks. Intersect the inherited range of v with 0≤k v+c≤total exhausted. For each possible i the forced j restricts left ranks to ≤j and right ranks to ≥j. Recurse on the left with c and the right with c+i−j, then concatenate. The matching ranks for the opposite parity are the counts of v≤u for u=0,…,N−1, so one set membership test decides joint feasibility. This grammar stores only viable partial layouts. Its explicit generation ceiling is reported separately from a zero result. No control_outcome returned for these offline comparisons.

## THREE-53 · Perfect searches have short fresh runs

In a binary ordered state call a candidate fresh if a wrong answer is still available and exhausted otherwise. Perfect means all remaining answer strings are needed (volume equality) and the state is solvable. If r questions remain, n fresh candidates and a total of e exhausted, then (r+1)n+e=2^r. Both children of a perfect state must be perfect, since child volumes sum to parent volume.

**Sharp rule.** At most four consecutive candidates are fresh. The first and last runs of fresh candidates have length at most two each, even with exhausted candidates before or after those runs.

1. A perfect state with any fresh candidate cannot have exactly two exhausted candidates after its last fresh. For r≤3 check by the singleton subset rule, the two-fresh case at r=3 having no exhausted positions. For r≥4 any fresh candidate taking the right branch would carry that same trailing count into a smaller perfect state, because all newly exhausted arrivals there come from the left. Otherwise the right branch has size at most n+2<2^(r−1), impossible. The strict inequality follows from n≤floor(2^r/(r+1)).
2. With exactly one trailing exhausted candidate the last two candidates before it cannot both be fresh. The small cases again follow by volume. If both go right the obstruction descends. If both go left the right child is too small. If separated, exactly one fresh goes right, and its child weight including all erroneous arrivals is r+(n−1)+1=r+n<2^(r−1) for r≥4.
3. If all fresh candidates are consecutive, at most two are possible. Follow them until first separated. Both children then have all their fresh candidates consecutive. Induct on depth so each side has at most two. Sending two to either side gives exactly two exhausted arrivals at the inside end of the other, impossible by step 1 and reflection. This argument starts at r=0 where a singleton fits.
4. Follow a rightmost fresh run to first separation. The right child's fresh candidates are all consecutive, hence at most two. Sending two right violates step 1 on the left. Sending one right leaves exactly one trailing exhausted candidate on the left, hence at most one remaining fresh from the run by step 2. Reflect for the leftmost run. Finally, any interior run at first separation leaves two edge runs, giving four.

The last step uses the order of candidates, not just a count. For instance the six fresh ranks (8,11,11,11,11,14) at r=6 have four consecutive in the middle. Split into two mirror images of (8,11,11) at r=5. Those reduce to the singleton and double cases. rigidity.py checks these ranks with both the forced decoder and independent room recursion and exhausts all perfect profiles through r=5. See rigidity.log. An earlier suggestion that every run had length at most two failed: the first three-in-a-row witness in island.py is (0,0,11,11,11,14) at r=6. Other groups can contribute additional exhausted arrivals. island.log and outbox.jsonl lines 36–40 retain the correction. No control_outcome returned.

**Consequence for grouped identifiers.** At full population 2^R/(R+1), R=2^d−1, suppose identical k-bit prefix labels occur together in the original order. Every reported prefix must leave a perfect state by disjoint transcript counting. Its fresh candidates are contiguous, so each label occurs at most twice. This forces k≥R−d−1. The AABB construction in THREE-50 meets it for d≥3. Without contiguity each label still needs at least ceil(m/4) separate original runs for multiplicity m. Interleaving therefore has a quantitative role.

## THREE-54 · A switchable comparator reaches the counting limit at eleven trits

Choose any signed_readings channel, compare its value to an integer, then decide which question to ask next. With one answer allowed to be wrong, **22 questions suffice for all 177,147 words**. Twenty-one fail by volume. Even at 22 a single order can handle only 165,518. The construction also reaches 17 at eight trits, where THREE-48 uses fewer channels.

SAMcalc supplies exact signed values. largebasis.py exports each unit input and checks 500 seeded words per width (largebasis.log). Linearity follows directly from the signed permutation of ternary place values. The installed menu has no search for minimax trees of these thresholds with one flip. The additional C++17 program many.cpp keeps each word index i as 2i+1 if still fresh and 2i if already contradicted once. With h steps left, F fresh among N candidates require W=N+hF transcripts. The yes child starts at F for an empty cut. Each exhausted word passed raises its weight by one and each fresh by h−1. Only cuts giving both children at most half the available space survive. Try these in increasing imbalance, then cyclic channel preference starting at step minus one modulo width. Backtrack on failure. This is constructive search, so a visit ceiling only ends that attempt.

The binary file is a preorder tree of signed 32-bit integers on this little-endian host. A positive entry is 1 + channel times population + threshold + floor(population/2), followed by yes then no. Entry −1 means one word or only exhausted words, solvable by ordinary bisection. Entry −2−j means one fresh word in channel j with a exhausted below and c above. It suffices that a subset of the numbers 2^i−1 for 0≤i<h sums into [a,2^h−h−1−c]. Indeed each comparison along the fresh path can send up to 2^i−1 exhausted words from the chosen side away with one copy of the fresh word now exhausted. Reserve whole blocks, discarding unused slots. Greedy from largest down maximizes the sum under the upper endpoint because each positive term exceeds the sum of its predecessors.

Independent verifier manyverify.cpp walks every word truthfully, then deviates at each explicit comparison and follows truthful answers thereafter. It checks uniqueness and capacity of each terminal, counting all h+1 remaining fresh possibilities analytically. See check8.log and check11.log for 118098 and 4074381 transcripts. Initial manyverify_initial.cpp failed to compile due to name collision with std::data. Renaming the input stream resolved it. No control_outcome returned.

Offline reproduction on this host, with assertions enabled, from the peer directory:

```sh
python3 -B largebasis.py
g++ -O3 -std=c++17 many.cpp -o many
g++ -O3 -std=c++17 manyverify.cpp -o manyverify
./many 8 17 8 1 1000000 many8.bin
./many 11 22 11 1 5000000 many11.bin
./manyverify 8 17 many8.bin
./manyverify 11 22 many11.bin
```

## THREE-55 · Play one path

Try `python3 -B glance.py +0-+0-0-+00 10`. The last argument selects the corrupted step (0 for honest). At the terminal, convert all observed thresholds to integer linear upper bounds by negating and subtracting one for strict reversals. Every unassigned trit contributes at most the absolute coefficient in either direction. Drop guaranteed inequalities and charge an error for each impossible one. Branch on a trit often leading an undecided inequality, pruning after two errors. Check completed words with SAMcalc. This avoids listing the population up front. It still reads a policy file and may scan many entries to skip subtrees. The example took 22 questions, visiting 1501 partial assignments and retaining 498 words at terminal entry (glance.log). check_glance.py exercises honest and all scheduled wrong steps on eight words at each width 8 and 11, 328 cases including late errors after early stops (check_glance.log).

## THREE-56 · The policy fits on a postcard

Keep the rule and record only when to break it. Regenerate feasible choices in the same order and take the first unless an exception says otherwise. codec.cpp encodes gaps between exceptional decision numbers in preorder and nonzero zero-based choice ranks as variable-length integers, with zero to end. The one-fresh shortcut is deterministic. With g++ on this host, codec.sh round-trips the original trees in 26 and 1473 bytes. Changing only the decoder's ordering convention for equally good cuts while encoding those trees under the new rule costs 1259 and 56783 bytes (codec.log). The original sort leaves ties unspecified.

Build the trees with ascending thresholds as the final tie break from the outset. portable.cpp uses stable sorting for this. portable.sh verifies the policies, encodes them, decodes them and compares bytes. At eight trits there are 11 exceptions among 7418 decisions, **33 bytes**. At eleven there are 569 among 209239, **1478 bytes** in place of 1673916 (portable.log). This counts policy data only. The reader supplies the rule, dimensions, basis and decoder, and spends computation rebuilding choices. The full tree uses host byte order. The exception stream uses bytes. No control_outcome returned.

```sh
g++ -O3 -std=c++17 codec.cpp -o codec
bash codec.sh
g++ -O3 -std=c++17 portable.cpp -o portable
bash portable.sh
```

The codec includes many.cpp with its main renamed and unused, which can produce a missing-return compiler warning for that renamed function.

## THREE-57 · Optimal questions for every width through fourteen

For an unknown full balanced ternary word, choose one signed_readings channel and one binary threshold per step, adaptively. One response may be wrong. The exact worst-case minima are

|trits|1|2|3|4|5|6|7|8|9|10|11|12|13|14|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|questions|5|7|8|10|12|14|16|17|19|21|22|24|26|27|

For widths ≥3 the first r with (r+1)3^n≤2^r works. At widths 5,6,7,9,10,12,13 even one channel suffices by depth.log. Widths 3,4 use THREE-46, width 8 uses THREE-48 or THREE-54, and 11 uses THREE-54. At one trit there is only one channel and four questions fit two words by the exact ordered capacity. At two trits even arbitrary questions cannot fit nine words in six steps. One first branch has at least five fresh, hence weight ≥9+5·5=34>32. Five and seven questions respectively suffice in one order.

Fourteen trits leave only 294596 unused transcripts out of 134217728. A single order holds 4423992 words. Switching orders fits all 4782969. The independent verifier counted 133923132 transcripts via 11529237 explicit policy nodes and the terminal lemma (check14.log). A worked path uses 661 partial assignments to find the last 128 candidates (glance14.log). Use the build commands from THREE-54 and run

```sh
./many 14 27 14 1 35000000 many14.bin
./manyverify 14 27 many14.bin
python3 -B glance.py +0-+0-0-+00-++ 16
```

## THREE-58 · Index the exceptions by the answers

An exception's preorder number can require walking an entire skipped subtree to find it. addresses.py converts to binary heap addresses (root 1, yes doubles, no doubles and adds one), sorting by address and encoding gaps plus ranks as in THREE-56. Run `python3 -B addresses.py 8 11`. The resulting path8.dat and path11.dat use 34 and 1524 bytes (addresses.log). The exception depths measured from zero are 12–13 and 15–18 respectively.

cubes.py follows these addresses from a single all-wildcard word. Signed comparison visits trits in a known order, fixing the first differing digit while leaving later digits free. This partitions each wildcard group disjointly. Contradicted fresh groups remain as exhausted, contradicted exhausted groups disappear. Weighted select descends in channel order, splitting the mass of a wildcard equally among three possibilities. With F fresh among N and r steps, the contribution above the base F is r−1 per fresh and one per exhausted. For a requested zero-based rank a it suffices to try a+1 cuts on either side of half this total per axis since imbalance is monotone on each side. The one-fresh terminal can be solved anew after each comparison. Try `python3 -B cubes.py +0-+0-0-+00 10`. The worked path in cubes.log peaked at 1356 groups for a population of 177147. This partition can fragment. The next construction gives a uniform polynomial bound.

## THREE-59 · A polynomial inverse for arbitrarily many signed comparisons

**Small example.** For n=11 and seven reported comparisons in census11.json, 10611 words agree with everything and 41366 disagree once. Channel 6 at −24362 splits the combined list after word 25989. One can find this threshold without generating the list. For n=128 with 48 comparisons and up to three errors, census.log counts all four error classes and selects a median with 63399 states, at most 863 in any layer. Run `python3 -B census.py`. The script also appends each possible answer separately. The two resulting counts at error i must sum to the original counts at i and i−1 together, taking negative indices as zero.

**Input.** Use the n primary SAMcalc signed_readings channels for n high-first trits, q triples (channel, integer cut, reported Boolean), b allowed mismatches. The comparison is ≤. Arbitrary repeated, conflicting, or adaptively obtained triples are fine for a fixed observed path. Each channel j compares trits in this order, using zero-based indexing:

    x_j, −x_(j+1), …, −x_(n−1), x_0, …, x_(j−1).

This follows from the signed_readings loop with one trit per block. The coefficient is ±3^((j−i−1) mod n), negative exactly when i>j. diagram.py reads and checks the entire basis with SAMcalc. Inside the range, each threshold therefore has exactly one physical word u giving equality. Outside the range its truth value is constant.

**Construction.** Read x in physical order, building a ternary decision diagram one layer per trit. After k digits merge prefixes with the same number of decided mismatches and the same pending comparisons with their tags. Drop a prefix above budget. For j≥k the comparison is pending and its tag is the three-way comparison of x[:k] to u[:k]. For j<k it stays pending only if x[j:k]=u[j:k]. In that case its tag compares x[:j] to u[:j]. When extending a prefix before j, refine an equal tag by the new trit. At or beyond j the first physical difference resolves the query, reversing sign strictly after j. If none appears, use the stored tag at the end. This proves the transitions by induction and preserves multiplicities even when answers were wrong.

**Why few states?** Among the pending started queries choose one with longest matched suffix, if any. Its identity alone determines which other started queries match, by suffix comparison against that known string. This gives at most q+1 patterns. For a fixed pattern, tags compare the full prefix against at most q cut prefixes. For a started match this works because the trits after the tagged part and before k coincide. The rank, distinguishing equality, has at most 2q+1 possibilities. Consequently the width is bounded by

    (b+1)(q+1)(2q+1)

plus a rejecting sink. The explicit algorithm scans up to q pending entries per transition and stores layer edges and multiplicities. Its expected dictionary work is O(n(q+1)^3(b+1)) elementary record operations, plus basis setup and integer costs. Counts may require Θ(n) bits. The bound concerns the size of an inverse for one history. It does not enumerate possible histories.

**Weighted order statistics.** Give each final cost i a nonnegative integer mass w_i per word. Compute prefix counts forward and completion masses backward. In channel j begin with the distribution of all prefixes at layer j. Pick digit j by summing prefix count times child completion mass in each of the three branches. Carry only the selected digit's forward distribution. Continue, reversing order after j, until the physical suffix is fixed. Run the backward pass again with just that suffix permitted, then descend from the root to j for the low-priority prefix. This is linear in the edge count per selection with arithmetic on counts, even for a channel unrelated to the previous observations. The returned end rank and point mass also give both adjacent cuts around a desired balance.

No installed operation supplies this signed comparator inverse or its rotated weighted median. diagram.py is an additional algorithm using the unmodified engine. test_diagram.py compares to explicit SAMcalc enumeration on 800 seeded histories over n=1..8, b=0..3, testing zero weights too (test_diagram.log). No control_outcome returned.

## THREE-60 · The width bound is sharp, even for just acceptance

Take 0≤b<q. For worst-case histories on n≥2q trits, the minimum possible maximum layer width of a deterministic left-to-right acceptance diagram is

    Θ(q² min(b+1,q−b)).

For the upper bound one may invert every reported answer and complement acceptance at budget q−b−1. That shortcut applies to acceptance. For an entire histogram use THREE-59 directly.

**Core lower construction.** Write m≥2, e≥0, L=ceil(log₃ m). In this paragraph use digits 0,1,2 for −,0,+. Write C(t) for the L-digit ternary encoding of t, U(i) for m zeros except a 1 at position i, and D(r) for r ones then e−r zeros. A vertical bar separates prefix and suffix. Use these m²(e+1) prefixes and two families of probing suffixes for 0≤a,i,t<m and 0≤r≤e:

    C(t) D(r) U(i)  |
                     | D(0) U(empty) C(a) D(e−r)
                     | D(e−r) U(a) 0^L D(0)

Here U(empty) is all zeros. Require each digit in the three D blocks to be zero, using 3e leading-digit comparisons with the largest channel value starting in digit zero. Thus the probes spend exactly e errors with a prefix having count r. For each i use an early channel starting at position i in the prefix U block. Take the cut to be the signed value of

    2^(L+e) U(i) | D(0) U(empty) C(i) D(0)

where powers in these word formulas denote repetition. Similarly take one late channel per a starting at position a in the suffix U block, with cut given by

    C(a) 2^(e+m) | 2^e U(a) 0^L D(0).

All reports are yes. Every early channel except i accepts immediately by its leading digit. The active one accepts exactly when the physical suffix is at least its cut suffix because signs reverse, and equality leaves maximal prefix digits in the cut. Thus the first probe tests i≤a, with all late channels accepting. The second probe always passes early and activates exactly late channel a. Its remaining high-priority digits agree, so its tail tests t≤a. This distinguishes every pair with the same r. For different r use the first probe at a=m−1 tailored to the smaller r. It accepts that prefix and the larger r already exceeds budget. No two prefixes can share a state.

**Parameters.** By complementation take b≤(q−1)/2. Choose e=min(b,floor(q/6)), m=floor((q−b−2e)/2). For sufficiently large q, m=Ω(q) and e+1=Ω(b+1). Pad 2m+3e reports by b−e always-wrong reports and any remaining always-right reports. The length 2(m+L)+3e fits n≥2q for sufficiently large q. Extra positions may be inserted at the join with zeros on tested words, zeros on early cut words and twos on late cut words. Every intermediate position there preserves distinguishability. This also gives the corresponding worst-case order n times the width for layered diagrams counting all positions.

lower.py first duplicates every gate b+1 times for fixed b. sharp.py uses the independent error counts above. Both compare residuals by bottom-up merging of identical outgoing triples. The latter collapses all accepting costs into a single terminal. At m=15,e=8 it finds 2161 distinct accepting-continuation languages at the join versus the proved lower bound 2025 (sharp.log). Direct SAMcalc probe checks cover the listed cases m≤6 in sharp.py and m≤10 in lower.py. No control_outcome returned.

### THREE-52b · Extended grammar scan

For d=4..64, t=2 gives A-first joint hits exactly at 6,14,21,30,37,45,52,62. At t=3 the hits are 12,28,40,60. At t=4 none occur. At t=5 there are no hits in completed cases. The 100000 intermediate ceiling interrupts d=5,6,8,10,14,16,19,20,24,26,30,32,36,40,44,47,50,56,58,62,64 (grammar.log). Each interrupted case is unresolved by this enumeration.

## THREE-61 · A pocket decoder

Run `python3 -B pocket.py +0-+0-0-+00 10`. With the address table path11.dat and no stored tree, this recovers the original word using 22 observations and a peak of 343 diagram states in a single inverse (pocket.log). It builds one new diagram for each reported history. The observations in the demonstration come from a separate SAMcalc simulation of the hidden word. In dialogue the solver only sees answer(j,t,step).

Use the weighted order statistics of THREE-59 with masses r−1 and 1 to find the choices of THREE-58. For one fresh candidate the function through sums skipped masses along its physical suffix followed by its prefix, giving the side counts in any channel. When terminal completion is possible, choose a feasible axis anew and make a cut preserving the one-fresh lemma. If the fresh candidate is again present it still has at least that axis available. Otherwise the remaining questions are noiseless. path_test.py walks stored trees independently. It compares all 7418 explicit decisions at width 8 and 784 at width 11 including every one of its 569 exceptions (path_test.log). No control_outcome returned.

## THREE-62 · Restrict the available readings

Run `bash few.sh` after building portable, manyverify and codec as in THREE-56. Nine consecutive channels 0..8 suffice at eleven trits with one error and only 22 comparisons. Ten work too. The corresponding sparse data use 6757 and 2530 bytes. The two-million visit bound was reached for widths of the channel set 2 through 8 (few.log). The restricted program checks the one-fresh shortcut only on these axes. Exhausted-only leaves may always finish on channel 0. No control_outcome returned.

## THREE-63 · Spread the channels and cap local search

Run `g++ -O3 -std=c++17 spread.cpp -o spread && bash spread.sh`. For m channels use positions floor(11j/m), j=0,…,m−1. At m=4 through 8 the solver succeeded and the verifier accounted for every transcript. Two and three hit a 20-million visit ceiling. At four the axes are 0,2,5,8 (spread.log).

A difficult small subtree can consume almost all the search. In budget.cpp a call with r steps remaining sets a local stopping point at entry visits + factor times 2^r, subject to any earlier ancestor stop. Stop trying new cuts there once the count reaches it. An individual descendant or a sibling check can overrun this threshold, so it is a search heuristic. `g++ -O3 -std=c++17 budget.cpp -o budget && bash budget.sh` tries factors 1,4,16 subject to the global 65-million limit. With three axes including 0, pairs (3,7), (4,7), (4,8), (5,9) succeed at 4 and (2,7) at 16. All successful trees pass the independent verifier. Pairs (3,6),(2,6) stayed inconclusive at all three trial factors and all lower attempted factors for the successful pairs were inconclusive (budget.log). No control_outcome returned.

## THREE-64 · Carry the large tree in 49703 bytes

After the THREE-56 builds, run `bash portable14.sh` then `python3 -B addresses.py 14`. At fourteen trits the stable tree has 5760454 explicit decisions and 19696 exceptions. Preorder data use 47450 bytes. Answer addresses cost 49703, covering exceptional depths 16 to 23. All 133923132 transcripts are accounted for by manyverify.cpp (portable14.log). Run `python3 -B pocket.py +0-+0-0-+00-++ 16`. It needs the address file and Python modules but no full tree. This path used 27 questions, at most 559 diagram states at once and no exceptional decisions. path_test14.log compares 563 decisions with the full tree including 400 exceptions. No control_outcome returned.

## THREE-65 · An existing way to count arbitrary comparison paths

There is also a direct histogram route in SAMcalc 3.1.0. Give compatible_words an exact multiple of n slots. The channel sequence then repeats the n primary readings. Fill each reported yes with [−M,t] and no with [t+1,M], M=floor(3^n/2), substituting an interval entirely above M for an impossible outcome. Erase unused slots with None. Grouping the observations by channel preserves the number of disagreements. A shorter partial row would change the channel definition. bridge.py applies this placement and compares **all** coefficients to the deterministic diagram, including repeated and impossible reports at n=3. The original graph at 128 trits has peak width 703 and 89984 cells. The deterministic diagram for all 49 counts has 724766 states. The original trace scans starts separately. These are different state representations. Neither width alone measures total work.

The compressed route below builds on the reflected trace in the staged engine (_intervals, _graph, _hist) and Run 115 F115-60 and F115-132. It changes where the cuts go and allows many trits to pass in one operation. Weighted order selection and direct decision diagrams remain additional operations.

## THREE-66 · Count words by cutting at the words themselves

For three high-first trits, the raw integers −13 through 13 fill a ring of size 28 except residue 14. Tripling rotates to the next reading with a sign change on the wrapped trit. Three rotations negate the original residue. This almost-complete ring saves work at any width.

**Raw coordinate.** Put N=3^n, R=N+1 and let x be the balanced integer with the original trits. The raw coordinate at position j is 3^j x modulo R, centered. Multiplication by three pushes the first digit to the back negated, because N=−1 modulo R. All residues except the fixed hole R/2 are words. The unmodified samcalc_v3_1.py function _intervals converts each band to a union of at most three ordinary integer intervals at its raw position. For a primary leading block v with lower place factor H it reverses the rest, taking raw y to 2Hv−y. For an auxiliary channel raw y is already the reading. This includes blocked channels and erasures. Give the hole the cost computed by the same interval tests and subtract it at the end.

**Minimum number of transported integer cuts.** At each observed site j compute the piecewise constant total miss count. For every actual change from x−1 to x around the ring, join the two residues (x−1)3^(−j) and x3^(−j) modulo R by an edge. The inverse multiplier is −3^(n−j). Choose some origin residues as cuts and transport them along the ring to each observed site. Evaluate these singletons separately, requiring only that all interior integer residues of each open arc have equal local cost. This is possible exactly when every edge meets a cut. Necessity follows because two adjacent noncuts lie in the same open arc. Sufficiency follows by walking along its interior.

The graph is bipartite because R is even and all steps are odd. arc.py augments a matching along alternating paths. From unmatched even vertices follow unmatched edges to odd vertices and matched edges back. Take unreached even and reached odd vertices. They cover the graph, since an edge from a reached even vertex must reach its odd endpoint too. No unmatched odd vertex is reached, by maximality under augmentation. Every matched edge contributes exactly one endpoint and there are no other chosen vertices. A cover cannot be smaller than a matching, so this is optimal in the stated class. When no edge exists the algorithm supplies one bookkeeping cut. This optimization is for the aggregate cost and this representation of the hole.

**Skip to the next observation.** Keep layer 0 and just the observed positions. Between positions j and k let D=3^(k−j). Extend an open arc (a,b) in increasing coordinates across the seam if necessary. Its image is the interval (Da,Db) modulo R with multiplicity. Both ends are cuts of the next layer. If their new sorted indices are l and r, every destination arc i occurs

    floor(Db/R) − floor(Da/R) + [i≥l] − [i≥r]

times. This formula also works for a single cut. Each source adds one common amount and two differences to the next layer. Prefix summation gives every output. Charge the local cost before propagation. At position n take the reflection of the starting arc, reversing the endpoints.

**Why the trace counts once.** Split an image into copies of destination arcs. For a particular route and choice of copies, inverse branches compose to a contraction of slope 1/N mapping the final arc into the starting arc. Precompose with reflection. The resulting decreasing map on the closed starting arc has one fixed point strictly inside, since it has negative slope and maps the interval into itself. At that point Nx=−x modulo R, so x is an integer. Conversely, multiplication by D permutes integer residues and maps cuts bijectively onto cuts. A noncut integer never hits a cut and therefore selects exactly one route. Arcs without interior integers cannot contribute to a closed route. Restore the separately evaluated cut atoms and remove the hole once.

**Cost.** For K chosen cuts and s retained stages, one start costs O(sK) packed arithmetic operations, all starts O(sK²). K≤max(1,6q) for q nonerased bands. Local union preparation, matching, sorting, reading input and big integer costs are additional. Histograms use base 2^bit_length(R) and ordinary integer arithmetic modulo the base to power b+1 for the first b+1 coefficients. The final coefficients are below the base, so intermediate carries cannot change the recovered coefficients. arc.py uses SAMcalc powers of three and interval conversion. The installed menu has no minimum transported cut cover or skipped-stage reflected rank selector.

**Checks.** test_arc.py compares all coefficients and a truncated trace on 525 seeded inputs of n=1..7 with direct signed_readings enumeration, also comparing 21 with compatible_words. arc_census.py agrees with the full diagram at widths 11,64,128. At 128 it used 107 cuts and 48 stages. At 4096 trits and eight comparisons, 26 distinct edges give 19 cuts and nine stages. The full histogram took about 0.041 process seconds here including padded band creation and compilation, excluding the independent first moment check and serialization. The first moment is the sum of the losing population of each comparator, which is known because each reading permutes the range. These timings are examples on one host. No control_outcome returned.

## THREE-67 · Select by whole turns

A rank can now jump thousands of trits. To request primary order j, use its raw coordinate as origin, negating coordinates at observed sites reached after wrapping past n. Rotate the cuts and add the seam 0, hole and the two boundaries separating leading trit runs. Rank the individual atoms and open arcs by their signed values. Within a run the signed order decreases with raw residue. Ignore the hole.

Assign each cost h an integer mass w_h≥0, zero beyond the supplied vector. For each starting arc compute completion masses backwards, initialized to w_h on its reflected destination at the last layer and zero elsewhere. For each source arc charge its local cost and use the formula in THREE-66 with **prefix sums** of the successor masses. This yields the starting arc's total. For a desired one-based rank choose the corresponding atom or arc. For an arc switch to increasing raw order by replacing the within-arc rank t by mass+1−t.

For one transition, let P be the successor prefix sums at the updated cost, S the total and l the index where the image begins. Divide P[l]+t−1 by S. Add the quotient to floor(Da/R) to obtain the absolute turn z. The remainder selects the successor by a prefix lookup and gives its local rank. This is valid because the path copies are in increasing raw order and each carries exactly its successor's completion mass. Repeat on just the selected path, accumulating y←Dy+z from zero. The selected initial raw residue is y+1, since the final coordinate is Nx−Ry=R−x. The inserted seam excludes zero from these open arcs. Convert back by the inverse multiplier and SAMcalc int_to_trits. This also returns the ending rank of a repeated word under integer weights. Setup costs O(sK² times the weight-vector length) count operations. Replaying the chosen start with saved prefix sums costs O(sK times that length) plus the turn divisions, output and integer costs.

Run `python3 -B test_unrank.py` for 224 seeded band cases with varying weights, checks against ordered enumeration and exact end ranks. Then `python3 -B arc_census.py` and `python3 -B far.py`. With eight reports at width 4096, at most two errors and requested primary channel 1001, the surviving population has 6488 binary digits. The selector used 22 cuts, nine stages and about 0.047 process seconds to prepare. The first, middle (lower median) and last words each took about 0.004 process seconds to select here, excluding checks. See far.log and far.jsonl. For each word, full SAMcalc readings checked the value and two mismatches. Adding the selected threshold gives a rank check by a separate census. If A_i is the old count, G_i its part at or below the threshold and B_i the new count after reporting yes, then B_i=G_i+A_(i−1)−G_(i−1). Recover G_i successively and sum through i=2. No control_outcome returned.

## THREE-68 · The uncertainty in all 4096 trits from six logarithms

Suppose the unknown word is uniform and comparison i independently flips its answer with known probability p_i. For the observed path the unnormalized posterior mass of a word is a product of factors. After clearing one common denominator per test, these are integers A_i for agreement and B_i for disagreement. Allow arbitrary such nonnegative factors. Compute Z, the sum of products over words, and M_i, the part of Z where test i disagrees. If Z>0 then the posterior probability of a wrong answer at i is M_i/Z. The whole posterior entropy in nats is

    log Z − Σ_i [(Z−M_i) log A_i + M_i log B_i]/Z.

Omit zero-weight terms. The formula follows by expanding −Σ p log p on positive-mass words. It needs the marginals of disagreements even when those events are correlated in the posterior. The observation sequence may be adaptive if probe selection itself contributes no information beyond past reports.

**One trace, all the marginals.** To keep individual test flags, transport cuts covering every individual jump, allowing redundant boundaries. At an arc multiply its incoming mass by the product of the local factors. Propagate that mass by the full-turn and difference rule. For each starting arc remember these incoming values. Initialize reverse values to one on its reflected target and zero elsewhere. Give each previous arc its local factor times the sum of successor values with winding multiplicity. Compute the sum in constant arithmetic operations per arc using successor prefix sums. Incoming mass times reverse value is the total complete flow through this arc for the chosen start. Add that flow to each locally disagreeing test. Add atom contributions and subtract the hole once. This works even with zero factors, with no division by local weights. For s retained stages, q tests and K cuts, propagation and marginal collection take O((s+q)K²) arithmetic operations and O(sK) mass storage per start, plus flags. Integer sizes depend on n and the factors.

**Offline checks.** Run `python3 -B evidence.py`, `python3 -B post_check.py`, then `python3 -B compare_post.py` on the retained native returns. The independent check reorders the small population before each SAMcalc update_threshold, comparing exact normalized probabilities, Z and every M_i for 144 seeded cases with n=1..6. Two disjoint mandatory bands at one trit have zero mass (post_check.log). There is then no posterior entropy. No control_outcome returned.

**Live SLC.** Use native GEN5_LOG_EXPRESSION for exact reduction and GEN5_LOG_EVALUATE for enclosures, each at 192 bits. For three trits the four probes give Z=1123 and disagreement masses (235,151,267,919). THREE_POST_3 reduces to three logarithm atoms. THREE_POST_3_VALUE and the independently enumerated 27 probabilities in GEN5_ENTROPY return THREE_POST_DIRECT give overlapping intervals in (2.5723616501006119144230223, 2.5723616501006119144230224).

For the fixed eight reports in arc4096.json use independent flip probabilities with numerators one and denominators (9,7,5,4,13,14,15,16). This reinterprets those observations under a stochastic model. It uses all words, including those with more than two disagreements. The 22-cut calculation gives 6508-bit Z. Reports two and seven have posterior disagreement probabilities about 0.52074 and 0.61620 (evidence.log). THREE_POST_4096 reduces the entropy to six atoms. THREE_POST_4096_VALUE encloses the result strictly between 4497.4373630237837103099090987 and 4497.4373630237837103099090988 nats. All five returns completed. No control_outcome returned. See compare_post.log for outward rounding by integer arithmetic, and RESULTS_INDEX.md for the task and return file pairs.

## THREE-69 · Which reading would you ask for next?

For a binary observation through the same symmetric flip probability p whatever the chosen test, let u be the posterior mass fraction below or equal to the threshold. Its mutual information with the hidden word is h(p+(1−2p)u)−h(p), with h binary entropy. Symmetry and concavity make proximity to half optimal. At p=1/2 all tests tie. The result concerns one next observation.

posterior.py combines individual local factors with the turn quotient from THREE-67. In reverse, simply multiply by each local factor, starting with one at the target. In the forward rank descent each successor count must also be multiplied by the product already accumulated through this stage. Locate the first item reaching half the mass. The optimal internal cut is immediately before or after that item. For the lower cut, if some intervening items have zero mass, select the last positive item before the median to get the earliest possible tie. Respect both ends of the permitted cut range. test_posterior.py compares integer masses and optimal cuts to SAMcalc posterior_query, with 345 nonempty channel cases across 120 random schedules at n=1..6. No control_outcome returned.

## THREE-70 · Five units apart on a 6508-bit scale

Run `python3 -B scan.py 3 4096` and `python3 -B loss.py` after evidence.py. For the three-trit posterior of THREE-68, order 0 with cut −6 has imbalance 3, versus 17 and 149 for the best cuts in orders 1 and 2. For the 4096-trit example the unique best channel is **3982**, with yes mass minus no mass **5** out of the 6508-bit total. Runner-up channel 432 has imbalance 31. The full scan took 104.03 process seconds here including output, at exact integer precision. scan4096.jsonl line 3983 stores the entire cut. The separate flow calculation in loss.py appends the binary test with equal likelihood factors, so its disagreement marginal gives the original no mass. Neighboring cuts have signed differences −235 and 245. No control_outcome returned.

**Measure the tiny loss directly.** Set x=(1−2p) times the signed imbalance divided by Z. Expanding the derivative of the entropy loss at zero by the geometric series and integrating gives, for |x|<1,

    log 2 − h((1+x)/2) = Σ_{k≥1} x^(2k)/[2k(2k−1)].

Consequently the gap to an ideal half split for that same noise level lies between x²/2 and x²/[2(1−x²)]. Avoid subtraction of two almost equal entropies. With p=0 the large example's gap is between 2.7482981787956345385129716 and 2.7482981787956345385129717 times 10^(−3917) nats. For p=1/10 the corresponding mantissa is between 1.7589108344292061046483018 and 1.7589108344292061046483019. loss.log uses SAMcalc ScaledTernaryBall at 160 trits and retains the adjacent integer bounds. These are model information gaps for the specified constructed input.

## THREE-71 · Exactly two channels for eleven trits

At optimum depth 22 in THREE-57 the minimum number of available fixed primary axes is two. One axis holds 165518 words. With axes 0 and 5, `./budget 11 22 2 1 300000000 dual11_5_64.bin 64 0 5` gives a 441671-node policy verified for 4074381 transcripts with `./manyverify 11 22 dual11_5_64.bin`. In pair.sh all ten nonzero choices for the second axis stayed inconclusive with each of factors 1,4,16 before this success at 64 (pair.log). No control_outcome returned.

Additional attempts with offsets 1 through 4 at factors 64 and 256 remained inconclusive (extrapair.sh and extrapair.log). No control_outcome returned.

To transport any working pair, rotate the hidden trits with the wrapped prefix negated. Raw values at corresponding positions agree until the seam and then acquire a minus sign. The primary block reversal commutes with negation. A negated reading ≤t is the complement of the original reading ≤−t−1, so translating both answers and tests preserves the number of lies. Thus unordered pairs at the same cyclic distance have the same capacity.

## THREE-72 · Stream the limiting-cost frontier

For the THREE-42 computation the full frontiers become larger than the memory allowance. stream.cpp emits the same staircase format to a transient file in the working directory, with row starts and the first consumed prefix in memory. Each cursor reads 512-byte chunks as its argument increases. The tiles use larger buffers for the repeatedly scanned rows. Only the current and next staircase files coexist. Each temporary has its directory entry unlinked on opening and is released on close. The retained pivot extrema suffice for evaluating the inequalities.

For winning pivots x+y=n, interchange x and y, so one triangle suffices. For losing pivots indexed as (i,j) with fresh count i+j and overlap one, the corresponding symmetry is (i,j)↔(j−1,i+1), so i<j suffices including the capped outer column. The compiler must keep assertions on. `g++ -O3 -std=c++17 stream.cpp -o stream` then `./stream 20 23464 > stream20.log 2> stream20.trace` produced a byte match to tiles20.log. No control_outcome returned.

## THREE-73 · When a median gets stuck, count the direction of error

A hidden number is uniform on 0,…,7. A sensor is equally likely to give all correct answers or all wrong answers, independently of the number. After asking “at most 3?” every number still has equal probability. Choosing the ordinary posterior median again gives exactly the same report. Repeat for any number of rounds and the eight possibilities remain.

**Signed balance** recovers the number in four questions. Ask anything first. Now each possible number has one compatible sensor polarity and all are equally likely. Give a candidate weight +1 if the sensor would be correct and −1 if reversed. Seek a prefix with sum closest to half the signed total. With an even number of candidates the total is even and unit steps from zero to that total must hit its halfway point. The two reports then have equally many possibilities. Empty and full cuts give complementary effects, so allowing the full prefix suffices. A constant question is informative when the polarity is unknown.

This works for 2^(T−1) candidates in T questions for any T≥2. Every first cut ties under the signed rule. After a median first cut the second can be constant. Alternatively a constant first question reveals the polarity immediately. The conventional median has an unbounded loss in this model even though the error vector is independent of the hidden number. polarity.py traverses the answers for T=2..10, using SAMcalc posterior_query on the actual marginal each time. At T=10 the conventional route has two cells of size 512. Both signed and constant-first plans have 1024 singleton cells (polarity.log). No control_outcome returned.

## THREE-74 · A horizon-independent guarantee against arbitrary binary questions

**Model.** X has a finite ordered alphabet. The pair (X,E) has any specified joint probability law, E a binary vector of T errors. Each report is the truthful bit XOR the corresponding error bit. The law is fixed independently of the choice of strategy. Errors may be correlated across time and with X. An unrestricted competitor may ask any binary question about X selected from earlier reports. Threshold strategies include the full prefix. Work in natural logs unless otherwise specified. Independent random seeds available to the decoder may be conditioned on.

**Claim.** At every fixed horizon T, signed balance leaves less than 0.805 nats more expected posterior entropy than even the best unrestricted strategy. More strongly, couple the strategies on the same (X,E), and let Z and Z* be their realized posterior surprises, the negative logs of the probability assigned to the true X. Then

    E[(Z−Z*)_+] ≤ c sqrt(1−Σ_i π_i²),    c=max_{v>0} log(1+v²)/v < 0.805,

where π is the initial distribution of X. No search over future questions is needed. Access to conditional probabilities is needed. A general joint table may itself be large.

**Signed algorithm.** For each observed prefix y of length t define m_i=2^t P(X=i,Y[:t]=y), m=Σ m_i. For a fixed i, the past report string determines exactly one past error string, by replaying the choices. Let r_i be one minus twice the conditional probability of the next error given that prefix and i. Use zero contribution for absent candidates. Ask at the prefix of candidates whose cumulative signed mass g_i=m_i r_i is nearest to half the total signed mass. Each child has new total m±δ with

    δ = 2 Σ_prefix g_i − Σ_all g_i,       |δ| ≤ max_i |g_i|.

Even with negative weights, the path of partial sums joins zero to the total, so a step crosses half. Choose its nearer endpoint or any closer prefix. Each individual m_i becomes m_i±g_i, with the orientation determined by the question. Under common independent noise the weights are a common multiple of the ordinary posterior, so SAMcalc posterior_query provides the cut (with all cuts tied for a fair flip). Differing conditional polarities require the signed extension.

**Collision proof.** Average over artificial fair report paths, including unreachable prefixes of zero mass. The mean increment in m² at a node is δ². The mean increment in Σ m_i² is Σ g_i², at least as large. Thus the expected difference never increases from 1−Σπ_i². At a terminal path let w=m_X. Because the transcript/error map is bijective given X,

    w=2^T P(X,E) evaluated at the realized atom.

This number is identical under every strategy in the coupling. Change from fair paths to the actual law by weighting the contribution for each i by m_i. The difference of squares becomes

    E_true R ≤ 1−Σπ_i²,      R=m−w.

R is the density of all competing words at the actual transcript. For the unrestricted strategy use m*=2^T P(Y*=y*) at its realized path. Then E_true[1/m*]≤1, since it counts occupied paths divided by 2^T. The posterior surprise difference is log(m/m*), and m*≥w. Hence

    (Z−Z*)_+ ≤ log(1+R/m*) ≤ c sqrt(R/m*).

Cauchy–Schwarz proves the claim. For the numerical bound substitute u=1+v². The nontrivial maximizer solves log u=2−2/u. The right side minus the left increases to u=2 then decreases, with positive value at 123/25 by SAMcalc precision_report in analytic.py. At the maximum c=2 sqrt(u−1)/u, decreasing there, and c²<9800/15129<(805/1000)² (analytic.log).

## THREE-75 · Posterior surprise from a single joint probability

Let S=max(0,−log w), so S is joint surprise minus T log 2, clipped at zero. For signed balance

    exp(Z−S)=m/max(1,w) ≤ 1+R.

Thus E exp(Z−S)≤2−Σπ_i². For **any** policy, exp(S−Z)=max(1,w)/m≤1+1/m, so its expectation is at most two. These give one-sided tail bounds by Markov, for example P(Z>S+a)≤2 exp(−a) under signed balance. By Jensen its expected remaining entropy is at most E S + log(2−Σπ_i²). For any strategy the expected shortfall below S is at most 1/e, since (S−Z)_+≤(−log m)_+ and x(−log x)_+≤1/e under fair-path averaging. This computes an entropy window directly from the joint law without simulating a policy.

A list of the L most probable candidates misses the truth only if L competitors have individual mass at least w, so under signed balance

    P(miss) ≤ P(w≤a)+(1−Σπ_i²)/(La),       a>0.

Conversely any lists of size at most L have success probability at most P(w>a)+La. Indeed at most L·2^T atoms can be retained, each of the small atoms costing at most a/2^T. With a uniform distribution on K allowed pairs (X,E), w=2^T/K exactly and the upper bound becomes (1−Σπ_i²)K/(L·2^T) by approaching w from below. Conditional posterior sampling also succeeds with probability E[w/(w+R)]≥w/(w+1−Σπ_i²) for this flat law, by convexity. The most probable candidate does at least as well.

## THREE-76 · Earlier curvature argument

Before the simpler collision proof, a smoothed entropy supplied a one-nat bound. This also handles the general joint law by the signed algorithm. Let f(x)=x²/2 for 0≤x≤1 and x log x+1/2 above. Its curvature is nonnegative and nonincreasing. The mean increment (f(x+d)+f(x−d))/2−f(x) increases with |d| and decreases with x at fixed admissible |d|, by integrating curvature against a triangular kernel. At a node choose i maximizing |g_i|. Since m≥m_i, the mean increment for f(m) is at most that for f(m_i), hence at most the sum over all i. Therefore at termination

    E_fair f(m) ≤ Σ E_fair f(m_i) + f(1) − Σ f(π_i).

The sum is strategy-independent by the conditional bijection. For any competitor f(m*)≥Σ f(m_i*) by convexity and f(0)=0. Since 0≤f(x)−x log x≤1/2, the excess posterior entropy is at most 1−Σπ_i²/2 nats. For independent flips the same calculation gives the earlier positive-part upper estimate E S+1, since f(x)≤x log_+(x)+x/2. Together with the lower estimate in THREE-75 that gave 1+1/e in the first handoff. THREE-74 strengthens both constants.

## THREE-77 · Checking the search rules against all strategies

Run `python3 -B spectrum.py`. Supply nonnegative integer masses in rows indexed by X, columns in binary order by E. Each cut either keeps or swaps the two half rows for each candidate. The two branches recurse independently. For exact entropy optimization minimize the integer product of m_y^m_y over nonzero terminal masses m_y, since total mass and conditional-on-X entropy are fixed. Complementary questions simply exchange children. ratio comparisons across tables clear the different total masses by exponentiation. Floats are only for display. The harness checks the collision and two exponential inequalities.

All nonempty zero-one tables on 3 and 4 candidates and two error positions were exhausted (4095 and 65535). In both grids the largest signed-rule gap to unrestricted entropy optimum is (log 2)/2. An example is the three rows 0001,0011,0001 over columns 00,01,10,11. The first error is certain. Only an unrestricted question grouping the outer two can halve the mass. They then separate by the second question while the middle item already has known identity in its branch. Signed and optimal ordered leaves have masses 1,0,1,2 up to permutation. The largest conventional-median loss relative to signed is log 3 and log 4 respectively. spectrum.log also covers 160 seeded integer tables each at (alphabet,horizon)=(4,3),(5,3),(3,4). spectrum_initial.py failed an array lookup because an empty subtree represented all its unused output strings with a single zero. Padding to full length corrected the test harness in spectrum.py. No control_outcome returned.

## THREE-78 · Long searches with a hidden-state sensor

Take a uniform ordered prior and a two-state sensor. Two nonnegative integer matrices M₀,M₁ describe real transitions accompanied by a correct or incorrect report, after clearing a common denominator. The row sums of M₀+M₁ are the same positive number. For each candidate, a row vector v of state masses determines its signed charge v(M₀−M₁)1. Observing a bit applies one matrix on the yes side and the other on the no side.

Use an AVL tree whose leaves are intervals of identical vectors. Store length and summed vector on each node. A covered interval can defer an entire product of matrices, applied to its aggregate immediately and passed to its children only when needed. To find a crossing, keep the desired signed prefix total between the values at both ends of the current node. The value at the join determines at least one child bracketing the target. Inside a uniform leaf choose the nearest integer number of positions by division. This finds a crossing even with negative steps. It may differ from the globally closest cut, but the single-step discrepancy proof of THREE-74 still applies. Split at most one leaf, apply the matrices on either side, rebalance and continue.

After t reports there are at most t+1 leaves. Each step uses O(log(t+2)) fixed-size matrix and integer operations independent of the population size. The integers include the population and products accumulated over time. Their bit costs grow. The installed engine supplies the signed order and scaled arithmetic. polarity_tree.py implements the added search. tree_test.py checks exact agreement with explicit state vectors, signs and mass totals for 120 trials of 100 updates, including nonpolicy cuts. No control_outcome returned.

**Experiment.** Start with equally likely polarities. At each later reading independently switch polarity with probability 1/10. A hidden balanced word is identified by order 0. Run

    python3 -B polarity_tree.py 64 320 116
    python3 -B polarity_tree.py 4096 15000 116
    python3 -B decode.py

The generator uses Python Random seed 116 and a SAMcalc signed_readings simulation. The decoder takes the reported bits alone, locates the highest posterior word, and only then checks it against the generator's word and cut digest. At 64 trits there were 137 wrong reports. At 4096 trits there were **7591 wrong reports and 1481 changes** after the initial polarity. The unique posterior maximizer was exactly the original word in both cases. The large tree ended with 12103 leaves and height 18. The replay took about 9.35 process seconds including the final tree scan on this host, excluding file reads and truth comparison. For this realized path the model posterior mass of all alternatives together was between 2.314118602896695616 and 2.314118602896695617 times 10^(−2208). See polarity4096.log, decode.log and recovered4096.txt. The next bounds concern performance averaged over the model.

## THREE-79 · Exact probability bounds by sorting error classes

Use N equiprobable words, T reports, t=T−1, R=2^t, Q=10^t, C_c=binom(t,c) and v_c=9^(t−c). With a fair initial polarity each (word, initial polarity, change pattern) of c changes has probability v_c/(2NQ). A transcript determines at most one such atom per word. Even unrestricted adaptive binary questions can correctly decode at most 2R atoms. Take the largest probabilities first, including the correct fraction of the last class. This gives the converse in risk.py.

For signed balance under the actual law, at each transcript every nonwinning atom of density w has w²≤w times the winning density. These products are distinct unordered collision pairs. Thus E_true[w 1_error]≤(1−1/N)/2 by THREE-74. If f_c is the conditional error fraction at c, then

    2R Σ C_c v_c² f_c ≤ (N−1)Q².

Maximize Σ C_c v_c f_c/Q subject to this inequality and 0≤f_c≤1. Spend the budget on largest c first, since the objective per unit cost rises with c. Both bounds need just a partial binomial row, available through SAMcalc recurrence_stream. The total second moment numerator before multiplying by 2R is 82^t. risk.log gives the first capacity-limited class, the last partially paid error class, lower and upper success bounds, then upper and lower error bounds. risk.jsonl retains exact numerator and denominator pairs in hexadecimal.

For N=3^4096 and T=15000 the error is at least 5.4620870004778037·10^(−40) for every policy and at most 3.9356679937477574·10^(−30) for the signed-balance posterior maximizer. The interval can be made much tighter by choosing questions under different weights.

## THREE-80 · Change the weights to protect the right answers

Let P_a be the actual probability of a joint atom a=(X,E). For any retained set U, plan questions by signed balance under auxiliary masses A_a=√P_a on U and zero elsewhere. At the end choose the most probable retained atom in the observed cell, with arbitrary output if none. Each losing retained atom costs no more than the product of its square root with the winner's. No unordered pair gets charged twice. The quadratic calculation in THREE-74 scales homogeneously. Write A=Σ A_a and A_i for the sum for X=i. Then

    P(error) ≤ P(outside U) + (A²−Σ_i A_i²)/(2·2^T).

The same formula holds with larger auxiliary weights where the charged products still dominate the losing probabilities. Only the choice of questions uses the auxiliary law. This bound trades errors outside the retained set against collisions inside it.

**Polarity implementation.** Ask a constant first, then XOR each new report with its predecessor. The new noise is exactly the change of polarity. The new truthful bit tests membership in the interval between the previous cut p and the new cut q. Thus after the first report the admissible intervals have one fixed end. The initial report is uniform independent of X and changes. There remain t change bits. For a nonincreasing weight a_c on patterns of c changes, the conditional charge at any candidate for the next change is nonnegative, since appending zero costs no more changes than appending one. From the old cut move into the side with at least half the total charge and stop nearest to half. This is always implementable by a single ordinary threshold on the hidden word, since XOR is done on the answers. The signed crossing bound holds in this restricted geometry too.

Retain c≤k and use a_c=3^(k−c) there, zero outside. The integer square roots exploit the 9:1 odds. Put A=Σ C_c a_c. The resulting mean error is at most

    Pr(c>k) + (N−1) 9^(t−k) A² / (2 R Q).

tilt.py tries k through the class filling the converse and takes the best bound in this range. At T=15000, k=2005 gives at most **7.9613759696790578·10^(−40)**. At T=12200 success is at least 0.46721420834193888, versus at most 0.47448309455916152 even with arbitrary questions. tilt.jsonl and tilt.log use the same format as risk.jsonl and risk.log with the selected k in the second class column. tilt_initial.py stopped on an indexing error reading nested fraction pairs. The corrected script checks agreement with every exact converse. No control_outcome returned.

## THREE-81 · Implement the tilted policy with Pascal subtraction

With u future change bits and c changes so far, store

    B_c(u)=Σ_h binom(u,h) a_(c+h).

For the geometric weights initialize in one backward sweep by B_c(t)=3 B_(c+1)(t)+C_c for c≤k. Shorten the row by B_c(u−1)=B_c(u)−B_(c+1)(u−1) in descending c. Charge each position B_c(u−1)−B_(c+1)(u−1). A reported difference updates the count on the tested interval or its complement. Split uniform ranges at their endpoints, discard costs above k and merge equal neighbors. The number of ranges stays linear in the questions asked because all interval endpoints are previous cuts. Only k+2 coefficients and the ranges are needed. With one surviving word one may stop early, equivalently padding with arbitrary comparisons. On discarded patterns no answer is promised.

Run `python3 -B shell_test.py` for the 12 small cases. Direct charge sums and every possible next interval endpoint check the choices on active paths. The script sums the retained winning probabilities and compares with both certificates. Run `python3 -B shellgame.py 64 320 59` and `python3 -B shellgame.py 4096 15000 2005` after THREE-78. These reuse the same word and polarity sequence but make their own comparisons. The two runs reached a unique correct survivor after 270 and 13856 reports respectively. The latter peaked at 1970 ranges and scanned 17058805 in total, using about 172 process seconds here after computing the oracle's readings. See shell64.log and shell4096.log. No control_outcome returned.

## THREE-82 · A universal policy for unknown error rates

Let t binary noise bits be independent of a uniform hidden index among N≥2 and exchangeable, meaning equiprobable patterns within each count c. Use ordinary questions with those bit errors or the change-bit construction of THREE-80. Write C_c=binom(t,c), V_k=Σ_(c≤k) C_c. Assume N≤2^t and take the largest k with N V_k≤2^t. Then k≤t/2. Choose auxiliary weights C_c^(−β) for c≤k and zero otherwise, with 1/2≤β<1. Decode a smallest-count retained candidate. The plan uses no noise probability.

Write f_c for the fraction of (word, pattern) pairs in class c that are decoded incorrectly. Each retained failure collides with a winner of at least its weight. Thus

    Σ_(c≤k) C_c^(1−2β) f_c ≤ (N−1) (Σ_(c≤k) C_c^(1−β))² / 2^(t+1).

For k/t≤d<1/2, let ρ=d/(1−d). Consecutive binomial coefficients going backwards have ratio at most ρ. Multiplying by C_k^(2β−1) bounds the weighted sum

    Σ_(c≤k) (C_k/C_c)^(2β−1) f_c ≤ 1 / (2(1−ρ^(1−β))²).

Thus the sum of all retained conditional failure rates is bounded independently of t. With β>1/2 these rates decrease at least geometrically as an upper envelope into the ball. For any count distribution whose individual pattern probabilities are nonincreasing with c, the unrestricted success converse uses at most the retained mass plus the next class. Consequently the gap to unrestricted optimum is at most a constant times the largest class probability, **simultaneously** for all such laws. For independent flips with any fixed p strictly between zero and one half this is O(1/√t), by the central binomial estimate.

**Finite test.** universal.py rounds 4096(C_k/C_c)^β upward by exact integer roots for β=1/2,3/4. The left side uses the actual rounded squares and the right the actual rounded sums. The uniform multiplicative change is at most 1+1/4096 after common scaling. The script enumerates active transcripts for six small choices twice. For N=400, t=16, k=2 only the last class loses any pairs, 1814 or 6708 out of 48000. At N=3^4096, t=14999, k=2005, β=1/2 the sum bound is 0.19834 rounded up. At β=3/4 the certified class-1985 failure rate is below 3.797·10^(−9). See universal.log. No control_outcome returned.

## THREE-83 · Third-order capacity

Fix 0<p<1/2 and target mean error 0<ε<1 for independent flips. Use natural logs. Let c_t be the first binomial(t,p) quantile whose cumulative probability reaches 1−ε. The logarithm of the largest available population for adaptive binary thresholds satisfies

    log N = t log 2 − log C_(c_t) + O(1)
          = t(log 2−h(p)) − √(t p(1−p)) log((1−p)/p) Φ^(-1)(1−ε)
            + (log t)/2 + O(1).

Here h is binary entropy and Φ the standard normal CDF. The same expansion holds for arbitrary binary questions and for t changes plus one fair initial report. For the upper bound, the largest-probability packing must take all classes below c_t, so N≤2^t/V_(c_t−1). For the lower bound, take N=floor(2^t/V_(c_t+D)) for a fixed sufficiently large integer D. The selected k is at least c_t+D and for large t at most d t for any fixed d between p and 1/2, by exponential growth of the volumes there (the floor loses less than one). Thus THREE-82 loses at most B/√t with B independent of D at large t. Each of the next D probabilities above c_t is ≥b/√t with b>0 independent of fixed D at sufficiently large t. Choose D>B/b. The added probability absorbs the entire loss. Both bounding volumes are within constant factors of C_(c_t) by the same backwards ratios and fixed offsets.

For clarity, the standard binomial normal approximation with O(t^(−1/2)) uniform CDF error (Berry–Esseen for independent Bernoulli trials with fixed p) gives c_t=tp+√(tp(1−p)) Φ^(-1)(1−ε)+O(1), since the limiting density is positive there. Stirling's formula at this location gives the stated local probability bounds and log C_(c_t)=t h(c_t/t)−(log t)/2+O(1). Taylor expansion gives the second line. The proof needs only these classical estimates and the finite inequalities above. A population constrained to be a power of three loses at most log 3 by rounding down.

## THREE-84 · A guarantee against both deliberate and random faults

The question rule can guarantee zero error through b arbitrary flips and remain close to optimal under a specified random error law. Again t counts either independent binary comparisons or changes after the first report. Use a nonincreasing background weight a_c≥0 supported through k≥2b and add λ times

    g_c = min(b+1, max(0,2b+1−c)).

Write A=Σ C_c a_c, G=Σ C_c g_c, R=2^t. Then **every** pattern through b is corrected if

    N(A+λG)/R + t a_0/2 < λ.                         (1)

Here the policy balances charges for the combined weights, then selects the least-error candidate. The result is pointwise in both the word and the errors. In the polarity version the initial polarity may be arbitrary. Use a constant first question and differences thereafter.

**Proof.** At each report total mass in either child is at most half the parent plus half the largest absolute charge of a candidate. With h steps remaining the background charge is the sum over 2^(h−1) continuations of differences a_(c+i)−a_(c+i+1). Thus it costs at most a_0/2 in final mass after subsequent halvings. For the added profile the difference is one on b≤c+i≤2b and zero elsewhere. Its charge before scaling is at most Σ_(i≤2b) binom(h−1,i). After summing the contributions across the path including all halvings we obtain at most 2b+1 by

    Σ_(h≥1) 2^(−h) binom(h−1,i)=1 for each i≥0.

The identity follows by differentiating the geometric series i times. Consequently (1) makes terminal mass strictly below 2λ(b+1). A pair of words with ≤b errors would already have at least this mass. The actual word must be present under the guarantee. This proves uniqueness there. For any stochastic pattern through k for which another retained word wins, its weight pair still pays for that failure in THREE-80. The same stochastic upper formula therefore holds with A replaced by A+λG for a_c=3^(k−c).

**Example.** For N=3^4096, T=15000, t=14999, k=2005, b=502 and the smallest positive integer λ satisfying (1), the mean error bound is **8.0091368777769711·10^(−40)** at switch probability 1/10. Even a completely wrong first reading followed by 502 arbitrary polarity changes is always decoded. guard.py scans b up to the point where λG exceeds A, a reporting choice. At b=501 the mean bound is 7.9616174682860915·10^(−40) and at 503 the tested bound is 4.5931374240721278·10^(−39). This is a tradeoff between certified bounds, not an optimum over policies. The 64-trit, 320-step version uses k=59,b=11 and gives 4.261·10^(−6) rounded upward.

guard.py checks every active transcript in four small cases. One more case with N=27,t=16,k=5,b=2 has NG=90477>65536, so (1) gives no certificate. guard_initial.py tried to unpack the absent scale and stopped there. guard_bad_tail.py retained that diagnostic and finished the tests, but swapped the binomial and weight in a square in the discarded-tail formula. The negative probability exposed the defect. guard.py squares the weight and checks the tail range. Only guard.log gives the corrected bounds. No control_outcome returned.

## THREE-85 · Protect a positive fraction while retaining third-order performance

In THREE-83 for fixed p∈(0,1/2) and target ε, instead take background a_c=((1−p)/p)^((k−c)/2) through k=c_t+D. Take b=floor(αt) with 0<2α<p and

    h(2α) + (p/2) log((1−p)/p) < h(p).

Positive α exist because the gap at zero is positive. Choose N=floor(2^t/V_k). Then log A=t h(p)+o(t). Indeed A≥C_k and the ratio of consecutive terms in reverse is bounded above by k/(t−k+1) times √((1−p)/p), tending to √(p/(1−p))<1. This also gives A=O(C_k). We have G≤(b+1)V_(2b), hence log G≤t h(2α)+o(t). Thus NG/R is exponentially small. Taking λ just above (NA/R+t a_0/2)/(1−NG/R) gives λG/A exponentially small as well. This proves (1).

For the stochastic target, the collision term is

    (N−1)(A+λG)² p^k (1−p)^(t−k)/(2R)
       = O(C_k p^k (1−p)^(t−k)) = O(1/√t).

As in THREE-83, increasing fixed D absorbs this term. Therefore the same expansion through +½ log t holds when simultaneously requiring exact correction through floor(αt) arbitrary faults. This gives a sufficient interval for α. Its endpoint is open.

## THREE-86 · Construct the combined policy

Run `python3 -B guard.py`. Then after the generator in THREE-78, use

    python3 -B guarded_game.py 64 320 59 11
    python3 -B guarded_game.py 64
    python3 -B guarded_game.py 4096 15000 2005 502
    python3 -B guarded_game.py 4096

The single-number form decodes the retained reports before checking against the original word. The seeded first case reached the exact unique answer at 270 readings. To initialize the extra weights without convolution, set V(z)=Σ_(i<z)(z−i)C_i with V(z)=0 for z≤0. This is two cumulative sums. Add λ[V(2b+1−c)−V(b−c)] to each original B_c(t) in THREE-81, then perform the same Pascal subtraction.

## THREE-87 · Streamed depth 24

After building THREE-72 run `./stream 25 613678 >stream25.log 2>stream25.trace`. After the depth-24 completion marker, `python3 -B streamed.py 24 >merge24.log` and `python3 -B weighted.py 24` give 2.33595<γ<2.34157 by THREE-43. streamed.py checks the pivot output against tiles23.log through depth 23. The largest completed input frontier for this bound has 318492 rows and 15237358384 bytes of transient staircase data, with a larger cap than THREE-44. See weighted24.log for exact rational endpoints. No control_outcome returned.

### Additional THREE-86 replay

The combined 502-change policy reached a unique answer in 13856 reports with peak 1994 intervals. The replay from reported bits alone recovered all 4096 trits with the identical cut digest and took about 165 process seconds here. See guarded4096.log, guarded4096.json and guarded4096.txt. The decoder sees only the number of reports used, the bits, and agreed parameters. Its stopping decision is a function of the observed prefix.

## THREE-88 · Six available orders for fourteen trits

With the THREE-63 local stop heuristic, `bash sub14.sh` searches evenly spread axes floor(14j/m). For m=12,10,9,8,7,6 all 4782969 words fit 27 questions with one wrong report. manyverify.cpp checked all 133923132 transcripts for each constructed policy. The six axes are 0,2,4,7,9,11. At m=5 this attempt reached 60 million visits and remained inconclusive (sub14.log). No control_outcome returned.

## THREE-89 · Protect 735 changes by capping very low error counts

The weight at c=0 was making THREE-84's guard expensive. Count very rare low-error patterns in the stochastic upper bound explicitly. This permits the background weights below L to be capped at a_L. Keep the profile nonincreasing. For L≤c≤k each incorrectly decoded atom still collides with an atom of at least its own auxiliary weight. No stochastic contribution is needed from collisions below L, since all those patterns have already been charged. This changes the bound to

    Pr(c<L or c>k) + (N−1) 9^(t−k) (A_capped+λG)² / (2 R Q).

Formula (1) uses the capped maximum and capped sum. At N=3^4096, t=14999, k=2005, **b=735, L=1026** works. All words are recovered under any 735 changes. The mean error bound is 7.9855915167308396·10^(−40) rounded upward for iid 1/10 changes and a uniform word. At b=734,737,739 the tested guarantees have upper bounds 7.969·10^(−40), 8.237·10^(−40) and 1.115·10^(−39). These are sufficient bounds. capguard.py minimizes the displayed bound over L for a chosen b, then searches b at four relative cost allowances. For fixed L, G increases with b and the chosen scale cannot decrease, so binary search is valid. The allowances compare the certificates, with no extra hypothesis about the sensor. See capguard.log.

**Initialization.** The capped background satisfies a_c−3a_(c+1)=1 at c=k, −2a_L for c<L and zero otherwise. Thus initialize

    B_c(t)=3B_(c+1)(t)+C_(k−c)−2a_L Σ_(i<L−c) C_i,

then add the two cumulative sums of THREE-86. After initialization the question procedure is unchanged. Run `python3 -B capguard.py` and the following after THREE-78:

    for mode in sample replay front even; do python3 -B clipped.py 64 320 59 12 7 "$mode"; done
    for mode in sample replay front; do python3 -B clipped.py 4096 15000 2005 735 1026 "$mode"; done

The 64-trit version reached a unique answer in 270 reports on the sample, 220 with changes front-loaded and 202 with changes spread on the nominal horizon. The latter may finish before all scheduled changes. clip64.log includes the report-only replay. No control_outcome returned.

## THREE-90 · Any fixed fraction below half the noise rate

The clipping trick improves THREE-85. Keep fixed p∈(0,1/2) and ε∈(0,1). Use k=c_t+D as before and choose

    L=floor(tp−√(t log t)),    b=floor(αt),    0<α<p/2.

For sufficiently large t, 2b<L. The independent bounded-sum tail estimate gives Pr(c<L)≤exp(−2 log t)=t^(−2). For example, apply the exponential moment bound to each centered switch indicator. The logarithm of its moment generating function has value and derivative zero at the origin and second derivative equal to a tilted Bernoulli variance ≤1/4. Thus the log moment for t trials is ≤t u²/8, and optimization gives the stated exponent.

The capped maximum has log O(√(t log t)), while A_capped remains between C_k and O(C_k). Thus λ can be subexponential. Since log G≤t h(2α)+o(t) and h(2α)<h(p), the guard contributes exponentially little relative to A_capped. Equation (1) and the third-order proof therefore give **the same expansion through +½ log t with exact correction for every pattern of up to floor(αt) faults**, simultaneously. This does not determine the best possible α.

## THREE-91 · Reserve the end only on paths that need it

A device can protect **1,165 arbitrary changes** in 15,000 reports of a 4,096-trit word while giving mean error below **7.968 × 10⁻⁴⁰** under independent 1/10 changes and a uniform word. Holding back 1,165 reports on every path would cut into the stochastic performance. The device decides on the spot whether to use them for recovery. Counting the probability of this decision as a loss would also be wasteful. We can pay directly for actual failures.

Let t≥2 be the number of comparisons (or successive differences), 0≤b≤k≤t, r=t−b, R=2^t. Use the capped nonincreasing background of THREE-89. Give each full error string e of weight c a new weight, where u counts errors in the first r places:

    w(e) = a_c + λ(b+1−u)_+,
    G = 2^b Σ_(i=0)^b binom(r,i)(b+1−i),    W=A+λG.

If NG<R use the smallest positive integer λ with NW/R+t a_0/2<λ. In particular λ≥a_0. For r stages use the THREE-74 balance rule on w. A candidate with u errors then has (b+1−u)_+ lives. When any lives are left, sound the alarm and switch to a recovery procedure. Otherwise finish with ordinary background comparisons and choose a least-error word. On empty support an arbitrary guess is allowed.

**Why recovery fits.** With h prefix stages left the background charge is at most 2^(h+b−1)a_0. The added charge is at most λ 2^b Σ_(i≤b) binom(h−1,i) since the difference of successive life counts is one up to b. Repeat the halving argument of THREE-84 for r stages and divide by 2^b. Every prefix cell then has normalized mass at most

    NW/R + r a_0/2 + λ(b+1) < λ(b+2).

Thus the total number of lives is at most b+1. While two or more candidates live, split them into two nonempty parts. Each answer costs at least one life and keeps at least one candidate. In the change model, given previous cut p and extreme live ranks x<y, choose cut 0 if x<p≤y and x+1 otherwise. Exactly one extreme lies in the interval between cuts. In the direct model simply cut at x+1. After at most b steps a single word remains. Every actual word with at most b faults survives, proving exact recovery.

**Why the same stochastic bound holds.** Imagine a second policy continuing balanced questions even after the alarm. The extra weights are constant across all suffixes of a prefix and have zero charge there. Couple the policies on the same word and error pattern. A full transcript of the second policy has exactly one compatible error pattern for each word, by sequential XOR. If there was an alarm, every word eligible at its prefix thus has weight at least λ in the full cell, regardless of the suffix. Charge each actual failure with L≤c≤k to the pair consisting of the true word and the actual output word in that second policy's cell. After an alarm the latter is eligible, so the product of weights pays at least a_c². If both directions charge the same unordered pair, both words are eligible and (a_i+λ)(a_j+λ)≥a_i²+a_j² for a_i,a_j≤λ. Without an alarm only one direction can charge a pair and the least-error choice pays as before. Thus THREE-74 applied to the second policy proves exactly the THREE-89 risk bound with W. Early stopping at a sole supported word is harmless since no retained true word can then be lost. No cost proportional to the alarm probability appears.

Run `python3 -B alarm.py` for the exact integer scan in alarm.log. For fixed L, G/2^t is the expected life count for r fair bits. Increasing b shortens r and increases the life count pointwise, hence the test is monotone. For t=14999,k=2005,b=1165,L=1023 the bound is 7.9673348420282052 × 10⁻⁴⁰ rounded up. At b=1168,1170,1173 the corresponding bounds are below 8.033,8.327,12.238 times 10⁻⁴⁰. At t=12199,k=1217,b=921,L=1110 the guarantee is below 0.534. Values above one in the scan are uninformative.

## THREE-92 · Asymptotic prefix protection

For fixed 0<p<1/2, 0<ε<1 and 0<α<1/3 with

    α log 2 + (1−α) h(α/(1−α)) < h(p),

the same third-order expansion of THREE-83 holds with simultaneous correction of floor(αt) faults. Indeed log G equals t times the left side plus O(log t) by the largest binomial term. The left side is at least h(α) since the prefix test includes all full strings of weight ≤b, hence α<p. Apply THREE-90 with this G. The same capped maximum, subexponential λ and exponentially small cost relative to A suffice. This is a sufficient region.

### THREE-89b · Full replay

clip4096.log records exact recovery after 13033 reports, independently decoded from the reported bits in 175 process seconds, with 2006 peak intervals. Front-loading all 735 changes required 11836 reports and 2865 peak intervals. No control_outcome returned.

## THREE-93 · Four channels suffice at width fourteen

The expanded traversal `bash narrow14.sh` with widebudget.cpp (widened counters and cap arithmetic), cap 8, found both axes 0,2,5,8,11 and axes 0,3,7,10 sufficient. The two searches took 73224195 and 203740140 visits respectively. In each case manyverify.cpp verified 133923132 transcripts for all 4782969 words with at most one lie in 27 adaptive comparisons. This meets the binary volume lower bound. See narrow14.log and narrow14_5_8.bin, narrow14_4_8.bin. No control_outcome returned.

## THREE-94 · A small alarm one can inspect by hand

Use 13 ranks 0 to 12, t=8, b=1, k=3, L=0. Ask “rank strictly below q?” at q=0,6,10,13,11,12,0,11. Suppose the reports are 0,0,0,1,0,0,1,1. Rank 10 needs two polarity changes. Both 11 and 12 need one. These two share the entire remaining allowance of two lives. Ask q=12. Report 0 identifies 11 and report 1 identifies 12. A second change on that last step swaps the decoded words. This is a witness that the recovery procedure can actually be necessary. See alarm_witness.json from `python3 -B alarm_witness.py`, which searched short prefixes, keeping only branches still having at least two eligible candidates. Earlier tested populations at t=5,6,7 did not trigger multiword recovery. No control_outcome returned.

**Complete checks.** `python3 -B alarm_test.py` enumerates reported bit strings for (n,t,k,b,L) in (2,8,3,1,1), (3,10,4,1,0), (2,12,4,2,0), (2,16,6,3,1). Fixing initial orientation loses nothing since simultaneous complement of all reports leaves the policy unchanged. For each possible output the known cuts and transcript give its unique error string. Subtract those wins from the complete binomial counts across words. Every count through b has zero losses. The generic stochastic bound is greater than one on these small tests. Counts and exact risks are in alarm_test.log. The guard did not fit at (2,11,4,2,0), (3,13,5,2,2), (3,15,6,3,0). At the first of these 9·4·57=2052 exceeds 2048. The initial script tried to unpack an absent scale there (TypeError, output before termination in alarm_initial.log). The corrected planner explicitly reports the infeasibility. A zero total charge is also possible in capped laws. In shellgame.py the choice now returns the start of a flat interval if the target and charge are zero, tested in alarm_test.py. No control_outcome returned.

**Implementation.** alarm_game.py evolves two Pascal rows by THREE-81. The guard row begins at the second cumulative sum of the binomial row at r, reversed and padded with a terminal zero. Multiply its charge by λ times 2^b only through the first r comparisons. Use

    for mode in sample replay front even; do python3 -B alarm_game.py 64 320 59 18 5 "$mode"; done
    for mode in sample replay front; do python3 -B alarm_game.py 4096 15000 2005 1165 1023 "$mode"; done

after the THREE-78 inputs. alarm64.log records recovery in 270,248,216 reports on the sample, front and even trials. The report-only replay returned all 64 digits. These trials reached a unique word before the alarm.

## THREE-95 · A smaller two-order policy at eleven trits

One order can fit only 165518 possibilities in 22 comparisons with one arbitrary wrong report (depth.log). The two SAM orders 0 and 5 already fit all 177147. The volume test rules out 21. This reproduces the minimum depth and order count of THREE-71, reducing the stored node count from 441671 to 441363. The verifier checked all 4074381 transcripts for the 441363-node policy. See memo11.log and memo11_5_64.bin.

`g++ -O3 -std=c++17 memo.cpp -o memo && bash memo11.sh` extends the locally capped search with a table indexed by remaining horizon and the unordered set of candidates including their fresh/exhausted flags. A remembered cut is only tried first if present among the current legal options. A negative hint may prune a branch. Even a table collision or an earlier local timeout can at worst distort this search. The independent manyverify.cpp still checks every accepted strategy on the original basis. At axis 5 the factor 4 traversal stopped inconclusively and factor 64 took 27858701 visits including 9344163 positive hints and 3402909 negative ones. No control_outcome returned.

## THREE-96 · Charge the low tail only when it can fail

The alarm itself corrects every case below L=b+1. This makes the lower tail term in THREE-89 unnecessary for this choice. Use L=min(b+1,k). The THREE-91 proof of the life guarantee is deterministic and does not use the probability calculation, so there is no circularity.

There is a second saving. In the total normalized background discrepancy allowance replace t a_0/2 by

    a_0 min(t/2, floor(√(2k+1))+2).

Indeed the nonnegative differences of the background telescope to a_0. With H total steps left, each shifted binomial in the charge is at most the maximum of binom(H−1,i) for i≤k. Including the later halvings multiply by 2^(−H). Through H=2k+1 each resulting term is ≤1/(2√H). For even row 2m the central probability is ≤1/√(2m+1) by induction with ratio (2m+1)/(2m+2), and odd rows have the next even central probability. The sum through 2k+1 is ≤√(2k+1). Thereafter i=k is maximal and its entire series sums to one by THREE-84. This proves the replacement. For t≥2 the chosen λ is still at least a_0. This refinement also applies to other nonincreasing backgrounds with support through k.

**Numerical consequence.** Run `python3 -B selfcap.py`. With 4096 trits, t=14999,k=2005, certifying b=1251 arbitrary changes costs less than 0.1% relative to the unguarded bound even with the original discrepancy allowance. With the new allowance **b=1253** and L=1254 give error below **7.963515 × 10⁻⁴⁰**. At b=1254,1256,1257 it is below 7.975,8.507,13.552 times 10⁻⁴⁰. All stochastic numbers here assume a uniform word and iid 1/10 changes, with arbitrary initial polarity. For t=12199,k=1217 this new clipping choice did not meet even the doubled-bound allowance in the tested b range 880 through 965. At that horizon THREE-91's cap search remains useful. See selfcap.log. Above the first infeasible b, NG only increases.

    for mode in sample replay front even; do python3 -B self_game.py 64 320 59 27 28 "$mode"; done
    for mode in sample replay front; do python3 -B self_game.py 4096 15000 2005 1253 1254 "$mode"; done

The small run returned all 64 trits from 270 reported bits, matched the original cut digest, and finished the front and even trials in 264 and 237 reports (self64.log). No control_outcome returned.

### THREE-93b · Three-channel budget trials

With m=3, axes 0,4,9, both cap 8 and cap 64 stopped at 700000000 visits (narrow14.log). Neither traversal decides feasibility. No control_outcome returned.
## THREE-97 · Changing an exhausted end moves few fresh candidates

The large finite calculation for one wrong answer naturally raises a question. How representative is one depth of all later depths? Below we prove a much faster rate than THREE-41. This uses only the ordered comparison problem with at most one wrong answer. All logarithms in the proof of the rate are base two unless otherwise specified.

Use THREE-34's notation for spent (exhausted) and fresh candidates. Let F_t(a,c) be the greatest fresh count fitting between a spent on the left and c spent on the right in t questions, for nonnegative integers a+c≤T=2^t. Thus N_t=F_t(0,0). Deletion preserves feasibility.

**Local sensitivity.** Increasing one end by u≥1, with both states in the domain, decreases F by at most u, and in fact by at most

    C u / log(2+u)

with an absolute C. For the first estimate turn one fresh into one exhausted at that edge until none remain. For the second remove m fresh at the edge using THREE-40. At least

    m + Σ_(j=1)^t (m−min(m,N_j))

spent positions can replace them. If m fresh are available, t≥log m. Using N_j≤2^j through floor(log m), the number is at least m(log m−2). Thus for large u one may take m=ceil(3u/log u), or stop earlier if fewer fresh exist. Small u are absorbed into C. For changes in both ends use two such estimates by going through their coordinatewise minimum.

**A nearly full pair of child states.** Write h=t−1, H=T/2 and take t≥3. Set n=F_t(a,c), so a+c+(t+1)n≤T. With a split into x+y=n, use the following children, giving ends and fresh count in the order (left, fresh, right).

* If a+n≥H, use (H−n,0,n) and (a+n−H,n,c).
* If c+n≥H use the reflected rule. If both apply then n=0 and a=c=H.
* Otherwise take any feasible split (a,x,y) and (x,y,c).

The first rule is the maximal leading cut of THREE-34. In the last case a cut within spent items may be moved to the nearest edge of the fresh block since the corresponding spent-only side then fits. These statements include n=0, when ordinary ordered packing suffices.

In **each** child, with ends A,C and fresh count X, we have

    0 ≤ F_h(A,C)−X ≤ 17.                              (2)

In the first rule the empty child is full. If the other could take two more fresh, one could be turned to spent on the left and the other retained, contradicting maximality of n. The leading cut H−n−1 stays nonnegative. Reflection gives the second rule.

For the interior split suppose the left child could take at least 18 more fresh. If y≥16, remove 16 fresh from the left edge of the right child. By the replacement estimate they pay for at least 17 new spent positions. The split x+17,y−16 would then work. If y<16 put all n+1 fresh in the left child. The right child fits since c+n<H, and the left fits by deletion. Both contradict maximality. The argument for the opposite child is identical. At equality a+n=H or c+n=H one may also use the interior formulas with x=0 or y=0 respectively, because they then give the very same states.

**Moving child counts.** For a change a→a+u with c fixed, write primes for the second allocation. The left and right child ends can always be written

    A_L=min(a,H−n),     C_L=y+(c+n−H)_+,
    A_R=x+(a+n−H)_+,    C_R=min(c,H−n).

Let v=n−n' and z=max(|x−x'|,|y−y'|). By the local estimate v≤u. Each child end changes by at most 2u+z. By (2) and local sensitivity,

    z ≤ 17 + C' (2u+z)/log(2+2u+z).

For large u the coefficient of z on the right is less than 1/2. For bounded u the inequality bounds z absolutely. Thus v+z=O(u/log(2+u)). This estimate works for any feasible interior choices in (2). When a+n and a'+n' are both ≤H, the leftmost end changes by u and the other three by O(u/log(2+u)). If both are ≥H the only change is u−v on the right child's left end. The crossing between these cases needs separate attention.

## THREE-98 · Nearly the full exponential rate

For every fixed η>0, the limit of THREE-40 satisfies

    |2^t/N_t − (t+1) − γ| = O_η(2^(−(1−η)t)).

This proof gives an asymptotic rate. The explicit numerical enclosures use the separate frontier inequalities of THREE-43.

**Center at the actual fresh cost.** Put p_t=T/N_t and

    P_t(a,c)=p_t F_t(a,c)+a+c−T.

Thus P_t(0,0)=0. By THREE-37, p_t=O(t). In THREE-97 each child's actual fresh count differs from its maximum by at most 17. Summing the four ends gives a+c+n in all cases. Therefore, with d_t=p_t−p_h−1,

    P_t(a,c)=P_h(A_L,C_L)+P_h(A_R,C_R)+d_t n+O(t).     (3)

We prove the needed control without presupposing a rate for d_t.

**Induction quantities.** Fix 0<α<1 and b>1. Write W_t=K b^t with K large enough to cover a finite initial segment. All maxima below are over the integer domain of F_t. Denote by E_t the maximum of |P_t|, and by S_t its maximum when c=0. Define

* D_t(u), the largest absolute change of P_t when a increases by at most u and c stays fixed.
* Z_t(u), the same maximum when the starting a is zero.
* B_t(u), the maximum |P_t| on intervals of free length T−a−c at most u.
* J_t(u), the same maximum with the additional condition min(a,c)≤u.

These quantities are symmetric under exchanging left and right. At u=0 they vanish, since no fresh position fits if a+c=T. Real u are allowed as upper bounds on integer lengths. We claim simultaneously for u≥1 that

    S_t ≤ (1/100) W_t T^α,        E_t ≤ (2/100) W_t T^α,
    D_t(u) ≤ 8 W_t u^α,           Z_t(u) ≤ W_t u^α,
    B_t(u) ≤ 3 W_t u^α,           J_t(u) ≤ W_t u^α.     (4)

The constants provide room for the two sorts of midpoint crossing. The proof uses only heights below t on the right sides of the recurrences.

**Full intervals.** Apply (3) at (0,0). Both interior ends are at most N_t. Thus

    |d_t| N_t ≤ 2 D_h(N_t)+O(t) = o(W_t T^α).          (5)

Here N_t≤T/(t+1). All small-o estimates in this induction are uniform in K≥1. At a single end (a,0), a split differs from (a,0) and (0,0) in the children by at most N_t at the inner ends. A cut through leading spent items instead leaves just one nonempty child with a single end. Thus

    S_t ≤ S_h + o(W_t T^α).
    E_t ≤ max(E_h,2 S_h) + o(W_t T^α).

The second inequality uses the same argument in the split case and only one nonempty child otherwise. The empty full child has P_h=0. Since W_h H^α/(W_t T^α)=1/(b·2^α)<1, these prove the first line of (4) for sufficiently large t.

**Local error terms.** When subtracting two copies of (3) with change ≤u, the contribution from d_t is at most |d_t| min(u,N_t). For free length ≤u, the contribution in a single copy is bounded the same way. By (5) both are at most

    O(W_h N_t^α + t) min(u/N_t,1).

For u much smaller or larger than N_t this is small compared with W_t u^α. To cover the intermediate range too, use the sharper factor from THREE-97, min(C u/log(2+u),N_t), for the change in n, or n≤u/(t+1) for free length ≤u. Indeed min(s,1)≤s^α for s≥0. Therefore in either application the contribution is o(W_t u^α) as t,u grow, uniformly, using also N_t≥1. Each of the boundedly many side changes of size O(u/log(2+u)) costs o(W_t u^α) by the D_h induction bound. The O(t) terms are negligible since b>1. For bounded u, D_t(u)≤(p_t+1)u and B_t(u)≤u+p_t u/(t+1), so the desired bounds hold directly for large t. Equivalently first take u above a sufficiently large fixed threshold depending on α,b, and then take t large. Below we suppress these negligible additive terms, keeping them implicit on each right side.

**Short free intervals.** If u≥T/4, all four local claims follow directly from 2E_t≤(4/100)W_t T^α. Otherwise H>2u. In J_t one of the ends is at least T−2u>H. The nonempty child has free length T−a−c−n≤u and still has one end ≤u. Thus J_t(u)≤J_h(u) up to the suppressed terms. For B_t a cut through spent items gives B_h(u). In an interior split the child free lengths are nonnegative, with sum T−a−c−n≤u, and each has an inner end at most n≤u. Hence

    B_t(u) ≤ max(B_h(u),2 J_h(u)) + o(W_t u^α).

The factors 1/b and 2/3 leave room for the errors.

**A moving left endpoint.** For Z_t with u<T/4, both values of a+n are ≤H since n≤T/(t+1). Use the leftmost change in THREE-97. For the two left states first reduce their right ends to the smaller of the two, compare at that fixed end, then restore the new end. All intermediate states belong to the domain. Thus Z_t(u)≤Z_h(u) plus the suppressed errors. For D_t without a crossing the same argument gives D_h(u), also when both values of a+n are ≥H. At equality use the identical child formulas of THREE-97.

The map a↦a+F_t(a,c) is nondecreasing by deletion. In the remaining case a+n<H<a'+n', the final left child is full and empty of fresh positions. The old left child has free length

    H−a−C_L ≤ H−a−n+x ≤ u+x.

Since x'=0, THREE-97 gives x=O(u/log(2+u)). The old left contribution is therefore bounded by B_h(u+O(u/log(2+u))). In the right child the left end moves from x to a'+n'−H≤u. Compare both to zero at the smaller right end, paying Z_h(u) plus the negligible D_h(x) and right-end changes. Consequently

    D_t(u) ≤ max(D_h(u), B_h(u+O(u/log(2+u))) + Z_h(u)) + o(W_t u^α).

The crossing term has leading coefficient at most 3+1=4, versus 8 allowed for D_t. Every continuation with unchanged coefficient gains the factor 1/b. This proves (4) by induction with K covering the remaining finitely many heights.

**Conclusion.** By (5), N_t of order 2^t/t, and (4),

    |d_t| = O(b^t N_t^(α−1) + t/N_t).

Choose α and log₂ b positive with sum strictly below min(η,1). The polynomial factors are absorbed in the remaining exponential margin. Sum this geometric bound above t, using d_j=δ_j−δ_(j−1) and THREE-40. This proves the stated rate and independently implies convergence from the coarse capacity estimate. It also gives a uniform subexponential bound on |P_t|, even at highly unbalanced exhausted ends. The exact value of γ and whether the numerator of the rate can be bounded by a polynomial remain open.

## THREE-99 · A saturated split leaves room for at most one

The constant 17 in (2) can be replaced by **one**, and one occurs already at height three. This refinement emerged from `python3 -B oscillation.py`. It builds every F table by THREE-34 through t=12. It checks both ends for symmetry and unit increments, and counts the maximum slack in each feasible fresh split, using the prescribed outer cases of THREE-97. At t=12 it counted 8121698 choices with slack zero and 760754 with slack one. The first example is (a,n,c)=(0,1,1) at t=3 with x=0,y=1. See oscillation.log. No control_outcome returned.

**Proof.** In THREE-40's replacement argument, one removed fresh candidate at an edge always pays for two spent positions at any positive height. It can lose a lie option only at a mixed node. Height one holds at most one fresh by volume. Therefore at most h−1 options are lost out of h+1. If one child of an interior split could take two more fresh, replace one fresh on the inner edge of the other child by two spent positions. This permits x+2,y−1 and contradicts maximality. If y=0 use x+1,0 since c+n<H. The prescribed outer case already has slack at most one. The same observation also gives F_h(a,c)−F_h(a+u,c)≤ceil(u/2) for h≥1 when the larger input is admissible, by repeated replacement.

### THREE-94f · Alarm policy at full width

alarm4096.log records a unique solution from 13856 sample reports, with all 4096 trits recovered from the reports and parameters alone. Generating questions and then replaying them took about 252 and 265 process seconds respectively, each with peak 2010 intervals. Initializing with the opposite orientation and changing at every one of the first 1165 transitions gave the correct word in 13104 reports (peak 3253). Neither path needed the emergency questions. No control_outcome returned.

## THREE-100 · Depth 25 narrows the constant

The streamed staircase finished at depth 25. Use the THREE-87 command for stream.cpp then `python3 -B streamed.py 25 >merge25.log`, `python3 -B weighted.py 25` and `python3 -B reader25.py`. The last checks the chosen affine intercepts on all 1184049 rows using integer products, then uses SAMcalc precision_report for the final rational inequalities. With d=9, S=138639/12800 and

    (α,K)=(2.338747,1617.391316), (β,J)=(2.338899,1092.403658),

THREE-43 gives **2.33685 < γ < 2.34045**. Logs are stream25.trace (28760840958 transient encoded bytes at the last stored level, 1864.44 process seconds overall), stream25.log, weighted25.log, reader25.log. All overlapping pivot rows through depth 23 matched. No control_outcome returned.

### THREE-95b · Second two-order solution

The same verifier also accepted the cyclically equivalent axes 0 and 6 at eleven trits with cap 64, 443111 nodes. In memo11.log cap 4 was inconclusive for every tested second axis 1 to 10. Cap 64 was inconclusive for 1,2,3,4,7,8,9,10, with global allowance 130000000. No control_outcome returned.

### THREE-96d · Recovering the long word under the strongest cap

With 1253 changes protected, the sample decoder needed 13140 reports and at most 1976 intervals. The separate replay from reported bits alone returned every trit with the same cut digest in 247.738 process seconds. With all 1253 changes placed first it took 13301 reports and at most 3341 intervals. See self4096.log, self4096_sample.json, self4096_replay.txt and self4096_front.json. These demonstrations are paths through the policy. The uniform guarantee comes from the proof. No control_outcome returned.

## THREE-101 · Solve two capacities against each other

The rate proof suggested storing the **largest fresh count** rather than a boundary of a winning region. This led to a much shorter exact computation. With a spent on the left and c on the right, F_t(a,c) counts how many items with one error still available can fit between them in t questions. The same subroutine supplies an actual strategy.

**Exterior case.** Write T=2^t, H=T/2, h=t−1. Order a≥c by reflection. If T−a−c≤t no fresh item fits. At t=0 a free slot holds one, and at t=1 two free slots hold one. For t≥2 put l=max(0,H−a). If a≥H or F_h(0,c)≥l then at least l fresh fit by a cut taking H−l spent on the left and all fresh on the right. In the case a≥H this simply asserts feasibility of zero fresh. By THREE-34 the exact answer is the largest n≥l for which

    n ≤ f(n) = F_h(a+n−H,c).

The domain is l≤n≤T−a−c. Iterate n←max(l,f(n)). For |n−f(n)|≥2 the gap contracts to at most ceil(|n−f(n)|/2) unless the lower clamp intervenes, by THREE-99. In the clamped case f(n)<l≤f(l), so the same estimate holds. At gap zero the answer is n. If f(n)=n+1, test n+1 once. If f(n)=n−1, n−1 is feasible and optimal. This solves the decreasing case without assuming an integer fixed point.

**Interior case.** Otherwise every feasible split has n<H−a, hence also n<H−c for the optimal population. Use the fresh split with caps

    x≤L(y)=F_h(a,y),      y≤R(x)=F_h(x,c).

On y=0,…,min(H−a,floor(H/t)), the map y↦R(L(y)) is nondecreasing and maps the domain into itself since R(0)<H−a and R(0)≤floor(H/t). Also L(y)≤H−a≤H−c, so every call is valid. Iterate from any point to a fixed point. After the first comparison the iterates are monotone and bounded. Successive gaps contract to at most ceil(gap/4) by two applications of THREE-99. A final unit gap cannot persist indefinitely since a displacement of two maps to at most one.

At a fixed pair x*,y* both inequalities are equalities. Any feasible y≤y* has x+y≤L(y)+y≤L(y*)+y* by the one-Lipschitz property. Any feasible y>y* has x<x* and the symmetric argument applies. Thus **every fixed point gives the exact maximum**, including when two adjacent points work. An optimal query splits at x* fresh. For fewer candidates, remove surplus positions and keep that policy on the others. In the exterior case the cut is after H−n leading spent. Translate by reflection if the ends were exchanged. Empty or full truth sets are valid as in THREE-34.

**Where work went.** coupled.cpp uses unsigned integers and a direct-mapped cache comparing both stored arguments and the height. The floating estimate p=r+2.3386 for a child initializes the iteration at a clamped position using the two linearized equations p x+y=H−a and x+p y=H−c. All subsequent decisions and the answer are exact. At height 28, depth.log recorded 1109917026 cache probes and 98324320 misses for the earlier consumed-prefix recursion. The new method used 67300 probes and 24094 misses (coupled46.log). These counters count entries reaching the respective memo checks, excluding trivial returns. Both loops start with small depths and keep prior values. The earlier 2^26-slot cache used 16 bytes per entry. The new 2^24 slots take 24 bytes per entry. They compute the same maximum from different subproblems. Wall times in the logs are descriptive, with other work running. No complexity exponent for all cache misses follows just from the local contraction.

**Controls.** The initial version coupled_first.cpp reached t=31 with the same values (coupled.log). The lower clamp was added before wider trials because a downward jump need not respect the domain of the all-right case. Run

    g++ -O3 -std=c++17 -DTEST -DBITS=19 coupled.cpp -o coupled_test
    python3 -B test_coupled.py
    g++ -O3 -std=c++17 coupled.cpp -o coupled
    ./coupled 31

The control compares against endpoint.py on every admissible pair at heights 0 through 10 and 1000 seeded pairs at each height 11 through 16. All 708132 matched (test_coupled.log). Height 31 gives **62538600** fresh. No control_outcome returned.

## THREE-102 · Making the subexponential factor explicit

The proof of THREE-98 gives the more informative asymptotic bound

    |δ_t−γ| ≤ 2^(−t+(1+o(1)) t log log t / log t).

Here logarithms inside the ratio can be taken natural. To see the dependence on the parameters, freeze a large final height m. In (4) take (all logs in the following choices natural)

    L=log m,  b=1+1/L,  K=exp(4m/L),
    α=(log L+2 log log L)/L.

Induct only through m. For heights t≤m/L every claim follows from |P_t|=O(2^t), by volume and the coarse bound. For u≤exp(m/L) the local claims follow from O((m+1)u). For the remaining t,u, all constants in the structural inequalities of THREE-97 and (3) are absolute. In the full-interval step the D_h(N_t) contribution relative to W_t T^α is O((L/m)^α). In the local steps the side terms and the change in d_t n relative to W_t u^α are O((C L/m)^α) plus O(m/K) by the minimum inequality in THREE-98. For fixed C these are o(1/L) by the displayed choice of α. The enlarged free length in the crossing has ratio at most 1+O(L/m). Thus all errors fit the 1−1/b margin for sufficiently large m, including the fixed small coefficients for S and E. This justifies using (4) with the varying parameters.

At t=m, (5) now gives |d_m|≤2^(−m+(1+o(1))m log log m / log m). Summing the tail preserves the bound. For example, for each fixed positive ε replace 1+o(1) by 1+ε and majorize the ratio log log j / log j by its value at m for all j≥m sufficiently large. This is an asymptotic estimate, with no explicit threshold claimed.

## THREE-103 · Store two live comparisons per allowed error

For a fixed ordered list, binary thresholds and at most b bad answers, an arbitrarily long observed history has an exact incremental summary. Store the first and last viable rank, the number e of known errors common to every rank between them, and **at most 2(b−e) reported cuts**. A cut with the same truth value at both endpoints has constant cost. Each remaining yes costs an error at the last rank, each no at the first. This proves the bound with multiplicities. No future report can revive a discarded rank.

For each new report, cut the remaining span into blocks at the distinct internal cuts. Replace each block by one integer and each test by the corresponding inclusive threshold on these integers. Call SAMcalc bounded_replies with budget b−e and at most 2b+2 representatives. Trim to the new extreme viable ranks and absorb the now constant tests. If nothing survives store the empty state. Repeating this procedure recovers every sublevel up to b, including multiplicities via block lengths. It uses O(b+1) records, and O((b+1)²) elementary comparisons for one update with the current built-in. Rank bit lengths still matter.

There are at most b+1 maximal viable runs. Each internal gap starts with a yes threshold and ends with a no threshold, consuming a distinct internal instance of each. Both counts are sharp simultaneously. At ranks 0,…,2b, ask each boundary once, yes at even indices and no at odd ones. Miscounts alternate b and b+1. All even ranks survive. This proves sharpness of the internal cut count in this representation. It does not constrain unrelated compression formats.

`python3 -B capsule.py` compares every prefix on 120 seeded histories per b=0,…,8, with 40 reports per history. Testing the full budget and an additional random subbudget when distinct gave 72844 agreements against direct bounded_replies. Sharp examples were included for each b (capsule.log). No control_outcome returned.

## THREE-104 · Recover one of 2,541,865,828,329 words with a two-cut history

Use one primary signed order and 26 trits. The population 3^26 exceeds the unrestricted volume bound 2^46/47 for 46 questions. Yet **47 suffice** since F_47(0,0)=2795819157894. This is a new width at which even one order reaches the information lower bound (see compact.log). The algorithm answers a single history without building the policy tree.

```sh
g++ -O3 -std=c++17 cut.cpp -o cut
python3 -B livecut.py 8 18
python3 -B livecut.py 26 47
```

livecut.py converts the seeded hidden word with SAMcalc signed_readings, using order zero. The solver receives only the current counts, horizon and comparison replies. At b=1, when any fresh positions remain, the viable ranks are contiguous since the single truthful interval lies between the two possible groups of spent positions. Indeed moving away from this interval in either direction only adds disagreements. THREE-103 returns these counts exactly. Once all candidates are spent, two intervals may remain and ordinary binary search suffices.

**The cut.** For feasible (a,n,c) and a≥c, take the exterior cut of THREE-34 when a+n≥H. Otherwise both ends fit and a feasible interior split exists. In THREE-101 replace L,R by min(n,L),min(n,R) on 0,…,n. These maps are well defined since both a+n and c+n are at most H. The same argument gives x+y≥n at their fixed point, so x,n−x works by monotonicity. Cut after a+x possibilities. Reflect if necessary and clamp to a nonconstant cut on the active candidates by THREE-34. Convert to a physical integer via History.at. The capacity cache belongs to the planner. The two-cut statement refers to the data needed to summarize the reports.

At 26 trits with seed 116, rank 1712895129788, no error needed 46 readings and an error at step 1 or 23 needed 47. The 8-trit input took 16,18,18 in the same three modes with middle error at 9. Both reached at most two internal reports. The 8-trit depth is for a single order. The switchable result in THREE-48 uses 17. The logs livecut8.log, livecut26.log and corresponding JSON files retain costs, questions, reports and counts. Reusing the cache across the three cases affects probe counts. No control_outcome returned.
## THREE-105 · Why a losing tree cannot keep duplicating the same word

This leads to a second-order law for **every fixed number of errors**. The model is one ordered population with a single binary threshold chosen after each previous report. A candidate has an individual remaining allowance k from 0 through a fixed b. At a question it loses one unit if its predicted answer disagrees, disappearing below zero. We may always restrict to the survivors in their original order. A cut of the survivors is an ordinary threshold of the original order.

**Losing tree rule.** At a losing state with j>0 questions left, the yes child gets harder as the cut advances from zero through the population and the no child gets easier. If the yes child already loses at zero, take both children there. The other child is the unchanged state, also losing. Otherwise the yes child loses by the last cut. Take the first losing yes child and the no child one cut earlier. Both lose. In this latter pair just one candidate, the pivot, appears at its unchanged allowance in both children. All other candidates have their usual truthful and error transitions. This is a certificate of a failed search. The two branches need not be answers to a common physical question. Constant questions give no additional identification power, since one child keeps the full state.

Fix one candidate X present initially, and follow it to depth d in this tree. Away from a pivot at X, the path is determined by indicating the at most b steps on which X disagrees. Whenever X itself is the pivot, choosing the yes child spends a unit for **every larger candidate**, and choosing the no child spends a unit for **every smaller candidate**. If both kinds of choice occurred more than b times, nobody could accompany X, contradicting that the state loses. Thus one may specify a default pivot direction and at most b exceptional steps. This description reconstructs the path sequentially in the chosen tree. The number of losing nodes containing X at depth d is at most

    2 (Σ_(i=0)^b binom(d,i))².

Truncated trees satisfy the same bound. The argument includes all candidates even when the sequence of allowances is irregular.

## THREE-106 · A terminal subproblem with mixed error budgets

Let E(h) be 1+h plus the largest absolute value of

    a+c+(j+1+γ) F_j(a,c)−2^j

over all admissible ends and 0≤j≤h. By THREE-98, log E(h)=o(h). Indeed replacing p_j by j+1+γ in (4) costs at most N_j times the error in THREE-98. Taking the maximum over earlier heights preserves the bound.

**At most one remaining error.** Suppose the allowance-one items form q runs among the allowance-zero items. Give a zero item weight 1 and a one item weight j+1+γ at height j. At a winning state of height h the total weight is ≤2^h+O((q+1)(h+1)E(h)). At a losing state it is ≥2^h−O((q+1)(h+1)E(h)).

For q≤1 this follows from F_h and monotonicity, with the spent-only overflow handled directly. For larger q, expand an actual winning tree or the losing tree of THREE-105, stopping as soon as at most one run remains. In a winning tree pad singleton stops if needed. A child's one-items are a prefix or suffix of the parent's one-items. The children may share one pivot, but a gap between two runs can persist in **at most one** child, and no new gaps arise. Hence there are at most q−1 still expanding nodes per level. Weight sums exactly between children of a physical question. At a duplicated pivot the two child weights together exceed the parent by at most O(h+1), since one error transition was replaced by a truthful one. There are O((q+1)(h+1)) nodes including the stopped leaves. Summing proves both claims, including the height-zero base where a losing state has at least two candidates.

**Rare higher allowances.** At height h take a profile with at most K constant runs in total, m items of allowance ≥2, all allowances ≤b. Let W_low count only the zero and one items with the weights above. Then there exists a positive function B_b(h)=2^o(h) such that

    winning  implies W_low ≤ 2^h + (K+1) B_b(h),
    losing   implies W_low ≥ 2^h − (K+1)(m+1) B_b(h).       (6)

For the first claim delete all high items and apply the preceding argument. For the second expand the losing tree only while some high item remains and a question is available. Each expanding node contains at least one of the original m high items. By THREE-105 there are O_b(m(h+1)^(2b+1)) such nodes, and at most one more leaf than internal nodes. Any path has at most K+h runs, as a cut splits at most one existing run before lowering allowances and removing negative entries. At a leaf with no high items apply the preceding losing estimate. At a height-zero leaf with high items use the trivial deficit ≤1 for W_low.

To sum the tree, temporarily weight every allowance k by

    w_j(k)=V_j(k)+γ V_j(k−1),    V_j(k)=Σ_(i=0)^k binom(j,i),

with V zero for negative k, and weight zero for removed items. These weights obey Pascal addition, specialize to the two low weights and are O_b((h+1)^b). A duplicate pivot costs at most this bound. Sum the leaf estimates, then subtract the root's m high weights. This proves (6), for example with a sufficiently large b-dependent constant times (h+1)^(3b+5) E(h) for B_b(h). The allowance of polynomial losses at rare high items avoids any assumption that high items occur in a single interval.

## THREE-107 · The same constant governs every fixed number of errors

Let N(t,b) be the largest population recoverable in t ordered binary comparisons despite any b wrong answers. For fixed integer b≥2,

    2^t/N(t,b) = V_t(b) + γ V_t(b−1) + O_b(t^(b−2+o(1))).    (7)

Equivalently this is

    t^b/b! + (γ+(3−b)/2) t^(b−1)/(b−1)! + O_b(t^(b−2+o(1))).

For b=1 the same main expression holds with the much smaller error of THREE-98. In particular for **two** mistakes the extra cost above the counting bound is γt+O(t^o(1)), and for **three** it is γt²/2+O(t^(1+o(1))). These are asymptotic statements for unrestricted feedback between successive ordered comparisons. No assumptions about a distribution of faults are used.

**Proof, terminal reduction.** Choose h=ceil((b+3) log₂ t), r=t−h for sufficiently large t. From a uniform b-allowance population, every surviving state after r reports has at most K=2b+1 constant runs by THREE-103. Put D=(K+1)B_b(h)=t^o(1), enlarging it as needed so that D≥h+1+γ. Write W_low for the low cost in (6) at height h. A winning terminal problem must have W_low≤2^h+D. Conversely, with terminal costs

    u_0=1,   u_1=h+1+γ,   u_k=D for 2≤k≤b,

a total cost ≤2^h−2D ensures it wins, by (6).

**Upper bound on population.** A padded winning policy on N words has exactly N binom(r,b−i) occurrences of words with residual i at the frontier, since each word and set of erroneous prefix positions generates a unique transcript and vice versa. Thus

    N L ≤ 2^r (2^h+D),
    L = binom(r,b)+(h+1+γ) binom(r,b−1).

**Construction.** Extend u by zero below zero and put U_j(k)=Σ_i binom(j,i)u_(k−i) for j remaining prefix steps. At each physical question use a cut making the two child totals as equal as possible, with weights U_(j−1). The difference changes from one sign to its opposite as the cut goes from empty to full. A single jump has magnitude at most twice the largest weight difference, so each child is at most half the parent plus O_b(D(j+1)^b). These weights add exactly by Pascal's rule. After the r steps the accumulated excess over 2^(−r) times the initial weight is at most C_b D by the convergent series Σ_(j≥1)(j+1)^b/2^(j−1). Empty or full cuts can be replaced on nonsingletons by a nearest nonconstant cut with at most a constant-factor change in this estimate. Singletons may stop.

The price per initial word is

    U_r(b)=L+D Σ_(i=0)^(b−2) binom(r,i).

Therefore floor(2^r (2^h−(C_b+2)D)/U_r(b)) words fit. This is an existence construction. Finite strategies need not know γ, since they can instead use exact recursive tests.

**Combine.** The capacity fraction lost or gained through D/2^h is t^(−b−3+o(1)); the floor changes the reciprocal population cost by exponentially little. Both extra terms involving residuals ≥2 are negligible at second order. Explicitly Pascal convolution expands w_t(b)=V_t(b)+γV_t(b−1) into L plus the terms binom(r,b−i) w_h(i) for i≥2. Their total is O_b(t^(b−2)(h+1)^b). This proves (7) and the expansion by the first two coefficients of the binomial polynomials. The argument leaves the coefficient at order t^(b−2) open.
## THREE-108 · All the polynomial terms of ordered search

For each fixed integer k≥0 let N(t,k) denote the maximum population for t adaptive binary thresholds in one order with at most k false replies. There are real constants c_i independent of t, with c_0=1 and c_1=γ, such that for **every** fixed k and every η>0,

    2^t/N(t,k) = P_k(t) + O_(k,η)(2^(−(1−η)t)),
    P_k(t) = Σ_(i=0)^k c_i V_t(k−i).                     (8)

Here V_t(j)=Σ_(l=0)^j binom(t,l) for j≥0 and is zero below zero. Thus, for example, the price for two lies is

    1+t+t(t−1)/2 + γ(t+1) + c_2

up to exponentially small error. A single new constant appears at each order. In particular one can take consecutive differences of the price at k errors to recover the price at k−1 errors with exponentially small error. This strengthens THREE-107. The following proof is analytic and does not assign numerical values to c_i for i≥2.

We prove a stronger assertion simultaneously. At height t give a candidate with j remaining errors weight P_j(t). For any finite ordered list with allowances 0 through k in s constant runs,

    winning  implies total weight ≤ 2^t + (s+1) 2^o(t),
    losing   implies total weight ≥ 2^t − (s+1) 2^o(t).      (9)

In (9) a bound denoted 2^o(t) can depend on k but is uniform over the lists. We may enlarge it to cover any fixed polynomial. Work only at sufficiently large heights where the polynomials are positive and increasing in the allowance. Finite initial heights can be handled by using positive weights there and stopping expansions there. In particular no positivity at zero of the limiting polynomials will be required.

**Induction setup.** At k=0 the claim is ordinary binary search. Assume (8),(9) through k−1. At lower allowances put P_−1=0 and use

    P_i(t) = P_i(t−1)+P_(i−1)(t−1).

At k provisionally use p_t=2^t/N(t,k). We know p_t is of order t^k from THREE-28, or THREE-107 for k≥2 and THREE-37 for k=1. The same order estimates hold for the volume V_t(k). Write T=2^t, h=t−1 and H=T/2. Errors called negligible below are bounded by 2^o(t), with constants uniform in the profiles. The proof uses the induction hypothesis only for lower allowances.

### THREE-109 · Replacing a long block inside any winning list

A comparison history in a physical tree separates two sides of a fixed boundary as follows. At each cut designate one child so that proceeding to the other child spends one unit for all surviving items on one particular side of the boundary. If the cut is to the left choose the no child as designated, and if to the right choose yes. At the boundary either convention works. If items from both sides survive, there have been at most 2k undesignated steps, at most k on account of each side. The same argument works in a losing tree of THREE-105, using the side of the duplicated pivot to decide which child is designated. A pivot lying on the left allows a designated no child, since every item on the right disagrees with yes. Thus at depth d at most Σ_(i≤2k) binom(d,i) nodes still span the boundary.

Suppose a winning list at height t contains m consecutive items of a common positive allowance j≤k. Fix ρ>0. If m≥exp(ρt), we may replace that block by at least a_ρ m t items of allowance j−1 for some a_ρ>0 and large t. The rest of the list is unchanged. To prove it stop the padded policy with d=floor((log₂ m)/2) questions left. At most polynomially many cells contain both members and outsiders, by applying the boundary count at both ends. Each cell contains at most 2^d viable originals by volume. Delete all members that ever reach such cells, losing o(m) positions.

Replace each remaining member by floor(d/(4k+4)) copies in consecutive positions, keeping their prefix answers truthful on exactly the old side of every cut. This means each copy uses the original position to evaluate the question, including on erroneous prefixes. Every surviving copy with allowance r−1 at the frontier comes from a member with r≥1 remaining there. There are no outsiders in such a cell. Its new total weight at height d is at most half of 2^d for large d, since

    floor(d/(4k+4)) P_(r−1)(d) ≤ V_d(r)/2

uniformly for 1≤r≤k, and the original cell satisfied the disjoint volume bound. The cell has at most t+1 constant runs among the copies since the prefix used at most t cuts, and removing positions cannot increase the number of runs. Apply (9) at the lower allowances to solve it. Other cells can use their old policies after deletion. All duplicates are tested as blocks until the frontier. This proves the replacement independently of all occupants outside the block.

### THREE-110 · The central block and the accuracy of a maximizing split

Consider a block of allowance k surrounded by two sides L,R of allowances strictly below k. Each side is listed from the outside toward the center in nondecreasing order. We use concatenation in this orientation. Write L⁻ for lowering every allowance in L by one, discarding negatives. A side is determined by its k counts. Write

    a=|L|_t=Σ_(i<k) P_i(t) L_i,    c=|R|_t,
    dist_t(L,L')=Σ_(i<k) P_i(t) |L_i−L'_i|.

Only the norms and distances use the vertical bars here. By lower Pascal addition, |L|_t=|L|_h+|L⁻|_h. Lowering before measuring at h reduces norms and distances by a factor O(1/t). Admissible sides mean that the list with zero central items wins. Let n=F_t(L,R) be the largest feasible central count, and put

    Q_t(L,R)=a+c+p_t n−T,    e_t=p_t−p_h−P_(k−1)(h).

In particular Q_t(0,0)=0, where 0 denotes the empty side.

**Sensitivity on the volume scale.** Changing a side by one insertion of a lower item decreases F by at most one on the admissible domain. Replace the nearest central item, shifting the intermediate lower items toward the center. Each new allowance is at most its predecessor's allowance at that position because the side is sorted. For several changes pass through the componentwise common sublist. This gives the crude bound by the sum of the absolute count changes.

For any fixed ρ>0 a stronger bound holds for changes in both sides with combined distance ≤u, u≥exp(ρt):

    p_t |n−n'| ≤ C_ρ u.                                (10)

Indeed at most O(u/t^i) items of each allowance i need to be added. To add this many i-items in the correct place, recursively provide O_ρ(u/t^(i+1)) extra items of allowance i+1 with a sufficiently large constant. Then use THREE-109 on exactly this many of the **outermost** i+1 items, which are consecutive and immediately after the i tier, retaining the original number of i+1 items. Delete excess copies. At tier k simply use central positions. This uses O_ρ(u/t^k) central positions for each tier and side, and all the blocks to which replacement is applied can have size ≥exp(ρt/2). If the center is too small for this construction the bound on a decrease is already true. Pass through the common sublist for simultaneous changes. The same proof with u enlarged to exp(ρt) covers small distances with an additive O_ρ(exp(ρt)) on the right. For later use, applying THREE-109 to the whole central block and invoking (9) at k−1 gives

    p_t n ≤ C_ρ (max(0,T−a−c)+exp(ρt)).                (11)

Indeed if n is below exp(ρt/2) the additive term suffices, and otherwise the lower-allowance replacement has weight at least a constant times p_t n. The lower-only list has a bounded number of runs.

**Split accuracy.** A maximizing parent has an actual first cut. Call it central if it gives x and y=n−x of the central items to the left and right, including x=0 or y=0 at the edges. The children's sides and centers are

    (L, x, R⁻ followed by y items of allowance k−1),
    (L⁻ followed by x items of allowance k−1, y, R).

If a central cut works, choose one. Otherwise the cut is strictly exterior, say in L. Write L=AB, with A the outer segment, and choose the largest such A giving a feasible left child and a winning pair. The left child contains only lower allowances. Its physical list is A followed by B⁻, n items of allowance k−1 and the reversed R⁻. This need not be sorted, but has boundedly many runs. The right child has sides A⁻ followed by B, and R, with all n central items. These sides **are** sorted. Exterior cuts in R have the reflected description. When n=0 the two edge cuts refer to the same middle position.

In an exterior pair the lower-only child has weight H up to negligible error. Indeed moving one position toward the center makes it lose while the other child only gets easier. Apply (9) before and after that move. The change of weight is polynomial in t. In each child modeled by a central count, including zero in a central split, the actual count differs from the maximum on its sides by at most 2^o(t).

Here is a proof of the last statement. Fix any sufficiently small λ>0 and set m=ceil(exp(λt)). Suppose the left child of a central split has room for at least 4m additional central items.

* If y≥m, convert m central positions in the right child to at least m+1 positions of allowance k−1 by THREE-109. The new split x+m+1,y−m works: the left child needs fewer lowered items, and the right has the required new lower positions. This contradicts maximality.
* If y<m, put all n+1 central items on the left and start the cut at the edge of R. In the right child, lowering the y old central positions gives a winning lower list. The proposed change adds just one item of allowance k−1 to that lower list. Its weight exceeds H by at most a negligible amount by (9). Move the cut into R until the right child wins. Moving each position lowers its weight by at least one for sufficiently large t. By (9) at most 2^o(t) moves are needed, or all positions if fewer. In the latter case every item has been lowered, with total weight O(T/t) by the parent's volume bound, hence the child wins. In the left child each move adds or upgrades one lower item while keeping the side sorted. One spare central position suffices per move by the same ordering argument as in (10): an upgraded item can be provided by moving the intervening items one place out toward the new demand. More precisely, the sorted list after adding one item of the upgraded allowance and deleting the old item is a sublist of the list after just the addition. The y lowered positions are no longer needed and at most y+1 central positions are required beyond x. This contradicts maximality again.

For an exterior pair with the left child retaining all central items, add one central item there and one lowered item on the right. Move farther into R by the same lower-weight argument, using only a negligible number of spare central positions. The right-retaining case is reflected. Thus the claimed bounds hold for every λ. All uses of (9) in these moves have bounded run count.

Consequently, up to negligible additive error,

    Q_t(L,R) = Σ Q_h(child sides) + e_t n,              (12)

where both central children contribute, or just the central-count child in an exterior split. This follows by summing weights at the actual cut, since each lower item has an exact Pascal recurrence, and replacing the actual central counts by their maxima changes each weight by only 2^o(t).

### THREE-111 · Endpoint continuity with several allowances

We give details of the uniformity in (12). In particular, a moving cut inside a lower tier must not be counted as a new free perturbation at every level.

Write d(L)=|L|_h−|L⁻|_h and put

    D=|L⁻|_h+|R⁻|_h+P_(k−1)(h)n,
    z_L=H−D−d(L),      z_R=H−D−d(R).

In any admissible state D=O(T/t) by volume. For a central cut z_L,z_R≥−2^o(t) since lowering the central items of either child to k−1 gives a winning lower list. In an exterior L cut, d(A)=H−D+O(2^o(t)) by lower-only saturation. Thus z_L=−d(B)+O(2^o(t)). Analogous statements hold on the right. For large t each increment of d on one item is positive and comparable to its weight at t. Also

    z_L+z_R = T−a−c−2P_(k−1)(h)n.                      (13)

Fix an arbitrarily small λ>0 and choose 0<ρ<λ/4. Below consider u≥exp(ρt), with negligible errors absorbed into O(u/t). When only L changes by distance ≤u, (10) implies D changes by O_ρ(u/t). Thus z_L changes by O_ρ(u) and z_R by O_ρ(u/t). In the following uses of (10),(11) at child level one can take parameter ρ/2 so that the additive term is O(u/t). Constants denoted C may depend on ρ,k.

**Movement rules.**

1. In two central splits, let v be the maximum of p_h times the changes of x,y in absolute value. Child side distances combined are O(u+v/t), by lower Pascal weights. Split accuracy and (10) at the children give v≤C(u+v/t), hence v=O(u). The old and new left children thus differ in L by at most u at height h and in the other side by O(u/t). Both differences at the right child are O(u/t).
2. In two exterior cuts in L, the changed retained side A⁻ followed by B moves by distance O(u). Indeed the d-masses of the two prefixes A differ by O(u/t). For two sorted lists at distance u, prefixes with d-masses differing by v are at weighted distance O(u+v). To see this, intersect the lists by taking the smaller multiplicity at every tier. Restrict each prefix to this common list. The discarded weights total O(u), and the two remaining prefixes are nested with d-mass difference at most v+O(u). This proves the assertion for prefixes and hence for suffixes. The other side R is unchanged. If both exterior cuts are in R, its transformed side changes only by O(u/t) since the original R is identical. L then propagates directly.
3. Suppose a central split is compared to an exterior cut in L. Then |z_L|=O(u) at both states, and the exterior suffix B has weight O(u). The central left child has free length H minus its two side weights equal to z_L+P_(k−1)(h)x. By (11) and split accuracy, p_h x≤C(u+p_h x/t), hence p_h x=O(u). This child's free length is O(u). Its Q_h term has no counterpart in the exterior split. In the shared right child only the left side changes, by O(u), since both are obtained from L⁻ by adding x lowered positions or restoring B. Both left side weights there are O(T/t+u). At the parent the moving left end is near the midpoint: a=H+O(T/t+u). If the exterior cut is in R instead, the same estimates for z_R and y use u/t in place of u. This gives an unmatched right child with free length O(u/t) and a shared left child with direct L change plus O(u/t) on the other side.
4. For opposite exterior cuts, the two values of z_L,z_R need not each be small by the sign conditions alone. But in an exterior L cut lowering all retained central items in the right child gives a lower-only weight D+d(R)+d(B). In particular this weight is at least D+d(R), since the inner suffix B was retained at its full allowance. Thus z_R≥−2^o(t). Reflection gives the reverse statement for an exterior R cut. Consequently both |z_L|,|z_R| are O(u) in both states. Equations (11),(13) show the free lengths T−a−c are O(u), absorbing O(p_t n/t). Also a=H+O(T/t+u).

In rule 4 the exact right-child lower weight is D+d(R)+d(B), obtained by replacing B⁻ by B. Only the inequality is used.

**Inductive bounds.** We now prove that for all admissible sorted sides, Q_t=2^o(t) in absolute value. With constants λ,ρ as above let

    M_t(u)=K exp(λt) max(1,u)^α,
    f(s)=min(1,(8s)^ν) for s≥0.

Choose ν,α positive and sufficiently small depending on λ,ρ and the constants of the movement rules. The following bounds hold with a common K≥1:

* (S) With one empty side, |Q_t|≤0.01 M_t(T).
* (E) In general |Q_t|≤0.02 M_t(T).
* (B) For free length T−a−c≤u, u≥0,

      |Q_t| ≤ (1+3 f(min(a,c)/T)) M_t(u).

* (D) For two states differing in the left side at distance ≤u, u≥0, put s=max(a,a')/T. Then

      |Q_t−Q'_t| ≤ (20+80 f(s)) M_t(u).

Reflection supplies the same assertions with sides exchanged. The smaller factors near zero ensure that a split at the midpoint is followed by two easier estimates. Choose K to cover the finitely many starting heights. At those heights finitely many admissible lists exist by volume.

At the empty sides, a central cut works for the maximum n: if all top items were on just one side, that side would have to fit the unchanged population one step earlier, and moving to the edge of the center works too. Apply (12) and (D) at h against empty sides. The incoming lower masses are O(T/t). Therefore

    |e_t| N(t,k) ≤ C M_h(C T/t)+2^o(t) = o(M_t(T)).       (14)

Here and below little-o estimates are uniform in K≥1. At one empty side an exterior cut retains one single-sided child. In a central cut the inner sides and the lowered versions of the original sides have weights O(T/t). Comparing to one single-sided child and one empty state costs O(M_h(C T/t)) by (D). With general sides compare instead to two single-sided children or, for an exterior cut, keep just the one general child. Thus (S),(E) follow from the same bounds at h, with factor exp(−λ)2^(−α) and negligible relative errors.

For u≤exp(ρt), (D) follows from the crude count bound and (B) from (11), since p_t is polynomial and free length is bounded below by −2^o(t) via (9). For u≥exp(ρt), contributions from (14) to (B) or the difference in (D) are o(M_t(u)). Indeed the relevant ratio n/N(t,k) or |n−n'|/N(t,k) is ≤min(1,C u/T) by (10),(11). Multiplying (14) by this ratio and using min(1,v)≤v^α for 0<α<1 proves the claim. Every change at distance O(u/t) at h is also o(M_t(u)) by (D) there. All additions of 2^o(t) are absorbed since λ>0 is fixed. When both sides change, compare via common sublists to keep admissibility. In particular if one side changes by O(u/t) and the other by u, first move the small side to the common sublist and restore it afterward. Only the two small changes use the full constant of (D).

For (B), u≥T/8 follows from (E) for α small. Otherwise a single exterior child has free length at most u+2^o(t). This follows by summing the free lengths of both children: the sum is T−a−c−P_(k−1)(h)n, and the lower-only child has free length ±2^o(t) by saturation, counting all its lower items as sides. In exterior L the left weight a is at least H−O(T/t) by the sign of z_L. The retained child's left weight is at most a and its right weight at most c. Thus its smaller normalized end is at most twice the parent's. Its coefficient in (B) grows by at most 2^ν. In a central split the same free-length sum holds and each child has free length at least −2^o(t) by lower feasibility. Each has one end O(T/t), so each coefficient is 1+o(1). Because a+c≥7T/8 and a,c≤H+O(T/t) by z_L,z_R, the parent coefficient is 4. This proves (B) using 2^ν<exp(λ/4).

For (D), take a constant C≥2 larger than all fixed distance and free-length factors in rules 1–4. Choose α so small that C^α<exp(λ/4) and α<1/4. If u≥T/(16C), (E) gives the claim, decreasing α as needed. Otherwise in rules 1 and 2 a single main change propagates to a child with distance at most C u, and the normalized moving side there is at most 2s. Its coefficient grows by at most 2^ν and the other terms are negligible. This covers rule 3 for exterior R as well. For rule 3 with exterior L, the parent coefficient is 100 since a=H+O(T/t+u), enlarging C if necessary. Pay at most 4 M_h(C u) by (B) on the unmatched child and at most 100 M_h(C u) by (D) on the shared child. To ensure the latter coefficient is smaller than 100, take the large-u cutoff even smaller: choose a fixed δ>0 such that f(4Cδ)≤1/4 and 2Cδ≤1/8. Use (E) for u≥δT, reducing α further so 0.04 δ^(−α)<1. Then for u<δT both moving sides of the shared child have normalized weights ≤4Cδ for sufficiently large t. Its coefficient is at most 40, which together with 4 fits. In rule 4 use (B) twice at height t, costing at most 8 M_t(C u), below the available 100 M_t(u) for sufficiently small α. This is not circular: (B) at height t was proved before (D) at that height.

All choices can be made in order. First take λ,ρ. Fix C from the movement estimates, then ν,δ and finally α. In every comparison with unchanged type the height reduction saves exp(−λ), which more than pays the two factors exp(λ/4). This proves the induction for sufficiently large t. Since λ and then α may be arbitrarily small, (E) proves the asserted subexponential absolute bound. Equation (14) and N(t,k) of order T/t^k now give

    e_t=2^(−t+o(t)) in absolute upper bound.

### THREE-112 · From a central block to all ordered profiles

The polynomial Σ_(i<k) c_i V_t(k−i) has first backward difference P_(k−1)(t−1). Subtract it from p_t. The remaining first differences are e_t, whose tails are bounded by O_η(2^(−(1−η)t)) for every η>0 by geometric summation with a smaller positive margin. The limit is c_k. This proves (8). Replacing p_t by P_k(t) in Q_t costs at most 2^o(t), by volume. Thus (9) holds whenever a central top block has sorted sides: apply the bound at its maximum and monotonicity, using (9) at k−1 if the lower-only list already loses.

To remove the sorted-side restriction, start with s arbitrary constant runs. Use a winning tree or the losing certificate tree of THREE-105. Stop a branch when it has no remaining k item, when only one original run survives, or at a fixed sufficiently large base height. While expanding, at least one original run boundary is still spanned. By THREE-109 there are at most (s−1) times a fixed polynomial in t such nodes overall. The number of leaves is at most one more. When a single original run survives and a k item is present, that run started at k. In a physical tree all cuts at this path agree with the surviving k item. In a losing tree each chosen child is also the result of one actual threshold at that node. Thus moving away from the witness in either direction can only add disagreements. The remaining profile has a central k block and sorted sides.

Leaves with no k item can have several runs. A physical cut lowers a whole side, so two child lists can retain the same original runs, including copies at lower allowances. We account for these copies explicitly below.

For any original boundary, the number of leaves spanning it is at most a fixed polynomial in t by the boundary count summed over all depths. Thus the total number of original runs meeting leaves, counted with multiplicity over leaves, is at most the number of leaves plus (s−1) times this polynomial. Each leaf has at most t additional splits of runs caused by its cuts. This proves a bound of (s+1) times a polynomial for the sum of run counts. Apply (9) for lower allowances at the leaves without k. At the fixed base height a winning node's weight is bounded by a constant, and a losing node has nonnegative weight, which suffices for the corresponding one-sided bounds. Sum the leaf estimates using Pascal addition, charging at most a polynomial per duplicated pivot in a losing tree. This proves (9) in general and closes the induction.

The constants in the asymptotic estimates need not be known to use THREE-101's exact finite method. The next algorithm extends that method to arbitrary insertion points.

## THREE-113 · How many new candidates fit between old ones?

The fixed point of THREE-101 extends to **arbitrary** ordered sequences of remaining allowances. Given lists L,R, both written outside to inside, insert n items of allowance b between them. In physical order this gives L, the insert, then reversed R. The surrounding allowances may be smaller, equal or larger. Define F(t,b,L,R) as the maximum n recoverable with t questions or −1 if even zero fails. At t=0 use max(−1,1−length(L)−length(R)). Write D for decrementing allowances and removing negatives, and E(y) for y copies of b−1, empty when b=0.

A cut after x inserted items with y=n−x on its right works exactly when

    x≤f(y)=F(t−1,b,L,D(R) followed by E(y)),
    y≤g(x)=F(t−1,b,D(L) followed by E(x),R).

These are nonincreasing one-Lipschitz integer functions. Adding one adjacent lower item can be paid for by converting one inserted item, and a zero capacity can drop only to −1. Iterate y←g(f(y)) from 0 unless a negative value occurs. While nonnegative this increases weakly and is bounded by 2^(t−1). At a fixed point x=f(y), y=g(x), the proof of THREE-101 gives maximality among central cuts. Exterior cuts in L give n≤g(0)≤x+y since moving the cut to the left edge of the insert can only help the right child. The R case is symmetric. Thus any valid fixed point solves the entire problem.

**Negative cases.** If f(y)<0 for some y≤g(0), or f(0)<0, then f(g(0))<0 whenever g(0)≥0. A central feasible x',y' would require f(x'+y')≥0 by Lipschitz continuity. This implies x'+y'≤g(0), so one can put the entire insert on the right. The same is true for an exterior R cut, which requires f(0)≥x'+y' and hence f(x'+y')≥0. If g(0)<0 as well, neither exterior direction works and the base is impossible. Therefore it suffices to try cuts in L **including its inner edge**. A negative g(x) gives the reflected case since x≤f(0). All assertions also cover b=0.

**Exterior solver.** Move q positions at the end of L to the right of the cut. With L=AB, length(B)=q, the two caps are

    F(t−1,b−1,A followed by D(B),D(R)),
    F(t−1,b,D(A) followed by B,R).

When b=0 use a feasibility check on the left with no inserted positions, giving cap 2^(t−1) if feasible and −1 otherwise. The left cap increases weakly and the right decreases weakly. Maximize their minimum at the crossing by binary search in q. Every recursive call has smaller height. If n is less than a feasible maximum, simply retain n positions from the insert. The process also returns a cut for the maximum. Testing a pair of adjacent allowances with sum ≥t permits early rejection: whenever the two answers disagree, choose one of the answers so that a candidate with an error left pays for the conflict. That keeps both alive for all t steps.

**Evidence.** Run `python3 -B insert_test.py`, `python3 -B insert.py 15`. On every surrounding sequence of length 0 to 5 over allowances 0,1,2, every insertion position, b=0,1,2 and t=0,…,7, the independent room method of THREE-36 confirmed optimality and the returned cuts. An additional 2400 seeded cases used allowances through 4 at t=5,…,10. Total 50520 cases (insert_test.log). At t=15 the uniform maxima for b=1,2,3,4 are 1788,198,33,7 (insert.log). No control_outcome returned.

**Correction.** insert_initial.py began the exterior search at q=1. After the first 48120 cases it undercounted the optimum at t=9,b=1,L=(0,0),R=(0,2,3), returning 19 although 20 already fit (insert_initial.log records progress before the assertion). insert_debug.py located a smaller internal witness at t=6,b=1,L=(1,3),R=six zeros, where it returned −1 although zero fits at the omitted edge. The range in insert.py starts at q=0. No control_outcome returned.

## THREE-114 · Put the one-error capacity cache in eight bytes

The first t=46 calculation required 19251459246 cache probes and 6141057741 misses in the last step, after just 131255135 probes at 44. See coupled46.log. profile.cpp changed the initial child estimate to r+2.3385519 and counted requests per height. Among its 8199491 misses at t=43 the largest group was 852624 at internal height 18 (profile.trace). This suggested spending space on many entries for intermediate heights.

In compact.cpp for r≤30 encode the exact normalized key ((2^r+a)·2^r+c), where a≥c. Since c<2^r its highest set bit is 2r. This is at most 61 bits. Apply a permutation of 61-bit integers using xor with right shifts and multiplication by odd constants modulo 2^61. Right-shift xor is triangular with unit diagonal and odd multiplication is invertible. The upper 26 bits are the slot itself and the remaining 35 suffice for a full equality check. Store the answer plus one in the other 29 bits of a 64-bit slot, reserving zero for empty. Even the smaller 24-address-bit build has 27 answer bits, enough by volume. Larger heights use a separate 2^20-entry table of exact triples. These are computational storage choices. The decision formula stays exact.

Run `g++ -O3 -std=c++17 profile.cpp -o profile && ./profile 43 >profile.log 2>profile.trace`, or `g++ -O3 -std=c++17 compact.cpp -o compact && ./compact 49`. At 46 compact.log records 67925425 probes with 21803163 misses, using 512 MiB plus 24 MiB in the two tables. The larger cache and improved starting estimate both changed. At 49 the maximum is 10755932877130. The five-billion probe stop at 50 during `./compact 51` was inconclusive. No control_outcome returned.
## THREE-115 · An extra cost for groups of simultaneous questions

Make M−1 binary threshold comparisons together and use their yes count. Repeat this t times with feedback between groups, allowing a single arbitrary wrong bit in the entire dialogue. For fixed M≥3 let N_t be the greatest ordered population. In THREE-115–118 only, set

    T=M^t,   p_t=T/N_t,   d=2−2/M.

Then, with natural logarithms,

    p_t = d t + (d−1)/(2 log M) · (log t)² + o((log t)²).       (10M)

For M=2 the squared-log term vanishes. The binary result gives a constant correction instead. For M=3 this gives a price of 4t/3 plus (log t)²/(6 log 3) to the stated precision.

A group is exactly an ordered split into M consecutive bins with at most one move to an adjacent bin. Indeed the truthful bit vector is a sorted threshold pattern. If a single flip gives an adjacent sorted pattern, even a full-vector decoder has to accept it. Conversely taking the count suffices against every single flip. Repeated and endpoint cuts allow empty bins. Reading ranks in the order that makes the counts increase fixes the orientation.

### The size of the endpoint effect

Use F_t(a,c) for the fresh capacity between a and c spent items, with a+c≤T, as in THREE-97 but now in the M-bin model. Then p_t~dt by THREE-28. Converting a single fresh into a spent item at the same edge proves the unit Lipschitz bound. There is also a constant C depending on M such that an admissible change of combined size u≥1 at the ends changes F_t by at most

    C u / log(2+u).                                          (11M)

Indeed remove m consecutive fresh items at one edge of a winning state. Each had at least t+1 transcripts since every count has a neighbor. As in THREE-40, drop nontruthful branches of removed items only while they are in a mixed truthful cell. At each remaining height j, at most one such cell straddles the boundary between removed and kept fresh positions. For the heights j≤floor(log_M m) at most 2 M^j error options are lost per height, since at most M^j items fit there. A direct lower count avoids subtracting two from a one-neighbor estimate at earlier heights. At every height, each of the m removed items has one truthful trajectory, and **outside** the mixed cell its at least one adjacent option counts toward replacement, as well as its final truthful leaf. At the first cell without retained fresh items, the remaining spent items and all counted replacement items fit by disjoint transcripts. This gives at least m log_M m−O_M(m) spent items. The same deletion argument as THREE-97 proves (11M). Existing spent positions may be freely interleaved on a spent end.

**Coarse uniform estimate.** Put Q_t(a,c)=a+c+p_t F_t(a,c)−T and E_t=max|Q_t|. Then

    p_t−p_(t−1)=O(1),    E_t=O(T/t).                        (12M)

Write h=t−1, H=T/M. The upper bound N_t≤M N_h is immediate. For a lower bound assign N_h−O(H/h²) fresh to each bin, reserving N_h spent positions on either side for errors from its neighbors. This works by (11M) since N_h=O(H/h). This proves the first assertion and p_t≥p_h.

At a general parent, let n_i be truthful fresh and l_i,r_i truthful spent from each end in bin i. Dropping incoming errors gives n_i≤F_h(l_i,r_i). Among bins with n_i>0 at most two contain truthful spent. In bins with n_i=0 simply use l_i+r_i≤H. Hence

    p_h F_t(a,c) ≤ T−a−c+2E_h.

For the other direction partition a row of M slots of length H−2N_h each. Fill a positions from the left and c from the right. If they overlap, T−a−c≤2M N_h and the desired lower estimate already holds. Otherwise in each slot take F_h(l_i+N_h,r_i+N_h) fresh. This provides room for either end's incoming errors. By (11M) each count differs from F_h(l_i,r_i) by O(H/h²). Without reserves, the two partial slots cost at most 2E_h in total and empty-spent slots give N_h exactly. For a slot entirely full of spent positions ask only for the lower bound zero, at cost at most 2N_h in volume. This realizes an ordered split even if the two ends meet in one slot. With the first assertion of (12M) this gives E_t≤2E_h+O(T/t). Since M>2, the second assertion follows by geometric summation.

## THREE-116 · Continuity at the scale of a single neighbor

For each fixed C and all admissible pairs with |a−a'|+|c−c'|≤CT/t,

    Q_t(a,c)−Q_t(a',c')=o(T/t)                               (13M)

uniformly. We give the details since the coarse O(T/t) alone would not determine the coefficient in (10M).

**Frozen incoming counts.** Lay out M slots of length H. Let l_i,r_i be the overlaps with the first a and last c positions, and f_i=H−l_i−r_i. For any maximizing split the actual truthful fresh counts satisfy

    n_i=f_i/p_h+O(T/t²).

Indeed each child has p_h n_i+actual truthful spent ≤H+O(T/t) by (12M). Their sum is T+O(T/t) by the parent estimate. Thus every one is H+O(T/t). In the parent order, measured with fresh weight p_h and spent weight one, all cumulative boundaries are within O(T/t) of the nominal ones. This proves the estimate by intersection lengths.

Incoming spent counts on the two sides of slot i are exactly n_(i−1),n_(i+1) with missing neighbors zero. Freeze these at the respective floors of f_(i±1)/p_h. Call the resulting pair u_i,v_i. Give slot i remaining length H−u_i−v_i and lay out the first a and last c on these shortened slots. If a+c exceeds the total remaining length, the original free length is O(T/t²): the total frozen arrivals are at most 2(T−a−c)/p_h, so in fact overflow is impossible for large t. Denote the new overlaps by l'_i,r'_i and put

    A_i=l'_i+u_i,    C_i=r'_i+v_i.

Then

    F_t(a,c)=Σ_i F_h(A_i,C_i)+O(T/t³).                       (14M)

To justify the error bound, first fix arbitrary nonnegative integer reserved arrivals of size O(T/t) on each side, independently of the fresh counts. The largest feasible sum for this relaxed problem is given by the shortened-slot prescription. Any slot with fresh items in a feasible allocation must have at least the greedy overlap on each side, since all earlier or later slots can hold at most their shortened lengths. All-spent slots need no fresh. Conversely the greedy overlaps with each corresponding F_h form an ordered allocation. Changing each reserve by O(T/t²) moves all overlaps by O(T/t²). This changes the sum by O(T/t³) by (11M), comparing via coordinatewise minima. This argument concerns feasible length totals.

The actual optimizing arrivals satisfy that perturbation bound, giving the upper estimate. For a lower estimate increase each frozen reserve by ceil(K T/t²) for a sufficiently large fixed K. If this creates overflow, T−a−c=O(T/t²), by the total-arrivals inequality above. Then every F_h in the frozen sum is O(T/t³) by (11M) comparing to completely spent ends. Otherwise each greedy count differs from f_i/p_h by O(T/t²) by (12M) and the O(T/t) total reserved lengths. The constant here may be chosen independently of K for t sufficiently large compared to K, since the extra reserve is then at most T/t per end. Thus the increased reserves cover all actual arrivals of this constructed split. This proves (14M).

**Perturb the input.** Multiplying (14M) by p_h gives

    Q_t(a,c)=Σ_i Q_h(A_i,C_i) + (p_t−p_h)F_t(a,c)
             − Σ_i(u_i+v_i) + O(T/t²).

The last three terms together change by O_C(T/t²) under the perturbation in (13M), by (11M),(12M) and the overlap formula. Each reserve changes by O_C(T/t²). In comparing the sums first use the same reserves on both sides. If the second total overflows under the first reserves, reduce the reserves coordinatewise to the smaller ones for both. The movement of the overlaps remains O_C(T/t²), so (11M) shows that this costs O_C(T/t²) in Q. At fixed reserves only the two endpoints of the occupied spent portions move. Each moving endpoint crosses at most one slot boundary for large t. Split at any such boundary, keeping admissibility by first reducing ends and then enlarging them.

For clarity, only two **nontrivial partial slots** per state need comparison, but a crossing can involve two slots per endpoint. At a crossing one slot goes from a partial spent occupation to a full one and another goes from an empty spent end to a small occupation. The change cannot simply be bounded by four times the previous uniform modulus when M=3. We handle the crossing explicitly next.

Use the modulus for **one end only**. In the fixed-reserve comparison only that end moves. At most two slots change, each at a single end by ≤CT/t. If ω(C) denotes the limsup of the corresponding one-end modulus divided by T/t, then

    ω(C) ≤ (2/M) ω(2MC).

By (12M) these limsups are bounded by a common constant independent of C. Iteration proves ω(C)=0. Compare both ends via their common sublist. This proves (13M).

## THREE-117 · What an extreme prefix costs

For fixed C, uniformly over a+c≤CT/t,

    p_t (N_t−F_t(a,c))
      = (a+c) (1 + (d−1) log_M(t)/(dt)) + o(T log t/t²).      (15M)

To see the mechanism, first consider states with each child receiving a large fresh block. Every child is then almost saturated. More precisely, if a parent has s fewer fresh than its maximum, and each child has at least 4(s+K) fresh for a sufficiently large constant K, the slack in any child capacity at its actual ends is at most 4(s+K). Otherwise add q=4(s+K) fresh there. Its two neighbors can each pay for q more spent on their adjacent side by removing at most q/4 fresh by the replacement construction of THREE-115. All other incoming counts only decrease. The net gain exceeds s. This works for any parent with all bins positive, since the outside spent items remain in the extreme bins.

At the all-fresh root, every bin is positive and n_i=N_t/M+O(T/t²) by (12M) and the overlap argument. Its slack is O(1). Compare each child capacity to the empty ends by (13M). This yields

    (p_t−p_h)N_t = Σ_i (n_(i−1)+n_(i+1)) + o(T/t),
    p_t−p_h = d+o(1).                                      (16M)

Missing terms are zero. The sum counts each edge bin once and the others twice.

**Keep a prefix of length m=floor(log_M t)−B**, with B a sufficiently large fixed integer depending on C,M. Let h=t−m and H=M^h in the rest of this section. Thus H is a fixed-factor multiple of T/t and can be made large compared with a+c+N_t. At each of these first m levels all bins receive fresh items in any maximizing parent tree with the stated ends. In detail, every node's spent count is at most a+c+N_t, since any original candidate appears at most once in a given answer history. Choose H≥10(a+c+N_t). At a node with j>h steps, if its fresh count is within polynomial slack of its local maximum, (12M) makes the total weight in the j−1 child prices, including truthful spent items, M^j+O(M^j/j) plus a polynomial error. Each child has at most M^(j−1)+O(M^(j−1)/j) such weight. Hence every child has weight M^(j−1)+O(M^j/j) plus polynomial error, of which at most H/10 can be spent. Its fresh population exceeds any fixed polynomial for large t. Starting at zero slack, the preceding 4(s+K) bound iterated m times is polynomial, proving the assertion inductively.

Index the M^m prefix cells in order. Let x_i count their truthful fresh positions. The inherited spent items all go into the first and last cells. Every fresh item can use its one error at one of the m levels, going into an adjacent count. All later truthful answers then point to the extreme side toward that item, because all later cuts are inside the reported fresh interval. Thus each column i sends x_i to designated cells in two nonnegative matrices B_L,B_R, for arrivals as spent on the left and right respectively. The matrices depend only on the digit positions. Each combined column sum is at most 2m. At both extreme columns it is exactly m. Arrivals are uniquely determined by the truth and the position and direction of the error. Thus

    x_i = F_h(a·1_(i first)+(B_L x)_i, c·1_(i last)+(B_R x)_i)
          + polynomially bounded error.

**Compare with empty ends.** Let Δ_i be the empty-end solution minus x_i, using any two maximizing trees. Write e_i for the changes a,c at the extreme cells, zero elsewhere. Put B*=B_L+B_R. By (11M), taking an extra exponentially small relative cutoff for the log denominator,

    |Δ_i| ≤ C' (e_i+(B*|Δ|)_i)/t + O(√H).

Indeed for arguments at least √H the log is of order t and for smaller arguments the unit Lipschitz estimate suffices. Here C' is a fixed constant. Summing and absorbing O(m/t) shows Σ|Δ_i|=O(H/t). Outside the extremes the sum is O(mH/t²). At the two extremes (12M) therefore gives

    Δ_first + Δ_last = (a+c)/p_h + O(H/t²),

since incoming changes are O(H/t) and each centered error is O(H/h). A column has at most one incidence at any given row: for a fixed truth and full prefix the error pattern is unique.

At any other cell reached by an extreme column, (13M) gives

    p_h Δ_i = −(B* Δ)_i + o(H/t).

There are at most 2m such cells. Across all remaining nonextreme cells the total absolute changes are O(m²H/t³)+O(M^m√H) by the same Lipschitz sum, since they receive changes only from nonextreme columns. Those columns contribute O(m²H/t²) to the total incoming changes over all cells. Each extreme column sends to m positions, at most two of which are extreme. Consequently

    Σ Δ_i = (a+c)/p_h · (1−m/p_h) + o(mH/t²).

Since ΣΔ_i=N_t−F_t(a,c), (16M) gives p_t−p_h=dm+o(m) and proves (15M). The effect comes from the one-neighbor trajectories of extreme cells, where a typical cell has d neighbors per step.

## THREE-118 · The squared logarithm

Apply (15M) to each child of the all-fresh root, with h=t−1 again. Each child has at most two adjacent incoming counts, each of order M^h/h. Its slack is O(1). The sum of the incoming counts is d N_t+O(T/t²) by the bin-size estimate in (16M). Therefore

    p_t−p_(t−1) = d + (d−1) log_M(t)/t + o((log t)/t).

Summing and comparing Σ(log j)/j with the integral gives (10M). In particular the next-order cost is unbounded whenever M≥3, although every batch has fixed width and there is just one bad bit in the entire history. The order after the squared logarithm is open.
## THREE-119 · A boundary curve hidden in the capacity

In the setting of THREE-115 fix M≥3. Write e=d−1=1−2/M and v=(2−d)e for the variance of the neighbor count of a uniform digit. On [0,1] let B start at zero and have slope e on the first and last M-ths and e−1 between. Extend periodically. Define

    D(x)=Σ_(j≥0) M^(−j) B(M^j x),     Φ(x)=−D(x)/d.

These continuous functions are odd and one-periodic. D has modulus of continuity O(u log(2/u)) for 0<u≤1, by using the Lipschitz bound until M^j u reaches one and summing the geometric tail thereafter. Let δ=(1−log_M 2)/4>0. Uniformly at all admissible integer ends,

    t Q_t(a,c)/T = Φ(a/T)+Φ(c/T)+O(t^(−δ)).           (17M)

**Quantitative continuity.** In the proof of (13M) write W_t(u) for the maximum single-end change over shifts ≤u. For u≤H/2 the same proof gives

    W_t(u) ≤ 2 W_(t−1)(u) + O(T/t²+u/t).

Indeed arrival changes are O(1+u/t) for u≥√T by (11M) and the frozen formula, with smaller shifts covered by the T/t² allowance. Comparing capacities for the perturbed reserves via (11M) costs the same order in Q. At most two slots move when reserves are fixed. Iterate for floor((log_M t)/2) levels for u=O(T/t). This stays in the range and leaves O((2/M)^floor((log_M t)/2) T/t) by (12M). The additive terms sum to O(T/t²+2^floor((log_M t)/2) u/t). Hence W_t(C T/t)=O_C(T/t^(1+δ)).

**Boundary equation.** In the formula after (14M) we may now replace each (A_i,C_i) inside Q_h by the nominal (l_i,r_i) at a cost O(T/t^(1+δ)). The term (p_t−p_h)n−Σ(u_i+v_i) equals

    Σ_i(d−d_i) f_i/p_h + O(T log t/t²)
      = −(T/p_h) [ B(a/T)+B(c/T) ] + O(T log t/t²),

where d_i is the number of neighbors of digit i and f_i the nominal free length. This uses THREE-118, (12M) and the frozen floor bounds. The slopes d−d_i have zero mean. Normalize by T/t, using p_h=dt+O(log² t). The boundary equation for Φ is Φ(x)=−B(x)/d+Φ(Mx)/M. The sum of the proposed child profiles divided by M contributes exactly the two rescaled terms, since all full-length arguments are integers and the two arguments on an entirely spent slot cancel by oddness. At most two slots have nonzero approximation error, since the exact centered value also vanishes on full-spent and all-fresh slots. Therefore the supremum error in (17M) is bounded by (2/M) times the preceding error plus O(t^(−δ)), using (12M) to replace the factor t/(t−1) by one. This proves (17M).

## THREE-120 · A periodic term in the price itself

For 0≤θ≤1 put

    Ψ(θ)=M^θ D(M^(−θ))−e θ.

The endpoints agree since D(1/M)=e/M. Extend periodically and write μ₀ for its integral on [0,1]. Define

    μ=e log_M d−v/d+μ₀,    P(θ)=(log M) ∫_0^θ (Ψ(s)−μ₀) ds.

For a constant C_M and some δ'>0 the full price then satisfies

    p_t=d t + e (log t)²/(2 log M) + μ log t
              + C_M + P(log_M(d t)) + O(t^(−δ')).         (18M)

Here and below log denotes natural log unless subscripted. Thus the bounded remainder after subtracting the two logarithmic trends does **not** approach a single number. The periodic term is nonconstant. As x tends to zero from the right, D(x)=e x log_M(1/x)+O(x) by adding the first linear terms and bounding the tail. Oddness gives D(1−x)=−D(x). Hence Ψ has a term proportional to θ log(1/θ) near zero with nonzero coefficient. Also the values of log_M(d t) modulo one visit every open interval infinitely often, by rounding M^(j+θ)/d to integers.

**Refine the prefix estimate.** Use THREE-117 with m=floor(log_M(dt))−B₀ for a sufficiently large fixed integer B₀, h=t−m, H=M^h, a+c=O(T/t). For the first and last cells, the incoming error amounts from fresh items are O(H/t). Indeed only an error at the last prefix digit can lead to an all-zero or all-maximum transcript. An earlier error into digit zero from a larger digit forces the next truthful digit to be the maximum, since subsequent cuts are inside the truthful child. The incoming amount from that last digit is bounded by N_h. In particular the same statement holds at empty initial ends.

Multiply the prefix cell equations by p_h and sum the differences, retaining the centered terms. For the two extreme cells use (17M) and the continuity of Φ, obtaining the total centered contribution

    −(H/h) [Φ(a/H)+Φ(c/H)] + O(H/t^(1+δ)).

For the at most 2m direct receivers of either extreme use the quantitative continuity above. Variation of Q_h there costs O(mH/t^(1+δ)). Other cells cost O(m²H/t²) plus exponentially smaller errors in the same units by (11M) and the bound on the sum outside the extremes in THREE-117. The combined extreme columns have exactly m incidences each, and Σ_extreme Δ_i=(a+c)/p_h+O(H/t²). These statements together give

    p_h ΣΔ_i = (a+c)(1−m/p_h) − (H/h)[Φ(a/H)+Φ(c/H)]
               + O(H/t^(1+δ/2)).

By THREE-118, p_t−p_h=dm+O(m log t/t). Thus

    p_t (N_t−F_t(a,c)) = (a+c)(1+e m/(dt))
                      + H [D(a/H)+D(c/H)]/(dt) + O(H/t^(1+δ/2)).     (19M)

**Apply at the first split.** Now use h=t−1 for the child height and m=floor(log_M(dh))−B₀, H=M^(h−m). Each child's spent ends are its neighbors' fresh counts. Write n_i for the fresh counts, d_i for the neighbor numbers. From (15M) and bounded slack,

    n_i=N_h(1−d_i/p_h+O(log h/h²)).
    Σ d_i n_i / N_t = d−v/(d h)+O(log² h/h²).

Also n_i/H=w+O(log² h/h) with w=M^m/(d h) bounded away from zero for fixed B₀. Using (19M) at each child and summing gives

    p_(h+1)−p_h = d + [ e m − v/d + D(w)/w ]/h + O(h^(−1−δ')),

where δ'=δ/3 suffices. For 0<x≤1 the identity D(x/M)/(x/M)=e+D(x)/x follows from the first linear piece. Hence the expression inside brackets is precisely

    e log_M(d h) − v/d + Ψ(log_M(d h)).

Finally sum over h. Replacing the sum of the bracket divided by h by the integral changes a constant and an O(log t/t) tail. Indeed on each unit interval the integrand varies by O(log h/h²) by the modulus of D. The integral gives (18M), and the other error is summable with the stated tail. This proves the asserted expansion.

## THREE-121 · A live calculation of the new logarithm coefficient

Integration after x=M^(−θ) gives

    μ₀=(1/log M) ∫_(1/M)^∞ B(y)/y² dy − e/2.

The intervals [M^(j−1),M^j] arise term by term from D and the integral converges absolutely. Integrating by parts and using the slopes gives

    μ = −e/2 − v/d + [ e + e log(d M) − log(M−1)
          + Σ_(n≥1) (e log((n+1)/n)−log((Mn+M−1)/(Mn+1))) ] / log M.

For M=3 the first two constants sum to −1/3. With N=28 the logarithms through N combine into (log 116)/3 − log(19053942974/3134773957). The SLC at 256 bits evaluated this expression and log 3 as THREE_PHASE_MEAN and THREE_PHASE_DEN, both completed by GEN5_LOG_EVALUATE. No control_outcome returned. Their exact rational endpoints are in phase_mean.return.json and phase_den.return.json.

**Rational tail.** At x=1/(2n+1), the summand is 2 Σ_(j≥1) (e−e^(2j+1)) x^(2j+1)/(2j+1). Replace it by the telescoping difference F(n)−F(n+1), F(n)=Σ_(i=1)^K a_i/(2n)^(2i). To match through j=K, solve

    Σ_(i=1)^j binom(2j,2i−1) a_i = (e−e^(2j+1))/(2j+1).

The diagonal is 2j. For j≥K+1 each absolute coefficient is bounded by 2(e+Σ_i |a_i| binom(2j,2i−1)). Successive bounds increase by at most (2K+4)² by the binomial ratio. Multiply the first omitted bound by 1/(1−((2K+4)/(2N+3))²) and by the integral of (2n+1)^(−2K−3) from N to infinity to enclose the total remainder. Add F(N+1). These are the operations in phase_cert.py.

**Results.** `python3 -B phase_cert.py` uses the retained returns and SAMcalc ScaledTernaryBall for display. The coefficient of (log t)² is between 0.15170653777113956560237336095601783343543934 and 0.15170653777113956560237336095601783343543935. The coefficient of log t is between **−0.23032967763640291164612820164352997441656981** and **−0.23032967763640291164612820164352997441656980**. phase_cert.log gives the narrowing widths. THREE-121c corrects a sign error in the earlier calculation. phase_mantissa.log was a preliminary display of the earlier calculation that also omitted the final exponent −1. The underlying intervals used in the combinations are rational.

To generate the input expressions use `python3 -B phase_tasks.py` in a scratch copy. Live submissions require fresh keys. The normal `./native show` display has trailing commentary, and the full display of these tasks ended at 12000 characters. Both caused JSON decoding errors when used directly. The .show and .fullshow files preserve these views. Use the actual full return file indicated by the native utility.

## THREE-122 · When a rough guess saves 554 million calls

The allowance sequence here is written as runs, so 0^a 1^l 2^n 1^r 0^d permits two wrong answers at the center. Let S(t,a,l,d,r) be the maximum n or −1 for an infeasible surrounding list. THREE-113 gives the coupled equations at h=t−1,

    x=S(h,a,l,r,y),    y=S(h,d,r,l,x).

Move q positions of the left side to the right of a cut. The right child has capacity S(h,|l−q|,min(l,q),d,r). If q≤l, the left child has list 0^a 1^(l−q) 0^q 1^n 0^r. For q>l its list is 0^(a+l−q) 1^n 0^r. To find the crossing, test the left child with n equal to the right cap at each trial. At the last failing q binary search n below its right cap. Compare to the right cap at the first success. A cap of −1 limits the minimum to −1. Reflect for the opposite exterior.

**Separated runs without a new table.** For 0^a 1^l 0^g 1^n 0^d try a cut in the gap. At gap offset k the two tests use the one-error solver on triples (a,l,n+k) and (d,n,l+g−k). By monotonicity use the largest k that passes the left test. If the left test already fails at k=0, search strictly earlier for the last cut where the left child fits. Those left children have at most one fresh run. Only the right child needs the two-run procedure, once at height one less. Reflect if the right test fails at k=g and the left passed at k=0. If both extremes fail their respective tests no cut can succeed. Empty runs and zero gaps reduce directly to one run. Thus the extra recurrence follows a single descending chain, using THREE-101 for the side calculations.

**Starting point.** double.cpp starts at y=0. predict.cpp estimates child prices by w=h+1+2.3385519 and p=1+h+h(h−1)/2+2.3385519(h+1)+6.6. The last number is a rough guess. With H=2^h, put A=H−a−l w−r and B=H−d−r w−l. Solving p x+w y=A, w x+p y=B gives y=(B p−A w)/(p²−w²). Start at its nearest nonnegative integer. If f(y)<0 and y>g(0) in THREE-113, restart at max(0,g(0)). Otherwise every negative exit satisfies the hypotheses of THREE-113. For nonnegative values the increasing composition iterates monotonically after its first step. Only the initial trial uses these approximate prices.

**Finite evidence.** Compile each of double.cpp and predict.cpp with `g++ -O3 -std=c++17 double.cpp -o double` and the analogous command for predict. Run `./double 30`, `./predict 28`. Both tests use the same default cache sizes. Each row gives t, maximum, unused sphere volume, calls to S, S hits, gap calls, exterior calls, counted inner F calls, F misses and elapsed seconds at that height. At t=22 both give **13336**. The change reduced S calls from 558200281 to 3972641 and counted inner calls from 2727930806 to 16943689. Elapsed times 62.36 and 0.35 seconds are individual runs under concurrent load. The cost moves into arithmetic per miss and having an estimate of two prices. The counted inner-call limit of five billion interrupted the next height at 23 and 25 respectively. The improved solver gave **45814** at 24. Logs double.log and predict.log retain all rows. Both Python tests double_test.py and predict_test.py compared the gap test and S against core.room and insert.F on 10540 inputs each, all equal. No control_outcome returned.

**Finite price.** `python3 -B pricecheck.py` reads the logs and uses SAMcalc recurrence_stream for the binomial coefficients and ScaledTernaryBall for display. It checks all overlapping uniform capacities and gives

    2^t/N(t,2) − V_t(2) − (t+1)[2^t/N(t,1)−(t+1)].

At t=24 this is 47324558964/7028760973 or about 6.732987385. By THREE-108 this sequence tends to c₂. The interval in pricecheck.log encloses the finite value only.

## THREE-123 · Two simultaneous questions, one wrong bit

Ask two ordered thresholds in each batch. Keep the count, with at most one flipped bit overall. The exact maximum for 22 batches is **957523546**. The tree need never be built. At every split it suffices to solve monotone scalar equations with one local tie correction.

Let F_t(a,c) admit fresh items between two spent ends, using −1 for impossible ends, and put N_t=F_t(0,0). At height zero there is one available leaf. At height one at most one fresh item fits since any two radius-one neighborhoods among counts 0,1,2 intersect. At height h≥1 increasing either end by u costs at most ceil(u/2) fresh whenever the ends still fit. Indeed one removed boundary fresh item pays for its truthful leaf and at least one adjacent error at the last batch, since a height-one truthful cell holds no other fresh item. Use THREE-115's replacement argument repeatedly. For h=t−1 write H=3^h and m=N_h. Each child has at most m fresh items, and m≤H/(h+1).

Try a span of one, two or three bins containing the fresh items. For i inactive bins preceding it and x fresh in the first active bin the minimum left end there is

    A_i(x) = max(0,a−iH+x) for i>0,     A_0(x)=a.

Indeed the preceding bin must reserve x spent slots, and the other inactive slots may absorb the original spent items. Define C_j analogously on the right. Edge bins designated active may take zero fresh if the counts fit. All configurations constructed this way are realizable by contiguous cuts, including empty bins.

* **One bin**, i+j=2. Maximize x≤F_h(A_i(x),C_j(x)) by binary crossing in [0,m]. Skip if the ends already fail at zero. This covers height t=1.
* **Two bins**, i+j=1. Use X(y)=max{x≤min(m,H−C_j(0)) with x≤F_h(A_i(x),y)} and its reflection Y(x). Skip ends greater than H at zero. These functions on the corresponding clipped domains are nonincreasing and one-Lipschitz by boundary replacement as x decreases, which also reduces overflow. The clip makes zero feasible in both maximizations. Iterate y←Y(X(y)) to a fixed point from any point. At that point the total is optimal since any gain on either side costs at least as many items on the other. Neither this case nor the first can improve a result already reaching its span times m.
* **Three bins**, h≥1, a,c≤H. Write b=min(m,H−a,H−c), X(y)=F_h(a,y), Z(y)=F_h(c,y). For middle y in [0,b], 2m≤H ensures that G(y)=min(b,F_h(X(y),Z(y))) is defined and nonnegative. Iterate y←G(y) from any point to a fixed point s. The composition is nondecreasing. At s all three maxima fit jointly. For y>s the middle must gain at least y−s using reductions of X(s),Z(s). Unit sensitivity prevents improving the total. For y<s put u=s−y. Each outer gain is at most ceil(u/2). Only odd u can improve, then by exactly one and only with both gains maximal. For such a gain both outer maxima must already increase by one at s−1 since each can gain at most (u−1)/2 from there. Test s−1 with both increased. If feasible it attains the upper bound. If both increase but the middle fails, iterate again from G(s−1)<s−1, retaining the previous total. The iterates descend to a smaller fixed point, whose upper-side argument covers every intervening y. Repeat until the tie is decided. This terminates because s strictly decreases.

**Tests and a proof repair.** The first implementation triple.cpp checked only the immediately lower trial, leaving the smaller odd distances unresolved if that trial failed. stable3.cpp includes the descending step. The uniform results agree through 22 (pricecheck.log), though internal call counts differ from 16. Compile each with e.g. `g++ -O3 -std=c++17 stable3.cpp -o stable3`, run `./stable3 23` or `./triple 30`. Logs stable3.log and triple.log give height, capacity, 3^t, calls, misses, iterations, successful tie increments and elapsed seconds. The corrected solver used 719615512 calls at height 22 in 30.87 seconds. Both stopped at 1200000001 calls in height 23. Each corresponding _test.py enumerates every pair of cuts recursively on all 474 admissible end pairs through t=3 and compares with finite.py for positive heights through two. Both passed. No control_outcome returned.

## THREE-124 · Measuring the wave directly

For M=3 use x=3^(−θ). Define I(y)=∫_y^∞ B(z)/z² dz. Then

    (log M)∫_0^θ Ψ(s) ds =
       Σ_(j≥0)[I(M^j x)−I(M^j)] − e log²(1/x)/(2 log M).

This follows by substitution in THREE-120. The discarded sum from j=J onward is bounded by (1/x−1)M^(1−J)/(M−1) since |B|≤1. For I(y) use B(y)/y plus integrals of the slope divided by z through ceil(y), then whole intervals from THREE-121. Subtract μ₀ log(1/x) for P. Script phase_eval.py uses J=48, K=20, SAMcalc logs at scale 128 and the retained log 3 bounds. Its direct mean calculation exposed a sign transcription in the earlier THREE-121 (THREE-121c). The preliminary +0.10300365… in phase_prior.log used +e/2 in place of −e/2. The corrected formula and script agree with the direct integral.

Run `python3 -B phase_eval.py`. In phase_eval.log divide endpoints by 10^17. The last integer is an upper bound for interval width in units of 10^(−22). Both endpoint phases enclose zero. At x=4/9 the periodic correction is about −0.03151811421, at x=7/9 about +0.01485811388. Thus its range exceeds 0.046. Constant rows subtract the linear, squared log, log and periodic terms from the observed price in triple.log (matching stable3.log). At 22 batches the residual is approximately 2.6933387402. This approaches C₃ by (18M). The interval is for the finite residual. No control_outcome returned.

## THREE-125 · Every optimal sensor layout is a tiling

An integer between 0 and 41 is hidden. Ask three yes/no questions together, then seven more one at a time. Any one answer may be wrong. The only allowed questions are threshold comparisons. There are exactly three optimal sets of starting thresholds, written as first integers of the upper intervals.

    11  21  31
    11  22  30
    12  20  31

Run `python3 -B tiles7.py 3 2 23 0`. Layout number 2 (starting at zero) is the last row. The hidden 23 passes two thresholds, but flipping bit zero reports only one pass. The seven follow-ups still return 23. See tiles7demo.log.

**General law.** With q≥1 simultaneous comparisons and seven binary follow-ups the exact maximum is **10q+12**. Every optimal initial threshold set starts from 10k+1 for k=1,…,q and shifts any collection of disjoint adjacent pairs by (+1,−1). The number of layouts is Fibonacci(q+1), with Fibonacci(0)=0 and Fibonacci(1)=1. This counts partitions by rank, ignoring permutations of the questions and choices of the later policy. A design number can be read from the thresholds themselves. It costs no capacity in the noisy dialogue.

**Proof.** Let x₁,…,x_M, M=q+1, be the consecutive populations. Pad by x₀=x_(M+1)=0. After a count i (numbering bins from one) the fresh x_i sit between x_(i−1) and x_(i+1) spent items. These conditions are necessary even if one keeps all the individual bits by THREE-115. Write F(a,c) for fresh capacity at the seven-step tail. The exact 13 by 13 table is

    F(a,c) = 10 + [a≤8] + [c≤8],    0≤a,c≤12.

This finite lemma follows by the integer recurrence THREE-36. For a direct check, start at height zero with length at most one, try every threshold, keep the original allowance on the reported side and lower the other by one, dropping negatives. Both children must pass at height one less. THREE-36 accelerates the same recurrence. tiles7.log gives every entry from core.room. No bin exceeds F(0,0)=12.

Mark each bin of size ≤8. Every marked bin loses at least two from 10. An unmarked one can gain at most one per marked neighbor, counting the padded zeros. At most two gains per actual mark and two further endpoint gains give total ≤10M+2. Equality requires all marks internal, isolated and exactly size 8. Every unmarked bin must take its full allowance. Conversely these prescriptions always work by the table. An interior mark thus takes one item out to each neighbor, exactly the adjacent threshold shift stated above. Tiling a row of q questions by singles and pairs gives the recurrence.

**Implementation.** `python3 -B tiles7.py` uses SAMcalc recurrence_stream to count the layouts. The two integer counts used in unranking advance backwards by subtraction. rank performs the inverse. If each threshold has its own list of allowed offsets, place a two-state matrix at each site with rows [0 allowed, +1 allowed] and [−1 allowed, 0], where “allowed” is a zero-one indicator. The states are free and awaiting the second half of a pair. SAMcalc balanced_product with an integer matrix callback returns the allowed count at entry (0,0). A repeated six-site mask gives 7,49,2401 at widths 6,12,24. The first two were also enumerated.

At width 100 there are 573147844013817084101 optimal layouts. At 4096 the count has 2844 bits. Tests round-tripped a middle rank at each of 3,7,100,4096. At widths one through nine every layout, every hidden integer and every placement of the single wrong bit or no error recovered correctly, **196144 dialogues**. The receiver stops at a singleton, so errors scheduled after termination do nothing. No control_outcome returned. This demo needs Python, samcalc_v3_1.py, tiles7.py, core.py, finite.py and batches.py only.

## THREE-126 · A narrow path through arbitrary batches

Hereafter the suffix consists of any finite sequence of positive batch widths **ending in two single binary questions**, with one arbitrary bit error total. A width is the number of comparisons, one less than the number of bins. Write H for the number of possible count transcripts, F(a,c) for capacity between two spent ends and m=F(0,0). Then 2m≤H by disjoint transcripts. In fact removing one boundary fresh item pays for three spent at that end. At the start of the final two questions no truthful cell contains two fresh items, since each needs three transcripts out of four. Use the same replacement as THREE-99. Thus increasing one spent end by d costs at most C(d)=ceil(max(d,0)/3) whenever the ends still fit.

**One more group.** Prepend M−1 comparisons, M≥2. Allow a,c original spent items, a+c≤MH. Index bins i=0,…,M−1. Let x_i in [0,m] count fresh items, padding by zeros. For x>0 define

    l_i(x)=max(0,a−iH+x) if i>0, otherwise a,
    r_i(x)=max(0,c−(M−1−i)H+x) if i<M−1, otherwise c.

The exact test at every positive bin is

    x_i ≤ F(l_i(x_i)+x_(i−1), r_i(x_i)+x_(i+1)).                (20)

Overfull ends give −1. **Zero bins skip this test.** Indeed the first positive bin needs the overflow from earlier slots, the adjacent one of which must reserve x_i positions. Spend as much as possible there and in the other earlier bins. The last positive bin uses the reflected rule. If they coincide both rules apply there. For subsequent positive bins the left overflow is zero, since even the slot of the previous positive bin could not spend more than H and at least x_i spaces in the preceding slots are reserved for arrivals from i. Equivalently, in constructing a plan we only need the left overflow formula on the first positive bin, and the nonnegative extra terms at later bins can only strengthen the test. Interior zero bins fit since two neighbors total at most 2m. With no fresh items use ordinary sorted packing. This proves necessity and sufficiency.

For neighbors p,q let B_i(p,q) be the greatest x passing (20), with zero always available. A crossing search suffices. Increasing a neighbor by d lowers B by at most C(d) by replacement, since reducing x never increases its own overflow. In a maximum allocation

    B_i(x_(i−1),x_(i+1))−2 ≤ x_i ≤ B_i(x_(i−1),x_(i+1)).

Otherwise add three and subtract one at each positive neighbor, preserving the tests with a net increase. The same slack bound holds on maximizing cycles by first repeating the period to length at least five.

**Compression.** Start with ranges [0,m]. Replace each low by max(0,B_i(high neighbors)−2), each high by B_i(low neighbors), keeping exterior zeros fixed. No optimum is lost. The largest width D falls to at most 2C(D)+2, strictly smaller above 10. Thus O(log(2+m)) rounds suffice. Use adjacent pairs of the resulting values as states and check triples with (20) and the slack condition, storing the best total for each pair. At most 121 states per layer suffice. The full sequence is recovered by recording predecessors. The work has moved to evaluations of F, independent of the number of candidates per bin in the final table. For each layer each B evaluation needs at most O(log(2+m)) calls to F.

**Implementation and tests.** Build `g++ -O3 -std=c++17 -fPIC -shared coupled.cpp -o coupled.so`. Python suffix.py calls the compact.cpp one-error solver at binary tails and applies (20) to earlier groups. For example `python3 -B suffix.py 20 30` covers 551 suffixes with one group of 2 through 30 bins and 2 through 20 binary steps. `python3 -B directbins.py` uses a separate recursion assigning the original ordered list to bins, keeping the previous bin pending until its right arrivals are known. It tested all 1272 end pairs across suffixes with bin counts (3,2,2), (4,2,2), (2,3,2,2), (3,3,2,2), and the examples below. At each tested maximum it requires feasibility and rejection of one more. No control_outcome returned.

## THREE-127 · Six numbers classify the best repeating layouts

Keep the suffix of THREE-126 and vary the number of bins in the initial group. Set u=max{x:x≤F(x,x)}. Define f(i,j)=F(u+i,u+j)−u, clipping each input to [0,m]. Thus f(0,0)≥0 and f(1,1)≤0. These six values suffice:

    a=f(−1,−1), b=f(−1,0), c=f(−1,1), d=f(0,0), e=f(0,1), g=f(1,1).

The following table is read from the top, using the first matching line. The letters here refer only to the six local values. Add u to every symbol of the displayed word and repeat. The limiting capacity per first bin is u plus the gain. All rows actually occur. Example suffixes list bin counts, with two final 2s understood.

| Condition | Offsets | Gain | Example | u |
|---|---|---:|---|---:|
| d≥2 | 2,0 | 1 | 6,4 | 8 |
| b≥2 | 2,−1,2,0 | 3/4 | 13,10 | 48 |
| e≥1 | 0,1,1 | 2/3 | 6,2 | 4 |
| d≥1 and g≥0 | 1,0 | 1/2 | 4,2 | 3 |
| d≥1 | 0,1,0 | 1/3 | 11,4 | 17 |
| a≥2 | 2,−1 | 1/2 | 12,4 | 18 |
| c≥1 | −1,1,1 | 1/3 | 2,3 | 2 |
| b≥1 and g≥0 | 1,−1,1,0 | 1/4 | 4,15 | 24 |
| b≥1 | 0,1,−1,1,0 | 1/5 | 12,7 | 33 |
| otherwise | 0 | 0 | 2,2 | 2 |

In particular an optimal repeating design can require period **five** by the denominator of the gain. Here a cyclic word of length L includes a specified first position. It describes repeating the first-batch populations indefinitely, including across its seam. Truncating to any finite interval only helps at the ends.

**Proof by finite inequalities.** For the first group use all x_i in [0,m], no original spent ends. A cycle of the pair graph in THREE-13 is feasible precisely if x_i≤F(x_(i−1),x_(i+1)). A zero center automatically passes. Its largest mean is the asymptotic optimum by splitting a path into cycles and a bounded remainder, and by truncation in the reverse direction. For a maximum-mean cycle put D=max|x_i−u|. The slack inequality and f(0,0)≤2, f(0,0)≥0 give D≤2C(D)+2. Hence D≤10. Clipping outside [0,m] in the shifted graph creates no new optimum. An entry above m cannot pass and an entry below zero could be raised to zero with no change to neighboring tests, improving the mean.

Here is the full finite reduction in cycles.py. Use indices from −10 to 10. For any known lower bound f(x,y)≥z apply

    f(i,j) ≥ z−min(C(i−x)+C(j−y), C(i−y)+C(j−x)).

For an upper bound reverse the differences and add instead. This is symmetry and replacement. Initialize with f(0,0)≥0 and f(1,1)≤0. For the current upper table U take edges (i,j)→(j,k) of weight j if j≤U(i,k). A cycle of mean p/q is certified maximal by an integer potential B with

    B(j,k) ≥ B(i,j)+qj−p

on every such edge. Summation gives the upper bound. A witness passing the lower table is therefore exact. Where the witness needs a comparison still undecided, branch on that comparison and its complement and repeat. cycles.log gives all ten leaves, their comparison histories, means and witnesses. The executable proof slopeprice.py computes B by relaxation, checks every inequality and takes a cycle of tight edges. It finds a candidate mean first by repeating normalized path scores. The certificate itself is independent of this initialization. Numeric vertex ordering in the implementation fixes witness rotation. A first version slopeprior.py kept an obsolete edge when discarding dead ends and raised KeyError on (0,0). The corrected version waits until the entire edge map stops changing.

**Reproduce.** `python3 -B cycles.py` is self-contained with slopeprice.py. For the actual examples use the build in THREE-126 and `python3 -B suffix2.py 9 23`. In suffix2.log the order is binary height h, nearer-binary bin count M, earlier bin count L, then m,u,word and counters. directbins.log uses physical order. These examples also provide checks of the six values on each path at u and its neighbors.

## THREE-128 · How many best repeating designs can there be?

Take the same suffix conditions as THREE-127. Among all **indexed** cyclic patterns of length L≥1 attaining the optimal asymptotic density, the sharp maximum over suffixes is

    Lucas(L) + 2 [L even],       Lucas(1)=1, Lucas(2)=3.

Seven binary follow-ups give exactly Lucas(L). The suffix with bin counts 22,18,2,2 attains the displayed bound simultaneously for every L. In contrast, with any strictly positive gain over u there are at most five optimal cyclic patterns of any specified length. The sharpness of periods in THREE-127 and this large freedom at gain zero describe different regimes.

**Positive gain.** Every maximizing cycle must be tight at every step in the potential proof of THREE-127. Discard tight edges with no path back to their start. The first nine rows of the table there, in order, leave single simple cycles of lengths 2,4,3, then two disjoint 2-cycles, then single cycles of lengths 3,2,3,4,5. This finite enumeration uses the upper table, so these are upper bounds valid throughout each branch. `python3 -B tight.py` lists all surviving triples in tight.log in the order of cycles.log. A simple cycle of length five has five possible first positions. Thus the period-five case has **five** optimal indexed rotations at multiples of five. The largest positive-gain count is five.

**Zero gain, directly.** For offsets i,j write p=max(−i,0), q=max(−j,0). Then

    f(i,j) ≤ (p+q)/2.

Indeed f(0,0)=f(−1,0)=0 and f(−1,−1)≤1. For p,q≥2 use C(p)+C(q), which works with equality possible only for arguments 2 or 4. A 4 can be charged as C(3) instead using f(−1,0), giving strict inequality. For p=1 and q≥2 use C(q) alone. For p>0 and q=0 use C(p−1), with equality possible only at p=2. These and their reflections cover all cases. A positive offset cannot exceed half the neighboring deficits. Summing on a cycle, the total positive mass is at most the total deficit. For equality, deficits must be isolated and every nonnegative site must receive exactly half the adjacent deficit sum. The only possible nonzero contributions are one or two neighboring deficits of size two, or two of size one. A single deficit of size one thus forces alternating −1,+1 all around the ring. Otherwise put isolated marks of size two, subtract two at each mark and add one at each neighboring site per incidence. This includes a double incidence for L=2.

The independent subsets of a ring are counted by the trace of the L-th power of [[1,1],[1,0]], giving Lucas(L) by squaring the matrix and using A²=A+I. The two alternating extras need even L. THREE-125 realizes every mark pattern and excludes the alternating extras. For 22,18,2,2 the five-by-five table around u=153 in signage.log is 1 on the shell at −2 from either coordinate, 2 at their intersection, 1 at (−1,−1), and zero elsewhere. This admits the alternating words as well.

**The SAMcalc discovery route.** A search for branching among tight cycles led to the 13 triples of the seven-binary case, then the full 15. After the build in THREE-126 run `python3 -B signage.py`. The square zero-one matrix A has ordered pair vertices, with ones for tight triples on cycles. For every coordinate vector e, SAMcalc transfer_recurrence returns the first exact linear dependence of A^j e. Apply recurrence_stream to the corresponding diagonal entry and sum over e. The resulting traces at L=100 are 792070839848372253127 and 792070839848372253129. signage.log gives the matrices, seeds, coefficients and values through selected index 1000. This converted the tight graph into the Fibonacci clue that led to THREE-125. Both routines consume oldest-first coefficients. The initial script signage_prior.py reversed them, giving incorrect counts from index five in the seven-question example (signage_prior.log). No control_outcome returned.

The search log freedoms.log reports first occurrences of different tight graphs from the tested binary and grouped suffixes. An initial binary scan restricted to available offsets and a grouped scan restricted to zero-gain examples with u≥2 serve as examples. The upper bound comes from the proof.

## THREE-129 · A restriction for purely binary follow-ups

For a tail of h≥2 binary comparisons only, the 1/5 and 3/4 branches of THREE-127 are impossible. Thus a period at most four always suffices. Computations for 2≤h≤45 gave strictly positive gains only at

| h | 2 | 5 | 8 | 10 | 31 | 34 | 35 |
|---|---:|---:|---:|---:|---:|---:|---:|
| gain | 2/3 | 1/3 | 1/2 | 1/3 | 1 | 1/2 | 1/2 |

Compile `g++ -O3 -std=c++17 slopecore.cpp -o slopecore` and use `./slopecore 45 >slopecore.log 2>slopecore.trace` then `python3 -B slopeprice.py slopecore.log`. The first program finds u via monotone crossing, records the triangular table over offsets within ten clipped to [0,m], and writes calls, misses and times separately. The second recomputes the maximum mean on this entire window. slopeprice.log gives h,m,u,gain,witness and the six values (None when outside the unextended table).

**Finite proof independent of large heights.** For h≥6 put s=floor(u/2), so s≥3 by h=6 and monotonicity. For each i=−1,0,1 define the child row

    A_i(v)=F_(h−1)(u+i,s+v)−s,   −2≤v≤4.

The ends are admissible since m≤2^h/(h+1). The central split suffices at each of the six parent states. Indeed a+n,c+n≤2m+1≤2^(h−1), so moving an exterior cut to the central block always works when the exterior cut did. The coupled equations of THREE-101 have a fixed point by monotone iteration, as all child calls on [0,N_(h−1)] are admissible by the same volume bounds. At a solution x,y the difference satisfies |x−y|≤1+C(|x−y|) by replacement and the difference of at most two in the original ends. Hence |x−y|≤2. The sum lies between u−2 and u+2 by replacement at the parent. Thus the needed x−s,y−s lie inside the tabulated range.

The central entries A_i(0) lie in [−1,3]. In fact A_0(0)≥0 from feasibility of 2s at equal ends. From any cut with x≥s and y=2s−x the bound F_(h−1)(u,s)≥x−(s−y) suffices. Also A_1(1)≤0 since 2s+2 cannot fit at equal ends u+1. Use unit sensitivity in each coordinate for the remaining bounds. Each row decreases by zero or one per step, with at most C(v−w) total drop from w to v>w. The three rows are ordered with total vertical spread ≤1. Enumerate this superset for both parities of u. The six parent values are the largest x'+y'−(u mod 2) with x'≤A_i(y'), y'≤A_j(x') in the displayed range. Filter by f(0,0)≥0,f(1,1)≤0. `python3 -B binarylocal.py` lists one representative per surviving decision and parity and their multiplicities. Neither excluded decision appears. The four smaller h follow from slopeprice.log.

**Open diagnostic.** Whether period four is needed for some purely binary height remains open here. A possible 1/4 pattern leads to the normalized rectangle ((0,−1),(−1,−1),(−1,−2)) in the next local analysis. A test restricted to local monotone child arrays permitted 36 pairs producing this rectangle (corners.py and corners.log). Hence that filter alone does not eliminate it. The first trial corners_prior.py restricted displacements to [−1,1] and failed an assertion. Allowing [−2,1] covers the enumerated family: after centering, the first coordinate shift in the child table can decrease an entry by one and the response to the other variable can change it by another unit in either direction. No control_outcome returned.

## THREE-130 · A logarithmic onset for the exact repeating law

THREE-13 gave eventual repetition for each fixed suffix. For the suffixes of THREE-126, here is a bound before building any table of long first batches. Set k to the number of iterations of D←2 ceil(D/3)+2 needed to reach D≤10 starting from m, zero if already there. This is O(log(2+m)). Let p be the length of the word in THREE-127, except that the zero-gain case uses p=2. Write μ for its gain. When the number of initial bins M≥2k+225,

    N(M+p) = N(M) + p(u+μ).                                  (21)

In particular a period of at most five suffices for the exact increment. The statement concerns capacity, with no requirement to replicate a preselected policy.

**Bulk.** In any optimum, at distance at least k from the two endpoint bins all |x_i−u|≤10. This follows by the same induction on distance as the cycle bound, since interior bins use the ordinary F. Consider a window of n consecutive such centers, with both outside neighbors also within this range. In offsets it is a path of n edges in the upper graph U from THREE-127. We show that for one n≤223 per branch it contains a segment that can be both lengthened and shortened by p at the corresponding gain while keeping both pair endpoints unchanged.

For μ>0 take any p consecutive edges in the cyclic part of the tight graph of U. By THREE-128 these form a closed cycle of mean μ. The edges belong to the actual path, so they may be repeated or removed. For μ=0 use the same rule for two consecutive cyclic tight edges returning to their starting pair. There is one additional rule at zero. Between two visits to the pair (−2,1) separated by at least seven consecutive cyclic tight edges the resulting closed path has mean zero. By THREE-128 it uses isolated marks. An exit from (−2,1) has next offset 0 or 1, so f(−2,0)≥1. This also gives f(1,0)≥0 by unit replacement on one side over distance three. One mark and otherwise zeros with a gain of one on each neighbor is now feasible at every length ≥5: test the mark by f(1,1)≥−2 and the other sites by these two inequalities and f(0,0)≥0. It has a visit to (−2,1). Replace the closed path by this one with length two more or less. As in THREE-127 any below-zero population in the clipped representation may be raised to zero. Here the existence of the original mark already implies u≥2.

**Finite certificate for the window.** Use the upper table and delete paths as soon as one of those rules applies. pump.py keeps a counter of consecutive cyclic tight edges when μ>0. At zero it tests two consecutive triples whose first and last symbols agree in each triple, and remembers the distance from the earliest (−2,1) since the run began, capped at seven. The current pair and these flags are enough to choose all allowed continuations. The omitted paths have the desired segment.

A comparison path is obtained by tiling the middle n−2 sites with the witness word at any rotation. Drop the first and last site of the window to offset −10, clipped at zero population. This never increases them. Both new end tests pass because f(10,10)≥−8. The outside tests only improve. Averaging over rotations gives a lower bound −20+(n−2)μ on the optimal window sum. For each branch the maximum over avoiding paths is strictly less for some n≤809 (pump.log).

A sharper certificate retains more at the ends. For first pair (i,j) of the original path and a witness rotation starting at y with predecessor z, put

    j' = min(j,z,L(i,y))

where L is the lower table. Use the reflected rule for the last pair. Raising any negative population to zero preserves feasibility with the clipped test. This construction preserves both exterior neighbors' tests, fits the proposed end and can only help the first tile position. Compute the sum of j' over rotations, likewise at the other end. For each avoiding path multiply the sum of its n offsets by the word length and subtract these two endpoint sums. If the result is strictly below (n−2) times the sum of the word, some rotation improves the path. The backward word at the far end enumerates the correct multiset of neighbor pairs regardless of n.

`python3 -B endpointpump.py` does exactly this maximization by keeping the best adjusted prefix for each state. endpointpump.log records the avoiding maxima and comparison values. In cycles.log order the successful n are 210,103,151,159,83,57,83,75,223,50. In the largest case the strict comparison is 662<663. The argument uses a single such window in each optimum. Lengthen in the shorter problem and shorten in the longer problem to get both inequalities in (21).

**Earlier bounds.** spread.py reports potential spreads ≤36. In trimlaw.py, within a tight path avoiding the rules, each strongly connected component visited for positive gain contributes at most the word length in vertices. At zero first remove (−2,1). All remaining cyclic components are simple with at most two vertices, contributing at most two visits each. The span between first and last visits to the removed pair has at most seven vertices. Longest paths in these condensations bound each avoiding tight segment by D vertices (trimlaw.log). A comparison score of at least nμ−25 bounds total integer slack by the spread plus 25 times the denominator of μ. Cutting at every positive-slack edge gives at most one more than that many tight segments. The resulting coarser window bound is 1782 edges, since a path with that many edges has 1783 vertices. This route required no weight maximization on the avoiding states.

## THREE-131 · Solve a batch by the size of its description

With a,c spent ends first check a+c≤MH. Discard floor(a/H) and floor(c/H) slots from the respective sides for the **fresh-count optimization**. Each has zero fresh by (20). This leaves K slots. Use the original overflow functions, accounting for discarded slots. In local coordinates the first slot uses a mod H plus x when any earlier slot was discarded, otherwise a. The second slot uses max(0,(a mod H)−H+x), and there is no left overflow after that. The right rule is reflected. If K=0 use spent-only packing.

In the remaining slots only the first two and the last two can have special tests. Thus the same window proof works when **K≥229+2k**. Decreasing K by a multiple of p while keeping that many slots leaves the boundary rules unchanged. Add the removed length times u+μ to the resulting optimum.

wide.py stores just this reduced problem. It uses big integers for the large parameters, the 121-state path solver for direct optimization and calls to the suffix capacity function. For a fixed number of batch groups ending in two single questions this gives polynomial bit complexity in the bit lengths of the widths. Indeed m≤H has at most the sum of the bin-count bit lengths plus one bits. At one level only O(log(2+H)) slots survive, each using polynomially many smaller-height oracle calls by THREE-126. The six tests and the binary crossing for u are polynomial as well. Compose through a fixed number of groups. This analysis counts the cost of computing a capacity. Sending all the questions separately would still take their full number of transmissions.

**Check.** After building coupled.so, `python3 -B wide_test.py` compares the full Path and reduced Wide solvers on 456 inputs with bin counts from the interval [310,399], including near-full spent ends and overfull controls. All agree. The tested periods 2,3,4,5 covered 264,120,48,24 cases. No control_outcome returned.

**A large example.** Use two groups of 3^4096 and 3^240 thresholds in that order, followed by seven binary comparisons, with one erroneous bit allowed overall. These are counts of physical comparisons. Run `python3 -B wide.py 7 240 4096`. SAMcalc pow3 supplies the exact widths. The optimal capacity is a **2070-digit integer** starting 542886095678058437089060 and ending 753028498125431444758404 (wide240.log). The two central reduction bounds were 231 and 1537. The trial used 9960 reduced problems including cached subproblem misses, taking 43.649 seconds. A smaller example `python3 -B wide.py 7 12 100` took 0.7254 seconds (wide12.log).

## THREE-132 · Pay the two ends independently

When the suffix consists of M−1 grouped questions followed by seven binary singles, the entire surface needed by a preceding group collapses to one short price table. Let a,c be spent counts. Write S=10M+2, H=128 and K=M−floor(a/128)−floor(c/128). Then

    F_M(a,c)= S − A(a) − A(c)                              (22)

whenever K≥4. This also works throughout 0≤a,c≤S **for every M≥1**, interpreting M=1 as just the seven singles. A(0)=0. Increase A by one at precisely these arguments:

    9,18,45,51,62,68,78,85,99,110,126
    136,165,172,184,191,202,210,225,237,254 plus 128j for j≥0.

**Construct the table.** Write a=128d+r with 0≤r<128. In the retained leftmost pair of slots let x,y be fresh counts between 0 and 12. At their outside ends use the left overflow l of THREE-131. Write G for the seven-step capacity and e=[y≤8]. Maximize

    x+y+e subject to x≤G(l₀(x),y),   y≤G(l₁(y)+x,10+e),

skipping tests at zero as before. A(a)=10d+21 minus that maximum. The 128 remainders and the two cases d=0 or d>0 give the list above by ends7.py, ends7.log.

**Separation proof for K≥6.** The two boundary pairs leave at least two central slots. Take ten fresh in each, adding e at the first and its reflection at the last. These sizes are attainable by THREE-125. Conversely let z be the actual first central size. Its shortfall in the central sum, after crediting the benefit it provides to its next central neighbor, is at least

    max(0,10+e−z−[z≤8]).

Indeed every marked central site (size ≤8) costs at least two and can benefit at most two central neighbors. An end mark can benefit only one. More formally sum the upper bounds of THREE-125 on unmarked sites and use the actual sizes at marks. For an unmarked first site one may also subtract its shortfall when below 10+e, and likewise at the other end. This accounting includes the case of two central slots.

Put D=10+e−z. When D>0 reduce y by at most ceil((D+1)/3), stopping at zero. This pays for increasing z to the required 10+[new y≤8] by replacement, as the indicator increases by at most one. All other requirements at the pair only ease. The reduction costs at most the shortfall above: for D=1 the first site is unmarked, for D≥2 use ceil((D+1)/3)≤D−1. For D≤0 the original y already works. Thus replacing both boundary solutions by optimal pairs and the center by the proposed sizes never loses total. This proves (22).

**Finite boundary and sharp failure.** For K=4,5 the remaining tests depend only on the two remainders and whether any slot was dropped at either end. The trial contacts.py checks all 128² pairs in each of the three cases up to reflection. This proves (22) there (contacts.log). At K=3 the formula can overstate by one: M=3, a=33,c=106 gives 20 rather than 21. At K=2 the clipped prediction max(0,S−A(a)−A(c)) differs from the truth by −1 through +2 in prediction minus actual. At K=1 its error ranges from −1 to +4, including 8 predicted versus 4 at M=1,a=c=38. No control_outcome returned.

At M≥6 and a,c≤S we have K≥6. For smaller M the entire relevant square was checked explicitly, also covering M=1. endscheck.py tested all 15879 unordered pairs with M=1,…,9 and a,c≤S, then 220 further seeded cases of K≥6 through M=2004 using Wide, plus the associated density checks. All agreed (endscheck.log). No control_outcome returned.

## THREE-133 · A second periodicity and a faster large calculation

For an arbitrarily wide first batch followed by the suffix of THREE-132, let u solve u+2A(u)≤S maximally. Apply THREE-127. The six local entries are additive. Writing d=S−2A(u)−u, the two jumps at u and u+1 are zero or one and cannot both be one. Thus d=0,1 or 2. At d=2 the gain is 1. At d=1 it is 1/3. At d=0 it is 1/2 if there was a jump at u and zero otherwise. In the case u=S the result is zero directly. For M≥15 we have u≥130, so the price table gives A(x+640)=A(x)+50 throughout the neighborhood. Increasing M by 74 raises S by 740. Hence u increases by 640 and the gain is unchanged. The limiting capacity per first bin grows by **exactly 640 every 74 additional later bins**.

In particular its leading slope in M is 320/37. For both bin counts L,M tending to infinity the optimal population divided by LM tends to 320/37. A periodic layout attains L(u+μ) up to bounded error by truncation. Conversely append a single zero to any optimal first layout and wrap it into a cycle. The new empty bin accommodates the two neighbors because 2S≤128M. Thus the optimum is at most (L+1)(u+μ). This proves the joint limit.

**Measured shortcut.** Use `python3 -B ends7.py`, `python3 -B endscheck.py`, `python3 -B contacts.py` for the price checks after building coupled.so. The table route `python3 -B formula7.py 240 4096` uses Wide for the outer problem only. It returned the identical 2070-digit integer in 0.25246 seconds, using one reduced path with 22850 local cap cache misses in place of 9960 reduced paths. The smaller parameters `12 100` took 0.019998 seconds. See formula240.log and formula12.log. Timings are one run per method and workload, from constructing the widths through computing the integer and printing the initial data, under concurrent load. The cost of the new representation is deriving the boundary law and tabulating 256 small maximizations, filled on demand. The comparison uses exact integers in both methods. No control_outcome returned.

## THREE-134 · How much of the next trit fits?

The example in THREE-131 fits all **4337-trit** words but falls just short of 4338. Let N be its exact capacity. The live SLC evaluated log(3^4338/N) as THREE_HUGE, GEN5_LOG_EVALUATE at 256 bits. Divide the rational interval by that for log 3 from THREE_PHASE_DEN. The deficit in trits lies in

    (0.0362470860716010547345705732950461519674,
     0.0362470860716010547345705732950461519675).

The ratio 3^4338/N differs from the limiting 333/320 by approximately −3.90056947·10^(−115), as expected from the joint slope. The exact operand is formed in huge_log.py using SAMcalc pow3. Run `python3 -B huge_read.py` with the retained huge.return.json, phase_den.return.json and formula240.log. The result is in huge_read.log. Live submission used huge.json, huge.submitted.json and huge.submit. Both native tasks completed. No control_outcome returned.

## THREE-135 · A receiver for the 2070-digit population

For THREE-131's population, the first ordered partition can be stored with **214 bin sizes** and a repeat count. Keep 105 initial sizes, a three-bin tile and 106 final sizes. The tile repeats to give the full required length. A second layout can be generated on demand from just three neighboring bin sizes. There are only 213 such triples in this example. The stored part of each second central word has at most eight sizes. An arithmetic rule fills its spent ends.

After building coupled.so, run

    python3 -B fastplay.py 240 4096
    python3 -B everybin.py 240 4096

Use 12 100 in place of 240 4096 for the smaller demonstration. These use formula240.log or formula12.log to check the capacity in the first command. A Python example with ranks starting at zero is

    from fastplay import Receiver
    q = Receiver(12,100)
    target = q.first.N // 3
    print(q.run(target,1,1,True) == target)

This is one of the replayed paths in fast12.log. The last two numeric inputs to run specify the faulty group and the bit within that group, both starting at one. Group zero means no error. Groups three through nine are the single binary steps. Threshold k of the first group compares by ≥ against q.first.prefix(k). Its truthful count is the bin index. One bit reversal adds or subtracts one. Simulation computes the count directly, without ever transmitting the huge batch.

**Construction.** Keep predecessors in the narrow path of THREE-126. In the short optimum chosen by the code, find two identical neighboring pairs p places apart enclosing p times the mean. In these examples that short loop exists in every required layout. Repeat the enclosed symbols to reach the true length, combining all adjacent copies of the tile. The boundary pair makes every new triple feasible and (21) proves optimality. This search for a short loop is sufficient on the tested inputs. At gain zero another input might require the longer gap substitution in THREE-130. The implementation raises an error if the short loop is absent.

In the second layout let i,j be the first and last positive bins. Greedily fill the earlier slots from the left with spent candidates, reserving x_i places in the slot immediately before i. Specifically, keep l_i(x_i) of the left spent items in bin i, and pack the rest into slots of size 128 from the outside. Fill the other end by reflection. This is the construction of (20). Ranks in the left and right spent-only portions are located by quotient and remainder, with endpoint overflow assigned to the first or last active bin. For a rank inside the fresh portion search the two short cumulative lists or divide by one tile's population and search inside the tile. Both directions, from a rank to a bin and from a bin to a cut, are accessible without scanning the intervening entries.

**Unused spaces.** If the reported first bin starts at global rank s and has size y between sizes a,c, its second-stage capacity n may exceed y. Insert n−y virtual positions at the end of the fresh block. A physical target t has virtual rank

    V(t)=t−s+a+(n−y)[t≥s+y].

A virtual cut v translates back to the physical cut s−a+v−min(n−y,max(0,v−a−y)). The comparisons are equivalent including cuts inside the empty space. Use the same translation on the last seven comparisons. The measured count identifies the truthful bin in the absence of a flip. Keep every candidate in the reported bin and also the fresh items in the adjacent bins, counting those arrivals as spent. The last seven steps apply tiles7.select to this ordered list. The target enters only to simulate reports and assess recovery.

**Check all types.** everybin.py partitions the indices into stored prefix and suffix entries, first and last tile, and one weighted copy of every site of the interior repetitions. For spent-only ends keep the two innermost discarded slots separately and represent each remaining stretch by one full slot. Indeed the only reservation is at the edge of the positive portion, and at most the last two discarded slots can be partial: holding back at most 12 extra items leaves at least 128 times the number discarded minus 12. Interior copies have identical fresh neighbors. The program checks the weighted lengths and totals and compares direct indexing to bisection on both edges of each representative. For each first triple it constructs the second partition, checks the fresh capacity and collects the final ordered lists with their multiplicities. The total multiplicity is (3^4096+1)(3^240+1). The 3608 representative pairs yield 155 distinct allowance lists including any virtual entries. Every list passed core.room and both branches of the selected seven-step recursion, with 508 distinct cached subproblems including terminal states. Spare capacities were zero or one. The smaller example used 15 first triples, 256 representative pairs and 23 lists. See every240.log, every12.log. No control_outcome returned.

**Separate path checks.** Programs hugeplay.py and fastplay.py both recovered all 168 sampled paths per workload. Each used 14 chosen ranks including endpoints and both sides of selected boundaries. The 12 tests per rank place one flip in the first or last bit of either group, in each single round, or nowhere. For 240 4096 the bisection trial including construction took 4.29191 seconds, the direct trial 0.31711 seconds. Both refer to one local simulation per method under concurrent load. Direct indexing replaces a search through the bit length of the batch width by large integer division and short cumulative searches. The number of physical thresholds in the model remains the one stated in THREE-131. See play12.log, play240.log, fast12.log, fast240.log. No control_outcome returned.

## THREE-136 · A square root replaces the external solver

The 2070-digit example now needs **just wave.py and samcalc_v3_1.py** to compute its capacity and an optimal first partition. The decisive number is (√999−32)/5. It describes the sign and size of the disturbance each end sends down the list. Keeping eleven nearby integers per bin suffices for exact optimization, at every size.

Use L,M≥2 bins in two successive groups then seven single comparisons, with one arbitrary bit reversal overall. Set S=10M+2, pad the first populations x₁,…,x_L by x₀=x_(L+1)=0. By THREE-132 the tests are

    A(x_(i−1))+x_i+A(x_(i+1)) ≤ S,   0≤x_i≤S.                 (23)

The difference between the two sides in any optimum is at most two. Indeed the charge A increases by at most one over three steps. An increase of three at one site can be paid by reducing each positive neighbor by one, with zero neighbors always feasible. This would improve the total.

On the first 256 arguments −92≤64A(x)−5x≤102 by the step list, and periodicity extends the bounds. Hence

    |5x_(i−1)+64x_i+5x_(i+1)−(64S−74)| ≤ 258.

Put z=(√999−32)/5, λ=(64S−74)/74 and

    v_i = λ (1−z^i)(1−z^(L+1−i))/(1+z^(L+1)).

It vanishes at both padded positions and solves the exact central equation, since 5z²+64z+5=0. At an index maximizing the absolute discrepancy, the two off-diagonal terms can cancel at most ten times that discrepancy. Therefore

    max |x_i−v_i| ≤ 258/54.                                   (24)

The alternating sign explains the large populations at the edges and the smaller ones immediately inside.

**Certified bands.** Put B=floor((bit_length(S)+14)/3)+1. Since |z|<1/8, any power of index greater than B can be enclosed using ±8^(−B−1). SAMcalc TernaryBall.sqrt, multiplication and division at the trit length of S plus 30 give enclosing intervals. wave.py checks each width is below 1/10 and rounds its midpoint to the nearest integer. Equation (24) puts every integral optimum within five of that integer since 258/54+0.55<6. The precision margin can also be seen directly. For P=3^scale the square root and division give z with width ≤3/P. Successive powers retain width ≤8/P by multiplication with |z|≤1/8 and outward rounding. With W=2·8^(−B−1)+8/P all factors 1±z^i have width ≤W and are in [7/8,9/8]. The final width is at most 10 S W+20/P by the elementary product and quotient bounds. Here S/P≤3^−30 and S·8^(−B−1)≤2^−17.

**Use the repetition in both directions.** Keep the best sum at each adjacent pair, extending a third value when (23) holds. Add the middle value. At each step store one maximizing predecessor. Away from B positions at each end the band is constant. Once the vector of scores repeats after subtracting a common integer, skip whole periods by adding the gain. To reconstruct, follow the saved predecessor maps backwards over one repeated period at a time. This is a function on at most 121 states. A repeated state makes an entire block of the selected word repeat. Its own period may be larger than the score period. Word stores its prefix, repeated block, multiplicity and suffix with cumulative sums.

For clarity the normalized scores must eventually repeat in a long constant band. Its smallest symbol l fits between any two members: its displacement from λ is at most −4.45 and both neighbors have displacement at most 5.55, so the centered load plus the maximum two price errors is at most 64S−74−64·4.45+10·5.55+204<64S. For M≥2 the lower endpoint is positive in the interior. Any pair with a continuation can reach (l,l) in two steps by replacing next entries by l. Any pair with a valid earlier neighbor can be reached from (l,l) in two. Thus past four steps in this band, take a winning prefix and reroute its last four steps to any other attainable state. Its deficit is at most 40, since each step pays a symbol from an interval of width ten. This gives a finite absolute bound on normalized states. The actual periods can be far smaller.

**Examples.** Run `python3 -B wave.py 240 4096`. The short computation used 133 edge terms per end, 271 recorded steps total and a period-three gain. It gave the same full integer in 0.057421 seconds in one trial. At 12 100 the corresponding figures were 13,27,1 and 0.003331 seconds. See wave240.log, wave12.log. The counts of explicitly stored sizes here differ from THREE-135 because the solver and tie choices changed. `python3 -B wavecheck.py` uses the earlier C++ build for comparison only. It checks all 512 initial prices against the boundary maximization, compares 252 exact full paths, and checks compressed triples at the two giant examples with multiplicities, total capacity, slack, and both endpoint lookups. All passed (wavecheck.log). No control_outcome returned.

## THREE-137 · Read the signed word from reports alone

Run `python3 -B instrument.py reports240.json` for the large case or use reports12.json for the smaller one. There is no target in those files. Twelve distinct trials per file give the same 4337 or 113 trits respectively (transcript240.log, transcript12.log). Trials need not have distinct returned reports. To generate the test and seed the simulation use `python3 -B instrument.py 240 4096` or `python3 -B instrument.py 12 100`. Add the argument `save` in a scratch copy to regenerate the inputs. The seed is 116. The tests use no error, the first and last bit of either initial group, and each of the seven later positions. The trial timings including plan construction were 0.11713 and 0.01337 seconds on these simulated inputs. No control_outcome returned.

**Offline files.** instrument.py, wave.py, tiles7.py, core.py, finite.py, batches.py and the unchanged samcalc_v3_1.py. Use Python 3.11. The calculator's signed_readings with one channel is the integer of the high-first balanced ternary word. Add floor(3^w/2) for a zero-based rank. For L and M bins create Sensor(L,M). Its first.prefix(k) is the k-th threshold for comparisons rank≥cut. On receiving the first count i, form Second(M,sensor.first,i) and use its threshold(k). The second group uses the maximizing boundary pairs of THREE-132 directly. The seven-step room routine prices each pair without compiling a separate engine. For M<6 a direct pair table tries all sizes up to 12. Then Final(second,j) takes the second report. Its ask() returns a cut for **rank below cut**, or None at a singleton. Call accept(bit) with that answer. The allowance update uses SAMcalc bounded_replies twice on the at most 128 initial final-stage candidates, retaining exact replies at spent positions and allowing one mismatch at fresh ones. read() returns the rank. Sensor.replay implements these last steps. This is a count-channel simulation and a rank policy. Without the two counts as direct observations, sending all thresholds still costs the stated physical widths.

The large result can be phrased as a communication experiment. Two integer-valued readings each obtained in one group, followed by seven binary readings, convey every balanced ternary word of width 4337 even when one count changes by one step or a later bit reverses. This uses one total fault. No independence or probability assumption is needed.

## THREE-138 · The best split of a comparison budget

Spend a fixed total number of physical threshold tests on two simultaneous groups with feedback in between, then seven individual adaptive tests. Allow one arbitrary bit reversal. Let L,M≥2 count the bins, T=L+M, so the total number of tests is **T+5**. For every T≥55850 the unique best choice is

**Take M nearest T/2 among integers congruent to 63 modulo 74, choosing the smaller in a tie.**

The onset is sharp. At T=55849 the prescription gives M=27961 and fits 6744134494 candidates. Choosing M=27946 fits 6744134508, fourteen more. At T=55850 the same challenger loses by 116. This integer rule emerged from the interaction of the periodic price and a decaying end effect. The following proof treats the infinite range first.

### The endpoint correction

Let N(L,M) be the maximum. Write α=320/37, β=α(1−√999/37), and let c(M) be the density of THREE-133 minus αM. For M≥15 it is periodic modulo 74. The 74 rational values in residues.log give

    −28/37 ≤ c(M) ≤ 116/37.
    The maximum occurs only at residue 63. Next is 106/37 at 48.

Run `python3 -B budget7.py` to reproduce the table from the integer price steps. Put B as in THREE-136 and E(T)=16(floor((bit_length(10T+2)+14)/3)+1)+24. For M≥15 and L≥2B+4,

    |N(L,M)−(αM+c(M))L−β M| ≤ E(T).                            (25)

To see this let D=αM+c(M)=u+μ. Then λ=αM+27/37. At distances i>B from both padded zeros, (24) and |z|<1/8 imply |x_i−u|≤10 since |λ−D|≤89/37, |μ|≤1 and the powers contribute less than 1/100. Use as central sites the positions after the first B+1 and before the last B+1. The adjacent outside populations are also within ten. For n such central sites the total is between nD−22 and nD+11. The upper bound follows by closing them into a cycle with one site of size u−10, which fits by THREE-126 and only eases the adjacent tests. Here u≥130. The lower bound uses u−10 at both ends and an average rotation of the optimal word between, as in THREE-130. In particular the two terms at the boundary sites of the comparison word are fully feasible.

At each edge index i≤B+1 the discrepancy of x_i from D−αM z^i is at most 8. Indeed (24) contributes less than 4.78, changing λ to D costs ≤89/37, using αM in the power costs at most (27/37)/8, and the distant end changes the result by less than 1/100. Summing this crude bound over B+1 sites would charge two extra edge sites. Instead include the sites i=B+1 and L−B in the central bound: their adjacent outside populations at i=B and its reflection are also within ten, by the same estimates since S·8^(−B)<2^−14. Hence only 2B edge charges are needed. The two geometric sums to infinity give −2α M z/(1−z)=β M with total omitted tail below one. This gives (25).

### Residue choice and exchange

For T≥30000 the maximizer is between T/4 and 3T/4. Outside, N≤(10M+2)L≤15T²/8+2T. At the nearest equal split a uniform size 8M in every bin works, since A(8M)≤(40M+102)/64, giving at least 2T²−2. Throughout the middle range L≥2B+4. To each residue with correction c associate

    Q_c(M)=αM(T−M)+c(T−M)+βM.

Its real maximum is αT²/4+(c+β)T/2+(c−β)²/(4α). The last term is between zero and one since 1<β<2 and the displayed bounds on c hold. The best residue can come within 37 of its real maximizer, losing at most α·37². Thus it beats every other residue if

    5T/37 > α·37²+2E(T)+1.

This holds at T=131072 and above. For example on [2^j,2^(j+1)) use bit_length(10T+2)≤j+5, with the linear left side at 2^j more than sufficient for j≥17. The candidate search in budget7.py initially kept all M of residue 63 within ceil(√(37²+ceil(E/4)))+1 of the integer midpoint. This follows by completing the square and using 2/α<1/4. The next step reduces this to **one candidate**.

When M increases by 74, every bin of a maximum allocation can increase by 640. For these sizes A(x+640)=A(x)+50, so the interior cost increases by 740 and either endpoint by 690. Conversely subtract 640 from every bin of the larger problem and up to 50 more at each endpoint to pay its possible excess. The sites remain well above 128, since (23) and slack at most two imply x_i≥S−2A(S)−2. Thus at fixed length l≥2 the increase is between 640l and 640l+100.

At residue 63 the gain over u is zero and u=(320M+116)/37. Equation (21) with p=2 gives an exact change of 74u for 74 more first bins. The onset condition holds throughout the middle range for the compared lengths when T≥30000. For instance D←2 ceil(D/3)+2 is at most 5D/6 at D≥24 and drops by at least one above ten, giving k≤4 bit_length(10T+2)+14. Combining the exchanges,

    N(L−74,M+74)−N(L,M)
        lies in 640(L−M−74)−232+[0,100].                      (26)

It is positive for L−M>74 and negative otherwise. This proves the nearest choice, including ties.

### Exact cutoff and the whole finite range (THREE-139)

To fill the range below 131072 compare the nearest prescription a against each other residue. It suffices to consider its nearest candidate on either side of T/2: the real maximizer of Q_c is less than 1/2 from that midpoint. For other members on the same side the resulting upper bound is no greater. The lower bound on Q_best(a)−Q_c(m), multiplied by 222, is

    1920((T−a)a−(T−m)m)+696(T−a)−222c(T−m)+222 min(a−m,2(a−m)).

This uses only 1≤β≤2. If the difference exceeds 444 E(T), the other choices on this side are eliminated as well. Where the nearest candidate is tested exactly, farther ones are at least 74 from the midpoint and cannot win. In detail their extra quadratic loss relative to the selected best residue is at least α((74−1/2)²−37²), while its residue peak is no lower up to one and 2E(T)≤432 here. In this last comparison use the distance from the selected best point to its own peak, at most 37+1/2 if needed in place of 37.

`python3 -B cutoff.py` worked down to the last failure. Only 74 exact rival comparisons survived (cutoff.log). The four nearby budgets were also checked at two widths by all three methods using `python3 -B cutoff_check.py` after the C++ build (cutoff_check.log). The comparisons all matched. No control_outcome returned.

A separate sweep gives **every** maximizing split at T=4,…,55849. Run

    python3 -B allwidth.py build >curves.log
    python3 -B allwidth.py best >best.log
    python3 -B split_read.py

At each M hold the two length-B ends fixed. Their computed centers are the same at all L≥2B by the far-power enclosure. Repeat a constant band until the normalized score vector returns. Each curves.log row gives M,2B,transient,period,gain,then totals starting at L=2B before the repeat. For smaller L use the exact short solver. Across the 28398 tested M values the transient was always zero, with periods 1,2,3 occurring 23518,2578,2302 times. This observation has that finite range.

The sweep tries all splits through T=127. For T≥128, L,M≥T/5 at the maximum by the 8M construction and N≤(10M+2)L. In particular M≥15. The cycle argument at the end of THREE-133 gives N≤(αM+4)(L+1). At the near-equal split a rotation of the best word gives at least (αM−1)L. Thus |M−T/2|>2√T cannot win, by expanding M(T−M)=T²/4−(M−T/2)². These bounds justify the sweep limits. The rows of best.log contain T, maximum, and all maximizing M. There are 55828 strict decisions and 18 ties between two splits, the last at T=33820 with M=16920 or 16935. The largest |L−M| in this finite range is 73. split_read.log also reports exact recovery for all 39564 trials through T=14 over the optimal layouts selected by the solver, all ranks and single faults including no fault. The minimum routine was checked at and just above each of these small capacities. No control_outcome returned.

## THREE-140 · Minimum physical comparison count in the two-group design

For a desired population n put t=floor(√(37n/80)). For t≥55851 **the smallest total number of tests is either t+5 or t+6**. Evaluate the nearest-residue design at T=t to decide. Indeed the upper parabola at T=t−1 is strictly below n, and the attainable lower parabola at T=t+1 exceeds n. To check the margins, αt²/4≤n<α(t+1)²/4. At T=t−1 the correction is at most 3T+1+E(T), smaller than α(2T+1)/4. At T=t+1 the correction is at least 2T−α·38²−E(T)>0 by 1<β<2 and the best residue. The margins persist since E grows only by a bounded amount at each bit transition. Capacity is nondecreasing in T because one can ignore an extra test. For smaller requests use best.log with the two transition values T=55850,55851 when needed.

`python3 -B minimum.py 12` designs for 531441 balanced ternary words. It uses **244 simultaneous tests, then 250, then seven individual tests**, 501 total, with 1013 spaces left. The optimality statement assumes two nonempty groups followed by seven singles in the one-flip model. It fixes the schedule before observations and optimizes the cut positions adaptively between batches.

For 113 trits the minimum is 616462637700806168545573173. For 4338 trits the exact 1035-digit minimum is printed in minimum4338.log. Its first and last twenty digits are 51116058145476950207 and 19951224591492482176. The later batch has 43 more tests than the first. In this case t+6 is required. Run `python3 -B minimum.py 4338` without a compiled library. One construction and 50 replays took 4.23707 seconds including 3.91422 seconds to determine the widths and plan. minimum12.log, minimum113.log and minimum4338.log record the exact results. The earlier multi-candidate search `python3 -B budget7.py 4338` or argument 113 gives the losing deficit and winning surplus (budget4338.log, budget113.log). A shell line monitoring the separate table build initially found best.log absent while curves.log was still being generated. The large calculation did not depend on that file. No control_outcome returned.

## THREE-141 · Why the second period exists for every fixed tail

Let the fixed suffix of THREE-126 have H transcripts and yield limiting density D per bin of a wide group in front. Write p for its period in (21), a=pD, g=gcd(a,H). Put

    Q=(pH+2a)/g,    R=aH/g,    α=R/Q=DH/(H+2D).

For M bins immediately before the suffix let F_M(b,c) be the resulting fresh capacity with spent ends. Let D_M be the limiting density per bin when another very wide group is put first. Then for all sufficiently large M,

    D_(M+Q) = D_M + R.                                         (27)

Thus the coefficient c(M)=D_M−αM is eventually periodic. The choices H=128,D=10,p=2 give Q=74 automatically.

**Proof.** A useful uniform estimate is

    |F_M(b,c)−D(M−(b+c)/H)| ≤ 4D                            (28)

for admissible ends. Remove the floor numbers of occupied slots as in THREE-131, leaving K. Without spent ends the remaining fresh items fit at most D(K+1), by appending a zero and closing into a cycle. Conversely use a rotation worth at least D(K−4) in the middle if K>4, leaving two slots on each side to absorb partial spent ends and the nearest arrivals. Each arrival has size ≤H. This proves (28). Also D≤H/3 by disjoint transcripts of a periodic allocation, since both adjacent count errors are available away from the two ends of a long truncation.

The largest u with u≤F_M(u,u) therefore equals αM+O(1), by testing the diagonal just either side of the real crossing. In particular u+1 is eventually below the empty-end capacity and the number K of remaining slots for all six tests grows linearly. Shift both ends near u by R and M by Q. R is a multiple of H. The remaining slots increase by Q−2R/H=pH/g, a multiple of p. All overflow rules are unchanged and the gain from (21) is DpH/g=R. This proves that u shifts by R using both diagonal tests, and that the same branch in THREE-127 applies. The finite test to start the induction at a given M is u≥H+1, F_M(0,0)≥u+1 and M−2 floor((u+1)/H)≥229+2k. These persist after the shift. Indeed F_(M+Q)(0,0)≥D(M+Q) and F_M(0,0)≤D(M+1), with D(Q−1)>R.

After the build of THREE-126, `python3 -B residue_family.py 2 10` evaluates one period starting at 500 for each binary suffix, testing those conditions. The following are the resulting periods (not necessarily least periods) and best density corrections, from residue_family.log.

| Binary suffix | Q | R | max c(M) | M modulo Q giving that value |
|---:|---:|---:|---:|---|
| 2 | 8 | 4 | 0 | 0,4,6,7 |
| 3 | 10 | 8 | 2/5 | 2,7 |
| 4 | 10 | 16 | 0 | 0 |
| 5 | 58 | 160 | 12/29 | 39 |
| 6 | 38 | 192 | 6/19 | 13 |
| 7 | 74 | 640 | 116/37 | 63 |
| 8 | 586 | 9472 | 854/293 | 263 |
| 9 | 146 | 4608 | 108/73 | 49 |
| 10 | 1738 | 103424 | 1564/869 | 361 |

### THREE-142 · Optimal split stays within bounded distance of half

For this same fixed suffix let L,M be the two prepended bin counts. Write γ=D/H, and z for the root in (−1,0) of γ z²+z+γ=0. Uniformly when both counts are large and comparable,

    N(L,M) = L D_M − 2α M z/(1−z) + O(log M).                (29)

Indeed the slack bound at the first split and (28) give x_i+γ(x_(i−1)+x_(i+1))=DM+O(1). The tridiagonal solution αM(1−z^i)(1−z^(L+1−i))/(1+z^(L+1)) differs by O(1) at each bin by the maximum principle with divisor 1−2γ>0. Take a sufficiently long O(log M) region at each edge. Inside, the populations and both adjacent outer ones are D_M+O(1). The middle total differs from its length times D_M by O(1) by the same cycle closure and rotation argument as (25): choose a sufficiently large constant to lower the joining populations, which fit between two bounded displacements by one-third sensitivity on each side. Sum the two geometric edge displacements to get (29).

At fixed L+M=T the optimum must first have both counts comparable, by N≤LMH and the equal split lower bound. The argument of THREE-138 now leaves only the residues maximizing c(M) for large T. Completing the square alone yields M=T/2+O(√log T). The following exchange sharpens this to **M=T/2+O(1)**.

At fixed L increase M by Q. Every interior constraint is preserved by adding R to each x_i. Indeed all x_i grow at least linearly with M and their sums in adjacent pairs stay bounded away from MH by a positive fraction, by the tridiagonal estimate or (28) with x_i≤D(M+1). The shift proof of (27) applies. The endpoint discrepancies are O(1) by (28), and are repaired by reducing endpoint counts by O(1). Reverse the change in the larger optimum for the other inequality. Thus N(L,M+Q)−N(L,M)=LR+O(1). At fixed M, changing L by Q changes the maximum by Q D_M+O(1). To see both inequalities, splice a fixed number of central sites into an optimum of either length. Replace Q+2 by two, or two by Q+2, taking all replacements D_M minus a sufficiently large bounded amount to fit the two neighbors and never raise the populations touching them. This uses the uniform central estimate above. Hence the increment at fixed T from moving Q sites to M is R(L−M)+O(1). Its sign forces the bounded displacement. Constants may depend on the chosen suffix.

## THREE-143 · An arbitrary suffix becomes a short vector of prices

Now allow any fixed number b of bit reversals, any fixed finite suffix of threshold groups, and r≥1 additional wide groups before it. There is no requirement of two singles here. The widths in **bins** of the wide groups are M₁,…,M_r, P their product. For j=0,…,b let D_j be the largest cyclic mean of THREE-13 when correcting j errors with one very wide group in front of that suffix, and ρ_j=1/D_j. D₀ is the suffix transcript count. Put

    w_(r,j) = [z^j] ((1+z)/(1−z))^(r−1) Σ_(k=0)^b ρ_k z^k.

Then for fixed r,b and suffix, the maximum starting population N under b shared errors satisfies

    P/N → w_(r,b)    as min M_i→∞.                             (30)

The order and relative growth of the large widths do not affect the limit. The vector retains information about the finite suffix that a single number at b would lose.

**Effective version.** For an ordered list of remaining allowances j between 0 and b with at most s constant runs, use total weight W=Σ w_(r,j), one term per item. Every feasible list satisfies W≤(1+ε)P. Every list with W≤(1−ε)P fits. At r=1 take ε=(2b+1)s/M₁. For r>1 compute ε' on the later groups with s+2b runs. Write P'=P/M₁. Use

    ε = max( ε'+w_(r,b)/P'+(2b+1)s/M₁,
             ε'+(1+ε')4b²/M₁ ).

At r=1 each run occupying k bins contains at most D_j(k+2j) items by padding with zeros and wrapping. Clipping reports to the nearest occupied bin only increases the allowed residuals. The sum of run spans is at most M₁+s−1 since only their endpoint bins can overlap in order. Conversely a run of n items fits in ceil(n/D_j) bins by the best rotation of an optimal periodic word, followed by deletion. Separate runs by 2b empty bins. This proves both base inequalities.

For the upper induction sum the child weights. Each item at nominal count i and allowance j contributes once at each distance zero and twice at each positive distance up to j, except for offsets outside the count range. This is the coefficient rule for w. The child profile has at most s+2b runs since only 2b additional internal boundaries can separate the labels in view. At each of at most 2b affected nominal bins its items' costs at distance zero total at most (1+ε')P'. Loss per bin from unavailable reports is at most 2b times this since the prices are nondecreasing in the allowance. This proves the upper inequality. For the lower one put at most floor((1−ε')P'/w_(r,j)) items per nominal bin within a j run. Every reported bin then has child weight at most (1−ε')P' by the coefficient rule, with the same 2b-bin gaps between runs. Rounding down costs at most w_(r,b) in payment per bin and rounding the number of bins per run up uses at most one extra per run. Thus W≤(1−ε)P suffices. If the residual fraction offered by this formula is nonpositive the sufficient statement for nonempty lists is vacuous. This completes the induction.

## THREE-144 · The preferred instrument can reverse three times

Allow three flips. Keep r very wide groups, then choose one of two fixed endings written in bin counts:

    A = (2,2,7),   B = (2,3,5).

The ending with the smaller w_(r,3) wins. Put s=r−1. The difference A minus B is

    −1/4 + (23/105)s − (13/105) binom(s,2) + (2/105) binom(s,3).

Thus A wins for r=1,2, B for 3,4, A again for 5 through 18, and B for 19 onward. These are three reversals, the maximum possible for the cubic. The example compares differently sized endings. For equal total physical tests, endings (4,6) and (2,7,2) both use eight tests and yield two reversals at r=2 and 6. For an actual reordering, (6,3) and (3,6) with two errors switch at r=3. And (6,5) versus (14,2) with two errors switches at r=2 and 9.

**Proof and finite sizes.** For any b and two suffixes the price difference is a polynomial in s of degree at most b, at most b−1 if D₀ agrees. The coefficient of binom(s,k) for k>0 is

    2^k Σ_(i=k)^b binom(i−1,k−1) Δρ_(b−i).

Indeed expand (1+2z/(1−z))^s. The number of strict reversals ignoring ties is also bounded by sign changes in the reversed price differences. The transform above is the transpose of a Pascal matrix on indices 1,…,b with a separate index zero and positive scaling. Evaluation at successive nonnegative integers is multiplication by another Pascal matrix after appending zeros. On any finite truncation the Pascal matrix is a product of nonnegative lower bidiagonal matrices: in place, add each old row j−1 into row j simultaneously for j≥k, for passes k=1,…,n on indices 0,…,n. Each resulting nonzero entry has the sign of one of the two inputs in order. No such step or its transpose increases variations. This proves the bound.

Run `python3 -B priceop.py`. It derives all four pairs from periodic.cycle and verifies weights with SAMcalc packed_product and transfer_recurrence. The first ending gives (1/28,1/4,1,7/4), the second (1/30,2/7,6/7,2). The order-four Krylov relation has weights (−1,4,−6,4). At each r=1,…,24 take exactly 3^30 bins per wide group. The upper and lower population bounds of THREE-143 already separate all the indicated decisions, with ε below 10^−8. For the first pair at r=19, even the guaranteed gap has 267 digits (priceop.log). No control_outcome returned.

**Survey record.** tailprices.py and extendprice.py store finite profiles with each cycle's state count, transient, period and gain. prices32.log covers 135 nonempty ordered suffixes of transcript product at most 32 through budget four. prices48.log covers 280 through budget five and product 48. prices32survey.log searches permutation comparisons with different single-error prices. multi32.log and multi48.log report examples found in scans through s=59 grouped by permutation, transcript count, test cost and unrestricted comparison. In particular (6,8) versus (8,6) switches twice at budget four, at r=2 and 4. The search outputs retain first examples per reversal count. An empty class there reports the scan outcome only.

## THREE-145 · Treat fresh and spent populations as divisible

For one bit reversal a different reduction covers **interleaved large and small groups**. Divide population counts by the product of all remaining bin counts. Call normalized spent ends a,c. Write f(a,c) for limiting fresh capacity in these units, extended by zero beyond a+c=1. A group of M bins growing without bound, followed by any fixed finite suffix of H count transcripts, initializes

    f(a,c)=(1−a−c)₊/p,   p=H/D≥3.

D is the best cyclic density from THREE-13. Even an empty suffix works, with D=1/3. The normalized error is at most 4/(Mp). To see this without a final-binary assumption, discard the floor numbers of slots occupied by spent items. K slots remain. The fresh population alone in them is ≤D(K+2) by closing with two empty slots. An optimal rotation on K−4 slots leaves two slots on each side for the remaining partial spent ends and the arrivals, which are at most H per side. This gives both bounds, including K≤4 by using zero for the lower bound. The disjoint count transcripts at each interior bin give 3D≤H.

**Prepend any finite group M≥2.** Assume f symmetric, nonincreasing and Lipschitz with constant 1/p separately in each variable. For each bin i use the overflow formulas (20) with H=1 and original ends Ma,Mc. In units of one child transcript space, find the unique nonnegative vector with exterior zeros satisfying

    x_i = f(l_i(x_i)+x_(i−1), r_i(x_i)+x_(i+1)).             (31)

The new capacity is Σx_i/M. Indeed fixing both neighbors gives a unique scalar crossing since the right side decreases weakly. Its value decreases weakly in either neighbor with Lipschitz constant 1/p, since decreasing x_i eases its own constraint. Simultaneous replacement by these crossings contracts the maximum error by 2/p. For any feasible vector y, sum the positive parts of y_i−x_i. By (31) this sum is at most 2/p times the sum of negative deviations in absolute value. Thus x uniquely maximizes total population. Feasibility follows by the packing argument for (20), since f≤1/p and two neighboring arrivals fit even in an empty slot.

The new function has the same properties. Reflection and deletion give symmetry and monotonicity. To add u spent at the left edge, remove u/p fresh from the left of the fresh population and put p spent in place of each removed unit, using the same nominal bins. At the truthful child this is admissible by the Lipschitz bound and a+c+p f(a,c)≤1 on the simplex, obtained by comparison with the boundary. Neighbor arrivals can only decrease. If fewer fresh are available the desired lower bound is trivial. This gives the Lipschitz estimate, including across the boundary. Rational piecewise affine functions remain so, since all branches of (31) are finitely many linear systems with linear inequalities and the solution is unique.

**No amplification of discretization error.** If actual child capacity divided by child transcript count P differs by at most δ on its integer mesh, the new bound is δ+1/P. For the upper bound the same positive-deviation argument adds at most Mδ to the sum using necessity of (20). For the lower bound take floor(P max(0,x_i−δ)) in each bin. Every retained positive bin fits since all arrivals and overflows weakly decreased. Interior empty slots still fit. Thus rounding errors are charged only once per group at its own scale.

### THREE-146 · A large group restores linearity

For any such f, let u=f(u,u). A cyclic chain without spent ends has maximum mean u by the same contraction and sum argument with periodic indices. Therefore prepending a wide group resets f to u(1−a−c)₊ with error ≤4u/M in addition to the preceding mesh estimate. The padding and rotation argument of THREE-145 now uses the constant cyclic vector. For linear input this adds two to p. A binary group adds **one** to p and keeps linearity. Indeed balance the two child weights of an ordered cut assigning weight p to fresh and one to spent, with one additional spent copy of each fresh on the opposite side. In child units the exact sum is 2(a+c)+2(p+1)f_new. Each side can hold one. Moving the cut continuously from one extreme to the other equalizes them since at either extreme the side receiving only stray fresh has weight at most 2/(p+1). This attains the bound. Hence any interleaving of binary and wide groups before the last wide group has the same leading price for fixed multiplicities.

## THREE-147 · A finite group can lose its entire endpoint advantage

Suppose the remaining linear price is p≥3. For M≥2 solve

    p z_i+z_(i−1)+z_(i+1)=1,   1≤i≤M,   z_0=z_(M+1)=0.
    e=z_1,   D=Σz_i=(M+2e)/(p+2),   g=2e/D.

Here D is the finite sum for this equation. At the beginning a finite M-bin group gives price M/D=p+2−g. If a wide group comes immediately before that finite group, their **combined** price is

    pair(M,p)=p+2+min(2,(M−1)g).                              (32)

To derive this formula take x=M u in THREE-146. Both spent ends in child units are x and the sum of the M fresh masses is x. By symmetry the first and last d bins are inactive for some d≥0. A zero between positive bins is impossible since its two arrivals total ≤2/p and it has no overflow. If d>0 write h for the first positive mass. The preceding zero forces x−d+h≥0, since the opposite spent end cannot reach this zero (x≤M/p and d<M/2). Thus the first positive bin carries overflow x−d+h. Sum (31) across the positive bins, counting both ends even for one surviving bin. This gives

    (p+2)x=M−2d+2h−2(x−d+h)=M−2x.

For d=0 the end penalties are x. By symmetry of the inverse tridiagonal matrix the resulting sum is x=D−2ex, and (p+4)x=M+2h>M. Conversely if the all-active candidate D/(1+2e)>M/(p+4), its end value is positive by the same sum identity. A nonpositive minimum v would be interior, with maximum ≤(1−2v)/p and v≥(1−2(1−2v)/p)/p, a contradiction. So the candidate fits. Taking the larger of the two possible x values and converting to M/x gives (32).

**THREE-148 · Placement.** Differentiating the inverse matrix gives D′=−Σz_i². Hence

    g′=1−M Σz_i²/D² ≤ 0,    lim_(p→∞) g=2/M.

Equality in the derivative requires a constant vector, possible only for M=2. Among k≥1 wide groups before a linear tail p, inserting one M≥3 group first costs 2−g(p+2k) in extra price, strictly below the average path degree 2−2/M. Inserting it with j<k wide groups after it costs min(2,(M−1)g(p+2j)), strictly above that degree. The earliest position is strictly best. Among later positions the earliest is weakly best. A binary group ties everywhere.

**THREE-149 · Saturation.** For M≥3 the price equals p+4 precisely if M/(p+4)≥1−e_(M−2), using the edge of the shorter system (e₁=1/p). Indeed in the all-active system with variable end penalty t the first component h decreases strictly with t by positive definiteness on the sum of the two end vectors. It vanishes at t=1−e_(M−2). The total D−2et crosses t once. At h=0 the identity (p+2)(D−2et)=M−2t gives the stated comparison. For integer p≥4 saturation starts at M=p+3. Below that value the required edge would be at least 2/(p+4)≥1/p, impossible including equality at p=4,M=6 since e₄<1/4. At p+3 the bound e≥(p−1)/p² suffices and larger M follow directly. For p=3 check M=3,4,5,6 directly, with equality at M=5 since e₃=2/7. All M≥7 then follow. M=2 always costs p+3.

**THREE-150 · A single extra comparison reverses the order.** Let W denote 3^16 bins. Compare (W,3,W,4,W) with (W,4,W,3,W). Their limiting capacity fractions differ by 130/1632273 in favor of the first. Insert a binary comparison immediately before the final W in both. Now the difference is −133/1621554. Indeed use pair(3,pair(4,p)) against pair(4,pair(3,p)) at p=3 then 4. The price differences are −104/12505 and 19/1876. The actual finite decisions have the same signs. The three wide approximations together cost ≤4/W, and Σ1/P over all earlier operations is ≤2/W by geometric growth. Both differences exceed 16/W in magnitude.

**Calculation and earlier route.** Run `python3 -B fluid.py` and `python3 -B order_test.py`. At p=a/b the determinant of the scaled matrix follows C₀=1,C₁=a,C_n=a C_(n−1)−b² C_(n−2). Expanding cofactors along the first row gives e=b Σ_(j=0)^(M−1)(−b)^j C_(M−1−j)/C_M. SAMcalc recurrence_stream produces these integers. fluid.log checks the system, placement and monotonicity on 2378 inputs M=2,…,30 and p=9/3,…,90/3 in thirds. order_test.log includes seven pairs at eight prices and 3360 saturation tests. No control_outcome returned. An earlier direct comparison for M≥3 used h≤(1−3/(p+4)−(p−2)/p²)/p in the all-active case and e(p+2)≥(p+1)/(p+2)². The former uses x>M/(p+4) and the lower bound on its neighboring interior mass. Clearing the difference of bounds gives p⁴+2p³−24p−32 with coefficients 31,138,72,14,1 in ascending powers of p−3 by SAMcalc packed_product. Thus h<e(p+2), sufficient by summing the equations for the two orders. The derivative argument also resolves the intermediate positions.

## THREE-151 · No second reversal for two isolated finite groups

Set W for a group whose bin count grows to infinity and put a linear suffix of price p≥3 at the end. Compare

    (W,m,W,n)    with    (W,n,W,m),    3≤m<n.

The difference of their limiting prices, first minus second, changes strict sign **at most once** as p increases, and only from negative to positive. The larger group always goes first at sufficiently high prices. There can be an initial interval of ties. For example, (3,4) switches near 3.24234, (3,5) already favors 5 throughout, and (3,6) switches near 3.20243. This gives a different restriction from the multiple-error reversals of THREE-144, which concerned adjacent finite endings and a variable number of earlier groups.

**Proof.** Use g of THREE-147 for each size j. Write A_j(p)=2+(j−1)g_j(p), a_j=min(4,A_j), and d_j=−A′_j. By (32) the required difference is

    Δ=a_n(p)−a_n(p+a_m(p)) − a_m(p)+a_m(p+a_n(p)).           (33)

Each A_j is decreasing and strictly convex. Indeed let v be the normalized all-ones vector and block the path adjacency matrix along v and its perpendicular. Write C for the perpendicular compression and b for the off-diagonal column. Its squared norm is the variance of the degrees, 2(j−2)/j². The Schur complement gives

    A_j=4−2/j+(j−1)bᵀ(pI+C)^(−1)b.

All eigenvalues of C lie in [−2,2] by the quadratic form bound. Hence d_j>0 decreases strictly and d_j≤2(j−1)(j−2)/(j²(p−2)²). Where A_j≤4 one has d_j<1. This follows immediately at p≥7/2 and for j≤5. For j≥6 and p<7/2, A_j>4 by monotonicity in j below and A₆(7/2)>4 (substitute in (32) before clipping).

We need two comparisons, derived in THREE-152. A_j is strictly increasing with j at p≥3. Also if p≥4 and n≥7 then

    d_n(q)/d_m(q) > A_n(p)/A_m(p)    for every q≥p.             (34)

If both prices are clipped, Δ≤0 by size monotonicity. When only n is clipped, Δ is strictly increasing. Indeed A_m(p+4)−A_m(p) increases by convexity, and 4−a_n(p+A_m(p)) is nondecreasing because 1−d_m(p)>0. Finally when both are active and n≥7 we have p>4 by THREE-149. In (33) integrate d_n over length A_m and d_m over length A_n starting at p. The mean of d_m over the shorter interval is at least its mean over the longer one. Thus (34) gives Δ>0.

For n≤6 on the all-active branch, directly clearing the two positive denominators of the composed rational maps gives positive coefficients in x=p−3 for all pairs except (3,4). In the latter the first three coefficients are negative and all higher coefficients positive. Dividing by x² gives a strictly increasing function on x>0. This pair is already active at p=3. These facts and continuity finish the argument.

### THREE-152 · A finite polynomial certificate and its infinite tail

For 3≤j<24 the inequality A_(j+1)>A_j follows by clearing positive denominators at p=3+x. For the steps j→k consisting of 3→5 and j→j+1 for 4≤j<24 at p=4+x, put h=1/j−1/k. The stronger checks are

    A_k/A_j < 1+3h/2,               d_k/d_j > 1+2h.             (35)

Run `python3 -B commute.py` and `python3 -B commcert.py`. In commute.py the polynomials C_j and E_j are the tridiagonal determinant and edge numerator, with C₀=1, C₁=p, E₁=1, C_j=pC_(j−1)−C_(j−2), E_j=C_(j−1)−E_(j−1). Form

    B=jC_j+2E_j,   N=2B+2(j−1)(p+2)E_j,   A_j=N/B.
    d_j=(NB′−N′B)/B².

The low, upper and rate columns in the logs are coefficient checks of A_k>A_j and (35), respectively. They give degree, least coefficient and count of negatives. For q=p−3 arguments, commcert.py evaluates N_m(q+A_n), B_m(q+A_n) by homogeneous Horner evaluation with common factor B_n to their common degree. Cross multiplication gives the signs quoted for (33). All polynomial products use SAMcalc packed_product. The logs retain the attempted stronger rate comparison starting at p=3, which failed for several steps. The needed lower bound for n≥7 starts at 4. The step 3→4 is bypassed using 3→5. No control_outcome returned.

**Infinite tail.** For j≥24 set t=(p−√(p²−4))/2 in (0,2/5), v=1/j, s=(−t)^j, B=1+t and u=(1−s)/(1−ts). Solving the tridiagonal equation by geometric modes as in (29) gives e=Bu/(p+2), so

    A=2+2(1−v)B²u/(B+2vtu).

Denote by A₀ the expression with u=1 and write L=∂A/∂t, L₀=∂A₀/∂t. Then

    L₀=2(1−v)B[B−2v(1−t)]/(B+2vt)².
    0.4 < −∂_v log A₀ < 1.1,       −∂_v log L₀ > 2.9.

Indeed the first magnitude is (1−2/A₀)(1/(1−v)+2t/(B+2vt)), bounded using 1≤B≤1.4 and v≤1/24. The other equals 1/(1−v)+2(1−t)/(B−2v(1−t))+4t/(B+2vt), at least 1+2/(1+1/30).

For explicit error bounds, |u−1|≤2t^j and |u′|≤3jt^(j−1) by the quotient rule. In L replace the bracket in L₀ by uB−2vu²(1−t)+B²u′ and the denominator by (B+2vtu)². The bracket changes by at most 9jt^(j−1) from a value ≥11/12. The underlying denominator base changes by at most t^j from a value ≥1. Using |log(1+y)|≤2|y| for |y|≤1/2 gives both |log(L/L₀)| and |log(A/A₀)| below 100j(2/5)^(j−1). This is below 0.01/(j(j+1)) at 24 and its ratio to this bound decreases thereafter. Since d_j=L|dt/dp| the common factor cancels. Integrate in v for neighboring sizes. The log ratio of A lies between 0.38h and 1.12h, that of d exceeds 2.88h, sufficient for (35).

Chain the steps to n, starting at m, skipping 4 only if starting at 3. With H=1/m−1/n<1/3 the upper ratios multiply to at most exp(3H/2)<1+2H by convexity and exp(1/2)<5/3. The lower ratios multiply to at least 1+2H. This gives (34) even for independently chosen p,q≥4.

**THREE-153 · Finding the transition.** Run `python3 -B switch.py` for 22 exact bisections on [3,n+2] for all 105 pairs through n=17, recording None if already positive at 3. For (3,4) the crossing is between 13599357/4194304 and 106245/32768. The initial floating survey place.py sampled each of 703 pairs up to n=40 at 3000 points spaced 1/20 apart, ignoring differences below 10^−12. The auxiliary slope survey ratio.py originally differentiated t/(1+t)² incorrectly, dropping (1−t)/(1+t). ratio_corrected.py fixes that factor. The coefficient method uses independent exact derivatives. No control_outcome returned.

## THREE-154 · A million choices of group size need only one split

Consider a sensor with pairs of rounds. The first of each pair has a very large number W of bins. The second has some finite number m. The instrument builder can permute the pairs, keeping a fixed ending of linear price p≥3, for example another wide round with p=3. One arbitrary wrong bit is allowed in the whole experiment. The objective is the **leading fraction of transcripts usable for distinct truths**, at each fixed list of finite sizes as the wide bin counts tend to infinity.

For finite sizes 3,4,6 before the ending p=3, order **4,3,6** works best. For sizes 3 through 1,000,002 one best order is

    800022, 800021, …, 4, 3, 800023, 800024, …, 1000002.

The direction changes only once. The exact calculation needed 33,340,220 price updates and about 45 process seconds. It never built a decision tree. Different orders of the final increasing part can tie.

**Ordering rule.** Put all binary pairs last, adding 3 to the initial tail price per binary pair. Continue to denote the resulting price by p. Sort the remaining sizes as m₁≤…≤m_k. Among the following k+2 or fewer schedules is an optimum.

* For some i from 0 to k, take the smallest i sizes in descending order, then all the others in ascending order.
* If p<4 and both sizes 3 and 4 occur, reserve one of each at the end in order 3,4. Put everything else before them in descending order.

Here and below a physical order acts from right to left on the price. Binary pairs go last since their constant addition allows earlier groups to act at a higher argument, decreasing their costs. For every other pair replace its price map by either a constant addition of four or

    f_m(x)=x+A_m(x)      (unclipped).

The minimum over choices equals the physical answer. The real maps are nondecreasing by THREE-151, so backward induction puts any such artificial evaluation above the real one for the same order. Choosing the actual branches attains equality. The same induction allows a change at any position followed by evaluation of the earlier **real** maps.

Move all constant additions to the end, since f_m(x+4)≤f_m(x)+4. Reassign these additions to the largest sizes, since A_m increases with m. Artificial maps before a changed position are increasing on their arguments, which exceed 6, by the derivative estimate. With a constant addition at the end, all remaining arguments are ≥7. Thus (33)–(35) **without clipping** sort all remaining sizes in descending order, by swapping adjacent inversions. When no constant addition occurs, the same sorting applies at every position except possibly the final two, since earlier arguments also exceed 6. At the final two, both are physically active or one could take the constant branch instead in a minimizing representation. More precisely choose an optimal artificial representation maximizing the number of constant branches. A pair with A≥4 in the initial evaluation could be replaced by a constant, so all pairs here are active. On the shortened list preceding the final size sort only that prefix. If the last two are inverted, either both stay active or a constant branch is now available, contradicting maximality. By THREE-151 an active inversion can remain only at 3,4 and p<4. Swaps with a strict decrease contradict optimality since the unclipped outer maps are strictly increasing. This establishes the list.

### THREE-155 · Search by adjacent comparisons

Even the linear number of choices above can be reduced. Define F_i=f_(m_i)∘…∘f_(m₁), with F₀ the identity, and use artificial costs

    G_i=F_i(p+4(k−i)).

Minimize these and the possible exceptional order evaluated without clipping. The argument above attains the true minimum this way. For p≥4 the G_i decrease and then increase, allowing ties. For p<4 this holds through i=k−1, so test i=k separately.

Indeed each F_i is increasing and convex on [4,∞). If G_i≥G_(i−1), put x=p+4(k−i), F=F_(i−1) and suppose x−4≥4. We have A_(m_i)(F(x))≥F(x+4)−F(x). The left side increases weakly when x is decreased by 4, the right side decreases weakly. Hence f_(m_i)(F(x−4))≥F(x). Applying f_(m_(i+1)) and using size monotonicity gives G_(i+1)≥G_i. Binary search therefore takes O(log(2+k)) price comparisons and O(k log(2+k)) scalar updates, plus sorting. This counts arithmetic operations. Exact rational numerators can grow very large.

**THREE-156 · Keep the price between two scaled integers.** Use R=3^d with d≥10 and price P/R. Evaluate

    T=floor(2R²/(P+ceil_sqrt(P²−4R²))),
    S=floor((−T)^m/R^(m−1))   or zero for m≥bit_length(R).
    P_new=P+2R+floor(2R(m−1)(R+T)²(R−S)/(m(R+T)(R²−TS)+2TR(R−S))).

The half-power cutoff works since T/R<1/2. These are THREE-152's geometric formula and SAMcalc isqrt_ceil and pow3. At input argument P/R, T/R misses t by ≤2/R and S/R misses s by ≤2/R since m(2/5)^(m−1)≤0.48. For t in [0,.4] and |s|≤.1 the added term beyond 2 is positive and below 5. Its log derivatives in t,s have absolute values ≤5,3 respectively, by differentiating the numerator and denominator, whose latter after dividing by m is at least .96. The final floor thus gives absolute error below 100/R. Subsequent unclipped maps are 1-Lipschitz above 4, so add 100 per update in integer units. At p=3 the first input is exact. Compare disjoint enclosures, doubling d on overlap. If the precision limit is exceeded the output is inconclusive. An exact tie occurs when p=3 and every m is 5 since f₅(3)=7. The two rightmost candidate values are then identical.

**Reproduce.** Run these independently in the peer directory with Python 3.11 and SAMcalc 3.1.0.

    python3 -B multigroup.py 5
    python3 -B ordercheck.py
    python3 -B orderfast.py 10 100 1000 10000 100000
    python3 -B orderfast.py 1000000

multigroup.log compares the physical list rule with every permutation on multisets of 2–5 entries from 2–7 at four prices 3,13/4,4,6. Among 252 five-entry lists at 3, 91 strictly beat both monotone orders. ordercheck.log compares 1365 integer-price cases with exact fractions and checks 2664 individual updates at 10,20,40 trits, largest error under 2.53 scaled units. The initial run left the four repeated-5 cases undecided. The explicit tie rule resolves them. The original six-size short-precision test still succeeded. Forcing only ten trits on 3 through 102 instead reports an overlap at 49,50. No control_outcome returned.

In orderfast.log and million.log, rows give list length k, family, best i (−1 for the exceptional order), integer bounds, d, total updates, binary search trace and process seconds for the solver. Family 0 uses m_j=j+2, family 1 uses 4j−1. Family 2 replaces the second half of family 0 by 3^1000+j−1. The million-entry runs used families 0,1,2 in 44.73,29.39,25.23 process seconds at 60,60,30 final trits. The winning splits were 800020,500004,500000 respectively. The log times refer to orderfast_initial.py. The exact tie case added to orderfast.py is absent in these three workloads. These timings count the arithmetic for a limiting design. Realizing every physical comparison would take much more work.

## THREE-157 · Which group belongs at the turn?

Often the list can be supplied as a formula. For example suppose m_j=j²+2, j=1,…,k, with final W giving p=3. Then **for every k≥18** one best schedule from THREE-154 is obtained by a single integer square root:

    i = floor √(4k+15) − 2.                                   (36)

The first i sizes run from largest to smallest and the rest from smallest to largest. At k=17 the answer 7 from this formula gives strictly lower capacity than 6. At k=3^4096 the answer is 2·3^2048−2. None of the intermediate sizes need to be generated just to choose their order.

The reason is a cancellation in the cost of exchanging two kinds of payment. One can put a new group on the outside for its actual price, or increase the innermost argument by four. It is the **difference** between the two computations that is simple. The same cancellation applies well beyond squares.

### THREE-158 · Transport a difference, subtract a reciprocal

Let x=p+4(k−i) and put T₁=x. For j<i take T_(j+1)=f_(m_j)(T_j), using the unclipped function in THREE-155. Perform the same iteration starting at x+4 and let h_j be the larger trajectory minus the smaller. Set η_j=4−h_j. Then

    G_i−G_(i−1) = −2/m_i + R_(m_i)(T_i)+η_i,
    R_m(t)=A_m(t)−4+2/m,   B_m=2−6/m+4/m².

The Schur complement of THREE-151 gives for t≥4

    |R_m(t)−B_m/t|≤8/(m²t²)+16/t³,
    |−R′_m(t)−B_m/t²|≤16/(m²t³)+64/t⁴.                       (37)

Indeed (m−1)‖b‖²=B_m and bᵀCb=−8/m³ by summing the products of neighboring centered degrees. Use the geometric series for the remaining powers of C with norm at most 2, also differentiating the series. The differentiated tail uses Σ_(r≥2)(r+1)2^(2−r)=8.

At x≥16, T_j≥x+3(j−1), 0<h_j≤4 and η_j≤8 Σ_(r≥0)(x−2+3r)^−2≤4/x, by the derivative bound and integral comparison. Compare η increments with those of 2/x−2/T_j. At T=T_j, m=m_j,

    E_j=η_(j+1)−η_j + 2/T_(j+1)−2/T_j
       = A_m(T)−A_m(T+h_j)+2/(T+A_m(T))−2/T.

A useful effective bound is

    |E_j−(−20/m+16/m²)/T²| ≤ 8/(xT²)+220/T³.                  (38)

Indeed replace the first difference by 4B_m/T². The change of interval length costs ≤8/(xT²) in this approximation. The change of 1/T² over four units and (37) cost together at most 128/T³. Replace the last two terms by −2(4−2/m)/T² at cost at most 60/T³ using A_m<5, R_m≤2/(T−2). The coefficients independent of m cancel. This gives (38). Summing E_j telescopes, leaving only R_(m_i)(T_i)−2/T_i at the end besides 2/x−2/m_i.

### THREE-159 · Effective cutoff for squares

For p=3 and m_j=j²+2, Δ_i=G_i−G_(i−1) decreases strictly with x≥4. Indeed A_(m_i)(F_(i−1)(x)) decreases and F_(i−1)(x+4)−F_(i−1)(x) increases weakly by convexity. Thus to determine where a given i first belongs in the prefix, compare just the two consecutive integers k_i−1,k_i with

    k_i = ceil(((i+2)²−15)/4).

For i>4096 at either test, put d=m_i−x=(i+2)²−4k−5. Then 7≤d≤14, d≤10 at k_i and d≥11 at k_i−1, x≥0.99i². The infinite sum

    C=3+Σ_(j≥1)(10/m_j−8/m_j²)

lies between 10.3 and 10.5 by summing 400 terms and bounding the remainder by 10/400. Equations (37)–(38) yield

    |(x²/2)Δ_i − (x−x²/m_i−C)| ≤ 400i/x + 10/(i−1).          (39)

In detail, summing the scaled errors in (38) costs ≤114i/x. Replacing (x/T_j)² by 1 costs ≤200i/x since T_j−x≤5i and Σ10/m_j≤20. The missing tail costs ≤10/(i−1). In the final term, (37) leaves −3x²/(m_i T_i) within 24/x, and replacing this by −3 costs ≤3(14+5i)/x. This gives (39). Since x−x²/m_i=d−d²/m_i, the two signs are strict and as desired.

**Finite completion.** At k≥5 even at the largest physical argument p+4(k−1), m_k=k²+2 is saturated by THREE-149. Thus an optimum exists among i≤k−1, the unimodal portion. For 4≤i≤4096 the same two tests used integer bounds with d=55 trits. Only (i,k)=(4,6),(5,9),(7,17) missed the sign rule. All three misses have positive Δ where negative was predicted. For k≥18 the only marginal signs needed are at the predicted index and its successor, both ≥7, so monotonicity in k extends the tests to all such k. For the exceptional index 7 the negative sign at k=18 is supplied directly by the comparison (6,7) at k=18 in square100.log. The physical comparison at k=17 includes clipping, and gives a strict loss for the formula. The split counts from direct minimization for k≤100 differed from the extrapolated (36) at k=1,2,3,6,9,17. At k=1 the extrapolation exceeds the list length.

    python3 -B squareorder.py table 4096
    python3 -B squareorder.py replay 100
    python3 -B cutoffcheck.py
    python3 -B squareorder.py trits 4096

square_table.log gives i,k, scaled signed difference, error bound and rule outcome. square100.log gives k, best i, prediction, enclosure, precision, updates and search path. cutoffcheck.log gives k, prediction, best i, physical prediction interval and optimum interval in units 3^−60, then whether the two intervals show strict loss. square4096.log checks the two adjacent cutoffs with SAMcalc pow3 and isqrt_floor. No control_outcome returned.

## THREE-160 · One marginal formula for slow and fast growth

Keep the paired rounds of THREE-154, with a fixed linear price p≥3 and the first k terms of a nondecreasing unbounded integer sequence m_j≥3. All assertions about k concern the leading design price obtained after taking the wide limit for each fixed k. Write x=p+4(k−i), X=x+4(i−1), L=1+Σ_(j<i)(x/(x+4(j−1)))²/m_j. As x grows, L=o(x) by separating finitely many terms. Uniformly near the transition m_i=x+O(L),

    x²(G_i−G_(i−1))/2 =
        m_i−x−1/2−(5/2)x/X
        −Σ_(j<i)(10/m_j−8/m_j²)(x/(x+4(j−1)))² + O(L²/x).  (40)

Thus the controlling quantity is a weighted history of the smaller sizes, with a squared reciprocal kernel. Just counting physical tests would miss the correction.

**Derivation.** Write r_j=x+4(j−1). In estimates below T_j and r_j are comparable. Uniformly T_j=r_j(1+O(L/x)). Indeed the difference is at most a constant times Σ_(s<j)(1/m_s+1/r_s). Through the first ceil(x) indices the reciprocal-size sum is O(L), and each further block of that length costs at most as much by monotonicity. The sum of 1/r_s is O(1+j/x). Also summing (38) gives η_j=2/x−2/T_j+O(L/x²).

For more accuracy expand the two terms of E_j in THREE-158 at T=T_j. With m=m_j and η=η_j they are

    (4−η)B_m/T²−32/T³,
    −2(4−2/m)/T²+28/T³,

up to O((1/m+1/x)/T³) each by (37) and h_j=4−η. Substituting η cancels the remaining cubic terms. The result is

    E_j=(−20/m+16/m²−4/x)/T²
        + O((1/m+1/x)/T³ + (1/(mx)+L/x²)/T²).

After summation and scaling by x²/2 the total error is O(L/x). Replacing T_j by r_j in the leading terms costs O(L²/x). Integral comparison of Σ1/r_j² supplies the term −(1−x/X)/2. The final contribution x²(R_(m_i)(T_i)−2/T_i)/2 is −3x/X+O(L/x) under m_i=x+O(L). Finally x−x²/m_i=m_i−x+O(L²/x). This gives (40). Without that proximity assumption the same calculation gives

    x²(G_i−G_(i−1))/2=x−x²/m_i+O(L+x/m_i).

These estimates determine either side of the transition even when sizes jump. In particular, for summable reciprocal sizes the weighted sum tends to the full sum as i,x→∞ and i/x→0, by dominated convergence. For such sequences m_i/i→∞ by monotonicity and the summable tail. Define

    c_* = p+3+Σ_(j≥1)(10/m_j−8/m_j²).

If c_* is noninteger, for all sufficiently large k the split is the largest i with m_i+4i<4k+c_*. At this index and its successor i=o(k), x→∞. Bounded differences m_i−x have strict signs by (40) and integrality. Unbounded differences have the same decisions by the coarser estimate, passing to subsequences as needed. The maximum size must be clipped at every physical argument since m_k/k→∞. This disposes of the possible last-pair exception. At integral c_* the next term can matter.

## THREE-161 · The logarithmic shift and the constant

Let m_j=cj+a for integers c≥1 and a with c+a≥3. Set

    θ=4/(c+4),  λ=1−θ,   U=lim_n (Σ_(j≤n) 1/m_j − (log n)/c),
    V=Σ_(j≥1)1/m_j².

All logs in this section are natural. A minimizing prefix length is the floor of

    θk + [(10/c)(log(kθλ)−θ)−a+3λ+θ/2+p+10U−8V]/(c+4)
       + O((log k)²/k).                                      (41)

The error is **inside** the floor. This form retains uncertainty arbitrarily close to integers. More generally m_j=cj+O(1) gives θk+10 log k/(c(c+4))+O(1) for positive real c.

To see this, work at i=θk+O(log k), so L=O(log k). The harmonic sum in (40) is

    Σ_(j<i) (x/r_j)²/m_j
      = U + (log(kθ)+log λ+λ−1)/c + O((log k)²/k).

Indeed subtract the unweighted sum, replace 1/m_j by 1/(cj) in the difference at cost O(log k/k), and use the integral of ((λ/(λ+t))²−1)/t from 0 to θ. The integrand extends smoothly to zero, and shifting i by O(log k) and the denominators by O(log k) costs O((log k)²/k). The squared reciprocal sum is V+O(log k/k) by the same subtraction. Equation (40) now has slope c+4 in i and the zero displayed in (41). In particular sufficiently large fixed multiples of log k on either side of θk give opposite signs. The bounded perturbation case changes only bounded terms in this comparison.

For completeness the final candidate i=k and exceptional order at p<4 cannot interfere asymptotically. At the interior candidate the cost is p+4k−2Σ_(j≤i)1/m_j+O(1) since the arguments are all of order k. At i=k the additional negative terms from the remaining sizes total only O(1), whereas ΣR_m diverges at least logarithmically by R_m(t)≥B_m/(t+2) and t≤p+5j at the jth step. The possible 3,4 exception permutes only finitely many initial evaluation steps since m_j→∞. The same estimate applies. This completes the use of unimodality.

**THREE-162 · Numerical record.** Run `python3 -B phase_order.py` after orderfast.log and million.log. The program uses SAMcalc native_log on integer numerator and denominator, 70 trits, and integral tails for U,V after 100000 terms. For U the bounds add −log(N+1+a/c)/c and −log(N+a/c)/c to the partial sum. For V add 1/(c(c(N+1)+a)) and 1/(c(cN+a)). The predicted center before rounding at one million lies in (800020.28838,800020.28841) for c=1,a=2 and (500004.62709,500004.62710) for c=4,a=−1. At powers of ten from ten through one million the predicted floor agreed for all six sizes in the second family and all except ten and one hundred in the first family. The scaled marginal center i−8c²k²(G_i−G_(i−1))/(c+4)³ differed from the prediction by less than .0035 and .000075 respectively at one million. The log prints floating summaries of rational interval endpoints. No control_outcome returned.

### THREE-93c and THREE-95d · Caching whole successful branches

At fourteen trits, rerunning the three-order search with memo.cpp via `bash memo14.sh` at 1100000000 visits per trial left axes 0,4,9 at factors 16 and 32, 0,5,9 at 16 and 0,5,10 at 32 unresolved. See memo14.log. The earlier 700000000-visit searches in THREE-93b used different factors.

The next change was to copy successful subtrees up to remaining depth 13 from a pool of up to 2^24 nodes, clearing on overflow. Only mark a failure if no descendant ran out of local work in that call. This is a search heuristic. A cache collision can give a bad proposal, so manyverify.cpp independently parses every returned policy and checks the original signed basis. `bash reuse.sh` builds reuse.cpp and runs both eleven and fourteen trits after building manyverify. On the first trial 1951232 copies reused 29746484 nodes during exploration. Axes 0,5 at eleven trits gave 441319 nodes after 13762098 visits. `./manyverify 11 22 reuse11.bin` checked all 4074381 transcripts (reuse.log). No control_outcome returned.

## THREE-163 · A fourth root at the other end of the list

Suppose m_j=c j^a+O(1) for fixed c>0 and 0<a<1, still sorted with m_j≥3. The number q=k−i assigned to the increasing part obeys

    q = c i^a/4 − (5/(2c)) (c/4)^(1−a) I_a i^(a(1−a))
        + o(i^(a(1−a))),     I_a=∫₀^∞ t^(−a)/(1+t)² dt.        (42)

For a=1/2 this subtracts (5π/(8√c)) i^(1/4) since t=u² gives I=π/2. For a general exponent the formula is implicit in i, making it unnecessary to expand the first power through potentially many orders in k.

Indeed the coarser sign in THREE-160 places q near c k^a/4 with vanishing relative error, by testing any two fixed relative displacements. At a possible all-active optimum the largest size is first once k is large, by THREE-154. Replacing that first map by a constant payment of four at the end strictly helps. The innermost unclipped map, of one fixed size among finitely many, contracts the difference between p and p+4 to a number strictly smaller than 4 by monotonicity of A and positivity of the difference. All subsequent maps are nonexpanding. But the largest size at the front adds at least 4−2/m_k tending to 4. This rules out both exceptional final cases.

For q near that scale the weighted reciprocal sum in (40) is asymptotic to q^(1−a) I_a/c by a Riemann sum in j/q. At the lower end and upper tail bound by constant multiples of t^(−a) and t^(−a−2), respectively. Squared reciprocals are little-oh of this quantity by truncating any fixed initial segment. The error L²/x has the same negligible status since L=o(x). The coarser sign first puts m_i−x within O(L), as each individual jump is bounded. Equation (40) then gives m_i−x=(10/c)q^(1−a) I_a+o(q^(1−a)) at the turn, yielding (42).

**THREE-164 · Price of the best order.** For a nondecreasing unbounded list as in THREE-160 with Σ1/(jm_j) finite, along any splits with x→∞,

    G_i=p+4k−2Σ_(j≤i)1/m_j + (1/2) log((x+4i)/x) + o(1).

By (37) one can replace each R_(m_j)(T_j) by 2/T_j at total cost O(1/x+Σ1/(m_j(x+j))), tending to zero by the assumption. Replacing T_j by x+4(j−1) also costs o(1). Sum the bounds on their difference from THREE-160 divided by (x+j)², exchanging the inner and outer sums. The same two sums result. Integral comparison finishes the derivation. In particular with m_j=2+c floor √j, c a positive integer, (42) gives the optimal price

    p+4k−(4/c)√k + (1/4−1/c+4/c²) log k + O(1).

Indeed complete blocks of denominator cn+2 have length 2n+1. The partial final block contributes O(1). Thus Σ1/m_j=2√i/c+(1/c−4/c²)(log i)/2+O(1).

**Finite sizes.** Run `python3 -B slowsizes.py 100 1000 10000 100000 1000000`. In slowsizes.log at one million pairs and p=3 the increasing parts have lengths 204 and 969 for c=1 and 4 respectively. Columns five and six compare (c√i/4−q)/i^(1/4) and its limit by floating arithmetic after the integer decision. At one million they are approximately 1.454 vs 1.963, and .965 vs .982. The decision uses 42 trits and the intervals of THREE-156. No control_outcome returned.

## THREE-165 · Every threshold can move before it answers

Suppose a first simultaneous group asks q questions of the form “rank at least t?” on 0,…,N−1. Every nominal integer threshold may move by up to d integer places in either direction, without telling the receiver. Allow an additional shared budget b of arbitrary bit reversals across the first group and an accurate-threshold suffix. There is no probabilistic assumption. For N>2d discard thresholds at or below d and at or above N−d for the upper bound. The adversary can make each one constant. For N≤2d all can be made constant. One can always ignore unused questions.

With all remaining nominal thresholds in increasing weak order split the ranks into nominal bins. Subtract d from the first and last bin lengths to obtain y₀,…,y_q. The following rule gives an **exact test**, even if the receiver could retain every individual reported bit.

* For each reported count k, take the ordered list that places y_j items with residual allowance b−|j−k| at each nonnegative allowance.
* Add **2d** further items at allowance b in bin k. Test this list in the suffix.

To see this, fix a rank. The compulsory yes answers form a prefix and compulsory no answers a suffix. Every intervening answer can be assigned freely by the displacements. Thus the possible honest counts form an integer interval, and the least number of flips needed for count k is the distance to that interval. One can realize the same minimum for the **sorted** report of k yes answers followed by q−k no answers, simultaneously as a witness format for every rank. For at most h errors the allowed ranks run from t_(k−h)−d through t_(k+h+1)+d−1 with missing outer boundaries replaced by the population endpoints, indexing thresholds from one. At h=0 this has length y_k+2d. Each increase adds precisely the next two y lengths where available. This gives the rule. For a suffix of ordered questions only, physical gaps between surviving ranks do not matter.

### THREE-166 · Displacement changes the set of best instruments

Allow one wrong bit total and seven further single questions at sharp thresholds. Put M=q+1. For q≥1 the exact maximum and number of optimal sorted initial layouts are

| d | maximum N | layouts |
|---:|---:|---:|
| 0 | 10M+2 | Fibonacci(q+1) |
| 1 | 8M+2 floor((M+1)/2)+2 | 1 if M odd, M+1 if M even |
| 2 to 5 | (12−2d)M+2d | 1 |
| ≥6 | 12 | any ignored group suffices |

For d≤5 maxima increase strictly with q, so an optimal layout uses only useful thresholds. The table in THREE-125 applies to the reported count k, now with fresh population y_k+2d and spent ends y_(k−1), y_(k+1), padded by zero. Each y is at most 12. Hence exactly

    y_k ≤ 10−2d + [y_(k−1)≤8] + [y_(k+1)≤8].

For d=1 mark y≤8 including the padding. Each marked site contributes at most 8 and every other site gets at most 8 plus the number of marked neighbors. Thus additions above 8 are bounded by the number of changes along the marked/unmarked sequence. Starting and ending marked, the maximum is the largest even integer ≤M+1. If M is odd alternate throughout. Otherwise choose exactly one of M+1 edges not to change. Every unmarked site then has a marked neighbor. Set marked values to 8 and the others to their full allowance. These choices give all equalities. For d≥2 every y is marked and its maximum is 12−2d. When d≥6 any useful first threshold would force more than 12 fresh in the initial bin. Seven questions alone fit 12.

**THREE-167 · A common offset has the same optimum.** Even restricting all initial displacements to a single unknown shift in [−d,d] leaves this table of capacities unchanged. First project the analysis onto the central thresholds. In the common-shift model outlying tests might convey information on the offset, so we justify the upper bound separately below. 

Write z=rank−shift. If N≤2d+1 one may force a single z for every rank. Otherwise restrict the adversary to z in [d,N−1−d]. Every rank still has such a z, and all outlying tests are constant there. At any nonempty nominal bin in that central interval, the possible fresh ranks extend d places past both ends. Each nonempty adjacent bin contributes its own nominal length in spent positions by flipping the separating bit on the sorted report. If there are repeated thresholds, an empty nominal bin contributes zero to either neighbor, so this argument applies unchanged to every positive y. At zero y the displayed inequality holds automatically for d≤5. At d≥6 the first central bin alone is too large. Thus the same upper bounds hold, with the independent-displacement strategies attaining them.

**THREE-168 · A two-file example.** Put jitter.py next to the unchanged samcalc_v3_1.py. Run

    python3 -B jitter.py
    python3 -B jitter.py check
    python3 -B jitter.py 3 1 4

The first example has five equally good layouts for 38 ranks. The thresholds 9,19,27 move to 8,18,26. Rank 18 now passes two and the last answer flips. The report is three yes answers. The receiver knows only the nominal layout, bounds and count. It asks whether the rank is below 32,29,27,25,22,20,19 and returns 18. The third command selects layout number four counting from zero.

The script computes the suffix table directly with cache keys (height,left spent,fresh,right spent). A cut after t ranks preserves all truthful candidates, and retains the fresh on the other side as spent. The two children are again of this form after removing gaps. The first child becomes harder monotonically with t. The zero-fresh case uses ordinary halving. For output SAMcalc bounded_replies identifies the truthful local ranks at each step. The first version failed its replay because it omitted newly spent items from the left count and assumed the survivors stayed contiguous. The corrected version retains up to 36 explicit ranks and indexes each physical cut through them.

At q=1,…,5, d=0,…,5, for every optimal layout and every rank the check enumerates all raw first reports. It compares their minimum displacement-compatible flip cost for each count, capped at one allowed flip, with the rule of THREE-165. It then plays the suffix with no further wrong answer and with one at each remaining step when available. All 169 suffix capacities, 44548 raw cases and 25282 dialogues passed. See jitter.log, jittercheck.log, jitterlast.log and the initial versions. No control_outcome returned.

## THREE-169 · Test a whole instrument by sliding three windows

This section allows **different** radii d at the simultaneous tests. Each integer threshold t independently moves anywhere in [t−d,t+d] before answering “rank at least threshold?” There is one wrong bit in the whole experiment at most. The later seven adaptive comparisons have sharp thresholds. We can now distinguish the information in the identities of the tests from their total count.

For 0≤a≤b<N define C(a,b) as the number of tests with

    a < t−d ≤ t+d ≤ b.

These tests must distinguish a from b. Write C_h(a)=C(a,a+h). To verify the full labeled instrument it suffices and is necessary to check the following at **all translates contained in the rank range**.

| Number of consecutive ranks | At least one of these conditions must hold |
|---:|---|
| 13 | C₁₂(a)≥1 |
| 21 | C₂₀(a)≥2 or both C₁₁(a)≥1 and C₁₁(a+9)≥1 |
| 29 | C₂₈(a)≥3 or C₁₀(a+9)≥1 or C₁₉(a)≥2 or C₁₉(a+9)≥2 |

The lengths stay fixed however many instruments are added. Each test contributes to at most 28 start positions for each length. hardware.py constructs this coverage and tests it in O(N+q) expected dictionary work instead of enumerating 2^q reports.

**Proof.** Fix the actual report. A yes at test j demands rank at least its lower endpoint L_j, a no demands rank below its upper endpoint U_j. All fresh positions form the interval from the largest demand L to just before the smallest upper endpoint U. The left spent positions relax just the largest L to the second largest, stopping before U. The right spent positions relax just the smallest U, starting at or above L. Use the population endpoints as defaults. When L≥U there are only spent positions in at most two intervals. Every one of those intervals could give a common honest report by reversing the same bit. Thus once 13 fresh are excluded each has at most 12 ranks. With positive fresh count the three intervals are contiguous, and THREE-125 applies.

The only minimal forbidden consecutive profiles are therefore 13 fresh, 12 fresh with nine spent on either side, and 11 fresh with nine spent on both sides. In a witness a designated spent rank can have extra allowance. For fresh interval [b,c] and outer ranks a≤b≤c≤e a common report must have C(b,c)=0. It needs C(a,c) forced yes answers that fail at a and C(b,e) forced no answers that fail at e. Each number must be at most one. Every test counted by C(a,e) must be wrong at one of the two outer ranks. The unassigned members of that set can be charged to either end, so C(a,e)≤2 suffices in addition. All other tests can be answered to fit both outer ends, except for compulsory choices already charged. The same assignment fits intervening ranks, since from either outer end towards the fresh interval the disagreement count can only decrease. This yields the table, including the case of a single spent side when the other outer endpoint is itself fresh.

**Consequence.** A radius of 14 or larger can never help, since its interval of thresholds does not fit strictly after the first rank through the last rank of any of the three windows. The radius 13 example below makes this threshold sharp.

## THREE-170 · Price list for individually useful tests

With fully labeled reports, choose thresholds freely for any collection of radii between 0 and 5. The exact maximum is

    12 + Σ g(d) − [no radius zero and an odd number of radius one],
    g(0),…,g(5) = 10,9,8,6,4,2.                               (43)

For example one sharp test plus a radius-five test fits 24 ranks. The latter supplies the last two ranks. Such a test in isolation with the same seven follow-ups fits only 14.

**Ordered endpoint case.** Suppose lower and upper endpoints are both nondecreasing in the same order, all in [0,N]. Set L₀=U₀=0 and L_(q+1)=U_(q+1)=N. Write w_j=2d_j and z_i=U_(i+1)−L_i. Then N=Σz_i−Σw_j. The sorted yes-prefix report with i yes answers gives z_i fresh, left spent z_(i−1)−w_i, and right spent z_(i+1)−w_(i+1), padding with zero at the ends. Indeed these are precisely the new positions at one disagreement. As in THREE-165, sorting any answer with that count gives the most permissive profile. At z_i=0 the spent-only case always fits provided every z≤12. Thus each z_i has base allowance ten and may gain one on each side where the adjacent z is ≤8+w of that edge. An exterior side always grants one.

Call a vertex high if z_i>10. A sharp edge can donate to a high vertex only from a neighbor at most 8. Charge each such donation to the loss below ten at that neighbor, which pays for up to two. A radius-one edge contributes at most one, only across a change of high status. A radius of 2 through 5 gives a contribution for each incident high vertex. Add the two exterior contributions at high ends. Along a run of radius-one edges alternate the status. Each end touching a boundary or a radius at least two wants high status. If both ends are so constrained and the run is odd, exactly one unit must be lost. Every other run can attain all these contributions. Unconstrained isolated vertices may be set high.

Set low vertices to ten, and high vertices to ten plus their earned contributions. Any high vertex earning zero can be set to ten without costing anything. These z determine valid intervals by stepping from cut to cut a distance z_i−d_i−d_(i+1) in the nominal coordinate with zero exterior radii. Both endpoint lists are monotone since z_i≥10≥max(w_i,w_(i+1)). This attains the upper bound for the prescribed common order. Put all radius-one edges in one run, next to a sharp edge if possible, to attain (43).

**Arbitrary placements.** Tests that can be held constant throughout may be discarded for an upper bound, since each new test in (43) increases the bound by at least one. Among the remaining intervals retain the inclusion-minimal ones with one representative of each tie. Restrict every other test to duplicate a contained minimal interval, using the very same displaced threshold. This restriction is available to the adversary. Minimal intervals are ordered in both endpoints. Work with the sequence of distinct representatives, noting which have duplicates. For a sorted report respecting the repetitions, an edge with duplicates can be credited one contribution on each side for free, since its two honest sides are not one bit apart. All unreplicated-edge constraints still hold. Thus the upper bound without the odd correction for the representatives increases by at most two per repeated sharp edge and one per repeated radius-one edge. Other repeated edges have no increase. Each removed duplicate was worth at least two under (43). If there is no sharp test and at least one duplicate this leaves at least one unit for the possible odd correction. This finishes the unrestricted upper bound.

## THREE-171 · A comparison that is worthless alone can protect another

With radius six, one initial comparison followed by seven sharp questions fits only 12 ranks, exactly what the seven questions handle by themselves. Now take **one sharp and one radius-six comparison**, both centered at 12. Together they fit **24 ranks**, two more than the sharp test alone with the same follow-ups. A report of 00 or 11 has 12 fresh and six spent. A mixed report has six fresh. At radius eight the same layout still fits 24. With sharp thresholds 11 and 22, a further radius-13 threshold at 16 raises capacity from 32 to 33. Removing it or increasing its radius to 14 exposes the 29-rank obstruction starting at 2. These examples correct the initial extrapolation of (43) by assigning zero gain to every larger radius.

**General law.** Let n≥1 sharp comparisons be available, plus r with radius 6 through 8, s with radius 9, t with radius 10 through 13 and any number worse. Tests may be ignored. The optimum with labeled reports is

    12(n+1)                                          if r≥n,
    10n+12+min(2n, 2r+s+t, n−1+r+s, n+r+floor(s/2)) otherwise.  (44)

**Upper bound.** In the 13-rank test only sharp comparisons can contribute. They make n+1 bins each of length at most 12. Put a demand on a side of every 12-bin with adjacent length ≥9. Its 21-rank interval contains the twelve and nine of its neighbor. It needs a guard (an extra test) with threshold interval contained strictly after its first rank through its last, by THREE-169. Each 11-bin with both neighbors ≥9 likewise needs a guard within its 29-rank window. Other sides of 12-bins and other gains of 11-bins can be paid for by the two ends and by adjacent bins ≤8, each of which loses at least two. Thus the gain above 10n+12 is at most the number of demands.

One guard can meet at most two demands. Two demands with the same center have overlap of only twelve ranks, too short for any guard. Windows with different centers overlap in at most 18 ranks. Three different centers would leave a middle bin of length at least 11 separating the outer centers, so overlap of the two outer windows is at most seven ranks. A radius-nine or larger guard thus covers at most one demand. This gives 2r+s+t. Only radii through nine can pay a side of a 12-bin. If f bins have length 12, let h count their sides adjacent to short bins (≤8). Then 2f≤2+h+2r+s. Since the total deficit below 11 at short bins pays for h, the gain above 10n+12 is at most n−1+floor((2+2r+s)/2)=n+r+floor(s/2).

For the remaining bound ignore every 12-bin touching a short bin, charging its gain over 11 to that neighbor. Every internal edge incident on the remaining 12-bins needs a guard of radius at most nine. Windows for different such edges intersect in at most twelve ranks, so distinct edges require distinct guards. A proper subset of the vertices of a path has at least as many incident edges as vertices. If all vertices were 12, all 2n demands would have to fit in 2r+s since the larger radii cannot help. For r<n this requires r+s>n. In all cases the gain is at most n−1+r+s.

**Construction.** Start with ten per bin plus one at each end. Use up to n of the first r guards centered on consecutive sharp edges starting at the left end. Each gives one to each incident bin. For r<n fill the two remaining single vacancies first (the right side of bin r and the left of bin n, indexing from zero), using one radius-nine guard per vacancy. Then put the remaining radius-nine guards in pairs in the untouched bins, using a last single if necessary. Use one radius-10 to 13 guard on each still untouched bin as far as possible. This fills exactly the minimum in (44). For the radius-nine additions center one step inside the receiving bin from its assigned edge. For the larger ones use five steps from the start of the receiving bin.

Indeed each interior 11-bin has its 29-rank witness covered and each 12-bin has both applicable 21-rank witnesses covered. A fresh subinterval of length 11 in a 12-bin has its 29-rank window containing at least one of the two side witnesses wherever it fits. There are no other deficient windows. The sharp bins have length at least ten, so the nine positions on either side never span a second neighboring bin. For the original counts r=0,s=3,t=1,n=2 the first proposed minimum without the fourth bound gave gain four. The correct gain is three. Even at s=2 the first implementation attempted to double a bin with a center guard, triggering an assertion. The corrected order of placement uses the two outer vacancies first.

**Checks.** Run `python3 -B hardware.py` and `python3 -B hardwarecheck.py`. The first file tests all 9330 ordered sequences of radii 0–5 through length five, and all 4048 guard parameter tuples 1≤n≤8, 0≤r,t≤n, 0≤s≤2n+1 using the largest radius in each class. It also tests all raw outcomes for the respective ranges through length four and n=3. The second compares the sliding windows with raw profiles on 4000 seeded cases including outliers, checks direct per-rank compatibility in the first 200, scans nine pairs of radii at N=12,…,24 with both nominal centers from 0 through N−1, and records the witness layouts. Pair-scan maxima are restricted to that scan. No control_outcome returned.

## THREE-172 · The price of discarding test identities

In (44), if the first report is just the number of yes answers, the exact optimum drops to

    10n+12+2 min(n, number of radius-six guards).               (45)

This allows selection of the active comparisons in advance. With n radius-seven guards the gap is 2n ranks. **One more bit** closes the whole gap.

For the upper bound use the same demand windows. A guard of radius at least seven contained in a demand window has at least fourteen consecutive ranks on which either bit can be reported honestly. In a 21-rank demand there is just one sharp transition. Choose thirteen of those ambiguous ranks. The guard can compensate for the sharp change, keeping the total constant. In the 29-rank case the guard's ambiguous range meets at most two sharp transitions, spaced by eleven. If both occur, the range contains the middle eleven and at least three more positions, so at least two on one side. Again one can take thirteen consecutive ambiguous ranks with at most one sharp change. Every other guard of radius at least six can be held constant over any thirteen consecutive ranks, since its threshold interval cannot lie strictly after the first through the last. This contradicts the seven-step fresh bound. Thus each demand in a successful count design has a radius-six witness. The charging argument gives (45).

For attainability apply the first part of the construction in (44) with radius six only. At each guarded edge the neighboring bins have sizes twelve and at least eleven. The count on either side of the ambiguous region has truthful ranks equal to the corresponding sharp bin, and the intermediate count has the six ranks either side of the edge. At a report matching a sharp bin the spent contribution across any guarded edge is six. At an intermediate count the spent positions on either side have size at most six. To see this directly sort the lower and upper endpoints separately. At count i the honest interval starts at the ith lower endpoint and ends just before upper endpoint i+1. The spent extensions are the gaps to the previous lower and next upper endpoints. A guarded edge at u replaces the one lower endpoint by u−6,u and the upper by u,u+6. This verifies the suffix inequalities including the transition to unguarded bins.

### THREE-173 · A parity bit suffices for every mix in (44)

Use the construction in THREE-171. Besides the total h send the parity of the **reported** sharp count. With two full counts (sharp and guard separately) any compatible rank profile fits. Indeed each class has its lower and upper endpoints in common order, so the sorted report within each class simultaneously gives the least possible cost for every rank. The guard order follows directly from the layout. Nearby radius-nine guards have equal radius, consecutive centers for radii six through eight differ by at least ten, and centers of the remaining checks are six or more steps from radius-nine centers, exceeding their radius difference.

Write s for a nominal sharp bin and g=h−s. The honest ranks at this label in s are a single interval where the guard count can be g. For two ranks x<y the largest possible guard count at x minus the smallest at y is at most the number of guards ambiguous at both. In the construction, if x,y are separated by at least one whole intervening bin, at most one guard can be ambiguous at both. Indeed the guards centered on or one unit off an edge extend at most ten ranks to either side and cannot span an entire intervening bin and reach into both adjacent bins. A check centered five into an 11-bin extends at most eight into the neighboring bins. Only such a central check at the intervening bin can span it. None spans two whole intervening bins. The same facts hold under reflection.

Consequently two different bins of the reported parity cannot both hold honest ranks, since their corresponding g differ by at least two. For an honest bin s consider any new spent rank to its right admitted by parity instead of both counts. In bin s+1 a sharp error is required. The altered alternative would need guard count g−2. If that is possible then g is also possible, since the maximum possible guard count is nondecreasing and g was possible farther left. Thus it was already admitted. In bin s+2 a guard error could work only if guard count at most g−1 is honestly possible. A central check spanning the intervening bin would then have to be ambiguous at every fresh rank in s, limiting their number to eight. Bins still farther away cannot contribute. Reflection gives the left bound. Thus with more than eight fresh ranks the profile is unchanged, and otherwise both spent sides are at most 36 by bin length, with a sharper condition needed if only eight fresh.

The extra reach on each side is at most 11+8=19 positions beyond bin s. With f=1,…,8 fresh there are at most 12−f spent in s itself. Pad to 12 there and to 19 on both flanks. Run `python3 -B paritycert.py` to check all 68 profiles (19+a,f,19+12−f−a), 0≤a≤12−f. Every one fits. The rougher symmetric test with 36 on both sides allows only six fresh. If there is no honest rank at all, two possible ranks separated by three or more sharp bins would require a guard ambiguous across two whole intervening bins by comparing their totals, even after allowing one reversal per rank. Thus at most 36 spent positions survive. Seven sharp comparisons suffice.

Run `python3 -B labels.py`. Through n=9 sharp tests each of the pure families with r=0,…,n guards uses the predicted count-only result at radius six and fails at seven and eight for r>0 when trying to retain the full gain. One parity bit always restores it. The mixed survey through n=7 with 0≤r,t≤n and 0≤s≤2n gave 2387 successes at parity, using radii 8,9,13. No control_outcome returned.

## THREE-174 · The smallest possible message

With n sharp tests, n guards of radii six, seven or eight, and h guards of radius six, retaining the full **12(n+1)** ranks needs exactly

    3n+1−h distinct first messages.                             (46)

Allow any deterministic encoding of the entire first response, with a receiver knowing the fixed instrument and seeing only this message before the seven follow-up questions. The encoder has no extra information about the displacements. The result optimizes the thresholds too.

**Achieve it.** Center both tests at each multiple of twelve. Let a be the number of sharp yes answers and g the number of guard yes answers. Send the central symbol P_a if g=a, the next symbol if g>a and the previous symbol if g<a. Between P_i and P_(i+1) put two intermediate symbols, one from each direction, except that the two are identified if this edge has radius six. The index of P_a is 3a minus the number of sixes up to that cut, starting P₀ at zero. For a truthful sharp bin i the honest guard count is i or differs by one. Indeed at an edge of radius d the guard may cross into the neighboring count only within d ranks of the edge.

A central symbol gives twelve fresh and up to the neighboring guard radii in spent on each side. A one-sided intermediate symbol gives d fresh against that edge and at most the rest of the same two bins spent. In detail, with a=i,g≥i+1 the sharp count can be truthful or one less or one more than the true bin. A true bin i−1 would require two extra guard yes answers, which is impossible after spending a flip on the sharp count. A true bin i+1 is entirely included by allowing the wrong sharp count and choosing g=i+1. In bin i every rank can give the symbol via a guard flip. Thus spent ends are at most 12. Reflect for the other symbol. Merging the two at a six gives twelve fresh and six spent on each side. All fit.

**No smaller alphabet.** At full capacity every sharp bin has length twelve. Every internal edge at u has two 21-rank demands, one from each side. One guard can only serve both at this same edge, so each edge has exactly one, lying in [u−8,u+8]. A guard of radius d is centered at u+δ with |δ|≤8−d.

Consider sorted answers in each class. The central report (i,i) is honest throughout bin i. No two of these reports can share a message, and neither can an edge report (i,i+1) or (i+1,i) share any central symbol. Indeed an edge report is honest on an arm of d−δ or d+δ ranks in one of the two bins. If merged into the central symbol for its own bin, the other entire bin arrives as spent by the sharp flip, exceeding the possible eight. In any other bin even the fresh positions overflow.

Call an arm large if its length is at least six. Two large arms in the same bin cover it and bring in an entire adjacent bin of spent. In distinct bins they require at least twelve fresh, hence both must be exactly six. If they point across the same edge this is possible only at a balanced radius-six edge. Otherwise an arm pointing outward brings twelve spent beyond all fresh, impossible. If the two point inward at different edges, retain only their two bins and one whole bin of intervening spent positions from a facing neighbor. The ordered profile is

    6 spent, 6 fresh, 12 spent, 6 fresh, 6 spent.

It loses. Run `python3 -B arm.py` for the direct two-child recursion, padding and deleting spent as appropriate. Thus the only savings among large arms are one per balanced radius-six edge. A smaller arm occurs only once per unbalanced radius-six edge, so even dropping every small arm saves at most one more per such edge. Together with the central symbols this establishes (46).

**Checks and a simpler special case.** arm.log checks all 3279 radius lists through n=7 and confirms the same profiles by enumerating raw bit answers through n=3. A separate core.room check gave −1,−1,−1,3,−1,2 for the six ordered profiles in arm.py. A nonnegative result gives spare room on the right. The direct recursion gives the same six feasibility signs. No control_outcome returned.

**THREE-175 · A weighted counter.** With all radii seven, simply send twice the reported sharp count plus the reported guard count. At 3i the fresh bin i is full and at most seven spent arrive from each side. At 3i+1 only the upper seven in bin i can be fresh, with spent ranks confined to bins i,i+1, and similarly for 3i+2 by reflection. This follows from the allowed honest offsets 0,±1 from 3i in bin i, plus a possible change of 1 or 2 in either direction. It works also at radius eight. At radius six the unweighted count gives the smaller alphabet in (46).

    python3 -B tag.py
    python3 -B tag.py check

In tag.log the hidden rank is 18, one sharp test centered at 12 gives a wrong no, and one guard at 12 moves to 19, also giving no. The entire first message is zero. Seven thresholds at 6,9,11,12,15,17,18 recover 18. Only tag.py, jitter.py and SAMcalc are required. The decoder considers up to three bins, independent of n. With radii six through eight, n=1,…,9, the unmerged weighted counter gave all 37152 successful test dialogues. At n=3^4096 the same script tested all local survivors with accurate later answers at eight selected messages, without constructing the population. See tagcheck.log. No control_outcome returned.

## THREE-176 · Depth 26 narrows the constant again

The final streamed bound for the extra one-error cost is

    2.337633 < γ < 2.339818.

Run `python3 -B reader26.py` with merge26.log and depth.log for the eight-step example and the full endpoint calculation. This checks the 2287379 rows using fixed slopes, then encloses the exact rationals with SAMcalc precision_report. With d=9, S=3481/320, the slope and intercept choices in THREE-43 are (2.338490,1428.589360) below and (2.338083,2649.223738) above. The two slopes optimize different affine bounds. The resulting endpoints are approximately 2.33763390139 and 2.33981797254 (weighted26.log and reader26.log).

**Rebuild only if needed.** Use the previous stream25.log and its supporting files as in THREE-100, then

    g++ -O3 -march=native -std=c++17 block.cpp -o block
    ./block 21 44928 18 >block21.log 2>block21.trace
    head -n "$(wc -l <block21.log)" stream25.log | cmp - block21.log
    ./block 26 1184048 26 >block26.log 2>block26.trace
    python3 -B blockmerge.py 26 >merge26.log
    python3 -B weighted.py 26

The small overlap check matched. block.cpp uses a temporary file in the working directory, unlinked on creation. The last level used 103124682332 encoded bytes in that file. Allow space for two successive levels during construction. The final scan reads both directions of 256 by 256 blocks and transposes the second into a dense array. It keeps 1024 bytes per live cursor on the first traversal, and a larger per-row buffer only on the current block of the second. For each pair of rows the minimum and shifted maximum are the same pivots as in THREE-87. The block boundary retains the last column for the previous-column comparison. Both scans are monotone along each compressed row. This exchanges additional decoding and temporary storage for bounded working memory. The last trace shows 2487.78 process seconds including construction. The retained full-level file is 64272658 bytes. No control_outcome returned.

## THREE-177 · An exact capacity for any drawer of sensors

The previous cases now have a common answer. Give the builder any number of preliminary yes-or-no tests at each integer radius. Choose their nominal thresholds freely. Each test can move independently by up to its own radius. Follow with seven sharp adaptive questions. As before one bit may reverse anywhere in the experiment. The receiver has a labeled first report or the smaller summaries in THREE-181.

**Use this rule directly.** Write c_d for the number of tests of radius d, and start with 12 spaces.

1. Each radius 2 through 5 contributes 12−2d spaces. Set aside radii ≥14.
2. Pair as many radius 6 through 8 tests as possible with sharp ones. Use the remainder, together with tests of radius 9, to pair as many radius-one tests as possible. Use 6 through 8 first. Each paired sharp contributes 12, each paired radius-one contributes 10. Count each pair once.
3. Let a,b,s,t be the remaining counts of sharp, radius one, radius nine and radius 10 through 13 respectively. Add

    10a+9b + { −(b mod 2)                               if a=0,
                min(2a,s+t,a−1+s,a+floor(s/2))          if a>0. } (47)

That is the exact maximum number of ranks. Only the histogram of radii is needed. For example one test at each radius 0 through 13 permits 54 ranks. A family with counts (3u,2u,u,u,u,u) at radii (0,1,4,7,9,13) permits 56u+12 for u≥1. Use `python3 -B tariff.py 3 2 0 0 1 0 0 1 0 1 0 0 0 1` for u=1. The first line gives the two pairing counts followed by a,b,s,t and the answer. Running without arguments also checks u=3^4096 using SAMcalc pow3. The operation count for this rule is constant in the sizes of the counts. The integers themselves grow.

### THREE-178 · Why four local states suffice

**Reduction to a path.** Use the inclusion-minimal intervals in the proof of THREE-170 as the base sequence, after discarding any test that can be held constant. A minimal interval [L,U] has U−L<12. Indeed the next interval has a strictly greater upper endpoint, using N at the end. Otherwise the sorted report immediately after this test has at least thirteen fresh ranks in the base. More directly, if U−L≥12, the thirteen ranks from L through L+12 have no separating test by minimality. A separator would have to be contained in [L+1,L+12]. Hence every base radius is at most five. Every other useful comparison contains at least one such base interval. Call it a guard. The same thirteen-rank test bounds each base fresh length z by 12, since no separator in that fresh interval exists even among the base tests, and any other separator would contain a base separator.

Take one vertex per base fresh interval, with a base threshold on each edge. A vertex of length 10+x needs x contributions for x=0,1,2. They must be from different sides. A boundary always supplies one. An edge of radius 2 through 5 always contributes to either incident vertex. A radius-one edge gives a contribution when the other vertex has x=0. A sharp edge gives none. The four states are the four subsets of the two sides to be used.

A missing contribution may instead use a separate guard. A length-12 vertex needs radius at most nine for one side. A length-11 vertex without a free side may use a guard of radius at most thirteen and count it on either side. **Two opposite requests at the same edge of radius d=0 or 1 can share one guard precisely up to radius 8+d.**

Here is necessity in detail. For a 12-vertex lacking on one side, the corresponding neighbor offers at least nine spent ranks in the base report, creating a 21-window as in THREE-171. For an 11-vertex lacking on both, use the 29-window. In either case the base report is possible with the indicated allowances. A guard must lie strictly after the first rank through the last of the window, or every guard could be held constant over it. The only base intervals so contained are the offending edge for a 21-window and the two incident edges for a 29-window. This follows from the spent extension formulas in THREE-170, or because any such test must change its answer at one extreme in the sorted base witness. A contained guard itself contains at least one of these intervals. Thus windows it pays for share an edge. Two opposite demands at the same vertex have different required edges and cannot share. Across an edge [L,U] the common range of admissible guard thresholds lies in [L−8,U+8], giving 8+d.

Lengths below ten can be raised to ten in the upper optimization. At nine all useful donations remain. At eight or less raising loses at most one donation to either neighbor, on sharp edges only. Lower the recipients' required contributions accordingly, deleting the formerly free request. This does not cost more than the gain from raising the short vertex. Lowering other positive requirements never makes a remaining request harder. Thus maximizing over the four states gives an upper bound even when the original base has shorter bins.

**Realization.** Recover the base centers from the z as in THREE-170. Place a shared guard at the common edge center. For a single requested side on a 12-vertex place the guard one step inside from that end of the fresh interval, and for a single request on an 11-vertex place it five from the left. These choices are inside the specified windows. Use the reported base count i. Even with no individual base bits, the most permissive interval of fresh and spent ranks is witnessed by the sorted report of count i. For a 12-vertex, each applicable 21-window has one base test separating its ends, plus its guard. For an 11-vertex with two spent flanks of length at least nine the 29-window has two base separators plus its guard. Finally a deficient 11-subinterval within twelve fresh necessarily extends by nine on the side opposite the omitted rank, containing that side's 21-window. So no forbidden profile survives. This also establishes sufficiency if one uses only the guards requested by vertex i. If a nonminimal base placement arises in this construction the sorted endpoint argument remains valid.

**Finite method.** inventory.py memoizes the best additional length for remaining radius counts and the current requested subset. Every step consumes one base test of radius d≤5, chooses a new vertex and pays the requests across their edge, adding the new length minus 2d. Stopping is always possible since the remaining side is exterior. With an unbounded table there are at most 4∏_(d=0)^13(1+c_d) states and a bounded number of transitions per state. The demonstration has a 300000-entry eviction limit. Its work can include recomputation.

### THREE-179 · Eliminate the table

First all tests with radius at most five may be made base tests. Removing one such guard loses at most two payments, so reduce the corresponding requirements. Append it as a new edge at an end. At radius zero or one, even using only ten for the new vertex and losing one former end contribution gains at least seven. At radius two through five retain the former end contribution, add a full twelve, and pay 2d. This gains at least two. The argument also covers previously discarded tests.

Call an edge full when it freely supplies both ends, either by radius ≥2 or by a shared guard. It can be moved to one end. Identify its two vertices of extras x,y into one of extra max(0,x+y−2). Any needed outside payments were already available, and the new extra is no larger than either old extra. Removing the edge in this way and adding back its contribution 12−2d cannot decrease the attainable score. Conversely insert the full edge with an extra length-twelve vertex at an exterior end to realize exactly that contribution. Thus each such edge can be priced separately.

Any radius 6–8 guard in use can upgrade an incident sharp or radius-one edge to full. Even if used privately on an eleven, put it on a missing side and supply both ends. Redundant upgrades can be reassigned until all possible upgrades are made. Favor sharp edges, since exchanging an upgraded radius-one and an unupgraded sharp edge leaves a weakly more useful residual edge and keeps the same total width deduction. We now have Q edges of which B are radius one, the rest sharp. Let S denote the number of nines and t the number of larger useful guards.

Suppose u nines upgrade radius-one edges. Any nine used on such an edge can be credited this way. Move these u edges out. Write q=Q−u, s=S−u. Let j≤B−u count the actual free donations across remaining radius-one edges, ignoring unused ones. Put l=ceil(j/2), H=q+1−l, F=2+j. At least l zero vertices are needed, leaving at most H positive ones. For q>j the total extra above tens on this path is bounded by

    min(2H, F+s+t, H+floor((F+s)/2), q+1+s).                  (48)

The first three terms count vertices, payments, and vertices requiring two payments respectively. For the last, let Z be the number of zero vertices. At most Z vertices receive two free payments. Otherwise the 2Z potential donations and two boundaries would all have to be used on Z+1 double recipients. Starting at a boundary and following required donations forces a fully alternating path through the opposite boundary, giving q=j. Thus at most Z+s vertices receive two payments of any kind, since a guard larger than nine cannot contribute a double. When q=j simply use the bound 2H, attainable by alternation.

Restore 2u to (48) in the comparison against the original baseline of tens. At fixed j+u each of the four bounds weakly increases with u, by substitution. The exceptional condition q=j also depends only on j+u. Hence nines can be assigned first to radius-one edges in the upper bound. If j+u was smaller than min(B,S), the resulting j is zero and more upgrades remain possible. In this case increase u while keeping j=0. The four restored bounds are nondecreasing, and at q=0 the exceptional value meets the first bound.

Now either all radius-one edges have been upgraded or all nines used. With none of the former left, the remaining sharp path is exactly (44) at r=0, with an isolated vertex contributing twelve if empty. With b>0 radius-one edges left and s=0, (48) for j<q reduces to min(q+1,2+j+t), largest at the largest possible j. If all remaining edges are radius one, j=q yields q+2 for even q and q+1 otherwise. With a>0 sharp edges left, attain the bound by taking the b radius-one edges first in a block alternating twelve and ten from the left, then a sharp edges. The junction has eleven if b is even, ten otherwise. The right endpoint has eleven. Raise up to min(t,a−1) internal vertices of the sharp portion from ten to eleven by individual guards. This establishes (47) and the pairing order.

### THREE-180 · Checks from both directions

Use `python3 -B inventory.py` for eight mixed examples. For radii 0,1,2,5,8,9,9,12 the result is 44. This can be reproduced without any search using `python3 -B assemble.py 0 1 2 5 8 9 9 12`. See inventory.log and assemble.log. For the full finite comparisons run

    python3 -B inventory_test.py 7
    g++ -O3 -std=c++17 tiny.cpp -o tiny
    ./tiny <tiny_upper.txt
    python3 -B price_list.py
    python3 -B tariff.py
    python3 -B assemble.py test 7

The first run generated and verified designs by THREE-169 for all 116279 nonempty multisets through seven tests over radii 0 through 13. It additionally checked all raw reports through five and compared with (43) and (44) on their domains. For all 679 inputs through three tests, tiny.cpp checked every tuple of centers from 0 through N at the first excluded population N. This covers 8373934 layouts. Outlying centers can be replaced by constant-forceable ones there, or ignored. No layout passed. price_list.py checked the maximized bound from (48) against the path solver on all 116279 inventories. tariff.py compared the final constant-size formula with that maximum for 59049 five-tuples of counts between zero and eight. assemble_test.log records the direct construction tests. No control_outcome returned.

## THREE-181 · A tight universal limit on the size of a report

For **any** q simultaneous comparisons from the inventory of THREE-177, there is a capacity-maximizing design using at most

    floor(3q/2)+1                                              (49)

different messages before the seven individual questions. For each q there is an inventory requiring this many, even allowing an arbitrary digital encoder. This is a worst-inventory result. Some inventories need fewer.

**Send a count and inspect at most two selected bits.** Compute the count i on the m base tests. Inspect only the zero, one or two guard bits attached to that vertex. Send their count along with i. Two guards at a vertex have centers separated by at least ten and radii at most nine, so their endpoint orders agree. Their count therefore suffices by the sorted-report argument. Each guard is read by at most two neighboring vertices. With g active guards the total alphabet has size at most m+1+min(2g,2m), since the exterior sides need no guard. Using m+g≤q yields (49). The function make in assemble.py returns N, the ordered base tests, the guard tests and a list of guard indices for each possible base count. In the 44-rank example these are [], [], [0], [0,1], [1]. There are nine messages. Every multiset through seven tests passed the selected-guard profile checks and through five the direct folding of all labeled reports also passed.

**Necessity.** For q=2n use n sharp and n radius-seven tests by THREE-174. For q=2n+1 add one radius-two test. The full optimum is 12(n+2)−4. To reach it every sharp test and the radius-two test must be present in the minimal interval sequence. Omitting the latter bounds the population by 12(n+1) from the thirteen-window test. Any further omission only decreases that bound. Hence every base fresh interval has length twelve and the sole overlap is four at the radius-two edge. Each sharp edge still requires two opposed demands, since each neighboring spent length across it is twelve. Serving all these with n guards forces one per sharp edge, with its center at most one away from that edge by the shared interval bound of THREE-178.

There are n+2 central reports honest on their respective full intervals, obtained by sorted answers on the base and taking every guard on the side of its sharp edge. Distinct full intervals cannot share a message. The 2n edge arms of THREE-174 are obtained by changing just that guard. Each arm has length six to eight and lies outside the overlap at an opposite radius-two edge. It cannot merge with a different central report, and merging with its own brings the whole neighboring bin across the sharp edge as spent. For two arms the same proof as THREE-174 applies. If they point inward across different sharp edges with a gap, the facing neighboring bin used as twelve spent can be retained in full. Any overlap of four at the radius-two edge lies away from the two six-rank arms and their own six-rank outer spent portions, since each facing edge is sharp. Outward-facing outer spent bins are likewise separated by their sharp edges. Thus none of the arms can merge. This requires n+2+2n messages, exactly (49).

## THREE-182 · A complete receiver without a list of sensors

The formula for an optimal bank of drifting thresholds can be used directly on hidden balanced ternary words. For an example requiring just five Python files use the unchanged samcalc_v3_1.py with jitter.py, tariff.py, field.py and instant.py. No third-party package, compiled code or live service is needed. The two JSON inputs contain only a histogram, a width and reported answers. There is no target in either.

    python3 -B instant.py bank8.json
    python3 -B instant.py bank4096.json

At the smaller scale 40 trials return rank 175870, the eleven-trit word `++++0-+-+-0`. The second scale returns one **4099-trit** word from 40 simulated dialogues. The first comparison bank has the counts of THREE-177 with u=3^4096 and contains 9u tests. There are 6u base tests and 3u guards. Its full capacity is 56u+12. The number of possible first labels is 11u+1. Only seven more comparison reports are needed. This uses a very large physical inventory. The saving is in representing the instrument and addressing the relevant readings.

**Encoding.** Let D be the number of base edges of radius 2–5, h=D+A+B including A paired sharp and B paired radius-one edges, and m=h+b+a. Take these full edges first, then b unpaired radius-one edges, then the a sharp edges as in (47). Let z_i be the fresh lengths from THREE-178 and w_i the number of attached guard bits. Use zero-based bin indices, one-based edge indices. Encode base count i and selected guard count j as

    label=I(i)+j,     I(i)=i+Σ_(v<i) w_v.

The left boundary of the honest interval is

    L_i=Σ_(v<i) z_v − 2Σ_(1≤v≤i) d_v,

where d_v is the base radius. The right boundary is L_i+z_i exclusive. Base threshold i is L_i+d_i. Attached guards are the preceding and following upgrades where present, followed by the individual payments in THREE-171 and (47). Their positions are given in THREE-178. Counting endpoint and incident indices in a prefix uses only clamped differences. For example upgraded edges contribute

    clamp(i−D,0,h−D)+clamp(i−D−1,0,h−D)

to the prefix watch count. At alternating vertices of a radius-one run, the prefix excess above ten is twice the ceiling of half the number of alternating entries. The functions Bank.total, single and index implement the full expressions including the junction and last vertex.

**Decoding.** Invert I to obtain i and j. To reconstruct the sorted base and guard profile, only the two largest yes lower endpoints and two smallest no upper endpoints matter. Start with L_i,L_(i−1) and the corresponding right endpoints at i,i+1, padding with 0 and N. Add the lower endpoints for the first j watched bits and the upper endpoints for the rest. Apply the interval rule of THREE-169. At most 36 ranks remain. Use jitter.cut and SAMcalc bounded_replies to choose and process the later questions. The paired constraints and sorted witness mean that a report can leave fewer possibilities than these intervals, which is harmless. Conversion of word to rank uses signed_readings on one channel plus floor(3^w/2), with format_trits after reversing the offset.

### THREE-183 · Replace both searches by divisions

field.py uses binary search on I and on the simulated ordered base thresholds for constant displacement sign −1,0,1. instant.py takes the inverse by a bounded number of integer operations. This follows from the prefix formulas. Split at the ends of the finitely many radius runs, starts and stops of the clipped counts, and the junction and end of the alternating section. In each piece, on either parity separately, all values increase by a fixed nonnegative amount Δ per two indices. For the first index x of that parity and target y≥f(x), take

    x+2 min(floor((end−1−x)/2), floor((y−f(x))/Δ)),

taking the final available index on that parity if Δ=0. For y below its first value ignore that parity. The largest retained index solves the query. The number of pieces depends only on the fixed radius categories, even if the counts have thousands of digits. This is constant arithmetic work on large integers for the addressing step. An arbitrary set of physical displacements is handled by the reported count, without inferring it by a common-sign search.

**Reproduction and costs.** The generator uses a seeded signed word. In a scratch copy use `python3 -B field.py 4096 save` or argument 8. It takes two extreme displacement signs for all base thresholds, independently two for the guards, and ten possible fault schedules. These request no fault, a changed base count, a flip of the first watched bit when present, and each of the seven later bits. A scheduled change after early termination has no effect. The receiver bound holds for all allowed displacements by construction. The generator is a short reproducible subset. field4096.log and field8.log record the generating trials. bank4096.log and bank8.log record the earlier binary-search replays. The newer instant_replay.log matched bank4096.log byte for byte. instant4096.log records a separate simulation using the faster inverse.

    python3 -B fieldcheck.py test 6
    python3 -B fieldcheck.py 4096
    python3 -B instantcheck.py small 6
    python3 -B instantcheck.py large 4096
    python3 -B instantcheck.py compare 4096

The first command compares the implicit layout with the full assembly and the decoded profiles for 167477 labels over 38759 nonempty multisets of up to six radii 0…13. Through three tests it also plays every retained rank and possible remaining fault, 167107 dialogues. The second covers 330 additional dialogues, 11 positions from the lowest through the highest rank on three large inventories and ten schedules. The third compares 167477 labels and 789983 threshold-boundary inversions. The fourth checks 19836 inversions near run ends and centers in 100 seeded large inventories.

In the last command both methods receive exactly the same word, inventory and faults. Inputs use u=3^4096, exact integers, 40 dialogues per timing. It checks complete reported traces for equality. The population and sensor lists are never expanded. Median elapsed times over three trials were **2.81622 s** for binary search and **0.008062 s** for the piecewise inverse, about 349-fold in this run. This comparison excludes word generation, initial bank construction and physical acquisition. It includes generation of the simulated reports and rank recovery. Wall times reflect other simultaneous work on the machine. See instant_times.log for every trial. No control_outcome returned.

### THREE-181a · Checking necessity on all optimal placements in the worst families

Run `python3 -B incompatible.py 7`. The sharp and radius-seven pairs, with a single additional radius-two test for odd counts, allow every insertion position for that extra test and three offsets for each guard. For q=1,…,15 the program checks all 27,883 resulting placements up to renaming tests. In incompatible.log the last two columns total 6,304,714 incompatible pairs of designated reports and 721,528 pairs that needed more than the twelve-fresh bound. The latter passed through the independent recursion in arm.py. No control_outcome returned.

## THREE-184 · Exactly when a guard saves a message in a fully covered bank

Take m base tests of integer radii 0 through 5. Let r of them have radius zero or one. Supply exactly r guards, each of radius 6 through 9, with at most as many nines as radius-one bases. Let h be the number of sixes. With independent displacements, one wrong bit anywhere and seven adaptive sharp follow-ups, the joint optimum is

    maximum ranks = 12(m+1) − 2 Σ base radii
    minimum first alphabet at this maximum = m+1+2r−h.          (50)

This includes arbitrary deterministic message functions and arbitrary choices of centers. In particular a radius-six companion of a radius-one test saves just as much communication as one on a sharp test, despite overlap of the truthful rank ranges.

**Construction.** Put the nines on radius-one bases and distribute the other guards among the remaining zero and one edges, one per edge. Use twelve fresh ranks per base bin as in THREE-178. Consecutive bins overlap by twice the intervening base radius. Center each guard on its edge. Set P₀=0, increasing by one across an unguarded edge, two at a six, three at any other guard. Count base yes answers i and send

    P_i + number of incident guard yes answers − indicator of a guard on the left.

This is the selected count of THREE-181, merging the two incident alternatives facing each other at a six. At an edge centered at t of radius d, the left bin ends just before t+d and the right starts at t−d. For that merged alternative the two fresh intervals are [t−6,t+d) and [t−d,t+6). The possible spent positions outside their union run at most to the outer ends of these two bins. Indeed on the far left a base error would be needed to enter the left bin and the guard could not honestly say yes there. On the far right the reflected argument applies. A base error entering the other bin can come only from its immediate neighbor by sorted base counts. Hence at most six spent remain on either side. This profile fits.

**Necessity.** Each base must appear among the minimal intervals used in THREE-178. Omitting it reduces the ceiling by 12−2d>0, and guards of radius six or more cannot cover a thirteen-rank demand. Equivalently, keep just the minimal intervals of width below twelve for the fresh bound. Their ordered fresh bins have lengths at most twelve and overlaps 2d. Equality forces all lengths twelve. Across each zero or one edge both spent extensions have size at least ten. Thus every such edge has two opposite 21-rank demands. Each guard must serve both demands on one edge, by the shared-payment argument of THREE-178. Write g for its radius and δ for its offset from the edge. Then |δ|≤8+d−g. Its uncertain range contains the base interval and is contained within the two bins.

Use sorted base reports and set guards according to the corresponding sides of their edges. Each central report is honest on a whole bin. Flip just one incident guard to obtain an arm. Its fresh interval has length g+d−δ on the left or g+d+δ on the right, ending or beginning at the shared edge of that bin. Every position in its own bin is possible if the guard bit was wrong. The whole opposite bin is possible by reversing the base bit. These observations require only that each nonincident guard can give the designated answer honestly, which follows from containment of its own base interval in its threshold range.

A central report cannot merge with another central report. Nor can it merge with an arm. The arm has at least four fresh ranks at an end and lies partly outside every other bin, since the overlap on the facing side is at most two and the opposite side ends strictly before that end. For its own central report the external spent extension is at least ten, exceeding eight.

Retain arms of size at least six. In a common bin two such arms cover the whole bin and again bring at least ten external spent. Across their own shared edge the fresh union has size 2g, hence can fit only at six. In distinct bins with at least one arm pointing outward, retain the six positions nearest each selected edge in its bin. They are disjoint. For parallel orientations the separation of their selected ends is at least ten because one crossed edge is guarded. For opposite outward orientations the outer six from each are separated even when the bins overlap. The outward arm brings at least ten external spent beyond the twelve selected fresh. If instead they point inward at different edges, there is a whole intervening bin, with overlap at most two at either facing edge. Retain six spent and six fresh in the first bin, eight intervening spent from its neighbor and six fresh then six spent in the last. The resulting ordered profile loses by the direct recursion in arm.py. Deleting ranks and reducing remaining allowances only helps the receiver, so this excludes the original pair too.

Only a six can have a smaller arm, at most one per such guard. Dropping those arms from the lower bound costs at most one per affected six. Among retained arms only the remaining sixes can each save one. This gives (50).

**Finite evidence.** Run `python3 -B fullalphabet.py 5`. The eleven edge choices consist of three sharp pairs, four radius-one pairs and four unguarded radii. For all 177,155 words of lengths one through five the centered message profiles fit. For one legal offset vector per word drawn with seed 116, the lower-bound check examined 11,158,491 retained pairs. All 49,412 compatible pairs faced across a six. The final lines of fullalphabet.log show the intervening-spent test losing for each middle length 8 through 12. No control_outcome returned.

## THREE-185 · Local obstructions for any fixed ordered continuation

The three windows of THREE-169 have a general explanation. Allow b≥1 wrong bits in all, an arbitrarily large first group of labeled thresholds with independent integer displacements, then a fixed finite sequence of adaptive groups of sharp ordered thresholds. Decisions within each group are simultaneous. Write M for the largest number of ranks resolvable by the suffix alone with all b errors still available. Only order matters, so deleting candidates, lowering error allowances and relabeling in order preserve feasibility.

    Every failure has a contiguous witness of at most B=(2b+1)M ranks.   (51)

On a window [x,y] consider only tests with entire threshold interval [L,U] inside (x,y]. Every other test can produce one constant honest answer throughout the window. Hence deleting all those others exactly preserves feasibility there. A strategy with those tests can be restricted to their constant answers, and a strategy without them can ignore them. The independence assumption is used here.

To check a window as a witness with surviving endpoints, at most 2b tests can remain. Each forces opposite honest answers at x and y, so any compatible report must have at most b ones and at most b zeros among them. Enumerate just those reports. At rank v subtract from b the number of ones with L>v plus zeros with U≤v. Delete negative allowances and test the remaining ordered list against the suffix. For binary singles use core.room, for small groups finite.feasible.

For completeness, choose a losing first report and take x,y to be its extreme surviving ranks. Dropping other tests can only increase allowances. If the span exceeds B, place each of the at most 2b contained cuts at any allowed position. Some consecutive M+1 ranks now have a common honest report, impossible for the continuation. This gives a short witness even if the original survivors had holes. Conversely a failing restricted window defeats the full design by fixing all omitted bits honestly. For b=0 use M+1 as the bound instead. With fixed b and suffix one may index tests by position and radius, clipping equal counts as below, then scan in O(q+N) unit-cost work for q tests on N ranks. The constants depend on the suffix and b.

## THREE-186 · Eventual periodic increments without guessing a layout

An interval of radius d takes 2d+1 possible integer thresholds. If d≥floor(B/2) it fits in no relevant window. More than 2b+1 identical tests can be reduced to that many, since no window containing all those copies can have both extremes survive. Encode each of the N−1 internal threshold positions by the vector of clipped multiplicities of the remaining radii there. Ignore tests reaching outside the internal positions. At most B−1 consecutive letters decide a forbidden factor, by checking contained tests only. Thus the valid words form a finite-state language. Remembering the last B−2 letters suffices, with rejection on any forbidden suffix.

Suppose available counts are e+n c, with e,c fixed nonnegative integer vectors and n a nonnegative integer. Unused comparisons are allowed. Write A(n) for the best population. There exist integers P>0,R≥0 such that for all sufficiently large n,

    A(n+P)=A(n)+R.

Here is a derivation to clarify the quantifiers. The set of attainable pairs (inventory used, length) is semilinear, a finite union of translates of finitely generated additive monoids. Indeed eliminate states of the finite automaton to express paths by union, concatenation and repetition. Union and addition preserve the description. For repetition choose which of the finitely many linear components occur. Include one offset for each such component, then allow arbitrary further copies of their offsets and generators. The empty choice gives zero. Add one to length to get population.

Impose the inventory bound using nonnegative slack variables and the equations relating the component parameters to n,N. Nonnegative integer solutions of fixed integer linear equations are a finite union of translates of a finitely generated monoid. Take the componentwise minimal solutions and the minimal nonzero homogeneous solutions. Both lists are finite by the ascending subsequence property of nonnegative integer vectors, obtained by extracting a nondecreasing subsequence one coordinate at a time. Subtracting a smaller solution gives a homogeneous solution and repeated subtraction terminates. Projection preserves the description.

Each n has a finite maximum since N≤M(q+1) by nominal cuts. Thus no component has a nonzero vertical generator. Ignore isolated points for the eventual assertion. Within each remaining component choose a generator of greatest population gain per horizontal step, say step p. In maximizing a slice, reduce every other coefficient modulo p by replacing groups of p with copies of this best generator having the same horizontal displacement. This leaves finitely many offsets followed by the best progression. Taking a common period, each residue class eventually has an affine maximum. Monotonicity in n forces the slopes to agree by comparison with the next residue including wraparound. This establishes the claim without imposing any periodic order on the sensors. The onset and period may depend on the ray.

## THREE-187 · Find the forbidden factors directly

Run the following offline. Each output file windows_h_b.txt lists the window size, all contained intervals relative to rank zero, a losing first report and its allowance profile before deletion. An empty tuple of tests is meaningful.

    python3 -B windows.py 1,1 2,1 3,1 4,1 5,1 6,1 7,1 5,2 6,2 7,2
    python3 -B windows.py 8,2 8,1

Enumerate windows from M+1 to B ranks. At length n, generate multisets of up to 2b integer intervals of odd cardinality in [1,n−1]. For k positive intervals skip n>(k+1)M since a proper subwindow then fails already. Reject a candidate if either one-rank truncation contains a smaller forbidden factor, recomputing containment relative to that factor. For the remainder try all endpoint-compatible reports as in (51). A minimal failure must have both endpoints surviving since otherwise a proper subwindow fails. This gives an exhaustive finite calculation. The `bad` cache is queried only for lengths already completed. This search enumerates small local obstructions, never whole banks of arbitrary length.

| Sharp singles h | Shared errors b | Fresh M | Minimal factors | Largest rank span | Largest useful radius |
|---:|---:|---:|---:|---:|---:|
|1|1|1|2|2|0|
|2|1|1|2|3|0|
|3|1|2|3|3|0|
|4|1|2|1|3|0|
|5|1|4|3|11|4|
|6|1|7|5|11|4|
|7|1|12|9|29|13|
|8|1|22|100|55|26|
|5|2|2|6|3|0|
|6|2|2|3|3|0|
|7|2|2|1|3|0|
|8|2|4|5|17|7|

The largest useful radius is an exact threshold for changing feasibility at some fixed layout. An interval longer than the largest forbidden span minus one cannot affect a forbidden factor. For each row a witness in windows.log or w8.log changes from failure to success by adding [1,n−1] for even span n, [1,n−2] for odd. For example on 55 ranks with one error and eight singles, intervals [18,18] and [35,37] lose. Adding [1,53] makes them work. A single added cut did not repair the empty length-two bank at (1,1), the empty length-three banks at (3,1),(5,2),(6,2), or the length-three bank with one cut at 1 at (5,2). The later witnesses in those rows use a larger initial bank. No control_outcome returned.

## THREE-188 · Buy additional ranks in order of cost

At (h,b)=(5,1) and (8,2) the forbidden factors are exactly these. For k=0,…,2b take 3k+5 ranks starting at zero. The complete contained list consists of k sharp thresholds at 4,7,…,3k+1. Translate freely. This small list leads to a different inventory law. THREE-190 below extends it.

Let a count sharp tests and c radius-one tests. Take a budget of a units. Each available guard of radius d≥2 offers one bonus at cost floor((2d−1)/3) units. In addition there are unlimited bonuses at cost 2b+1. Buy cheapest first, ignoring offers costing more than the unlimited price. Write K for the number bought. The maximum population is

    4+2c+3a+K.                                                 (52)

For b=2 the prices are one for radii two and three, two for four, three for five and six, four for seven. A radius-eight guard can add nothing. Run

    python3 -B change.py 2 0 0 0 0 7
    python3 -B change.py 2 0 0 0 0 8

The first returns 17, with four sharp tests at 4,7,10,13 and a radius-seven test centered at 8. The second returns 16. change_demo.log records both full raw checks.

**Upper bound.** Keep one representative of each inclusion-minimal internal threshold interval of radius zero or one. Ordered by left endpoint their right endpoints increase strictly. Denote their counts by a′,c′. If L_i,U_i are these endpoints, the bins [L_i,U_(i+1)) using virtual exterior endpoints 0,N have length z_i≤4 because no internal test is contained across such a bin. Indeed any test short enough to cover a five-rank window contains a retained one. The sum of lengths is N+2c′. Cut the sequence at every radius-one edge into c′+1 chains of sharp edges.

Within a chain charge three per vertex and one extra for the first four. Each subsequent four following a four with any intervening vertex below three can be paid from that deficit. Otherwise the two fours are k sharp edges apart, with threes in between. For k>2b an unlimited bonus pays for it. For k≤2b these 3k+5 ranks form the forbidden pattern unless one further test is contained. No other retained edge can be contained, by endpoint order. A further guard of radius d requires 2d+1≤3k+4, exactly the price test. The charged stretches are disjoint in edges, so total cost is at most a′.

For clarity about reuse, consecutive charged windows within a chain overlap by at most four ranks, and those in separate chains by at most two. Within a chain only adjacent stretches can share any threshold gap. A guard of radius at least two therefore pays only once. Each omitted sharp or radius-one test pays at most twice, including across chain boundaries. To see the latter directly, any contained interval of radius zero or one contains a retained edge, and the only retained edges inside a charged window belong to its own stretch. Hence it can even pay only once. Thus the unpriced bonuses from omitted small tests are covered by restoring their baseline contributions of three or two. Adding up yields (52).

**Construction.** Start at four. Put each radius-one edge just before the current end, extending by two to give another four-bin. For a purchase of cost k use k successive sharp edges with k−1 internal threes and a final four. For a guard purchase place its left endpoint one rank after the first rank of the starting four. Its upper endpoint fits by the price condition. Add remaining sharp edges with threes. No five ranks lack an edge. A longer forbidden pattern would have to start and end on full fours, since the first and last sharp cuts have four ranks up to the window ends and each bin has size at most four. There can be no intervening radius-one edge since it would also be contained. Its internal sharp gaps would all have to be three, which describes exactly one purchase. The guard prevents the pattern for paid short purchases and unlimited purchases have too many edges. This attains (52).

**Checks.** Run `python3 -B change.py 8`. change.log gives cumulative totals. At b=1 over radii 0..5 and b=2 over 0..8 the program checked all 3002 and 24309 nonempty multisets through eight tests, including raw reports through six tests for 923 and 5004 multisets. Through three tests it checked 12938 and 13613 center tuples at the first excluded population using forbidden factors. The enumeration uses only fully internal intervals where one exists, since an outlying test can be held constant and replacing it by an internal test cannot harm feasibility. No control_outcome returned.

## THREE-189 · Exactly how many branches a bank can force before choosing a decoder

Imagine leaving the second instrument unspecified. How many first reports must be kept if every discarded one must be covered by a retained one, rank for rank, with at least as much error allowance left? This asks for **pointwise** replacement. It works for every suffix that tolerates fewer errors whenever it tolerates more. A decoder designed for a specific suffix can sometimes compress further by forming unions, as in THREE-184.

For q labeled first tests with arbitrary independently displaced integer thresholds and b≥1 shared bit errors, take the worst bank and population. The exact maximum number D(q,b) of distinct undominated residual profiles starts at D(0,b)=1. Its increments are

    D(q,b)−D(q−1,b) = Σ binom(q−1,j), max(0,q−1−b) ≤ j ≤ b   if q≤2b
                      binom(2b,b)                              if q>2b.    (53)

Out-of-range binomial coefficients are zero. Thus at one error keep **at most 2q** for q positive, at two keep **6q−10** for q≥3, at three **20q−70** for q≥5. This replaces a binary tree of simultaneous reports by a list linear in the number of comparisons at fixed b, with no assumption about the spacing or even the size of the population.

**Generate the list.** Order all intervals [L,U] by L, breaking ties consistently. For each prefix length i set the prefix to yes. Order the remaining tests by U. If i=0 take j=0,…,b in turn, otherwise j=b only. Among the first min(q−i,b+j) remaining tests choose j more yes answers, setting all others to no. The number of entries, before removing any dominated or duplicate profiles, is

    Σ_(j=0)^b binom(min(q,b+j),j) + Σ_(i=1)^q binom(min(q−i,2b),b).

Taking a first difference gives (53) by Pascal's identity. Each entry is specified by a prefix and a bounded selection from a list of length at most 2b. A right-to-left sweep maintaining the smallest 2b upper endpoints suffices after sorting. Materializing q bits per entry is optional.

**Coverage.** A report's cost at x counts yes with L>x plus no with U≤x. Its allowance is b minus this cost, clipped below at −1 for exclusion. If it has survivors let y be their largest rank. Set all U>y to no, never increasing cost through y. Let a count the remaining yes answers. If a≤b use i=0 and j=a. Otherwise let i be the position of the (a−b)th yes in L order. All survivors are at least L_i since lower ranks would violate at least b+1 yes answers. Setting the entire prefix to yes is therefore harmless. The remaining j=min(a,b) yes answers lie among the first b+j upper endpoints of the remaining list, since at most b no answers have U≤y. The resulting report dominates the given one. The empty profile imposes no requirement. This is also a constructive encoder.

**Attain the bound.** Place p=min(q,2b−1) intervals strictly nested at the inside, with all remaining intervals containing them and ordered the same way by lower and upper endpoint. Use distinct positive even endpoints and include ranks from zero through the largest endpoint. In particular all intervals intersect and have integral centers. Read the inner bits from narrowest outward. Until some bit has occurred b+1 times, allow either bit. Once that happens fill every remaining position with that same bit. If the p bits finish without reaching the stopping condition, take any prefix of yes answers among the outer tests in increasing order of lower endpoint, then no.

Two reports first differing at an inner bit are incomparable. Just before its lower endpoint their cost is the number of preceding yes bits plus the current yes indicator. At its upper endpoint the analogous rule uses no. Both preceding counts are at most b, so each comparison remains strict after clipping. For a common unstopped inner string and distinct outer prefix lengths, take the rank immediately before the last yes threshold's lower endpoint in the longer prefix and the rank at the first no threshold's upper endpoint in the shorter one. The first favors the shorter, the second the longer, again strictly. Thus all listed profiles are incomparable. In fact each is maximal among all raw reports. A different extension after stopping cannot improve any rank, since forced yes costs to the left are already saturated in the yes-stop case, and likewise to the right for no. In the unstopped case, sorting the outer answers into prefix order only decreases both types of cost.

Each new inner bit increases the count by the number of still unstopped strings. At p=2b−1 the unstopped strings have counts b and b−1 in either order, numbering binom(2b,b). Each additional outer test adds this many choices. This realizes every increment in (53).

Run `python3 -B dominate.py`. dominate.log gives the formula and the actual count for b=1,…,4 and q=1,…,12. The script compares every raw report against the list through q=8. These checks use exactly the ranks where cost can change, plus zero. No control_outcome returned.

An additional check `python3 -B covercheck.py` used all permutations of distinct upper endpoints beyond all lower endpoints through six tests plus 100 seed-116 banks per size allowing ties and disjoint intervals. For each b=1,2,3 all 62,962 raw profiles across 1,473 banks were covered. See covercheck.log. No control_outcome returned.

## THREE-190 · One profile replaces the search for all successful windows

In (52) the same rule works for **every b from one through six** with 3b+2 adaptive sharp comparisons after the labeled bank. A much shorter certificate than searching over all threshold arrangements suffices. For any b≥1 the following implication holds. At h=3b+2 suppose

1. The sequence with four central entries b, flanked symmetrically by three copies each of b−1,b−2,…,0 going outward, fits in h comparisons.
2. For every k=0,…,2b the following sequence loses. Take blocks of sizes 4, then k−1 threes, then 4, using just one block of five at k=0. Give block i, starting at i=0, allowance b−|i−floor(k/2)|.

Then (52) holds, and a proposed bank works exactly when **every 3k+5 consecutive ranks contain at least k+1 tests** for k=0,…,2b. Containment is as in (51).

**Why the single success suffices.** For a first report write e_i for the cost at surviving rank i, indexed by the original rank. For i<j the sum e_i+e_j pays at least the number of forced separators between them. Thus

    j−i ≤ 3(e_i+e_j)+3.

Otherwise the count condition with k=e_i+e_j would fail. The integer intervals [i−3e_i−3,i+3e_i] meet pairwise, hence have a common integer t. Outside the four central ranks t,…,t+3 the cost is at least the distance to those ranks divided by three and rounded up. This is exactly the symmetric profile in condition 1 with some ranks removed and possibly smaller allowances. That one policy suffices.

**Why the failures suffice.** At the first violated k, translate the violating window to start at zero. For k>0 the two windows with parameter k−1 at the ends force exactly k contained tests. For each j=1,…,k the prefix of 3j+2 ranks must contain at least j of them. Thus the jth smallest U is at most 3j+1. The suffix with parameter k−j forces the jth smallest L to be at least 3j+1. Since L≤U coordinatewise after sorting, equality holds throughout. Equality of sums gives L=U on every test. Hence precisely the forbidden sharp chain from THREE-188 occurs. Taking yes on the first floor(k/2) tests and no on the rest gives condition 2. The empty chain is the five-rank case. This also shows why the argument only needs these 2b+1 losing profiles.

Run `python3 -B wings.py` for the finite certificates via core.room. The script targets b through eight. Larger b can take much longer. To reproduce just the first six cases set the loop endpoint to seven in a separate copy. The first line per b gives b, spare right capacity for the symmetric profile and the five-rank result. The following lines give b,k and the result for each chain. In wings.log through b=6 every symmetric profile has zero spare and all listed chains give −1. No control_outcome returned. Whether the profile tests continue for all b remains open.

## Evidence notes and unfinished calculations

**THREE-00 · Reproduction map.** The source in ../../reading/02_samcalc_v3_1.py was copied byte for byte to samcalc_v3_1.py and imported locally at version 3.1.0. Its SHA-256 is bda04cc58d0caf1af0ff6732b069c3b40f900d03c21c5af7cd51e4cdcd27f2e5. The same mapping removes 03_ from sam_gaussian_kernel.py and 04_ from test_v31.py. See mappings.txt for all six source and destination digests. Use Python 3.11 for the scripts and a C++17 compiler for the separate compiled searches. The eleven live task responses were retained individually. The native status command later reported that the engine had finished and no further tasks were being admitted. Offline replays and the additional algorithms do not require a live account. Full evidence locators are in RESULTS_INDEX.md. The additions in UPDATE_INDEX.md and its identical compatibility copy UPGRADE_INDEX.md are interface proposals.

**THREE-93d · Larger search.** The second trial of reuse.sh uses fourteen trits, 27 questions, axes 0,4,9 and factor 96 with a 1,300,000,000-visit limit. The retained trace reached 1,100,000,000 visits without a verified policy at that checkpoint. The three-axis question remains open. The four-axis policy in THREE-93 is independently checked. No control_outcome returned.

The following are retained exploratory observations. For console-only checks the operands and route are given here.

* **THREE-191a.** In spacing.py take G=planner(g) with 0≤t≤11, 2≤d≤8, g=2^d−d−t−1≥0. Equality G(d+t,2^t,0)+g=2^(d+t) was seen only at t≤1. This ruled out the proposed uniformly spaced saturation for the other tested values.
* **THREE-191b.** In endpoint.py the zero-prefix check cost(r,n,0)=(r+1)n for positive fresh counts within capacity at heights 2 through 12 gave equality only for n in {1,2}.
* **THREE-191c.** In merge23.log the largest y−x among winning rows for heights 17 through 23 was respectively 336,452,642,879,880,1165,1429. This describes the retained enclosures.
* **THREE-191d.** A three-trit SAMcalc _graph inspection with band (−7,−3) gave 19 vertices per stage. The later counts use the full endpoint construction.
* **THREE-191e.** For m_j=j²+a the preliminary floating sums 3+Σ(10/m_j−8/m_j²) through j=100000 at a=2,…,11 were approximately 10.38266, 9.63728, 9.06846, 8.62273, 8.26291, 7.96504, 7.71332, 7.497, 7.30850, 7.14232. THREE-159 gives the exact interval argument for a=2.
* **THREE-191f.** The auxiliary core.room calculation at seven singles returned −1 for two six-fresh arms with six exterior spent on each side and 6 through 12 intervening spent. For ten fresh with equal spent sides of sizes 10 through 17 it gave 7 down to 0 spare on the right and for 18 through 20 it gave −1. The mixed-bank proof only needs the eight-position middle case, also in fullalphabet.log.

No control_outcome returned for these local diagnostics. The correction in outbox.jsonl line 72 concerns the overlap of THREE-95 and THREE-71. The improvement was a smaller verified policy and a direct solution for the second pair.

**THREE-190b · Scope of the longer run.** A separate console calculation requested `capacity(3*b+2,b)` from core.py for b=1,…,10 in order. Its buffered output had not arrived at the closeout checkpoint. The short profile certificate in THREE-190 supplies the six completed cases independently of that sweep. The saved wings.log ends with the last chain for b=6. The planned cases b=7 and 8 remain open. No control_outcome returned.


## Where to take this next

The opening example separates two jobs a comparison can do. A sharp test distinguishes nearby ranks. A drifting companion can constrain where the single wrong answer occurred. Keeping the weighted count lets the receiver use both facts. For a different instrument, first choose what the receiver must preserve. Use THREE-189 for a list that works before the later questions are specified. With a known continuation, use THREE-185 to isolate the shortest failing windows. For the family with 3b+2 later questions, the next mathematical question is whether the two profile conditions of THREE-190 hold for every error budget b.
