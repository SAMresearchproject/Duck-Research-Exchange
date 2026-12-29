# One extra step reveals five trits

On a ring of nine sites, a four-step random walk can carry **any five-trit message**. Read the last balanced trit of each numerator at the smallest shared denominator. Every site shows `+`. Add the same fifth step every time and the first five sites spell the message. All 243 programs agree on how much precision any continuation will need. Higher digits already differ before the fifth step. The nine-symbol readout even corrects one arbitrary site error without sacrificing a message (THREE-88).

**What if we can only watch where the walk ends?** After 216 more steps the last two trits at every site return to their original values. Those eighteen trits still identify the message exactly. Yet from independent random endpoints alone, a reader needs about **2.667 quadrillion trials** for 90% success on each message in the catalogue. The interval in THREE-113 is narrower than 0.044% of the count. Changing only the four jump triples used to encode each word brings that cost down to **1.094 quadrillion**, saving more than 58.9%. The new catalogue is within 0.055% of the optimum among four-step codes with this exact readout and shared scale behavior (THREE-120). Both sample requirements come from finite decision bounds, without simulating that many trials.

Keywords — sample complexity, minimax decoding, SAMcalc 3.0, exact_walk, walk_scale, trit programming, inverse problems, adaptive queries, probability histograms, balanced ternary, carry chains, entropy, convolution, logarithmic periodicity, error correction, blind angles, shared randomness, feedback.

**Interactive demonstration.** Open `walk.html` in the accompanying files. Choose any message, add one step, damage a site, or follow the cycle for 108 extra steps. It uses archived exact values, runs offline and needs no installation. THREE-107–109 record the checks and preview limitations. The example below also works independently of the page.

## Try it · THREE-71 and THREE-72

Start at zero. For each triple choose one of its three entries independently with equal chances, then move that many places forward around the ring. Run this offline with the supplied SAMcalc 3.0 engine under its ordinary module name.

```python
from samcalc_v3_0 import exact_walk
H = [(6,6,0), (0,0,7), (0,1,2), (0,1,5)]
for rows in (H, H + [(0,0,1)]):
    v = exact_walk(9, rows)
    print(v[0].scale, [x.lo for x in v], ''.join('0+-'[x.lo % 3] for x in v))
```

```
4 [10, 7, 10, 7, 7, 7, 10, 13, 10] +++++++++
4 [10, 8, 9, 8, 7, 7, 9, 12, 11] +-0-++00-
```

Both denominators are 81. In this example twice the old numerator plus its left neighbour is always divisible by three. Divide by three to keep the denominator. At site one, (2×7+10)/3 gives 8, whose last balanced trit is −. This exact division brings previously unseen differences into range.

Try `python3 -B reveal.py '+-0-+'` with any word of length five over 0,+,− (ASCII minus). Use `python3 -B reveal.py all` for every message. THREE-151, immediately after THREE-72, includes the complete standalone search, clock check and repair test. The four steps are minimal for this shared readout. See THREE-71–73 for minimality and the larger-ring construction, and THREE-61–66 for programming multiple digits. For a second route into the work, THREE-06 and THREE-08 count how many precision queries suffice to predict every future scale. For very long programs THREE-66 writes 100 trits per site with just eleven distinct rows.

Try a damaged reading with `python3 -B repair.py '+-0+++00-'`. The result is `('+-0-+', 3)`. The wrong digit at site three, counting from zero, is repaired from the other sites.

## Which trit should the observer keep?

Suppose a sensor can send just one trit of the endpoint label. Label the sites by the balanced two-trit numbers −4 through 4, wrapping around the ring. The **low trit is completely silent**. Every word makes it uniformly random, even if the reader can repeat the experiment forever. The **high trit alone** is the most economical fixed alphabet under the report-capacity measure of THREE-127–128. Keeping the high trit means observing one of three adjacent blocks on the ring.

The same design question for a yes/no sensor has a surprise. At 216 extra pulses, changing **which** sites trigger “yes” between groups of trials can save a factor of more than 1,199. The table compares one-bit reports, independent restarts with a single fixed word and at least 90% success on **every** word. The writer can choose the four preparatory triples within the rules of THREE-118. A quadrillion means 10¹⁵.

| Permission given to the reader | Necessary trials in quadrillions, more than | Sufficient trials in quadrillions, at most | Evidence |
|---|---:|---:|---|
| One deterministic question throughout | 3168.73 | 3169.61 | THREE-129 |
| Draw one design jointly with the writer, then keep it | 195 | 340 | THREE-149 |
| Plan a sequence of binary questions in advance | 2.63663 | 2.64147 | THREE-122 |
| Allow feedback | 1.32533 | 2.25 | THREE-133–135 |

The feedback upper bound needs only one change of plan. The lower bound allows arbitrary feedback. At a much later return of exactly the same two-trit display, using two different questions beats every single deterministic question by **over 10⁵⁰** (THREE-144). The calculator can certify this using just 360 working trits. The underlying effect is geometric. The probabilities draw closer to uniformity as a pattern rotates. Exact final digits recur on a schedule, while the view from one fixed direction can become arbitrarily poor.

The requested reliability also matters. With a single shared draw, a threshold of **43/54 or 76/81** appears according to the angle. As the angle approaches one of these difficult views, the extra sampling cost stays bounded for reliability below that threshold, grows logarithmically at equality, and grows quadratically in inverse angular distance above it, under the approach condition in THREE-152.

## Routes through the study

| Question | Results | First offline example |
|---|---|---|
| What does the denominator reveal about every continuation? | THREE-01–09, 33–38, 97–105 | `python3 -B demo.py` |
| How different can walks with identical storage be? | THREE-10–32 | `python3 -B hidden.py` |
| Can we program and repair the final digits? | THREE-39–73, 88–91, 151 | `python3 -B reveal.py all` |
| Can we tell time or remember a message indefinitely? | THREE-74–87, 106–109 | `python3 -B periods.py` |
| How many displays can ever occur? | THREE-92–96 | `python3 -B totals.py` with retained census |
| How expensive is reading from samples? | THREE-110–135, 149–150 | `python3 -B sensors.py` |
| When does the repeating display become hard to observe? | THREE-136–148, 152–154 | `python3 -B recurrence.py` |

The results concern this run's constructions and tests. No historical priority is claimed. The supplied SAMcalc 3.0 engine is unchanged. The proofs below give the mathematical route, with offline scripts for the finite computations. The companion GUIDE.md separates Puck inputs from Python programs, CAPABILITIES.md names the built-in and composed operations, and UPGRADE_INDEX.md collects proposals. RESULTS_INDEX.md links the proofs, inputs, comparisons, controls and live receipts in priority order.

## How much does the storage cost tell us?

Two walks take three steps around nine sites. Both need three fractional trits to store the final probabilities. They will still agree on storage after **any identical sequence of extra steps**. Yet the busiest site receives 12 of the 27 paths in one walk and only five in the other.


## Try the whole idea on nine sites · THREE-28

Start at site zero. At each step choose one entry of a triple uniformly, independently of earlier choices. An entry occurring twice has two chances. Move forward that many sites and wrap around.

| Walk | Jump triples | Counts at sites 0 through 8 |
|---|---|---|
| A | (0,3,7), (0,0,1), (0,0,1) | 5, 4, 1, 4, 4, 1, 0, 4, 4 |
| B | (0,0,1) three times | 8, 12, 6, 1, 0, 0, 0, 0, 0 |

Every triple here first splits into two classes modulo three. That is all the storage engine needs from each row. To see where the five comes from, multiply (1+z³+z⁷)(2+z)². The constant coefficient is four. A single path reaches nine, so its z⁹ term wraps back to zero, raising four to five. Put z=27, subtract the packed site counts and divide by the value of that one wrap. At a Puck prompt try

```text
((2+27)^2*(1+27^3+27^7)-(5+4*27+27^2+4*27^3+4*27^4+27^5+4*27^7+4*27^8))/(27^9-1)
```

Expect exactly one. The Python engine evaluated the equivalent expression with double-star powers and returned both endpoints equal to one. Run `python3 -B demo.py` offline to reproduce the two tables, identical summaries [3,15], the histogram, the winning site and the packed calculation. See demo.log. The Puck prompt itself was not executed.

## Write a message into the probabilities · THREE-60

The same arithmetic runs backwards. Specify the last balanced trit at each site, and a new composition of SAMcalc operations selects jumps that write that pattern into the probabilities. The examples below differ in just one triple.

Use the same first seven rows for both walks, two copies each of (0,7,0), (0,4,0), (0,0,1), then (0,0,3). End with (1,1,0) for the first walk or (0,0,1) for the second. Both require seven fractional trits and remain indistinguishable by storage under every continuation. Yet one writes `+-0-+0000` and the other writes `-+0+-0000`. Here the symbols run from site zero to site eight. For a probability v/3^7, read the residue of v modulo three as 0,+,− for 0,1,2.

A complete Python example using only the supplied SAMcalc 3.0 module follows.

```python
import samcalc_v3_0 as sc
prefix = [(0,7,0)]*2 + [(0,4,0)]*2 + [(0,0,1)]*2 + [(0,0,3)]
for last in [(1,1,0), (0,0,1)]:
    table = sc.exact_walk(9, prefix + [last])
    print(table[0].scale, ''.join('0+-'[v.lo % 3] for v in table))
```

For a new pattern run `python3 -B lab.py '+-0-+0000' '+-0-+00?-'` in the companion folder. The second word has one missing reading and one error. The nearest positive-sign explanation costs one correction and the nearest negative costs two. The three tested runs are in lab_examples.sh and lab.log. Running the same damaged word against the opposite programmed sign still yields the positive reading. The decoder uses the observation and the order, with no access to the chosen sign.

There is a precise range for this ability. Form a polynomial whose coefficients are the desired digits. Substitute 1+y for its variable and reduce coefficients modulo three. For m a power of three, every nonzero word whose first surviving degree r is at least m/3 can be written. All words of the same r in this range can share one storage summary. THREE-39–49 derive and implement the construction, THREE-50–53 give exact small-ring limits, and THREE-54–59 cover damaged readings and a smaller jump alphabet. The construction works with the unchanged engine and the companion code. A Puck command for programming these words is a proposed interface.

## Where the question led

* **Learning from storage alone.** On 81 sites, learning the answer to every future storage question takes exactly 12 readings if each question can use earlier answers, or 59 if chosen in advance. On 3^32 sites these costs become 113 and 1,235,346,792,567,955. These are worst-case counts of calculator calls for arbitrary finite histories. A call still reads the underlying list. See THREE-06 and THREE-08.
* **Information left hidden.** At depth a the difference in Shannon entropy can reach a−½ log₃(4πe a/9)+o(1) trits even with identical answers to every query (THREE-12). A direct list of jumps nearly fills the ring. Its small residual entropy deficit oscillates on a logarithmic scale because carries recur at successive ternary positions (THREE-16–20).
* **Reading more while computing less.** Walk A generalizes to rings where a site table is far too large to form. The polynomial ends give the exact histogram and the global peak. On 3^1025 sites with 1024 smoothing steps the peak is 2.0934827932 times uniform to ten decimal places by lower truncation. A separate local calculation can read a single site even at depth 10^100+1 (THREE-24–27).

The work began with the distinction in the SAMcalc 3.0 guide between final storage and the effort of computing the walk. A failed prediction about a tied reading made the exact location of a one-trit change important. That change became the basis of the decoder. The resulting equivalence classes then supplied pairs of walks with radically different distributions.

On nine sites compare a hidden (0,0,1) with (0,1,2). Both cost one fractional trit. Append two (0,0,3) steps. The first now costs three and the second also costs three. Append (0,0,1) as well. The first costs four and the second three. An even shorter test appends (0,3,6) and (0,0,1), giving three versus two. The complete split already present in the second walk makes later steps invisible there.

## THREE-01 — Exact information in every continuation

The instrument is the function in samcalc_v3_0.py lines 3601–3621. Given an unknown finite list H of equally weighted integer triples on 3^a sites starting at zero, a query returns walk_scale(3^a,H+P) for any chosen list P. Each query starts fresh. This analysis derives the behavior of that function directly.

Classify each triple by the first j from 0 through a−1 where it has r distinct residues modulo 3^(j+1), r>1. Ignore triples that never split. Call a level covered if it has any r=3 first split. For each uncovered j write q=3^j, L=2q, A for number of first splits through j, D for their sum of (r−1)3^h at respective levels h. Store S=LA−D and one bit b=[D<q].

For a continuation, union the coverage masks. If full, return a. Otherwise take the highest uncovered j and add a−1−j to the following answer. With n probe splits through j and weight t defined like D, the answer at this level is

    A+n−max(0,floor((D+t−q)/L))
    = n+ceil((S+q−t)/L)−[D+t<q].

This follows by the engine's top-level stripping loop and the fact that the floor is at least −1. If b is set, D is the least nonnegative residue of −S modulo L. Hence the summary suffices even for the exceptional small-D case.

Conversely cover all levels above j with one complete triple each. Probe weight t by writing its low j ternary digits, using (0,0,3^h) for digit one and (0,3^h,2·3^h) for two, plus floor(t/q) copies of (0,0,q). At weights L and 2L the raw answers differ by one if j is uncovered and zero if covered, since those top probes vanish below j. If uncovered, subtract the known upper cost and n. For t=q+u with 0≤u≤L the remainder is ceil((S−u)/L). At u=0 obtain C=ceil(S/L). The first drop occurs at u=S−(C−1)L in [1,L], found by binary search. Finally t=0 supplies b by subtraction. Thus equality of summaries is necessary and sufficient for identical replies to every possible continuation. This includes adaptive interrogation by induction over transcripts.

Queries use O(a²) scalar calls and O(a) appended triples per call. The oracle still reads the hidden list each time. This saves access to individual steps and site tables for the observer. A holder with direct access can tally split counts in one pass instead.

## THREE-02 — Offline replay and correction

Run `python3 -B observe.py` with standard-library Python 3 and the unchanged engine. The mapping is ../../reading/02_samcalc_v3_0.py to samcalc_v3_0.py, both SHA-256 28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a. The menu has no direct inverse of this scalar interface. Python constructs queries and checks the summaries independently. SAMcalc supplies every oracle answer.

The two example traces in observe.log are [1,3,4,2,3] and [1,3,3,2,2], in order for no additions, the two duplicate triples, those plus the unit probe, the complete top triple alone and that triple with the unit probe. The first draft predicted a tie on the third test. The second walk has D+t=9 there, exactly the first saved trit at q=3. The printed traces correct that prediction.

For 3, 9, 27 and 81 sites, all multisets of up to five hidden canonical split types (one representative for each level and arity, repetitions allowed) gave the direct summary. All continuations through two such steps matched the prediction on 126, 1890, 12936 and 57915 pairs respectively. On 3 and 9 sites exact_walk also checked the forecast against integer counts.

## THREE-03 — Linear adaptive complexity is optimal in order

Read levels from the bottom up. If i<j was the previous uncovered level, then S_j≡S_i mod 3^i. Earlier rows change contribution by 2(3^j−3^i), and every new row contributes a multiple of 3^i. Let p=3^i, or 1 before any such level. At t=q and 3q the adjusted answers (subtract upper cost and probe count) differ by two for a covered level and one otherwise. In the latter case the first answer C leaves exactly L/p candidates for S in ((C−1)L,CL]. Binary search just that progression using the drop test. One more call recovers b if needed. For gap g=j−i (take i=0 initially), ceil(log₂(2·3^g))≤1+2g. The gaps telescope to at most a−1 for a≥1. Thus at most 6a calls suffice, each with at most a+2 appended triples. The saved calls require keeping the preceding residue and selecting the next probe in response to the last reading.

For a lower bound restrict hidden lists to x_h copies of (0,0,3^h) for each h. All levels are uncovered. The map x→S is lower triangular with diagonal 3^j, hence invertible over the rationals. For every j clear denominators in the inverse image of unit vector j to obtain an integer perturbation changing only S_j. Choose one common baseline x large enough that all perturbed counts stay positive and D≥q at every level in every list. Thus all b vanish. Every query, even an adaptive one, examines at most one level selected solely by probe coverage. On the baseline path a missed level leaves its perturbation indistinguishable. At least a calls are necessary for unrestricted finite lists. Equal list lengths can be arranged by padding with deterministic (0,0,0) steps.

Offline replay `python3 -B linear.py` uses seed 115 and 100 lists at each depth shown in linear.log. The largest observed call counts were 4, 10, 22, 45, 86, 174 at depths 1,2,4,8,16,32. The last ring has 1,853,020,188,851,841 sites. Only scale queries and a direct tally were evaluated there. No probability array is required.

## THREE-04 — Preselecting the probes costs exponentially more

Let a≥2, q=3^(a−1), L=2q. Cover all lower levels with one complete triple each, leaving the top uncovered. Add L−1 rows of level zero, choosing k of them complete and the rest double for k=0,…,L−1. The hidden row count stays fixed. D increases by one per increment of k, starts above q, and S decreases by one. Every probe covering the top yields a constant. Every other probe returns a translated ceiling with denominator L, so it can distinguish at most one of the L−1 adjacent pairs. A fixed list must therefore contain at least L−1 probes. Conversely preselect all t=q,…,3q and t=0 for each level in THREE-03. This costs 3^a−1+2a probes, establishing order 3^a. Adaptive access changes the order from the number of sites to the number of ternary digits in that number.

## THREE-05 — The extra bit disappears

The small-D exception in THREE-01 is real, yet the earlier readings already encode it. Delete every b from the stored summary. Process uncovered levels in increasing order. At the first such level j, all lower levels are covered. The mandatory one complete split per lower level has A=j, D=q−1. Every extra split raises S strictly and takes D to at least q. Hence b=1 exactly at S=2qj−(q−1).

For consecutive uncovered levels i<j put p=3^i. From the recovered b_i and S_i compute

    M = ceil((S_i + (1−b_i)p)/(2p)),    d = 2pM−S_i.

Then A_i=M+z and D_i=d+2pz with integer z≥0. If b_i=1 then z=0 and d<p. Otherwise p≤d<3p. The mandatory intervening complete splits contribute j−i−1 rows and weight q−3p. Thus

    S_j ≥ 2q(M+j−i−1) − (d+q−3p).

Equality requires z=0 and no extra splits above i through j, since each z adds 2(q−p) and every extra row contributes positively. Equality gives D_j<q. Strict inequality gives D_j≥q since positive z implies d≥p, and any extra split has weight at least 3p. This recovers b_j exactly by induction, even if the lower-bound configuration itself is unattainable. The minimal information is therefore the coverage mask and one integer per uncovered level. In linear.py the final optional query at each level can be dropped.

The clue was a search for two equal reduced summaries with different bits. Run `python3 -B bit.py`. No such pair appeared for multisets through nine canonical rows on depths 1–5, with respectively 11,104,870,5476,26984 distinct reduced summaries (bit.log).

## THREE-06 — Exact number of fixed questions

For a≥2 the optimum is **2·3^(a−1)+2a−3**. For a=1 it is two, and for a=0 zero. These counts concern fresh, noiseless scale queries with no length restriction on the hidden list. This sharpens THREE-04.

### Lower bound

Partition a fixed design by the highest level j that the probe itself leaves uncovered. A probe covering everything reads a constant.

* In the top group use the family of THREE-04 with L rather than L−1 additional rows, giving L adjacent pairs. Only this group can distinguish them because the lower levels are all covered by the hidden list. Thus L=2·3^(a−1) probes are necessary.
* For each 1≤j<a−1 fix lower levels covered and all levels from j upwards uncovered. Use plenty of level-zero doubles, at least one complete split at every lower level, and at least two doubles at j+1. Make the following change twice, with q=3^j. Move one double from j+1 to j and convert 2q level-zero doubles to complete splits. Above j both cumulative count and weight stay fixed, since the weight change is −3q+q+2q=0. At j the count increases by one and weight by 3q, so S decreases by q. Start with at least 4q level-zero doubles to avoid the small-D exception. Only the j group sees a change. One translated ceiling of denominator 2q cannot separate all three values spanning 2q, so this group needs at least two probes.
* The triangular perturbation in THREE-03 at level zero requires at least one probe in group zero. For a=1 alone, consecutive sufficiently large double counts always have some adjacent tie under any single probe, since the denominator is two.

### Construction

Write Q=3^(a−1). Use only doubles to make the top group. For t=Q,…,3Q−1 take floor(t/Q) top doubles and represent t mod Q by its ternary digits using that many doubles per lower level. Replace the t=2Q probe by four top doubles. For the top uncovered, after subtracting probe count this replacement lowers the intended adjusted answer by exactly one. Add one back. Hence we have all 2Q samples of the staircase. With C its first value, the number of samples equal to C is S−(C−1)2Q, recovering S.

The raw Q and 4Q answers coincide exactly when the top is covered. Otherwise the three added doubles change the ceiling by at most two. If covered, descend until the first j where Q and Q+2·3^j give different raw replies. With higher levels covered, two extra doubles there change the answer by at least one if that level is uncovered, and vanish if covered. If no such j exists, every level is covered. At this highest uncovered j the probes Q+t for q≤t<3q project to exactly the required staircase, since the Q double vanishes. Subtract upper cost and projected probe count before reading it.

For each lower group i≥1 cap all higher levels with complete triples and ask with one and four doubles at i. Equal raw replies indicate coverage. Otherwise after subtracting upper cost and double count we have C=ceil(S_i/(2p)) and ceil((S_i−3p)/(2p)), p=3^i. A difference of two selects the lower half of the 2p candidates, one the upper half. A known higher uncovered S_j fixes S_i modulo p, selecting one integer. At i=0 ask only with four doubles. After upper cost the covered answer is one, the uncovered answer v is at least three. The candidates 2(v−4)+2 and 2(v−4)+3 are separated by S_0≡−S_j mod 3 because D_0=A_0=S_0. This finishes the fixed design.

### THREE-07 — Implementation and sign correction

Run `python3 -B fixed.py` offline. The first implementation used +S_j at the bottom and stopped at depth two (fixed-first.py and fixed-first.log). Unlike the higher congruence modulo p, this is modulo three, where the count coefficient 2 at level zero survives. The corrected negative sign passed comparisons against direct classification on every representative list through length five at depths one through four, plus 80 seeded lists each at depths five and six. The respective design sizes in fixed.log are 2,7,21,59,169,495.

## THREE-08 — Exact adaptive optimum

For a≥2, with Q=3^(a−1), the exact worst-case number of fresh deterministic adaptive calls is

    2a−1 + ceil(log₂ Q).

Depths zero and one cost zero and two. At depth one a single first query is also a fixed design. This sharpens THREE-03.

### Upper bound

Descend from the top, capping all higher levels, using one and four doubles as in THREE-06. The first uncovered level j leaves an interval of q=3^j consecutive candidates. Locate its S by at most ceil(log₂ q) further queries using the staircase drop in THREE-01. For each lower level the known higher residue finishes the same two-query test, and the bottom needs just one call as in THREE-06. If no higher level was uncovered, use both calls at the bottom. This costs at most 2a in that case. All probe lengths are at most a+3.

### Lower bound by counting possible transcripts

Use histories covering only level zero. There are x₀ doubles and y₀ complete triples at zero and x_i doubles at each i≥1. Write p_i=3^i, and take all counts so large that the small-D exception never applies above zero. A query whose own highest uncovered level is i≥1 reads only S_i through a translated ceiling of denominator 2p_i. Queries leaving only zero uncovered give the constant a, as do fully covered probes.

**Realization lemma.** Around a sufficiently large common baseline, every bounded integer perturbation of S₁,…,S_(a−1) obeying S_(i+1)≡S_i mod p_i is realizable, with y₀ positive and even. Indeed

    (S_(i+1)−S_i)/p_i = A_i + 3A_(i+1).

Choose the last cumulative count at its baseline or one higher. Solve backwards for A_i and then x_(i+1)=A_(i+1)−A_i. Set D₁=6A₁−S₁, leave x₁ at baseline, and put y₀=D₁−A₁−2x₁, x₀=A₁−x₁−y₀. The two choices of final count toggle A₁ parity and therefore y₀ parity. All count changes are bounded in terms of the finite perturbation range and depth alone, since the same linear equations hold at baseline. Start with every count a common sufficiently large even integer. This also works for a=2 with no backward steps.

For any positive integer B allow each S_i a consecutive window of 2p_i B values starting at baseline. Choose one common residue modulo Q and impose its reduction modulo p_i at every i. Each window offers 2B choices independently. By the lemma this gives Q(2B)^(a−1) distinct summaries.

Every successful path must touch each group i≥1. Otherwise the triangular perturbation on doubles alone from THREE-03 changes that coordinate only. Baselines can include slack for all these finitely many perturbations. A group-zero query is also mandatory. Replace y₀ complete triples by y₀/2 doubles at zero and y₀/2 doubles at one. This preserves A₁,D₁ and all higher statistics, yet uncovers zero. Only a group-zero probe can tell. The alternative need not belong to the counting family because the decoder must work for all histories.

In the decision tree restricted to this family, the first query to group i≥1 has at most B+1 answers. Later queries there have at most two each, since the first ceiling confines S_i to at most 2p_i consecutive integers. Group zero gives only one answer on the family. A worst-case depth N thus permits at most

    (B+1)^(a−1) · 2^(N−a)

leaves. For clarity, assign equal conditional mass to each child at every branch. Every leaf receives at least the reciprocal of this bound, regardless of query order. Distinct summaries need distinct leaves. Divide by B^(a−1) and let B grow to obtain 2^(N−a)≥Q·2^(a−1), exactly the claimed lower bound.

### THREE-09 — Reproduction

Run `python3 -B optimal.py` offline. At depths 0–5 every multiset of at most five canonical split rows passed against direct classification. At depths 8,16,32 another 80 seeded lists each passed. Peak observed calls equal the formula at each tested depth (optimal.log). For depth 32 the comparison is 113 adaptive calls versus 1,235,346,792,567,955 fixed calls by formula. Only the adaptive design was executed at that depth.

## THREE-10 — Identical storage answers, different information

On nine sites let the first step be (0,0,1). Repeat that step or instead take (0,0,2). Both histories have two level-zero doubles. Every future storage answer agrees by THREE-01. Yet SAMcalc exact_walk gives endpoint counts (4,4,1) against (4,2,2,1), padded with zeros and divided by nine. Splitting a mass 4/9 into two equal portions gains exactly 4/9 bit of Shannon entropy.

Offline `python3 -B entropy.py` prints the distributions and writes the native request files. The additional instrument was Duck 2.3.5 core 0.11.3, GEN5_ENTROPY at 128 bits under the GEN5.md classical information contract. The live commands were `./native submit STACK.json`, `./native submit SPREAD.json`, `./native returns`, and `./native show THREE_STACK --full` and similarly for THREE_SPREAD. Both COMPLETED with CERTIFIED_ENTROPY. Their disjoint intervals in natural units lie inside (0.96,0.97) and (1.27,1.28) respectively. The wrapper truncated the displays at 12000 characters, so the complete JSON returns THREE_STACK.json and THREE_SPREAD.json were copied from the native return store. Neither ordinary task returned control_outcome. The original keys are spent.

## THREE-11 — How much information can be invisible?

Measure entropy H in trits. Among all pairs on 3^a sites with identical replies to **every** continuation, the supremum of the absolute entropy gap is

    a − (1/2) log₃ a + O(1)      as a grows.

Here are matching bounds. Put n=a−1. Repeat (0,1,2) n times in the first walk. In the second, start R=0, choose the least w>R coprime to three, append (0,w,2w), and update R to R+2w. Repeat n times. Both lists consist solely of n level-zero complete triples. Each new digit in the second separates three disjoint copies of the old support. Since R_new≤3R+4, R≤2(3^n−1)<3^a and no wrap occurs. All 3^n paths have different endpoints and H=n. In the first walk only 2n+1 endpoints occur and the ordinary sum has variance 2n/3. Adding independent continuous uniform noise on [0,1) gives differential entropy equal to the original discrete entropy and variance 2n/3+1/12. The Gaussian entropy bound (integrate the log of the matching Gaussian and use nonnegative relative entropy) gives H≤½ log₃(2πe(2n/3+1/12)). This establishes the lower bound on the gap.

For the converse take b=floor(a/2). If the higher entropy is below a−½ log₃ a we are done. Otherwise its projection modulo 3^b has entropy at least b−½ log₃ a, since a fiber has at most 3^(a−b) points. Append one complete triple at every level b through a−1. These steps spread each projected mass uniformly over its fiber. The final scale is a−b plus the projected scale, by the stripping loop. The projected scale is at least projected entropy because each occupied site consumes at least one unit of the common denominator. Both walks therefore have projected scale at least b−½ log₃ a. In particular even the lower-entropy walk has at least N=ceil(b−½ log₃ a) steps nonconstant modulo 3^b, since only such steps introduce denominators there. Use any N of them for sufficiently large a.

On the full ring choose a pair of jumps in each selected triple differing modulo 3^b. Their difference has additive order d≥3^(a−b+1). At uniform Fourier frequency the pair's relative phase is uniform over d roots of unity. If its angle is θ, the magnitude of the step's normalized Fourier factor f satisfies

    |f|² ≤ 1 − (4/9)sin²(θ/2).

Indeed the squared magnitude subtracts that term for each of the three pairs. Consequently the frequency average of |f|^N is O(1/d+1/√N), by sin(πx)≥2x on [0,½] and bounding the resulting decreasing Gaussian sum by its initial term plus its integral. Fourier inversion, dropping other factors of magnitude at most one, and Hölder with N equal exponents give maximum endpoint mass O(1/√a). Hence even the smaller entropy is at least ½ log₃ a−O(1). The upper bound follows. This argument uses only the arithmetic of finite cyclic distributions.

Offline `python3 -B hidden.py` checks both distributions for n=1,…,8 via exact_walk. At n=8 the common scale is eight, while support sizes are 17 and 6561 (hidden.log). The additive constant in the extremal entropy gap remains open.

## THREE-12 — The exact asymptotic constant

The open constant at the end of THREE-11 can be determined. With independent choices in each triple, write Δ_a for the supremum there. Then

    Δ_a = a − ½ log₃(4πe a/9) + o(1).

The pair can even have the same number of steps and identical split types step by step. Thus the missing information can approach the whole ring capacity with a precisely quantified logarithmic loss. The argument below uses natural logarithms and entropy in nats until the last conversion.

### A pair attaining the gap

Take n=a+ceil(√a) and m=3^a. One walk repeats (0,0,1) and has entropy at most ½ log(2πe(2n/9+1/12)) by the uniform-noise argument in THREE-11 (reducing modulo m can only decrease entropy). For each row of the other choose (0,3U,1+3V) with U,V independent uniform modulo m/3, independently between rows. These random choices design the list and are fixed before walking. Every possible list has exactly the same continuation summary as the first.

For a character of order above three, the two random phases have zero mean independently, so the expected squared magnitude of the row Fourier factor is 1/3. For a character of order three the squared magnitude is |2+exp(±2πi/3)|²/9=1/3 as well. Multiplying and applying finite Fourier orthogonality, the expected value of m∑P(x)²−1 is (m−1)3^(−n). Some deterministic list does at least this well. Jensen gives H(P)≥−log∑P²=log m−o(1) for that list.

### Why no pair can do better

Consider pairs whose gap is at least (a−log₃ a) trits, since smaller gaps already satisfy the upper bound for large a. Project to b=a−ceil(3 log₃ a) levels. As in THREE-11 the lower-entropy member has at least N=floor(b−log₃ a)=a−O(log a) rows nonconstant in that projection. All differences nonzero there have order at least a³ on the original ring. Entropy cannot decrease under further independent additions, by concavity under mixtures of shifts.

Each selected triple is a mixture of biased two-point steps with probabilities 2/3 and 1/3 and difference of order at least a³. If two entries agree in the projection, randomly choose one of them with equal probability as the heavy endpoint and keep the singleton as light. For three different residues, choose a uniformly random cyclically ordered adjacent pair as heavy and light. In either case averaging restores the uniform triple including multiplicities. By concavity it suffices to lower-bound entropy for every fixed sequence of N such two-point steps.

### THREE-13 — Entropy growth for large-order two-point steps

Let p=1/3, v=p(1−p). If N independent biased steps on a finite cyclic group have differences of order at least N³, their sum has entropy at least

    ½ log(2πe v N) − o(1),

uniformly in the group and the differences. Translation of either endpoint is immaterial. We give the details because the coefficient in the small one-step gain sets the final constant.

Let P be the distribution before a step of difference d, H its entropy, and G the entropy increase. Fix ε>0 and work after at least εN preceding steps. We may suppose the final entropy is at most ½ log N+C for a fixed C larger than ½ log(2πe v), since otherwise the assertion holds. The Fourier estimate in THREE-11 gives max P≤C_ε/√N, using |1−p+p exp(iθ)|²=1−4v sin²(θ/2) instead. Thus e^(2H)≥N/C_ε².

We claim uniformly in this part of the sequence that

    e^(2(H+G)) − e^(2H) ≥ 2πe v − o(1).

If G>K/N for a sufficiently large constant K depending on ε, the preceding lower bound and exp(2G)≥1+2G suffice. Otherwise put f(u)=u log u, f(0)=0. Then G is the sum over directed d-edges (x,x+d) of

    J(u,w)=(1−p)f(u)+p f(w)−f((1−p)u+p w),

where u,w are the adjacent probabilities in the appropriate order. By homogeneity and strict convexity, J/(√u−√w)² is bounded below by a positive constant. Indeed normalize u+w=1 and extend at equality by Taylor expansion with value 2v. Hence every adjacent square-root difference is O(N^(−1/2)) and their squared sum is O(1/N).

Truncate by setting g(x)=(√P(x)−N^(−3/8))_+. On an edge with nonzero g at either endpoint, the relative difference between the two square roots is O(N^(−1/8)). Taylor expansion and the Lipschitz truncation give

    G ≥ (2v−o(1)) ∑(g(x+d)−g(x))².

Each d-cycle contains a zero of g, since it has at least N³ entries. Cut there, interpolate g linearly at unit spacing, and place the finite resulting intervals disjointly on the real line, with zero elsewhere. Call the function F. Then ∫|F′|² is exactly the last sum.

Here are the mass and entropy estimates for this interpolation. The mass of sites with P≤N^(−5/8) is O_ε(1/log N), by averaging log(1/(√N P)) under P. Its mean is bounded above by C and its minimum is at least −log C_ε. On the remaining sites g²/P≥(1−N^(−1/16))². Thus ∑g²=1−o(1). Let L interpolate P linearly on those same cycles, including the duplicated cut endpoint. Its integral is one, F²≤L, and M=∫F²=∑g²−∫|F′|²/6=1−o(1).

The differential entropy h(L) is at most H+o(1). At each fractional offset t the sampled density is a mixture of P and its shift with weights 1−t,t. Its entropy gain is at most log(2) times their total variation distance. To see this, reveal first whether a sample came from their common component of mass one minus total variation, chosen independently of the mixture label. Only the remaining component can give information about the label. Total variation is O(N^(−1/2)) by Cauchy–Schwarz on the square-root differences and sums. Integrate over t. Now L is a mixture with weight M of ρ=F²/M and residual density bounded above by C_ε/((1−M)√N). Entropy concavity gives

    M h(ρ) ≤ H+o(1) − (1−M)(½ log N + log(1−M) − log C_ε).

Since H≤½ log N+C this implies h(ρ)≤H+o(1), with the zero residual interpreted by continuity.

Finally the continuous inequality 4∫|F′|²/M ≥ 2πe exp(−2h(ρ)) follows directly by transporting ρ monotonically to a standard Gaussian. In detail let T=Φ⁻¹ composed with the cumulative distribution of ρ, where Φ is the normal distribution function. Then Eρ log T′=½ log(2πe)−h(ρ) by change of variables. Jensen and integration by parts give

    exp(Eρ log T′) ≤ Eρ T′ = −∫Tρ′ ≤ (4∫|F′|²/M)^(1/2),

since Eρ T²=1. One may first clip T at ±R for integration by parts and then pass to the limit by monotone convergence on the derivative and Cauchy–Schwarz on the other side. Zeros of the piecewise linear F carry no mass.

Combining these bounds gives G≥(πe v−o(1))exp(−2H), establishing the claimed entropy-power increment. Sum over the last N−ceil(εN) steps, take the lower limit after dividing by N and then let ε tend to zero. This gives the two-point bound. Since N/a→1 and v=2/9, the upper bound on the gap matches the constructed pair after division by log 3.

### THREE-14 — Finite witnesses

Run `python3 -B near.py`. This illustration uses n=a+3, seed 115, depths 2–8. SAMcalc exact_walk and balanced_dot_product at twice the returned scale compute the collision excess m∑P²−1 exactly. Columns in near.log are depth, steps, trial, excess numerator, denominator and chosen rows. The first list met the mean bound at depths 2–7. At depth eight the first three draws exceeded it and the fourth met it. The seed and loop retain their generation order. This finite illustration uses a constant three extra steps, whereas the asymptotic argument takes a diverging sublinear excess.

## THREE-15 — A deterministic designer from a circulant product

Instead of drawing candidate triples as in THREE-12, compute the circular autocorrelation C(z)=∑P(x)P(x+z) once. Choose u minimizing C(u) on multiples of three. Then choose v minimizing C(v)+C(v−u) on residues 1 modulo three. Append (0,u,v). Indeed

    9∑P_new² = 3C(0)+2(C(u)+C(v)+C(v−u)).

The first minimum is at most the mean on its coset. The second is at most twice the mean on its coset. Since C is even and sums to one, the three terms together are at most 3/m. Thus m∑P_new²−1 contracts by at least a factor of three at every step. This gives the mean bound of THREE-12 deterministically for every prefix, with the required split type.

Offline `python3 -B circulant_design.py` uses SAMcalc circulant_matvec on counts and their cyclic reversal. Scale zero keeps the products integral. Two linear scans follow one convolution per row instead of checking (m/3)² possible pairs. This route guarantees the bound without claiming the minimum over pairs. It uses m site counts, whose bit lengths grow with the number of steps. The engine also needs the convolution workspace. At depths 1–8 and n=a+3, balanced_dot_product verified the identity and contraction at every step. The script compared final counts with exact_walk. See circulant_design.log for the exact ordered lists, depth, length, excess numerator and denominator. The script and its output are a reconstruction from this derivation after the later mask search reused the original filenames (THREE-15a). Tied scans take the smallest shift.

## THREE-16 — A direct list with arbitrarily slowly growing overhead

There is a simpler way to write the list, with no site array during design. Take

    (0,3^i,2·3^i+1) for i=1,…,a−1,
    then t copies of (0,0,1).

As t tends to infinity the entropy deficit tends to zero **uniformly in a≥1**. Thus any diverging t=o(a) suffices for the pair attaining THREE-12. The design stores a rule and emits a−1+t triples. Explicitly printing all powers costs order a² trits. Here is a collision argument that also explains why the overhead need not depend on ring size.

Let M=3^(a−1), m=3M. For X uniform on 0,…,M−1 let s(X) count twos in its ternary digits. The output is

    3X+s(X)+B mod m,    B independent binomial(t,1/3).

Put K(k)=Pr(B−B′=k) for an independent copy B′, and Δ_r=s((X+r) mod M)−s(X). Averaging all pairs of X values and unwrapping the multiples of m gives

    m∑P² = 3∑_{r∈Z} E K(3r+Δ_r).

In fact r modulo M selects the difference of the two uniform indices and adding M to r shifts the kernel argument by m. By contrast, 3∑K(3r)=1+2·3^(−t) by the two nontrivial characters modulo three.

### Uniform estimate

Write λ(θ)=1−(8/9)sin²(θ/2), the Fourier transform of K, raised to power t for t trials (that is, K has transform λ^t). Write D₂K(k)=K(k+1)−2K(k)+K(k−1) and D₁K(k)=(K(k+1)−K(k−1))/2. Fourier inversion on [−π,π] gives

    K(k+h)=K(k)+h D₁K(k)+(h²/2)D₂K(k)+O(|h|³/t²)

for integer h. Indeed replacing the exponential by these three multipliers leaves error O(|h|³|θ|³) by Taylor's formula and λ^t≤exp(−c t θ²) for an absolute c>0.

The mean of Δ_r vanishes by permutation. Also E|Δ_r|³=O(log³(2+|r|)) uniformly in a. To see this, allow the lowest ceil(log₃(1+|r|)) digits to change freely. Above them at most a single carry or borrow enters, which travels at least k extra positions only if the first k−1 digits there are all twos or all zeros respectively. Their probability is at most 3^(1−k). Truncation at the top only shortens the run.

Sum the Taylor formula for |r|≤√t log t. The cubic errors total O(t^(−3/2)log⁴t). Outside that range the original sum and the constant and quadratic sums have tails smaller than any power of 1/t. Indeed Pr(|Δ_r|>|r|) decays exponentially in |r| by the same carry bound. Otherwise |3r+Δ_r|≥2|r|. The binomial difference obeys Pr(|B−B′|≥x)≤2 exp(−x²/(2t)) by the exponential moment bound cosh u≤exp(u²/2) for a symmetric step bounded by one. The quadratic sum has only logarithmic moment weights multiplying shifted values of K.

Let R(r) be the covariance of s(X), s(X+r mod M). Since EΔ_r²=2(R(0)−R(r)), the excess E=m∑P²−1 satisfies

    E = 2·3^(−t) + 3∑_r (R(0)−R(r))D₂K(3r) + O(t^(−3/2)log⁴t).

A centered digit at position h−1 has period d=3^h and equals the indicator of its top third minus 1/3. Its nonzero Fourier coefficients occur at l/d with 3 not dividing l. Summing a geometric progression gives squared modulus

    W(d,l) = 3/(4d² sin²(πl/d)),     0<|l|≤(d−1)/2,  3∤l.

These frequencies are disjoint across h, so R(r) is the sum of W(d,l) exp(2πilr/d) over h=1,…,a−1. To evaluate the sampled second difference define

    J(x)=∑_{k=−1,0,1} 4 sin²(π(x+k)/3) λ(2π(x+k)/3)^t.

Filtering integer indices divisible by three gives 3∑_r D₂K(3r)exp(2πixr)=−J(x). Thus the quadratic term is ∑ W(d,l)(J(l/d)−J(0)). Subtracting J(0) before summing is important for uniformity over arbitrarily many digits.

For |x|≤1/2 the k=±1 terms combined are even, with second derivative O(t² exp(−c t)), since their angles stay away from zero modulo 2π. Their change from zero is O(x² t² exp(−c t)). This is summable uniformly because W(d,l)(l/d)²≤C/d² and ∑_h 1/d converges. In the central term, multiplication by W yields

    (1/(3d²)) exp(−βt(l/d)²),    β=8π²/81,

up to error bounded by C d^(−2) ((l/d)²+t(l/d)⁴) exp(−c t(l/d)²). This follows by expanding the sine ratio and log λ to second and fourth order respectively, using a smaller positive c to bound exponential differences. The sum of these errors is O(t^(−2)). Indeed the factors in parentheses cost O(1/t) after decreasing c, and

    ∑_{h≥1} d^(−2) ∑_{l≥1} exp(−c t l²/d²) = O(1/t).

For d≥√t use the Gaussian integral bound C d/√t. Below √t use C exp(−c t/d²) and geometric spacing. Extending l beyond d/2 in the main term costs exponentially little by the same estimate. We have shown uniformly

    E = (1/3) ∑_{h=1}^{a−1} 9^(−h) ∑_{l∈Z, 3∤l} exp(−β t l²/9^h)
        + O(t^(−3/2)log⁴t).

In particular E=O(1/t) and the entropy deficit is at most log(1+E) in nats. This proves the direct construction claim. At fixed a the error estimate need not describe the leading term.

## THREE-17 — A genuine logarithmic oscillation

If t→∞ with 3^(a−1)/√t→∞, the preceding formula gives

    t E = F(log₉ t)+o(1),
    F(s)=(1/3)∑_{h∈Z} 9^(s−h) ∑_{l∈Z, 3∤l} exp(−β 9^(s−h) l²).

The added small scales are exponentially suppressed. The added large scales cost O(√t/3^a) by the Gaussian integral bound. The series converges uniformly on a period, is positive, and shifting h shows period one. Its first Fourier coefficient with τ=2π/log 9 is

    Γ(1−iτ) β^(−1+iτ) ∑_{3∤l} |l|^(−2+2iτ) / (3 log 9).

Indeed integrate against exp(−2πis) over one period and combine shifted intervals using u=9^(s−h). Absolute convergence follows by integrating without the phase. The two terms l=±1 dominate all remaining terms since ∑_{l≥2} l^(−2)<∫₁^∞ x^(−2)dx=1. The gamma factor is nonzero. For completeness integrate x^(z−1)(1−x/n)^n on [0,n] at z=1−iτ. Dominated convergence gives Γ(z), while repeated integration by parts gives n^z n!/[z(z+1)…(z+n)]. Its modulus relative to z=1 converges to ∏_{j≥1}(1+τ²/j²)^(−1/2)>0. Thus F is nonconstant. Integer t can approach any phase via the nearest integer to 9^(k+s). This establishes the oscillation for collision excess on the explicit list. Shannon entropy and optimization over lists require separate arguments.

### THREE-18 — Counting the oscillation at finite scale

Run `python3 -B explicit.py` for exact collision fractions at depths 2–9 for t=1,4,16,64. The columns of explicit.log are depth, t, final scale, excess numerator and denominator. For a longer comparison run `python3 -B wave.py`. Each wave.log row gives depth, t, outward bounds for tE from exact counts and bounds for the truncated leading sum multiplied by t. The latter uses SAMcalc native_pi and native_exp at 48 fractional trits and positive l≤floor(9d/floor(√t)), doubling for negative l. Bounds in the last two columns apply only to that finite sum.

At depth eight, t=81,135,243 gives tE about 0.399,0.417,0.395. Multiplying each t by nine gives 0.435,0.451,0.422. The central rise repeats. The leading approximation at 135 is about 0.477, a difference near 0.060. At 1215 the difference is about 0.024. This is a finite check of the predicted shape. The asymptotic statement requires a growing ring as well as growing t.

## THREE-19 — Shannon entropy hears the same oscillation

For the list in THREE-16, let δ=log m−H(P) in natural units. Uniformly in ring size,

    δ = E/2 + O(t^(−3/2) log⁶ t).

In particular tδ=F(log₉ t)/2+o(1) under the joint limit in THREE-17. This answers the Shannon question left there. More generally for each fixed positive finite Rényi order α, the entropy deficit equals αE/2+o(1/t), with Shannon at α=1.

Here is the missing control of rare sites. Lift f(x)=3x+s(x mod M) to all integers. It satisfies f(x+M)=f(x)+m and f(x+1)−f(x)≤4 since an increment creates at most one new digit two. Every integer y equals f(x)+c for some c in {0,1,2,3}. Indeed use the last x with f(x)≤y. This gives a cover by four shifts even though f need not be increasing. For nonnegative test functions the uniform site average is bounded by one third of the sum of the four corresponding uniform x averages.

Write u(y)=mP(y)−1, and let b(k)=Pr(B=k). Then

    u(f(X)+c)+1 = 3∑_{r∈Z} b(c−3r−Δ_r).

Removing Δ_r gives 1+O(3^(−t/2)) by filtering modulo three. For each fixed exponent p≥1 we claim the L^p norm in X of the difference is O_p(log² t/√t). Indeed sup_k |b(k+1)−b(k)|=O(1/t) by integrating the Fourier multiplier |exp(iθ)−1| λ(θ)^(t/2). Keep the O(√t log t) indices with |c−3r−t/3|≤√t log t. Here the carry bound in THREE-16 gives ‖Δ_r‖_p=O_p(log t). The triangle inequality gives the claim on this range.

Outside it, put D=|c−3r−t/3|. The probability of |Δ_r|>D/2 is O(exp(−c₀D)) for some c₀>0 and t sufficiently large, since |r|=O(t+D) and the free digit count is O(log(t+D)). On its complement the shifted binomial mass is bounded by 2 exp(−c₁ D²/t) for an absolute c₁>0. This follows by the centered exponential moment bound for bounded variables, or by Jensen after subtracting an independent copy and applying the difference bound in THREE-16. Summing the p-th roots of the exceptional probabilities and the Gaussian tails gives a remainder smaller than every inverse power. The four-shift cover now transfers the claimed norm estimate to u at uniform sites.

Finally (1+u)log(1+u)=u+u²/2+O(|u|³) globally on u≥−1 by continuity at −1 and Taylor expansion near zero. The uniform means of u,u² are 0,E. The third moment bound gives the formula. For fixed α≠1 expand (1+u)^α through order two with remainder O_α(|u|³+|u|^k) for any integer k>max(α,3). Average, take the logarithm and divide by α−1, using E=O(1/t). This gives the Rényi statement.

### THREE-20 — Offline entropy replay

Run `python3 -B shannon.py`. At depth eight, shannon.log gives t, preceded by depth, then outward bounds on tδ and tE/2. SAMcalc exact_walk supplies the counts. Equal counts share one native_log evaluation, with balanced_sum at 48 trits and a separate exact dot product for E. The first triple of tδ values is approximately 0.19362, 0.20319, 0.19335 for t=81,135,243. The ninefold triple gives 0.21494, 0.22303, 0.20943. Both show the predicted central rise. The numerical differences from tE/2 are visible in the log.

## THREE-21 — When two copies of the probability peak overlap

Put h=a−1, σ=√(2t/9), and let R_h(t)=m max_y P(y) for the explicit rows of THREE-16. Write Φ for the standard Gaussian distribution function. In the regime t→∞ and log(2+h)=o(√t),

    R_h(t)=2Φ(h/(2σ))+o(1).

Thus h=o(√t) gives uniform relative accuracy at every site (as the proof below shows), while h/√t→∞ in this regime gives a peak twice the uniform mass. The order-infinity entropy deficit log R_h need not vanish with the finite-order deficits of THREE-19.

Use the lifted identity mP(y)=3∑_{x∈Z} b(y−3x−s(x mod 3^h)), with b the binomial mass from THREE-19. Only x in [(y−t−h)/3,y/3] can contribute. Set k=ceil(log₃(t+h+1)). These indices meet at most two aligned blocks of length 3^k. Within each, replace s by the contribution from digits above the low k positions (zero if k≥h). This changes the answer by O(k/√t) uniformly. Indeed on a block the arguments ignoring low digits have spacing three. The change is bounded by summing up to k unit differences, each summed over a subset of the integers, and ∑|b(j+1)−b(j)|=2 max b=O(1/√t) by unimodality and Fourier inversion. The replacement cannot create terms outside the original candidate interval. If k≥h, removing all digits directly costs O(h/√t), which also proves uniform accuracy when h=o(√t).

Replace the sampled sum in either block by the sum over all integer arguments in its corresponding interval, at a further cost O(1/√t) by the same variation estimate, grouping consecutive triples. One block gives at most unit mass. Two blocks give at most unit mass plus the mass in an overlap of at most h consecutive arguments (the change in upper digits is bounded by h). The maximal binomial mass in such an interval is 2Φ(h/(2σ))−1+o(1) by the central limit theorem with uniform distribution-function convergence and the centered Gaussian interval maximum. For the lower bound choose y=floor(t/3)+floor(h/2). Across the boundary x=0 the upper digits change from h−k twos to none if h≥k. The half-lines give total mass one plus the overlap around the mean, losing only O((k+1)/√t) to the missing k digits and rounding. If h<k the result already follows from uniform accuracy.

### THREE-22 — A single endpoint on a ring of 3^1025 sites

The identity gives a shortcut independently of the limit. Only floor((t+h)/3)+O(1) indices are relevant. For x<0 with |x|<3^h the number of twos is h minus the number of nonzero digits of −x−1 by digitwise complementation. The binomial coefficients come from the polynomial (2+z)^t. A histogram of the selected indices and one dot product read the endpoint. This moves the cost to a length t+1 polynomial with O(t)-bit coefficients, a bounded interval of x values and exact integer arithmetic. No site table or sampling is needed.

Run `python3 -B peaks.py` for the demonstrated even t cases. SAMcalc polynomial_square, convolve and balanced_dot_product do the coefficient work. The first nine rows of peaks.log check the resulting normalized reading against exact_walk at h=4,6,8 and t=4,16,64. Later rows use only the lifted sum. At h=t=1024 the selected site's probability divided by uniform lies between 1.998200 and 1.998201. THREE-26 treats the separate problem of global maximization. The small case h=6,t=4 reaches 2.407407… at that endpoint, showing why two is a limiting value in the specified regime.

## THREE-23 — Arbitrarily high peaks and an iterated logarithm

For arbitrary integer h≥0 and t≥1 define T₀=3, T_(r+1)=3^T_r and L(x)=min{r≥0:x≤T_r}. Up to absolute multiplicative constants,

    R_h(t) = Θ(2^max(0,L(h)−L(t))).

For the upper bound split the candidate interval of THREE-21 into its at most two blocks whenever h>max(100,t). Then k<h. Within each block the high digit count is constant. Each block's contribution is at most R_k(t), by extending the low digit sum to its entire periodic lift. Thus R_h≤2R_k. When h≤max(100,t) the peak is bounded by an absolute constant by THREE-21 and the finitely many small cases. If h≤3T_i and h>max(100,t), i≥1, then k≤T_(i−1)+3≤3T_(i−1). Starting at i=L(h) this reaches depth ≤3T_(L(t)). At most two further reductions suffice since for L(t)≥1 the next k≤T_(L(t)−1)+3<t+3. This gives the upper estimate.

For the lower bound use the unwrapped finite list of x values 0≤x<3^k. At k₀=ceil(log₃(t+1))+1 the largest value of 3∑_x b(y−3x−s(x)) is bounded below by an absolute positive constant by averaging over the ≤3·3^k+k+t possible y. This finite peak survives at every larger depth by embedding that block. To double it choose D=k+3·3^k. Two disjoint blocks

    x_left=3^D−3^k+x,     x_right=3^D+x,     0≤x<3^k

fit in depth D+1. Their digit counts are D−k+s(x) and s(x), respectively, so their encoded values coincide exactly. The smoothed copies therefore add at every point. Starting with k₀≤T_(L(t)+1)/2, each update k↦k+3·3^k+1 carries k≤T_i/2 to at most T_(i+1)/2 for i≥1. We can double at least max(0,L(h)−L(t)−2) times. Together with R_h≥1 this gives the claim. In particular the uniform finite-order entropy estimate conceals peaks that can grow without bound if the depth grows sufficiently fast.

## THREE-24 — Arbitrary endpoints without writing the ring size

Use the same lifted formula for any integer site y, with h=a−1≥0 and t≥0. For the kernel w of integer coefficients of (2+z)^t, the exact probability numerator over 3^(h+t) is

    ∑_{ceil((y−t−h)/3)≤x≤floor(y/3)} w[y−3x−s(x mod 3^h)],

taking absent coefficients as zero. At depth n>max(8,t), split this interval at multiples of d=3^k with k=ceil(log₃(t+n+1)). For x=cd+r, 0≤r<d, the count of twos is the count for c modulo 3^(n−k) plus the k-digit count for r. Recurse at depth k on the intersected block with y replaced by y−3cd minus the upper digit count. There are at most two children. The same iteration estimate as THREE-23 gives O(2^max(0,L(h)−L(t))) terminal blocks, each testing O(t+1) candidates. This bound counts candidates. Reading the site, computing prefix digit counts and handling coefficients still cost work.

For a short signed prefix c the digit complement in THREE-22 avoids forming huge powers. Only if the depth is at most the bit length of c does endpoint.py explicitly reduce that prefix modulo its power of three. The output numerator with a symbolic denominator and its ratio to uniform avoid printing an exponentially small decimal. The current menu has no direct operation for this lifted index count. Python manages the digit histogram, SAMcalc convolve, polynomial_square and balanced_dot_product evaluate it.

Run `python3 -B endpoint.py`. The direct comparisons in endpoint.log use t=0,1,2,7,10 and every integer site from −m through 2m−1 for h=0 through 5, then stride 127 for h=9. At h=10^100, t=8, site zero takes two terminal blocks and six candidate indices, yielding [1.44901691,1.44901692] times uniform. At the same depth site h/2 takes ten candidates and gives [2.16552354,2.16552355]. Site −1 takes five and gives [1.29492455,1.29492456].

## THREE-25 — An entire probability histogram from two ends

Write the unwrapped numerator polynomial

    A_j(z)=(2+z)^t ∏_{i=1}^j (1+z^(3^i)+z^(2·3^i+1)).

At stage j set m=3^(j+1), d=j+t−2. The coefficient list has length m+d. Choose the earliest j≤h with d<m. If no such j exists the final ring is already small relative to t and we use exact_walk. Let U_i and V_i be coefficients from the beginning and the reversed end respectively, zero-indexed. At any overlap length r used at that stage the required coefficients have indices below m. Future factors begin at m in forward order and at m+1 in reverse, so all required ends can be read from the corresponding infinite products truncated at the largest required length. Reverse factors are 1+z^(3^i+1)+z^(2·3^i+1), initially (1+2z)^t.

Let C_r denote the signed histogram change from merging U_i,V_(r−1−i) into their sum for 0≤i<r. Ignore zero bins, and set C_r=0 for r≤0. Let G_j be the unwrapped positive histogram, H_j the circular one. Then

    H_j=G_j+C_d,
    G_(j+1)=3G_j+C_d+C_(d−1),
    H_(j+1)=3H_j+C_(d−1)−2C_d+C_(d+1).

The three copies start at 0,m,2m+1, so their successive overlaps have lengths d and d−1. No triple intersection occurs. The new wrap has length d+1. This proves the recurrence including gaps. Recover zero bins by subtracting occupied sites from the ring size. Each histogram key is an integer numerator with denominator 3^(j+t).

Run `python3 -B spectrum.py`. The code uses SAMcalc prefix convolutions and a small exact_walk seed. At each stage it scales existing histogram counts and modifies O(max(d,0)+1) pairs. The total number of distinct keys ever introduced is bounded by the seed size plus O((h+t+1)²). Counts themselves can require O(h) digits. The 72 checks at h=0,…,8 and t=0,1,2,3,5,8,16,32 matched full tables. At h=1024 the exact histograms have 590 distinct masses for t=8 and 65145 for t=64. See spectrum.log for the maximizing numerators and multiplicities. The full histogram is reproducible in memory via spectrum(h,t).

## THREE-26 — Finding the maximum with a linear scan

If the question asks only for the maximum, skip histogram updates. Nonnegative coefficients ensure every value survives or increases when copies overlap. The maximum therefore comes from the unwrapped seed or one of the merged pairs. With j,d as above and D=h+t−2, the possible positive overlap lengths are all positive integers from d−1 to D when j<h, or D alone if j=h and D>0. For each index i of U the admissible indices r of V form the interval

    max(0,d−2−i) ≤ r ≤ D−1−i

when j<h. Scan i downwards. Both bounds increase, so a decreasing deque of V values gives all interval maxima with O(D) comparisons when D>0. Each index enters and leaves at most once. The implementation also constructs the site witness. At overlap length s=i+r+1, use y=i for the last wrap, y=2m+1+i for s=d−1 in the first expansion, and y=3^(s−t+3)+i for an ordinary first overlap. Later copies retain that site in the first block. The polynomial ends still cost truncated convolutions and the witness can require h digits. This bound counts comparisons after the ends are available.

### THREE-27 — A corrected end and a global witness

The initial max-first.py stopped at h=4 with IndexError. A finite truncated product may end before the requested coefficient, meaning the missing coefficient is zero. maximum.py pads those ends and also retains the unwrapped seed position until reduction modulo the final ring. Run `python3 -B maximum.py`. It matched the peak and a maximizing site on the same 72 small cases as THREE-25. At h=1024, t=8 and 64, the results agree with the histogram maxima. For t=1024 the **global peak ratio** lies in [2.0934827932,2.0934827933], above the site-853 reading in THREE-22. The independent lifted evaluation in endpoint.py matched the exact winning numerator for all three large examples. The maximizing integer sites are printed in maximum.log.

## THREE-29 — Move the extra unit and eliminate the peaks

In the direct list of THREE-16, replace every row (0,3^i,2·3^i+1) by **(0,3^i+1,2·3^i)**. Keep t copies of (0,0,1). Every storage answer remains identical. The collision and finite-order entropy asymptotics in THREE-16–19 also stay the same. Yet for these new rows

    max_y |mP(y)−1| = O(1/√t)

uniformly in depth. Contrast the unbounded peaks in THREE-23. At the level of digits the sum is 3X+s(X)+B with s now counting ones. Adding one changes s by at most one because every trailing two becomes zero, leaving its contribution unchanged. Thus f(x)=3x+s(x mod M) has increments 2,3 or 4 including at the wrap. The centered middle-third indicator has exactly the same squared Fourier magnitudes W as the top-third indicator. All carry moment estimates still hold, now with the deterministic bound |Δ_r|≤ceil(log₃(1+|r|))+1. This verifies the claims about collision and finite orders.

### Uniform error proof

Take μ=t/3, v=2/9, b the binomial mass, and choose x with y=f(x)+c where |c−μ|≤4. As in THREE-19 remove the unperturbed residue sum. Uniformly in x,c,

    mP(y)−1 = −3∑_r Δ_r D₁b(c−3r) + O(log³(t)/t).

Here D₁ is the central first difference. The Taylor error per index is O(Δ_r²/t^(3/2)) from the Fourier integral of θ² λ^(t/2), and keeping |r|≤√t log t suffices by the same tail argument. We record two estimates, with constants independent of h,t for t≥2. For any fixed positive integer N and j=1,2,

    |D_j b(k)| ≤ C_N t^(−(j+1)/2) (1+|k−μ|/√t)^(−N).

To verify, Fourier invert (2/3+exp(iθ)/3)^t times the first or second difference multiplier. After centering, the base g=exp(−iθ/3)(2+exp(iθ))/3 has modulus ≤exp(−c₀θ²), g′=O(|θ|), and bounded higher derivatives. The l-th derivative of g^t is bounded by C_l t^(l/2) exp(−c₁tθ²) by the product rule. Indeed a term differentiating r factors has at least max(0,2r−l) first derivatives, absorbing powers of √t θ into the Gaussian. The difference multiplier vanishes to order j, so N differentiations of the full centered product give integral O(t^((N−j−1)/2)). Integrate by parts N times against frequency k−μ. Boundary terms cancel because restoring the phase gives periodic products at integer k. The undifferentiated estimate handles the center. In particular the first differences have absolute sum O(1/√t), and the second O(1/t).

At levels d=3^i≤√t the digit as a function of r is periodic. Subtract its mean and use summation by parts. Its centered partial sums are bounded by d and the total variation of D₁b(c−3r) is O(1/t) by the second difference estimate. The constant left by subtracting the digit at x multiplies an exponentially small sum by residue filtering. Hence all levels d≤D≤√t cost O(D/t)+O(log(t)3^(−t/2)). For d>D, D a power of three near or above √t, the sum of the digit changes is bounded by C(1+log(1+|r|/D)) by applying the carry observation to the upper quotient. Taking D just below √t and using the first difference estimate gives the required O(1/√t).

For later use there is a sharper bound on the contribution above D≫√t. In the range |r|<D/3 these upper digits can change at most at one boundary multiple of D, by at most one. For a particular site this change may be appreciable even for enormous D. The scaled contribution need not tend to zero uniformly in the input phase. This distinction matters for optimizing the peak.

## THREE-30 — A limiting peak profile and its boundary phases

Let t→∞ with M/√t→∞. Put n=floor(log₉ t) and write c=t/9^n in [1,9). Let λ_c=√(2c)/9 and define

    G_c(w) = 3 exp(−w²/(2λ_c²))/(2√π).

Use a compatible family of real residues z_j modulo 3^j for every integer j, meaning z_(j+1) reduces to z_j. In evaluating level j use its own representative z_j. Define

    P_c(z)=∑_{j∈Z} ∑_{k∈Z} [
        G_c(3^j(k+2/3)−z_j) − G_c(3^j(k+1/3)−z_j)].

For j≤0 sum each periodic difference before summing levels. For j≥1 all centers are distinct integers in a common coordinate near z_0, since a nonzero integer has exactly one first nonzero ternary digit. A compatible phase can leave one integer position unassigned forever. These series converge: small periods have exponentially small terms by the Gaussian Fourier series (given below), while the large-period centers have a summable Gaussian envelope. Let A(c)=sup_z P_c(z). Then

    √t (m max P−1) = A(c)+o(1),    √t (1−m min P) = A(c)+o(1).

In particular A(9c)=A(c) by dilation and shifting the level index. Supremum is intentional. A boundary that escapes to higher and higher digits may still lie very near the site.

### Deriving the profile

In the linearized formula of THREE-29 replace D₁b(c₀−3r), where c₀ differs from μ by at most four, by the derivative of the Gaussian density with mean μ and variance vt at μ−3r. The pointwise error is O(t^(−3/2)). Indeed log g(θ)=−vθ²/2+O(|θ|³) near zero, so multiplying the Gaussian comparison error by |θ| and integrating costs O(t∫|θ|⁴ exp(−c₁tθ²)dθ). The shift by a bounded amount costs O(∫θ² exp(−c₁tθ²)dθ). The tails away from zero are exponentially small. Restrict to |r|≤√t log t as before. After multiplying by √t the summed error tends to zero.

Remove levels i≤n−J for a fixed large J at scaled cost O(3^(−J)) by the small-period estimate. For the others replace the sum over r by an integral with the digit function held on its unit cells. The scaled kernel has total variation O(1/√t) and |Δ_r|=O(log t) on the retained range. Thus the error is o(1) even when h is very large. Constants integrate to zero. Integrating the derivative on each middle-third interval gives exactly the right-boundary Gaussian minus the left-boundary Gaussian in the display, with z_j=x/3^n modulo 3^j and j=i−n. The factor is 1/√(2πv)=3/(2√π). One can integrate the full finite sum before removing the tails because differences of the upper digit counts grow at most logarithmically with |r|. The omitted negative levels of the Gaussian series tend uniformly to zero as J grows.

### Why taking the supremum works

For any fixed range of integer centers around z_0, finite upper levels either assign every center a sign or leave one undecided when the largest period exceeds twice the range. In the latter case extend the digits to assign that center a plus sign. This yields the upper bound for the maximum, up to a Gaussian tail that vanishes with the range. Conversely for any compatible phase, copy enough levels to realize every assigned sign in this range. If one center never received a sign, assign it plus at the next level. Round the fractional displacement to the nearest 3^(−n) grid, reading the displacement in a common real coordinate to avoid a change of representative at wrap. This is realizable by an integer x for all sufficiently large n and h−n. Evaluate y=f(x)+floor(μ). Small-period levels are uniformly continuous after truncation and the Gaussian tail is uniformly small. For uniformity over c∈[1,9], only finitely many sign patterns in a fixed range occur, and the Gaussian and its first derivative have common summable envelopes on this compact parameter interval. Thus the approximation works uniformly. Reflection exchanges the two boundaries, giving the equal lower excursion.

## THREE-31 — The peak oscillation is nonconstant

Here is a separated bound using only phases c=1,2. The Fourier coefficients of the period-d Gaussian comb are (√c/(3d)) exp(−2π²λ_c² l²/d²), by integrating the Gaussian on the line. The shifted difference cancels the constant. Consequently the total absolute contribution for d=3^(−r), r≥1, is at most

    ∑_{r≥1} 4√c·3^(r−1) ∑_{l≥1} exp(−4π² c·9^(r−1) l²/9).

Using exp(−4π²/9)<0.012445, this is below 0.051 at c=1 and 0.001 at c=2 (bound successive l² gaps by at least three after l=1, then use the factor nine between exponents).

For the remaining levels use z in [0,3]. Level zero places signs −,+ at every integer plus 1/3,2/3. Level one places −,+ at 1,2 modulo three. All higher centers are multiples of three. An upper envelope assigns them all plus. Keep only the centers between −1 and 4 used by profile_bounds.py. The omitted centers at distance at least one cost less than 0.0002 for either c by summing two tails at spacing 1/3 with 3/(2√π)<1 and exp(−81/(4c))≤exp(−81/8). At c=1 the finite envelope on a 0.01 grid has maximum below 0.954. Its second derivative has magnitude at most 16·81/2 by differentiating the individual Gaussians. Linear interpolation therefore adds at most 0.0081. In total A(1)<1.014.

At c=2 choose z=17/6 modulo three and add three for the representative modulo nine, placing a positive center at the original position three. The only remaining hypothetical positive center within [0,3] is zero, whose term is removed in the witness calculation. Its actual possible negative term is also at distance greater than one. The finite witness exceeds 1.1444, so A(2)>1.143. Thus the two phases differ even in the limiting extreme error.

### THREE-32 — Checks and the preliminary approximation

An independent floating exploration in profile_probe.py used a positive envelope on multiples of three and omitted negative levels. It suggested c=1 and 2 as contrasting phases. The computed values at 1 and 9 differed despite exact limiting periodicity, illustrating the cost of that omission. The finite SAMcalc bounds in profile_bounds.py and the tail estimates above replace those estimates for the separation argument. Run `python3 -B profile_bounds.py` for the grid, witness and Fourier exponential in profile_bounds.log. Run `python3 -B middle.py` for full tables at depth eight and nine values of t. Each middle.log row gives h,t then intervals for the scaled lower excursion, upper excursion and collision excess tE. For example at t=729 the scaled peak is about 1.02017, and at 1215 it is 1.15135. These finite values are separate from the limiting bounds.

## THREE-33 — Fixed designs for short histories

The unrestricted lower bounds use long lists. Suppose now that there are at most n hidden steps. For a,n≥1 let W(j,n) count ternary words, including empty, of length g≤j with g plus the number of nonzero digits at most n. Put

    K(a,n)=∑_{j=0}^{a−1} W(j,n),
    W(j,n)=∑_{g=0}^{min(j,n)} ∑_{b=0}^{min(g,n−g)} binom(g,b)2^b.

The minimum exact fixed query count is Θ(K(a,n)), with absolute constants. If n=0 or a=0 no queries are needed. For a≥2n≥2 this is Θ(a·2^n) since the number of words of cost exactly n satisfies w_n=w_(n−1)+2w_(n−2), w₀=w₁=1. At n≥2a the count saturates at Θ(3^a). This interpolates between the two regimes without treating a finite test ceiling as a property of the walk.

### Upper bound

At each level j include the coverage test at weights q,3q as in THREE-03. For an uncovered level let i be the preceding uncovered level, or −1 when none exists. Set g=j−i−1, L=3^(j−g), p=max(1,L/3). The g intervening covered levels require g rows of total weight q−L. The previous S fixes S_j modulo p by THREE-03. Before the queries, allow all possible g. We show how to predict a short list of p-wide cells that could contain S_j modulo 2q.

Remove the mandatory g weights and the level-j doubles from D_j. Divide what remains by L and round down. Its residue w modulo 3^g has at most n−g nonzero ternary digits. Each extra row above i and below j contributes one nonzero digit before summation. All earlier rows together contribute an integer after flooring no larger than their count since each weight is less than L. Addition of one ternary monomial with coefficient one or two increases the number of occupied digits by at most one, even across a carry. Reduction modulo 3^g can only discard digits. Thus D_j mod 2q lies within one of the intervals starting at q−L+Lw or its translate by q, of length L. These are circular intervals. Reflect for S_j=−D_j mod 2q, subdividing into at most three cells of the form (b−p,b]. Use the right endpoints as staircase thresholds u in THREE-01, with 2q available for endpoint zero. This needs at most six thresholds per word. Reading bottom up, the first sampled drop gives an upper bound within p−1 of S_j, so the known residue selects S_j exactly.

### Lower bound

For n≥2, at each 1≤j<a take the prefix tree of words of length ≤j−1 and cost ≤n−2. Use its leaves. For a leaf of length r put b=j−1−r. Cover levels b,…,j−1 with one complete split each. For each nonzero digit add one extra split of that weight digit (one for double, two for complete) at successive levels j−1 down to b+1, highest digit first. Compare adding a double or a complete split at b. Both fit the budget. Their coverage agrees and their total weights are

    q+R,   q+R+3^b,

where R/q is the ternary fraction represented by the leaf. Both lists have equal length. A probe with highest uncovered level below j either descends past the entire changed block or already reads below it. At a highest uncovered level l≥j a change occurs only if a floor threshold lies in (q+R,q+R+3^b]. The hidden level j is uncovered, so the empty probe capped above j and suitably shifted can indeed distinguish the pair by THREE-01. All these intervals are disjoint across leaves by prefix freeness and across j by the ranges [q,2q]. For any fixed probe all potentially relevant intervals lie inside (0,2·3^l), where consecutive thresholds are spaced by 2·3^l. Thus at most one pair is distinguished per probe.

The leaf count is comparable with W(j,n). A tree node has three children except at a length or budget boundary, where it has zero or one. Each unary node leads directly to a leaf. Hence the number of nodes is at most three times the leaf count. Deleting the last two digits, or all digits if shorter, maps the W(j,n) words into that tree with at most 13 preimages per node. The j=0 term is absorbed for a≥2. For n=1 vary one double across all a possible levels and include the inert case at the end. Along this order a fixed probe sees at most two changes, since below its chosen level the added weight grows monotonically through at most q and above it the step vanishes. This forces at least a/2 probes. For a=1 one probe is necessary whenever n≥1.

### THREE-34 — Reproduction

Run `python3 -B bounded.py`. The script preselects probes and compares the decoded summary with direct classification. Across (a,n)=(2,1),(4,2),(5,3),(6,4),(8,2) the case counts are 5,45,286,1820,153. In the last four settings every generated lower-bound pair had a nonempty disjoint set of distinguishing design probes. For size-only enumeration run `python3 -B bounded_sizes.py`. At a=32,n=4 the construction uses 2516 probes and the displayed lower family gives 91. The order bound does not optimize these constants.

## THREE-35 — Sparse adaptive recovery with leading coefficient one

For 1≤n≤a the deterministic worst-case adaptive query count is

    n log₂(a/n) + O(n),    and Θ(n log(1+a/n)).

For n≥a it is Θ(a). Here n bounds hidden length, while probes may be longer. The procedure uses O(a+n) appended rows per query. A query repeatedly reading the hidden list is still a real cost.

For the lower bound partition the levels into n successive blocks of length floor(a/n), leaving any remainder unused. Put exactly one double in each block. A probe with highest uncovered level j sees all earlier blocks, at most one partial block and no later ones. In an earlier block the weights vary, with their total variation less than 3^s for s the start of the current block (geometric series). In the partial block, absence or presence changes S by zero or 2q−3^h for s≤h≤j. Thus all possible S_j lie in an interval of width less than 2q. If D+t<q occurs anywhere, then D+t<3q throughout, since even the largest total hidden weight is at most 3q/2. The capped floor is then zero and only the active count varies by at most one. Otherwise the translated ceiling on the stated S interval also has at most two values.

Consequently every query in a decision tree is binary on this family. Distinct locations give distinct summaries by the lower triangular map of THREE-03. This gives n log₂ floor(a/n) calls as a lower bound. For n near or above a take floor(a/2) blocks of size two instead, or one nontrivial test at a=1.

For the upper bound suppose the totals A,D through the processed prefix are known. To ask whether any new split occurs up to j, cap above j and write S*=2qA−D, u=S* mod 2q. Use probe weight t=q+u+2q(n+a+2), constructed as in THREE-01. If uncovered, the raw answer after subtracting the cap length is

    length(probe) + ceil((S_j−u)/(2q)) − (n+a+2).

This equals the no-change prediction exactly when no new split occurred, since each additional split through an uncovered j contributes positively and the threshold was set exactly at S*. If covered, the top doubles vanish and the answer is at most n plus the number of lower probe rows. This lies strictly below the no-change prediction by the chosen padding. A single call therefore tests any such prefix.

Search successive chunks of length ceil(a/n) until a change occurs and bisect that chunk for the first split. Entire empty chunks cost O(n) calls in total. At most n genuine changes trigger bisections. The complication is that after finding a change the exact A,D may no longer be known. Resume ordinary sequential decoding using the two probes of THREE-06, with the residue-constrained binary search of THREE-03. To know when the exact counts can be resumed, define B_j=ceil(S_j/q) mathematically at all levels, even those covered, by using the raw formula S_j=2qA_j−D_j. This is nondecreasing since 2A_j−D_j/q increases or stays fixed. It lies between 0 and 2n. Any new split at an uncovered j increases it by at least one. Thus two consecutive uncovered levels with equal B certify no new split at the second. They give A_j=(S_j−S_(j−1))/(4·3^(j−1)) and D_j=2qA_j−S_j. Resume chunk search there. At most n covered levels, n successors of covered levels, 2n strict increases and O(n) restarts or equalities need sequential processing. Search over residues costs O(1) per such level plus O(1) per skipped covered level because empty chunks supply every S exactly. This proves the stated bound. For n>a use THREE-08.

### THREE-36 — Sparse replay

Run `python3 -B sparse.py`. The columns of sparse.log are depth, length bound, number of histories, peak observed calls and maximum appended length. Direct classification matched all canonical multisets up to the bound at (3,2),(4,4),(6,3),(12,2), and 25 seeded lists each at (32,4),(81,2). The last setting reached 36 calls and 252 appended triples. The added probe length is one place where a saving in readings is paid for.

## THREE-37 — The price of a limited number of batches

Suppose a reader can send a batch of questions together and wait for replies before preparing the next. With a≥1, Q=3^(a−1) and r≥1 batches allowed, define

    B_r(N)=min ∑(b_i−1) over r positive integers with ∏b_i≥N.

For unrestricted finite histories the worst-case exact deterministic cost lies between max(B_r(2Q), the adaptive optimum) and B_r(2Q)+2a+1. Thus for each fixed r as a grows the count is r(2Q)^(1/r)+O(a+r). At depth 32 and four batches the bounds are 23711 to 23775 using the implemented rounding. These figures count readings.

For the lower bound take 2Q consecutive top weights from THREE-06, with all lower levels covered. One query cuts this ordered list at most once. A batch of k questions leaves a contiguous class of at least a fraction 1/(k+1) of the candidates. Follow a largest class at each step. Multiplying the requirements gives B_r. For a given sum the product is maximized by nearly equal integers (moving one unit from the larger of two differing by at least two increases the product). This gives an integer binary search for B_r and the stated asymptotic by arithmetic-geometric means and equal rounded widths.

The upper bound needs a first batch that works before the highest uncovered level is known. Include the two capped probes from THREE-08 at each level. Increase the first width to M=b₁ or b₁+1 so three does not divide M. For l=1,…,M−1 form a probe with **only doubles** whose projected weights t_j at every level satisfy

    t_j≥q,    t_j≡Q+floor(2Q l/M) mod 2q,    q=3^j.

Indeed at level j add between one and six doubles of weight q so the cumulative weight matches the target modulo 6q. At j>0 the previous congruence modulo 2q makes the required increment a multiple of q. Higher additions are even multiples of their weights, preserving all previous congruences modulo 2q at the respective lower levels.

At the highest uncovered j the staircase sees threshold (t_j−q) mod 2q after removing the known quotient and projected row count. Since Q/q is an odd power of three or one, these thresholds are floor(2q l′/M) with l′=(Q/q)l mod M. The nonzero labels permute by coprimality. Together with zero from the capped probes this gives mesh at most ceil(2q/M). Subsequent batches subdivide the remaining integer interval into b_i nearly equal pieces by ordinary thresholds. Nested ceiling divisions give a singleton by the product bound. All lower levels follow from the precollected pairs and the higher residue. No probe exceeds 6a triples. If no level is uncovered the initial pairs already finish the task.

### THREE-38 — Offline batch simulations

Run `python3 -B batches.py`. The callback takes an entire dictionary of probes and returns all readings at once. For r=2,3,5 the decoder matched direct classification on all canonical histories through length three at depths one through four and on 12 seeded lists each at depths 6,9,12. The four columns are a,r,case count,peak observed calls. Rows marked design in batches.log are analytical counts for depth 32. Only the smaller instances were executed. For eight batches the interval is 608–672 and for six batches 1960–2024. THREE-06 is sharper for a single batch.

## THREE-39 — Why the storage forecast works, and what survives division

We now connect the scalar algorithm directly to the integer table. The following proof works for p any prime with p equally likely entries per step on p^a sites. SAMcalc walk_scale is the p=3 case. All projections are cyclic.

Strip a top level whenever a row is constant modulo q=m/p and visits all p lifts modulo m. That row spreads each projected mass uniformly among its lifts, even after adding other steps. Each strip costs one final fractional place. If all levels strip, the result is uniform. On the remaining m=pq sites remove deterministic projected rows, recording their translations. Write A for the number of remaining rows and e=(p−1)q.

For a row splitting first modulo pb, b=p^i, subtract a common jump x₀ and write u_l=(x_l−x₀)/b. Find the first 1≤d<p for which

    c=∑_l binom(u_l mod p,d) ≠ 0 mod p.

Such a d exists since the residue polynomial of degree <p cannot vanish identically unless all jumps agree modulo pb. Here d=p−1 precisely for the complete split, since (z−1)^(p−1) has every coefficient one mod p and the counts sum to p. For p=3, d is the number of distinct classes minus one. Put D=∑bd over active rows. Define

    w=max(0,floor((D−q)/e)),    r=D−ew.

The final scale on this reduced ring is A−w. More precisely, divide the integer path counts by p^w and reduce the coefficients modulo p. Their polynomial in y=z−1 has first nonzero term

    (−1)^w (∏ c) y^r.

For the proof, in the ring modulo (1+y)^m−1 give a nonzero term a_i y^i weight e·v_p(a_i)+i. Modulo p the first nonzero degree in each row is bd, by (1+y)^b≡1+y^b and the displayed binomial moment. Negative exponents can be reduced modulo m first and the common monomial has constant one. At the uncovered top bd<e, so all lower degrees have greater weight. Each row has a unique lowest term and their product has one at degree D.

Reducing y^m uses −∑_{1≤i<m} binom(m,i)y^i. The unique lowest weight is m at i=q. Indeed binom(m,i)=(m/i)binom(m−1,i−1) and the latter factor is a unit by (1+y)^(m−1)≡∑_{j<m}(−y)^j mod p. The indices with valuation one are q,2q,…,(p−1)q, and 2e≥m. Furthermore binom(m,q)/p≡1 mod p. Every reduction preserves the least weight along just one branch, lowering its degree by e and introducing a factor −p times a unit congruent to one. After w reductions the degree r is below m. Every other branch has strictly greater weight. No degree below m can have valuation below w, since if w>0 then r≥q and (w−1)e+m−1=we+q−1. At valuation w no degree below r is possible either. This gives the claimed coefficient and the exact content. Translation preserves it. Inactive rows previously removed would multiply counts and denominator equally.

This derivation explains the floor in SAMcalc lines 3601–3621. In particular with K the reduced scale and S the reduced top statistic of THREE-01, **r=eK−S**. Every storage answer together therefore determines the order of the final nonzero digit polynomial. The leading sign contains an additional directional reading.

## THREE-40 — How many sites need the last trit?

Write r=∑r_i p^i. At least ∏(r_i+1) sites of the reduced ring have normalized numerator nonzero modulo p. Multiply by the number of lifts to count such sites in the original ring. Every level that stripped simply repeats the reduced numerator array. For the uniform case all sites need the last place in this sense.

Here is a proof for any coefficient vector of exact order r at z=1 modulo p. Group indices by x+bq, 0≤x<q, 0≤b<p. Write r=tq+s with 0≤s<q. Substituting z=1+y, we have z^(bq)=(1+y^q)^b. For each fiber x all its binomial moments of orders below t vanish, and its t-th moment as a vector in x has exact order s. This follows by comparing disjoint degree blocks of width q and using the invertibility of the change from powers of z to powers of y. In a fiber with nonzero t-th moment at least t+1 entries must be nonzero, since the first k binomial moments on any k distinct positions form a nonsingular scaled Vandermonde matrix for k≤p. Induct on the number of digits.

For odd p this bound is attained for every order r<m by using r_i copies of a row with p−1 zeros and one p^i. Modulo p their product is exactly y^r, and the expansion of (z−1)^r has ∏(r_i+1) terms by factoring digitwise. This sharpness is for given r. Further restrictions on the hidden history can change the minimum.

### THREE-41 — Reproduction of support counts

Run `python3 -B last.py`. The query decoder and observed scale determined r and the predicted floor. All r at ternary depths 1–4 reached their floors in the construction. The script also tested all 16215 multisets of three rows chosen from 45 types (0,i,j), 0≤i≤j<9. It checked root orders by repeated division and counted sites. For reduced order four with no stripped levels, 2433 histories used four sites at full scale and 1917 used seven. Order five in the same setting always used six in the 3246 cases (last.log).

## THREE-42 — Minimal linear readout of the surviving direction

If v_x is the reduced normalized numerator, then

    ∑_x binom(x,r) v_x mod p = (−1)^w ∏c.

Only sites with x_i≥r_i at every base-p digit are needed by the digit factorization of (1+y)^x. Their number is ∏(p−r_i). For odd p this is the minimum for a fixed linear readout valid for all walks of that exact order. Indeed the translated sharp examples in THREE-40 span the ideal (z−1)^r in the cyclic polynomial ring modulo p. A valid functional must vanish on the higher ideal and take value one on (z−1)^r. Thus its weights are binom(x,r) plus a linear combination of the lower binomial functions. In the polynomial of these weights the term with index r gives exact order m−1−r and lower indices give strictly higher orders. To see this take the coefficient of T^j in

    ∑_{x=0}^{m−1} z^x(1+T)^x = (z(1+T)−1)^(m−1) mod p.

This coefficient is binom(m−1,j) z^j(z−1)^(m−1−j). The support bound of THREE-40 on the weights now gives ∏(p−r_i). This concerns linear reconstruction of the signed coefficient over the residue field.

### THREE-43 — A sign reversal and independent prime checks

On nine sites take four (0,0,1) and two (0,0,3) rows. The scale is five, r=4, and the checksum is v₄−v₅−v₇+v₈ modulo three. Counts (44,32,12,8) there give 2. Reversing all four unit jumps leaves the sign unchanged. Reversing just one gives (40,20,10,15) there and checksum 1. Every continuation scale is still identical.

Run `python3 -B witness.py`. For p=3 the counts come from exact_walk. For other p the installed ternary walk interface lacks p-entry rows, so SAMcalc circulant_matvec composes integer counts at scale zero. A separate Python forecast computes the binomial moments and compares the direct divisibility, order and checksum. At (p,a)=(2,4),(3,3),(5,2),(7,2), 120 seeded cases each matched. The three nine-site rows in witness.log give input, scale, order, leading unit, checksum sites with weights, and normalized counts.

## THREE-44 — Programming every admissible final digit in one storage class

Take m=3q a power of three, q≤r<m. Prescribe any ternary vector on the m sites whose polynomial mod 3 has exact order r at z=1. **Every such prescription can be realized, with one common list length and one common storage summary for this r.** Every row is a level-zero double. In particular none of the storage probes can distinguish the prescribed patterns. With N=m−r, any length D congruent to r modulo 4q and at least max(r,1+(m−1)(N−1)) suffices. The digit at a site means its normalized integer numerator modulo three, with residue two representing a negative balanced trit at the final place.

Here is the argument, starting with two step types. Put y=z−1, P₀=2+z=3+y. Substitute for a P₀ row the polynomial P=1+z^a+z^b with a≡1,b≡0 mod 3. Its integer polynomial U=(P−3)/y has constant 1 modulo three. On the normalized final vector this substitution acts by multiplication by U modulo three. Indeed write the other rows' product as W in the cyclic ring. With w=(D−r)/(2q) we have

    PW/3^w = U P₀W/3^w + (1−U) W/3^(w−1).

For w=0 the second term vanishes modulo three. For w>0 and r>q the remaining rows still have content w by THREE-39. At r=q their content is w−1 and their normalized polynomial is a multiple of y^(m−1) modulo y^m. Multiplication by 1−U kills it. This last case is why simply cancelling a power of y would have been insufficient.

By THREE-45 below, these U together with z generate every unit with constant one modulo y^N. Translation by any power of z is free by shifting all entries of a single row. Choose the first double to have jump +1 or −1 so the leading coefficient agrees with the prescription (w is even). Start all remaining rows at P₀. Dividing the target and initial polynomials by y^r gives two length-N units with identical leading constant. Their ratio is a principal unit. A generating subset of at most N−1 substitutions and translations suffices by keeping generators only when the generated subgroup grows, each time by a factor at least three in a group of size 3^(N−1). Each has exponent dividing m by the characteristic-three power rule. Thus at most (m−1)(N−1) row replacements suffice. Unused rows stay at P₀. All rows contribute weight one, giving the same S_j=(2·3^j−1)D at every level.

## THREE-45 — A spanning lemma for the substitutions

We show that z and the U of THREE-44 generate the principal units of the ring F₃[y]/y^N for N≤2m/3. Work first in formal series and truncate at the end. The map U↦yU′/U turns products into sums. We will span every coordinate of positive degree not divisible by three in this logarithmic derivative. This suffices: a principal unit with all those coordinates zero through degree N−1 is a cube. Indeed if U has any nonzero coefficient in a degree not divisible by three, the first such degree is also the first nonzero degree of yU′/U. Otherwise take the cube root by dividing degrees by three. If a subgroup surjects modulo cubes, repeat on the remaining cube root until the residual power is one.

Write u=y³, Z=1+u, A_s=(Z^s−1)/u, W=A_s+A_t for arbitrary integer indices s,t, and H=1+u²W³. With a=1+3i,b=3j the derivative yU′/U is

    1/(1+y²W) − 1,    s=j−i, t=−i.

Indeed U=(1+z^a+z^b)/y over F₃ and the numerator derivative is Z^i. Reducing exponents modulo m affects no required degree, since z^m=1+y^m. Expanding the inverse by the cube rule, the nonmultiple-of-three coordinates are exactly those of

    −y² W/H + y⁴ W²/H.

They omit only degree one, supplied by z. It remains to show that the pairs (W/H,W²/H) span both series coordinates to arbitrary finite precision over F₃.

**Auxiliary spaces.** Write F=Z^s/H and B=Z^(s+t)/H. For L=1,3,9,… the following spans hold modulo u^L as s,t vary.

1. B spans the full scalar space.
2. (F,WF) spans the full pair space.

At L=1 these are immediate from W(0)=s+t. To lift from L to 3L, increasing s or t by L adds u^(L−1)Z^s or u^(L−1)Z^t to W. Either change adds u^(3L−1) to H modulo u^(3L), hence subtracts u^(3L−1) from its inverse. Write Δ_s,Δ_t for forward differences with this increment. Then

    Δ_s B = u^L B − u^(3L−1),     Δ_s² B = u^(2L) B    mod u^(3L).

The two differences supply the next two blocks successively by the lower-precision span. For pairs,

    Δ_t (F,WF) = (−u^(3L−1), u^(L−1) B − (W(0)+[L=1])u^(3L−1)) mod u^(3L).

Use scalar combinations of B equal to u^j modulo u^(3L) for 1≤j≤2L. The coefficients sum to zero by the constant term. The correction in the second component depends only on the coefficient of u, since B′(0)=s+t. Thus every pure second-coordinate monomial of degrees L through 3L−1 is obtained, including the last one before correcting the first one. Next (Δ_s−Δ_t)(F,WF) has first component u^L F modulo u^(3L), with second component divisible by u^L. The latter follows from Z^s−Z^t divisible by u. The first components F span modulo u^L by induction and also modulo u^(2L) since Δ_s F=u^L F−u^(3L−1). Remove the already available second components to finish the pair lift.

**Main span.** Induct from precision L−1 to 3L−1, starting at zero. The denominator changes disappear at this precision. Thus

    Δ_s (W/H,W²/H)
      = u^(L−1)(F,2WF) + (0,u^(2L−2) Z^(2s)/H),
    Δ_t Δ_s (W/H,W²/H)
      = (0,2u^(2L−2) B)    mod u^(3L−1).

By the scalar span all second-coordinate errors in the first formula can be removed, since only L+1 coefficients are needed. By the pair span at precision 3L the remaining terms fill both coordinates from degree L−1 through 3L−2. This completes the induction and the substitution lemma.

### THREE-46 — Finite rank clue and constructive replay

The independent residue-field exploration in units.py and thin.py looked at derivative pivots below degree 2m/3 for m=9,27,81,243. Only degree one was absent, even when restricting b to 0,3,6. The lemma above uses unrestricted b. THREE-58 below proves that the first two suffice. The exploratory cases are in units.log and thin.log.

Run `python3 -B realize.py` for the constructive version. The code uses SAMcalc convolve at integer scale for truncated products and exact_walk for the starting and resulting tables. The Python layer manages residues, pivot elimination and the row inventory. In increasing degree it uses a unit with first nonconstant term at that degree to correct the requested coefficient while leaving the previous ones fixed. The count vectors of substitutions are reduced modulo m.

Every one of the 8 target vectors on three sites and 728 on nine sites with r≥q was recovered, as were five seeded vectors for each r=9,…,26 on 27 sites. At each fixed m,r the summaries agreed. Here is the nine-site example from realize.log. To produce final residues (2,1,0,0,2,0,1,0,0), use one (5,5,6), four (0,1,3), two (0,1,6) and 44 (0,0,1) rows. The construction has 51 rows, order three and common scale 43. The length bound is sufficient. The shortest programming length remains open.

## THREE-47 — Even adaptive nonlinear last-digit readers need the checksum size

For m=3q and q≤r<m, restrict attention to the common storage class of THREE-44. A query now returns one site's normalized numerator **modulo three only**. Exact recovery of the leading unit needs ∏(3−r_i) site readings in the worst case, even with arbitrary deterministic adaptive choice of sites and decoding. THREE-42 attains it. For the lower bound answer zero at every queried site. As long as fewer sites were asked, the joint evaluation map on the ideal (z−1)^r has a kernel vector of exact order r. Otherwise the leading-coefficient functional vanishes on the kernel and factors linearly through those evaluations, contradicting THREE-42. The vector and its negative are both realizable by THREE-44 with the same summary and give opposite signs. Thus the transcript remains ambiguous. This applies even to finding one full-scale site among the sites read.

A further consequence is an exact code interpretation. The full set of normalized final residue vectors in this class is the union of the two affine slices of the ideal at leading values ±1. Differences between opposite signs run over every exact-order-r vector by taking suitable scalar multiples. Hence the minimum Hamming distance between opposite signs is precisely ∏(r_i+1) by THREE-40. With all sites available, e arbitrary substitutions and s marked erasures admit guaranteed sign recovery exactly when 2e+s<∏(r_i+1). For sufficiency compare against both slices. For necessity erase up to s of the differing coordinates of a closest pair and split the remaining disagreements between the two possible corruptions.

## THREE-48 — A linear number of rows instead of a quadratic allowance

For the same target class as THREE-44, permit a fixed inventory of doubles at different levels. One common summary still suffices for every target at that order. Put m=3^a, q=m/3, N=m−r with q≤r<m. The following inventory uses at most

    1 + 2(N−1−ceil(log₃ N)) + 2a

rows. It is a different summary from the all-level-zero implementation.

At b=3^j<N let n_b=ceil(N/b). The number of positive degrees below n_b not divisible by three is k_b=n_b−ceil(n_b/3). By THREE-45 choose k_b derivative generators modulo degree n_b including translation. Reserve two rows of type (0,0,b) for each nontranslation generator. Reserve one additional unit double for the sign. The k_b telescope to N−1. Let D₀ be the total weight of these rows. Choose the smallest D≥max(r,D₀) congruent to r modulo 2q. The gap D−D₀ is less than m, so fill it by at most 2a more doubles according to its ternary digits. Set the sign row using (−1)^w from THREE-39, w=(D−r)/(2q).

To steer a level-b slot, substitute z^b for z in the replacement identity of THREE-44. Then U(z^b)−1 is divisible by y^b modulo three. If w>0, removing weight b either leaves content w or drops it by one. In the latter case the remaining order is r−b+2q≥m−b, so the extra product still vanishes. For w=0 the factor three suffices directly. Thus the replacement multiplies the normalized unit by U(y^b) in y-coordinates.

Divide the target tail by the initial tail. Solve the derivative coordinates of this ratio at b=1 in the chosen basis using coefficients zero, one or two. Divide out that product. The residual series has only degrees divisible by three, hence is a cube and its cube root has length ceil(N/3). Apply the same operation at b=3, and iterate. Translation terms combine into a single shift of the reserved sign row. No target changes the number of rows at any level. The linear bound concerns the emitted list. The present constructor still forms derivative matrices, uses coefficient elimination and computes a baseline walk. For a general family of fixed-length programs of L triples on this ring, counting at most m^(3L) inputs against 2·3^(N−1) targets gives L≥log₃(2·3^(N−1))/(3a). The best general length between these bounds remains open.

### THREE-49 — A padding error and corrected replay

The first version (layer-first.py) took the smallest nonnegative padding congruent to r−D₀ without imposing D≥r. At m=9,r=7,D₀=1 that gave D=1 and the wrong order. The assertion at the leading coefficient stopped the run. Use the full difference r−D₀ when positive. Otherwise take the least nonnegative residue. Run `python3 -B layered.py`. The corrected constructor uses SAMcalc convolve for unit products and exact_walk for the two tables. Finite-field series division and derivative elimination are not operations on ternary intervals, so the script handles these symbolically over F₃.

All 8 and 728 small targets passed, plus four per order on 27 sites and four chosen orders each on 81 and 243 sites. For the nine-site target in THREE-46 a new program uses just nine rows, one (0,4,0), one (0,1,3), six (0,0,1) and one (6,6,5). At 27 sites and order nine the replay uses 31 rows versus 477 for the earlier inventory. See layered.log for counts and layer-first.log for the failed attempt.

## THREE-50 — Exact shortest common programs on nine sites

A finite design problem differs from minimizing one target's length. For a fixed order r, choose a **single summary and length** covering every requested exact-order vector. Allow any triple, including complete and deterministic rows. At m=9 the minima are as follows. Order here always refers to the full normalized nine-vector, including any lifted copies.

| r | targets | least length | one winning summary, low to high |
|---|---:|---:|---|
| 3 | 486 | 5 | covered, 21 |
| 4 | 162 | 3 | covered, 14 |
| 5 | 54 | 2 | covered, 7 |
| 6 | 18 | 3 | covered, 12 |
| 7 | 6 | 2 | 1, covered |
| 8 | 2 | 3 | 2, covered |

Run `python3 -B small_inventory.py`. Each row can be independently translated, moving the endpoint distribution by the sum of translations. Permuting entries or rows leaves it unchanged. Therefore take all sorted triples with repetition, canonicalize by translating each of the three entries to zero in turn and taking the lexicographically least sorted result, and enumerate multisets of these representatives. Add all nine cyclic shifts of each output back into its summary class. A nonempty list allows any such shift. Order zero of the empty walk cannot affect the table. SAMcalc exact_walk supplies every distribution. The number of exact-order targets is 2·3^(8−r) by free coefficients above the leading term. The maximal class sizes at shorter lengths in small_inventory.log certify the minima. At length four the best order-three class has 432 targets.

For the example in THREE-46 run `python3 -B five.py`. A five-row program in the universal class is

    (7,7,8), (0,0,2), (0,0,3), (0,1,5), (0,2,4).

The normalized counts are (8,10,9,12,8,9,7,9,9) over 81. Reading modulo three gives the target. Here each zero in the target still carries positive probability, illustrating the difference between an endpoint and its final trit.

### THREE-51 — The excluded-row diagnostic

The earlier inventory-first.py search discarded deterministic and top-covering rows. It found three rows for order seven in the restricted family. Allowing the top split lowers this to two, as a three-site pattern of order one repeated on all three fibers has full order seven. The restricted search also gave a smaller order-three class at length four because a deterministic row can pad a shorter program. The complete enumeration supersedes that search for unrestricted minima. Both logs are retained.

### THREE-52 — What a single level can do

Restrict now to r level-zero doubles with r<m. Then no reduction by p is necessary, and the normalized polynomial has exact order r. At m=9 the reachable counts for r=1 through 8 are 108,486,432,162,54,18,6,2. Thus every target is reachable from order four onward in this family, while order three is short by 54. Run `python3 -B short.py` for the counts, support distributions and one missing vector at each incomplete order.

## THREE-53 — Seven steps program every order-seven vector on 27 sites

On 27 sites, using exactly r level-zero doubles for order r with 1≤r<27, reachability of every target holds **if and only if r≥7**. In particular the complete interval starts below the sufficient threshold q=9 in THREE-44. This is a finite result with a compressed exact enumeration.

Divide the polynomial of each double row modulo three by y. The remaining signed units multiply modulo y^N where N=m−r. Translations act by powers of 1+y, which can be applied freely to any nonempty program. Every unit is uniquely a sign times

    ∏_(1≤i<N) (1+y^i)^d_i,    0≤d_i≤2.

Read factors by increasing degree, dividing out the first remaining coefficient. Since cubing moves i to 3i, the digits at i,3i,9i,… form a cyclic coordinate for each i not divisible by three. Drop the coordinate starting at i=1 for translation. Keep the sign as a coordinate modulo two. Enumerate these products by a bit per coordinate tuple. Multiplication by a row translates each cyclic coordinate, implemented by two complementary masked shifts for that coordinate. Starting from the identity bit, take the union of all row translates for each new factor. The identity row unit (0,0,1) permits padding.

Run `python3 -B diameter.py` then `python3 -B frontier.py`. The 90 distinct row classes on 27 sites come from listing (0,b,c) with b divisible by three and c not divisible by three. This is exhaustive by translating one of the two entries in the repeated residue class to zero. SAMcalc exact_walk supplies each row, and SAMcalc convolve checks every ordered pair against coordinate addition before the Python bitset enumeration. At N=20 the counts after zero through seven steps are

    1, 90, 3969, 114216, 2347866, 29776356, 84459927, 86093442.

The last fills the quotient of size 2·3^19/27. Padding and truncating gives every r≥7. If some r≤6 filled its own quotient, padding to six and projecting to length 20 would fill this one, contrary to the count. Earlier lengths 18,19 also filled after seven steps. At m=9,N=6 the counts 1,12,36,48,54 explain the threshold in THREE-52. This method uses memory exponential in the retained length despite the translation reduction.

## THREE-54 — Read a damaged program in linear arithmetic work

The programming result makes a useful readout problem exact. For q≤r<m use a class from THREE-44 or THREE-48 covering every vector of exact order r. At site x supply three nonnegative weights for last digits 0,1,2. The joint weight of a word is the product of its site weights. For each leading value 0,1,2 we can sum the weights of every word of order at least r with that coefficient in O(m) scalar operations. This includes product likelihoods under independent site errors with uniform prior on admissible words. The leading-zero output is auxiliary.

At r=tq+s group sites x,x+q,x+2q. For each output digit j sum the products of the three corresponding weights over triples whose binomial moments below t vanish and whose t-th moment equals j. This gives three new weights per fiber. Recurse on s. The block argument in THREE-40 proves that each local choice is independent once the moment vector is given. The work is a geometric series of constant-sized updates. For minimum Hamming cost, replace product by addition and sum by minimum. The cost bound counts scalar operations. Exact integer weights can grow with m.

Run `python3 -B readout.py` and `python3 -B fault.py`. SAMcalc balanced_product and balanced_sum evaluate likelihoods at scale zero. The order-three example (distance two) in readout.log has a single corruption giving tied costs and likelihoods, a useful boundary. For order four with target (1,2,0,2,1,0,0,0,0) the latter script checks every ordered pair of distinct erased and corrupted sites and both nonzero error values. All 144 cases identify the sign. For (1,2,0,2,1,0,0,missing,2), the three costs are (2,1,2). With weights 8 for a match and 1 otherwise, missing site neutral, the likelihood sums are (783290,2536020,783290).

## THREE-55 — Same distance, opposite reliability

For erasures alone, a fiber reveals its t-th moment precisely when at least 3−t of its entries are visible. The first t moment constraints solve for at most t missing coordinates by the Vandermonde argument. If more are missing, the free variation covers every t-th moment. Therefore each fiber passes either a known digit or a completely free one to the next level. At the root a free digit permits both signs.

For independent equal reveal probability p, process the digits of r most significant first, replacing p by

    0: p³,      1: 3p²−2p³,      2: 1−(1−p)³.

More generally readout.py computes the exact numbers of successful reveal subsets at each cardinality. Start with failure and success polynomials 1,z. At a digit t convolve three copies and send the binomial terms with at least 3−t successful children to success and all others to failure. SAMcalc polynomial_square and convolve implement those products.

**Digit sorting holds for every exchangeable reveal law.** For an adjacent pair i<j compare the number of successful subsets at each revealed size after swapping to j,i. The positive changes on nine leaves are

| pair | revealed sizes | gains at those sizes |
|---|---|---|
| 0,1 | 6,7 | 24,18 |
| 0,2 | 3,4,5,6 | 24,63,63,24 |
| 1,2 | 2,3 | 18,24 |

All other changes vanish. These small polynomials are in readout.log and follow by the displayed threshold rule. To insert any earlier subtree, replace a size-k count by its product with S^k F^(9−k), where S,F are the earlier success and failure polynomials. The total S+F is unchanged and all gains remain coefficientwise nonnegative. Subsequent threshold operations preserve this order by replacing one child at a time. The increase is its success gain times the nonnegative polynomial where the other children are exactly one success short. Descending digits thus maximize reliability and ascending digits minimize it for equal digit multisets in the abstract moment problem. When using only the programmable range one must keep the first digit nonzero.

For an example staying in range take a leading one and then b twos followed by b zeros, or a leading one and the opposite order of those blocks. Both have distance 2·3^b and minimum checksum size 2·3^b. With independent half visibility and n=3^b their success probabilities are

    (1−2^(−n))^n    and    1−(1−2^(−n))^n.

At b=2 these are approximately 0.982559 and 0.017441. At b=3 the smaller probability is about 0.000000201166. Exact subset counts through 2187 sites appear in readout.log.

## THREE-56 — Retaining the rare probability without subtraction

The first implementation in huge-first.py formed the exact rational power at n=59049. That would materialize a denominator with n²+1 bits before rounding. The process was interrupted, with no completed numeric record from that command. The fixed-grid power in fault.py avoids that expansion but 16 decimal places display a zero lower endpoint for the minority at b=4 and above. A separate equal-scale test in rare.py uses ScaledTernaryBall at 256 trits. Direct subtraction contains zero for b=10,20,40,80.

Instead carry the pair p,q of success and failure. At digit zero update to p³ and q(q²+3pq+3p²). At two interchange the roles. At one use p²(p+3q) and q²(q+3p). Every update is a sum of positive quantities. The pair method uses O(b) scaled operations. Run `python3 -B rare.py`. At b=80 it gives the failure probability of the sorted design in

    [3.432488659403747092, 3.432488659403747093] × 10^(−44494891277698689441791964324346237228).

The benefit is measurable at the same 256 trits. The second probability and separate exponents carry information the subtraction loses. This example uses the threshold law directly. No site table or list of that astronomical length was generated.

### THREE-57 — Independent native logarithm check

Let x=n2^(−n). The union bound and its two-term inclusion-exclusion correction give x(1−x/2)≤failure≤x. Since −log(1−x/2)≤x for 0≤x≤1 and x<10^(−120) at b=80, the true log lies within [log x−10^(−120),log x]. Duck 2.3.5 core 0.11.3 GEN5_LOG_EXPRESSION recorded the two exact atoms of 80 log 3−3^80 log 2 without expanding the powers. A separate GEN5_LOG_EVALUATE request supplied the numerical interval at 512 bits. Both ordinary tasks completed without control_outcome. The respective output statuses were EXACT_LOG_EXPRESSION and CERTIFIED_LOG_EVALUATION. The first status concerns a formal expression only. The second encloses the reference log x. Offline `python3 -B compare_rare.py` uses THREE_RARE80_EVAL.json and confirms that the corrected reference bracket lies inside the log interval of the SAMcalc pair result. The exact widths are in compare_rare.log. The live sequence used `./native submit rare-task.json`, `./native submit rare-eval.json`, `./native returns` and `./native show KEY --full` for THREE_RARE80 and THREE_RARE80_EVAL, with full JSON retained separately.

## THREE-58 — Two choices suffice for the second steering jump

The preliminary question in THREE-46 has a stronger answer. In THREE-45 allow only

    (0,1+3i,0) or (0,1+3i,3),   0≤i<m/3,

with indices reduced modulo m. Together with translation these generate all principal units through precision N≤m−1. For m≥27 even at N=2m/3 one fixed third entry in this format cannot suffice. Indeed the noncube quotient has dimension N−1−floor((N−1)/3), exceeding m/3+1. Here the restriction concerns the steering rows. THREE-48 still uses the sign row, fixed padding and dilation by powers of three.

### Proof by lifting two families of coefficient vectors

Use u,Z of THREE-45. Write L=3^k. The available pairs now have

    Y=(1−ju)Z^t,   j=0,1,   0≤t<L,
    W=(1−Y)/u,   H=1+u²W³.

These are exactly the earlier W with s=t+j. We establish two claims for all L≥3 of this form over F₃. Subscripts on a series denote coefficients.

* Pairs (F,G)=(Y/H,YW/H) have independent columns on taking F₀,…,F_L and G₀,…,G_(L−1) subject only to F₁=−G₀. That is, all 2L column vectors form a basis of this hyperplane. On combinations with F below degree L and G below degree L−1 zero, the two extra coefficients satisfy G_L=G_(L−1) and F_(L+1)=F_L+G_(L−1).
* Pairs (X,V)=(W/H,W²/H) span arbitrary values below degree L−1 in both series, together with one arbitrary extra coordinate X_L−V_(L−1).

The base L=3 is a six-column elimination. For reproducibility, take j=0 then 1, in each case t=0,1,2. Form W by subtracting Y from one and dropping degree zero. Through degree four multiply each numerator by 1−u²W(0)³+u⁴W(0)^6. In alternating F,G order starting at index zero the pivots are 0,1,3,4,5,6. The pivot rows 5 and 6 have tails at indices 5 through 9 equal to (1,0,1,1,2) and (0,1,0,1,2). The second claim has all five pivots using columns of coordinates X₀,V₀,X₁,V₁,X₃−V₂. See thinbase.log and thinrank5.log.

Let Δ increase t by L and subtract the old value. The three copies at the next size can equivalently be combined as unshifted, Δ and Δ² columns. In each copy the input combination of 2L columns can be chosen independently. Under the shift Y becomes (1+u^L)Y and W becomes W−u^(L−1)Y. The denominator change starts at degree 3L−1. Put B=F−uG=Y²/H. Direct expansion gives

    ΔF = u^L F,
    ΔG = −u^(L−1)F − u^(2L−1)F − u^L G + u^(2L)G

modulo u^(3L−1). For the second difference,

    Δ²F = u^(2L) F,
    Δ²G = u^(2L) G − u^(3L−1)B

through degrees 3L+1 for F and 3L for G. Indeed the first denominator correction cancels in a second difference up to a cross term of degree at least 4L−1 for F or 4L−2 for G.

To check the first claim at 3L, let an output pair vanish below degrees 3L and 3L−1 respectively. Write (f,g),(p,s),(v,w) for the three input combinations in the unshifted, first and second differences. The low coefficients force f below L and g below L−1 to vanish. Degrees L of the first series and L−1 of the second give f_L+p₀=0 and g_(L−1)−p₀=0. Degree L of the second gives g_L−p₁−s₀=g_L=0. By the two extra identities at L this kills the first input.

Now p below L and s below L−1 vanish. Degrees 2L and 2L−1 give p_L+v₀=0 and p_L+s_(L−1)=0. Thus p_(L+1)=0 by the extra identity. Degree 2L+1 of the first series gives v₁=0, so w₀=0. Degree 2L of the second gives −p_(L+1)−s_L+w₀=0 and hence s_(L−1)=0. This kills the second input. Only Δ² remains. Its low vanishing gives v below L and w below L−1 zero. The two output coefficients still free are v_L,w_(L−1). Their extra identities transfer directly by the Δ² formulas since B₀=B₁=0 on this last combination. This proves both independence and the extra identities at 3L.

For the second claim use only Δ and Δ² initially. Divide the outputs by u^(L−1) and work modulo u^(2L). In terms of input pairs (f,g) and (p,s) of the first kind, the two resulting series are

    −f−u^L p,
    g+u^(L−1)f−u^L g−u^(L−1)p−u^L s+u^(2L−1)p.

These formulas follow by squaring the shifted W. They exhibit one relation: the coefficient of degree one in the first output equals the constant in the second. To see this is the only relation, set both outputs to zero. Then f below L and g below L−1 vanish, f_L+p₀=0, g_(L−1)−p₀=0 and g_L−p₁−s₀=g_L=0. The first claim kills (f,g). What remains is p below L and s below L−1 zero with p_L+s_(L−1)=0, a one-dimensional kernel. Thus the two differences span the full high block except for the one relation. The unshifted second claim at L supplies precisely the missing X_L−V_(L−1) and both low blocks.

Finally take that last kernel with s_(L−1)=1. In the unscaled Δ² output the next coefficients are X_(3L)=−p_(L+1)=0 and V_(3L−1)=−p_(L+1)−s_L+B₁=−1, where B=p−us. This follows by keeping the next coefficient in the squared shift. Denominator cross terms begin at 4L−2. Thus the additional coordinate at 3L can also be set freely, completing induction.

At L=m/3 the second claim spans all needed nonmultiple-of-three logarithmic derivative coordinates other than degree one up to m−2 by the formula in THREE-45. Translation supplies degree one. The m=3 case requires only translation. This proves the two-choice assertion.

### THREE-59 — Finite rank diagnostics and synthesis

The independent twofamilies.py test found only degree one absent at m=9,27,81,243 before translation. To locate the boundary relation, thinrank.py measures the first pair to equal lengths, thinrank2.py the second. The missing pivot indices were 2 and 2L−1 respectively. thinrank3.py extends the first coordinate list and thinrank4.py records the two trailing pivot rows. thinrank5.py confirms the additional second-pair coordinate for L=3,9,27,81. These elimination experiments motivated the extra coefficients in the proof. The restricted constructor `python3 -B thinbuild.py` then recovered the same target suite as THREE-49 with the same row counts. The only change to the constructor is the range of the third jump in its basis search.

## THREE-61 — Writing several trits per site

Fix m=3q=3^a with a≥2, e=2q, q≤r<m, and a requested number k≥1 of final trits. The following finite alphabet of instructions writes **every** residue vector v modulo 3^k satisfying

1. v_i+v_(i+q)+v_(i+2q)=0 modulo 3^k for 0≤i<q.
2. The mod-three vector has exact order r at z=1.

All targets at fixed (m,r,k) can use the same number D of level-zero double rows, hence the same storage answers under every continuation. The programmed values are the normalized numerators, read at their least common scale and reduced modulo 3^k. The constraints are also necessary within this long-list class. At k=1 the first is automatic from the second. At k>1 it states that the extra trits in each fiber can be assigned independently at two sites, with the third determined. Thus the class has exactly

    2 · 3^(m−r−1+2q(k−1))

possible messages. For example on nine sites at order three and k=2 there are 354294. The seed example in layers.log writes (4,7,3,7,6,3,7,5,3) with 237 rows at fractional scale 198.

### Why only these constraints remain

Take D=r+ew with w≥k. By THREE-39 the scale is K=D−w and the last trit has order r. Fold the integer counts onto q sites. All D rows still split at level zero into two classes. Their folded content is floor((3D−q)/(2q))≥3w+1, so after removing the original 3^w each folded sum is divisible by 3^(2w+1).

Work over the 3-adic integers. Let ζ be a primitive m-th root of unity, π=ζ−1 and O=Z₃[ζ]. Use valuation v_π(π)=1. The polynomial 1+z^q+z^(2q) shifted by z=1+y is Eisenstein at three, since it reduces to y^e and has constant three. Thus O has uniformizer π, residue field F₃ and v_π(3)=e. Concretely, in the power basis through degree e−1 the least of e v₃(c_i)+i gives the valuation because the residues of those weights are distinct. Also 3/π^e reduces to −1. These facts follow directly from the shifted equation, which writes π^e as three times a unit.

Choose a lift of the target with each fiber sum exactly zero, adjusting the first entry per fiber. The polynomial is divisible by z^q−1 with quotient of degree below e. Evaluation at ζ identifies these lifts with π^q O since v_π(ζ^q−1)=q. Two such lifts agree modulo 3^k coefficientwise exactly when their evaluations agree modulo π^(ek+q). The target evaluation has valuation r: its terms below degree q in y vanish and any term below r divisible by three has weight at least e+q=m. The actual programmed numerator can be treated the same way because correcting its fiber sums to exact zero changes evaluation by a multiple of 3^(2w+1), negligible at the stated precision.

Consequently it suffices to multiply the baseline evaluation by an arbitrary unit of residue one modulo π^(ek+q−r), after setting its leading sign. THREE-62 supplies generators through precision ek. The implementation computes over a finite polynomial quotient, with no infinite-precision computations.

## THREE-62 — A local unit basis from triple rows

The required units arise from three operations on level-zero doubles. They are listed here before the proof so the construction can be used independently. Translation gives ζ. For b=4^i modulo m, 0≤i<q, allowed ratios include

    (2+ζ^(4b))/(2+ζ^b),
    (1+ζ^c+ζ^(dc))/(2+ζ^c),   c=±b,   d=3 or q.

Each ratio is numerator of a replacement row divided by numerator of its original row. Both have valuation one and the same leading residue. We show these units generate every finite quotient of 1+πO.

### Reducing to the small field

Put ω=ζ^q, E=Q₃(ζ), F=Q₃(ω). The automorphism σ sending ζ to ζ^4 generates the order-q group over F since v₃(4^(3^j)−1)=j+1 by cubing. The displayed subgroup is stable under σ. Write U=1+πO and N for norm to F. First we show that its norm image contains generators for N(U) in every finite precision.

Every unit in O has rational norm congruent to one modulo 3^a. Here is an elementary proof. Represent the unit by a monic integer polynomial g evaluated at ζ, initially for integral polynomial coefficients, adding a monic multiple of the cyclotomic polynomial to make g monic. Approximation gives the 3-adic case. Write R_n=∏_{ξ^n=1}g(ξ). These products for n=m,q are units since g(1) is a unit modulo three. For odd n, R_n is det(I−C^n) for the companion matrix C of g. Expanding by exterior powers gives an alternating sum of traces of powers of integer matrices. For any such matrix, tr(C^m)≡tr(C^q) mod m. Group the closed index words by cyclic rotation. An orbit of least period d dividing q and weight c per period contributes d(c^(m/d)−c^(q/d)) to the difference, divisible by m by Fermat's congruence and successive cubing. Full-period orbits already contribute multiples of m. Therefore R_m/R_q≡1 mod m, proving the norm assertion.

For x=N(u) the residue is one and x times its conjugate belongs to 1+3^a Z₃. Conversely the subgroup of such x in F is generated to all finite precisions by the following three directions.

* The cube roots of unity account for the quotient of principal units by 1+3Z₃[ω], since ω−1 has valuation one in F.
* The real units in 1+3^a Z₃ are generated by any element differing from one with exact 3-adic valuation a.
* In 1+3Z₃[ω] the norm-one units are generated by any element whose logarithm is a unit multiple over Z₃ of 3(ω−ω²).

For the last two facts, the convergent logarithm and exponential series are inverse homomorphisms on 1+3Z₃[ω] and 3Z₃[ω]. The series converge by the valuations of their factorials and denominators, and the formal identities pass to the limit. Taking half the trace of the logarithm gives the real part. The trace-zero part lies in 3(ω−ω²)Z₃. Integer multiples approximate all 3-adic scalar multiples. This also explains why the rational norm congruence suffices for these three directions.

### Three norm computations

Translation has norm ω. For d=q and c=1 the numerator is ζ−ω², whose norm is ω−1. The denominator has norm 2^q+ω. Put δ=2^q+1. Then v₃(δ)=a by successive cubing starting at 2+1. Multiplying the norm ratio by its conjugate gives

    3/(3−3δ+δ²).

Its distance from one has valuation a. Both conjugate ratios occur in the list.

For d=3,c=1 take the roots α,β,γ of X³+X+1. Modulo three the polynomial factors into X−1 and the irreducible X²+X+2 with simple roots. Lift the simple roots digit by digit in the unramified quadratic extension (the derivative is a unit). The root α near one equals −2 modulo nine since the polynomial at −2 equals −9. Thus α^q≡(−2)^q modulo 27. The other two roots modulo three have product −1 and trace −1. Lift those residue roots to eighth roots of unity by the same simple-root procedure. Their q-th powers modulo nine agree with the q-th powers of β,γ by cubing. The lifts are interchanged by cubing, have product −1, and the square of their sum is −2 since their squares are opposites. Their sum is therefore 5 modulo nine, the root reducing to −1. In particular

    N((1+ζ+ζ³)/(2+ζ))
      = (ω−α^q)(ω−β^q)(ω−γ^q)/(ω+2^q)
      ≡ ω²−5ω−1 ≡ 1−6(ω−1) mod 9.

The first numerator factor divided by the denominator is one modulo nine because the difference is divisible by 27 and the denominator has F-uniformizer valuation one. Dividing this norm by its conjugate gives a norm-one unit whose logarithm is −6(ω−ω²) modulo nine, a primitive trace-zero direction. Thus the norm images generate the required subgroup. Coincident d=3 and d=q at m=9 cause no difficulty because both product and quotient with the conjugate are available.

### From norms to the full unit group

Take the closure G of the generated subgroup. It is compact and its norm image is closed. The preceding argument gives N(G)=N(U). If x has norm one, write x=σ(y)/y with y in E nonzero. For completeness, a nonzero solution is obtained by summing c_j σ^j(t) for j=0,…,q−1 with c₀=1 and c_j=σ(c_(j−1))/x. The norm condition closes the cycle. Some t gives a nonzero sum by independence of the distinct embeddings, or simply by the Vandermonde matrix on 1,ζ,…,ζ^(q−1). Factor y as a power of the uniformizer 2+ζ times a sign times a principal unit. The uniformizer ratio is the first listed ratio. Hence U=G·(σ−1)U in multiplicative notation.

On any finite principal-unit quotient modulo G and a chosen precision, σ−1 is therefore surjective. This finite abelian 3-group must be trivial: modulo cubes the operator has q-th power zero in characteristic three because σ^q=1. Surjectivity would force the quotient modulo cubes to vanish, and iteration of cubing kills every element of a finite 3-group. This proves the generator claim.

### THREE-63 — Finite construction and tests

Every principal unit raised to M=m·3^(k−1) is one modulo π^(ek). Indeed cubing a unit of depth s raises depth to at least min(3s,e+s). Reserve M−1 copies of the denominator row of every listed ratio except translation, add a sign row, and pad with unit doubles until D≡r modulo e and w≥k. The sign row adjusts the leading coefficient without changing the split profile. An exponent modulo M for each ratio specifies how many copies to replace. Shift the sign row for translation. This gives a sufficient row budget O(m²3^k+mk). Compact row counts can represent repetitions.

Run `python3 -B layers.py`. The code multiplies in the cyclotomic quotient by SAMcalc convolve, reducing the two high blocks with 1+z^q+z^(2q)=0. For division by 2+z^b it uses the finite geometric numerator and denominator 2^m+1. SAMcalc circulant_matvec forms the numerator. After reducing it, common factors of three cancel, leaving ordinary division by a unit at finite precision. The ring and pivot bookkeeping use integer arithmetic because the menu does not include this typed cyclotomic quotient. Work modulo 3^(k+1) is sufficient. Repeated leading cancellation between generators keeps one pivot at each depth and inserts the cube of each new pivot to continue the filtration. The code asserts every required depth is present, then adjusts the target from shallow to deep and verifies actual counts using exact_walk.

The 21 examples in layers.log cover all six orders 3–8 on nine sites at k=2,3,4 and orders 9,17,26 on 27 sites at k=2. The returned pivot counts were 11,17,23,35 respectively. These examples establish feasible sizes for the current implementation. Minimizing the number of rows for multi-trit programming remains open.

## THREE-64 — Two guard trits suffice at any length

Now take **any** list of uniform integer triples on a cyclic ternary ring. Suppose the desired answer is the least final scale K and the last k≥1 trits of every normalized numerator. If a row repeats n times, binary powering needs only logarithmically many convolutions. More surprisingly, **every stored intermediate coefficient can be reduced modulo 3^(k+2), independently of the length and the shape of the product tree**.

Strip complete top levels and deterministic shifts as in THREE-39. If uniform, return its scale and the repeated numerator one. Otherwise on the reduced m=3q sites use e=2q. Store for each subtree its D and normalized counts modulo 3^(k+2). To merge children, cyclically convolve the vectors of residues as integers and divide by

    3^[w(D₁+D₂)−w(D₁)−w(D₂)],    w(D)=max(0,floor((D−q)/e)).

The exponent lies in {0,1,2} by adding the reduced orders r₁,r₂<m. Reduce modulo 3^(k+2) again. Restore the deterministic shift, and repeat the vector at each lifted fiber after taking residues modulo 3^k.

To justify repeated rounding, use the minimum weight of THREE-39, with zero polynomial of infinite weight. Multiplication cannot lower the sum of weights, even under cyclic reduction. At each node the true normalized vector has weight r. Maintain that its error has weight at least

    r+C,    C=e(k+2)−(m−1)=ek+q+1.

This holds at a leaf. The two linear error products and their cross term have weight at least r₁+r₂+C, so the new division is exact even for the approximated product: after subtracting e times its exponent the remaining weight would be at least r+C, and any term in degrees <m with that weight has coefficients divisible by 3^k. More explicitly a coefficient with valuation <k+exponent would have predivision weight at most e(k+exponent−1)+m−1, strictly too small. Truncating the new coefficients adds error of weight at least e(k+2), preserving the invariant. The constant term and all higher powers are protected because the change of basis z=1+y is integral in both directions.

The two guards are sharp for this particular rule of discarding all higher trits at every node. The working convolution still forms wider integers transiently. Its inputs have k+2 trits and a raw dot product has O(k+log m) trits. Counters and the output scale also require bits growing with the log of the step count. With distinct row counts n_i the number of cyclic products is O(∑log(1+n_i)). No timing extrapolation is needed.

### THREE-65 — One guard fails

Run `python3 -B minimal.py`. For repeats of (0,0,1) on nine sites, binary powering as in guard.py first misses at 15 repeats for each tested k=1,2,3. At k=1 the scale is 13. The exact final digits are (1,1,2,0,1,2,2,1,2). One guard gives (1,0,0,0,0,0,2,0,0). Two match throughout the checked prefixes. In guard.log the first failing inputs for zero and one guards are retained for each tested size where a miss occurred. All 300 seeded cases each at 1,3,9,27,81 sites matched exact_walk with two guards. The script returns one reduced vector and the scale, verifying its repetitions on the original ring.

## THREE-66 — One hundred trits from eleven row counts

The program length in THREE-61 can be enormous even for nine sites. Use a dictionary of multiplicities. The first implementation depth-first.py propagated two extra trits per level of binary multiplication, retiring the actual division loss at each merge. A code inspection identified a one-level underestimate for binary products involving a final accumulator multiply. Its internal precision assertion passed on all retained examples. compressed.py uses the conservative bit length instead of the highest set-bit index for the height. The constant-precision method of THREE-64 then provides an independent replay with lower memory per coefficient.

Run `python3 -B compressed.py` to construct the four JSON programs and `python3 -B guard.py` to check them independently. The seed is 115. The original generation record compressed.log covers 900 small comparisons and the four lists. The second replay guard.log reads the retained JSON, whose row records are [triple,multiplicity]. The largest program, program-100.json, uses 11 distinct rows and

    13915193059764305937984450503671774362956903094021 steps.

Its scale is 11595994216470254948320375419726478635797419245018. The last 100 trits of every numerator matched its target exactly. The site-zero residue modulo 3^100 is 239741666914417383473642586954844334104436452783. The full integers at that scale were never constructed. Program-2, -10 and -40 use the same naming convention with lowercase program. This compiled arithmetic representation avoids simulating individual steps.

## THREE-67 — Exactly which guard digits can ever be seen?

Suppose the observer can demand both scale and last k normalized trits at every site after any continuation. A sharper characterization is possible when all projections are available. First recover the scale summary by THREE-01 and THREE-05. At each uncovered level j project the original walk to m=3q=3^(j+1). Let K be that projected scale, r=2qK−S_j, and write its integer normalized polynomial as ∑v_i y^i with y=z−1, 0≤i<m.

**The complete invariant is the scale summary together with v_i modulo 3^(k+[i<r]) at every uncovered level.** Thus only one additional digit in a prefix of the transformed coefficients needs to be read. Comparing arbitrary future site tables is equivalent to comparing the current table on each projection and the one obtained with extra probe weight m−r there if r>0. Cap higher levels with complete triples to expose the desired projection. Weight m−r is encoded in at most j+2 triples by the ternary probe of THREE-01. The statement here concerns the information content of a family of projected readings. It does not say that naive sitewise one-guard arithmetic suffices.

For necessity the current table gives the k low digits by integral change of basis. Append weight m−r. The merge removes exactly one factor of three and the new unnormalized probe polynomial has exact order m−r modulo three. It has no content to remove by itself. Thus for two tables agreeing modulo 3^k, this query sees their difference divided by 3^k multiplied by y^(m−r) times a unit modulo y^m over F₃. Exactly the coefficients below r survive. This proves necessity, including the equivalence with those probe readings.

For sufficiency it would be enough for the difference polynomial to have weight ≥ek+r as well as be divisible by 3^k. Indeed a continuation of weight t at this highest uncovered level adds at least t and the normalization subtracts e times the extra content. If no extra division occurs, coefficientwise divisibility persists. Otherwise the new order is at least q and the resulting difference has weight ≥ek+q, forcing divisibility by 3^k. Lift repetitions do not change the conclusion.

The stated data give the weight bound immediately if r≤e. When r>e, coefficients at i<r−e could in principle require another digit. To see why this digit is already known, fold to q sites. The scale falls by at least two. For q=1 this follows from the direct scale formula. For q≥3 let w be the stripped content on m sites and c the number of doubles first splitting at this level. Folding makes those c deterministic. The other active rows have total weight D−cq where D=ew+r. On q sites their content is at least max(0,floor((3(D−cq)−q)/(2q))). This weight lower bound from THREE-39 applies even at a covered projected top, since a complete row there has weight at least the new e even with a tied constant. If c≥w+2 the claim follows directly. Otherwise D>(2w+2)q gives c plus this lower bound at least w+2. This proves the scale drop.

The folded normalized vectors agree modulo 3^k by the lower-level readings, repeating as needed across any stripped levels. In the original numerator units they therefore agree modulo 3^(k+2). In the fold y^q is divisible by three, so terms with i≥2q vanish at this precision given their k common digits. Terms q≤i<2q also vanish since they have k+1 common digits. Hence all terms below q in the difference are divisible by 3^(k+2), including the needed prefix. This establishes sufficiency.

**THREE-67a · Earlier sufficient description.** The intermediate handoff (outbox.jsonl line 27) kept a second extra digit for i<r−2q and allowed two additional probes. The fold argument just given makes that extra prefix recoverable from the lower projections. The one-probe statement above supersedes that description. The two guards in THREE-64 still serve a different purpose in local multiplication without consulting those projections.

### THREE-68 — The extra reading is real

On three sites take two (0,0,1) rows and translate by zero or one. Both last-digit tables are (1,1,1) with identical scale behavior. After one further unit double the readings are (0,1,2) and (2,0,1). Run `python3 -B tails.py`. For three-row multisets at m=9,k=1 the summary plus current projected tables gave 1886 classes. Adding the extra digit prefix yielded 3930. Both the two-guard state and the explicit probe readings gave precisely the same partition as the one-extra-digit invariant. At k=2 all three descriptions and the current readings already yielded 7129 classes on this finite set. See tails.log for the three-site census as well.

## THREE-69 — Information released on a schedule

Use the long programs of THREE-61 with m=3q=3^a, a≥2, e=2q, q≤r<m and k≥1. Choose one common length D=r+ew sufficient for k+1 digits and w≥k+1. Use only level-zero doubles. Even if all present tables agree to k final trits per site, **exactly r−q additional trits** can be distinguished in the best case using extra (0,0,1) rows. All future scales agree. At time t≥0 put

    r_t = q + ((r−q+t) mod e).

A single family attains exactly 3^max(0,r−r_t) visible patterns at every t. It reads a prefix of length max(0,r−r_t) of the same message. At t=m−r everything appears. Each step then costs one readable trit until none remain. The amount repeats after e steps.

Here is the proof. As in THREE-61 evaluate at a primitive root ζ with π=ζ−1 and vπ(3)=e. At every time, the q-site fold of the normalized table vanishes modulo 3^(k+1). Indeed the content stripped on q sites is at least floor((3(D+t)−q)/e), exceeding that on m sites by at least 2w. For two such tables equality modulo 3^k therefore means that their difference has valuation ≥ek+q. Each pulse multiplies by π+3, of valuation one. Stripping additional content gives a net change r_t−r in valuation. Thus among initially equal readings only positions ek+q through ek+r−1 can ever make a difference, each with three choices. This proves the upper bound even for multiple observations.

For attainment take y=z−1. Start with y^r and subtract each q-spaced fiber sum from the first site of its fiber. These corrections vanish modulo three since y^q=z^q−1 there. Add

    3^k y^q ∑ d_i y^i,    0≤i<r−q,    d_i in {0,1,2}.

This preserves the fold constraint modulo 3^(k+1). Apply THREE-61. At first differing index i the initial difference has valuation ek+q+i, since the error of realization lies at depth at least e(k+1)+q. Hence exactly the stated prefix matters.

### THREE-70 — Watching the release twice

Run `python3 -B delayed.py`. For m=9, r=8, k=1, D=236, initial scale 198, the number of different last-trit patterns over all 243 programs at t=0 through 13 was

    1 243 81 27 9 3 1 243 81 27 9 3 1 243.

The program checks equality within prefixes and distinctness across them by exact_walk. See delayed.log and the two complete examples in delayed.json. This construction made the effect visible but took hundreds of rows. How few would do?

## THREE-71 — Four steps are optimal for the nine-site demonstration

Require the same scale response under every continuation, all nine last trits initially +, and 243 distinct outputs after (0,0,1). If the top is covered the outputs repeat every three sites, giving at most 27 words. Otherwise the initial polynomial modulo three equals y^8. Hence S at the top is 4 modulo 6. The pulse adds one to the weight, causes one more division by three and produces order three with leading coefficient −1 by THREE-39. Only five free trits remain. Thus 243 is also the ceiling.

The empty walk fails the initial reading. For lengths one through three, pulse.py enumerates all multisets of triples modulo row translation, retaining each possible net translation by rotating the output. This suffices because convolution commutes, row translation rotates the result and preserves the summary and all-plus condition. Filter by the necessary top condition and count the largest output set per summary. The maxima were 0, 0, 27. At length four the search stopped upon reaching 243 with lower level covered and top S=16. All programs in pulse.json were replayed. See pulse.log. The minimum concerns this fixed pulse and observation rule.

## THREE-72 — Reading the message without a lookup

Write d_i for output digits in site order. Order at least three means each q-spaced triple sums to zero modulo three. The coefficient of y³ is d₃+d₄+d₅+2(d₆+d₇+d₈), hence d₀+d₁+d₂−d₃−d₄−d₅. Set this to −1. Thus the first five digits determine the rest by

    d₅ = 1+d₀+d₁+d₂−d₃−d₄,
    d_(i+6) = −d_i−d_(i+3) for 0≤i<3   (mod 3).

All five-symbol words occur by THREE-71. Only the encoder uses the catalogue. See reveal.py and reveal.log.

## THREE-151 — Rebuild the whole nine-site demonstration from the engine alone

This short program is included here so the example can travel with the text. Save the supplied unmodified 3.0 engine under the name `samcalc_v3_0.py` in the same directory. Use Python 3 with assertions enabled. The only engine function needed is exact_walk. The program chooses one representative per translated row, searches row multisets, and restores whole-walk rotations by translating the first row. It can stop when all 243 five-trit prefixes occur. Each retained table has scale four and uniform three-site fold. It therefore has the shared signature of THREE-118. The test with modulus nine compares the two least trits jointly, independently of the changing scale.

```python
from itertools import combinations_with_replacement as bags
from samcalc_v3_0 import exact_walk

def digits(v, base=3):
    return tuple(x.lo % base for x in v)

def encode(H):
    v = exact_walk(9, H)
    if v[0].scale != 4 or digits(v) != (1,)*9:
        return
    if any(sum(x.lo for x in v[j::3]) != 27 for j in range(3)):
        return
    w = digits(exact_walk(9, H + pulse))
    for j in range(9):
        u = w[j:] + w[:j]
        first = tuple((a-j) % 9 for a in H[0])
        book.setdefault(u[:5], (u, (first,) + H[1:]))

pulse = ((0,0,1),)
rows = sorted({min(tuple(sorted((a-j) % 9 for a in row)) for j in row)
               for row in bags(range(9), 3)})
book = {}
for H in bags(rows, 4):
    encode(H)
    if len(book) == 243:
        break
assert len(book) == 243

repairs = {}
for word, (u, H) in book.items():
    start = exact_walk(9, H)
    assert digits(start) == (1,)*9
    assert digits(exact_walk(9, H + pulse)) == u
    assert digits(exact_walk(9, H + pulse*108), 9) == digits(start, 9)
    for j in range(9):
        for d in range(3):
            v = u[:j] + (d,) + u[j+1:]
            assert repairs.setdefault(v, word) == word
print(len(book), len(repairs))
show = lambda u: ''.join('0+-'[i] for i in u)
read = lambda s: tuple('0+-'.index(c) for c in s)
u, H = book[read('+-0-+')]
print(H, show(u), show(repairs[read('+-0+++00-')]))
```

Running `python3 -B pocket.py` produced pocket.log.

```text
243 4617
((6, 6, 0), (0, 0, 7), (0, 1, 2), (0, 1, 5)) +-0-++00- +-0-+
```

The 4,617 readings are 243 clean words and 18 possible single-site changes per word. The dictionary check would fail if two possible sources shared a reading. It uses only the observed digits. The spare symbols repair one error. Two errors can imitate a different word with one error, as shown in THREE-91.

## THREE-73 — One pulse reads an arbitrary word on any power-of-three ring

For m=3q=3^a≥9 the corresponding sharp capacity with all + as the shared initial reading is **2q−1 trits**. The encoder needs at most 4q−2 initial rows, all with the same continuation scale signature for a given m. The decoder reads the first 2q−1 sites after appending (0,0,1).

First, a top cover would restrict the output to q repeated trits. With common scale signature, coverage itself is common. Without a top cover, the initial reading has order m−1 since the polynomial of all ones is y^(m−1) modulo three. The pulse forces order q and leading sign −. This leaves 2q−1 degrees of freedom. The fiber equations and the coefficient at y^q again make the first 2q−1 sites free. Indeed z^q=1+y^q, so that coefficient is the sum of the middle block plus twice the sum of the last block. This gives exactly the rule of THREE-72 with block size q.

Use THREE-48 on this desired output at r=q. Its initial weight before padding satisfies

    D₀ ≡ 1 + 2(4q/3−1)   (mod 3).

All layers above the first contribute multiples of three. Thus the gap to the required weight is 2 modulo three for q=3 and 1 modulo three for every larger q. The padding always contains an unmodified unit double. Remove that row and keep it as the pulse. The weight before removal was at least m since D₀>q. Removal lowers stripped content by one, gives order m−1 and flips the sign to + by THREE-39. The polynomial is now precisely the desired all-plus reading. The scale is unchanged. The count in THREE-48 with N=2q and ceil(log₃ N)=a loses one pulse, yielding the bound.

Run `python3 -B broad.py` for the full nine-site set and eight seeded words each at 27, 81 and 243 sites. Lengths before the pulse were 8, 30, 104, 318 respectively. All matched in exact_walk with common summaries (broad.log). Or supply a single word, for example `python3 -B broad.py '+-0-+'`. The general method pays extra rows on nine sites in exchange for avoiding catalogue search.

## THREE-74 — The digits themselves have a longer clock

Append t identical pulses (0,0,1) to **any** fixed walk, and keep only the last k normalized numerator trits at each site, k≥1. Ignore the increasing scale in this comparison. Strip any top covers as in walk_scale. If one site remains, the table is constant. Otherwise write m=3q for the remaining size. The **least eventual period** is

    12                if q=1,
    4q · 3^k          if q≥3.

In particular, the introductory example shows a cycle of 36 actual words at k=1 even though the amount of readable information repeats every six steps. At k=2 its period is 108. Both cycles start immediately.

### Proof of the period

At the exposed level, the active weight D increases by one per pulse. Once D+t≥q, the order r_t=q+((D+t−q) mod e), e=2q, distinguishes all phases modulo e by THREE-39. Any period must be eL. Every e steps the normalized numerator evaluated at ζ is multiplied by

    B = (2+ζ)^e / 3.

Its initial valuation at time t is r_t since each row has its indicated valuation at ζ and the stripped content is exact. To see this directly, after factoring off a translation, reduce the row in y modulo three. Its first degree is its weight, strictly below e for any exposed active row, so divisible-by-three coefficients of lower degrees cannot tie it.

The q-site fold of the normalized numerator eventually vanishes modulo 3^(k+1), since the difference in scale between the two rings grows without bound as detailed below. Equality of readings at sufficiently late times is thus equivalent to valuation of their difference at least ek+q by THREE-61. Over all phases the smallest r_t is q. Therefore the required L is exactly the order of B modulo π^ek.

For q=1 the cyclotomic equation gives B=−ζ², of order six even modulo π². For q≥3 put ω=ζ^q. Then

    (ω−1)²=−3ω,
    G=(ω−1)/π^q,          vπ(G−1)=4q/3,
    B=−ω (1+3/π)^e / G².

Indeed in the binomial expansion of G−1 the unique lowest term has index q/3, since v₃(binomial(q,i))=v₃(q)−v₃(i) for 1≤i<q. This follows by extracting q/i and reducing (1+y)^(q−1) modulo three. In (1+3/π)^e−1 the linear term has valuation at least 2e−1 and every higher term at least 2(e−1), both above 4q/3. Hence B=−ω(1+δ) with vπ(δ)=4q/3. An odd L fails already modulo π. For even L prime to three, ω^L−1 has valuation q, too small. For even L divisible by three,

    vπ(B^L−1)=4q/3 + e v₃(L).

Cubing a unit differing from one at depth above q adds exactly e by the binomial expansion, and raising to an exponent prime to three preserves depth. The smallest sufficient L is therefore 2·3^k.

## THREE-75 — Exact first step of the cycle from storage alone

Let g(t)=K_m(t)−K_q(t) be the difference of the two minimum scales on the exposed ring and its fold. It equals the minimum three-adic valuation of the folded normalized table, since the folded table at its own scale has a unit entry. The cycle begins at the **first** T satisfying

    D+T ≥ q,    g(T) ≥ k+1,    g(J) ≥ k+1,

where J is the next time strictly after T with D+J≡q modulo e. Both this time and the period are determined by the scale signature. No site probabilities need be computed.

First, at t with D+t<q the order cannot recur at late times. For other t compare to an arbitrarily late table at the same phase modulo the period in THREE-74. Their difference X has primitive evaluation of valuation ≥ek+q by that proof. Write X=F+(z^q−1)G where F is its fold of degree below q and G has degree below e. If X vanishes modulo 3^k coefficientwise, both F and G do too, so vπ(F(ζ))≥ek+q, which forces F divisible by 3^(k+1) by its degree. Conversely if F is divisible by 3^(k+1), then vπ(G(ζ))≥ek forces G divisible by 3^k. This proves the pointwise test since the late table has fold divisible by 3^(k+1). Comparing with arbitrarily late times also rules out an earlier start by choosing a longer period.

Between jumps of the top content, g cannot fall, since K_m increases by one per pulse and K_q increases by at most one. From one jump to the next K_m grows by e−1. If the fold has an uncovered level, its exposed period of content increments is at most e/3 and its initial waiting offset before entering the order cycle is at most half that smaller period. Hence over e pulses its content increases at least twice, and K_q grows by at most e−2. For a uniform fold its scale is constant. Thus the gap at jumps strictly increases, proving eventual growth and the two comparisons above. Starting at t₀=max(0,q−D), the predicate is monotone and holds by t₀+e(k+2). Binary search uses O(log(e(k+2))) scalar tests once the highest two uncovered levels are known. If D<q the flag and −S modulo e supply D, otherwise −S modulo e suffices.

### THREE-76 — Period replays

Run `python3 -B periods.py`. The opening program at k=1,2,3 gave (onset, period) equal to (0,36), (0,108), (2,324). Starting empty on nine sites instead gave (5,36), (7,108), (11,324). For every small test including 70 seeded additional histories, exact_walk checks two full periods, failure immediately before onset when applicable and failure of each candidate period divided by a prime factor. See periods.log.

Larger checks use THREE-64 at selected times including onset and a phase of order q. Starting empty with m=9, k=100, onset is 301 and the period is 6184530248784135972437533557187455272425290264012. The test computes endpoint comparisons and witnesses against dividing the period by two or three. Its cost follows the bit length of the step count. The proof provides the intervening equalities.

## THREE-77 — A clock with repeated faces

Suppose the initial walk is known, m=3q≥9 is the exposed size, and the time is somewhere on the permanent cycle. The scale is withheld. How many times could give the same table? The order r fixes t modulo e=2q. Within that phase, the table recurs after every L blocks of e pulses precisely when

    vπ(B^L−1) ≥ ek+q−r.

This is the phase-specific form of THREE-74 using the fold condition of THREE-75. Apply the depth computation there. Define

    h = q for k=1,        h = 2q/3 for k≥2.

At q≤r<q+h there are 2·3^k distinct patterns for that phase. At q+h≤r<m there are only 2·3^(k−1), each repeated three times in the period R=2e·3^k, at intervals R/3. Indeed for k=1 an even L prime to three suffices just when r≥2q. For k≥2 the threshold for L=2·3^(k−1) is r≥5q/3. No smaller divisor suffices. The number of different words in a cycle is **2R/3 at one digit and 5R/9 at greater precision**. The opening demonstration cycles through 108 times with just 60 faces at two digits.

## THREE-78 — A long jump with four shifts

On the permanent cycle write V for the normalized table and z for the cyclic right shift. Put b=q/3 and

    Z = z^(5b) − z^(4b) − z^(2b) + z^b = z^b(z^b−1)(z^q−1).

Then the following are componentwise readouts, valid without access to the original triples.

    V(t+e)   = −z^q(1−Z)V(t) mod 3,
    V(t+R/3) = (1+3^(k−1) Z)V(t) mod 3^k     for k≥2.

Only four shifted neighbors contribute to the correction, independently of k. The long jump for k≥2 touches only the highest retained digit.

To prove this, refine the G calculation in THREE-74 modulo π^e. Only i=b,2b survive below that cutoff. Each binomial coefficient divided by three reduces to one by the same binomial identity. The relation 3/π^e=−G²/ω gives −1 up to depth q. Thus

    G−1 ≡ −π^(4b)−π^(5b) ≡ −Z(ζ) mod π^e.

The second congruence follows by reduction modulo three and z^b=1+y^b there. Hence δ≡−Z(ζ) modulo π^e since −2≡1 modulo three in the expansion of 1/G². This proves the first rule at the primitive root. For the second, the sign and ω disappear in B^(2·3^(k−1)). Modulo π^(ek) only the linear term 2·3^(k−1)δ survives. Indeed for index i≥2 the binomial coefficient has three-adic valuation at least k−1−v₃(i) and 2i/3≥1+v₃(i). Multiplication by the table contributes at least q more valuation, so both congruences transfer to site coordinates by the fold test. All compared folds vanish to the needed extra precision.

Run `python3 -B sparse_time.py`. Every time in six cycles at 9, 27 or 81 sites agreed, including the distinct pattern counts. On nine sites at k=100, orders 3,4,5,8 changed 6,9,0,0 coordinates respectively after a third-period jump. On 27 sites at k=20 the corresponding counts at orders 9,14,15,26 were 6,27,0,0. See sparse_time.log.

## THREE-79 — How many snapshots tell time?

Assume a known reference cycle as in THREE-77 and request the time modulo R using complete k-digit tables. A reading in the first h phases resolves time. Any set of readings missing that interval leaves the same three possibilities. This gives the following bounds.

* **Two adaptive snapshots** are necessary in the worst case and sufficient. If the first has r≥q+h, wait m−r pulses to return to order q.
* **e/h fixed snapshots** are optimal, two for k=1 and three for k≥2. Each covers h starting phases. Space them h steps apart to partition the possible starting phases.
* **e−h+1 consecutive snapshots** are optimal. Exactly e−h consecutive readings can miss the interval.

Here snapshots may be taken at selected offsets, with the initial reading counted. Candidate times are compared to a known reference. The counts measure readout cost. Run `python3 -B stamp.py` for eight exact examples. All smaller fixed schedules are covered by reducing offsets modulo e for the phase test and translating the first to zero. On nine sites at two digits even the best two fixed snapshots distinguish only 84 of the 108 positions as separate transcripts. Three spaced by two pulses distinguish all 108, as do five consecutive readings. See stamp.log.

## THREE-80 — An optimal clock reader using two sites

Now take a known, calibrated walk on the permanent cycle at a known order q≤r<q+h, with m≥9 as above. The time is still unknown within that phase. There are 2·3^k possibilities. We can identify the time by reading **k final trits at one site and one trit at a second site**, meeting the information lower bound of k+1 ternary symbols. Which sites to use can be computed from just one reference last-trit table at this phase.

Work modulo three. Write U for the reference table, T=z^q(1−Z) and W=(T−1)U. The operator T−1 has order q in y, so W is nonzero of order r+q and (T−1)²U=0. At block number n the last digits are

    (−1)^n (U+nW).

Two sites making the columns U,W independent distinguish all six residues of n modulo six. Such a pair exists because the orders differ. For k=1 this proves the claim.

For k≥2 require the first chosen site i to also have (ZU)_i nonzero. This vector has order r+4q/3<m. It repeats on each q-spaced fiber since multiplication by z^q−1 kills it. In a fiber where it is nonzero, some row (U_i,W_i) is nonzero. Otherwise TU=U+W would vanish on the fiber, contrary to TU=z^q(U−ZU). Choose such a row and complete to an independent pair. In each successive refinement from l−1 to l digits, l≥2, the three times still tied after the preceding precision differ by one third of the period at precision l. THREE-78 adds 3^(l−1) Z times the current last-trit vector. Since ZW=0, its i-th entry after removing that factor is ±(ZU)_i. This separates all three using the same site at every refinement. The lower bound follows from 3^k<2·3^k, including adaptive single-trit queries.

## THREE-81 — Fixed wiring for every calibration

Suppose r=q and the sites must be selected before the walk is known. After calibration we require the reader to distinguish time at **every precision l from 1 through k**, using only digits through l at each installed site. The minimum total number of installed trits for nested final-digit readings is

    2q + (k−1)·2q/3.

Take one digit at each site 0 through 2q−1, extending the first 2q/3 to k digits. The first block retains all of U,W by the fiber sum condition, hence all six first-digit possibilities. The vector ZU repeats every q and has order 2q+q/3. Its length-q pattern therefore has order q/3, since repetition multiplies by 1+z^q+z^(2q)=y^(2q). Its first 2q/3 coordinates cannot all vanish by the same fiber rule. This proves sufficiency at all higher digits.

For necessity every exact order-q vector can serve as U at a permanent phase by THREE-61, taking w large enough to satisfy THREE-75. Missing two sites of a q-spaced fiber allows U supported on just those two with opposite signs. Then the readings at block 0 and 3 coincide at one digit, so at least 2q sites are needed. For k≥2 the top-depth sites must hit the support of every possible ZU or fail to separate the third-period shifts. Multiplication by Z takes the order-q vectors onto all vectors of order 2q+q/3, since Z is a unit times y^(4q/3). Their length-q patterns include each pair of opposite signs in a q/3-spaced fiber. Thus at least two positions per such fiber modulo q must be sampled at full depth, proving the bound.

### THREE-82 — Reproducible clock readers

Run `python3 -B two_sites.py`. All 243 programs from pulse.json passed both reader designs at depths one and two with exact_walk. The calibrated method used 12 different ordered site pairs across the catalogue. Starting from an empty history on nine sites at k=4 it distinguishes 162 times using sites 1 and 3. On 27 sites at k=3 and 81 sites at k=2 the pairs were (3,9) and (9,27). See two_sites.log. These tests enumerate a reference cycle to check distinctness. The sensing bounds concern trits acquired from the unknown time, with calibration available separately.

## THREE-83 — Choose the phase to save sensors

The fixed wiring result extends to every fully distinguishable phase q≤r<q+h. It also holds when **only the final requested depth k** must distinguish all times. Each installed site still reads a suffix of the normalized integer, from one through its assigned number of last trits. At fixed known r, choose sites before knowing the walk and then calibrate. For 0≤s<m define

    A(s) = {i : binom(i,s) ≠ 0 mod 3},    d(s) = ∏ (3−s_j),

where s_j are its a ternary digits. The minimum installed trit count is

    d(r)                              for k=1,
    d(r) + (k−1)d(r+4q/3)            for k≥2.

Install one trit at A(r), extending A(r+4q/3) to full depth for k≥2. Here adding q to r increments the top digit. Adding 4q/3 for k≥2 increments both top digits without a carry because r<5q/3. Thus A(r+q) and, when used, A(r+4q/3) are subsets of A(r).

By THREE-42, this wiring sees every nonzero vector of orders r, r+q and, at full depth when needed, r+4q/3. The projected U,W in THREE-80 are independent since W has order r+q and U+cW always has order r. The full-depth sites see ZU. Thus the earlier decoding works.

For necessity, the number of coordinates hitting every vector of a given exact order s is d(s), by the kernel argument of THREE-47 and THREE-42. Suppose the installed sites miss an order-r word. Lift that word to a k-digit table with exact zero sums on q-spaced fibers, **preserving all zero sites**. Indeed any nonempty fiber can be corrected at one of its nonzero sites by a multiple of three. THREE-61 realizes it on a permanent phase with w sufficiently large. After half a period, B^(3^k)≡−1 modulo π^(ek) by THREE-74, so the entire table is negated. The installed sites see exactly zero on both occasions even if every one has full depth. Thus d(r) distinct sites are necessary. Also multiplication by Z reaches every order r+4q/3 from order r. If the full-depth sites miss any of those words, THREE-78 gives indistinguishable times one third of a period apart. This requires d(r+4q/3) sites at full depth and proves the bound.

### THREE-84 — Four fixed sites suffice independently of ring size

If k≥2 choose **r=5q/3−1**. Its ternary digits are 11 followed by all twos, so d(r)=4, while r+4q/3=m−1 gives d=1. No eligible phase can do better since the top digit must be one and the next digit at most one. Thus the universal minimum over phases is **k+3 installed trits**. For b=m/9 read one trit at 5b−1, 6b−1 and 8b−1, and k trits at 9b−1. For k=1 choose r=2q−1 and only two sites, 2q−1 and m−1. The simple way to set the phase is to wait until the normalized order reaches r and then sample every e pulses. Setting or knowing this phase is part of the observation model.

At m=81, k=2 this drops the fixed reader from 54 sites at r=27 to just 44,53,71,80 at r=44. Run `python3 -B wiring.py`. For each of eight ring/phase choices through 243 sites, four seeded histories passed a full phase cycle in exact_walk. At m=9 all subsets were also searched for hitting sets at orders 3,4 and their Z images using all 243 and 81 positive-sign words respectively. The minima were (6,2) and (4,1). See wiring.log.

## THREE-85 — Exact fault distance of any sensor layout

Keep the calibrated phase model of THREE-83. Count one fault per site even if it reports many trits incorrectly. We can evaluate the smallest Hamming distance between readings of distinct times, minimized across all allowed calibrations, with a linear number of scalar operations. Only two sets matter. A consists of sites installed at any depth, B of those installed at full depth.

For a nonnegative site weight vector c define F_r(c) as the least total weight of nonzero coordinates of a ternary polynomial of exact order r. At one site return the weight itself. Otherwise write r=u q+s, 0≤s<q. For each i<q take the sum of the **u+1 smallest** weights at i,i+q,i+2q. Recurse with order s on these q sums.

To see this, expand the word uniquely over F₃ as

    ∑ (z^q−1)^j C_j(z),     0≤j≤2,   deg C_j<q.

All j<u vanish, C_u has order s and the higher C_j are free. For each nonzero entry of C_u we may choose any u+1 sites of its fiber as support, with fewer impossible. For u=0 use a singleton, for u=1 a signed pair scaled to give the required first moment, and for u=2 a constant triple. Where C_u is zero use zero. This proves the recursion even for zero weights. It also shows F_r increases weakly under any digitwise increase in r, by monotonicity of the sums in both weights and number of terms.

With indicator vectors 1_A and 1_B, the exact universal distance is

    F_r(1_A)                                      at k=1,
    min(F_r(1_A), F_(r+4q/3)(1_B))                at k≥2.

Two times at the same phase differing modulo six blocks have a last-digit difference of order r or r+q by THREE-80. The latter has no lower weight minimum. If they agree modulo six, at the first separating depth l≥2 the difference divided by 3^(l−1) is ±ZU by THREE-78, detected at every full-depth site in its support. Conversely the half-period negation and the third-period shift constructions of THREE-83 achieve both upper bounds separately. For the first, lift an order-r word attaining the weighted minimum while keeping its zeros. For the second, choose U with a minimizing ZU. Only full-depth sites can detect a third-period shift at k≥2. This also explains why intermediate depths do not improve this universal site distance.

## THREE-86 — Exact cost of surviving arbitrary site errors

Let d≥1 be the required universal distance. Up to f arbitrary erroneous sites and s additional known missing sites are correctable precisely for d≥2f+s+1, by disjoint error balls after deletion. Optimize the phase and the fixed sensor layout. Counts below are installed trits, including the low digit at every selected site.

* For k=1 and d≤2m/3 the minimum is d+ceil(d/2).
* For k≥2 and d≤4m/9 the minimum is

      9 floor(d/4) + [0,4,6,8]_(d mod 4) + (k−1)d.

Greater distances are impossible in each case. For example on nine sites at k=2, one arbitrary site fault requires d=3. Use eight sites, three of them at full depth, for **eleven trits**.

Here is the optimization. The phases of THREE-84 have digitwise largest r and, when used, digitwise largest r+4q/3 among fully distinguishable phases. By THREE-85 these phases dominate for every layout. At k=1 each three-site fiber with n selected contributes max(0,n−1), independently since the remaining order digits are all twos. Fill triples, using two sites for an odd residual unit.

At k≥2 write b=m/9. The top two digits 11 use two successive sums of the two smallest weights. The rest are twos. This divides the problem into b independent blocks of nine, at positions i+bj for 0≤j<9. In one block let n₀,n₁,n₂ be selected counts in the three fibers indexed by j modulo three. The contribution is the sum of the two smallest max(0,n_i−1). The minima for contributions 0,1,2,3,4 are respectively 0,4,6,8,9, obtained by counts (0,0,0), (2,2,0), (2,2,2), (3,3,2), (3,3,3). Full blocks and at most one residual block are optimal. Indeed for this five-entry cost table, combining any two partial contributions into their sum up to four, plus any excess in another block, never increases cost by direct comparison. Finally r+4q/3=m−1, so the full-depth contribution is just the number of deep sites. Deepen any d selected sites. This proves the formula and the finite ceilings.

### THREE-87 — Testing the distance law

Run `python3 -B resilient.py`. All 512 layouts on nine sites were compared against all support patterns of orders 3,4,5. The minimum numbers of sites at positive distances in ascending order were (6,9), (4,6,8,9), (2,3,5,6,8,9). For m=9,27,81 and k=1,2 every distance from one to the maximum was attained exactly on the empty-history permanent orbit using exact_walk. The recursion and the constructed costs agreed at every allowed distance through m=729. See resilient.log. This is a guarantee over calibrated walks. A particular calibration can have greater separation than the universal lower bound.

## THREE-88 — Correct one arbitrary site error for free

Return to the one-pulse message at m=3q≥9. By THREE-73 every word with q zero fiber sums and prescribed first moment −1 occurs. These constraints give a systematic ternary code with distance exactly three. Two words cannot differ at just one site because its fiber sum would change. Two sites would have to be in the same fiber with opposite changes, which changes the moment. Adding +1 to all three positions in a single fiber preserves both checks, attaining distance three.

To repair a single fault in received trits x_j compute, modulo three,

    d_i = x_i + x_(i+q) + x_(i+2q),
    c = 1 + ∑ floor(j/q) x_j.

If all checks vanish, read the message. Otherwise exactly one nonzero d_i identifies the fiber and the error amount. Its location is i+q·(c/d_i mod 3), since a fault in block j adds j times its amount to the moment. Subtract d_i there. The work is linear in the number of sites. Multiple nonzero fiber checks or an isolated nonzero moment contradict the single-fault promise.

## THREE-89 — Which missing sites matter?

For a known erasure pattern let e_i be the number of missing positions in fiber i and put u=∑max(0,e_i−1). For any consistent remaining values the number of possible messages is exactly

    3^max(0,u−1).

Each affected fiber spends one unknown on its own sum. If any fiber still has freedom, a pair of its missing sites permits an opposite change, which moves the global moment through all three values. This removes exactly one further degree of freedom. Thus **one erasure per fiber plus one additional erasure** is always recoverable, including q+1 missing sites from 3q. This reaches the limit for each pattern imposed by the local sums and one further independent constraint. For independent erasure probability p the success probability is

    A^q + q · 3p²(1−p) A^(q−1),    A=(1−p)³+3p(1−p)².

The two terms count no double-erased fiber and exactly one respectively, excluding fully erased fibers.

### THREE-90 and THREE-91 — Complete nine-site replay and a two-error failure

Use `python3 -B repair.py`. All 243 clean outputs and 4374 single-symbol changes decoded correctly. Grouping the catalogue by the remaining readings for all 512 masks gives exactly the predicted multiplicities. The numbers of uniquely recoverable masks at erasure sizes 0 through 4 are 1,9,36,81,81 with none larger. See repair.log.

For the explicit failure, send `+-0-++00-` but receive `+-0-0+0--`. This differs in two positions and lies just one error from `++0-0+0--`. The single-error decoder returns the other message `++0-0`, reporting site 1. Thus the consistency checks do not detect every violation of the promise when used for correction.

## THREE-92 — Counting every possible display, with no time limit

Fix m=3q≥9 and k≥1. A display consists of the last k trits of every normalized numerator. Scale is withheld. Allow all deterministic shifts and arbitrary finite histories. A large part of the answer follows directly from the order.

    3^(2qk) − 3^(2q(k−1))

displays have zero q-site fold modulo 3^k. Indeed two entries per fiber are free and all multiples of three must be excluded by minimality of the scale. Conversely every such vector occurs by THREE-61, since its nonzero reduction has order at least q.

For any remaining display split into two cases.

1. A top cover repeats a display on q sites three times. Every such display lifts by appending a top cover. For k=1 they were all counted above. For k≥2 the fold has valuation one, so include the entire q-site count. They cannot be produced by an uncovered top at k≥2. Repetition vanishes at a primitive root of order m, while the true uncovered numerator has valuation r<m<2e, e=2q.
2. For an uncovered top let c count its doubles and t be the weight of all lower active rows. The number of active rows A is at most c+t. Their stripped content is w=max(0,floor((t+cq−q)/(2q))). If g=K_m−K_q, the minimum valuation of the folded table, then

       g ≥ c + max(0,floor((3t−q)/(2q))) − w.

   This follows by discarding c deterministic rows in the fold and using the cyclic weight bound from THREE-39, also valid as a lower bound when the folded top is covered. For t+cq≥q this gives g≥floor(t/q+c/2)≥floor(A/q). For t+cq<q the same lower bound floor(A/q)=0 holds. Therefore **only A<qk active rows** need examination. If k=1, g=0 requires t+cq<q since c≥1 makes the right side at least one when c=1,t<q/2, and otherwise the floor bound suffices.

For each fixed m this finite remainder grows at most polynomially in k. With J allowed active triple types its size is at most m binom(qk−1+J,J), by multisets and a net translation. Thus even the entire universe at fixed m≥9 has cardinality asymptotic to the first displayed count as k grows. Apply the same recursion below, using the three-site answer next. This describes a uniform count of possible outputs. It gives no sampling assumption on input walks.

## THREE-93 — A sharp length cutoff for the exceptions

The largest A with top uncovered and g<k is

    q−1                       for k=1,
    qk−q/3−1                  for k even,
    qk−2q/3                   for k odd ≥3.

For k=1 use q−1 weight-one doubles. Otherwise t+cq<q cannot improve the proposed maxima. For t+cq≥q put w as above. Then

    q(2w+1−c) ≤ t < q(2k+1−2c+2w)/3,
    w ≤ floor((2k−3+c)/4).

Consequently A≤c−1+(q/3)(2k+1−2c+2 floor((2k−3+c)/4)). Adding four to c lowers this bound by 2q−4. Checking c=0,1,2,3 gives the even maximum at zero and the odd maximum at one. In both cases take t=A−c level-zero unit doubles and c copies of (0,0,q). Substitution gives g=k−1 by the exact formula on the folded ring.

## THREE-94 — Why three sites behave differently

For m=3 the count is 11 at one digit and 12k+10 at k≥2. Strip deterministic shifts. A top cover gives the uniform word. Otherwise each active row up to shift is (0,0,1) or (0,0,2). At a primitive cube root ζ their ratio is −ζ² or its inverse. For n≥1 active rows the scale is K=floor(n/2)+1. Evaluation of the normalized numerator is a signed power of ζ times 2+ζ for odd n, or times 3 for even n, using (2+ζ)²=−3ζ². All six choices occur for each n by translation and reversal of one row.

At k≥2 these six values in either parity are distinct modulo 3^k at the primitive root, since even two rotations of 3 differ at valuation three in π, below 2k. The two parities also differ in valuation. For equal primitive values the two tables differ by a constant across all three cells, namely the difference of 3^K divided by three. Thus K is distinguished through k, and all K≥k+1 agree within each primitive class. There are three deterministic words, six for K=1, twelve per K from 2 to k, twelve in the remaining class and one uniform word. At k=1 orders zero, one and two give 3,6,2 words respectively, already including uniform. The first line of universe.log checks the enumeration through k=10.

## THREE-95 — Exactly 1,331 nine-site words

Run `python3 -B universe.py`. Translate each active row to its canonical representative as in THREE-50. Use multisets below the cutoff, keeping only g<k via walk_scale. Use exact_walk to read their normalized tables and retain one representative per rotation class. All such tables have nine distinct rotations since none is a repetition on three sites. For k=1 their fold is nonzero. For k≥2 their primitive evaluation excludes repetition. The zero-row case includes all deterministic shifts. Add the two other parts of THREE-92.

| Final trits per site | Short exceptions | Zero fold | Extra repeated words | All displays |
|---:|---:|---:|---:|---:|
| 1 | 603 | 728 | 0 | 1,331 |
| 2 | 14,814 | 530,712 | 34 | 545,560 |
| 3 | 349,227 | 386,889,048 | 46 | 387,238,321 |

The log universe.log includes counts by shortest found length and scale gap. The program uses the simpler bound A<3k. The empty final bins at A=5 for k=2 and A=8 for k=3 agree with the sharper cutoff.

## THREE-96 — More than ten billion possible last-trit words on 27 sites

The first two sizes give 11 and 11³. Does that continue? On 27 sites the exact count is **10,622,058,956**, well above 11⁹=2,357,947,691. This is a union over histories of any length, ignoring scale and any differences above the last trit.

For r≥7 all words occur by THREE-53, giving 3^20−1 in total. For 0≤r≤6 no top cover is possible, and THREE-39 forces total active weight exactly r. Order zero gives the 27 point masses. For positive r give each row its actual weight j≤r. Using exact_walk for that row, convert to y, remove y^j and truncate to N=27−r coefficients. Pass to the signed coordinates modulo translation of THREE-53. The resulting row labels are sorted by weight. Equal labels at a given weight need only one representative. Enumerate each multiset of labels of total weight r once and take the union of their coordinate sums. Each sum gives exactly 27 words because the translation generator 1+y has order 27 for N≥21.

| r | Multisets visited | Distinct modulo translation | Words |
|---:|---:|---:|---:|
| 1 | 90 | 90 | 2,430 |
| 2 | 4,122 | 3,987 | 107,649 |
| 3 | 128,022 | 116,664 | 3,149,928 |
| 4 | 3,031,758 | 2,525,049 | 68,176,323 |
| 5 | 58,365,162 | 41,967,180 | 1,133,113,860 |
| 6 | 951,028,395 | 219,656,457 | 5,930,724,339 |

The cost moved from probability arrays and arbitrary length histories to a bounded union of discrete labels. For the two largest searches split the cyclic coordinates into two groups, tabulate how each row moves each group index, and mark one bit at the resulting product index. The larger bitmap has 774,840,978 bits. For r≤4 sort and deduplicate the shorter lists instead. The installed menu lacks this weighted coordinate-set union. The standalone C++17 helper counts labels only. SAMcalc supplies the original arithmetic. No external libraries are needed.

```sh
python3 -B allrows.py
g++ -O3 -std=c++17 allsets.cpp -o allsets
./allsets <allrows.txt >allsets.log
python3 -B totals.py
```

The saturation above order six uses the earlier frontier.py run. For the new lower orders see allrows.txt, allrows.log, allsets.log and totals.log. Each of eight label tables was compared against 500 seeded direct SAMcalc walks. totals.py independently checks the number of visits using the coefficient of x^r in ∏(1−x^j)^(−n_j), where n_j counts available labels of weight j. The nine-site count from the same algorithm agrees with THREE-95.

## THREE-97 — Find one hidden step in any number of batches

Return to the bounded-history question of THREE-33. Suppose there is at most one active step, with any number of deterministic translations. A hidden history is then inert or first splits at one level h in two or three classes. For a≥1 levels and R≥1 rounds of simultaneous scale queries, the **exact minimum worst-case call count** is

    B_R(a+1) = min ∑(b_i−1) with positive integer b_i and ∏ b_i ≥ a+1.

This gives a fixed optimum of a and a fully adaptive optimum of ceil(log₂(a+1)). To ask about level j cap above j, then append three doubles at j. Subtract the number of caps from the raw answer.

| Answer | Hidden step |
|---:|---|
| 1 | complete at j |
| 2 | inert or first split higher than j |
| 3 | double at j or first split lower than j |

At j the probe weight is 3q with q=3^j. Any present active row except a complete at j adds at most q weight. The removed content remains one. A complete at j strips that level, with everything below deterministic. Thus one probe compares the hidden level against a threshold and simultaneously resolves the complete case there.

Locate the level among 0 through a, using a for inert. In round i split the current interval into b_i nearly equal subintervals by b_i−1 thresholds, dropping duplicates. When a singleton h<a remains, h and h+1 were separated by a query at h, so its complete case has already been tested. For necessity restrict to doubles and inert. Every query, even with arbitrary caps, is monotone on these a+1 positions with at most two answers. At its highest uncovered level a double increases active count by one and the weight increases monotonically up to q, saving at most one extra trit. Higher doubles are inert there. A batch of b_i−1 queries therefore has at most b_i intervals. Following the largest surviving interval proves the product bound even when batch sizes adapt.

Run `python3 -B single.py`. All split types at each listed depth from 1 through 64 were checked against SAMcalc for one, two, three, five and ten rounds. At a=64 the worst call counts were 64,15,10,7,7. See single.log.

## THREE-98 — Exact fixed cost for at most two active steps

For a≥3 levels the optimum is **2a−1**. At one and two levels the optima are two and four. Write D_i and C_i for a double and a complete split at i.

### Lower bound

For i=0,…,a−2 let p=3^i. Consider the following three histories.

    C_i D_i,     C_i C_i,     C_i D_(i+1).

Their shared covered level is i. Below it they agree. At any exposed higher level they all have two steps and weights 3p,4p,5p. Thus distinguishing both adjacent pairs requires a content threshold in each of (3p,4p] and (4p,5p]. They really are distinguishable, by shifting a threshold at i+1. All 2(a−1) intervals are disjoint. For a given probe the highest level j it leaves open must exceed i to help. Then all relevant thresholds lie below 2·3^j and are spaced by 2·3^j, so each probe helps at most once.

For a≥2 those probes do not distinguish the three single steps D₀,C₀,D₁. All examine levels at least one and have their first positive content threshold above three. A smaller positive threshold in the available range could not precede the required one by a full period. The three single steps are distinct under arbitrary probes. Thus at least one more query is necessary. If there is only one more, it has to examine level zero since each higher query has just two possible answers on those three single steps. For a=2 both required thresholds exceed q=3 at the top, so neither distinguishes D₁ from D₁ D₁, and a bottom probe cannot either. Four are necessary. For a=1 an inert probe ties D₀ with C₀, a covering probe is constant and any positive double count gives at most two answers on the inert, D₀ and D₀ D₀ cases.

### Reading the scale as a clipped count

At level j, q=3^j, cap higher levels and append weight 7q−v with the ternary probe of THREE-01. Subtract total probe length and add two. For the thresholds 1≤v≤2q used here the resulting reading at an uncovered j is

    A_j − [D_j ≥ v],

since D_j≤2q. Here D_j in the formula is cumulative weight. In particular take X_j at v=q+1 for every j. At a covered j this is negative because the five or more top doubles in the probe vanish, leaving the coverage cost and at most one other active hidden row. At an uncovered j this is zero exactly for an empty prefix, one for a single step, and one or two for a pair.

Also take Y_j at v=q+q/3+1 for j≥1. Finally take a top reading at v=1. This gives the preliminary 2a design in pair_probe.py. At a≥3 omit Y₁ and change the last top threshold from 1 to **5**, the value of that omitted threshold.

### Decoding

The negative X readings locate all complete levels. Two different such levels settle the list. For a complete top, the first earlier nonzero X if any locates the other row. Without one, the multiplicity of a complete top or presence of an additional double at the top never changes the summary. If the first nonzero X precedes a complete level, it likewise locates the earlier double. An all-zero string means no active steps.

In the remaining cases the first nonzero X at i indicates a double or a complete according to its sign. For a second double at j≥i, X first reaches two at j+1, since the combined weight exceeds 3^j at j and is at most 3^(j+1) thereafter. A second complete at i instead makes it reach two at i+2. Thus set j to one before the first two, or the top if no two occurs.

If no two occurs, first check for a single step. At depth ≤2 the extra threshold one gives zero precisely for a single row in this branch. At greater depths if i is the top or is a complete immediately below it, the single weight is already ≥5, so the new top threshold five serves the same purpose. In the other cases the two-row alternative has a top double with earlier weight at most q/3. It yields Y_top=2, whereas a single row gives one.

There remains just the ambiguity C_i C_i versus C_i D_(i+1) when j=i+1. Their weights 4p,5p are distinguished by Y_(i+1). At i=0 the replacement threshold five at the top does the same job since both histories have no later row. This proves exact recovery.

### THREE-99 — Checks and an unsuccessful threshold reuse

Run `python3 -B pair_probe.py` for the preliminary design and `python3 -B pair_exact.py` for the optimal decoder. All representative histories of at most two steps passed at depths 1 through 9, 16 and 24 in the latter, including 1225 histories at depth 24. See pair_probe.log and pair_exact.log. A different attempt removed the bottom probe and moved its threshold two to the top. It left C₀ and D₁ tied in the variant keeping all the required thresholds above three, just as the lower bound predicts. The implementation retains the bottom probe instead.

## THREE-100 — Two rounds for two steps

With at most two active steps the minimum total number of probes in two batches is

    (2√2+o(1))√a.

This sharpens the question about feedback into a schedule with just one opportunity to adapt. In this section i≤j denote actual split levels, with missing steps placed at a.

### Construction

Assign the steps the two virtual locations i and max(i+1,j), capped at a. To count how many lie at or below level l<a, cap above l and append five doubles at l. Subtract the cap length. If uncovered the answers 3,4,5 correspond to 0,1,2 virtual locations. The only departure from counting actual rows is when both are doubles at l, which removes one extra trit. If covered, answers 1,2 correspond to 1,2 virtual locations according to whether there is an earlier row. Thus the same query also flags coverage.

Partition the a+1 positions into b nearly equal intervals. The b−1 boundary queries locate the two virtual intervals. Write L=ceil((a+1)/b). If both are in one interval, all actual active levels are there too. Use the preliminary two-threshold design of THREE-98 on that interval plus the extra top comparison if needed. Outside the interval earlier X and Y are known to vanish, and at later levels the possible second step and its type can be resolved by the comparisons in the interval. In particular the only ambiguity needing a comparison at the following level is two rows at a single height, whose virtual successor also lies in the interval unless at the top. Equivalently, if the interval ends strictly below a, all later X and Y are two since both rows are present below them. This costs at most 2L+1 calls.

If in distinct intervals, read the virtual count and coverage at every level of both, costing at most 2L. This fixes the locations and types except when the two virtual positions are consecutive across the shared boundary. For boundary positions l,l+1, p=3^l, preselect thresholds 4p and 5p at l+1. The possibilities without a complete at l+1 are two doubles at l or doubles at both levels (weights 2p and 4p), or a complete at l together with a double at l, another complete at l or a double at l+1 (weights 3p,4p,5p). Coverage at l separates the two lists. When l+1=a use the extra top comparison instead. This gives b−1+2L+2 queries. Take b near √(2a).

### THREE-101 — Matching lower bound by sliding two intervals

Consider only two doubles at distinct positions x<y. Their summaries are distinct by triangularity. Let k be the first batch size. We may take k=O(√a) by the upper bound. We will find a first-batch transcript with an entire rectangle of surviving positions X×Y, X below Y, such that

    |X|+|Y| ≥ (2−o(1))a/k

when k has order √a. The proof below also excludes k=o(√a).

For a first query let j be its highest open level, u=j+1. Ignore queries with no open level. Let v be the first strictly positive addition to the hidden weight that raises the removed content from its value with the probe alone. At most one such threshold matters through 2·3^j. Let t be the smallest nonnegative integer with 3^t≥v, capped at u. Except possibly at y=t−1 the increment over the probe-alone answer is

    2 if y<t,
    1 otherwise if x<t or y<u,
    0 otherwise.

Indeed a row at height ≥u disappears. For y<u and y≤t−2 the two weights sum to less than v, and for t≤y<u they already reach v. Delete the exceptional y position for each query, at most k deletions overall.

Take two intervals I=[s,s+L), J=[s+2L,s+3L) of integers inside [0,a), and restrict x to I and y to J minus deletions. Each query is constant on cells after introducing the following cuts where relevant.

* x at t in I, only when u<s+3L.
* y at t in J.
* y at u in J, only when t<s+L.

We count even endpoint cuts that need not be made. Over all integer starts s, the second item costs at most L. The first and third cost at most L each, but the first vanishes for u−t≥3L and the third vanishes for u−t≤L. Thus total at most 2L plus L when L<u−t<3L.

Choose L among powers of four between a^(2/3) and a^(5/6). The exceptional range can apply at only one scale per query. Some L therefore has o(k) exceptional queries as a grows, and there are a−O(L) permitted starts. Averaging gives a start with total cuts c_x+c_y≤(2+o(1))kL/a. Take the largest surviving cell in each coordinate. By the reciprocal sum inequality,

    |X|+|Y| ≥ (L−k)(1/(1+c_x)+1/(1+c_y))
              ≥ 4(L−k)/(2+(2+o(1))kL/a).

For the fixed second batch consider the two edges of this rectangle at minimum x and minimum y. Each query separates at most one adjacent pair on their union **after dropping the first y pair**. If j is below minimum y only x matters. Otherwise all x are active. Along the y edge at fixed minimum x the reading changes at most once. If it also changes along the x edge with y=y₀ minimal, then v must be strictly above 3^y₀+3^min(X) and at most 3^y₀+3^max(X). Every larger y reaches that threshold while active and gives the same increment one when beyond j, so only the dropped pair can change. These arguments use the actual threshold, with no exceptional positions deleted for the second batch.

Thus the second batch needs at least |X|+|Y|−3 queries. The bound grows faster than √a for k=o(√a). Otherwise it gives k+(2−o(1))a/k in total, proving the matching lower bound.

### THREE-102 — Batch checks

Run `python3 -B two_round.py`. Every representative history of at most two active steps was checked for each partition count from 1 through a+1 at depths 1 through 9. Additional depths 12,24,48 used 5,7,9 intervals. At depth 48 the 4753 cases used eight first-round and at most thirteen second-round probes. The test checks the virtual locations and uniqueness of the summary within the resulting transcript, using walk_scale for every answer. See two_round.log.

## THREE-103 — Find sparse histories by watching the scale rise

The argument behind THREE-92 supplies a simpler way to obtain the sharp sparse leading term in THREE-35. Write K_j for the minimum scale on 3^(j+1) sites, read by a cap alone after subtracting the cap length. Put K_(−1)=0. The sequence never decreases, since the smaller distribution is a sum of fibers. Each new split forces a strict rise. A complete level raises the projected scale by exactly one, and a double at that level gives positive gap by THREE-92. At level zero this follows directly. Thus with at most n active rows there are at most n rises and every actual split level is among them.

A plateau K_j=K_(j−1) has no new split, is uncovered and has D_j<3^j by the same gap argument. Consequently K_j=A_j. If two successive levels are in the plateau, their summaries propagate without a query by

    S_j = S_(j−1) + 4·3^(j−1) K_j.

Indeed the previous cumulative count is also K_j and D did not change. The first plateau position after a rise is read explicitly so the rule never needs an unknown covered value.

Take 1≤n≤a. Split the range into n nearly equal intervals and query their right endpoints. Bisect only intervals showing an increase. At most n intervals survive in each round, so all rises are located using at most n+n ceil(log₂ ceil(a/n)) calls. At each rise and its successor run the two-probe coverage test with residue-constrained search from THREE-08 and THREE-03, ascending through levels and filling all other summaries by the plateau rule. There are at most 2n such levels. The total logarithms of the residue search widths are O(n), since the gaps contain only previously covered levels plus one and there are at most n covered levels. This yields n log₂(a/n)+O(n) again. The longest probe now has at most a+3 rows regardless of n, because the search thresholds use weights below 3q and a cap. Unlike the procedure of THREE-35 no large number of repeated doubles is needed.

## THREE-104 — Any fixed number of rounds for bounded histories

For fixed n≥1 and R≥1 the exact deterministic worst-case query count has order Θ_(n,R)(a^(1/R)). The one-step lower bound in THREE-97 suffices. For the upper bound take b=ceil(a^(1/R)). For R−1 rounds partition each unresolved interval into at most b parts and read the right endpoints. After the first round at most n intervals survive each time. In the final round unresolved intervals have length at most b by nested ceilings. Mark those positions and their immediate successors, and use the fixed design from THREE-33 just there. Unmarked levels are known plateaus and their preceding levels, when present, are also plateaus. All previous residues needed in the decoder are therefore available in ascending order. At most n(b+1) marked levels each cost O(2^n) calls, and earlier rounds use O(Rnb). At R=1 simply use THREE-33. The constants here depend on the history bound. For two steps the sharper two-round coefficient is in THREE-100–101.

### THREE-105 — Replaying both procedures

Run `python3 -B plateau.py`. Each line in plateau.log gives depth, history bound, subdivision counts before the final batch, number of histories, then peak adaptive call count, peak adaptive probe length and peak batched call count. The same histories as sparse.log are used. At depth 81 and bound two, the 25 seeded cases changed from peak 36 calls with longest probe 252 to peak 28 and longest probe 84. The three-batch design using widths 9,3 reached 197 calls there. At depth four with bound four the new adaptive method used up to 18 calls versus 15 previously, trading calls for a shorter longest probe of seven versus 25. These are workload observations.

## THREE-106 — Two digits remember every message forever

For the entire one-pulse family of THREE-73, or the optimal nine-site catalogue, two final trits per site distinguish every message at **every time t≥0**. One trit per site at t=1+l+ne, 0≤l<e, n≥0, distinguishes exactly 3^(e−1−l) patterns.

At time one the order is q and all words of that order with the prescribed sign occur. The next e−1 steps do not strip further content. Multiplication modulo three by y^l leaves precisely e−1−l free coefficients. From one order-q reading to the next, multiplication by B is a unit at the primitive root and hence preserves all distinctions modulo three when the folds vanish modulo nine. To verify that condition at these phases, let the total weight be q+ew with w≥1. The count c of top doubles is at most 2w because at least one pulse of weight one is present. The scale gap estimate of THREE-92 gives g≥2w+1−ceil(c/2)≥2. Thus every order-q phase still realizes every word of the same order and its current sign, by injectivity and equal finite cardinalities.

From any t, reaching the next order-q phase costs at most one additional division by three in the product, since the current order lies in [q,m−1]. Agreement of the current tables modulo nine would therefore imply agreement modulo three at that phase. This proves the claim, including t=0. It explains why adding one digit in the interactive view removes all apparent message loss.

## THREE-107 — An offline instrument for exploring the catalogue

Open `walk.html` in a browser with JavaScript. Use the five message buttons to change the program, select the fifth step, and click any of its nine displayed digits. The check uses the damaged reading, with the clean word available separately for comparison. The slider always shows the clean history. Switch between one and two digits to compare message counts at a fixed time with the number of possible times for a fixed message. For instance at t=0 and one digit, the 243 programs agree. At two digits they are all different, yet a single program's two-digit display has only 60 faces over 108 times.

Rebuild with `python3 -B walkview.py` using pulse.json and walkview.html.in. SAMcalc exact_walk produced all 26,487 tables, 109 times for each message. The file embeds normalized residues at both precisions, scales, and the initial two sets of numerators. The builder checks the cycle counts and common scales. Optional `node walkview_check.js` runs the shipped script against a DOM fixture, checks the example buttons, all 4374 single errors and 52,974 display settings including the balanced two-trit conversion. See walkview.log and walkview_check.log. Node is only needed for this extra test.

### THREE-108 and THREE-109 — Optional layout preview diagnostics

The page logic passed the checks above. A headless Firefox screenshot attempt terminated with a segmentation fault, including on a blank-page control. An optional WebKit preview using a temporary GTK display failed to bind its local socket, so GTK could not initialize. These environment diagnostics are in preview.log, preview-version.log, preview-blank.log and webkit_preview.log. No rendered screenshot was obtained and visual layout remains unchecked here. Neither preview helper is needed to build or use the page.

## THREE-110 — Watching endpoints instead of reading the numbers

The clock suggests an apparent paradox. The numerical message returns intact, but ordinary mixing makes the endpoint distributions converge to uniformity. How much work would an observer need to infer the same information from individual outcomes?

Take the precise 243 histories in pulse.json. A single unknown message is held fixed. The observer knows the catalogue and the number t of subsequent unit pulses. Each trial independently starts from zero, makes the four jumps with fresh choices, takes t more unit pulses and reports **only its final site**. Require error at most 1/10 separately for every message. No intermediate site or choice is visible. For this experiment the minimum sample count has order

    Θ(ρ^(−2t)),     ρ²=(5+4 cos(2π/9))/9 ≈ 0.896019752497324.

Write ζ=exp(2πi/9), C_h=E_h[ζ^X] immediately after the four rows and λ=(2+ζ)/3. At time t the mean is C_h λ^t. These 243 means are distinct. In fact all initial tables have the same three-site fold because of the lower cover. A difference vanishing at ζ would be a multiple of 1+z³+z⁶ and, with zero fold, would vanish identically. Equal distributions could never produce different fifth-step digits.

For the upper bound let δ be the closest distance between the C_h. Pick the nearest mean to the sample average of ζ^X. Its mean-square deviation is at most 1/N for N trials. A mistake requires a displacement of at least δρ^t/2, so N≥40/(δ²ρ^(2t)) suffices for every message.

For two distinct messages h,g write p and u for their time-t distributions. The Fourier coefficients of the walk at j are multiplied by ((2+ζ^j)/3)^t. Only j=1,8 have magnitude ρ^t among the slowest nonconstant terms. Thus p and u are within O(ρ^t) of uniform, and in natural units

    D(p‖u) = (9/2) ∑(p_i−u_i)² + O(ρ^(3t))
            ∼ |C_h−C_g|² ρ^(2t).

The first line follows by Taylor expansion and cancellation of the linear term. The second follows by orthogonality, with the two conjugate modes contributing equally. The event that the decoder reports h has probabilities at least 0.9 under h and at most 0.1 under g. Summing relative entropy on this event and its complement by convexity gives N D(p‖u)≥0.8 log 9, since binary relative entropy is minimized at those two endpoints under these inequalities. This proves the lower bound.

### THREE-111 — Which messages approach each other most closely?

Run `python3 -B sampling.py`. Using 160-trit SAMcalc intervals, the 29,403 pairs give 18 tied minima, with

    0.0000280128947615141903067955 < δ² < 0.0000280128947615141903067956.

The next squared distance exceeds 0.00005986. Equalities are exact. For a pair, put the difference of the two initial numerator polynomials into a cyclic product with its reverse. Evaluating at ζ gives 81² times the squared distance. All 18 candidates reduce to coefficients (378,−81,81,0,135,216) modulo 1+z³+z⁶. See sampling.log and sampling.json. The smallest fundamental separation controls a hard binary example at late times. It need not minimize the divergence for a small t.

### THREE-112 — Live comparison at zero and 216 pulses

For messages `-+0-+` and `---00` in that order, the exact triple lists are

    (7,7,3) (0,0,6) (0,2,4) (0,2,4)
    (1,1,7) (0,0,8) (0,1,5) (0,1,5).

Their relative entropy falls from about 0.223054552599256 nats to 1.4059052776315934 × 10^(−15) nats. At 216 both messages are back at the initial two-trit readings. The certified relative entropy implies at least 1,250,283,137,730,413 samples for the stated error. The nearest-mean estimate above gives 28,451,418,908,813,671 as sufficient for the full catalogue. The next result closes most of that interval.

The live operation was GEN5_RELATIVE_ENTROPY at 256 bits, Duck 2.3.5 core 0.11.3, with rational site probabilities from exact_walk. Commands were `./native submit KL_0.json` and `./native submit KL_216.json`, then `./native returns` and `./native show` with keys THREE_KL_0 and THREE_KL_216. Both returned COMPLETED, CERTIFIED_RELATIVE_ENTROPY in NATS. Neither returned control_outcome. The complete JSON files under those keys were copied from the native return store after the full display was clipped. Run `python3 -B kl_read.py` for the offline check of the weighted logs and interval overlap against SAMcalc native_log. The original keys are spent. See kl_read.log for the integer sample bounds and THREE-116 for a reader correction.

## THREE-113 — The finite price of 90% reliable recovery

For the 243-message experiment of THREE-110 at t=216, let N* be the smallest fixed number of independent endpoints for which some decoder has error at most 0.1 for each message. Then

    2,666,350,000,000,000 < N* ≤ 2,667,500,000,000,000.

The statement holds for randomized decoders and also for deterministic decoders of an ordered sample. The relative width is less than 0.044%. A different choice of histories for the same last-trit code can change the sampling experiment. The proof uses the catalogue identified above.

Here is the strategy. Replace the eight independent count coordinates by Gaussian coordinates with a controlled total variation error. Only a two-dimensional plane has appreciable mean differences. In that plane a weighted nearest-center rule gives both a worst-case upper bound and a prior-average lower bound for **every** rule. Certify the two bounds by angular integration.

## THREE-114 — Reducing a quadrillion samples to a plane

For either endpoint N of the claimed interval, conditional on a message with site probabilities p, count the visits X_i. Order given counts is uniform independently of p, so the counts are sufficient. Add independent uniform jitter on [−1/2,1/2) to the first eight counts, and compensate in the ninth to preserve the total. Rounding recovers the counts, and independent randomization permits this transformation in either direction.

Let μ_i=Np_i, μ=min μ_i. Here μ>2.6·10^14. Indeed the largest relative deviation ε=max |9p_i−1| is below 0.000015. By Fourier inversion it is bounded by twice the sum of the four nonconstant conjugate-pair attenuation factors

    ((5+4 cos(2πj/9))/9)^108,    j=1,2,3,4.

The first is below 0.000007085. Twice the sum for j≥2 is below 8·10^(−22). The beginning of plane.py checks these inequalities with SAMcalc.

### Jittered multinomial versus a Gaussian of the same count covariance

In the first eight coordinates the comparison normal has mean μ_i and covariance N(diag(p)−ppᵀ) restricted to those coordinates. Its determinant is N^8∏p_i with all nine factors. The exponent is −∑(x_i−μ_i)²/(2μ_i) using all nine deviations summing to zero. Both identities follow by a rank-one update of the diagonal matrix.

Let f be the jittered density and g this Gaussian. Write D_i=X_i−μ_i and J_i for the jitter. On the cells |D_i|≤μ_i/2 for all i, Stirling's factorial inequality with remainder between zero and 1/(12n) gives

    log(f/g) ≤ 1/(12N) + ∑ [ |D_i|/μ_i + 2|D_i|³/(3μ_i²)
                                  + |D_i J_i|/μ_i + J_i²/(2μ_i) ].

Indeed the determinant terms leave −(1/2)∑ log(1+D_i/μ_i). The multinomial exponent after subtracting the zero linear sum uses (1+x)log(1+x)−x, whose quadratic term cancels the unjittered normal exponent and whose third derivative is bounded in magnitude by four on this interval.

Total variation is the integral of (f−g) on f>g, bounded on these cells by the f-expectation of that positive log bound. The other cells cost at most 36/μ by Chebyshev. Each marginal is binomial with second central moment at most μ_i and fourth at most μ_i+3μ_i² by expanding centered independent sums. Hence E|D_i|³≤2μ_i^(3/2). The jitters have absolute bounds 1/2 on eight coordinates and 4 on the ninth. Altogether the total variation cost is at most

    1/(12N) + 29/√μ + 45/μ < 0.000002.

### Fixing the covariance and removing the higher modes

On the Euclidean sum-zero subspace the uniform covariance is N/9 times the identity. Relative to this matrix, every eigenvalue of the p covariance lies within η=ε+ε² of one. Indeed the diagonal perturbation costs at most ε and the rank-one term at most 9‖p−uniform‖²≤ε². Integrating the Gaussian log density ratio gives half the sum of x−1−log x over eight relative eigenvalues x. It is bounded by 8η²/(4(1−η)) by integrating the derivative. Total variation is at most the square root of half this divergence, below 0.0000151. For the inequality, split at the event f>g and use that binary relative entropy as a function of its first argument has second derivative at least four and minimum zero at equality.

The remaining mean contribution from modes j≥2 has norm at most √N · 8·10^(−22) in standard deviation units by the site bound above. For common covariance, divergence is half squared mean displacement in those units. The total variation cost of dropping these modes is below 3·10^(−14). Thus the combined cost is **less than 0.000018 per message**.

After centering and whitening, project onto the normalized sine and cosine vectors, each of squared unnormalized norm 9/2. Rotate away the common phase of λ^216. What remains is a standard two-dimensional Gaussian with mean

    M_h = √(2N) ρ^216 C_h.

All orthogonal coordinates are independent standard noise, which can be supplied or discarded without affecting any randomized decision. Total variation bounds carry through the transformations and bound the error change of every decision event.

## THREE-115 — Certifying the decision boundaries by angular quadrature

Use the exact integer log weights in weights.json divided by one million. Denote them by a_i and take prior proportional to exp(a_i). Each key in that file is the first five symbols of one rotated codeword. All nine rotations have equal log weight. plane.py checks that their four-step count tables rotate exactly and that the orbits cover all 243 words. Consequently 27 centered error computations suffice at each N.

In the plane maximize a_i−‖x−M_i‖²/2. This rule minimizes prior-weighted error by maximizing the weighted density pointwise. Its largest conditional error bounds the minimax value above, and its prior-average error bounds that value below. The prior is a mathematical device for the lower bound. No assumption on actual message frequencies enters the guarantee.

For a true label i write D=M_j−M_i for each competitor and

    H = ‖D‖²/2 + a_i−a_j,      v = D/H.

The interval calculation checks H>0 and ‖v‖<1 for every comparison. An error occurs when a centered standard Gaussian Z has v·Z≥1 for some competitor. Given direction u=(cos θ,sin θ), its radius has tail exp(−r²/2). Thus the exact conditional error is the circular average of

    F(θ)=max_j f(v_j·u),   f(s)=exp(−1/(2s²)) for s>0, zero otherwise.

Omitting any values with s≤1/6 costs at most exp(−18) in the average, even with multiple omissions since this is a maximum.

For completeness the full function has a uniform quadrature bound across corners. On a smooth branch, putting y=1/s² gives f″(s)=(y³−3y²)exp(−y/2)≥−48/exp(2), and s f′(s)≤2/exp(1). Since |s′|≤1 and s″=−s, the angular second derivative is ≥−8. The extension at zero is smooth. Adding 4θ² makes each branch convex locally on any unwrapped interval, hence also the maximum. On mesh width h the chord bound therefore puts the integral average at most 8h²/12 above the trapezoid average. Applying the supporting line of an active branch at the center of each symmetric cell gives a lower bound within 8h²/24. The grid is periodic so the same grid mean works for both. This argument bounds the full function before any omissions.

Use h=2π/4096. Run `python3 -B plane.py` for the complete certificate using 84-trit intervals. The input files are pulse.json and weights.json. For each N the program prints the representative, retained competitor count and interval for each truncated grid average, then combines them using prior weights and worst case. See plane.log.

| N in quadrillions | Prior-average grid | Worst grid | Transferred bound needed |
|---:|---:|---:|---:|
| 2.66635 | 0.100029911794… | 0.100110737747… | error ≥0.100010343063 |
| 2.66750 | 0.099958362856… | 0.099978283797… | error ≤0.099997867759 |

These bounds include angular integration, the omitted tails on the upper side, and the 0.000018 transfer. Since extra samples can always be ignored, this proves THREE-113. To remove external randomization in the upper bound, for each count vector partition its equally probable ordered realizations according to the conditional decision probabilities of the jittered rule, rounding cumulative boundaries to integers. Each conditional label probability changes by at most two divided by the number of realizations. With at least two nonempty sites there are at least N realizations. The remaining probability is at most 9(max p_i)^N. The sum is below the margin to 0.1.

### THREE-116 — Native reader correction

The first offline parser kl_first.py omitted ratios equal to one from its expected list of weighted logs. The native return preserves them, including three at time zero. The comparison assertion failed (kl_first.log). kl_read.py retains the unit ratios, checks exact list agreement and confirms both native intervals intersect the independent SAMcalc evaluations. Neither submitted task needed replacement.

### THREE-117 — How the weights were found

The exploratory scripts geometry_probe.py and opt_probe.py use floating complex means and a sum of pairwise Gaussian tails. Pair events overlap, so this sum is an upper bound and can overstate the required sample size. For example the unweighted maximum near 2.7 quadrillion was about 0.13344. Adjusting biases to balance this sum brought it to about 0.10337. Direct angular integration in plane_probe.py instead suggested a worst error about 0.09799 there. The numerical search shifts log weights upward for labels with higher conditional error, then rounds. plane_refine.py and weights.py refine the trial coefficients, giving weights.json. These optional design scripts use Python and, for the angular exploration, NumPy. They need no optimality guarantee because the published certificate holds for the specified weights directly. The final plane.py proof calculation needs only standard Python and SAMcalc. The exploratory outputs are geometry_probe.log, opt_probe.log, opt_probe.json, plane_probe.log, plane_refine.log and weights.log.

## THREE-118 — How much freedom does the encoder have?

The initial catalogue stopped at the first complete set of messages. Can different jump lists carry the same information more visibly? Keep four preparatory triples on nine sites, an initial all-plus last digit, common continuation scale behavior across the catalogue, and the full 243-word output after the same unit pulse. Use deterministic choices of one history per message.

Finish the exhaustive search of THREE-71. The only top-uncovered summaries admitting any such initial walk have the following numbers of outputs.

| Lower level | Top S | Distinct words |
|---|---:|---:|
| covered | 10 | 27 |
| 2 | 16 | 162 |
| covered | 16 | 243 |

A top cover cannot give the full set. Thus the full code forces the summary, irrespective of the choice of encodings. The 243 words fall in 27 orbits of size nine under cyclic translation, since exact order three excludes a period of three. Every row translation may be collected into one net translation, and every triple and row ordering is immaterial. Of the 87 qualifying multisets up to individual row translations, only 51 different endpoint laws remain after rotating each fifth-step digit word to its least representative. Twelve word orbits have exactly one possible law, six have two and nine have three. In particular **108 messages force their probability distributions** even if the choices for other messages are completely independent.

Run `python3 -B alternatives.py` and then `python3 -B bright.py`. See alternatives.log, alternatives.json, bright.log, forced.json and bright.json. Each law is stored as numerators over 81, using the same site order as before. All full catalogues have scale four because S=16 and r=8.

## THREE-119 — A simple optimal separation rule

For each word choose the possible initial distribution with the **largest magnitude of the first Fourier mean** C_h. The maximizing law for each word is unique in this finite search. The prescription happens to maximize the smallest distance between any two means over all allowed catalogues. It is unnecessary to search combinations of the choices.

To prove it here, compute all amplitudes and distances using SAMcalc at 96 trits. In the resulting bright.json, the least squared separation lies between 0.0000598679833361687159337904 and 0.0000598679833361687159337905. All nine pairs reaching it are rotations of one another, including `++--+-0+-` versus `0+-0+00++`. **Both endpoints of every closest pair are forced.** No catalogue can raise this minimum, and the next squared distance exceeds 0.00014052. This is an exact finite optimality certificate for the specified model. See bright.log for all-summary counts and separation intervals. All 243 programs were replayed with exact_walk. The earlier exploratory distance search catalog_probe.py used approximate thresholds, returning many possible choices and suggesting the forced pair. The exact argument uses the single catalogue and the forced-pair bound instead of those approximate counts.

## THREE-120 — Saving over half the samples with unchanged exact output

Minimize sample size over **all** four-step encoders in THREE-118 and all decoders under the same worst-message 10% error criterion as THREE-113 at t=216. The resulting minimum lies in

    (1,093,700,000,000,000, 1,094,300,000,000,000].

The upper end uses bright.json. Compared with the lower bound of THREE-113 this saves more than 58.9% even if the original decoder was optimal. No qualifying four-step redesign can improve the new upper count by as much as 0.055% of the optimum.

The proof uses the finite transfer of THREE-114. Now μ>1.09·10^14. Hence 1/(12N)+29/√μ+45/μ is below 0.0000028 and the full transfer still costs less than 0.000018 after adding the covariance and higher-mode errors. At the lower endpoint **retain only the 108 forced messages**, giving every encoder the same subexperiment. At the upper endpoint use all 243 messages of bright.json. The same weighted decision proof applies to each experiment, renormalizing prior weights on the subset for the lower bound. An unrestricted decoder applied to the restricted experiment cannot beat its Bayes optimum.

Run `python3 -B bright_plane.py` using bright_weights.json. The forced subset is closed under rotations. At the lower endpoint its prior-average grid error exceeds 0.100028261644 and the transferred lower bound exceeds 0.10000869. At the upper endpoint the full worst grid error is below 0.099971964623 and the transferred upper bound is below 0.09999155. See bright_plane.log. The conditional deterministic construction from THREE-115 again fits the margin. Optional bright_probe.py used floating angular integration to propose the weights. As in THREE-115 the proof requires no optimality of the proposed prior.

The saving comes from greater separation between ordinary probability distributions, which the earlier exact last-trit specification left flexible. The exact four-step length, the reading pulse, the error correction of the digit code, the nine-site ring and every continuation scale are unchanged.

## THREE-121 — What one full clock turn costs

The sample brackets of THREE-113 and THREE-120 extend to **every integer t≥216**. Multiply both sample endpoints by ρ^(−2(t−216)), using a strict lower bound and rounding the upper endpoint up. In particular at each exact 108-step repetition of the two-trit readings the bracket scales by

    ρ^(−216) = 141156.52692209739…

For example at t=324 the optimized sample count lies between 154,382,893,494,697,918,633 and 154,467,587,410,851,177,069 inclusive. See recurrence_price.py and recurrence_price.log for longer intervals and the numerical scaling.

For the proof test the floor of the scaled lower count and the ceiling of the scaled upper count. The transfer errors of THREE-114 still fit within 0.000018. Counts only increase, deviations from uniformity decrease and the contribution of every higher mode in standard deviation units shrinks because its attenuation per step is strictly smaller than ρ. Allowing one extra sample at the upper end still leaves that last cost below 3·10^(−14). In the Gaussian plane, multiplying the sample count by the given factor exactly preserves the means after rotation. Rounding has the favorable direction at both bounds since the experiment with larger signal can reproduce one with smaller signal by linear attenuation and added standard Gaussian noise of complementary variance. Thus the previous decision bounds apply with the same transfer allowance. The derandomization margin remains sufficient.

## THREE-122 — A one-bit reader can beat the original full endpoint

Keep the four-row encoders of THREE-118. Instead of recording the site, fix in advance a partition of the nine sites for each independent trial. Record just its cell label. The schedule may vary by trial, with common randomization independent of the observations allowed. It cannot use feedback from earlier outcomes. The decoder knows the schedule. As before, demand error ≤10% **for each message**. The bounds below apply at 216 pulses.

With just yes or no, use bright.json and ask whether the endpoint lies in one of the three blocks below, using each question equally often.

    {0,1,2,3}       {3,4,5,6}       {6,7,8,0}.

Then **2,641,463,209,577,214** trials suffice. Even with full endpoint names, pulse.json requires more than 2,666,350,000,000,000. The saving comes from choosing more distinguishable laws before measuring them. With the improved catalogue and full names one can do better still, by THREE-120.

Here are near-optimal counts over both the four-step design and all preplanned sensors. In the table, units are quadrillions of trials. Lower entries are rounded down and sufficient counts up.

| Labels | One partition's successive arc lengths | Necessary, greater than | Sufficient, at most |
|---:|---|---:|---:|
| 2 | 4,5 | 2.63663 | 2.64147 |
| 3 | 3,3,3 | 1.53428 | 1.53709 |
| 4 | 2,2,2,3 | 1.32301 | 1.32544 |
| 5 | 1,2,2,2,2 | 1.21983 | 1.22208 |
| 6 | 1,1,1,2,2,2 | 1.18544 | 1.18762 |
| 7 | 1,1,1,1,1,2,2 | 1.15294 | 1.15506 |
| 8 | 1,1,1,1,1,1,1,2 | 1.12217 | 1.12423 |
| 9 | singletons | 1.09300 | 1.09500 |

For each row start the partition at site zero and also use its rotations by three and six. At three labels these simply permute the reports, so one fixed partition suffices. The reader proofs permit independent randomization at decoding.

## THREE-123 — The geometry of a partition

Let b between 2 and 9 be the alphabet size. With ζ as before, define a partition's efficiency and the largest efficiency at b labels by

    η(P) = (1/9) ∑ over cells A of |∑_(j in A) ζ^j|² / |A|,
    η_b = max η(P) over partitions with at most b cells.

Splitting a cell cannot decrease η, by the weighted square inequality. For fixed size s the largest chord sum comes from consecutive sites. Project all points on the direction of the sum, then select the s largest projections, which are consecutive up to ties. The magnitude is sin(sπ/9)/sin(π/9). Simultaneous attainment for all cells follows by putting arcs end to end. Enumerating the integer partitions of nine with SAMcalc intervals gives exactly the balanced sizes in THREE-122. In particular η₂≈0.414543, η₃≈0.712386 and η₉=1.

For a direct explanation let w_j be the planar unit vector corresponding to ζ^j. In the leading Fourier approximation, site j has probability (1+2w_j·u)/9 where u is the rotated and attenuated first mean for the message. Write T_A=∑_(j in A)w_j. For two messages differing by Δu the squared difference of cell probabilities, weighted by inverse uniform cell probabilities, is

    ∑_A (Δp_A)² / (|A|/9) = 2 Δuᵀ G_P Δu,
    G_P = (2/9) ∑_A T_A T_Aᵀ / |A|.

Half its trace is η(P). Rotating by zero, three and six sites averages G_P to η(P) times the identity, by the sum of three equally spaced second harmonics. The nine rotations of any fixed pair likewise average the weighted squared separation to 2η(P)|Δu|². This dual use of rotation gives both an attainable schedule and a bound on any preplanned schedule.

### THREE-124 — Constructive upper bound

Use N=3 ceil(1,095,000,000,000,000/(3η_b)) trials divided equally among the three rotations. The Gaussian transfer of THREE-114 works group by group with uniform-reference probability |A|/9 per cell. The within-cell relative deviation is an average of the corresponding site deviations. With at most nine cells and at least 4·10^13 expected observations per cell per group, total jitter error is below 0.000014 by the same bound three times. For the covariance comparison, whiten by the reference cell probabilities. On the orthogonal complement of the square-root reference vector the diagonal perturbation is at most ε and the rank-one term at most ε², by the identical weighted norm estimate. The three groups have at most 24 dimensions in total. Thus the covariance comparison costs at most √3 times 0.0000151. The omitted means again cost less than 3·10^(−14). We use the combined allowance 0.000045.

In the resulting standard Gaussian experiment, the change of mean from uniform is a linear map of u. Its squared norm is 2Nη_b|u|² by THREE-123, so it is an isometry times a known scalar. Project onto this plane, remove the common rotation and attenuate to an equivalent full-site sample count of 1,095,000,000,000,000. With the fixed weights of bright_weights.json the maximum grid error is below 0.099899947 and the transferred error below 0.099946531. Run `python3 -B sensor_plane.py` for sensor_plane.log. This proves all the upper counts.

## THREE-125 — A lower bound for every preplanned sensor

For any b, N≤1,093,000,000,000,000/η_b is insufficient. We prove this with a binary comparison chosen from the nine rotated forced pairs of THREE-119. Conditional on a deterministic schedule, let p,u be the two label distributions in a trial, v the reference distribution from uniform sites, and define

    J_i = ∑ (p−u)²/v,      J = ∑ over trials J_i.

Empty classes are dropped. Average J across the nine pairs and any schedule randomness. By THREE-123 the leading-mode average is at most 2Nη_b ρ^432 δ² where δ² is the forced squared separation from bright.log. The omitted modes contribute at most 16·10^(−22) per trial to the weighted Euclidean norm of the difference. Applying the triangle inequality to the stacked norm including the averaging, the mean of J is below J₀=6.5682. Indeed the leading part is below 6.568147 and N<2.7·10^15 by η_b>0.41. Also |p−u|/v≤γ=1.1·10^(−7) in every cell by 2ρ^216δ+16·10^(−22)<γ. These numerical bounds use sensors.py.

### Binary comparison

Given a pair and schedule, under p let L be the sum of log(p/u) at the observed labels. Put ε=0.000015. Then

    E L ≤ J/(2(1−ε)),       Var L ≥ (1−4ε)J.

For the first inequality use the second derivative 1/x of x log x on the segment joining the two probabilities, whose values are at least (1−ε)v. The linear parts sum to zero. For the second, the mean-value theorem gives second moment at least (1−ε)J_i/(1+ε)² in each trial. Subtracting the squared mean costs at most J_i γ²/(4(1−ε)²) since J_i≤γ². These bounds also hold under u for −L.

When J≥1 the centered summands after division by the total standard deviation have magnitude less than 2.3·10^(−7), using twice γ/(1−ε) before normalization. By the elementary normal approximation below, under either hypothesis the probability of a **strict** wrong likelihood decision is at least

    f(J)−0.000003,       f(J)=Pr{standard normal > 1.00005√J/2}.

This includes discrete observations by taking limits from below for strict inequalities. The equal-prior likelihood test minimizes average binary error, counting ties however assigned. Its lower bound therefore holds for every decoder, including one trying to identify all messages. If J<1 the divergence bound and total variation inequality in THREE-114 already give average error above 0.249.

The function f is decreasing and convex by differentiation. Its tangent at J₀ has intercept below 0.213, so that tangent minus 0.000003 is a lower bound also for J<1. Average the affine bound over pairs and schedules. Since mean J≤J₀, the resulting error is at least f(J₀)−0.000003>0.1. Hence not all labels can have error at most 0.1. Independent randomization of the partition schedule causes no problem because this argument even allows the decoder to know all random choices. A preplanned randomized channel can also be sampled as a random deterministic map and its seed disclosed for this lower bound.

### THREE-126 — A normal approximation with its constant

Here is a short proof of the needed estimate. For a sum S of independent centered variables X_i with ∑σ_i²=1 and |X_i|≤d, the distribution function differs from the standard normal by at most 12d. Write S_i=S−X_i. For threshold z, use the function g solving

    g′(x)−xg(x)=1_(x≤z)−Φ(z),

where Φ is the standard normal distribution function, with the indicated left derivative at z. Multiplying by exp(−x²/2) and integrating from −∞ gives g explicitly. Equivalently its numerator is Φ(min(x,z))(1−Φ(max(x,z))) and denominator the normal density at x. Thus 0≤g≤√(π/2), |xg(x)|≤1 and |g′|≤2. For the first two bounds divide the smaller tail by the density and write the ratio as ∫₀^∞ exp(−|x|t−t²/2)dt. Hence for |h|≤d,

    |g′(S_i+h)−g′(S_i)| ≤ d(√(π/2)+2|S_i|) + 1_(|S_i−z|≤d).

For the small interval term take the function b(x) equal to x−z clipped to [−2d,2d]. Monotonicity and independence give

    2d ≥ E[S b(S)] = ∑ E[X_i(b(S)−b(S_i))]
                    ≥ ∑ σ_i² Pr(|S_i−z|≤d).

To finish, expand E[S g(S)] as ∑ E[X_i² ∫₀¹ g′(S_i+tX_i)dt]. Compare both this expression and E[g′(S)] to ∑σ_i² E[g′(S_i)]. The derivative bound and independence give each difference at most d(√(π/2)+2)+2d since E|S_i|≤1. Adding gives the claimed 12d bound. This proves the approximation used above without any numerical normal library.

### THREE-127 — A trit is the cheapest fixed alphabet here

Measure recording budget as N log₂ b for a fixed b-label alphabet, achievable to within one bit by packing a whole transcript at once. For the stated nine-site task **three labels minimize that budget** over b=2,…,9. The three-label upper count times log 3 is smaller than each other lower count times log b, even allowing rounding. Thus the least total capacity occurs with a single ternary reading per trial, although the least number of trials occurs with all nine labels. This calculation prices fixed alphabet capacity. It does not price variable length or distribution-aware compression.

Run `python3 -B sensors.py` for all eight exact integer brackets in sensors.log. SAMcalc evaluates the trigonometric and logarithmic intervals at 96 trits. For the normal tail the program integrates the alternating exponential series through term 30 at x=1.00005√J₀/2. Since x²<2, successive terms decrease. The resulting tail lower bound exceeds 0.10001097, and the next term bounds the intercept calculation from above. sensor_plane.py supplies the complementary upper certificate.

## THREE-128 — Which endpoint trit should we keep?

Write the measured site modulo nine as a balanced two-trit word. The **high trit alone** gives the three arcs {8,0,1}, {2,3,4}, {5,6,7}. These are a common rotation of the optimal ternary partition, so the guarantee of THREE-127 applies. The **low trit alone** gives the three residue classes modulo three. They are exactly uniform under every message at every pulse time by the forced lower cover of THREE-118. Even infinitely many independent low-trit observations provide no distinction. The same alphabet can be fully informative in the stated task or completely silent, according to which place it measures.

## THREE-129 — The cost of never rotating a binary question

Suppose one deterministic yes/no mask must be used for every trial. It may be optimized jointly with the four-step encoding. Otherwise keep the assumptions of THREE-122, including t=216. The exact optimum N* lies in

    3,168,732,655,632,297,774 ≤ N* ≤ 3,169,601,039,478,730,303.

This is **over 1,199 times** the sufficient count when three orientations are allowed. An optimal mask for the separation calculation below is the four-site arc {5,6,7,8}. It reaches the sample upper bound with a new assignment of the four-row programs. The difference from THREE-122 is solely the requirement of asking the same deterministic question on every trial.

### THREE-130 — Exact scalar separation over all encoders

For a mask of size s put v=s/9. For its 243 Bernoulli success probabilities consider the minimum squared pair gap divided by v(1−v), and maximize it over all masks and catalogues. The optimum R satisfies

    2.0728160794269856 < 10^18 R < 2.0728160794269857.

Here is a finite method avoiding unrestricted enumeration of entire catalogues. Use all possible endpoint laws of THREE-118 with their rotations. Each message now has one to three possible success numerators over 3^184 by exact_walk and balanced_sum. Complementation leaves the objective unchanged. A rotated mask permutes the message words and rotates their sets of available laws, leaving the optimal gap unchanged. Thus there are 29 nontrivial cases represented by sizes one through four modulo rotation. A constant question fails trivially.

For each mask the closest forced pair first gives an upper bound on its achievable gap. Search the remaining candidate integer gaps, which are differences of two available numerators. To test a gap, pick an unassigned message with the fewest surviving choices, branch over its values and delete all choices in every other message lying strictly closer than the requested gap. Stop a branch if any list empties. This is exhaustive because no deleted choice could coexist with the branch decision. Feasibility is monotone, allowing binary search. Work on the common integer scale for each mask and compare the normalized squared gaps between masks as exact fractions. The displayed floating scores in early logs are for readability. The final comparisons use the exact numbers.

Run `python3 -B static_mask.py` for the preliminary forced-pair test and `python3 -B mask_opt.py` for the full search. See static_mask.log, mask_opt.log and mask_opt.json. In particular the best forced-only bound, about 5.6034·10^(−18), fails because the nonforced labels must also fit. The winning gap is recorded as an integer in mask_opt.json.

### THREE-131 — From the scalar gap to trials

For a closest pair in any fixed deterministic design, J≤NR in THREE-125. Each relative cell difference is at most √(9R), smaller than the γ used there. Thus NR≤6.5682 is insufficient, giving the claimed lower count. The argument selects the closest pair **after fixing** the single mask and encoder. The rotated schedule of THREE-122 does not face that same pair at every trial.

For the upper count sort the chosen success probabilities and classify the fraction of positive answers by the nearest value. It helps to leave extra space beside the very closest pairs. The first optimal-gap assignment left a gap of about 1.8794 minimum units adjacent to a minimum gap. The seeded search mask_order.py found a different assignment with the same minimum and every adjacent gap beside a minimum at least 6.61 times as large. The final certificate uses this one fixed assignment, with no reliance on the search metric.

Each message can err through only its two neighboring midpoints. Write d for a gap in integer units and d₀ for the minimum. Choose N=ceil(6.570/R). At either midpoint the standardized distance under the true law is at least

    √6.570 · (d/d₀) / (2·1.000015),

because its Bernoulli standard deviation is at most 1.000015 times the reference one. Under this four-site mask the centered standardized summands are bounded by 1/√(N p(1−p)). Hence THREE-126 adds less than 2·10^(−8) per tail. mask_bound.py computes a rigorous tail upper bound by integrating the exponential series through term 99, whose remainder has the correct sign by Taylor's theorem. Above five standard deviations the bound exp(−25/2)/(5√(2π))<3·10^(−7) suffices. The largest two-tail upper bound is below 0.099995116.

Run `python3 -B mask_order.py` and `python3 -B mask_bound.py` after the scalar search. The second script reconstructs every history from alternatives.json and the indices in mask_order.json, checks all 243 initial and pulse readings and all success numerators at 216, and certifies both counts at 84 trits. See mask_order.log and mask_bound.log.

## THREE-132 — Mixed preplanned alphabets still cost more than 2.431 quadrillion bits

Keep the 216-pulse task and now allow a different alphabet size b_i for each trial. Charge log₂ b_i bits for the recorded label. This counts the capacity of the possible transcripts with their schedule known, before any probability-dependent compression. The lower bound of THREE-125 only needs

    ∑ η_(b_i) ≤ 1,093,000,000,000,000

to prove impossibility. The squared leading differences simply add under the same averaging over the nine forced pairs, with the same negligible remainder since nontrivial alphabets have η_b>0.41 and one-label reports can be dropped. Randomization with a hard budget is covered as before. By THREE-127 the best ratio η_b/log₂ b occurs at b=3. Hence every preplanned schedule needs **more than 2.431777 quadrillion bits**. See adaptive_price.log for the numerical lower bound.

## THREE-133 — One feedback decision beats every preplanned schedule

Use bright.json with a binary report on every trial. After 1.5 quadrillion reports choose how to obtain 0.75 quadrillion more. The error is below 10% for each message. The total **2.25 quadrillion bits** saves over 7.4% against every preplanned schedule of THREE-132, even with free selection of a different four-row catalogue in the latter. The pilot, the final decision and the schedule change are computations made by the observer. The sole incoming data are independent endpoint trials observed through the chosen masks.

Call the 18 messages belonging to the nine closest pairs in THREE-119 the paired group H. Call the remaining 225 messages E. In the following procedure use Gaussian coordinates as in THREE-124 on each batch's label counts, with independent rounding jitter. Log scores mean a specified bonus minus half the squared distance to a predicted mean in those coordinates.

1. Use the three orientations of the four-site arc equally often in the pilot. Give H a bonus of 1.95, E zero. Find the highest score.
2. If the pilot winner is in H, keep its pair. Use one four-site arc throughout the second batch. Choose its chord direction as near as possible, modulo sign, to the difference of the pair's first means **after** the common t-pulse rotation. Compare just those two using both batches without a bonus.
3. If the pilot winner is in E, continue the three orientations equally. Compare just E using both batches. Give 0.25 bonus to each message having at least three other neighbors in E with |C_i−C_j|²<0.00015. All other bonuses are zero.

Here is a direct finite certificate. In the Gaussian experiment for effective sample size n, the separation of two labels is d=√(2n)ρ^216|C_i−C_j|. For a true i and competitor j with respective bonuses a_i,a_j the chance that j wins their comparison is

    Q(d/2+(a_i−a_j)/d),

where Q is the standard normal upper tail. This follows by projecting onto the line joining the means. The pilot has n=1.5·10^15 η₂. The continuing three-orientation design has n=2.25·10^15 η₂ for its combined comparison. On a chosen pair the combined effective size is at least

    1.5·10^15 η₂ + 0.75·10^15 · 2η₂ cos²(π/18).

Indeed the nine unoriented chord lines are spaced π/9 apart, and the one-mask matrix in THREE-123 has single nonzero eigenvalue 2η₂.

For a paired truth, sum the pilot probabilities against every message **outside its pair**, then add the unconditional final comparison error under the intended pair design. For an ordinary truth sum pilot probabilities against H, then add the unconditional union bound among E under the continuing design. These are valid upper bounds despite selection by the pilot. Couple each possible second batch to fresh outcomes in advance. On the event of a correct routing decision the corresponding hypothetical final error contains the actual error. There is no conditioning of the final comparison on pilot success in the bound.

At most six independent binary count groups are needed on any intended path. Each has expected cell counts above 10^14. The transfer argument of THREE-114 applied to a binary group has jitter cost below 0.000003 using even its nine-cell bound and covariance cost below 0.0000054 with one dimension. The higher-mode contribution is below 3·10^(−14) per group. Thus 0.00005 suffices for the full path. Apply it once to the union of failure events on that path.

Run `python3 -B feedback.py`. SAMcalc checks all rotations, pair and bonus memberships, and Gaussian tails using the integrated exponential series through term 99, with exp(−18)/(6√(2π)) beyond six. The maximum upper bounds including the transfer are 0.098925900655 on H and 0.099449032512 on E. See feedback.log. The earlier exploratory feedback_probe.py tested several pilot splits with no E bonus. At 1.5 plus 0.85 quadrillion trials with a 1.5 pilot bonus, its ordinary-message union estimate was about 0.09980. The added E bonus permits the shorter certified schedule.

## THREE-134 — What even unrestricted feedback cannot save

Allow any history-dependent endpoint partitions, randomization and stopping subject to a hard worst-case capacity budget, counting log₂ b bits per b-label report. A necessary budget for the same task is **more than 1,325,339,409,564,242 bits**. The exact feedback optimum between this and THREE-133 remains open.

Take the forced pair with words `++--+-0+-` and `0+-0+00++`. For each trial and past, let p,u be the conditional label probabilities under the two hypotheses. Set

    d=(p−u)/u cellwise,      j=∑ u d²,     γ=1.2·10^(−7).

Every |d|≤γ by direct exact endpoint comparison and averaging within cells. The largest j among binary partitions is attained by the arc {3,4,5,6}. Write its value as B, approximately 4.95571168608·10^(−15). The full endpoint value is below 1.5B. Grouping cannot increase j by the weighted square inequality. Since log₂ 3>1.5, **j≤B log₂ b** for every choice. The script adaptive_price.py enumerates every binary mask up to complementation using exact sums at time 216 and compares exact fractions. It checks the fixed forced pair and the numerical bounds below. Independent randomization can be disclosed and then fixed, since the bound holds on every path. Ignore reports with only one possible value.

It remains to show impossibility whenever the accumulated j is at most D=6.568 on every path. A direct divergence bound would lose much of the constant. Instead use the likelihood ratio under p. Let x be the accumulated log likelihood, and let h(x)=(1−exp(−x))₊. The total variation of the complete transcripts is E_p h(x_final), since the likelihood ratio is the product of the successive conditional ratios. Pad any stopped branch with zero increments to the maximum possible number of nonconstant reports.

### THREE-135 — A smooth comparison on the remaining information budget

For s>0 define V(x,s)=E h(x+s/2+√s Z) for an independent standard normal Z. Then V(x,s)≥h(x) by convexity of the positive part and E exp(−s/2−√s Z)=1. Its first three spatial derivatives have absolute bounds 1, 1/√s, 2/s. Indeed h is 1-Lipschitz and differentiating the normal density once and twice after using the first derivative of h costs E|Z|/√s and E|Z²−1|/s.

Conditional on the past let L=log(1+d) at the observed label, and G be normal with mean j/2 and variance j. For j=0 both are zero. Otherwise

    |E_p L−j/2| ≤ γj,       |E_p L²−E G²| ≤ 4γj,
    E_p |L|³+E |G|³ ≤ 6γj.

For the first use Taylor on (1+d)log(1+d) with ∑u d=0. For the second, bound log(1+d)/d between 1/(1+γ) and 1/(1−γ), use the weights u(1+d) and E G²=j+j²/4 with j≤γ². For the third, |L|≤γ/(1−γ), while Cauchy–Schwarz on the second and fourth moments of G gives E|G|³≤3j^(3/2).

At each step let s be the remaining budget **after** subtracting j, plus τ=0.0001. This is known before observing the label. Taylor expansion to second order and the derivative bounds give

    E_p V(x+L,s) ≤ V(x,s+j) + γj (1+2/√s+4/s).

Here the Gaussian step is exact by composition. Iterating and using the terminal domination bounds total variation by V(0,D+τ) plus at most

    1.0001 γ [D+4√D+4 log((D+τ)/τ)] < 0.000008.

Indeed each decreasing integrand evaluated at the lower endpoint differs from its value anywhere in that step by a factor at most 1+γ²/τ. This bounds the sum by the displayed integral even on paths ending early. The proof needs only the hard budget, with no independence assumption about the successive choices.

Direct normal integration gives V(0,D+τ)=1−2Q(√(D+τ)/2). Since D+τ<6.5682, the tail lower bound in THREE-127 is greater than 0.10001097 even at a slightly larger argument. Subtracting half the variation remainder leaves binary average error above 0.1. Run `python3 -B adaptive_price.py` for adaptive_price.log. The budget obstruction D/B gives THREE-134.

## THREE-136 — The exact display repeats. The viewing angle keeps turning.

Take one binary question, such as “Did the walk land on sites 0 through 3?” Ask it on every independent trial. How special was the enormous cost at 216 pulses in THREE-129?

There are **infinitely many exceptionally difficult times in every one of the 108 exact display classes**, even after allowing for the ordinary exponential fading of the signal. In fact, no choice of one question and no redesign of the four-step catalogue in THREE-118 can remove all of them. Eighteen distinct angles survive every such change. Two questions used on successive groups of trials suffice to eliminate this effect. This section and the next give the mathematical and computational details.

Use t additional unit pulses after the four programmed triples. Write ζ=exp(2πi/9), C_i for the initial mean of ζ^X under message i, and

    λ=(2+ζ)/3=ρ exp(iα),     ρ₂=|(2+ζ²)/3| < ρ < 1.

All C_i are distinct. Indeed, equality of two such means forces the polynomial difference in site probabilities to be a multiple of Φ₉(z)=1+z³+z⁶ by rationality. Thus its coefficients repeat every three sites. Both distributions have the same uniform fold modulo three, so all these coefficients vanish. Equal distributions could never give different displays after a pulse.

Let A be any nonempty proper subset of s sites. Write T=∑_{j∈A}ζ^(−j), v=s/9. If T vanishes the same divisibility argument makes A a union of residue classes modulo three. Its probability stays exactly v under all messages. Otherwise Fourier inversion gives

    p_i(t) = v + (2/9)ρ^t Re(exp(itα) T C_i) + O(ρ₂^t).

Indeed every mode k is multiplied by ((2+ζ^k)/3)^t and only k=±1 has modulus ρ among nonconstant modes. The error is uniform over the finite set of masks and catalogues.

The angle α/π is irrational. Otherwise λ/conj(λ) would be a root of unity in Q(ζ). If it has order n then the field also contains a primitive lcm(9,n)-th root of unity. The cyclotomic degree must be at most six, forcing n to divide 18. Hence 2+ζ=±ζ^b(2+ζ^(−1)). Reduce exponents modulo nine and subtract the right side. At most four entries of this coefficient vector are nonzero. Vanishing at ζ requires triples of identical entries at spacing three. With the positive sign the coefficient sum is zero so the vector would be zero, impossible since matching the 2 requires b=0 and the 1 then fails. With the negative sign the two adjacent positive entries at 0 and 1 already require two distinct triples. This proves irrationality.

Consequently tα is uniformly distributed modulo π, including on every progression t=t₀+hn with h a positive integer. For each nonzero integer k the averages of exp(2iktα) approach zero by geometric summation. Approximation of continuous periodic functions by trigonometric polynomials, then bounding interval indicators by continuous functions, gives the assertion. In particular h=108 freezes the exact two-trit display of THREE-74–87 while exploring every interval of viewing angles.

### THREE-137 — How frequently do two messages almost coincide?

Normalize the smallest probability gap by its reference standard deviation and the ordinary attenuation,

    G_t=min_{i<j}|p_i(t)−p_j(t)| / (√(v(1−v)) ρ^t).

For one catalogue and one question with T≠0 set L=2|T|/√(s(9−s)). Group the differences C_i−C_j by direction d modulo π and write ℓ_d for the shortest length in each group. Then

    G_t = L min_d ℓ_d |cos(tα+arg T+d)| + o(1).

For all sufficiently small positive x the limiting proportion of times with G_t≤x, on **any** progression above, is

    (2/π) ∑_d arcsin(x/(L ℓ_d)) = A₀ x + O(x³),
    A₀ = √(s(9−s))/(π |T|) ∑_d 1/ℓ_d.

Each direction contributes an interval around a perpendicular view. For small enough x they are disjoint because there are finitely many different directions. Their endpoints have measure zero, which also absorbs the vanishing error. For larger x take the union before measuring. The linear coefficient describes a limit as x decreases to zero. It can be large because the catalogue has many pairs.

### THREE-138 — Counting lines without approximating angles

Run `python3 -B angles.py`. The table below uses the certified intervals in angles.log, rounded outwards. The example question covers four consecutive sites, so |T|=sin(4π/9)/sin(π/9).

| Catalogue | Directions | Most messages on one line | ∑ 1/ℓ_d | A₀ |
|---|---:|---:|---:|---:|
| pulse.json | 2,745 | 15 | (31569.81658, 31569.81659) | (15607.64612, 15607.64613) |
| bright.json | 2,394 | 16 | (19685.90448, 19685.90449) | (9732.41735, 9732.41736) |

Here is an exact direction test. Work with the integer difference V=81(C_i−C_j) reduced in the basis 1,ζ,…,ζ⁵. Use SAMcalc convolve at scale zero, fold modulo nine and subtract each high coefficient at 6,7,8 from both lower positions in the same residue class. Let σ_b replace ζ by ζ^b and n=V conj(V). Then

    V/conj(V) = V² σ₂(n) σ₄(n) / (n σ₂(n) σ₄(n)).

The denominator is the positive integer norm from the real cubic field, since 1,2,4 represent the three embeddings up to conjugation. Reduce the six numerator coordinates and denominator by their common gcd. Equality of these tuples means exactly parallel, including reversal. Lengths are √n/81, evaluated with SAMcalc cosine and balanced dot products at 80 trits. For each minimum the other candidates have either the same exact n or disjoint larger enclosures.

For any fixed direction every nontrivial line gives a complete graph on its messages. The log records sizes and example lines, along with a diagnostic count of directions where some line of at least three messages has a minimum spacing ratio to ℓ_d with lower endpoint below the script's 1.3 cutoff.

**THREE-138a.** The initial script stored edges in insertion order and looked them up in alphabetical order, producing a KeyError on the first catalogue (angles-error.py and angles-error.log). Sorting both keys corrected the lookup. No native control_outcome was returned for this local error.

## THREE-139 — Choosing the question after learning the pulse count

A designer may know t and still be required to repeat one deterministic question throughout the experiment. For a fixed catalogue, how many angles remain blind even with this choice? Here blind means that **at least one pair has identical leading projected means**, with the pair allowed to change with the question.

Write θ=tα modulo π, u=−exp(−2iθ). A tie occurs exactly when

    (T/conj(T)) ((C_i−C_j)/conj(C_i−C_j)) = u.

Thus for each question take the set of direction tuples from THREE-138 and multiply by its phase tuple T/conj(T). Intersect the sets over the questions available. Complementation changes T to −T, so sizes one to four suffice. Omitting the always silent masks leaves 72 phase tuples. Both catalogues are closed under cyclic shifts of endpoint laws. Thus rotating a question permutes the pairs, leaving its set unchanged.

| Catalogue | One question | Best two | Best three | Best four | All |
|---|---:|---:|---:|---:|---:|
| pulse | 2745 | 108 | 90 | 90 | 90 |
| bright | 2394 | 72 | 63 | 54 | 54 |

Here “best two” means a menu of two questions from which we choose **one** to repeat. The four questions on sites {0,1,2,j}, j=4,5,6,7 attain the full menu result for both catalogues. For pulse the first three already suffice. Run `python3 -B choose.py` for choose.log. This enumerates all smaller menus through size three for pulse and four for bright as needed, with an initial greedy upper bound. Its tuple arithmetic uses a separate short integer polynomial product on labels formed by SAMcalc. For each question the script compares a product to the SAMcalc route and checks that the phase action preserves cardinality. A choice among rotated single sites alone gives no improvement in this count.

## THREE-140 — Eighteen unavoidable angles, even when both sides can change

Allow any deterministic catalogue in THREE-118 and any one deterministic question, both selected with knowledge of the angle before observing any outcomes. The angles at which **no design can distinguish every leading mean** are precisely

    θ = jπ/18   modulo π,    j=0,…,17.

**Necessity.** Take only the 108 messages whose starting laws are forced. They give 504 direction tuples. The intersection over the 72 question phases has 18 elements, namely ±ζ^k for k=0,…,8. Run `python3 -B unavoidable.py` for unavoidable.log and unavoidable.json. For every one of the 18×72 incidences the JSON gives the tuple, a representative mask and two forced words. Each product is checked by SAMcalc convolution. Solving u=±ζ^k gives the stated angles. At t=0 the tie is even exact in actual question probabilities. Indeed for u=−1 the product T(C_i−C_j) is purely imaginary. Every conjugate is also purely imaginary as conjugation commutes with σ_b. The folded modes agree, so Fourier inversion gives equal probabilities. In particular at t=0 there is no finite trial count for 90% success on all words from one repeated mask.

**Sufficiency away from the eighteen angles.** Outside the 54 angles in the last column for bright even that one catalogue suffices with a suitable mask. For the remaining angles, rotation reduces 54 cases to six orbits of size nine, and 72 mask phases to eight orbits. For the latter reduction we may rotate all available laws along with the mask since this permutes the words and their sets of alternatives. For fixed u and T compute all possible values

    T C − u conj(T C)

from the 459 starting laws divided among 243 words. Two values coincide exactly when the projections tie. Clearing the common denominator gives exact tuples again. Form the bipartite graph from words to their possible tuples. A full matching is equivalent to a design separating every word. One augmentation at a time suffices. Search along unused choices, displacing a previous word only when it can be reassigned. If augmentation fails, every reachable choice is matched to a reachable previous word, leaving one more word than reachable choices. More generally an increase in cardinality over any matching would give an augmenting path by taking the symmetric difference with a larger matching. Inductively, introducing a new word can increase the previous maximum by at most one and such a path must then start at the new word.

Run `python3 -B match.py` for match.log and match.json with tuple representatives, maximum sizes and the selected zero-based candidate indices in static_mask.laws(0). The best of the eight sizes in each of the four other orbits is 243. The two unavoidable orbits give maxima 236 at u=ζ⁶ and 209 at u=−1. Thus in the worst orientation at least 34 of the words must duplicate an already occupied leading value, counted beyond one per value. The allowed menus use only the native four-step laws. The matching and set operations are additional combinatorial instruments.

### THREE-141 — Why changing questions between trials works

For a single design away from its blind angles, the leading means have positive minimum separation and a fixed multiple of ρ^(−2t) trials suffices by the sample mean and Chebyshev's inequality. If the phase tends to a common blind angle, whichever design is chosen has a pair with gap o(ρ^t) by finiteness and continuity. Their Bernoulli probabilities stay bounded away from zero and one. For any bounded multiple of ρ^(−2t) trials the joint divergence goes to zero by the chi-square upper bound, hence so does total variation. The worst-message error then approaches at least one half in the sense of a lower limit. This argument covers a deterministic choice made once, including redesign of the catalogue. A coin drawn once to choose a design under a risk averaged over coins is a different criterion.

Now keep bright and use **both** questions “site zero?” and “site one?” on equal groups. The two real projections are taken at relative angle 2π/9. For every complex w,

    Re(w)² + Re(ζ^(−1)w)² ≥ (1−cos(2π/9)) |w|²,

by diagonalizing the two real unit vectors' sum of outer products. Thus for all sufficiently large t the two-dimensional means have minimum Euclidean separation at least cρ^t for a constant c>0, uniformly in the phase. Nearest-mean decoding succeeds with error at most 0.1 using O(ρ^(−2t)) trials by the same second-moment bound. Full-site lower bounds give the matching order. One and two are therefore separated even when the one-question system can change its entire design for each t. The constants for these two singletons need not be optimal.

## THREE-142 — A heavy tail in the price of a fixed question

Even after division by the exponential trial cost, **the average price of one repeated question diverges**. This holds on every progression of pulse counts and survives optimal deterministic redesign of both the question and the catalogue for each count. The following precise version also gives the tail constant without sampling.

Take a nonempty finite menu of designs under THREE-118, each consisting of a catalogue and one non-silent binary mask. Let N(t) be the smallest integer trial count for which some design and decoder give each word success at least 0.9. Allow a randomized decoder. Put N(t)=∞ if impossible. Let U be their common blind angles in [0,π). For each design D at angle θ define the real locations

    a_i(θ)= L Re(exp(i(θ+arg T)) C_i)

using its L from THREE-137. Define H(y) for a finite vector of distinct real locations y to be the least r≥0 for which independent-of-message standard normal noise added to r y_i allows this same decision guarantee from a single observation. Put H=0 for a singleton, H=∞ for coincident labels. For each θ₀ in U group the indices within D by equality of a_i(θ₀). Define

    b(D,θ₀) = max over groups J of H((a'_i(θ₀))_{i∈J}),
    B(θ₀) = min over D of b(D,θ₀).

All these b and B are finite and strictly positive because distinct points with equal projections have distinct perpendicular projections. Write F⁺ and F⁻ for upper and lower limiting frequencies over a progression t=t₀+hn, h≥1. Then, for either frequency,

    lim_{x→∞} √x F^±{ N(t) ρ^(2t) > x } = (2/π) ∑_{θ₀∈U} B(θ₀).

In our setting U always contains the 18 angles of THREE-140. The empirical mean tends to infinity, since its lower limit is at least x times the lower frequency for every x. This even holds after dropping any finite initial segment. Yet a bounded normalized cost recurs with positive frequency on intervals avoiding the blind angles. For a menu containing only one design, the constant above lies between 2z₀.₉ A₀ and 2z₀.₉₅ A₀ where z_p is the standard normal p-quantile. Indeed two closest locations alone require gap at least 2z₀.₉, while midpoint thresholds with gaps at least 2z₀.₉₅ suffice. For a criterion testing only the hardest pair with the pair announced in advance and one fixed design, the smaller constant is exact.

### THREE-143 — Evaluating H and proving the tail

Sort y increasingly. At scale r and desired success p=0.9 the greedy thresholds satisfy

    c₀=−∞,
    c_i=r y_i+Φ^(−1)(p+Φ(c_{i−1}−r y_i))   for i<k,
    Φ(c_{k−1}−r y_k) ≤ 1−p.

Here Φ is the standard normal distribution function. An inverse argument ≥1 means failure. The rule assigns the successive intervals to successive locations. Necessity follows even for random decisions. Under mean r y_i the event of reporting any of the first i labels needs the probability already spent on earlier labels plus at least p. Among all such events of the required mass the left half-line puts the least mass under the next mean, by the increasing ratio of the two densities. This gives the recurrence as an inductive lower bound on cumulative mass under the next message. At r=0 discrimination fails for k≥2. At positive r the offsets c_i−r y_{i+1} decrease strictly with r wherever finite by induction, and ultimately tend to −∞. The feasible ray includes its endpoint by continuity, since the final bound keeps all earlier inverse arguments strictly below one at a finite feasible limit. Above the endpoint a slightly larger p is feasible by continuity, and below it the success deficit is strictly positive. For the latter statement one may take a sequence p increasing to 0.9 and use the same closed-limit argument. This gives a one-dimensional way to evaluate every H and the strict margins needed below.

Fix x>0 and test n=⌊xρ^(−2t)⌋ trials. For each design the number of yes answers is sufficient, since conditional on the count their order is uniformly distributed independently of the word. Add independent uniform jitter on [−1/2,1/2] to this count, subtract nv and divide by √(nv(1−v)). The count is recoverable by rounding. By the two-cell case of THREE-114 this experiment differs in total variation by o(1), uniformly over words and designs, from a normal of unit variance with mean √x a_i(tα). Indeed both expected cell counts grow, variances relative to the reference converge to one, and √n ρ₂^t→0. A shift of π simply reflects all means. Thus a strict success or failure margin in the normal experiment transfers for large t. Margins are uniform on compact sets where they hold, by continuity in total variation of finitely many translated normals.

For θ=θ₀+δ near a common blind angle, a tied group has locations equal to a common translation plus sin(δ) times its derivative vector, exactly. At trial scale √x these groups individually require √x |sin δ| at least b(D,θ₀) in the hardest group. For any small ε>0, all designs therefore fail with a strict uniform margin when |δ|≤(B(θ₀)−ε)/√x. Conversely use the minimizing design there. In a sufficiently small fixed neighborhood distinct groups stay separated by a positive gap. At large x the correct group is determined by nearest group with uniformly vanishing error. Within groups the threshold criterion succeeds with a strict uniform margin when |δ|≥(B(θ₀)+ε)/√x in that neighborhood, since sine is increasing in absolute distance there and √x sin((B+ε)/√x)→B+ε. Outside all these neighborhoods the maximum over designs of the minimum gap is continuous and bounded below on the compact remainder, so some design succeeds uniformly for large x. For each such fixed x, transfer to large t and use equidistribution for the bounding intervals. Sending x to infinity and then ε to zero proves the formula. No rate of convergence in t is assumed.

## THREE-144 — A reproducible separation by fifty orders of magnitude

Try `python3 -B recurrence.py`. It needs only SAMcalc 3.0. For the pulse count

    t = 217877684300272972349207900270460

the two-trit table returns exactly to the starting one in every admissible catalogue. Yet **every deterministic single repeated question needs over 10⁵⁰ times as many independent trials as a particular two-question schedule** for 90% identification of each word. This compares sample counts, with known t. Both can be exceptionally large. It takes only 360 working trits to certify this example.

The log encloses tα−pπ between −6.105·10^(−31) and −6.104·10^(−31), with p=15835457622465102002692414780642. The integer t is a multiple of 108. To find it, use x=sin(2π/9)/(2+cos(2π/9))<1/4. There is no public general real inverse tangent in this calculator. Bound α=arctan(x) by consecutive partial sums of its alternating series through 150 and 151 terms, with native sine, cosine and balanced_sum. Form continued fraction convergents p/q of 108α/π with interval-checked floors, and put t=108q. A separate GaussianBall power of the unit complex number (2+ζ)/|2+ζ| checks the sine. Thus even the phase verification avoids creating an integer with t digits.

For clarity here are loose constants. The same log gives ρ<0.95 and ρ₂/ρ<0.86. For masks of size at most four the magnitude of the higher-mode error for a single word is at most (24/9)ρ₂^t. At this t both ρ^t and (ρ₂/ρ)^t are below 10^(−40) by elementary powering. All nonconstant mask probabilities lie in [0.1,0.9]. Complementation covers larger masks. Use the forced pair for θ=0 in THREE-140. Since |T|≤4 and |C_i−C_j|≤2 its probability difference is below 3·10^(−30)ρ^t. The Bernoulli divergence in nats is bounded by the squared difference divided by the second variance, hence by 10^(−58)ρ^(2t). Success demands total variation at least 0.8 on the product laws, hence divergence at least 1.28. It follows that Nρ^(2t)>10^58 for one repeated mask.

For the two singletons of THREE-141 use bright. Its minimum squared complex distance exceeds 0.000059 by bright.log and 1−cos(2π/9)>0.23. Thus the leading two-coordinate separation is at least (2/9)√(0.23·0.000059)ρ^t, leaving actual separation above 0.0008ρ^t after higher modes. With n=⌈4·10^7 ρ^(−2t)⌉ observations per group, expected squared distance of the empirical proportions from their mean is at most 1/(2n). The error probability is at most 2/(n·0.0008²ρ^(2t))<0.1. Hence 2nρ^(2t)<10^8. This proves the ratio without computing either enormous sample count as a decimal integer.

### THREE-145 — Infinitely many quadratic spikes

The example scales. Infinitely many rationals p/q satisfy |108α/π−p/q|<1/q² by irrationality and pigeonholing multiples modulo one. Indeed among the first Q+1 multiples two fall in one of Q equal subintervals, and the resulting positive differences q≤Q cannot remain bounded as Q grows. At t=108q the angular residual is at most π/q, so the same forced-pair proof gives Nρ^(2t)≥c t² for an absolute constant c>0 and infinitely many t. The omitted harmonics are exponentially small compared with 1/t. On the initial segment ending at such a return the average normalized cost is therefore at least of linear order along this subsequence. This is a peak lower bound, separate from the all-progression tail limit of THREE-142.

## THREE-146 — One shared draw erases half the blind angles

Allow a shared random choice of the deterministic four-step catalogue and binary mask **once per experiment**, independently of the message. Both parties know the draw. The question stays fixed across all trials. Average success over this randomness separately for each message, then take the worst message. This changes the problem because a different set of messages can go unresolved on each draw.

First, suppose the reader receives the exact real number indicated in the table, with no sampling noise. These are three different experiments.

| Scalar supplied | Optimal worst-message success | Number of equiprobable designs sufficient |
|---|---:|---:|
| Actual yes probability at t=0 | 1/18 | 36 |
| Leading coefficient at θ=jπ/18, even j | 43/54 | 54 |
| Leading coefficient at θ=jπ/18, odd j | 76/81 | 81 |

The leading coefficient is the term multiplying ρ^t in THREE-136. Its experimental meaning is that after ordinary attenuation is paid for, increasing the normalized sample budget allows estimation of that coefficient. At t=0 all harmonics contribute. The distinction matters.

**Upper certificates.** A uniform prior on a subset of words bounds worst-word success above by the number of distinct scalar values on the subset divided by its size. This holds for each draw since probabilities of decoding the words in one fiber sum to at most one. For the first two rows use the 108 forced words. For the last row take the 81 words in the following nine rotation orbits, all forced.

    +++0+0-+-   ++--+-0+-   ++0+-0+00
    ++0-0+0--   ++00-+-0-   +-+0-0---
    +-+00--+0   +-0--00-0   +0+000-0-

Enumerating the 29 physical mask shapes at t=0 gives at most six distinct values on the 108 words. For leading coefficients on the two angle orbits use u=−1 and u=ζ⁶ respectively in THREE-140, with the eight mask phase shapes there. At most 86 values occur on 108 words in the even case and at most 76 on 81 words in the odd case. Rotation leaves these subsets invariant. Always-silent questions cannot help.

**Lower certificates.** Run `python3 -B direct.py` for direct.log. The three direct-*.json files give 4, 6 and 9 base designs respectively. Each lists the mask and a partial assignment of words to zero-based alternative indices as in THREE-140. Fill unlisted words with their first available law. For each displayed scalar that corresponds to a listed word, return that word. All listed words in a design have distinct scalar values even though an unlisted word can coincide with one of them. Choose a base design uniformly, then rotate the mask and all laws together by a uniform number of sites, permuting the word labels accordingly. This rotation preserves each scalar. Each orbit has exactly 2, 43 or 76 listed occurrences across the respective base designs. Thus every original message is covered with the probability shown, proving equality. These are also suprema with arbitrarily many samples of the actual Bernoulli law for the first row, or with arbitrarily small additive Gaussian noise for the other two, by finite separation of distinct assigned values.

### THREE-147 — Finding the small certificates

The search for a good prior and the construction use two different representations. Neither a general-purpose linear program over assignments nor the bipartite matching search is a built-in SAMcalc operation. The numerical inputs come from exact_walk, balanced_sum and the exact projections of THREE-140. The remaining graph and rational operations are additional instruments.

The first route, lottery.py, uses a column for each possible set of words matched to distinct values of one mask. Under uniform rotations its loss vector is the count of unlisted words in each of 27 orbits, divided by nine. Take raw counts l and maximize total nonnegative column weight D subject to every orbit's total weighted count being ≤1. Normalizing a feasible solution gives worst error ≤1/(9D). Conversely any symmetrized mixture of error at most e>0 yields weight 1/(9e). The symmetry loses nothing by uniform random shifts of any solution.

With nonnegative orbit prices, finding the minimum weighted loss column reduces to matching words in descending price order with augmentation. Each prefix has maximum cardinality by the augmentation proof, and the weighted total is a sum of prefix counts times successive nonnegative price drops. Thus a single pass per mask prices even exponentially many columns. The exact rational simplex search in lottery.log found the three subset priors above and 27-column mixtures at the optimum (lottery-*.json). The upper and lower certificates already suffice independently of the solver.

To simplify those mixtures, fix a short list of masks. Feed d units from a source to each orbit, then use unit arcs to each (design, word) in the orbit, then to its available (design, scalar) nodes and on to the sink with capacity one per scalar per design. An integral flow saturating the source supplies exactly d listed occurrences per orbit. Repeated residual path augmentation finds such a flow if possible. On termination the reachable set cuts off the sink with every forward arc saturated and every backward flow zero, certifying maximality.

Run `python3 -B lottery.py` then `python3 -B compact.py` to search lists.

**THREE-147a.** For the actual probability row two base designs would need d=1. Both must attain all six values on the forced set to meet its upper bound. The 45 possible multisets from the nine qualifying masks all failed this flow test. Four designs with d=2 worked (compact-extra.log, reproduced by `python3 -B -c "from compact import solveit; solveit('actual',2,4)"`). For the even and odd angle rows the search succeeded on lists 116 and 749 respectively. See compact.log and small-*.json. The faster direct.py uses explicit lists, including a second successful odd-angle list. Its first actual-probability attempt used mask index 20 in place of 21 (direct-error.log) and did not meet the requested flow. These are local outcomes with no native control_outcome.

## THREE-148 — What shared randomness buys near a return

For the 90% criterion, nine angles remain genuinely obstructive under this more permissive rule. Near an odd j, the successful assignments of THREE-146 retain a uniform positive minimum separation **among listed words**, by continuity. With a sufficiently large constant multiple of ρ^(−2t) samples the extra error can be made smaller than 76/81−0.9. Away from every blind angle a deterministic assignment suffices as in THREE-141. A compactness argument gives a bounded normalized cost outside any fixed neighborhood of the even angles.

Along an approach to an even j, take the forced 108-word prior. For each design group them by equal leading projections at that angle. At bounded normalized cost, each actual law of the observations has vanishing total variation from that of a group representative by the divergence argument of THREE-141. Thus even averaging over the design gives success at most 43/54+o(1). In particular, at the near-return of THREE-144 the same gap estimate holds for **every pair** in one such group. If Nρ^(2t)≤10^56 then each total variation distance is at most √(0.01/2)<0.071. Even 43/54+0.071 falls below 0.9. The two-question schedule therefore saves a factor greater than 10^48 over this randomized one-question model.

## THREE-149 — One draw, one question, 216 pulses

Keep the shared draw of THREE-146, with actual independent endpoint trials at t=216 and a fixed budget N. The minimum count for 90% correct on every message satisfies

    195,000,000,000,000,000 < N* ≤ 340,000,000,000,000,000.

Drawing the design once saves **more than ninefold** over the best deterministic repeated question (THREE-129). Using three masks over successive trial groups saves **more than 73-fold** even against this randomized benchmark (THREE-122). The latter comparison keeps the very same one-bit report on each trial.

For both endpoints of this bracket, the two-cell comparison in THREE-114 has total variation cost below 0.00002. Indeed the smallest expected cell count exceeds 2·10^16, the same 0.000015 relative bound holds for the mask and its complement by averaging, and the covariance comparison is only one-dimensional. Use actual probabilities from exact_walk, with no truncation of harmonics. The resulting Gaussian has unit variance and mean p√(N/(v(1−v))) up to an arbitrary common shift, where v=s/9.

**Upper bound.** Run `python3 -B certify_coin.py` with hull-340-60.json. Draw uniformly from 60 designs and then from nine rotations as in THREE-146. Each design lists its mask and the words receiving consecutive decision intervals from left to right. Each record gives the word, its alternative index and the lower threshold in units of 0.0001 (null at the far left). The common reference probability subtracted before standardization is that of the first word's first alternative in static_mask.laws(216) for this mask. Unlisted words take any allowed alternative and count as errors. Conditional on the design, decode by the interval containing the centered standardized jittered count. Averaging over nine rotations is exactly averaging success over each orbit for the base design. The largest certified upper bound on any orbit's error is below 0.098094 before the transfer. The design source can be rebuilt using hull.py and coin_search.py. The certificate checks it independently using the native probabilities.

**Lower bound.** Run `python3 -B weighted_bound.py`. Place prior masses proportional to the following integers on the 12 forced orbits, in sorted order of their lexicographically smallest word (ordinary string order). Divide each orbit mass uniformly among nine rotations.

    2282 12188 4190 15846 8971 10307 2459 2001 6471 8729 15783 10772

Given a mask, sort these 108 forced words by exact yes probability. At each observation point the sum of weighted densities minus their maximum is at least the sum of minima over adjacent pairs. To see this, direct each edge away from a maximum and charge its minimum to the child. For adjacent weights a,b at standardized gap z>0 the integrated minimum is

    a Q(z/2+log(a/b)/z) + b Q(z/2−log(a/b)/z).

This follows by splitting at the crossing of the two weighted densities. Use min(a,b) at zero gap. Sum and normalize by total weight. The smallest resulting lower endpoint across all 29 physical mask shapes exceeds 0.1001803 at N=195·10^15, leaving enough margin for transfer. The prior is invariant under rotation and the laws are forced. Thus the obstruction applies to every design and any shared draw of a design.

**Numerical enclosure.** certify_coin.py evaluates Q at increments of 0.01 between 0 and 5 using SAMcalc balls at 76 trits. Integrate the exponential series through indices 99 and 100 for opposite Taylor bounds. Between adjacent knots, linear interpolation has error at most 0.01² max |Q″|/8, below 1/300000 since |x exp(−x²/2)/√(2π)|<1/4. The ball evaluation uses the segment containing the lower endpoint and adds this allowance. For any interval extending beyond that segment the same linear interpolation remainder formula uses |(x−a)(x−b)| for segment endpoints a,b. The enforced width below 0.00001 (width-check.log) keeps this product bounded by 0.01²/4 even on an overhang. Beyond 5 use [0,0.0000003], by the normal tail bound already used in THREE-131. Reflect negative arguments. The pilot algorithms below play no part in these enclosures.

### THREE-150 — Search history and controls for the shared draw

Several approaches helped find the finite example. They are retained to make the improvement reproducible. The pilots use independent floating normal approximations for optimization. The exact inputs are integer SAMcalc counts. They have no native control_outcome.

* With a single bright catalogue, nearest-mean thresholds and one uniform rotation, the best of 29 shapes in fixed_coin.log gives a worst error estimate of 0.10437 at 1,500 quadrillion and 0.08996 at 2,000 quadrillion.
* **THREE-150a.** coin_search.py moved individual words among their alternatives to reduce weighted adjacent errors and emphasized orbits with accumulated losses. It found an apparent 0.09556 upper estimate at 350 quadrillion. Pairwise thresholds could cross neighboring means. Constraining every threshold to the gap between its two means raised the estimate to 0.11452 after 364 clips (clip.log). The 450 and 550 pilots passed this weaker check. The resulting cuts and schedules are retained. The first estimate is superseded.
* **THREE-150b.** hull.py keeps just the upper envelope of the weighted Gaussian densities. Removing their common log-quadratic leaves lines of increasing slope, so discard the most recent line if its successor crosses before its own entry point. This permits a word to go unrecognized on a particular draw. Only the resulting surviving intervals and their ordered thresholds enter the certificate. The 60-design runs at 300 and 320 quadrillion fell short. The one at 340 succeeded.
* **THREE-150c.** prior.py tested the 4,095 nonempty subsets of the 12 forced orbits with equal word weights at three budgets. The subset coded by 3902 in sorted orbit bit order did not prove impossibility at 175–182 quadrillion (certify_coin.log). The full set, coded by 4095, also fell short at 175–185 (lower-extra.log, using `from certify_coin import lower` and `lower(n,4095)` for n=175,178,180,182,185).
* weighted.py repeatedly chose the best mask against a trial prior and raised the relative weights of high-error orbits. The rounded prior from its 200-quadrillion run sufficed at 195 in the rigorous overlap calculation. At 197 the same bound fell short. The exact optimum in this randomized model remains open.

## THREE-152 — Three different prices for the same almost blind observation

The 90% target falls strictly between 43/54 and 76/81. What happens if we move it? The answer even distinguishes **hitting a threshold exactly** from exceeding it.

Keep the single shared draw of THREE-146. Let N_τ(t) be the least trial count giving success at least τ for every word, 0<τ<1. Let t tend to infinity along any sequence with angular distance δ from tα to one fixed θ₀=jπ/18 modulo π tending to zero. Assume δ≥ρ^(t/2), so the angular effect dominates smaller modes and the discrete-to-normal error. Put p=43/54 for even j and p=76/81 for odd j. Then

| Target | Normalized trial cost N_τ(t)ρ^(2t) |
|---|---|
| τ<p | O(1) |
| τ=p | Θ(log(1/δ)) |
| τ>p | Θ(1/δ²) |

All three regimes concern the same masks, preparatory rules and known pulse count. Only the required reliability changes. Each angle can be approached along sequences satisfying the assumption even on a prescribed positive-step progression. Visit successively smaller open annuli around θ₀, using equidistribution to take arbitrarily late visits in each.

### THREE-153 — Reassigning a little credit to every hard word

We need an extra property of the short designs in THREE-146 for the equality case. Call the orbits of the upper-certificate subset hard. There are 12 hard orbits in the even case and nine in the odd case. Denote the number of base designs by n and listed occurrences per orbit by d. Thus (n,d) equals (6,43) or (9,76). In each base design the listed hard words occupy all distinct possible hard values by equality in the upper certificate.

Keep those assignments. Remove those occupied scalar values and use the integral flow of THREE-147 to give **each other orbit d+1 occurrences**. This succeeds without increasing n. In surplus-zero.json and surplus-half.json the alternative indices refer to the surviving lists after this removal, in the original order. This supplies a strict margin of 1/(9n) on every other orbit.

Draw a directed arrow from hard orbit A to hard orbit B whenever a listed word in A has the same value as an unlisted hard word in B in some base design. Keep the two distinct labels and the design as an edge witness. In both cases this graph is strongly connected. Run `python3 -B threshold.py` with the supplied direct and small certificates. It constructs all outgoing sets, then adds reachability via each intermediate vertex in turn. Every final set contains all 12 or all nine vertices respectively (threshold.log). This finite calculation uses SAMcalc-based exact projections throughout.

For each vertex select a directed cycle through it. Start with the decoder that reports the listed word for each scalar. Select a cycle uniformly and, on each of its witnessed design-value combinations, replace the decision by a fair choice between the listed and unlisted word. Choose simple cycles so there is at most one such change at any given design-value combination in a single cycle. Before the final uniform rotation this spends half an occurrence and receives half an occurrence at each participating orbit. The rotation distributes that balance equally to all words of an orbit. Thus every hard word retains exactly p success when the original scalar is observed without noise.

When the angle moves slightly, replace the fair choice by a comparison to the midpoint of the two now different projected means. Both words gain. That small gain is enough to pay for occasional confusion between distinct original values.

### THREE-154 — Proof of the three price laws

Test budgets N=⌈xρ^(−2t)⌉ with x≥1. Write R=√N ρ^t. Work in the one-dimensional observation of THREE-143, first retaining the **actual** mask probabilities in its means. Jitter and covariance replacement cost O(ρ^t) in total variation uniformly in x≥1 by THREE-114. Indeed the reference probabilities are bounded away from zero and one, the jitter error is O(N^(−1/2)) and the relative covariance error is O(ρ^t). Higher modes divided by ρ^t are O((ρ₂/ρ)^t)=o(δ), since ρ₂/ρ<0.85<√ρ. This estimate is for locations before multiplication by R. In particular, the finite list of distinct original values at θ₀ keeps fixed positive separation in these units. Every initially tied pair of distinct messages has new separation between cδ and Cδ in those units, with positive constants. Its leading difference is a nonzero multiple of sin(δ), by distinct complex means. Silent questions can be discarded.

For τ<p use nearest-group decoding on the listed values, with sufficiently large constant x. Its error above the ideal failure probability is bounded by a Gaussian tail tending uniformly to zero as x grows. For τ>p, every design has a subset of hard labels that coincide in groups at θ₀. For h hard words the number of distinct values on that subset is at most ph. Replacing each actual mean by its group representative costs O(Rδ) in total variation. The upper-certificate prior thus bounds success by p+O(Rδ)+O(ρ^t). This forces x of order at least δ^(−2). Conversely a fixed non-silent design has minimum separation at least cRδ for large t, so midpoint decoding achieves any fixed τ<1 for a sufficiently large multiple of δ^(−2).

For τ=p, first classify the original scalar group by proximity, then apply the cycle comparison of THREE-153 to the same observation when scheduled. The group error costs at most C exp(−c x) for positive constants. On a scheduled pair, even allowing for the group error by a union bound, the standalone midpoint comparison improves on a fair choice by at least c′ min(1,Rδ) under **both** labels. Every hard word participates with probability bounded below independently of t, by cycle coverage and uniform rotation. Other words have the fixed surplus. At x=A log(1/δ) with A large, the exponential cost and O(ρ^t) transfer are both smaller than this gain. This proves the upper bound.

Finally under the hard prior, after collapsing each group to its representative, at finite x there is a loss of at least c exp(−C x) below p. If there are fewer groups than the maximum, the missing group already gives a fixed loss. Otherwise at least two different groups have unit-normal densities a distance at most C′R apart, with integrated overlap 2Q(C′R/2) or larger. Divide this loss by the number of hard words. Integrating the normal density for one unit beyond the stated argument gives the required exponential lower bound. All constants can be taken uniformly over the finite designs. Restoring the true means and binomial experiment costs at most O(Rδ)+O(ρ^t). At x=a log(1/δ) with a sufficiently small positive constant the loss dominates. Averaging over designs cannot overcome it. This proves the remaining lower bound.

## What to try next

The first question was how to pay for fewer arithmetic operations when only a denominator is needed. It led to a separation between three kinds of readings. A denominator answers a storage question. A final digit of an exact probability can carry an entire programmed pattern across a period. A single endpoint supplies evidence about that pattern at a cost that depends on the question asked. Here are concrete extensions left open by the results.

* **THREE-155 · Fewer probe rounds.** Find the exact count between the bounds of THREE-37 when more than one batch is allowed and adaptivity is limited. With a fixed bound n on active rows and R rounds, determine leading constants beyond the solved cases of THREE-97–104. Track maximum appended length as well as calls, since the two objectives can move in opposite directions (THREE-105).
* **THREE-156 · Following the peak.** Locate all maximizing phases of the limiting profile in THREE-30–32. Determine which of the fixed-order Rényi estimates of THREE-17–20 remain uniform as the order grows with the smoothing time. The largest atom provides an independent endpoint for comparison.
* **THREE-157 · Short programs.** For 27 sites, find the least number of jumps needed to realize all 17-trit messages with the common all-plus display, common continuation signature and one fixed unit pulse. The construction in THREE-73 already gives a concrete upper bound. For multiple digits the corresponding shortest counted programs of THREE-61–66 are unknown in general.
* **THREE-158 · Count larger displays.** Can the low-order unit-label calculation of THREE-96 be replaced by a recurrence to count all one-trit displays on 81 sites? The counts for 3, 9 and 27 sites already rule out the simple power extrapolation.
* **THREE-159 · Optimize the observer.** At 216 pulses close the gap between the fully adaptive capacity obstruction in THREE-134 and the two-stage design in THREE-133. The exact integers inside the fixed-endpoint, preplanned and single-question brackets remain undetermined. An especially accessible starting point is the weighted-prior obstruction of THREE-149.
* **THREE-160 · From limiting frequencies to a finite calendar.** THREE-142 gives the limiting tail on every progression. Quantifying the accuracy over a particular finite range of pulse counts would make the viewing angles useful in planning observation dates. THREE-152 treats distances at least ρ^(t/2) and makes no assertion about whether smaller distances occur infinitely often.

## THREE-161 — Reproduction and proposed upgrades

For an offline start, the complete program in THREE-151 uses just the supplied SAMcalc 3.0 file and Python. The code mapping and digest appear in THREE-02. The larger calculations separate native numerical operations, external combinatorial searches and independent approximations where they occur. The C++17 enumeration of THREE-96 is separate, and the design pilots in THREE-117 and THREE-120 use NumPy. Reading the archived SLC returns needs no service. Submitting new native tasks requires a live runner and unused keys. THREE-10, THREE-57 and THREE-112 identify the six live calculations, including both stages of the rare-event comparison.

The first proposed upgrades are a reusable scale summary, a counted-row evaluator with two guard trits and a Duck Essentials view separating computed probability digits from observed site labels. The shortest way to make the discovery accessible today is to distribute the small code of THREE-151 with the engine. The ten entries in UPGRADE_INDEX.md connect possible changes to tests, failure examples and current operations. These are interface and implementation proposals only.

The reading notes in READING_NOTES.md identify the original volumes by section and line. The earlier drafts initial-body.md, opening.md and intro-extra.md are retained for provenance. REPORT.md contains the current statements. The original circulant design demonstration was rebuilt from its recorded derivation after a filename collision (THREE-15a). The offline viewer's logic was exercised in Node. The two attempted graphical previews failed at browser or display startup (THREE-108–109), so visual rendering remains unchecked. Both limitations concern the accompanying files. The numerical example in THREE-151 runs independently of the viewer.

### A practical upgrade order

| Requested answer | Present working route | Proposed change |
|---|---|---|
| What precision will a continuation need? | THREE-01, 05, 08 | Return a reusable summary with an explanation of each exposed level. |
| What are the final k trits? | THREE-64–66 | Accept counted rows and store two guards between normalized products. |
| Can I see the fifth step reveal the message? | THREE-151 | Add a live nine-site Duck Essentials lesson with an editable error. |
| Can I request a display directly? | THREE-44–48, 61–63, 73 | Return a counted program with a replayable certificate and the construction's range. |
| Which sites tell time? | THREE-74–87 | Expose onset, period, ambiguity and sensor cost separately. |
| Must I allocate the whole ring? | THREE-24–27 | Recognize the explicit jump family and offer local or histogram output. |
| Which messages align? | THREE-138–140 | Add exact six-coordinate arithmetic for ninth-root phases. |
| When will the viewing angle almost return? | THREE-144 | Provide certified inverse tangent and checked continued-fraction steps. |
| What is the price of changing the question? | THREE-122–135, 149 | Support certified normal-tail bounds and an explicit observation schedule. |
| Can I replay the numerical evidence? | THREE-10, 57, 112 | Export full integer operands and complete receipts beside short displays. |

### Record check

The companion RESULTS_INDEX.md contains 168 entries, including controls, intermediate corrections and open questions. The file inventory in reconcile.log checks IDs in both directions, local paths, handoffs and the match between submitted and returned operands. All six live operations completed. None returned a control_outcome. The index distinguishes those calls from local controls. The record check reads saved artifacts only. In the companion folder `sha256sum -c SHA256SUMS.txt` checks the archived files. The digest list excludes itself, the index, runner helpers and hidden runner state.
