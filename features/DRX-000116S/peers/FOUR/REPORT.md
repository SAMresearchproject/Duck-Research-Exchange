# FOUR · Recovering a labeled table from its sums

The same carry table admits two very different observation procedures. One asks whether a particular sum count exceeds a threshold. The other samples the table through a clock whose origin is randomized. The link is the middle sum bin of a square. Its count falls by two whenever an outer count rises by one. This gives inexpensive comparisons in paired squares, and it lets a fixed sampling device amplify or divide a count difference by two at every step of a chain.

**A fixed device handles both estimation and exact recovery (§§062–072).** For d lost counts the minimum common grid for two ticks has N=2d+1 atoms. Each tick takes a fresh sample and the two samples share a hidden uniform shift. Pool unused sum labels at zero. This fixes the origin analytically, so the two-tick statistics determine even the labels (§§035–036). Under short lag limits the sample price depends sharply on which labels are pooled.

For example let N=15q, q a growing prime, maximum lag q−1. Use the general digit grid of 035 and 039, with sufficiently many single squares. M counts two-tick blocks, m is the largest integer digit and δ≤1/4 is the worst error allowance. Continuous loss is mean squared error per digit on the unit scale. The entries below are orders up to constant factors.

| Fixed assignment | Continuous minimax risk | Blocks for exact integer recovery |
| --- | --- | --- |
| One outer bin per digit (§§039,045,056) | min(1,N⁸/M) | min(N⁴m⁴,N⁸m²) log(1/δ) |
| Reassign O(log N) sum labels (§§062,070–071) | min(1,N²/M)+min(1/N,N⁸/M) | N²m² log(N/δ) through m≤c N^(3/2) |

The second risk is optimal even among fixed stochastic encoders of the full state. On single squares the continuous optimum alone costs (7/2) log₂ d+O(1) moved labels in this example. Section 069 gives the general coefficient by counting the weak frequency pairs. For exact recovery alone a longer chain gives the ordinary trial rate even through exp(cN) levels (§071). The large-atom contrast of §§067–068 needs finer measurements. Its initial cost estimate is corrected there. Allowing a third tick changes the available observations (§§047–053).

**Exact count comparisons (§§001–034).** These operate directly on counts with k possible false replies. Here n denotes the number of levels. No sampling is needed.

**Which rotations benefit?** Paired groups exist exactly when b>1 and a−b>1 (§031). Along the Pell rotations their number equals the preceding rotation’s lost dimension (§034).

**Eight comparisons per three lies.** For n≥5 the paired-group certificate price is exactly ceil((8(k+1)+W(n−4))/3) once k≥179. W is a lie-free weighted search (§026–030). The full cost follows under the size conditions of §025.

**Full ternary carry fiber (014–017).** Each paired group saves 2k+1 comparisons for k≥1. With 28 lost frequencies at (5,2) and one lie, this gives 101 queries instead of 113. The analogous binary saving is zero.

**Sharp transition (012).** At 2^L levels (L≥2) with one lie the minimum d(L+2)+1 is attained exactly when d≥L−1. For fixed k≥2, equality requires d≥(L−1)/2 and holds for d≥2L/3+O_k(log L) (§§013,074).

**Exact synthesis (009,011).** With d counters of n≥3 levels and k≥1 shared lies, separate bin comparisons cost exactly d(ceil(log₂ n)+2k)+k whenever d≥ceil(log₂ n)+4, uniformly in k (§024). A contradiction frees checks on other counters. The last round needs only to distinguish adjacent values. At fixed d with growing n, separate and pooled costs instead agree to bounded additive error (007).
The lost pairing frequencies of 115R can store a whole array of independent ordered messages. A shared allowance of false replies has a cost **per counter** even on a transcript containing no false replies. Allowing one threshold on a weighted sum of the same counts changes the excess above the information bound to the ordered search overhead of 116, logarithmic in the number of counters for fixed alphabet and positive fixed allowance.

### Objects, units and sources

Write U=p/q with p=a−bi, q=a+bi for integers a>b>0 coprime and of opposite parity, h=a²+b². Let S be the open unit square centered at zero. By 115/TWO-01 the reachable complex carries are exactly the points of US−S with qc in the Gaussian integers, where c denotes the carry. A table records a population on those points. Its margins are the two separate coordinate histograms. A sum label is the real number Re c+Im c. A sum bin counts its occurrences. In the first part the data are the margins of one population. A query asks one binary threshold question on a bin count unless a pooled order is specified. In the formulas for group counts S instead denotes the number of singleton groups and D the number of doubles, with S+2D=h−1 in the full construction.

For the sampling part beginning in §035, one tick means **one comparison**, itself made from two half-circle labels as in 116/ONE-338. At rate u draw V uniform modulo one and compare the labels of V and V+ku+δ modulo one. Equality gives sign +1 and inequality −1, of conditional mean 1−4||ku+δ|| where ||·|| denotes distance to an integer. Rate samples and phases are fresh each tick. A common hidden shift of the sampled rates is redrawn each block. Probability laws for different settings refer to independent blocks. A clock lag k has no relation to the lie allowance of the first part. In §039 onward the small cofactor n and prime q are grid parameters independent of the rotation notation.

Source IDs suppress the prefix DRX-000. The primary locations below are relative to the GEN7 directory. Each run directory contains the indicated paths under peers/.

| Run directory | Evidence |
| --- | --- |
| Run_115/duck_run_20261227T235708Z | TWO/REPORT.md §§TWO-01,08–11,18 as traced from 115R |
| Run_115R/duck_run_20261229T133912Z | ONE/RESULTS_INDEX.md lines 49,55,61,103 for checked geometry, failed uniqueness, corrected span and templates |
| Run_116/duck_run_20261228T032906Z | THREE/all_orders.md (8) and THREE/REPORT.md §108 for ordered lies. ONE/REPORT.md §§338–340,355 for the clock and statistical question |
| Run_116R/duck_run_20261229T053106Z | FOUR/RESULTS_INDEX.md lines 1399 and 2245 for R-FOUR-234,375. TWO/RESULTS_INDEX.md R-TWO-066–068 for the fixed-frame reader |

In this run S-TWO and S-THREE citations refer to ../TWO/REPORT.md and ../THREE/REPORT.md relative to the FOUR directory. The combined fixed-encoder classification appears in S-TWO-055. The programmable experiment of S-THREE-040–045 can change routing between settings. The fixed encoder lower bounds here require one unchanged map. The 116/ONE-355 question used a fixed frame and equal-width bins. The reset experiments here use point masses.

## S-FOUR-001 · An integer box inside the pairing problem

Use 115R/R-ONE-009 and corrected R-ONE-011 (115/TWO-07,09,11). For the primitive rotation with h=a²+b² there are h−1 admissible unit squares. Their lower-left sums s are distinct by the coprime argument in 09–11. Use the repaired span <2 (center distance <√2 times functional norm √2). Thus each fractional sum class contains at most two starts. Choose one per class, d≥(h−1)/2. On square j place x_j copies at each of the lower-left and upper-right corners and n−1−x_j copies at each remaining corner, 0≤x_j<n integral. Add these tables. Both margins are fixed and the population is 2d(n−1). Even if corners could overlap, each square contributes only to its own fractional sum class. Its three bins read x_j, 2(n−1−x_j), x_j. Thus any single sum-bin threshold is constant or a possibly reversed comparison on one digit. The family is promised to the observer. No pairing order is required.

## S-FOUR-002 · Separate comparisons

For n≥3, d≥1 and k≥0 global false binary answers, put L=ceil(log₂ n), B=L+2k. The optimal worst depth T satisfies

    dB ≤ T ≤ (d+k)B.

For the lower bound follow truthful replies. In each coordinate retain its interval of truthful possibilities. The cost still required in useful splits until isolation plus final repeated boundary checks is at least B in the worst case per coordinate. Indeed compress out all comparisons constant on the current interval in any truthful single-coordinate strategy. The resulting full alphabetic tree has a deepest sibling pair at depth ≥L, including an interior digit. Each adjacent alternative differs only at the corresponding boundary. It takes k+1 occurrences of each boundary to exclude both, and only one occurrence of each could be a useful split. To handle interleaving rigorously, assign each local truthful history the minimum worst remaining truthful depth to isolate and certify the digit against both neighbors, counting already asked questions. This finite integer value decreases by at most one on some truthful branch of any next local question, by prefixing that question to optimal continuations. Choose such replies. Other coordinates retain their values. At termination all values vanish since a single changed neighbor can use the entire lie budget. This gives the sum bound.

For the upper bound use balanced search then repeat each incident boundary k more times. Accept if every repeat agrees, otherwise restart this coordinate. An accepted wrong digit would require k+1 false answers on one boundary. Every restart consumed at least one lie. For n=2 the same argument uses B=k+1.

## S-FOUR-003 · Pooling

Allow a threshold on Σ n^(j−1)x_j over the d lower-left counts. This is a bijective rank on n^d tables, so the exact depth with this one fixed order is min{t:N(t,k)≥n^d}. By 116/THREE-108 equation (8), checked in 116R/R-FOUR-375, for fixed k this is d log₂ n + k log₂(d log₂ n) + O_k(1) as n^d grows. Indeed the price polynomial has leading term t^k/k!, and substituting the displayed depth with bounded positive and negative shifts brackets the crossing. The pooled instrument needs integer range through n^d−1. Charging a single binary answer assumes this arithmetic available. For powers of two n≥4 this isolates a linear 2kd separate verification cost up to bounded error at fixed n,k. The selected sum counts come from the same population throughout.

## S-FOUR-004 · Exact fiber and sharp terminal cost

The promise in 001 follows from the margins themselves. Two states sharing a coordinate differ by an integer along the other axis by 115/TWO-08 (primitive q). Hence each connected component of the marginal graph has fixed fractional sum. Different chosen squares occupy different components. Nonnegative counts force every unused row or column to vanish, leaving just a two by two table per active component. Each of its two row and column totals is n−1. This yields exactly the family in 001.

Improve the lower bound to dB+k. Follow the same adversary to the first fully certified truthful prefix. Its last query raised the count separating some neighbor from k to k+1. Just before it, the truthful table and this neighbor were both feasible, the former with k lies available and the latter with none. Give the neighbor's truthful answers for k further steps. Both remain feasible, requiring at least one more step. This reasoning also covers a last useful split because adjacent alternatives across its boundary were indistinguishable before the first occurrence (k=0). For n=2,3 equality holds. Ask each of the n−1 boundaries until one reply has occurred k+1 times. All losing votes are lies, so total cost is at most d(n−1)(k+1)+k=dB+k. In particular for n=3 the two boundaries share the same global error allowance.
## S-FOUR-005 · Open question

For n≥4 and k>0 what is the exact excess over dB?

## S-FOUR-006 · Four levels and unequal alphabets

For n=4 ask each of the two balanced binary splits along the chosen path until k+1 identical votes. This costs at most d(2+2k)+k, matching 004. More generally any product of alphabets n_i in {2,3,4} has exact cost Σ B_i+k, using the corresponding local B_i and the same final-neighbor argument. This resolves n=4 of 005.

## S-FOUR-007 · Only one logarithmic penalty, even with separate counters

For arbitrary alphabet sizes n_i≥2 put L_i=ceil(log₂ n_i), L=max L_i, H=Σ log₂ n_i. The following bound removes the large restart penalty of 002:

    max{Σ B_i+k, H+k log₂ H−log₂(k!)−C_k} ≤ T
       ≤ Σ(L_i+1+2k) + k ceil(log₂(L+1)) + O_k(1).

In the lower bound pad each successful path to length T. Each table yields Σ_{j≤k} binom(T,j) distinct reply words from its different lie sets, disjoint between tables. For H≥2k use binom(T,k)≥(H/2)^k/k!. For H<2k use T≥H. Thus allow a subtraction C_k=k log₂(2k+2) in the volume term above.

### A search that charges only the lies that occurred

At the start of a pass let m be the number of surviving values of the current counter, in order. A singleton needs no query. Assign the m values distinct sorted words of length p=ceil(log₂ m)+1 with runs of identical bits of length at most r=ceil(log₂(L+1))+2. Such words exist because a specified substring of length r+1 is constant with probability 2^(−r), and p≤L+1. Use the first m allowed words in lexicographic order. Counts of legal completions by remaining length, last bit and current run length suffice for rank selection. Only threshold answers are charged.

Query bits down the prefix tree. A split is always an ordered cut, with all values below the prefix sent left and all above it sent right. Stop immediately at an empty prefix. Constant questions on the whole domain may be simulated truthfully. If a full word is reached, test each adjacent boundary of the proposed value k more times. Accept on unanimous agreement with the proposed value, since any other true value would already have disagreed on that boundary during descent. Otherwise sound an alarm, as also for an empty prefix. Each alarm requires at least one lie.

At alarm let j be the actual number of lies in this pass including verification. Learn j without knowing the digit. On the ordered list compute the disagreement count f(v) with the fixed transcript. Choose any v₀ with f(v₀)≤k, which exists. Moving either way from v₀, each cut crossed changes f by one per occurrence (simultaneous jumps can be expanded). At most k downward steps are possible since they correct disagreements at v₀. After 2k+1 unit steps f stays above k. Hence only O(k+1) constant intervals of feasible f remain on the two sides. Locate the true interval with O_k(1) threshold questions by repeating each queried cut 2k+1 times and taking majority. Ignore any lies in these auxiliary votes for accounting. Restrict to the interval found, then start a new pass.

Why is the interval small? If there was no lie during descent there is only the proposed value with zero descent disagreements. Otherwise consider the first wrong turn at bit t. The true value is now outside the prefix interval, so every subsequent truthful bit has the same direction. There are at most j−1 further wrong bits. The observed prefix, omitting the last bit if empty, is a prefix of an allowed word. Thus p'−t ≤ jr+j where p' is the number of descent queries, including simulated ones. An early empty prefix saves the unused queries, exactly the credit needed below.

All possible true words with that j share at least max(0,p'−jr−j−1) leading bits with the observed word. Hence the new length p_new is at most p−p'+jr+j+2. Charge the p' queries against the drop in length plus jr+j+2. The last successful pass uses at most its starting length. Summing telescopes, and Σ j≤k across all alarms and counters. There are at most k alarms, each with O_k(1) extra verification and interval-location votes. This gives 007. For a simulated constant cut use a fixed answer for every value with the same virtual position as the prefix split.

For fixed d,k and growing H the separate and pooled optimal depths therefore **differ by O_{d,k}(1)**, since H/d≤L≤H+1. For growing d and fixed alphabet the linear penalty of 002–004 remains. The difference comes from what must be confirmed locally, whereas the cost of locating a rare wrong turn can be shared across counters. This uses the same transcript model as 116/THREE-108, not a transfer of its order-dependent price constants.

## S-FOUR-008 · Eventual exact affine law

Fix n,k. Write E_d=T_d(k)−dB(k) for the homogeneous excess over the local certificate price. Then **E_d is eventually constant**. For k=0 it is zero. Otherwise run one balanced validated pass from 002 on the first digit, at cost ≤B(k). If accepted solve the other d optimally. On alarm discard all answers and solve d+1 with budget k−1. Thus

    T_{d+1}(k) ≤ B(k)+max{T_d(k),T_{d+1}(k−1)}.

By 002 and 004 the second entry is at most (d+k)B(k−1) and the first at least dB(k)+k. Hence E_{d+1}≤E_d once d(B(k)−B(k−1))≥k(B(k−1)−1). The integral sequence is bounded below by k, so has only finitely many more drops. The displayed threshold starts monotonicity, not necessarily constancy. In particular hitting k at or beyond that threshold seals every larger dimension. The recurrence concerns abstract products or rotations admitting sufficiently many classes, with n fixed independently of rotation size.

## S-FOUR-009 · Exact eventual price, including the constant

**The excess in 008 is exactly k for all sufficiently many counters.** For n≥3 and k≥1 it suffices that d≥k(L+2k). More generally allow unequal n_i≥3, L=max L_i. Then

    T = Σ_i (L_i+2k) + k    if d ≥ k(L+2k).

The lower bound is 004. The upper strategy arranges the validations across counters so that the last questions can expose only a neighboring alternative. A contradiction earlier frees a whole round of work.

Pad each domain to 2^L_i values and use a complete balanced binary search on each. Queries constant on the true domain can be simulated honestly. For each proposed digit call its last split the sibling boundary. Call the other incident boundary the exterior boundary, inserting a dummy always-agreeing check if absent. For an interior digit both boundaries occurred on its path since each neighbor must have been separated. Reserve k additional checks of each. The first phase uses k−1 rounds of both checks, then one round of exterior checks. In all cases the checks test agreement with the original proposal.

**Early contradiction.** Upon any disagreement in this first phase, finish that phase, then omit the entire last round of sibling checks. Some lie has occurred on a digit with a disagreement. Every digit without a disagreement is therefore correct: at least k matching answers exclude any alternative there under the remaining k−1 lies outside the conflicting digit. There are at most k conflicting digits, each requiring at least one lie on its own. Search each from scratch by the single-pass strategy with restarts of 002 and allowance k−1. More precisely use budget k−1 in each pass and restart only upon disagreement. There are at most k−1 restarts overall, so this crude accounting alone would charge almost 2k passes. Instead, if b digits conflict, at least b lies have occurred already. There are at most k−b restarts overall. Thus ≤k passes of length ≤L+2k suffice. They fit the saved d slots.

**Only the sibling round remains.** With no early conflict, an alternative on the exterior side costs at least k+1 lies. On the sibling side, every value beyond the sibling disagrees both at the final split and at an earlier split separating it from the final pair. Together with k−1 sibling repeats this costs at least k+1 as well. Only the sibling survives as a possible change, at cost k. Ask the final sibling question for every digit. If all agree the proposals stand. On a conflict the digit with a conflict consumed at least one lie, so all other proposals stand. On that digit one side already has k votes, the other one. Continue to k+1 identical votes, costing at most k further comparisons. The winning side gives the true digit because at most k votes can be false. This closes the eventual-constant question in 005 and 008.

## S-FOUR-010 · Why simply restarting the laggard fails as an accounting argument

A tempting improvement to 009 decrements the shared budget q immediately on a contradiction, restarts the affected counter and always validates the counter with fewest matching checks t. The potential Σ max(0,2q−t_i) saves a round on the first early conflict, but can give no savings on other counters after the reset. For example with q=2 let all counters reach two checks, then conflict at the third check. After the reset q=1 and all other counters already have two checks. A fresh conflict at the restarted counter's first check has no other savings. Defer conflicting counters instead.

## S-FOUR-011 · A shorter threshold via the parent price

Let Q=min{t:N(t,k−1)≥2^L} in 116/THREE-108. The exact law of 009 holds if

    d ≥ max(L, ceil(Q/2)+k).

In particular d≥L suffices for all sufficiently large L at fixed k by 116R/R-FOUR-375, since Q=L+(k−1)log₂ L+O_k(1).

Perform balanced searches as in 009. Among active counters schedule the fewest extra matching checks first, alternating exterior then sibling within each counter. Initially q=k. With minimum check count t≥2q finish on the active set. With t=2q−1 use the sibling finish of 009, charging ≤q additional comparisons. Disagreements before either stopping rule set aside the conflicting digit permanently and decrement q. Its discarded transcript accounts for at least one lie. Solve this digit separately using Q new queries under k−1 lies. These separate searches do not enter the active records.

To check the cost, use P=Σ_active max(0,2q−t_i). The active counts differ by at most one since removal never reinserts a counter. Matches reduce P by one. At a conflict with t≤2q−3, every other active counter has ≤2q−2 checks and saves two slots. There are at least d−k such others, so 2(d−k) pays Q. The removed counter had ≥1 slot to pay the conflicting question.

One exception needs sharper pricing. At t=2q−2 a conflict on the exterior check ends the active process since every other counter now has at least 2(q−1) checks. Use q here for the budget before decrement. The conflicting digit's sibling side is impossible because a sibling change already cost q lies before the conflict and would agree with the proposal on this exterior test. Any change on the exterior side cost q lies before the conflict. Repeat this cut to q+1 identical answers (already q for the proposal and one against), using at most q further votes. If the proposal loses, all q available lies were spent before the conflict, and the exterior side is searchable truthfully in ≤L further questions. If the proposal wins, it is correct. Each remaining active counter saved at least one slot, and the removed counter saved one after paying for the conflict. Thus if earlier conflicts had removed b counters, the available d−b slots plus the terminal k slots pay L+q because q=k−b and d≥L. This terminal payment replaces the sibling finish. All arguments charge only comparisons.

## S-FOUR-012 · Sharp transition for one lie and dyadic alphabets

For n=2^L, L≥2 and k=1,

    T_d = d(L+2)+1  if and only if  d≥L−1.

Sufficiency improves the late alarm of 011. Run all balanced searches then the exterior repeats. At the first conflicting exterior repeat all other digits are correct since the one lie has occurred. The conflicting digit is either the proposal or on its exterior side, across a split whose opposite subtree has at most 2^(L−1) leaves. All future replies are truthful. Search those ≤1+2^(L−1) possibilities in L questions, paid by the unused d sibling checks plus one. Without exterior conflict finish by 009.

**Rigidity needed for necessity.** Take L≥3 (L=2 is automatic). Suppose equality. Every truthful play must reach full neighbor certification by time d(L+2), since the last step can be prolonged by one as in 004. Choose the middle digit 2^(L−1) in every coordinate, numbering from zero. Along this play every useful split is balanced and neither incident boundary may be repeated before isolation. Here are details to justify the conclusion under arbitrary interleaving.

A local current interval of 2^h values on the balanced path before isolation has no previous repeats. Its minimum remaining truthful certification cost is h+2: every interior leaf needs both repeats in addition to useful splits, and a deepest sibling pair includes an interior leaf. Balanced search attains this. Moreover every strategy attaining h+2 must have useful depth ≤h by the same deepest-pair argument, hence its compressed tree is perfect. A constant question before the first useful split would waste a question for some interior leaf: the interval has at least two globally interior values (also for the last pair by the middle choice), and a constant cut can certify at most one of them. No interior leaf in a perfect tree can afford that loss. Thus any optimal first question splits exactly in half. After isolation the middle digit needs exactly its unperformed incident repeats.

Initially the sum of these local costs saturates the certification deadline. A question allowing some truthful answer with local successor cost greater than the old cost minus one would violate the deadline by the interleaved potential argument of 002. Hence only an optimal first question is possible. On the chosen middle path its answer decreases the cost by exactly one, retaining saturation. This inductively establishes rigidity.

Consider the last repeat of a root cut on that play. Every digit has completed its L useful splits and at least its root repeat by then. Give the opposite reply on that last repeat. All 2^(L−1) digits in the lower half of this coordinate agree with every intervening comparison: the path after the first root went left at every split in the upper half. They spend one lie at the original root. The proposal spends one lie at the repeat. Thus L more answers are necessary. There are at most d+1 left, forcing d≥L−1.

## S-FOUR-013 · Dyadic products with fixed k≥2, corrected in 074

For n=2^L and k≥2, write Q as in 011. The following are sufficient for T_d=d(L+2k)+k:

    d≥5k+7,   2d+k≥L+1,   2(d−k)≥Q+max(0,L−d).

The initial assertion of necessity at d≥L−1−k is withdrawn. In particular the sufficient conditions above reach smaller dimensions. Section 074 gives the failure mechanism and the surviving lower bound.

**Tail trick.** In t≥4k+2 questions one can resolve up to 2^(t−1) fully spent ordered values on one side of a pair of adjacent exceptional values each with ≤k lies left. Assign the spent values distinct t-bit words in order, using only words whose first 2k+1 bits have a majority pointing away from the exceptional end. Exactly half qualify. For the initial bits use prefix cuts on the spent list with both exceptions always on their own end. If the majority points away, both exceptions are impossible and the remaining bits finish the spent list. Otherwise only the pair remains. For the latter branch require t≥4k+2, as used here, so 2k+1 further votes suffice. Empty prefix cuts can be simulated if constant.

**Schedule before the final three rounds.** Use 009's balanced paths and 011's fewest-check order until every digit has k−1 exterior and k−2 sibling repeats (2k−3 checks, exterior first). If any conflict occurs during this stage, use the removal strategy of 011 throughout thereafter. At that first conflict t≤2k−4 and every other digit gives two savings. Each such removal pays Q and leaves at least max(0,L−d) spare by hypothesis. Thus even the terminal exterior case of 011 is covered, since its possible shortfall is L−d. The 011 potential accounting does not otherwise need d≥L.

**Last three rounds without an early conflict.** For each digit the exterior side has one block across the last path cut in that direction (excluding the sibling split), where values disagree with just that one original answer. On the sibling side beyond the sibling itself there is likewise a block disagreeing only at the sibling split and the last earlier cut in that direction. Absent blocks count as empty. These are precisely the opposite subtrees at the last left and last right turns before the final split: turning there and then following the observed path forces all later pre-final answers to agree, since they point back toward that subtree. Any more distant value disagrees at an additional cut. Thus each block has size ≤2^(L−1), and the smaller has size at most two. Indeed one of the pre-final cuts is the penultimate cut, whose opposite subtree has exactly two leaves. If the other block is absent it is smaller still. After the scheduled repeats either block costs exactly k disagreements. The sibling itself costs k−1. No other change survives.

Round A checks the incident boundary facing the larger block for every digit, B checks the other one, C checks the sibling again. These complete exactly k repeats on each boundary. Stop at the end of the first round containing a conflict. A conflict always costs at least one lie on that digit, including when its proposal is wrong.

* With multiple conflicts in A or B no block can survive, since a block spent k before A. Only conflicting digits may change to siblings: a nonconflicting digit would need at least k−1 lies in addition to two conflicts. At most k pairs need resolving. To avoid any quadratic cost, note that a changed sibling needs k−1 pre-round lies and at least one other conflict. Hence with ≥3 conflicts all proposals stand, and with two conflicts just two pairs require 2(2k+1) votes at most, within the remaining d+k.
* With one conflict only its facing block can survive. All other digits are correct after B, since each sibling then costs k in the absence of conflict. After A, other digits might still be siblings at cost k−1. In this A case first ask whether the conflicting value lies in its facing block or farther out, keeping the sibling and proposal together. A yes leaves every other proposal correct: any exceptional value on the conflicting digit now used at least two lies, and its block already spent k. Apply the tail trick with L slots to that digit. A no eliminates the spent block. There are now only pairs everywhere. One more sibling check per nonconflicting digit with just k−1 prior disagreements required for change either confirms it (cost k for change, impossible) or identifies another conflict. In the latter case resolve at most two pairs as above, with three conflicts forcing all proposals. These expenses fit 2d+k after A, since 2d+k≥L+1 and d≥5k+7.
* After B with one conflict, the tail trick with 4k+2 slots covers the smaller block and the two exceptional values. The budget is d+k≥4k+2. After A and B without conflict, use the sibling finish of 009.

Under the stated hypotheses d≥5k+7 covers the stated two-pair votes even after paying one screening check per digit and the block test. This completes 013.

## S-FOUR-014 · Every lost square can carry a digit simultaneously

Use **all h−1 squares** of 115R/R-ONE-009, with the construction of 001 on every square. Here are the details extending 004 even when two starts share a fractional sum. An integral difference of sums implies equal coordinate fractions: subtract an integer imaginary shift so the difference is r(1−i), then q times this difference is integral, forcing r integral by gcd(a+b,a−b)=1. The starts now differ by a nonzero integer vector of length <√2 by the center argument of 115/TWO-09. They are adjacent, with at most two in a group. Conversely distinct groups share neither a row nor a column by 004. This recovers the relevant rectangle of 115/TWO-18 directly.

A double group fills a 3 by 2 rectangle after possibly swapping axes. Write m=n−1. Its three column totals are m,2m,m and the two row totals are 2m,2m. Let x be the lower left count and y the upper right. Each ranges independently from 0 through m: the lower row is (x,m−x+y,m−y), the upper row (m−x,m+x−y,y). These formulas give all feasible tables. In increasing order the four sum bins are

    x, 2m−2x+y, 2m+x−2y, y.

Thus all h−1 coordinates have direct individual cuts, and the two middle bins give extra mixed comparisons. Zero margins exclude all outside cells. This is an exact fiber at population 2m(h−1).

## S-FOUR-015 · Coupling costs nothing and saves nothing for binary digits

With n=2, **T=(h−1)(k+1)+k** even allowing every mixed sum-bin cut. The outer bins give the repeated-vote strategy of 004. At 00 the only additional nonconstant tests up to reversal are singleton indicators of 01 or 10. No test distinguishes both 01 and 10 from 00. Consequently those two neighbors need disjoint sets of k+1 questions. Single groups require k+1 as well. Follow the all-zero truth until all alternatives are excluded, then use the last-exclusion argument of 004 with whichever alternative was excluded last. The extension applies to arbitrary predicates since that alternative had exactly k disagreements just before the final question.

Finite check: Duck 2.3.5 core 0.11.3, GEN3_COMPLEX_PRODUCT at 128 bits, FOUR_RECT_BINARY, rectangle.json and rectangle.submitted.json, rectangle.return. COMPLETED, CERTIFIED_ENCLOSURE, equal endpoints, no control_outcome returned. Multiplying the affine coefficient rows of 014 by columns (1,x,y) in order 00,01,10,11 returned rows 0011,2301,2031,0101 (digits denote individual entries). This directly lists all possible cuts.

## S-FOUR-016 · A five-query certificate for two trits

Here a truthful certificate is a decision tree followed only on truthful paths, each leaf ruling out every alternative even if that alternative may use k lies. A missing branch signals a conflict. This differs from decoding a corrupted transcript directly.

For the mixed rectangle of 014 at n=3 the optimum truthful cost for k≥1 is **2k+3**. Any first test leaves some entire horizontal or vertical three-point line unsplit. This holds for axis cuts. For x−2y the two horizontal extreme rows project into [0,2] and [−4,−2], so no threshold splits both. Exchange axes for the other mixed test. The middle of an unsplit line still needs k+1 cuts separating each endpoint, disjoint since tests are monotone on the line.

For the upper bound here is a tree at k=1. Each row gives a truthful answer prefix and the next cut, 1 meaning ≥. Write X=x, Y=y, U=x−2y, V=y−2x. Stop after the listed leaf words. Treat all missing branches as alarms.

    empty X1
    0 Y1    00 X1    000 Y1    01 Y2    010 Y2    0100 U−1    011 U−3
    1 U0    10 U−2   100 X1    1001 U−2    101 U−1    1010 X2    1011 V−1
    11 U1   110 Y1   1101 U0   111 X2      1110 X2    1111 U2

    point 00   01    02   10    11    12    20    21    22
    word 0000 01000 0110 11100 10111 10010 11111 11011 10101

Check each word against the nine points along its own cuts. The named point has zero disagreements and all others have at least two. For each additional lie append two tests isolating the proposed point. Corners use one axis cut on each coordinate. The center has unique U value −1. The points (1,0),(1,2) have unique U values 1,−3, and (0,1),(2,1) have unique V values 1,−3. Two bounding cuts isolate a unique projection. Thus each pair of matches costs any alternative another lie.

Independent finite search: the installed observation-policy menu has no minimax truthful-certificate operation on a custom four-direction rectangle with adversarial disagreement budgets. Python truth.py enumerates all cuts and retains at each point max(0,k+1−disagreements). Only children with some entry k+1 are truthful. Minimize one plus maximum successor depth, ignoring unchanged moves. Terminal states have a single positive entry. Run python3 truth.py 3 1 and python3 truth.py 3 2. Logs truth31.log and truth32.log give depths 5 and 7, respectively 2070 and 18196 distinct cached states. The independent check_tree.py reads the printed tree directly. check_tree.log verifies zero diagonal and off-diagonal minimum two.

## S-FOUR-017 · Exact ternary price on the entire carry fiber

Let S be the number of single-square groups and D the number of double groups in 014. Then S+2D=h−1. For k≥1 the full cost of recovering the ternary table is

    T = (2k+2)S + (2k+3)D + k.

The lower bound follows by summing truthful costs with the interleaving argument of 002 and the terminal extension of 015. Alternatively, choose the middle of an unsplit line at the first test of each double. Single groups choose the middle trit. This forces the indicated costs even with interleaving.

**A reserve supplied by geometry.** There are always at least four singles. For h≥13 the four points (±1±i)/(2q) are permitted centers: q times a center belongs to q(1+i)/2+Z[i], and their norm 1/√(2h) is below 1/2. No unit axial neighbor lies in US, since after undoing U the neighbor displacement has some coordinate ≥1/√2 and the central offset is ≤1/√(2h), leaving more than 1/2. By 014 these centers are alone. For h=5 the four squares have distinct fractional pairs by 115/TWO/fibers.txt row (2,1), so all are singles. These exhaust h<13 by the primitive opposite-parity conditions.

**Use doubles first.** Each attempt follows the five-question tree. An alarm discards the attempt at cost ≤5 and certifies at least one lie. On reaching a proposal, ask the two isolating tests of 016 in rounds. A success means both match. Write s,f for success and failure counts. Accept at s=k−1 (immediately if k=1). A wrong proposal would have required two lies in the tree and at least one per success, impossible. Restart when f=s+2. A restarted run has spent at least s+2 lies: if the proposal is correct, each failure required one, otherwise the tree plus the successes required that many. Cost ≤5+2(2s+2)≤5(s+2). An accepted attempt costs ≤2k+3+2f with f certified lies. Stop rules terminate since s and f are bounded before stopping.

Let b be the sum of these disjoint certified lie counts, counting one for each early alarm. Then b≤k and the doubles cost ≤(2k+3)D+5b. Solve the remaining single trits by 004 at allowance k−b, spending ≤2(k−b+1)S+k−b. Since 2S+1≥5 this pays every restart. This establishes the formula. Relative to separate trits, each rectangle saves **2k+1** queries. At k=0 the cost is 2S+4D by local truthful tree depths (nine states require four questions) and direct axis search.

Example: 115/TWO/fibers.txt row (5,2) has 28 squares and 24 fractional pairs, hence D=4 and S=20. With one lie the mixed price is 101 versus 113 with just the individual trit cuts.

## S-FOUR-018 · From local truthful trees to exact global decoding

Let n≥3, L=ceil(log₂ n), and let C(n,k) be the optimal truthful certificate depth of one double under the four directions of 014. Then whenever S≥k(L+2k) and 2S+1≥C(n,k),

    T = S(L+2k) + D C(n,k) + k.

Use 002's interleaved truthful lower bound and 015's terminal extension. For the upper bound run optimal truthful trees on doubles, discarding the attempt and restarting at any missing branch. The missing answer is counted within the tree depth and certifies a lie. If b restarts occur the singles have allowance k−b. 

A second sufficient size condition replacing S≥k(L+2k) is S≥max(L,ceil(Q/2)+k) for k≥1, with Q of 011, since Q is nondecreasing in k. Under the displayed hypotheses 009 directly gives the singles cost S(L+2(k−b))+k−b. The decrease (2S+1)b pays for the discarded trees. When k=0 use direct balanced search for the singles and optimal truthful trees for the doubles. For n=3 or 4 the singles cost follows from 006 for every positive S so only 2S+1≥C is needed.

Both conditions hold eventually in h at fixed n,k. Indeed C≤2(L+2k) by two ordinary truthful searches. Put δ=1/√2−1/2. Every allowed center of norm <δ is alone by 017. The half-shifted square lattice of centers has mesh 1/√h. Its cells around centers of norm <δ cover the disk of radius max(0,δ−1/√(2h)) up to its boundary, so

    S ≥ π h max(0,δ−1/√(2h))².

This gives an explicit sufficient regime. It also works when n,k vary.

## S-FOUR-019 · Eight directions of disagreement

For n≥5 and r=k+1,

    ceil(8r/3) ≤ C(n,k) ≤ 2L + 8 ceil(r/3).

At a point at least two steps from all edges, consider the eight neighbors displaced by ±(1,0), ±(0,1), ±(1,2), ±(2,1). Each available comparison is constant on one antipodal pair and can separate at most one member per other pair from the center. At least 8r separations are necessary. For the upper bound find a proposal by truthful axis search, then test both bounding cuts of each of x,y,U,V around the proposed value, repeating the eight tests ceil(r/3) times. No two of these four linear forms have the same kernel, so every different point disagrees on at least three cuts per round. Constant cuts may be omitted.

Consequently along any regime with k growing, L=o(k), n≥5 and enough single groups for 018, each double costs (8/3+o(1))k against (4+o(1))k under separate axis cuts. The savings are asymptotically one third of that part of the verification cost.

## S-FOUR-020 · Search and verification costs add uniformly

For n≥5 strengthen 019 to

    ceil(log₂ M²) + ceil(8(k+1)/3) − 8 ≤ C(n,k),
    M = 1+floor((n−5)/4).

Restrict truthful inputs to points with coordinates 2,6,10,… up to n−3, retaining the full alphabet for rivals. Compress the truthful decision tree by removing cuts constant on the then-surviving restricted points. A deepest restricted path makes at least ceil(log₂ M²) useful comparisons. Along this path any question separating one of the eight neighbors is within three projection units of the chosen point, because each tested form takes absolute value at most three on those displacements. For a fixed form and side, only the first such near cut can split the restricted population. Its values differ by multiples of four, so the first cut has removed all possible points on that side with unequal value. Thus at most eight useful comparisons can also contribute to the 019 lower bound. This yields

    C(n,k) = 2 log₂ n + 8k/3 + O(1)

with an absolute error bound independent of both parameters. For qualifying S in 018 this gives the global cost up to O(D) with the S term and terminal k exact.

## S-FOUR-021 · The four-level exception

For n=4 the coefficient changes to 5/2. At (1,1) the five alternatives 00,01,10,23,32 can be separated at most two at a time by a single threshold of any of the four forms (check each side). Hence C≥ceil(5r/2). Conversely after four truthful axis queries, every point can be confirmed twice with at most five cuts. Write +F for a cut separating all strictly larger values of F from the proposal and −F for strictly smaller ones. Swapping coordinates and simultaneously reflecting both coordinates preserve the allowed cuts. Representatives and double covers are

    00,01   twice each of −U,−V
    02      twice each of +V,−V
    03      twice −V
    11      +Y,+U,−U,+V,−V
    12      −X,+Y,+U,+V,−V

Each rival is covered twice, as can be checked by substitution. Thus C≤4+5 ceil(r/2). The finite cover search cover.py and cover.log independently enumerate minimal separating sets and matching packings by integer compositions. The k=1 minimax check python3 truth.py 4 1 gives C=6 in 45066 cached states (truth41.log), so 018 gives 4S+6D+1 on every such rotation.

## S-FOUR-022 · Exact four-level law and a parity obstruction

For n=4 and r=k+1≥2,

    C(4,k) = floor(5r/2)+1.

At point 12 take the two five-rival sets {00,02,13,11,33} and {00,02,13,22,33}. Each cut hits at most two in either set. When r is even, attaining 5r/2 demands every question hit two in both sets. By direct substitution the simultaneous tight cuts are

    X1, Y3, U−3, U−2, V0, V1.

At 21 swap the two axes and swap U,V. The resulting sets of tight cuts are disjoint. The initial support enumeration is in tight.py. The first question therefore wastes at least one required separation on some truthful path. This gives the displayed lower bound also for even r. For odd r rounding suffices.

The two finite base trees of truth41.log and truth42.log cost 6 and 8 for r=2 and 3, respectively. At each increase of r by two append the five tests of 021 (pad shorter lists if desired). These achieve the lower bound. The upper argument uses only these finite trees, not the optimality of their generating search. Each logged node consists of prefix, remaining depth, cut (a,b,t) testing ax+by≥t, and residual requirements in lexicographic point order. A missing branch is a restart. Independent replay is in verify_four.py and verify_four.log. The larger search python3 truth.py 4 2 visited 1,260,586 distinct states under a 900000 KiB virtual memory limit.

By 018 the full price is (2+2k)S + (floor(5(k+1)/2)+1)D + k if 2S+1≥C. The distinction between 021 and 022 is that a cover chosen after learning the digit pair can achieve 5r/2 at even r, while the common initial question cannot.

## S-FOUR-023 · Remove the four-level size restriction

The 022 formula holds **for every primitive rotation**. Use the 6- or 8-query tree with base separation r₀=2 or 3 according to parity. A missing branch costs ≤8 and certifies one lie. Then run the double-cover rounds of 021. Stop after s=(r−r₀)/2 successes, a success requiring every test to agree with the current proposal. Restart as soon as the number f of failed rounds reaches r₀+2s, where s counts successes so far. At restart at least f lies occurred: a correct proposal requires one per failed round and an incorrect one requires r₀ in the tree plus two per successful round. The attempt cost is at most

    8+5(s+f) ≤ 9f,

since f=r₀+2s and 4r₀≥8. An accepted proposal is correct by separation r and costs ≤C+5f. Count the certified disjoint lies b as in 017. Overhead ≤9b is paid exactly or better by the single groups since 2S+1≥9. Thus for k≥1,

    T = (2k+2)S + (floor(5(k+1)/2)+1)D + k.

At k=0 axis search and the 16-state lower bound give 2S+4D.

## S-FOUR-024 · A uniform threshold independent of the lie allowance

For separate counters of sizes n_i≥3, the exact law of 009 holds already for **d≥L+4 for every k≥1**. The key is to count the net agreement of votes on an incident boundary. A contradiction can then be carried along until it has paid for its own restart. This improves 009 in its dependence on k. The sharper sufficient bounds of 012–013 still apply.

After the balanced padded searches, keep a proposed digit per counter. Maintain a residual budget q initially k and two positive heights per digit, initially one. For each digit the bookkeeping has deducted a baseline disagreement count from every possible value. The proposal costs at least zero more, and a value across an incident cut costs at least that cut's height more. On the sibling side, values beyond the sibling cost at least one further disagreement by the earlier split in 009. Summing the baselines gives k−q. A missing exterior direction uses simulated confirming replies.

At ordinary decision points all heights are t or t+1, t their minimum. At t>q finish. Otherwise select a minimum height, giving exterior priority. Repeat that cut. A confirming vote increments the height. An opposing vote decrements both the height and q: on the proposal side everyone pays one more, and on the other side the old height permits that deduction. End this episode on first reaching height t+1, zero, or a height greater than the current residual. Denote by q the budget at episode start, a the number of confirmations, m the number opposing, g=q−t≥0. The height is t+a−m, residual q−m. Consequently a≤g+1 and m≤q.

Use the remaining comparison allowance

    P = q + Σ_cuts (q+1−height).

At entry this is nonnegative and initially equals k+2dk. If the episode ends positively with q−m<t, all proposals are determined. Cost a+m≤g+1+q fits P since the selected cut alone contributes g+1. Otherwise the positive endpoint must be t+1. P drops by (2d+1)m+1 against expense 2m+1. A first such episode with m>0 banks at least L spare questions. Raising the common minimum by one does not change the potential definition.

**Zero endpoint.** Here m=t+a≥t. Discard the digit's record, retaining its certified baseline. All other heights are t or t+1.

* If q−m<t the other digits are correct. Search the discarded digit by balanced splits with each response obtained by 2(q−m)+1 votes. Cost including the episode is ≤q+g+L(2g+1). For g≥1 this fits P≥q+2dg. For g=0 it costs ≤q+L. Use the bank if present. Without a previous opposing episode, a selected exterior cut still has all d sibling slots unused in this round. If it is a sibling cut, every exterior has height t+1. The only possible change is to the sibling, since crossing beyond costs one extra. At zero residual one comparison suffices, paid by the selected cut's slot.
* If q−m≥t, then g≥t. Rebuild the discarded digit to heights t,t at a cost of at most L+2(t−1)+(L+2)f where f additional baseline units are deducted. The construction is below. If q−m−f<t all heights exceed the residual and we finish. Since f≤q−m≤g and a≤g, total cost ≤q+g+L+2g+(L+2)g fits q+2dg. Otherwise return to ordinary scheduling. The sum of heights is restored exactly and P drops by (2d+1)(m+f). The episode plus rebuilding cost at most 2m+L+2t+(L+2)f. Since t≤m this leaves at least L spare. A previous bank is never needed again after termination.

**Rebuilding lemma.** Run a fresh balanced descent. In paired checks of both incident boundaries let s count agreeing pairs and u pairs with at least one disagreement. Stop at s−u=t−1 or u=s+1. In the latter case discard and try again. Every value paid at least u: the proposal through the failures and every alternative through the descent and s successes. Expense L+4u−2≤(L+2)u for u≥1 and L≥2. In the former case keep the proposal, deduct u, and retain height t on each side since alternatives cost at least 1+s, with the extra split beyond the sibling preserved. Expense L+2(t−1)+4u. Summing u over attempts gives f and the stated cost. Positive baseline deductions are bounded by the original allowance, so neither the rebuild nor the scheduler can continue forever.

This also replaces the size condition S≥k(L+2k) in 018 by S≥L+4, still requiring 2S+1≥C(n,k).

## S-FOUR-025 · The entire reduction can be made uniform in k

For n≥5 the exact reduction 018 holds for every k when S≥40L+500. A simpler alternative is S≥4n+4. Both replace **both** size conditions in 018. These are sufficient bounds.

First put an optimal truthful tree for a double into the following form. Ask only useful splits until truthful isolation, then perform the remaining certificate cuts. A constant-on-current-list query can always be postponed down its truthful continuation, appending it to each descendant leaf without increasing the truthful depth. There are at most 8(n−1) useful splits on any path, counting all distinct thresholds of the four forms. After isolation, a test can be strengthened to the closest bounding cut of its form on the same side. Thus only eight types need repetitions.

Suppose useful depth is bounded by p. Validate in rounds, asking once each type still owed a confirmation. A round succeeds if all match. Count a failed round without crediting any of its matches. Let s be successful and f failed rounds. Accept on completing the certificate. Restart when f=s+1. At restart the proposal would have spent at least f lies. Every alternative also paid at least f: either all its separating types have finished, costing at least k+1 together with the useful splits, or some such type was present in every successful round, and the useful splits already cost at least one. For the first case note that if s≥k then every alternative already costs at least k+1 by the same dichotomy, so accept at s=k as well. Thus f≤k at restart. Cost per restart ≤p+8(2f−1)≤(p+16)f. An acceptance costs at most C+8f, certifying f lies. A truthful split here always has two nonempty truthful children, so cannot alarm before isolation. As in 017, singles pay this cost when 2S+1≥p+16 and S≥L+4 by 024. The crude p bound gives the second condition claimed in the heading.

**A logarithmic useful depth suffices.** On any path to a point at least two steps from every edge, only 24 distinct thresholds can separate any of the eight rivals of 019 (three per side per form). Hence useful depth is at most C−ceil(8r/3)+24≤2L+30 by 019. If a nonisolated node still exists after 2L+31 useful steps its surviving targets are all within one step of some edge.

Such an edge target has a double cover of length five on arbitrarily large grids. By symmetry assume x≤1. Use −X,+Y,+U,−U,−V. For displacement (a,b) with a≥−1, if a−2b=0 and the displacement is nonzero then b>0 and b−2a<0. Otherwise one U cut hits, and at least one of a<0, b>0 or b−2a<0 holds. This verifies the double cover. Thus replace every such subtree by fresh balanced axis searches and 5 ceil(r/2) verification cuts. This is within the optimal budget whenever

    4L+31+5 ceil(r/2) ≤ ceil(8r/3),

in particular for r≥24L+210. Recompress truthful constant cuts after replacement. The useful depth then is at most 4L+31. For smaller r use p≤C≤2L+8 ceil(r/3)≤66L+560. Both fit S≥40L+500. This argument bounds the cost without having to know which optimal tree the minimax search returns. Finite exploratory edge enumeration: edge.py and its output edge.log. The displacement argument covers arbitrary n.

## S-FOUR-026 · An exact arithmetic progression from a weighted search

For n≥5 define W(m) on the m by m grid, m=n−4. It is a **lie-free** minimax search with unequal integer charges. Allow cuts of X,Y,U,V as in 016. For a target z let j≥1 be the number of integer steps in the tested form needed to cross the threshold from its side. Charge per cut

    X,Y: 0,2,3,3,… at j=1,2,3,4,…
    U,V: 0,1,2,3,… at j=1,2,3,4,…

Minimize the maximum total charge over truthful paths identifying z. Then for r=k+1≥24L+240,

    C(n,k) = ceil((8r+W(n−4))/3).

Thus the entire verification price gains **exactly eight comparisons every three additional lies**, with its rounding phase determined by one search independent of k. The right side is a lower bound at every r.

**From adversarial answers to charges.** Look only at the interior targets with complete eight-rival neighborhoods of 019. A query hits h of the eight rivals when it separates them from the target. For an axis the absolute nonzero steps among the four antipodal pairs are 1,1,2. For a mixed projection they are 1,2,3. Hence the charge is precisely 3−h. On any truthful certificate path of length t, the total number of hits is at least 8r. Restricting to interior targets and dropping constant questions gives a weighted identification tree. Thus 3t≥8r+W on some path.

**The local completion.** Start with an optimal weighted tree, deleting constant questions. It has W≤6L by balanced axis search, so every path has length p≤2L+24: only 24 distinct thresholds can hit any rival on a given path. For a candidate interior target, let e_i be the hits already paid on each rival. Then 0≤e_i≤6 by distinctness of thresholds and the sum of absolute projection steps.

Order the verification cuts cyclically as +X,+Y,−U,+V,−X,−Y,+U,−V. Each rival is hit by one consecutive triple, and all eight triples occur. Indeed starting with (2,1) the triples are (−V,+X,+Y), (+X,+Y,−U) for (1,2), then (+Y,−U,+V) for (0,1), and (−U,+V,−X) for (−1,0), followed by opposites. Index the rivals by the start of their triple modulo eight.

Set b_i=r−e_i, increasing one entry by 0,1 or 2 so the sum is divisible by three. Put B=Σb_i/3. The exact integral solution

    y_i = b_i+b_(i+3)+b_(i+6)−B

satisfies y_i+y_(i+1)+y_(i+2)=b_i by summation, with Σy_i=B. It is nonnegative: B≤ceil(8r/3) and y_i≥r/3−19. Use y_i copies of the corresponding cut. Any nonzero displacement on a kernel ray is hit by its full triple. Every other displacement is hit by four orientations, contributing ≥4(r/3−19)≥r. Total length is p+B=ceil((8r+path charge)/3).

**Covering edge targets.** Follow the same tree on the full domain. At an interior leaf ask one of each of the eight completion tests first. Any edge target must disagree with the proposed interior point on at least one. On first disagreement no interior target remains truthful. Do fresh balanced searches and the edge double cover of 025, spending at most 4L+32+5 ceil(r/2) in total, within ceil(8r/3) under the stated hypothesis. Missing truthful branches in the certificate phase are alarms. This establishes the upper bound without assuming that the input was promised to be interior.

## S-FOUR-027 · Native inverse check and a shifted control

Duck 2.3.5 core 0.11.3 at 128 bits, GEN3_COMPLEX_PRODUCT. In triple_gen.py the triple matrix with offsets 0,1,2 multiplies the scaled inverse (three times the incidence at offsets 0,3,6 minus the all-ones matrix). FOUR_TRIPLE_GOOD returns 3I. Moving the last offset to 5 in FOUR_TRIPLE_OFF returns **three times the shift by five**, row i having its sole nonzero entry at i+5 modulo eight. The wrong inverse preserves totals but assigns obligations to the wrong rivals. Both were ordinary product tasks, COMPLETED with CERTIFIED_ENCLOSURE and no control_outcome returned. triple_read.py checks equal endpoints and zero imaginary parts, printing receipt hashes and matrices in triple_read.log. triple_GOOD and triple_OFF each have .json and .submitted.json inputs, truncated .return displays and complete .full returns copied from native_returns.

## S-FOUR-028 · The first sixteen weighted prices

For m=1 through 16 in order the exact finite minimax values W(m) are

    0 0 3 3 4 5 7 7 8 8 9 9 11 11 12 12.

The installed policy planner has no point-specific path charges in the adversarial minimax objective. The independent Python enumeration bitweight.py m keeps a bitset for each remaining budget. Try each distinct splitting integer cut. Subtract its charge on every point and reject any negative balance. Both children must win with their own surviving budgets. Empty split directions cannot help since charges are nonnegative. Singleton states win. Search budgets from zero. Logs b1.log through b16.log contain optimum, final-budget cache statistics and witness trees. replay_weight.py recomputes all path charges by explicit hits on the eight rivals and checks the splits, partitions and attained maxima (replay_weight.log). The earlier point-list version weighted.py agrees for m≤12 (w1.log through w12.log, children stored by size). At m=13 the point-list version exhausted a self-imposed 800000 KiB virtual-memory cap (weighted_failure.txt, empty w13.log). The bitset version cleared the cache between budgets and completed through 16 under 1100000 KiB. These are two encodings of the same recursion.

## S-FOUR-029 · A second integer progression

W(2m)≤W(m)+6 by first locating one of four equal quadrants. Also W(m)≥6 log₂ m−40. A deepest path in a compressed tree has depth at least 2 log₂ m, and the total discount from charge three is at most 40: sum the absolute changes of the four forms over the eight rival displacements. These totals are 4,4,6,6 on one representative of each antipodal pair. Thus W(2^j m)−6j is a bounded-below, nonincreasing integer sequence. It is eventually constant for every fixed positive integer m. Combining with 026, doubling n−4 eventually adds exactly two comparisons to C at a common lie budget sufficiently large for both sizes. This says nothing about the onset of constancy from a single observed equality.

## S-FOUR-030 · The onset is uniform in alphabet size

The exact formula of 026 holds already at **r≥180 for every n≥5**. Two refinements remove the alphabet-dependent threshold.

First put E=Σ e_i on the weighted path and let J=e_i+e_(i+3)+e_(i+6). In the inverse expression y_i, rounding up the obligation sum costs at most 2/3. Hence

    y_i ≥ r/3−J+E/3−2/3 ≥ r/3−12−2/3,

since E≥J and J≤18. This gives positive counts and 4 min y_i≥r at r≥180. As in 029, p≤(W+40)/3.

Second, take a weighted leaf and retain every point in the full grid consistent with its path. Exactly one point is interior. In every column the integer lower and upper y bounds from nonvertical cuts and the square domain are maxima or minima of rounded affine functions of x with slopes of magnitude ≤2. Thus each bound changes by at most four on moving two columns, even if the resulting interval is empty. Clamp any occupied outer column to [2,n−3]. The vertical constraints still hold since the column of the interior proposal also satisfies them and the clamped column lies between. In the clamped column at most five rows are possible (at most four outer and one interior). The original column therefore contains at most 13 possible rows. The identical bound holds on exchanging axes. At most 57 columns can occur: four outer columns, one interior point and four outer rows of at most 13 points each.

Use the four axis checks from the positive completion counts first. On a mismatch the true point on this truthful path must be an edge point. Locate its column among at most 57 by six cuts, then its row among at most 13 by four more. Use the edge double cover. Total cost is at most

    (W+40)/3 + 4 + 10 + 5 ceil(r/2) ≤ (W+8r)/3

for r≥180. This establishes the uniform onset. The bound is sufficient. Optimal onset remains a finite-residue question for each alphabet.

## S-FOUR-031 · Exactly when two invisible changes share a group

115R/R-ONE-010 retained the failed one-square-per-group guess at (5,2). The general answer is simple. Under the primitive rotation conditions of 014, **repetitions occur exactly when b>1 and a−b>1**.

Put c=a−b and q=a+ib. Let z be a square center. Then qz lies on the half-shifted square lattice and z lies inside US. Undoing the rotation and multiplying by h sends z to q²z. Translate by h(1+i)/2. This maps possible centers bijectively to qZ[i] in (0,h)²: the translated shift divided by q is (1+conj(q))(1+i)/2, an integral Gaussian number by opposite parity. A horizontal neighbor advances by q²=(a²−b²)+2abi. Therefore the horizontal pairs correspond exactly to

    u+iv=q(x+iy),   0<u<2b²,   0<v<c²,   x,y integers.

Quarter rotation gives just as many vertical pairs. No group contains three centers by 014. Thus D is twice this count. Equivalently for each integer u in the interval retain the residue v≡b a^(−1)u modulo h if it lies in (0,c²). The modular inverse exists by coprimality. The rectangle's upper right corner is q(b+i(a−2b)), so inversion through its center pairs the points without a fixed point (c odd). Hence D is divisible by four.

Necessity follows from 0<x=(au+bv)/h<b and 0<v<c². For sufficiency assume b≥2 and c≥3.

* If a<2b² and b<c² take x=1,y=0.
* If a≥2b² take x=1,y=floor(a/b). Then u is the nonzero remainder and 0<v≤h/b<c², because (b−1)h>2ab².
* Otherwise b≥c². Take x=floor(a/c), y=1−x. Now v=a−cx is a nonzero remainder, u=(a+b)x−b>0. Since b≥9, x≤b/3+1≤4b/9 and a+b≤7b/3, giving u<2b².

This also describes the operational benefit of a repeated group. The ternary savings of 017 are positive precisely off the two parameter families above.

## S-FOUR-032 · How much of the population can benefit?

Let A=(a²−b²)/h and B=2ab/h. Uniformly as h grows,

    D/h = 2(1−A)(1−B) + O(1/√h).

Indeed qZ[i] has cell area h and circumradius √(h/2). The rectangle count differs from area divided by h only through a boundary strip of that radius, whose area is O(h^(3/2)). With A²+B²=1 the main term equals (A+B−1)². Its maximum 3−2√2 is approached by taking a=2^j and b a nearest odd integer to (√2−1)a. Thus the maximal limiting fraction of invisible coordinates in coupled groups is 6−4√2. For k≥1 the limiting maximal fraction saved on ternary comparisons relative to separate axes is (3−2√2)(2k+1)/(2k+2) at fixed k.

This continuum maximum need not bound finite D/h. At (23,10), D=108 and h=629, giving 108/629>3−2√2. The independent scan groups.py and groups.log checks 6596 admissible pairs through a=180 including this case and all seven 115/TWO/fibers.txt examples. It uses integer slices 1≤x<b with y above max(floor(ax/b)−2b,floor(−bx/a)) and at most min(floor((ax−1)/b),floor((c²−bx−1)/a)). No floating point enters the counts. The record display uses floating ratios only to choose lines for printing.

## S-FOUR-033 · Exact mixing count in logarithmically many divisions

With t the least positive residue b/a modulo h, take n₀=2b²−1 and F(n,H,T,V)=Σ_{0≤j<n} floor((Tj+V)/H). Then

    D=2[F(n₀,h,t,t)−F(n₀,h,t,t−c²)].

Subtracting the floors detects precisely the residues of 031, as zero cannot occur. Extract the Euclidean quotients of T,V first, adding their contributions times n(n−1)/2 and n. For normalized residues let z=floor((T(n−1)+V)/H). If z≤0 stop. Otherwise count levels 1 through z, reversing the level order in the ceiling correction, to get nz+F(z,T,H,V−Hz). The modulus pair follows Euclid. This uses O(log h) divisions, counting arithmetic operations rather than bit complexity. Independent floor_groups.py and floor_groups.log match groups.py throughout all 6596 cases and give five growing power-of-two examples through a=2^128. The installed menu has no mixed-group floor-sum operation.

## S-FOUR-034 · A Pell family counts the preceding rotation

Start at (a,b)=(2,1) and replace (a,b) by (2a+b,a). Then **D is exactly the previous norm minus one**. With e=a−2b nonnegative the predecessor is (b,e), including (1,0) at the start. Thus D=b²+e²−1. For example the norms 5,29,169,985,5741 give D=0,4,28,168,984. The sequence approaches the maximal limiting mixing fraction, since a/b tends to 1+√2.

Here are details of the floor cancellation. The first two pairs follow from 031 and 032. Thereafter put f=b−2e, so a,b,e,f are consecutive Pell terms in reverse order, and δ=ae−b²=±1. In the rectangle slices of 032, the upper integer endpoint at x is

    H(x)=min(2x+floor(ex/b), e+floor(b(b−x)/a)).

The second floor uses c²=a(a−2b)+b², with b(b−x) nonzero modulo a. For 0<j<b, floor(bj/a)=floor(ej/b) because the arguments differ by j/(ab)<1/b and ej/b is nonintegral. The switch of the two real upper bounds occurs at bc²/h=(b−e)/2+(a+b)δ/(2h). Since b−e is odd and the correction is smaller than half, the first term applies through l=(b−e−1)/2.

Let P(b,e)=Σ_{x=1}^l floor(ex/b). Then 4P=(e−1)(f−1). Indeed l'=floor(el/b)=(e−f−1)/2 by e²+2be−b²=±1 and opposite parity. Sum by levels to get

    P(b,e)=ll'−l'(l'+1)−P(e,f)=l'(f−1)−P(e,f).

The identity follows by induction from (b,e)=(2,1), where f=0 and both sides vanish, using the next term e−2f. Finally the slice count at x is H(x)+H(b−x)−e+1 by central reflection. Summing with floor(ej/b)+floor(e(b−j)/b)=e−1 gives

    D/2=2l(l+2)+4P(b,e)+2e²=(b²+e²−1)/2.

Hence for a ternary population with k lies the exact query savings in this family are (2k+1) times the preceding lost dimension for k≥1.

## S-FOUR-035 · Two ticks recover every labeled digit after the clock forgets its orientation

The shared-shift experiment in S-THREE-010 recovers general real histograms with uniform within-bin rates up to rotation at worst block length N. Here the rates are atoms, with a constrained support and pooled mass. The geometry of 014 changes this to **two ticks for the full labeled table**, with no reference pulse and no added atom. Use the atom reader of S-TWO-001 (116/ONE-338–339, 116R/R-TWO-066–067) and the uniform rotation shared only within a block. Here measurements use fresh samples from the law, not the count-oracle comparisons of 002.

Let d=h−1, N=2d+1. Use the full fiber of 014 with arbitrary real digits between 0 and m, m>0, normalizing by 2md. Assign the selected sum categories to atoms j/N for j=1,…,d in fixed known order: take the lowest bin for a single and both extreme bins for a double. Assign all remaining categories to zero. Thus the probabilities satisfy

    0≤p_j≤1/(2d) (j>0),   p₀=1−Σ_{j>0}p_j,   P(z)=Σ_{j=0}^d p_j z^j.

Choose a uniform hidden J modulo N once per block. Each tick draws an independent atom from p and adds J/N modulo one, then makes a binary equality comparison with fresh uniform phase. Every one-tick answer loses all dependence on p after averaging. Two ticks give at most the cyclic autocorrelation, since the averaged law of the two shifted indices depends only on their difference. Its Fourier coordinates are |P(ζ^k)|² where ζ=exp(2πi/N). Below N=2d+1 there are at most floor(N/2)<d free real coordinates, so no fixed single-grid encoding of this d-dimensional open family by continuous probabilities can suffice at two ticks. This follows by invariance of domain after padding with zeros. This bound concerns a common encoder on the two independent draws.

**Why no phase is lost here.** On the unit circle,

    Re P(exp(iθ)) ≥ 1/2 + Σ_{j=1}^d cos(jθ)/(2d) ≥ 1/4−3/(8d) ≥ 5/32.

For the second inequality use the Dirichlet kernel sin(Nθ/2)/sin(θ/2) on [0,π]. When negative it has θ≥2π/N so is ≥−N/2 by sin(π/N)≥2/N. Also d≥4. Positivity extends to the closed disk by harmonicity. The N samples of the squared modulus determine the entire trigonometric polynomial of degree d. The principal analytic log of P has real value at zero, so its boundary real part determines the entire log by Fourier coefficients. Thus p itself is recovered and the fixed margins recover the table via 014. A translation is unnecessary because the one-sided support and large pooled mass specify the origin.

**Uniform stability.** For another allowed Q, write Δ for the difference of the two squared moduli. With circle norms normalized to mass one and c=5/32,

    ||p−q||₂ ≤ ||log P−log Q||₂ ≤ √2 ||Re(log P−log Q)||₂
              ≤ ||Δ||₂/(√2 c²),
    ||Δ||₂² = (1/N) Σ_{k=0}^{N−1} |Δ(ζ^k)|².

The first step uses the exponential on the left half-plane, the second uses the real constant Fourier coefficient, and the last identity follows by absence of aliasing for degree 2d in the squared difference. In the other direction ||Δ||₂≤2||p−q||₂.

## S-FOUR-036 · Exactly d deterministic parity settings

Use lag k on both ticks, offset zero, and retain the product of the signs. Let g(x)=1−4||x|| with Fourier coefficient C/j² at signed odd j, C=4/π². Conditional on J the sign mean is the convolution of g at lag k with p. Averaging its square over J gives the observed parity mean

    C² Σ_{j,l signed odd: jk≡lk mod N} |P(ζ^(jk))|²/(j²l²).

For k=1,…,d subtract the known terms at zero frequency and divide by 2C². The two diagonal terms at j=l=±1 give the identity on the d nonzero squared magnitudes indexed up to sign. The opposite signs cannot meet since N is odd.

The remaining matrix has Euclidean operator norm strictly below one uniformly in d. For each pair of positive odd magnitudes j,l combine the two simultaneous signs and use the two congruence choices jk≡±lk. They are disjoint off frequency zero. The resulting partial map has at most one unit entry per row and at most min(j,l) per column: solve either modular multiplication equation up to sign, pairing opposite input residues. Its norm is ≤√min(j,l). Thus with A=Σ_{odd j≥3}j^(−2)<1/4, B=Σ_{odd j≥3}j^(−3/2)<2 (bound by the first term and the half-step integral), the tail norm is ≤2A+AB<1. Here A=π²/8−1. This supplies a uniformly bounded inverse. The two results together attain the lower grid size and use d scalar means, minimal by the same dimension argument.

## S-FOUR-037 · The statistical price survives the reset

For M independent two-tick blocks the minimax expected squared loss dΣ_{j>0}(p̂_j−p_j)² is Θ(min(1,d²/M)). This also gives the order for the full normalized table under d times squared Euclidean error: the coefficient map per group in 014 has bounded norm and retains each digit in a distinct cell. The statement concerns the continuous box.

For M≥d² allocate nearly equal samples per parity in 036. The sum of variances is O(d²/M). Invert and take a nearest feasible squared-modulus vector, costing at most a factor two in Euclidean distance. Use 035 and d/N≤1. Below d² the zero-digit estimate has bounded loss. For the lower bound even reveal the shifts. Pair positive indices with masses (1±εθ)/(4d), θ independent fair signs, holding p₀ fixed. Apply 116/ONE-340 as checked in 116R/R-TWO-068 and the argument of S-TWO-003. In detail, for any binary channel a_i on a fresh atom let b be its mean at ε=0. For ε≤1/2 both outcome probabilities are at least half their baseline. Flipping a sign changes success by ε(a_i−a_j)/(2d). Summing squared pair differences gives at most 8d b(1−b) by variance around b. Thus summed flip divergences per tick are O(ε²/d) by the chi-square bound, also conditionally on the past. Chain over 2M trials and average over floor(d/2) signs. With ε a small absolute multiple of min(1,d/√M), average total variation is at most 1/2, forcing a constant fraction of pair-order errors. Each costs at least ε²/(8d) in the scaled loss. This applies even to adaptive binary channels using the fixed atom map. For channels directly on the underlying table one may instead perturb one digit per group about half, using the four affected cells with bounded relative changes and the same variance bound up to constants.

## S-FOUR-038 · Exact count recovery has a logarithmic simultaneous price

For positive integer m and digits 0,…,m, with 0<δ≤1/4, the minimum number of independent two-tick blocks to recover the whole labeled table with worst error probability ≤δ is

    Θ(d² m² log(d/δ)).

The upper bound uses exactly the deterministic parity schedules of 036. The lower bound allows arbitrary adaptive lags and offsets on the same encoder, even revealing the shifts. In total population T₀=2md this is Θ(T₀² log(d/δ)). Exact count recovery and mean squared estimation thus have different costs.

**Stable rounding.** Let e_k be the errors in the recovered squared moduli from the linear inversion in 036, extended symmetrically to all N frequencies with e₀=0. Use the real trigonometric interpolant E on the continuous circle. Each empirical parity error is centered independent subgaussian with variance proxy O(d/M). By the Euclidean inverse bound, every real linear functional of e has subgaussian proxy O(d/M) times its squared Euclidean coefficient norm. At any fixed angle the interpolation weights have norm one by discrete orthogonality. Taking a mesh of O(d²) points and a union bound gives

    ||E||∞ ≤ C sqrt(d log(d/δ)/M)

with failure ≤δ/2. Indeed |E′|≤d(d+1)||E||∞ by bounding each Fourier coefficient, so twice the mesh maximum suffices for a fine enough mesh. For the stated sample size this bound is below c²/2 with c from 035.

For real f let Hf keep its mean, double the strictly positive Fourier coefficients and delete the negative ones. Its L² norm as an operator is ≤√2. Compute the first d+1 coefficients of

    exp(H[log(|P|²+E)]/2),

using the estimated spectrum only. If it is not positive use arbitrary fallback output. At zero error this is P. The linear term is P H[E/|P|²]/2. Each coefficient of this term is a linear functional of e of norm O(1/√N): interpolation divides Euclidean norm by √N in normalized circle L², multiplication by the reciprocal is bounded and |P|≤1. Thus simultaneously all these coefficient errors are O(sqrt(log(d/δ)/M)) except on probability δ/2.

For clarity the nonlinear remainder in each coefficient is O(||E||∞²). The log Taylor remainder has that L² bound before and after H. The perturbation w of the analytic exponent has L² norm O(||E||∞) and real part uniformly bounded by the log perturbation, since Re Hf=f. Thus |exp(w)−1−w|≤C|w|² by integral remainder, giving the required L¹ bound for every Fourier coefficient. The stated M with a sufficiently large constant makes total error strictly below 1/(4md). Round each positive-index coefficient to the nearest multiple of 1/(2md).

**Lower bound, including binary digits.** Fix the first l=ceil(d/2) consecutive digits at m and let the other floor(d/2) digits vary independently between 0 and 1. The common background keeps either sign probability bounded below uniformly for every nonconstant integer lag, even conditional on the shift. To see this, write λ=||k/N||. For λ≥1/32 take step s=1. Otherwise take s=ceil(1/(32λ)). Then s≤l/2 since N≤4l+1, l≥2, and the circular distance at step s is at least 1/32. Among l consecutive phases at least one quarter are ≥1/64 from any specified point: pair indices distance s, each index participating at most twice. Apply to the peak and trough of g. The fixed background has mass at least 1/4. Lags divisible by N are independent of the digits. Flipping one digit moves only 1/(2md) mass, so the divergence between neighboring full transcript laws in either direction is O(M/(m²d²)) by the conditional chi-square bound and chain rule.

For any fixed cube vertex, its floor(d/2) neighbors are distinct erroneous decoded outputs with total probability ≤δ. Some neighbor has probability ≤δ/floor(d/2) at that vertex but probability ≥1−δ under its own law. Apply binary data processing in the direction from that neighbor to the vertex. The divergence is at least (1−δ)log(floor(d/2)/δ)−log 2, giving the claimed logarithmic factor. This bound uses the clock channels. Unrestricted binary tests need not have the uniform background property.

## S-FOUR-039 · Price of a short clock after orientation loss

Consider the continuous box of 035 at odd N=2d+1 with cN≤K≤d for fixed c>0. Both lags in each block are at most K. Allow adaptive choices, but keep the encoder fixed. In this section arbitrary d is allowed: the digit box can use a subset of single groups in 001. Write R for the minimax risk of 037. For r=1,…,d let J_r be the least absolute odd j for which jk≡±r mod N with 1≤k≤K. These are finite by lag one. A useful resonance scale is

    G = max_{n|N, 1<n<N/K} min_{n|D|N, D≥N/K} D/n,

with value one if the maximum is empty. Under **five fixed distinct odd primes not dividing N**, the sharp order is

    R ≍ min(1, (N²+G⁸)/M).

The constants depend on c and the five primes. A prime cofactor can give G of order N. Two prime factors of comparable size can already give G of order √N and three can give order N^(1/3). This is a different arithmetic transition from the single-draw S-TWO-016,020. For instance take N=3q^s with q an increasing prime, s=1,2,3, and K immediately below N/3. G=q, while at N/3 it is one. The clipped high-precision trial costs drop from order N^(8/s) to N². These examples concern the general digit grid and need not satisfy N=2h−1 for an entire rotation.

### Upper bound

Use independent random offsets of density 1+cos(2πjt) on the two ticks. Integrating the triangle against this density leaves C cos(2πjku)/j², C=4/π² (compare S-THREE-013). Averaging parity over J gives C²|P(ζ^r)|²/(2j⁴) for the selected alias. Allocate blocks proportional to J_r⁴. Rounding by reserving a block per frequency when M≥2d gives total squared spectral error O((Σ J_r⁴)²/M), which also bounds R by 035 after nearest feasible projection. Otherwise use a constant estimate.

Here is the five-generator transfer of S-TWO-016. Use its circle lemma: the set E of points y with ||uy||≥c for every product u of the five primes is finite rational, by applying the two-generator lemma to a pair. Write F for a common denominator. For each product U let y_U be the residue U^(−1)r/N, where inversion acts modulo N. If J_r>T then y_U for U≤T passes all tests by products dividing U, since a failure gives a centered lag at most K with multiplier U/u. By compactness there is a fixed product Q of large equal powers of the primes such that all y_U with Q dividing U and U≤T are within η of E. Choose η so (1+max p)η is less than one and than the separation of distinct points of E. Then the signed errors at U and Up satisfy e_U=p e_(Up) exactly by uniqueness and forward invariance of E. If E is empty all J_r are bounded. Otherwise the nonzero integer FN e_Q, when nonzero, is divisible by the five largest individual powers ≤T/Q. Their product is ≫T⁵. For each nearest rational and each integer error there is at most one r. Thus excluding the finitely many e_Q=0 modes, the count above T is O(N/T⁵), with fourth moment sum O(N).

For e_Q=0, r/N=b/n reduced has bounded n dividing N. If n≥N/K choose k=N/n and j≡b mod n odd of magnitude ≤n. Otherwise choose D in the minimum defining G, k=N/D and j=(D/n)b' with b'≡b mod n odd and |b'|≤n. Hence Σ J_r⁴=O(N+G⁴). Conversely for r=N/n any witness lag written k/N=a/D reduced must have D≥N/K, n|D, and D/n divides j, so J_r≥G for a maximizing n.

### Lower bound on a single mode

Take the central distribution p_j=1/(4d) for j>0. Perturb the two squared spectral samples at ±r by the same θ of sufficiently small absolute size, leaving zero frequency unchanged. This can be realized inside the box. Indeed the interpolation error E has sup norm ≤2|θ|/N, so the log factor construction of 038 changes each coefficient by O(|θ|/N) by the L² bound. The resulting factor is a polynomial of degree at most d: on the circle it equals the positive trigonometric polynomial divided by its conjugate factor, whose reciprocal has only nonpositive frequencies. It has real coefficients by evenness and value one at 1 by positivity and the fixed zero sample. Thus d times squared difference over positive indices is ≳θ² by the forward Lipschitz inequality in 035 and the O(|θ|/N) constant coefficient change, for large d.

At lag k the discrete triangle coefficient on r is bounded by C' J_r^(−2), since the odd aliases solving jk≡r form a progression of spacing 2N/gcd(k,N) with shortest absolute term at least J_r and at most half its spacing. For any specified two-sign path the two settings are fixed, even with feedback. Averaging over J removes all but opposite frequencies and known constants. Thus each path probability changes by O(|θ| J_r^(−4)). Probabilities are bounded below uniformly by the background argument of 038 (all positive categories have mass ≳1/d). The divergence after M blocks is O(M θ² J_r^(−8)). Taking θ a small multiple of min(1,J_r⁴/√M) and applying the two-point testing bound yields Ω(min(1,J_r⁸/M)). Combine with 037 and the maximizing denominator above.

## S-FOUR-040 · A sharp arithmetic criterion for the ordinary trial rate

Let N tend to infinity through odd grids with cN≤K≤(1/2−η)N, c,η>0 fixed, and M/N²→∞. Then R=O(N²/M) **if and only if** the fifth smallest missing odd prime stays bounded and G=O(N^(1/4)). Here missing means not dividing N. Sufficiency follows from 039 over finitely many choices of primes. The single-mode argument there, which does not require absent primes, gives necessity for G.

### Information with the unknown spectral phase eliminated

Let z_r=|P(ζ^r)|² and use the d positive masses p as parameters, with p₀ determined by normalization. For nonnegative weights w_r,

    R ≥ c₀ (Σ w_r)² /
      [ N Σ w_r² + M max_{k≤K} Σ_r w_r² J_(k,r)^(−8) ],

where J_(k,r) is the least absolute odd alias for ±r at lag k alone, infinity if absent. This version of S-TWO-019 needs a prior compatible with spectral factorization.

Take a product prior on p_j in [ε/d,2ε/d], ε a small fixed positive constant, scaled from a smooth bump on (1,2) vanishing to infinite order with integrable absolute log second derivative against itself (e.g. proportional to exp(−1/((x−1)(2−x)))). Let v_r=∂p/∂z_r. It exists on this box by the factor construction of 039. The Jacobian inverse has operator norm O(1/√N) including the implied constant coefficient, by 035 or its differential. Write V_r for the polynomial variation in that column. Its values on the grid have squared sum O(1). Also

    ∂_(z_r) Re(P(ζ^r)−p₀) ≥ c₁>0.

Indeed 2 Re(conj(P(ζ^r)) V_r(ζ^r))=1, P uniformly differs from 1 by O(ε), |V_r(ζ^r)|=O(1), and the constant coefficient of V_r is O(1/√N).

The prior score in this direction is div(π v_r)/π for density π. Its squared expectation is O(N). To check, integration by parts twice gives

    E[(div(πv)/π)²] = E[−vᵀ(Hess log π)v + tr((Dv)²)].

For the first term a uniform **entrywise** bound |(v_r)_j|≤C/N follows from the differential formula of 038: H acts on the interpolated pair perturbation divided by |P|², of sup norm O(1/N), and multiplication by P preserves the L² bound. The diagonal prior log curvature has expected absolute value O(d²) per entry. For the second term differentiate the identity Dz v_r=e_r in direction p_j. The inhomogeneous second derivative has entries 2 Re(conj(ζ^(sj)−1)V_r(ζ^s)), of Euclidean norm O(1). Multiplication by the inverse costs O(1/√N), hence the squared Frobenius norm of Dv_r is O(1).

The data score along v_r has conditional second moment bounded by a constant times J_(k,r)^(−8) summed over the possible lags in that block. Indeed each path derivative is a product of two alias coefficients as in 039, bounded in square by the arithmetic mean of their fourth powers. There are at most three scheduled lags across the binary tree. The fixed positive background ensures nonvanishing path probabilities as before. The data scores add in second moment over blocks and have conditional mean zero, so are orthogonal to the prior score.

Estimate the real Fourier quantities Re(P(ζ^r)−p₀) by the corresponding transforms of the estimated positive masses. Their total squared errors are bounded by a constant times the scaled loss by Parseval. Integrating each error against its joint score gives the expected directional derivative above, since the estimator at a fixed transcript is parameter independent. Weight by w_r and use Cauchy–Schwarz. This gives the asserted bound.

### Why four absent primes still do not suffice

Follow the scale separation argument of S-TWO-019 with the changed exponent. On a subsequence with unbounded fifth missing prime, arrange by diagonal extraction that each fixed odd prime is eventually always present or always absent. There are l≤4 eventually absent primes in a set A. Take fixed large scales T and then sufficiently large N. For d'=N−2r odd in [ηN/2,ηN], require the valuation of d' at each p in A to equal ceil(log_p T), and require no other odd prime ≤T³ to divide d'. The resulting H_T has size between c' N/(T^l log T) and C' N/T^l by the CRT and the elementary reciprocal-prime estimate in S-TWO-019. In particular r>K. Every signed odd alias of size ≤T³ hitting H_T uses only primes in A, since other small primes divide N but not r. It cannot divide d' in absolute value, as the unique centered lag would then have magnitude (N−d'/|j|)/2≥r. Thus |j|>T. For any one lag the sum of inverse eighth powers of the shortest aliases here is O(T^(−8)): sum geometric tails in the offending prime power, and bound the ordinary tail beyond T³ by O(T^(−21)). With weights T⁴ one scale gives unbounded ratios to N²/M if l<4. The prior term is negligible after fixing the scale and sending N large.

At l=4 choose finitely many geometrically spaced scales T=B^s with fixed integer B larger than all four primes. Say a lag serves T if it has an alias ≤T² in absolute value to H_T. The unserved contribution after weighting is O(T^(−6)) by the ordinary eighth-power tail. A common serving lag for T<U≤T^(3/2) would imply

    d'_U j_T − d'_T j_U

is divisible by N and by the product of the four prescribed prime powers at T (at least T⁴ and coprime to N). Its absolute value is O(N T³), hence it vanishes. But the positive ratio d'_U/d'_T lies in [1/2,2] while j_U/j_T uses only A and has strictly increased valuations at all four primes, impossible.

Delete from H_T all modes served by a lag also serving any U>T^(3/2). For each larger-scale mode and alias there is a unique possible centered lag since that alias is a unit. At each scale there are O((log T)^4) possible service aliases. Hence the deleted count is

    O((log T)^4 Σ_{U>T^(3/2)} (N/U⁴)(log U)^4) = O(N T^(−6)(log T)^8).

This leaves at least half of each set for a sufficiently large initial scale. Take weights T⁴ on these disjoint sets. The maximum data term per block is bounded uniformly, since a lag serves at most one retained scale and the other tails sum. But Σw_r≥c' N Σ_s 1/s. Keep the chosen scale interval fixed while sending N large to absorb the prior term, then take arbitrarily many scales. This rules out a bounded ratio to N²/M and completes necessity.

## S-FOUR-041 · One price for arbitrary allowed lags

The short-clock calculation also gives an optimization formula without arithmetic hypotheses. Let Λ be any nonempty set of usable positive lags below N whose odd aliases together reach every frequency. Set w_kr=J_(k,r)^(−8) as in 040. With q ranging over lag distributions put

    I_r(q)=Σ_k q_k w_kr,     A=min_q Σ_{r=1}^d 1/I_r(q).

For the fixed box encoder of 035, with independently randomized offsets allowed, uniformly

    c min(1/log(2N), A/M) ≤ R ≤ C min(1,A/M).

In particular **R≍A/M for M≥A log(2N)**. This gives absolute comparisons rather than a leading constant. Compare S-TWO-005 for a high-precision formula for the fixed-frame one-tick experiment of 116/ONE-355 (116R/R-FOUR-234).

**Upper.** For each pair draw k from an optimal q and two independent uniform offsets t₁,t₂. Multiply parity by cos(2πj(t₁−t₂)) for any positive odd j inducing ±r. Integration gives C₀² j^(−4) |P(ζ^r)|² with C₀=4/π². Use the shortest such j for each r, multiply the observation by j^(−4)/(C₀² I_r), and set the contribution to zero if no alias exists. This estimates all frequencies simultaneously with variance at most 1/(C₀⁴ I_r) per pair in coordinate r. Conclude by 035 and projection.

**A box-compatible prior with many independent signs.** Write I_r for the optimal information. The directional derivative toward any lag gives Σ_r w_kr/I_r²≤A. Perturb only the largest half of the 1/I_r, rounding up, denoted B. Take the central masses of 039 and change the squared moduli at ±r for r∈B by ε_r θ_r with fair independent signs and

    ε_r = α / sqrt(I_r max(M,A log(2N))).

Here α is a sufficiently small absolute constant. Denote S₀=Σ_B ε_r², between half and all of α² A/max(M,A log(2N)). For d≥4 the unperturbed frequencies are a fixed positive fraction. At least 99 percent of vertices are feasible. For the interpolated change E use ||E||∞≤√(2S₀) by discrete orthogonality. The first-order change in each factor coefficient is a sign sum with individual coefficients O(ε_r/N), by multiplying the pair interpolation kernel of sup norm ≤2/N by the reciprocal baseline and using the H bound of 038. A union bound gives maximum O(√(S₀ log(2N))/N) except on one percent of vertices. The quadratic coefficient error is O(S₀/N), since the same L²-to-L¹ argument there uses ||E||₂²=2S₀/N in place of the squared sup norm. Thus for small α the recovered masses are between 1/(8d) and 3/(8d), with p₀ determined by normalization. The polynomial and positivity argument is as in 039.

**Distinguishing the vertices.** On this subset squared spectral distance is bounded by a constant times the scaled loss, despite the omitted zero atom. For two vertices write ΔP=Δp₀+F, with F the positive-index differences. At the unperturbed frequencies the equality of squared moduli implies

    |Δp₀| |Re(P+Q)| ≤ |F| |P+Q|.

Since Re(P+Q) is bounded below, summing on those frequencies gives N|Δp₀|²≤C d Σ_{j>0}|Δp_j|². Parseval now gives the desired inequality. Project an arbitrary estimate onto a nearest feasible vertex in the positive-mass metric at cost at most four in squared error. Each incorrectly decoded sign then costs a constant times ε_r².

For adjacent feasible vertices the KL divergence in the direction from θ to its flip at r is bounded by C ε_r² times the expected sum of w_kr over the at most three lags of each scheduled two-sign decision tree, under θ. This follows as in 040 by pathwise differences and the uniform lower bound on transcript probabilities. Average over all cube vertices, omitting edges with an infeasible endpoint. At most two percent of each direction's edges are lost. Summing the divergences with weights ε_r² costs at most

    C M max_k Σ_B ε_r⁴ w_kr ≤ C M α⁴ A / max(M,A log(2N))² ≤ C' α² S₀.

By Cauchy–Schwarz and the square-root divergence bound the weighted average total variation sum is ≤C'' α S₀. Each surviving edge forces the sum of its two sign-error probabilities to be at least one minus that variation. Taking α small gives a constant times S₀ in expected loss and hence the lower bound.

## S-FOUR-042 · Exact binary recovery avoids the one-tick resonance

Let q be an increasing odd prime, N=3q=2d+1, K=q−1. Use the digit grid of 035 (a subset of sufficiently many singleton groups in 001 suffices), alphabet {0,1}. **The exact cost remains Θ(d² log(d/δ)) independent pairs**, 0<δ≤1/4. This is the same order as full lag access, even though the continuous price at this very cutoff is Θ(min(1,N⁸/M)) in squared risk by 039. The upper bound below uses independent randomized offsets as in 039. This is an integer decoding effect.

All nonzero frequency pairs other than ±q have Σ J_r⁴=O(N) by 039. Indeed for sufficiently large q five fixed primes other than 3 are absent, and the only bounded nontrivial denominator dividing N is 3. Spend M=C d² log(d/δ) blocks allocated proportionally to J_r⁴ over the ordinary modes. Write e_r for the mirrored errors there and set e_{±q}=e₀=0 temporarily. By the bounded parity estimator of 039 these independent positive-frequency errors have subgaussian proxies O(N J_r⁴/M). Thus every linear combination with coefficient magnitudes ≤C₁/N has proxy O(1/M). For the ordinary interpolation error E use ||E||∞≤√(Σ e_r²), with Σ e_r²=O(N² log(d/δ)/M) by separate coordinate concentration and the fourth-moment sum. No mesh bound is required.

**Find the missing zero-lag count first.** Let s be the number of ones. Multiply autocorrelation coefficients by (2d)² to work in raw counts. The zero-lag value is A₀(s)=(2d−s)²+s. At lag l=d−1, a multiple of three, A_l is (2d−s)x_l + x₁ x_d, where x denotes the digits. The unknown pair ±q contributes equally at these two lags. Thus A₀−A_l is estimable using only ordinary modes to error O(d²√(log(d/δ)/M)), at most d/8 with high probability for sufficiently large C. For s<t, A₀(s)−A₀(t)≥4d−2s−2. But A_l(s)−A_l(t)≤2d−s+1. Hence distinct s values have separated difference sets by ≥d−2. Select s by nearest such set.

With s known use the zero-lag identity to restore the missing spectral value. The error on each restored sample is minus half the sum of all ordinary errors. With probability ≥1−δ after a union bound it is O(N√(log(d/δ)/M)). The combined interpolation error is therefore small in sup norm for large C, and has squared normalized L² norm O(N log(d/δ)/M) by Parseval. Each linearized coefficient in 038 uses weights O(1/N) on the full spectrum by the pair-kernel estimate of 041. Substituting the zero-lag restoration keeps all ordinary weights O(1/N). The largest linear error is O(√(log(d/δ)/M)). The nonlinear remainder is O(N log(d/δ)/M) by the L² estimate of 041. Both together fit the strict rounding radius 1/(4d). All concentration assertions may use failure probabilities δ divided among the finitely many groups of events. The lower bound of 038 remains valid on restricting lags.

## S-FOUR-043 · The integer bypass extends to every fixed odd prime power

Fix n an odd prime power. Let N=nq with q a growing prime, d=(N−1)/2, and K=q−1. For binary digits the price remains Θ(d² log(d/δ)). For the continuous box the risk is Θ(min(1,N⁸/M)) as in 039. The following proof also gives a test for composite n.

Use 039 to estimate the ordinary squared magnitudes, those outside multiples of q. Indeed any exceptional bounded denominator eventually divides n, and ordinary fourth-moment sum is O_n(N). Compute the inverse Fourier coefficients from these ordinary samples with all multiples of q omitted. With M=C_n d² log(d/δ) the uniform error in these coefficients multiplied by (2d)² is ≤ε d for any fixed small ε by the weighted concentration argument of 042. Also measure hq+u for h=1,…,n−1, reflecting negative frequencies as needed, to error ≤ε/d. Here u is a **common bounded odd offset**. Pick distinct fixed odd primes j_h>n. Solve u≡−hq mod j_h simultaneously, also u≡1 mod 2, with positive u bounded by the fixed product modulus. Then k_h=(hq+u)/j_h is an integer in [1,q−1] for all large q. Thus every such mode costs only a constant factor by 039. A direct attempt with u fixed at one would require extra justification: the fixed product Q of 039 does not pass higher-power tests with exponents exceeding its own. The CRT choice removes this dependence.

**What coarse ordinary data force.** Compare any two binary tables compatible with the coefficient errors. Their raw autocorrelation differences are within 2ε d of an n-periodic vector, since only multiples of q were omitted. Let s,t be their sums of positive digits. The zero-lag count is (2d−s)²+s. At the largest multiple of n below d the whole count is at most 2d−s+n. As in 042, for s<t the zero-lag gap exceeds the possible same-direction gap there by ≥d−n−1. Thus s=t for large d.

Write a_j=x_j−y_j. At lag l≥1 the raw difference is (2d−s)a_l plus the difference of two autocorrelation sums on the positive digits alone. This latter difference has magnitude ≤min(s,2(d−s))≤2d/3, since each zero spoils at most two products. In the last n lags it is bounded by n. Comparing with a last lag of the same residue, for sufficiently small ε we get a_l exactly constant on residue classes. Comparing the zero residue to the zero-lag gap gives a₀=0. Reflection symmetry of circular autocorrelation similarly makes the periodic sequence even, by comparing two last lags of opposite residues. Its sum on one period vanishes because the positive digit totals agree and reflection across the full grid doubles their difference.


**What the nearby modes force.** Let a be the period-n vector obtained above. At r=hq+u the unnormalized difference polynomial D_r=Σ_{j=1}^d a_j exp(2πirj/N) has real part zero, since its even extension has spectrum only on multiples of q. For every h with nonzero n-point Fourier coefficient of a,

    D_r/q → (Σ_{b mod n} a_b exp(2πihb/n)) i/(πu)

along a subsequence of fixed u, by residue-class Riemann sums on [0,1/2]. Uniformity follows from finitely many a and u. Thus |D_r|≫_n d. Writing z_j=x_j+y_j, the squared magnitude difference is Im D_r times Σ z_j sin(2πrj/N) divided by (2d)². Therefore compatibility requires the latter sine sum to be O_n(ε).

Take an odd vector w on residues supported where a≠0, with Fourier support within that of a. Combine the measured sine sums against its sine coefficients in h. This yields

    Σ_{j=1}^d w_j z_j cos(2πuj/N) = O_n(ε),

by orthogonality. But z_j=1 on the support. For 1≤b≤(n−1)/2 the difference between the cosine sums on b and −b equals

    2 Σ_{t=0}^{(q−1)/2} cos(2πu(t+b/n)/q) → 1−4b/n.

Indeed reflection gives the complementary indices of a full zero sum, and the geometric sum gives the limit for odd u. Define the odd function H(b)=1−4b/n on positive representatives, H(0)=0. Consequently any w with nonzero pairing with H excludes this a for small enough ε.

**Prime-power witness.** Use an odd integer vector w with Σ b w_b nonzero modulo n (sum over all residues). This suffices because nH(b)≡−4b modulo n and n is odd. Proceed by induction for nonzero even rational a of zero sum and a₀=0. At n=p^v, if no primitive frequency is present then a repeats modulo n/p. Repeat the smaller witness p times. Its first moment modulo n is p times the smaller moment modulo n/p.

If one primitive frequency is present, all are by cyclotomic conjugacy. Two supported points b,c in one coset modulo n/p give the witness δ_b−δ_c−δ_(−b)+δ_(−c), with moment 2(b−c) nonzero modulo n and no lower frequencies. Otherwise sum a over each coset, with at most one nonzero representative per coset. This gives a nonzero even zero-sum vector still vanishing at zero by symmetry. Lift the smaller witness to the unique supported representatives. Its first moment reduces to the smaller moment modulo n/p. Lower frequencies are the smaller Fourier coefficients and all additional frequencies are primitive, as required. The recursion terminates since a nonzero zero-sum vector cannot live on the trivial group. There are only finitely many differences a, so one fixed ε>0 suffices. Decode by compatibility with these finite measurements. This completes 043 together with the lower bound of 038. For general composite n the odd-witness argument is a sufficient test only. See S-TWO-042–044 and §§045–046 for the obstruction at n=15.

## S-FOUR-044 · A universal fourth-power upper bound for fixed cofactors

For every fixed odd n≥3, N=nq and K=q−1 as in 043, binary exact recovery with worst failure probability δ≤1/4 requires at most O_n(N⁴ log(1/δ)) blocks. The proof is statistical. No polynomial-time decoder is assumed.

Form the coarse list in 043 at error δ/2. It has at most 3^n members since every difference from a fixed member is periodic with digits in {−1,0,1}. Each pair has some nonzero ordinary spectral difference. To see this, let X be a primitive Nth root with X²=exp(2πi/N). For a nonzero even periodic difference c with c₀=0 and p=(n−1)/2,

    D(X²)=Σ_{j=1}^d c_j X^(2j)
         = Σ_{j=1}^p c_j (X^(2j)−X^(n−2j))/(1+X^n).

This follows by summing the two progressions for ±j. The identity holds at every ordinary X (X^N=1, X^n≠1). The numerator is a nonzero integer polynomial of degree <n by parity, whereas the primitive root has degree φ(n)(q−1)>n for large q. Thus D at the first frequency is nonzero and purely imaginary. The sum polynomial of the two tables has strictly positive imaginary part there by positivity of sin(2πj/N) on the positive support. Hence their squared magnitudes differ.

Their raw autocorrelation difference cannot therefore be n-periodic. Some two lags in the same residue differ by at least one in raw integers. Estimate that contrast alone, which uses only ordinary modes. The variance proxy is O_n(N⁴/M) in raw units by 043's weighting and the cancellation at omitted modes. For each pair use independent fresh blocks with error probability δ/(2·9^n) and select by the closer predicted contrast. The true candidate wins all its comparisons with the claimed probability. The precision estimate does not depend on the magnitude of the first Fourier difference.

## S-FOUR-045 · Four unit defects force a fourth power at n=15

For N=15q with q a growing odd prime, K=q−1 and binary digits, the sharp answer is

    Θ(N⁴ log(1/δ)),   0<δ≤1/4.

This strengthens the cubic obstruction of S-TWO-042. The near-resonance transition can be canceled exactly with two flips at the midpoint and one correction near the origin. Compare the prime-power price in 043. This construction uses the general digit grid, not a claim that N must equal 2h−1 for an entire rotation.

**Digits.** Let c be periodic modulo 15 with c_{±1}=1, c_{±4}=−1 and zero elsewhere. Let b be odd modulo 15 with b₁=b₄=b₅=1, zero except on these residues and their negatives. Put m=(5q−1)/2. Set g_t=1 on 1,…,m and −1 on m+1,…,2m, then reverse the two signs at m−1 and m+2. For 1≤j≤d set

    x_j−y_j=c_j,
    x_j+y_j=z_j=1+b_(2j)−2[ j=2 ]+[3 divides j] g_(2j/3).

The g term is used only when its index is integral. On the support of c the sum is one. Off it the sum is zero or two: at j=2 the +1 from b₄ permits the subtraction. These are genuine bits. The selected totals agree by symmetry of c and zero period sum.

**Exact cancellation.** At any ordinary X of 044 put Y=X³, H=1−X⁵+X¹⁰. The difference transform is

    D(X²)=X²(1−X⁶)/H.

Indeed the numerator in 044 is X²(1−X⁶)(1+X⁵). For the antisymmetric sum transform W=Σ z_j(X^(2j)−X^(−2j)), oddness makes the b contribution a complete periodic Fourier sum, zero here. The all-one contribution is (1−X)/(1+X). The g term gives Σ_{t=1}^{2m}g_t Y^t since the even indices and their negatives cover all nonzero indices and g is odd under t↦2m+1−t. Taking its cyclic difference gives

    W = (1−X)/(1+X) + (1+Y)/(1−Y) − 2(X⁴−X^(−4))
        − 2Y^(m−1)(1−Y+Y²−Y³+Y⁴)/(1−Y).

The first three terms times D simplify to 2(X²+X^(−2)) by clearing denominators. The last times D is −2X^(3m−1)(1+X⁵), since (1+Y)(1−Y+Y²−Y³+Y⁴)=1+X^15=(1+X⁵)H. As D is purely imaginary, the raw squared-modulus difference is −DW/2. Thus on every ordinary frequency it equals

    −X²−X^(−2)+X^(3m−1)+X^(3m+4).

The last exponents sum to N. In lag space the entire difference is therefore a period-15 vector plus just four unit defects. The ordinary normalized squared magnitudes differ by at most 4/(2d)².

**Adaptive lower bound.** Every specified two-bit path has fixed lags and offsets. On ordinary frequencies the coefficient products sum in absolute value to at most one by discrete Parseval and Cauchy–Schwarz on the two triangle rows. On nonzero omitted frequencies each lag is <q and the alias must be divisible by q, so each of the fourteen products is O(q^(−4)). Path differences are O(N^(−2)). For a uniform bound away from zero on either law, average over J. For each lag the grid orbit has size ≥q. On at least three quarters minus O(1/q) of those shifts, the prescribed sign probability for the pooled atom alone is ≥1/4 (conditional on drawing that atom). The two good sets intersect on a positive fraction and the atom mass is ≥1/2. The per-block KL divergence is O(N^(−4)), including feedback. Binary data processing on the two decoded outputs requires Ω(log(1/δ)) divergence. Apply 044 for the matching upper bound.

## S-FOUR-046 · The failed two-flip precursor and its repair

The first n=15 design used z_j=1+b_(2j)+[3 divides j]−2[j=2]. It would require a contribution (1+X³)/(1−X³), but using all multiples of three gives (1−X³)/(1+X³). The pole cancellation consequently fails. Independent exact integer tests composite.py and composite.log at q=7,11,13,17,101,251 give residual absolute sum 2q after subtracting the modal value in each period class. Changing to the odd sign sequence of 045 and smoothing its midpoint gives residual absolute sum exactly four at each size (seamfix.py and seamfix.log). The intermediate searches seam.py (incorrect cosine basis), sine.py and lattice.py (corrected sine indexing after a negative-index error) and lattice1.py were exploratory. Neither the premature cancellation claim nor the first indexing attempt is used. The exact polynomial multiplication in 045 and the raw integer check supersede them. No native control_outcome was returned for these independent checks.

## S-FOUR-047 · One extra tick removes the arithmetic penalty for exact digits

For fixed odd n≥3, N=nq, q a growing prime, K=q−1, use three conditionally independent draws sharing one hidden shift. Then exact binary recovery costs Θ_n(N² log(N/δ)) blocks, including n=15. Use the coarse two-tick list from 043 (ignore the third answer), then compare remaining candidates by a single third moment per pair.

For each nonzero candidate difference c choose h with nonzero Fourier coefficient. Select one bounded positive odd u by CRT as in 043, now also arranging hq+2u divisible by its own fixed odd prime >n. Write r=hq+u and P_r=P(ζ^r). Differences at r tend in modulus to a positive number by the Riemann sum in 043 after normalization, uniformly over the finite choices. At u the difference tends to zero by the zero mean of c. At hq+2u it tends to zero since the corresponding integral of exp(4πiut) on [0,1/2] vanishes. Hence

    P_r P_u conj(P_(r+u))

differs by at least a fixed positive amount by the lower modulus bound in 035. This moment is measured with bounded variance. For each factor use its lag k and signed odd alias j, a fresh recorded uniform offset t and multiply the sign by exp(−2πijt) j²/C₀, C₀=4/π². Conditional offset integration recovers the shifted Fourier coefficient. The three shift factors cancel. Estimate real and imaginary parts to fixed precision and union bound the constant number of comparisons. The 038 lower bound applies to three ticks too, by the same conditional argument. This construction does not require a primitive-frequency witness.

## S-FOUR-048 · The same extra tick restores the continuous rate

For the continuous box with cN≤K≤d, five fixed absent odd primes as in 039, **the three-tick minimax risk is Θ(min(1,N²/M))**, regardless of the divisor scale G. The experiment has moved from squared magnitudes to products of three coefficients. Averaging over complementary pairs supplies a phase reference from the population itself.

By 039 remove the bounded set of exceptional frequencies of bounded denominator and zero, leaving a symmetric ordinary set O with Σ_{r∈O} J_r⁴=O(N). Removed frequencies lie in a common subgroup of bounded order b dividing N (take the lcm of their denominators). For two admissible laws write Δ=P−Q on the grid, with unnormalized Euclidean norm R₀=||Δ||₂, and u=p₀−q₀. Then

    ||Δ_O||₂² ≥ (1/2−O(b/N)) R₀²,    |u|≤R₀/√N.

Indeed the energy on the subgroup equals b times the squared norm of the folded coefficient differences modulo b. Each residue has at most (d+1)/b+1 supported coefficients, so Cauchy–Schwarz and Parseval give the bound.

Fix a small absolute ε>0. By the fourth-moment sum one may retain a symmetric set of all but εN frequencies with J_a bounded by a constant depending on ε and the fixed data. For each r∈O let B_r consist of a with both a and r−a retained. It misses at most 2εN points. Use the three-tick readout of 047 with a uniformly random such a to estimate

    F_r(P)=P_r conj(H_r(P)),   H_r(P)=average_{a∈B_r} P_a P_(r−a).

The summands have estimators bounded by a constant times J_r². We claim ||F(P)−F(Q)||₂≥c'R₀ uniformly on the whole box.

For the full average H equals Σ p_j² ζ^(rj). This differs from p₀² by O(1/N), and its difference between laws differs from (p₀+q₀)u by O(R₀/N), by the coordinate cap and Parseval. Restriction to B_r changes the latter difference by O(√ε R₀/√N), by Cauchy–Schwarz on the omitted part and |P|,|Q|≤1. Also H_r(P)=p₀²+O(1/√N) on B_r since ||P−p₀||₂=O(1) there. Consequently the vector difference is

    p₀² Δ_O + q₀(p₀+q₀) u 1_O + error,

where the error norm is O((√ε+1/√N)R₀), using ||Q−q₀||₂=O(1). The two main terms cannot cancel appreciably. The real sum of Δ over O is Nu+O(√b R₀), so the cross term in squared norm is bounded below by −O(√(b/N) R₀²). The restriction inequality and p₀≥1/2 give the claim by fixing ε small and N large.

Allocate samples proportionally to J_r² (sum O(N)) and project the measured F vector to the nearest feasible one. The expected sum of squared errors is O(N²/M), hence so is the scaled loss. For small M use the zero estimate, and transfer the lower bound of 037 with three ticks. The proof also works with three fixed absent primes and the second-moment tail Σ J_r²=O(N) off the bounded denominator exceptions by the three-generator argument of S-TWO-020.

## S-FOUR-049 · Uniform three-tick theorem with no missing-prime hypothesis

Remove **all arithmetic restrictions** from 048: for every fixed c>0 and all sufficiently large odd N, lag access through cN suffices. This combines the complementary-pair average with the sampling lemma in S-THREE-034. The two derivations share the mask argument. A short lag multiplied by a fixed small odd harmonic can reach a dense set of residues regardless of the divisors of N.

Choose finitely many fixed odd primes j>1/c so that the product of (1−1/j) is below ε, a sufficiently small absolute constant. Such primes exist since the reciprocal Euler products dominate harmonic sums. Take all r in 1,…,N−1 divisible by at least one chosen prime, adding their negatives to make the mask O symmetric. Use k=r/j, with signed alias for the reflected point. Every retained frequency thus has a uniformly bounded alias. The periodic mask on the integer line has density above 1−ε by CRT. In the periodic extension of the N-grid mask, every interval of length H≤N contains at least (1−ε)H−C retained indices, for C depending only on the chosen product (split once at the seam).

**First recover the masked coefficients.** Use B_r=O∩(r−O) and the same F as 048. Put R₁=||Δ_O||₂ and v=mean_O Δ, real by symmetry. Both factors in each product defining H_r are inside O. Expanding differences there yields

    H_r(P)−H_r(Q) = (p₀+q₀)v + O((√ε+1/√N) R₁/√N).

Indeed replacing the complementary coefficients by their constants costs O(R₁/N) by Cauchy–Schwarz and the bounded ℓ² deviations. Each remaining average differs from v by O(√ε R₁/√N) because only O(εN) entries were removed, for N sufficiently large. The leading vector of 048 now has v instead of u. Its cross term is nonnegative exactly, since Σ_O Δ=|O|v. Hence F is uniformly inverse Lipschitz to the masked coefficients, with an absolute constant for small enough ε. In particular the choice of ε does not depend on the sampling constant below.

**Why the mask controls the entire vector.** We supply the compactness proof for this discrete setting. Center frequencies by multiplying the grid samples by exp(−πi d t/N). This does not change magnitudes and makes the frequencies lie in [−1/4,1/4] cycles per unit. Suppose there is a sequence N→∞ with masked energy divided by full energy tending to zero. Write f_N(t) for the centered exponential polynomial. Pick an integer center i with probability proportional to |f_N(i)|² over one period. The expectation of

    Σ_{l∈Z} (1+|l|)^(−4) |f_N(i+l)/f_N(i)|²

is bounded by the sum of the weights, by periodicity of absolute values. With the added mask indicator it tends to zero. Markov's inequality chooses centers with bounded first sum and vanishing second sum. Normalize by the nonzero center value and translate. The resulting entire functions are one at zero, have samples bounded by C'(1+|l|)² and their samples vanish asymptotically at retained positions for every fixed l.

For compactness take a smooth cutoff equal to one on [−1/4,1/4] supported in [−1/3,1/3], and let K be its inverse Fourier transform. A centered polynomial g satisfies g(z)=Σ_l g(l)K(z−l). This follows for each exponential by the Fourier series of the cutoff times exp(2πiξz) on a unit interval, evaluated at its frequency. By six integrations by parts in ξ,

    |K(z−l)| ≤ C'' exp(2π|Im z|/3)/(1+|z−l|)^6.

Select a diagonal subsequence with convergent samples and masks at every integer. The series gives a locally uniform entire limit with value one at zero and bound C'''(1+|z|)² exp(2π|Im z|/3). Its zeros include all mask limits. Thus the disk of radius R contains at least 2(1−ε)R−O(1) zeros. Jensen's formula bounds the integral of the zero count against dt/t from 0 to R by the circular mean of log modulus, at most 4R/3+O(log R). The lower bound is 2(1−ε)R−O(log R), impossible. This gives the needed positive sampling constant.

Finally choose r uniformly over the retained coordinates or allocate equally, estimating F_r as in 048. Each variance is bounded by a constant depending only on c. Projection and the two inverse bounds give O_c(N²/M) in the scaled risk. Use 037 for the lower bound. In particular the paired arithmetic obstruction is gone on adding a single tick, even on grids divisible by every small odd prime.

## S-FOUR-050 · Exact integers with short linear lags

For every fixed c>0 under 049, exact recovery of the m+1 integer levels at error probability δ≤1/4 costs **Θ_c(N²m² log(N/δ)) three-tick blocks** on every odd grid. Use the same bounded observables and allocate equally over O. Nearest feasible F on the finite set makes a given incorrect vector with digit displacement v competitive only with probability

    ≤ exp(−c' M ||v||₂²/(N²m²)).

Indeed comparison of squared distances requires a linear deviation by at least half the squared separation. Independent coordinate sample means of bounded complex variables have directional subgaussian variance proxy O_c(N/M) for a real unit direction. The squared separation is at least a constant times ||v||₂²/(Nm²) by 049 and Parseval. Sum over all integer vectors, excluding zero. With a=c'M/(N²m²), the sum is at most (1+2Σ_{j≥1}exp(−aj²))^d−1, below δ at the stated scale. The adaptive lower bound is 038 with three ticks. This avoids both a log m penalty and a leading power of m from autocorrelation rounding.

## S-FOUR-051 · Linear lag is necessary for ordinary trial cost

Fix any block length b≥2, with one uniform shift shared by the b trials, and let 1≤K≤d, H=N/K. For the continuous box the scaled minimax risk satisfies

    R ≥ c_b min(1, N² H⁷ / M).

This applies with feedback both within and between blocks. In particular, together with 049, linear maximum lag is necessary and sufficient for the ordinary three-tick order whenever M/N²→∞.

**A high-frequency derivative estimate.** Use the product prior of 040 on positive masses. Fix an answer path, hence all its settings. Its conditional factors at shift J are averages under p of translated triangle sign probabilities. Each factor is uniformly bounded below on this prior by the consecutive-background estimate of 038, valid conditionally for every J. On zero-sum variations of the positive masses the derivative of the averaged path probability has one term per tick. It is a cyclic correlation of that tick's probability row against the product of all the other conditional factors, normalized by 1/N.

Use Fourier coefficients normalized by 1/N and call a residue high when its centered magnitude is ≥N/10. At any fixed positive fractional cutoff the coefficients of a probability row have high ℓ∞ norm O(H^(−2)) and high ℓ² norm O(H^(−3/2)). Indeed every high alias has |j|≫H, the coefficients are O(j^(−2)), and aliases of one residue have spacing ≥H. The largest such sum is O(H^(−2)), and the total high ℓ¹ norm is O(1/H). Averaging translations only decreases these bounds. A product of at most b−1 conditional factors still has high ℓ² norm O_b(H^(−3/2)): in each convolution at least one residue has magnitude ≥N/(10b), and total Fourier ℓ¹ norms are bounded by the absolutely summable triangle series. Consequently the derivative row has squared high Fourier norm O_b(H^(−7)) by multiplication of the two bounds.

**Information bound.** Take a real orthonormal set of directions on the d positive coordinates whose zero-padded N-point transforms vanish on all low frequencies, including zero. There are Ω(N) such directions since fewer than N/5+2 real constraints are imposed. The projection of a derivative onto these directions has squared norm O_b(N H^(−7)) by Parseval. Summing over the 2^b paths and dividing by their probabilities bounds total data score variance per block by the same order. Each unit direction costs O(N²) in prior score variance. Integration by parts with each constant direction gives mean error-score product one for estimating the corresponding linear coordinate. Summing and applying Cauchy–Schwarz as in 040 gives

    R ≥ c_b N³ / (N³ + M N H^(−7)).

This uses no linearization of the experiment over a finite displacement. For bounded K the order is attained by the pair estimator of 041 using lag one alone (Σ 1/w_1r=O(N⁹)), with extra ticks ignored.

## S-FOUR-052 · The multiplication table obstructs the intermediate scale

When both K and H tend to infinity, even the high-frequency price of 051 is insufficient. If M/(N²H⁷)→∞, the ratio R/(N²H⁷/M) tends to infinity for every fixed block length. The relevant obstruction is the sparsity of exact integer products.

For fixed B≥1, the residues kj with 1≤k≤K and |j|≤BH occupy o_B(N) positions. Here is an elementary proof. Let Y=floor(min(K,BH)^(1/4)), and count the distinct prime divisors up to Y of an integer sampled uniformly through X, for X equal to floor(K), floor(BH) or floor(BN). The count has mean μ+o(1), μ=Σ_{p≤Y}1/p→∞, and variance ≤μ+O(Y²/X+1) by expanding indicator pairs and flooring. Thus almost all integers through BN have count below 1.5μ. Almost all input pairs have each count above 0.9μ, and their common count is o(μ) in probability since its expectation is bounded by Σ 1/p². Thus almost every pair has a product with count above 1.5μ. Such products are contained in an exceptional set of o_B(N) integers. The exceptional pairs themselves supply only o_B(N) further products. Taking signs and reducing modulo N cannot increase the order.

In 051 annihilate these frequencies too. Still Ω(N) directions remain. On every remaining high residue the row bound improves to O((BH)^(−2)), since the shortest alias exceeds BH and alias spacing is at least the magnitude of that shortest representative (odd solutions have spacing 2N/gcd(k,N) for odd N). The other factor's high ℓ² bound is unchanged. Thus for each fixed B and sufficiently large N,

    R ≥ c_b min(1, B⁴ N² H⁷/M)

with c_b independent of B. Take arbitrarily large B after the stated high-precision limit. This separates fixed K, growing sublinear K and linear K without imposing a particular logarithmic correction.

## S-FOUR-053 · A finite leading constant for all intermediate lags

For any fixed block length b≥2 impose one of the following hypotheses: b=2, or every allowed lag through K has order N/gcd(k,N)>b. In particular this covers all K=o(N) and every fixed b for sufficiently large N. Work on the continuous 035 box with 1≤K<N. There is an exact high-precision answer involving only finite-dimensional optimization, allowing arbitrary adaptation. Let p=(p₁,…,p_d) and p₀=1−Σp_j. Form the finite menu of deterministic binary feedback trees a of depth b, labeling every internal node by a lag 1,…,K and offset l/(2N), 0≤l<2N. For each leaf s let P_as(p) be its probability, obtained by averaging over J the product of b affine sign probabilities along its path. Define

    F_a(p)=Σ_s ∇P_as(p) ∇P_as(p)ᵀ/P_as(p),
    A*= d sup_p min_q tr[(Σ_a q_a F_a(p))^(−1)],

with q a probability distribution on trees and singular designs assigned infinite cost. Then

    R=(1+o(1)) A*/M     whenever M/N^18 → ∞.

This sufficient precision regime is not an onset claim. The formula applies also at fixed N and M→∞. The nuisance shift is integrated out before differentiation. In particular a tree can use different lags after the first sign.

**Exact finite reduction.** At any node the conditional sign probability given J and the drawn index is piecewise affine in the offset, with breakpoints among the displayed knots. Interpolate by a coin on the two neighboring knots. This reproduces the original law even conditional on all underlying indices. Draw the coins at all nodes before the block and retain them, giving a randomized finite tree. Ignoring the coins reproduces the requested policy. Every finite tree was already allowed.

**Uniform regularity and a baseline.** All P_as≥c_b>0. On each level of a fixed path the chance over J that the pooled atom's required sign has conditional probability below γ is ≤γ+1/(b+1), by counting equally spaced phases on the circle. Choose γ small enough that b times this is below one. A fixed fraction of shifts is good at every level and p₀≥1/2. Derivative norms are O_b(√N) and Hessian norms O_b(N) by the product rule. There is a design with information ≥c_b N^(−7)I uniformly. Use two lag-one ticks with independent uniform recorded offsets, ignoring later signs. The parity Fourier statistics of 041 divided by their known gains give unbiased spectral coordinates with single-block covariance operator ≤C N⁸: the distinct cosine rows are orthogonal in the offset difference, parity squared is one, and every shortest odd alias has size ≤N. Differentiating means against the score and applying Cauchy–Schwarz, then using the differential inverse of 035, gives the information bound. Retain the interpolation coins for a finite design. In particular tr inverse at the optimum is O_b(N⁸). Existence and continuity of the inner value follow by compactness and this finite nonsingular comparison.

**Upper bound.** Put B=M/N^18 and use M₀=floor(M B^(−1/4)) pilot blocks of the lag-one estimator with projection as in 041. For the pilot p' and h=p−p',

    E||h||²=O(N⁸/M₀),   E||h||⁴=O(N^16/M₀²).

Indeed each spectral mean has fourth moment of its error O(N^16/M₀²) by bounded independent summands. Sum squared errors, square and use the 1/√N inverse Lipschitz bound after projection. Choose an optimal q at p'. On fresh blocks draw trees independently from q. To p' add F^(−1) times the average p' score, F=Σ q_a F_a(p'). Project back to the box.

The conditional covariance contribution to unscaled risk is at most (1+C_b√N||h||) tr(F^(−1))/(M−M₀) by the path probability ratios. The linear part of the score mean is Fh. The nonlinear remainder after applying F^(−1) has squared norm ≤C_b tr(F^(−1)) N²||h||⁴: the path Taylor residuals divided by √P_as(p') have weighted squared norm O_b(N²||h||⁴), and the standardized score matrix has Gram F. After expectation the excess relative to A*/M is O_b(N^18 M/M₀²)=o(1), with pilot fraction and covariance errors also vanishing. This uses the nonlinear Taylor remainder directly, without an assumption that the chosen optimal design varies smoothly.

**Lower bound.** Center a smooth product prior near a maximizing p*, inside the box and within Euclidean radius Cτ, τ=N^(−9/2)B^(−1/4). If necessary mix toward the box center by O(√N τ) first. Take coordinate widths proportional to τ/√N. Prior information is O(N/τ²)I. For any tree the standardized gradient rows ∇P/√P change by O_b(Nτ) over this neighborhood. With ε=B^(−1/4), the mean per-block information of any adaptive procedure including the prior divided by M is bounded in positive-semidefinite order by

    (1+ε) F_q(p*) + C_b (N²τ²/ε + N/(Mτ²)) I,

where q is the prior-averaged frequency of chosen trees. Conditional data scores are martingale differences. The added coefficient is o(N^(−7)), so dominate it by o(1) times the baseline design information at p*. The whole expression is then bounded by (1+o(1)) times a feasible information matrix. Integration by parts on the prior gives identity cross moment of estimation error with joint score. Matrix Cauchy–Schwarz gives covariance-of-error second moment at least the inverse total information. Taking trace times d yields the matching lower bound. All estimates are uniform in K under the stated order condition.

## S-FOUR-054 · A periodicity lemma up to linearly growing digit alphabets

For N=nq, fixed odd n and growing prime q at K=q−1, the upper bound of 044 extends to

    O_n(N⁴ m⁴ log((m+1)/δ)) blocks whenever 1≤m≤c_n N,

for a sufficiently small positive c_n. In particular all fixed alphabets have the fourth-power ceiling in N. This proof uses an absolutely summable inverse. Compare the finite-difference argument of S-TWO-048.

Let P,Q be the normalized polynomials of two candidates, Z=(P+Q)/2, D=P−Q and T=|P|²−|Q|². Suppose the inverse Fourier coefficients of T computed omitting the multiples of q have maximum magnitude ≤ε/N. The omitted part is n-periodic in the lag. The coefficients T_j on −d,…,d are the actual Laurent coefficients, extended by zero outside. They are O(1/N) except possibly at zero by the cap. Zero obeys the same estimate by comparison with lag n. Hence

    |T_(j+n)−T_j| ≤ 2ε/N

except at the two cutoff strips of at most 2n indices, where the bound is O(1/N).

Write R=1/Z. Its coefficients have bounded absolute sum and are O(1/N) except at zero. Indeed on the disk of radius ρ=1+c'/N the real part of Z stays bounded below by 035 and the bound ρ^d−1 on the variation from radial extension. On that circle ||R−1/Z₀||₂=O(N^(−1/2)) by the corresponding bound on Z−Z₀. Cauchy–Schwarz with the weights ρ^(−j) gives bounded absolute sum. Now R−1/Z₀=−R(Z−Z₀)/Z₀ gives the entrywise bound. It follows that |R|² has the same coefficient bounds by convolution.

Put B=Re(D/Z)=T|R|²/2 on the circle. Then B_j=O(1/N) everywhere. Convolving the differenced T with |R|² gives

    B_(j+n)−B_j = O(ε/N+n/N²)

away from the same two strips: only noncentral coefficients multiply the large exceptions. Since D/Z is analytic with real constant term, its positive coefficients equal 2B_j and its constant equals B₀. Multiplying back by Z gives D_(j+n)−D_j of the same order for 1≤j≤d−n. Indeed in the convolution all positive indices compared are inside the good range. At most n+1 extra terms cross index zero, each O(1/N²) since the Z index is then positive. At 1≤j≤n we have D_j=2Z₀ B_j+O(n/N²), D₀=Z₀B₀. Evenness of B and comparison at lags −j,n−j therefore give D_j≈D_(n−j) for 0<j<n and D_n≈2D₀ within the same error.

Choose ε=c''_n/m and m≤c_n N so all these errors are strictly less than one step 1/(2dm). Thus the unnormalized digit differences are exactly periodic and even with residue zero equal to twice the pooled count difference. They sum to zero over a full period by normalization. There are at most (2m+1)^n possible positive digit differences once a candidate is fixed.

The estimates of 043 on ordinary modes achieve the required lag tolerance in O_n(N² m² log(N/δ)) blocks. Use half tolerance per candidate. For distinct candidates the numerator of 044 now includes D₀(1−X^n), with digit differences there taken in normalized units. It remains nonzero by parity and has degree ≤n. At the first frequency D is purely imaginary and nonzero, and Im Z is positive. Thus some two lags of the same residue have a nonzero raw integer gap as in 044. Estimate all needed contrasts from one new independent batch using zero weight on multiples of q, error probability δ divided among the polynomially many tests. Each has variance proxy O_n(N⁴m⁴/M) after raw scaling. This establishes the announced bound, including the first-stage cost. Computation of the finite list is not charged as a clock trial.

## S-FOUR-055 · Three digit levels give a cubic law at cofactor three

For N=3q, growing prime q, K=q−1, **m=2 has exact cost Θ(N³ log(1/δ))**. The same grid at m=1 costs Θ(N² log(N/δ)) by 042. Here m is the largest digit, so m=2 means ternary data. The upper bound uses an integrality condition at a sixth root of unity. The lower uses the simultaneous rounding lemma of S-TWO-042.

**Upper bound.** Start with the constant-size coarse list from 054. Any distinct survivors, after possibly swapping, have difference c₀=−2,c₁=c₂=1 on residues modulo three (the zero residue is twice the pooled difference). Indeed c is even, has zero sum and entries in [−2,2]. In raw counts define D as the difference polynomial including the pooled difference −1. On ordinary Nth roots X one obtains

    D(X²) = [−(1−X³)+X²−X]/(1+X³) = (X²−1)/H(X),
    H(X) = 1−X+X².

Set z_j=x_j+y_j and W=Σ_{j=1}^d z_j(X^(2j)−X^(−2j)). The coefficient w_t on the cyclic grid equals 2(−1)^t at nonzero multiples of three with 0<t<N, because the two digits there are forced to be 0 and 2. Write E for the raw autocorrelation difference in the X variable (lags doubled modulo N). Then

    2 H E − (1−X²) W

is a period-three sequence in coefficient space since it vanishes at every ordinary root.

The squared distance of E from period-three sequences is Ω(N). Otherwise along a subsequence with distance squared o(N), rounding the folded means to integers produces an even period-three vector e with E=e except on o(N) sites. Evenness follows from reflection of the raw autocorrelation. Take a long interval inside 0<t<N/2 free from exceptions, and its reflection. On the interior of each, w_t−w_(t−2) is the same period-three sequence. Summing three such differences at a multiple of three gives zero, so w_t repeats with period six there. More precisely w_t=2(−1)^t+b_t on the positive interval, with b of period three and b₀=0. Indeed the differences determine this correction successively from the fixed multiples of three. Here and below negative indices use centered representatives modulo N. Reflection makes w_t=−2(−1)^t−b_(−t) on the negative interval. The common differences force b_t=−b_(−t), since the two corrections can differ only by a constant and both vanish on residue zero.

Subtract e and b globally. The residual identity 2H(E−e)=(1−X²)(W−b) holds on the cyclic grid, because its discrepancy is period three and vanishes throughout the good interval. Cut this identity inside the two good intervals, retaining the segment containing zero. Extend E−e by zero outside, and W−b by 2 sign(t)(−1)^t there. The identity holds on all integer sites since the extensions agree for more than the stencil width near the cuts. Thus as finite Laurent polynomials, for some integer Laurent polynomials R and L,

    2H R = (1−X²) [2(1−X)/(1+X) + L(X)].

Here the infinite signed alternating sequence is interpreted only after differencing: multiplying by 1−X² leaves 2(1−X)². At α=exp(iπ/3) this forces 2(1−α)/(1+α) to be an algebraic integer, impossible because its quadratic norm is 4/3. This establishes the distance bound.

Parseval now gives ordinary raw spectral squared gap sum Ω(N²). With nine fixed absent odd primes the proof of 039 gives Σ_ordinary J_r⁸=O(N) by the ninth-power counting tail. Thus at least one ordinary magnitude gap in raw units divided by J_r⁴ is Ω(√N). The parity estimator of 039 at that frequency separates the two candidates with M=O(N³ log(1/δ)). Use it for the bounded list, paying the same order. The first-stage cost of 054 is smaller.

**Lower bound.** Use the same difference c, setting z_j=2 at multiples of three and z_j=2±1 elsewhere. This always gives legal digits with the stated pooled difference. In the doubled cyclic variable set

    w_t=2(−1)^t+v_t   (1≤t<N),
    v_(3i+1)=(−1)^i C_i, 0≤i<q,    v_(N−t)=−v_t,

with v zero on multiples of three. Take C_i=S_(i+1)−S_i in {±1}, S₀=0, S_q=1, with interior cumulative targets μ=5/6. The rounding lemma and two-stage construction in ../TWO/REPORT.md S-TWO-042, “Choosing the signs”, apply unchanged to the real and imaginary rows of T=−X³ for all Nth roots X. Only the number of rows and entry bounds matter. Therefore

    C(T)=Σ C_i T^i = μ+(1−μ)T^(q−1)+O(|1−T|√q)
         = 2/3 + O(|1−T|√q),

because T^q=−1. On ordinary roots,

    W=2(1−X)/(1+X)+X C(T)−X^(−1) C(T^(−1)).

Replacing C by 2/3 cancels the two poles of D at the primitive sixth roots since 2(1−α)/(1+α)+(2/3)(α−α^(−1))=0. The possible pole at −1 is canceled by X²−1. The error costs O(√q) after multiplication by D because 1−T=1+X³=(1+X)H. Thus ordinary raw spectral gaps are O(√N). The path estimate in 045 now gives O(N^(−3/2)) probability gaps and O(N^(−3)) per-block divergence. Binary testing gives the stated lower bound. This derivation uses the prime cofactor rounding lemma in S-TWO-042 and the specific sixth-root obstruction above.

## S-FOUR-056 · Exact crossover for growing digit alphabets

At N=15q, K=q−1, q a growing prime, the binary fourth-power mechanism of 045 extends to **all positive integer digit maxima m, even varying arbitrarily with N**. The sharp two-tick block count is

    Θ( min(N⁴ m⁴, N⁸ m²) log(1/δ) ),   0<δ≤1/4.

The methods exchange roles at m=N². A larger pooled count suppresses the four ordinary defects quadratically but the concealed harmonic only linearly. The upper bound holds for every fixed odd cofactor n>1 at N=nq, K=q−1, with constants depending on n. The lower bound transfers whenever a fixed digit witness has bounded raw ordinary gaps and a purely imaginary difference at every ordinary frequency. Equal selected totals hold in 045, but a nonzero pooled difference is also permissible if the real parts still agree. S-TWO-049 provides such a witness for every fixed odd cofactor and m≥3. See S-TWO-055 for the combined classification.

### Upper method one: pay for the hidden frequencies directly

Use M=C_n N⁸ m² log(1/δ). On the bounded number of nonzero frequencies divisible by q use the lag-one estimator of 041 with variance proxy O(N⁸) per block. Bring each to error ≤ε/m with failure ≤δ/2 in total. For the remaining modes use the ordinary sampling of 042, achieving squared spectral error sum O_n(N² log(N/δ)/M) by coordinate concentration. Constants ε below can be arbitrarily small for sufficiently large C_n.

Any two feasible tables satisfying these bounds have every coefficient difference O_n(ε/(Nm)). In fact an elementary finite-grid argument suffices. For D=P−Q and Z=(P+Q)/2, set B=Re(D/Z) as in 054. Each coefficient of the trigonometric difference T=|P|²−|Q|² is bounded by 1/N times the sum of all absolute spectral errors between the tables, hence ≤C_n ε/(Nm) with the above allocations. Convolution with |1/Z|², retaining analytic coefficients and multiplying by Z increases this bound only by an absolute factor by 054. Thus each coefficient of D is below one digit step and all agree. The coefficient bound uses the full measured grid and the degree-d support.

### Upper method two: localize, then test only a bounded basis

Suppose m≤N² and use M=C_n N⁴m⁴ log(1/δ). Obtain a coarse feasible list with ordinary inverse coefficients accurate to ε/(mN) as in 054 and omitted squared magnitudes accurate to ε N²/m² by the preceding individual measurements. The ordinary accuracy costs O_{n,ε}(N²m² log(N/δ)), covered by M. For m≤c_n N the original periodicity lemma applies. For larger m the **entire** lag coefficient difference is bounded by

    O_n(ε/(mN) + ε N/m²).

In the proof of 054 the cutoff strips now contribute only O_n(ε/(mN²)+ε/m²) after convolution against a noncentral coefficient. The same change applies to the few extra products crossing zero when recovering D. Consequently periodicity errors are O_n(ε/(mN)+ε/m²), below one step for sufficiently small ε since m≥c_n N. All candidate differences are exactly periodic and even throughout.

Choose one listed vector as origin. Every listed raw vector lies in an affine family with at most n parameters, including the implied pooled change. Hence **all** raw same-residue autocorrelation contrasts are polynomials of degree at most two in those parameters. Represent them by their rows in the monomial basis of dimension at most (n+1)². Select any maximal-volume independent set of rows, using Euclidean volume in their common span. Each other row has coefficients of magnitude ≤1 in this basis by replacing one row at a time. Estimate only the selected raw contrasts to error <1/(4(n+1)²) simultaneously by a fresh batch as in 054. This resolves all raw integer contrasts by linear combination and rounding. By 044 and 054 no two listed vectors have the same contrasts. There is no union penalty depending on m. With an empty preliminary list report arbitrary output on that failure event.

### Lower bound for n=15

Retain exactly the same 0/1 digits of 045 and increase the pooled atom to bring each table to total 2md. The two totals of selected digits agree. At every ordinary frequency the difference polynomial is purely imaginary, so the extra common constant changes no raw squared gap. The normalized ordinary gap is O(1/(N²m²)). At exceptional nonzero frequencies the normalized gap is O(1/m) by the sum of absolute probability differences. Each path probability difference is therefore O(1/(N²m²)+1/(N⁴m)) by 045. The path probability lower bound is unchanged. Testing yields the displayed minimum with the log factor.

## S-FOUR-057 · Two spare positions remove a fourth-power penalty

The choice of grid size, even with the same lag budget and the same number of observed digits, can change the sampling exponent. For any c>0 and K≥cN, N=2d+1, **O_c(1) extra unused grid positions suffice** to attain ordinary order with two ticks on every large grid. Take the next odd N'≥N congruent to 1 modulo twice the product of the first five odd primes and every odd prime ≤2/c (duplicates removed). Keep the same index assignment, now at rates j/N', and reset by a uniform shift on the new grid. Both the alphabet spacing and the shift law change with the grid, so this is a design choice. Neither extra draws nor increased lag are required.

There is no nontrivial divisor below N'/K, and 039 gives Σ J_r⁴=O_c(N') over all nonzero frequencies. Restrict available lags to floor(N'/2) if necessary. The upper arguments of 035,039 apply without change to the zero-padded polynomial, since the squared-modulus degree remains d and the new sample count exceeds 2d. The continuous risk is Θ_c(min(1,N²/M)). For the integer problem allocate proportionally to J_r⁴. Then every interpolated coefficient of the squared-modulus error has subgaussian proxy O_c(1/M). Project onto the finite list in maximum coefficient norm. By the convolution inverse of 054,056 this bounds each mass error within a constant times that maximum. Thus M=O_c(N²m² log(N/δ)) suffices. The 038 lower bound still holds: the fixed consecutive background has length comparable to N' and the separation step there remains ≤half its length for large d.

**An infinite exact two-position example.** Take N=15q, K=q−1 and primes q≡1 modulo L=3·5·7·11·13. On N'=N+2 the residue is 17 modulo L, hence all five primes are absent and no nontrivial divisor lies below N'/K for large q. On the original grid binary exact cost at fixed error is Θ(N⁴) by 045. On the padded grid it is Θ(N² log N). For existence of arbitrarily large such primes, take x divisible by L and any finite set of primes to avoid. The cyclotomic value Φ_L(x)>1 for large x is 1 modulo every excluded prime. At any prime divisor the order of x is L since X^L−1 is separable there. Thus that prime is 1 modulo L.

All of these digit boxes occur as genuine margin fibers: take b=1 and the least even a with a²≥d. By 031 every group is single. Choose d of them and leave other margins zero as in 004. This uses a fraction tending to one of the available invisible coordinates, without a prime-value hypothesis on the norm of the rotation.

## S-FOUR-058 · Exact digits on the original grid by controlled pooling

Even at the minimum grid N=nq and K=q−1 one can remove the integer obstruction through a known randomized encoding. Keep the continuous clock experiment otherwise fixed. When selected bin j occurs, send atom j with probability a_j and zero otherwise, independently before the common cyclic shift. This adds no channel to the observer. For fixed n and 1≤m≤c_n N one design gives **Θ_n(N²m² log(N/δ)) exact sample cost**, uniformly over this range.

Place in each residue class modulo n, among the d positive positions, one example of each of the retention values

    1, 1−2^(−t)  for 1≤t≤2+floor(log₂ m).

Arrange all nonunit entries between two unit entries in that class, with unit entries at both ends. All remaining values are one. There is room for large N since each class has order N positions. Every retention lies in [1/2,1]. Take the same ordinary measurements as in 054, giving inverse coefficient errors ≤ε/(mN) with the stated cost. Before integrality is used in 054, its estimate for the lag-n differences gives

    |a_(j+n) Δx_(j+n)−a_j Δx_j| ≤ C_n(ε + m/N).

Choose ε,c_n so the bound is below 1/16. Within one class all unweighted entries have the same integer difference u: consecutive ones are at most two steps apart, so their difference is below 1/8. If u is nonzero take t=2+floor(log₂|u|). Then

    1/4 ≤ |u|/(2^t−1) ≤ 1/2.

The distance from u to (1−2^(−t)) times the integers is therefore at least (1−2^(−t))/4≥3/16. This contradicts the adjacent unweighted test. Thus u=0 and every intermediate difference also vanishes. This is a nearest-neighbor integrality argument. No long sum of approximation errors is used. The lower bound of 038 applies to any retained atom with retention at least half, by the same conditional background and individual digit changes.

In the binary case a single retention 3/4 between unweighted entries suffices. The continuous obstruction remains: the attenuated box still contains the common central box with all positive probabilities between 1/(8d) and 1/(4d), so the one-mode lower argument of 039 about an interior point still applies. The design changes exact integer distinguishability while leaving the continuous order unchanged.

## S-FOUR-059 · Native control isolates the midpoint

At N=105 (n=15,q=7), define E_l as the raw autocorrelation of x minus that of y from 045. Duck 2.3.5 core 0.11.3 computed (E₂₅−E₁₀,E₁−E₁₆) by GEN3_COMPLEX_PRODUCT at 128 bits. Each row subtracts two cyclic shifts of x and appends the opposite subtraction for y. Multiplication by the stacked counts gives the contrast directly. All lag differences are multiples of 15.

* FOUR_CONTRAST_BASE at m=1 and FOUR_CONTRAST_LARGE at m=100 both returned COMPLETED with exact real entries (1,−1) and zero imaginary parts. Both GEN6 jobs checked both real endpoints on both entries. No control_outcome returned.
* FOUR_CONTRAST_WRONG uses the failed 046 digits with the same assertions. Status FAILED at step defect. **control_outcome = FAILED_AS_DECLARED**. FOUR_CONTRAST_LOCATE read those operands directly and returned COMPLETED, CERTIFIED_ENCLOSURE, entries (0,−1) exactly, no control_outcome. The precursor retains the origin contrast but loses the midpoint one.

The input generator is native_contrast.py. Each contrast_{BASE,LARGE,WRONG} prefix has _operands.json, _job.json, .json, .submitted.json, .return. contrast_LOCATE.json uses the data from contrast_WRONG_operands.json, with .submitted.json and .return. These checks cover two selected contrast rows, while 045–046 give all-lag evidence.

## S-FOUR-060 · A deterministic repair using the original sum labels

No thinning coins are needed to obtain 058's exact-digit rate at the same grid and lag. The key is that the two zero-cost outer readings of a single group accompany a middle sum count of size 2(m−x). Assigning a small number of these previously pooled labels can forbid every nonzero periodic difference.

Fix N=nq,K=q−1 as in 054. Put l=1+floor(log₂ m). In each residue class modulo n of the positive positions choose l consecutive positions within that class and put single groups there. Use the following counts at these atoms, numbering locally from one:

    y_i=2(m−x_i)+x_(i−1),     x₀=0.

Route the middle sum label of each chosen group to its own atom and one of its extreme labels to the next atom if there is one. All other labels of these groups go to zero. Use 035 on the other positions. This is a deterministic map of **the one observed sum label** on each draw. No trial measures two counts together. There are enough singles by 025's geometric lower bound when d=h−1 grows and m≤c_n N. Alternatively take the b=1 realization in 057.

The total population is unchanged. Only nl=O_n(log N) coordinates differ from 035. Each mass stays ≤3/(2d), so the uniform positive real-part bound on the circle changes by at most O_n(log N/N). Thus the 054 argument through periodicity applies with adjusted constants. Every surviving pair has raw positive digit-count difference on the **encoded** grid constant in each residue class. For one class call this integer u. Then the chained input differences satisfy

    Δx_i=−(1−2^(−i))u.

Thus 2^l divides u. A nonchain position in the same class has |u|≤m<2^l. All classes vanish and the original vectors agree. The coarse list therefore needs no additional comparison. For the matching adaptive lower bound fix all chain digits and vary only other digits as in 038. On the first half of the grid deleting O_n(log N) labels does not affect the constant background estimate. Hence **Θ_n(N²m² log(N/δ))** blocks suffice and are necessary. For m=1 this changes just one position per residue class.

## S-FOUR-061 · A fixed encoder cannot remove the continuous weak direction

In contrast, consider *any* fixed stochastic map from one fresh carry to the same N=2d+1 atom grid, applied independently and identically on both ticks before the shared shift. Even access to the full carry on encoding cannot evade the following bound at N=nq, K=q−1, n fixed odd >1. In the original digit coordinates θ_j=x_j/m∈[0,1], take loss ||θ̂−θ||₂²/d, four times the scaled positive-coordinate loss of 037. The continuous risk is at least

    c_n min(1/d, N⁸/M).

The encoded distribution depends affinely on θ. Varying a single digit by one changes at most four original cell masses by 1/(2d) each. Thus the gradient of any encoded squared Fourier magnitude has Euclidean norm ≤4/√d. At θ=(1/2,…,1/2) select a unit vector annihilating the gradients of the d−1 nonzero magnitudes other than frequency q (indexed up to sign). At symmetric displacements ±t times this vector, t≤1/2, those squared magnitudes agree **exactly**, because they are quadratic. The q magnitude squared changes by O(t/√d). Every lag below q requires an alias divisible by q there. Thus each path probability changes by O_n(t/(√d N⁴)).

There is a uniform lower bound on those probabilities for every encoded law. Condition on each pair of unshifted atoms. The orders of the two lags along a fixed path are ≥q, so the good-shift intersection estimate in 045 applies separately to these atoms. Averaging preserves the bound. Binary testing with t a small multiple of min(1,√d N⁴/√M) gives the result. This applies to 060 too. The stronger all-budget bound 039 uses the geometry of its particular encoding. Changing the encoder between settings, as in S-THREE-040–044, is a different resource.

## S-FOUR-062 · Sharp continuous price when the encoder itself is a design variable

At the minimum odd grid size, let the statistician choose a single fixed encoder from carried states to atoms, used independently on both draws of every block. Under the five-fixed-absent-primes and lag hypotheses of 039, the optimal risk in the original continuous digit coordinates θ is

    Θ( min(1,N²/M) + min(1/d,G⁸/M) ).

One **deterministic** encoder below achieves this for every M simultaneously using just the sum labels. Assume enough single groups to use O_c(log d) of them, automatic for the full fiber by 025 or the singleton realization of 057. The lower bound applies even to a stochastic map of the full state. For N=15q,K=q−1 the original encoding has risk of order min(1,N⁸/M). The optimized encoder has ordinary risk to M of order N³, then an error plateau of order 1/N through M of order N⁹, then order N⁸/M. The continuous high-precision penalty remains despite exact recovery of many integer levels at ordinary cost.

**Lower bound.** The baseline is 037 for arbitrary binary channels, even with shift revealed. In detail vary one digit in each group independently about 1/2 by ±ε. At least d/2 groups exist. A sign change moves the four cells of a square by ε/d each, with disjoint groups. For any binary channel with mean b at the center the squared changes summed over signs are O(ε² b(1−b)/d) by subtracting b from its values and using center cell masses ≥1/(4d). As in 037 this gives the baseline.

For the additional term use 061 at r=N/n with n maximizing G when G>1. Every allowed alias there has size ≥G. We justify the needed positive path probability floor even when N has small factors. A lag of order D≥3 samples an odd grid. The fraction of shifts for which a specified pooled sign probability conditional on any atom is below γ is at most γ+1/D. For two ticks choose small γ so that the two such fractions sum to less than one. Thus even varying the two atoms arbitrarily and then averaging over them leaves a fixed path probability floor. The direction argument now gives the second term. When G=1 it is already covered by the baseline.

### First construction: a fixed thinning

Take the exceptional frequencies of 039 and enlarge them to all nonzero multiples of N/b, with b a bounded common denominator dividing N (take the lcm of the exceptional denominators and 1). Their aliases have size O_c(G) by 039. The remaining ordinary modes have Σ J_r⁴=O_c(N). Among the last b positions attenuate the selected counts by 1/√d. Fill in the omitted squared magnitudes by treating the autocorrelation coefficients at those b lags as zero. The actual coefficients are O_c(d^(−3/2)) by the cap on all positive atoms and the fact that at most b nonconstant products enter there. More explicitly, the missing part of the inverse transform is b-periodic, so subtract the measured ordinary inverse coefficients at the corresponding final lags. Frequency zero is supplied exactly.

The ordinary estimates from 039 have expected summed squared errors O_c(N²/M), and each ordinary inverse coefficient has mean squared error O_c(1/M). By the b-point Fourier inversion, the restored exceptional magnitudes have total squared error O_c(N²/M+1/d) in expectation. Project onto the feasible spectral image and use 035. Set the last b digit estimates to their midpoint, paying O_c(1/d). This obtains the first two regimes. A direct high-precision inversion described below covers the third one.

### Deterministic design without discarded digits

Use L=floor(log₂√d) and the final bL consecutive positions. In each class modulo b assign a chain of L singles in increasing position order. Write y for the raw encoded count in units where each input digit lies in [0,1]. Within each chain use

    y₁=θ₁,     y_i=θ_i+2(1−θ_(i−1)),   2≤i≤L.

Route an outer sum bin to its own index and the middle bin to the next one, except at the end of the chain where it is pooled. Use 035 on other positions. The matrix direction differs from 060. Here **the inverse** grows geometrically with depth. Put a₁=0, a_i=2 otherwise. Then

    Σ 2^(−i)(y_i−a_i) = 2^(−L) θ_L.

All y_i become probabilities after division by 2d. The circle lower bound still holds with a smaller absolute constant because O_c(log d) entries changed by O(1/d) each. Write A_j for the autocorrelation at positive lag j. In the final bL positions,

    A_j = p₀ y_j/(2d) + O_c(log d/d²),

since the other products are between two small positive masses. The weighted average of A_j in each chain, using 2^(−i) normalized to sum one, differs from the **same quantity** across all b chains by O_c(d^(−3/2)). The offsets are identical and the residuals scale as 2^(−L)/d. The missing inverse coefficients are periodic with mean zero over the b classes. Thus center the b weighted averages of the observed ordinary part and negate them. This restores the missing inverse coefficients with total expected squared error O_c(1/M+d^(−3)). No estimate of p₀ is required. Equivalently the reconstructed spectrum has expected squared error O_c(N²/M+1/d). Projection and the uniformly positive analytic inverse give this order in scaled encoded mass loss.

### Back substitution without a dimension penalty

Use the unprojected Laurent autocorrelation coefficients. In the completion regime their individual second and fourth error moments are O(σ²), O(σ⁴) where σ²=1/M+1/N³, by bounded bias and subgaussian noise as in 042. In the direct regime spend half the blocks on ordinary modes and the other half on the bounded number of exceptional magnitudes with their actual aliases. Then σ²=1/M+G⁸/(N²M), with no bias. Choose the smaller expression. Use a constant estimate if M<N².

With e the coefficient error, E||e||₁²=O(N²σ²). The event ||e||₁ exceeding a fixed small constant can therefore be charged O(N²σ²) for a clipped estimate. On the complement use the exponential log inverse of 038. Its linearization at the true polynomial acts by convolution with bounded absolute sums and a bounded Fourier half-selection, by the reciprocal bound of 054. Thus each linear coefficient has second moment O(σ²) by the triangle inequality in mean square, without independence between coefficients. The nonlinear remainder per coefficient is at most C||e||₂² by 041, with squared expectation O(N²σ⁴)=O(σ²), because the fourth moments are uniform and N²σ² is bounded. These assertions use the positive real-part bound of 035 with the stated small change for chains.

Undo the scale 2d. In each chain the ith reconstructed digit has squared error O_c(4^i N²σ²) before clipping, on the good event. Sum 4^i over all chains to obtain O_c(d), since b is bounded and 4^L≤d. Unchained digits incur O(N²σ²) each. Divide by d for the target loss. The thinning design has the same bound since the b inverse multipliers there have squared sum bd. Thus either **one fixed encoder** works throughout. Only the estimation method and sampling allocation depend on the budget.

## S-FOUR-063 · The same deterministic design protects exact counts

At N=nq with K=q−1, b can be taken to be n. The integer guarantee of 060 holds for the chain of 062 whenever m<2^L−1. Indeed the periodicity argument still applies, and a common encoded difference u forces Δx_i=(2^i−1)u, hence u=0 by the last coordinate. The untouched background still supplies the lower bound. This gives a single assignment with optimal continuous risk among fixed encoders and ordinary exact count complexity for every m in the stated range.

## S-FOUR-064 · A single map for both scales

The range of 063 can be raised to m≤c_n N without changing the map with m. In each residue class, before its 062 tail chain, place a disjoint 060 chain of length 1+floor(log₂ N). Keep at least one untouched position per class. This is feasible for large N since only O_n(log N) single groups are used. The added inverse recursion divides by two at every step, so its row sums of absolute coefficients are at most one. It preserves the 062 error bounds. The final tail estimates use only unconstrained positive masses bounded by 3/(2d) in cross terms, so the extra chain does not change their argument. For discrete data 060 forces the common difference u to vanish in each class. Both triangular chains then recover all input digits exactly. This one deterministic encoder attains the continuous optimal order over all M and the integer ordinary order through linear m.

## S-FOUR-065 · How many digits must be rerouted? A sharp logarithmic price

At N=nq, K=q−1 as in 043, put s=(n−1)/2. Start from the original 035 assignment of one extreme bin per lost digit. Among fixed **deterministic** encoders using positions 0,…,d, achieving the order of 062 requires and suffices to change the routing of

    (s/2 + o(1)) log₂ d

digits. Count each digit whose column of the encoded affine map changes. For rotations having only single groups the same leading count holds for individual sum labels. Sufficiency uses single groups at specified positions, available by choosing the initial order. For nonsingular encoders the lower bound concerns even just attaining O_n(1/d) risk at M=N⁴. It does not restrict stochastic routing or use of positions beyond d.

### Upper construction with exactly s chains

The missing inverse coefficients are even on residues modulo n and have zero mean. Hence knowing the values at residues 1,…,s suffices: reflect and use the zero-sum equation at residue zero. Use the 062 tail chains only at those s residues in the last nL positions. This moves precisely s(L−1) previously pooled middle labels. Estimate p₀ by the clipped square root of the zero-lag inverse coefficient from ordinary modes including frequency zero. Use a fixed positive lower clip below the true p₀². The squared error is O_n(1/M+1/N²), with corresponding fourth moment O_n(1/M²+1/N⁴), because the omitted terms and the nonconstant square sum are each O_n(1/N). Multiplying this estimate by the known weighted offset divided by 2d incurs negligible error. Thus each of s chain averages again estimates the missing inverse contribution to mean squared error O_n(1/M+1/N³), with matching fourth-moment order. Use symmetry and zero mean, and repeat 062's estimation proof. This attains its all-budget rate.

### Necessity by integer minors

It suffices to consider t=O_n(log d) changed digits. Let B be the integer linear part of the map from θ to 2d times the d positive encoded masses. The original matrix is identity. An unchanged column has positive-row derivative exactly one on its assigned atom and zero elsewhere. Its negative corners share a single sum label with coefficient −2. If this label were assigned to a positive atom, both positive corners would have to be sent there, leaving a zero column. Thus it is pooled and the two positive corners split between the assigned atom and zero. At the center each such square contributes exactly its baseline masses even when labels are shared. If B is singular there is an exactly invisible line. A sparse null direction alone need not violate the plateau, but precludes arbitrarily accurate estimation as M increases. For now require nonsingularity, as is necessary for the all-budget rate.

At the central table p is within O(t/d) in total variation of the baseline by summing the contributions of the changed squares. The derivative of the squared spectral magnitudes in the positive encoded masses is invertible by 035. For a real unit vector v in the s coordinates q,2q,…,sq, let Uv be 2d times the inverse differential on the vector supported there. By 040 each entry (also the implied zero entry) is O_n(1). Moreover ||Uv||₂²≳_n d by Parseval: the spectral derivative 2 Re(conj(P)δP) has norm at least one on the grid, and the implied zero coefficient after scaling contributes only O_n(1) squared. Outside O(t) changed rows, B is identity, so ||B^(−1)Uv||₂²≳_n d too.

Take opposite displacements ±a B^(−1)Uv about the center. Ordinary magnitudes squared agree exactly by quadratic cancellation. On the s omitted coordinates their differences are 2av. Per-path probability differences are O_n(a q^(−4)), by the alias estimate of 039. Choose a a small constant divided by max(1,||B^(−1)Uv||∞). Then M=N⁴ blocks have vanishing divergence. An O_n(1/d) risk bound requires

    ||B^(−1)Uv||∞ ≳_n √d    for every unit v.

Only O(t) rows can supply such values. Choosing successively a unit vector orthogonal to already selected rows and a row witnessing this inequality gives an s-row minor of B^(−1)U of magnitude ≳_n d^(s/2) by Gram–Schmidt.

We bound the same minor above. Restricted to changed output positions and changed digits (take their union of indices), B is a block of order O(t), identity elsewhere. Every minor of its inverse is bounded by the maximum absolute complementary minor of B by Jacobi's identity and |det B|≥1. Every column of B is a sum of two directed incidence columns, dropping the row for atom zero: each square has two positive and two negative corners. A minor containing h affected columns is thus at most 2^h by multilinearity, since a reduced incidence minor is 0 or ±1 by leaf expansion or zero column sum. Hence the inverse minors cost at most 2^t. Cauchy–Binet on this block, with bounded entries of U, gives

    c_n d^(s/2) ≤ C_n (1+t)^s 2^t.

Taking logarithms gives t≥(s/2) log₂ d−O_n(log log d). In the upper design each middle-label move changes exactly one digit, so the leading coefficient matches. When doubles are present one label can affect two digits, giving only half this lower coefficient for the number of label moves. The direct substitution of label count in the minor estimate fails precisely at that step. The exact label minimum with mixed groups remains open.

## S-FOUR-066 · Individual labels on single squares, to bounded additive error

For the all-single designs of 065 the minimum number t of moved sum labels is

    (s/2) log₂ d + O_n(1)

for any fixed admissible constant in the rate bound large enough for the construction. The implicit lower error also depends on that constant. Here is how to remove the polynomial factor in 065.

By generalized Cramer's rule the selected minor is, up to sign, the determinant of B with the selected s columns replaced by U, divided by det B. Indeed multiply on the left by B⁻¹ and expand along the untouched unit columns. Each s-row determinant of U is bounded by a constant. It suffices to bound the sum of absolute maximal minors of the remaining d by d−s matrix by 2^(s+t).

Keep columns with at most one move intact. Their nonzero forms are a unit column, a gain edge e_i−2e_j or a sum edge e_i+e_j. The latter two each cost one move, and the sources i of the gain edges are distinct. For each remaining column with at least two moves expand as the sum of two incidence columns as in 065. Pay one move per expansion for the factor two in the number of terms. The other move can pay for the resulting incidence edge.

In any term view unit columns as anchors on vertices and all two-entry columns as edges. Loops retain their combined coefficient. Zero columns give zero. In each connected component a nonzero maximal minor requires as many retained rows as columns, hence a tree with one row omitted, an anchored tree with no omission, or a unicycle with no omission. Exactly s components are unanchored trees. The absolute minor sum factors over these components.

Write g for the number of gain edges in a component and h for its remaining edges excluding anchors. In an anchored tree, expansion from leaves toward the anchor costs at most 2^g. In a unicycle the two cycle orientations cost at most 2·2^g together, covered by 2^(g+h) when h≥1. If h=0 the cycle is consistently directed by source uniqueness, so its absolute factor is 2^(cycle length)−1. These bounds include loops.

In a pure gain tree all edges point toward one sink. With row r omitted, each edge is matched to its endpoint farther from r. The absolute determinant equals 2 raised to the distance from r to the sink. Summed over r this is at most 2^(g+1)−1, since the ordered distances beginning at zero increase by at most one at each step. In a general tree remove the h other edges. Group possible omissions by which of the h+1 gain trees contains r. Within that tree apply the pure bound and elsewhere bound each gain edge by two. This gives at most (h+1)2^(g+1) ≤ 2^(g+h+1). Isolated vertices obey the same bound.

Multiplication and the expansion cost give the claimed sum. The denominator has magnitude at least one. Apply the lower minor bound in 065 and the s-chain construction there. A mixed label can create both a gain edge and a sum edge for a single move, so this accounting uses the single-square hypothesis.

## S-FOUR-067 · One large atom gives a contrast, with a scaling obstruction

**Correction to the initial handoff.** A constant number of moved labels yields a uniform raw contrast of at least m on every nonzero periodic difference. The initial assertion that this alone gives ordinary trial cost was based on dropping one factor of N. The corrected trial upper bound from this contrast is O_n(N⁴m² log(N/δ)) through m≤c_n N, at N=nq and K=q−1 as in 054.

Start with 035. At each of 2n single squares retain the assigned outer count x at its own position. Send its other outer count x and its middle count 2(m−x) to a common atom a=floor(d/4), distinct from all donor positions. Thus atom a now carries at least 2nm raw counts for every table. The map is triangular after reordering and has bounded inverse norm depending only on n. Every positive atom still has O_n(m) counts. The uniform real-part bound of 035 changes by O_n(1/d).

The following argument also works in the presence of the 065 tail chains. Place donors outside those chains. Every positive position in fixed-width neighborhoods of a and d−a except a has at most m counts. At all other positive positions the bound O_n(m) suffices.

Retain candidates consistent with 054's ordinary inverse coefficient estimates to tolerance ε/(Nm), with ε>0 small depending only on n. The argument of 054 uses only the circle bound and positive atom cap until the final rounding, so it applies to the encoded counts with adjusted constants. In particular the raw difference polynomial D for any two survivors satisfies

    D₀=c₀/2,    D_j=c_(j mod n) for 1≤j≤d,

with even period c of sum zero. Put Z equal to the **average raw** polynomial. Work in the cyclic polynomial ring modulo X^N−1 with star denoting reversal. D+D* is periodic, so the raw autocorrelation difference T satisfies

    (1−X^n)T=(1−X^n)D · (Z*−Z).

Indeed T=DZ*+D*Z. All coefficients on the left have magnitude O(εNm) at the first tolerance because the missing modes cancel and raw scaling multiplies by (2dm)². To reduce that to O(εm) take tolerance ε/(N²m), using the larger trial budget stated above.

If R=max |c_j|>0, take i maximizing |c_i| among **all** residues, allowing zero. The coefficients of H=(1−X^n)D on [0,n] are c₀/2,c₁,…,c_(n−1),c₀/2. The other nonzero coefficients lie in [d+1,d+n] and are −c_(j mod n). At j=a+i the factor Z*−Z in the convolution reads −Z_a at term i. Every other low term reads a nonpositive value of magnitude at most m near a. The end terms read nonnegative values bounded by m near d−a. Signs of c now matter. On either full period the total positive and total absolute negative weight are equal, at most nR/2 each. Thus total possible opposition costs at most nRm. When i≠0 the chosen term contributes at least 2nRm. When i=0 it contributes at least nRm, but n is odd, so each sign has at most floor(n/2)R weight by counting the smaller sign class in a zero-sum period. Hence even then at least Rm survives. This contradicts the tolerance because R≥1.

Thus the encoded counts coincide at the finer tolerance. Recover all digits by triangular inversion.

## S-FOUR-068 · Joint label cost with the contrast method

Adding the 067 atom outside the 065 tail chains preserves the optimal continuous risk. Its mass is O_n(1/d) and the extra inverse has bounded norm. This uses (n−1)/4 · log₂ d + O_n(1) label moves, optimal to bounded additive error on all singles by 066. The exact-count upper bound contributed by the contrast is the corrected one of 067. The original simultaneous claim at ordinary trial cost through linear m is withdrawn for this argument. Section 071 gives a working joint construction with additional moves.

## S-FOUR-069 · The general price counts weak frequency pairs individually

This extends the continuous label count of 066 beyond prime cofactors. Keep the hypotheses of 039 including five fixed absent odd primes. For every divisor 1<n<N/K of N set

    g_n = min {D/n : n divides D, D divides N, D≥N/K}.

Work along a sequence where the set of these small divisors is fixed, and each g_n/N^(1/4) either stays bounded or tends to infinity. Every sequence admits such a subsequence by finiteness and compactness. Put

    s = (1/2) Σ φ(n)   over the diverging ratios,
    b = lcm of the corresponding n, or 1 for an empty set.

For all-single groups the minimum number of moved labels to attain 062's continuous order at every budget is

    (s/2) log₂ d + O(1).

Constants may depend on the bounded ratios, c, the absent primes and the fixed rate constants, which are taken sufficiently large. For arbitrary groupings with free initial ordering, the changed-column count has the same leading term with O(log log d) error. With s=0 no moves are needed.

**Why these modes.** A reduced grid frequency a/n at small denominator costs an odd alias between g_n and n g_n in absolute value. The upper construction of 039 gives the second bound. For the first, reducing the witnessing lag k/N to denominator D gives n=D/gcd(j,D). Thus precisely s pairs in this list have alias cost growing faster than N^(1/4). Every other mode together has fourth-power sum O(N) by 039, including the bounded ratios. Use the allocation of 039 on these other modes. The individual inverse coefficient errors have subgaussian variance proxy O(1/M), since the sum of spectral variances is O(N²/M).

**Construction.** The unknown contribution to the inverse coefficients is a linear combination of s distinct real cosine columns on b residues. They are independent by Fourier orthogonality. Select s rows giving a nonsingular submatrix. Its inverse norm is bounded independently of N, since b is fixed. Apply the 065 chain to each of these residues at the tail, using positions arranged by the initial ordering. The zero-lag estimate and weighted tail bounds of 065 still hold, since only a bounded number of bounded spectral values are omitted. Invert the selected submatrix and continue as in 062, using direct sampling for the final regime. The omitted inverse contribution is b-periodic. Section 071 gives the corrected exact-count extension. When s=0 the full inverse autocorrelation estimates can be used directly. In fact, the logarithmic inverse in 038 is Lipschitz in maximum coefficient error locally when the total absolute error is small. To see this, multiply the coefficient error by the inverse spectrum with bounded absolute coefficient sum from 054, expand log(1+u) for ||u||₁<1/2, take half the constant and positive coefficients, and exponentiate. Each power has maximum coefficient at most ||u||∞ ||u||₁^(k−1). This gives the stated Lipschitz bound after multiplying by the original probability polynomial. Thus O(N²m² log(N/δ)) suffices even for arbitrary m if s=0.

**Necessity.** Assume s>0. Put J equal to the least alias cost of those s pairs. For any unit v on them set A=max(1,||B^(−1)Uv||∞) as in 065. Take symmetric displacements with amplitude a=c₀/A. Now choose the budget separately for that v,

    M = ceil(C N² A²).

By 039 their divergence is O(C N²/J⁸)=o(1) for each fixed C. Path probabilities at the perturbed laws are bounded below because all but O(log d) positive atoms retain a uniform background and the displacement constant is small. Their risk separation is of order at least 1/A² by 065. Optimality bounds risk by a fixed multiple of 1/(C A²)+1/d. Taking C sufficiently large forces A≳√d uniformly. This budget choice is needed when J⁸/N² diverges slowly. The minor argument in 065 and 066 finishes the lower bound. For s=0 the exact-count lower bound uses 038.

For example take K=N/3−1 and N=3q^r for fixed positive integer r and growing prime q. Only denominator three can occur eventually. The cost is half a binary logarithm of d up to bounded error for r=1,2,3 and zero for r≥4. This is the label counterpart of 039's budget transition.

## S-FOUR-070 · Ordinary clock price through exponentially many levels

The linear range of 067 and 069 can be expanded by exploiting the tail identity **on differences**. The error from other small masses scales with the unknown difference itself. It can therefore be absorbed, even when the number of levels makes an absolute error bound too large for rounding.

Keep 069's hypotheses with s>0. Use s tail chains of length L and the additional divisibility chains of 071, with

    1 ≤ L ≤ c₁ N,      1 ≤ m ≤ c₂ N 2^L,

for sufficiently small positive constants. As before choose the initial ordering and assume enough singles, automatic for the full fiber at small enough c₁ by 025. For this map the exact two-tick complexity is Θ(N²m² log(N/δ)). This section derives periodicity. Section 071 completes recovery. The initial handoff used the insufficient 067 contrast after periodicity. The replacement uses integrality of the input digits.

**Proof.** Use the ordinary measurements of 069. For two survivors let P,Q be the normalized encoded polynomials, Z their average and

    D=2dm(P−Q),     T=2dm(|P|²−|Q|²).

Thus D is in raw integer units and T is the raw autocorrelation difference divided by 2dm. Write V=max_j |T_j| over its Laurent coefficients. By the ordinary measurement tolerance, T_j on [−d,d] differs by at most ε from a combination f(j) of the omitted cosine columns. Constants below are uniform for small c₁, since the number of altered positions is O(bL+b), the real part changes by O_b(L/N), and each positive probability is O_b(1/N). Place the additional chains outside the tail. Their O_b(log N) positions add O_b(log N/N) to the real-part perturbation.

First ||D||∞≤C V in coefficient norm. Indeed Re(D/Z)=T/(2|Z|²), and the absolute coefficient sums of 1/Z and its conjugate are bounded as in 054. Recover D/Z by keeping its constant coefficient and doubling the positive ones, then multiply by Z. At a selected tail position j,

    T_j=Z₀ D_j+O_b((L/N)V).

This follows by expanding DZ*+D*Z. Only O(bL) products remain beyond the leading one, and all use a small coefficient of Z. Along a chain at positions j_i, the weighted sum Σ 2^(−i) D_(j_i) is 2^(−L) times the last input difference, of magnitude at most m. Each f(j_i) is the same on that chain. Since the weights sum to at least 1/2, at the s selected residues we have

    |f| ≤ C_b (ε + m 2^(−L) + (L/N)V).

Invert the selected cosine matrix as in 069 to get the same bound everywhere with another bounded constant. Taking c₁ small, absorb the V term, giving V≤C(ε+m 2^(−L)).

Now repeat the differencing argument in 054 in these units. Inside the Laurent interval, |T_(j+b)−T_j|≤2ε. Across either cutoff it is at most V. Convolution by |1/Z|² gives an interior difference O_b(ε+V/N) because each of the O(b) exceptional terms uses a noncentral coefficient. The crossing of index zero on returning to D costs O_b(V/N) by the same positive coefficient cap. Hence

    |D_(j+b)−D_j|,  |D_i−D_(b−i)|,  |D_b−2D₀|
        ≤ C_b (ε + m/(N 2^L))

for 1≤j≤d−b and 1≤i<b. Choose ε,c₂ sufficiently small. Integrality forces the exact periodic form in 067, including zero mean by normalization.

## S-FOUR-071 · One additional move per bit of divisibility

The periodic difference in 070 is determined to bounded relative error by its values on just the selected s residues. On each of these residues the tail recurrence gives

    |c_i| ≤ m/(2^L−1)

by 063. To force c_i=0 it suffices to require 2^t divides c_i, with t the smallest nonnegative integer satisfying 2^t>m/(2^L−1). For a design covering a whole range use the largest m in this formula. In the stated range t=O(log N).

**Cheap division.** When t>0 choose t further single squares at positions of the given residue outside the tail. Retain the original outer count at all but the first position, where it goes to zero. Send each middle label to the next position, cyclically including last to first. This takes t+1 moves. The resulting counts are

    y₁=2(m−x_t),     y_j=x_j+2(m−x_(j−1))   for j=2,…,t.

Solving backward starts with Δx_t=−c_i/2, then Δx_(t−1)=−3c_i/4 and ends at Δx₁=−(1−2^(−t))c_i. Hence 2^t divides c_i. This includes t=1. The inverse row sums in absolute value are at most one. The map is invertible, with positive encoded counts capped by 3m. For t=0 do nothing.

**Why the selected residues suffice.** Write R=max |c_i|. At a bth root z, on the N grid, use D,Z of 070. By the even extension,

    2 Re D(z) = (N/b) Σ c_i z^i,     |Im D(z)| ≤ bR.

The imaginary bound follows by summing complete periods, each real, then one partial period. If this root is outside the omitted pairs, |T(z)|≤Nε by the inverse coefficient tolerance for the ordinary part, also valid at frequency zero by normalization. Since T(z)=2 Re(D(z) conj Z(z)) and Re Z is uniformly positive, the Fourier coefficients of c off the omitted pairs are O_b(ε+R/N). Thus c lies within O_b(ε+R/N) in maximum norm of the span of the selected cosines. Its selected entries vanish by division. Applying the bounded inverse in 069 gives R≤C_b(ε+R/N). For large N and small ε, integrality gives R=0. The input then agrees by invertibility. The lower bound of 060 uses the untouched first half, where only O_b(log N) division positions need be excluded. Keep bL<d/3.

**Consequences.** The label count is at most s(L−1)+s(t+1) for t>0 and s(L−1) otherwise. With L=floor(log₂√d), the extra bounded inverse preserves 062 and 069. One fixed map attains optimal continuous order and ordinary exact price throughout m≤c N^(3/2) with at most (3s/2) log₂ N+O_b(1) moves. For m below 2^L−1 no extra moves are needed, so through that range the joint optimum on singles is (s/2) log₂ d+O(1). More generally, for an exact-only design through m take L=ceil(log₂(m+2)), t=0 when this fits the small linear length limit. Thus even up to exp(c₃ N) levels, s log₂(m+2)+O_b(1) moves suffice. The constants c,c₃ here are sufficiently small positive constants. This last design uses a longer amplifying inverse and carries no all-budget continuous claim.

## S-FOUR-072 · Where the two chains first admit a common ambiguity

For one selected residue, the amplification chain of length L permits exactly the constant encoded differences u satisfying (2^L−1)|u|≤m. The division chain of length t≥1 permits exactly those satisfying 2^t divides u and (1−2^(−t))|u|≤m. Both statements follow by the forced recurrences in 063 and 071. Sufficiency holds because any input difference between −m and m can be realized by choosing its positive and negative parts as the two table entries independently in each square. Thus the first m admitting a common nonzero u is

    m=(2^L−1)2^t,

and both signs of 2^t occur then. This is a sharp boundary for the two chains alone. Other residues and the full observed spectrum can still distinguish such pairs.

The installed menu has no enumerator of simultaneous constant differences on these affine chains. As a labeled independent check, chain_check.py groups all output vectors by their consecutive offsets from the first coordinate. It confirms 96 individual cases covering m=1,…,12 and lengths 1,…,4 for the two chain types, and the first joint thresholds 2,6,12,14,28 for (L,t)=(1,1),(2,1),(2,2),(3,1),(3,2). See chain_check.log for both sides of each threshold.

## S-FOUR-073 · Questions carried forward

* For mixed groups, what is the minimum number of individual label moves at the optimal continuous rate? Section 065 gives half the leading lower coefficient available for all singles. Section 066 identifies the edge charge that fails.
* For joint exact and continuous recovery beyond the square-root alphabet range on singles, is the additional t+1 cost of 071 necessary? Section 072 only answers the restricted two-chain question. The 067 contrast does not decide this.
* In the comparison problem, what is the first lie allowance giving the eventual formula of 026–030 for each alphabet? Section 030 supplies a uniform sufficient onset.
* For the three-tick experiment, how tight is the intermediate lag obstruction of 052 as the grid grows? The finite design calculation of 053 separates the question of optimizing a fixed grid from its asymptotic behavior.

## S-FOUR-074 · Corrected lower and upper thresholds for 013

On the middle path 2^(L−1), all splits after the root go left. A proposed necessity argument flipped the (k−1)st sibling repeat and counted the uppermost quarter as possible because of a disagreement at the second split and at the final one. In fact every intermediate cut disagrees there too. For L=5 the path to 16 compares against 16,24,20,18,17 using the predicate “at least”. A value of 24 disagrees at 24,20,18 and 17 before counting any repeats. The lower threshold L−1−k from that route is superseded. The same geometry gives a stronger upper bound, since the smaller spent block in 013 has only two leaves.

**Surviving lower bound.** For L≥3, k≥2, equality requires 2d≥L−1. Assume equality and use the middle path with the rigidity of 012. That argument applies with k required repeats on each incident boundary, since every interior leaf needs 2k repeats and the terminal extension is k. At the first root repeat anywhere, flip that answer. Focus on the branch on which this digit belongs to the lower half. It has spent one lie on its initial root. Every intermediate comparison on this coordinate agrees with the whole lower half, including any earlier sibling repeats. Its L useful comparisons and the flipped question thus cost at least L+1 without separating any values inside that half.

Leave the other digits on their original truthful prefixes. With k−1 additional lies, charge the lower half as a new 2^(L−1)-level counter. Charge each other digit its truthful cost L+2(k−1) inclusive of the prefix already asked on it. This last charge is valid because its prefix consists of balanced splits on the middle path and possibly repeats after isolation. The unspent cost is the remaining balanced depth plus two sets of k−1 repeats, subtracting repeats already made after isolation down to zero on each boundary. The local potential argument of 002 chooses the remaining truthful replies. The lower half is still entirely unresolved, so the final certification occurs after this prefix and 004 adds k−1. Thus

    d(L+2k)+k ≥ L+1 + L−1+2(k−1) + (d−1)(L+2(k−1)) + k−1,

as claimed. The sufficient conditions in 013 give equality whenever d≥(2/3)L+O_k(log L) at fixed k, using 011 for Q. The exact transition inside this interval remains open.

## S-FOUR-075 · Reproduction and correction record

The numbered arguments in this report are analytical except where a finite tree or other explicit computation is used. In particular §016 uses the printed tree, §022 the finite 6- and 8-question trees and §028 the bounded search. Exact finite tests in §§015,027,059,072 check specified operands. They do not supply the asymptotic estimates.

Run the following from the FOUR folder. The scripts read the retained task files, logs and proof text. They require the run's preserved native return directory for receipt checking.

    bash reconcile.sh trees
    bash reconcile.sh weighted
    bash reconcile.sh evidence

All **32 comparisons** matched, recorded in truthful_replay.log (4), weighted_replay.log (16) and evidence_replay.log (12). The first two reproduce the minimax searches. The last includes direct checks of winning trees, rotation counts, seam examples, chain boundaries and native readouts. The replay script compares text exactly. Replaying the same search checks reproducibility. The direct path checks instead test the resulting strategies against the targets.

The live engine was Duck 2.3.5, core 0.11.3, IRONCLAD-R32. The run-native directory relative to the repository is the archived Python environment/runs/duck/gen7_20261229T224543Z/native_returns/. Each complete return is KEY.json. Inputs, readouts and results are in §§015,027,059. All seven keys returned. Six completed with no control_outcome field. FOUR_CONTRAST_WRONG returned FAILED with control_outcome **FAILED_AS_DECLARED**, at the declared check defect. receipt_check.py verifies the outputs against the expected integer entries and zero imaginary parts, and receipt_check.log records all seven receipt hashes. The first local parser treated the short display as a whole JSON file, then expected exact equality of nested objects. The display appends text and omits some nested fields. The corrected check parses one object and compares all visible fields recursively with the full return, using .full instead for the two truncated displays.

For the peer handoffs in outbox.jsonl, use §043's common offset in place of the tentative offset one, §§045–046 and §059 for the corrected midpoint construction, §074 for the dyadic threshold, and §§067–071 for the corrected integer range. These substitutions preserve the surviving arguments and identify where the earlier versions fail.
