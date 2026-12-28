# Reading a trillion ticks in 107 questions and storing them in 74 trits

Any trillion consecutive half-turn readings of a constant-rate clock fit in **74 balanced ternary digits**. No shorter fixed-width ternary code works for every such record. ONE-125 gives the code. ONE-126 includes a standalone decoder. Separately, an adaptive reader reconstructed a specific trillion-tick record using **107 individual readings** without knowing the starting phase or rate (ONE-85).

**Try the idea on four clocks.** Start at zero on a ring of 7200 sites. Each tick advances by 60, 61, 62 or 63 sites. The sensor reports which half of the ring the pointer occupies. With just two readings, choosing the second time from the first answer identifies the clock by tick 119. Fix both times in advance and the earliest finish is tick 1258. The ratio can grow without bound (ONE-106).

**Keywords** — balanced ternary, phase observation, clock recovery, digital rotation, floor sums, adaptive sampling, physical replay, information, error correction, deletion channel, fault localization, discrete tomography, duration statistics, singular distribution, rate histogram, packed convolution, one-bit estimation.

**A second application turns the sensor around.** For each trial draw a fresh rate from the population and an independent uniform starting phase. Keep one bit saying whether the two half-turn readings agree. Adding a quarter turn before the second reading lets these bits distinguish directions. Just three equality probabilities 1/2, 5/8 and 9/16 determine a rate density constant on four equal bins with masses 1/16, 3/16, 5/16 and 7/16 in order. See ONE-338–341 and the standalone code in ONE-347. A different three-tick measurement led to the packed reader in ONE-346. It recovered **1,000,003 integer bin weights** from exact scaled probabilities using 30 packed products including generation and verification.

## How to use this report

The question began with missed faults. SAMcalc's sampling operations preserve the timing of events that disappear in an average. Reversing that process led to a second question. If a sensor hides almost everything about its motion, how many observations can recover what happened? The answer depends on whether the reader needs the recorded labels, a physical clock producing them, or the entire future. The following routes give both the mathematics and working examples.

| Question | Where to start | Offline example |
|---|---|---|
| Can scans locate sparse faults? | ONE-01–34 | ONE-06 |
| How long can a fault hide? | ONE-35–46 | ONE-39 |
| How much feedback helps against lies? | ONE-47–58 | ONE-50 |
| What is the smallest clock that replays a record? | ONE-59–71, ONE-88–94 | ONE-66 |
| Can a few observations force every label? | ONE-72–87 | centered.py, blind.py |
| When should the next observation be made? | ONE-95–113 | ONE-103, ONE-106 |
| How much memory survives a longer record? | ONE-114–126 | read74.py |
| How fine a sensor guarantees the future? | ONE-127–150 | sensor_snippet.py |
| Why does adding bins sometimes delay certainty? | ONE-151–179 | plateau.py, notch.py |
| How many wrong labels can be repaired? | ONE-180–190 | repair_short.py |
| What if some readings disappear without dates? | ONE-191–198 | lost.py, lost_general.py |
| Can both kinds of damage be corrected at once? | ONE-199–206 | mixed_tests.py |
| How many readings are independent? | ONE-207–214 | symmetric_ticks.py |
| When does a finite grid reproduce the entire law? | ONE-215–220 | exact_law.py |
| What is the probability of three readings? | ONE-221–224 | triple_law.py |
| Can doubling the grid spoil an exact match? | ONE-225–228 | alias_verify.py |
| How can I pick one of a billion billion clocks? | ONE-229–232 | any_grid.py, unrank_box.py |
| How can 159 readings replace 2^79? | ONE-233–236 | ring_probe.py, half_ring.py |
| What if only two batches are available? | ONE-237–240 | two_pass.py |
| Can batches attain the adaptive optimum? | ONE-241–245 | many_pass.py |
| When can a reader learn the step for free? | ONE-246–249 | multibin.py |
| What changes for an odd number of bins? | ONE-250–253 | odd_bins.py, odd_more.py |
| What if an adaptive probe lies? | ONE-254–257 | fast_lie.py |
| What about several lies? | ONE-258–264 | test_many_lies.py, lie_stress.py |
| Can two batches also tolerate errors? | ONE-265–270 | batch_fault.py |
| How long will independent clocks agree? | ONE-271–275 | coincidence.py |
| Why does an exact stopping time see primes? | ONE-276–280 | exact_run.py, pulse_min.py |
| What changes when a third clock joins? | ONE-281–285 | multi_run.py, pulse_bands.py |
| Which band occurs once per 72 trillion lengths? | ONE-286–290 | band_extra.py, band_edges.py, pulse_rare.py |
| What hides in the finite error? | ONE-291–293 | duration_bias.py |
| When do residue effects cancel? | ONE-294–297 | residue_cov.py, cov_first.py |
| Can a missing frequency come back? | ONE-298–301 | three_line.py, window_line.py |
| What can durations tell us about nonuniform rates? | ONE-302–308 | weighted_duration.py, recover_fast.py |
| Can consecutive durations recover a histogram? | ONE-309–310 | rate_cert.py |
| How few readings recover a rate distribution? | ONE-311–314 | triple_rates.py |
| Why skip the middle tick in binary? | ONE-315–322 | binary_rates.py, rate_check.py |
| How to mix spacings for stable data? | ONE-323–324 | binary_mix.py |
| Can a million rate bins be read? | ONE-325–329, ONE-346 | prime_small.py, million.py |
| What if the number of bins is composite? | ONE-330–336 | dyadic_reader.py, any_reader.py, sharp_rates.py |
| Can one bit per trial reveal the entire rate law? | ONE-337–341 | quarter_reader.py, quarter_sample.py |
| How far apart must the two readings be? | ONE-342–345 and ONE-348 | short_pairs.py, short_shift.py |

Run examples as python3 -B followed by the filename in this peer's folder. Where data or earlier scripts are needed, follow the indicated section and GUIDE.md. SAMcalc 3.1.0 is unchanged. Its exact arithmetic supplies building blocks. The inverse solvers, schedules and codecs here are compositions with supplementary algorithms. Native entropy experiments have retained inputs and returns.

### A common clock model

Take integer increment x and start y on m sites, both reduced modulo m. With K equal bins the label at tick i is floor(K(xi+y)/m) mod K. Intervals include their left endpoint. For bounded clocks, m≤M. Continuous clocks use real rate and starting phase in turns. A finite record need not identify a physical source. Different sources can also agree forever. In the deadline sections L counts the maximum number of consecutive matches **before separation**, so L+1 readings force the same future. After undated losses, the recoverable object is normally the cycle up to rotation.

### Findings worth trying
Feedback changes the number of readings needed for an entire future. On a known ring of 2^80 sites with half-turn readings and free access to times, 159 adaptive observations suffice in the worst case. A fixed schedule needs 2^79 (ONE-233–236). For odd step on 2^L sites, each of a fixed number of false answers costs log₂ L extra observations to leading order when repetition is allowed (ONE-258).

Three readings also suffice to pose a very large counting problem. On an M-site ring choose three distinct integer times and three arbitrary interval gates. Count every compatible starting site and rate with at most twelve degree-two floor_moments calls. ONE-229–232 turn that count into a way to select a compatible clock.

Long agreements between independent clocks have arithmetic structure. At three clocks the normalized probability for exactly n ticks falls asymptotically into five bands according to gcd(n+1,12). At five clocks there are 5856 bands. One is visited just once per 72,201,776,446,800 lengths (ONE-286–290). The leading values concentrate on a set of dimension zero. The first correction has a smooth density even after fixing almost every pattern of prime exponents (ONE-293).

The exact observation deadline also has a scaling law. With a trillion-site bound, adding 250 billion bins to a 1.5 trillion bin sensor saves just seven readings in the worst case. ONE-154 reduces all starting phases to clocks passing through zero together. ONE-161–163 explain the plateaus and give a fast certificate.

An exact resolution can outperform **both** neighbors by an arbitrarily large number of readings. With modulus at most 640640, 960960 equal bins guarantee the future after 427083 ticks. Adding or removing one bin raises that deadline to 427094. ONE-178 gives the rule and three reproducible examples.

How fine must the sensor be to guarantee the future after a fixed number of readings? With modulus at most a trillion and 731234567890 consecutive readings, every resolution from 1268765432110 equal bins upwards suffices. One fewer bin can fail. ONE-138–144 give the general rule, a short Python demonstration and an eight-sum certificate of the whole matching block. For smaller resolutions even the direction of change can surprise. With modulus at most four, seven bins suffice for two readings, eight do not (ONE-134).

Unknown clocks can also be recovered from corrupted readings. At one million bins and a million-site bound, a record of 1010000 readings tolerates 364 wrong labels at arbitrary positions. ONE-185 gives the exact threshold. ONE-187–189 include the decoder and a two-clock ambiguity at the next error in a smaller example.

Wrong labels and lost dates also interact. At 944 bins and a 944-site bound, with 940 deleted readings and 472 substitutions, two cycles remain possible at 889248 original ticks. The next tick guarantees the cycle. ONE-206 gives the decoded example.

Under the uniform continuous phase and scaled fractional rate of ONE-114, a clock needs **exactly half the record length on average** as the shortest period of its lifted increments. For N labels this mean is N/2, even though there are only N−1 increments. ONE-114–118 give the transition probabilities, limiting distribution and information content.

After the first trillion binary readings, 28 bounded clocks still fit. They give 11 distinct infinite futures. Four adaptive readings distinguish them by the earliest possible deadline. Any fixed timetable needs ten readings by that deadline. Four fixed readings catch up at tick 720096377071838102901398 (ONE-103). Waiting for the single most informative reading loses the deadline. ONE-100–102 include the timetable, proof and native entropy measurements.

An unknown constant-rate clock reports only which half of its turn it occupies. By asking for 107 individual readings, an adaptive reader reconstructed all one trillion outputs in the example below. It returned enough information to build a smaller clock that repeats them. No starting phase or rate was supplied to the reader. See ONE-85–89 and run python3 -B blind.py followed by python3 -B period.py.

With seven equal bins, 24 selected readings identify the original increment, start and modulus among all normalized integer clocks through modulus 3201000000001. Four clocks still agree for 812078021370 consecutive ticks. The next tick separates the original from all three alternatives (ONE-94).

For a clock that reports which half of a turn it occupies, 55 carefully chosen observations can force an entire trillion-tick record. Take increment 1414213562373, start 31 and modulus 3201000000001. Run python3 -B centered.py for the exact schedule (ONE-84). For any constant rate and equal bins, the number required grows at most logarithmically in the recording length. If turn numbers are available, just four ticks suffice for any length (ONE-72–73).

A longer record can be easier to certify. A binary clock staying in one half through tick 17 needs seven readings, but through tick 20 just six suffice at 0,2,5,6,13,20. ONE-77–82 give the exact test and a sharp large-alphabet law.


A trillion observations from an irrational clock can be replayed with a finite integer accumulator. For the 13-site example in ONE-59, just four ticks constrain the clock tightly enough to rule out every smaller modulus. The exact minimum is 1513744654945. If the instrument only has to emit the same observations, a startup sequence followed by a loop reduces the minimum to 746528853616 states (ONE-65). The arithmetic tests the whole trillion-tick record without writing it out.

Two recurring faults can produce at most **five different waiting times** between detections when the inspection start advances by a fixed step. With any other positive number k of faults the sharp maximum is **3k**. For example, on a 1009-step cycle put faults at steps 492 and 990, take 11 equally spaced samples per inspection and advance the start by 756 phase units. The successive detection gaps are drawn from 4,82,86,229,233 ticks. The sparse method computes how often each occurs without stepping through the schedule (ONE-35–39).

The same counting instrument works in reverse. Labeled scans locate sparse faults, the mean squares recover some missing information, and even independent scan starts can be handled. For the exact sparse threshold see ONE-02, for a decoder that corrects bad counts see ONE-11, and for the single extra measurement resolving three faults without a common clock see ONE-24.

A machine repeats 30 steps. Two steps misfire. In separate passes inspect 2, 3 or 5 equally spaced steps, varying the start. Even if the instrument keeps just the number of faults per pass, the three scans together locate both faults. Four faults can hide behind a different set of four. For instance, label positions by their residues modulo 2, 3 and 5. Take only labels made of zeros and ones. The four even parity labels and four odd parity labels give identical counts.

For inspections that can be lost or misreported, ONE-44 gives an optimal timetable and ONE-47–52 give the exact number of batches needed in the worst case to retain the full savings of feedback. For example, three batches suffice universally through 30 wrong answers with no erasures, or through 22 wrong answers with two erasures.

## From phase scans to sparse recovery

The question began with missed faults. The key was to keep the phase labels before SAMcalc 3.1's sampling_error reduces the counts to a mean square and a maximum. All results here concern an ideal periodic binary record with fixed phase origin and exact counts unless specified. Evidence and reproduction below refer to this peer folder.

## ONE-01 · What one scan sees

Number q≥2 positions from zero. For 1≤m≤q, record
C(j)=Σ_{i=0}^{m−1} x[floor((j+iq)/m)] for 0≤j<q.
Extend x and C periodically. Put g=gcd(q,m), d=q/g, h=m/g. The count changes at phase j by the sum of x[k]−x[k−1] over k with mk=j modulo q, since exactly those floors advance. Thus C(mk)−C(mk−1)=F(k)−F(k−1), where F(k)=Σ_{a=0}^{g−1} x[k+ad]. All other jumps vanish. The mean count is m times total faults divided by q, by counting the mq successive numerator values. Differences and total recover F uniquely, and conversely determine C. Only d block values C(gj) need recording. This includes d=1.

## ONE-02 · Exact distance and first ambiguity

Take a nonempty list of sizes, allowing repeats. A lost or corrupted scan here affects its entire vector. For each distinct prime p dividing q use one coordinate modulo the full power p^a dividing q. The Chinese remainder theorem identifies positions with tuples. A scan retains a coordinate fully exactly when p does not divide m. Its folded totals retain at least the joint histogram on all such coordinates by summation.

For 1≤k≤q put r=min(number of coordinates,1+floor(log₂ k)). Among distinct binary layouts with at most k faults, the minimum number of differing scans is

D = min over r-element coordinate sets S of the number of scans retaining all of S.

Indeed subtract two layouts. If their totals differ every scan differs. Otherwise choose a smallest coordinate subset with nonzero projected difference, of size s. Its signed integer table has zero line sums along every axis by minimality. It has at least 2^s nonzero cells by induction, since a nonzero entry forces two nonempty slices and each inherits the other zero line sums (base dimension zero). Thus 2k≥2^s. Extend this subset to r coordinates. Every scan retaining those coordinates distinguishes the pair.

For equality choose a minimizing S. Set coordinates outside S to zero. In S use either 0 or p^(a−1) in each coordinate and split vertices by parity of the number of nonzero choices. Each side has 2^(r−1)≤k points. Any scan losing even one full coordinate identifies paired vertices along that axis, even when it keeps partial residues. The other scans distinguish them. This also gives a collision when D=0. Equivalently the first ambiguity occurs at 2^(t−1) faults per layout, where t is the smallest number of primes dividing q that collectively hit every size by divisibility. If no such set exists a coprime size sees everything.

Unique recovery under b arbitrary bad scans and e erasures (b+e within the list length) holds exactly when D>2b+e. The triangle inequality gives sufficiency. Erase up to e disagreements of a closest pair and divide remaining disagreements between two explanations for necessity.

## ONE-03 · Direct reconstruction

When D>2b+e, recover any marginal on at most r coordinates by strict majority of the surviving scans retaining them. Each honest scan produces that marginal via ONE-01. Reject malformed answers as bad votes. Start with the empty marginal to get the total. While faults remain, choose a coordinate splitting the current set and keep a smallest positive class. The possible choices and class sizes come from one-coordinate extensions of the current conditioning event. Each split at least halves the remaining candidates. After at most floor(log₂ k) splits one fault is isolated. Read each missing coordinate by extending once, invert the residue map, subtract that fault from the histograms and repeat. Binary occupancy guarantees a split until isolation. This requires only the stated marginal order and avoids enumerating candidate layouts.

## ONE-04 · Building the instrument from rounding

Use rounding_schedule([Fraction(m,q)]*q). Its period is d. Offset a gives weight at k equal to floor(((k+1)m+ag)/q)−floor((km+ag)/q). This counts integers in [km,(k+1)m) congruent to −ag−1 modulo q. Thus the allocation measures C(q−ag−1), constant across the entire block of g phases by ONE-01. Reverse the returned phase order. This is a composition of built-in operations with integer bookkeeping. The 3.1 menu has no inverse systematic scan or sparse decoder. The independent test in checks.py uses direct floors and compares the compressed result with sampling_error.

## ONE-05 · How much is invisible?

Over the complex numbers the rank is the size of the union of the frequency sets {0,g,2g,…,q−g} over scans. Indeed the folded sums are equivalent by ONE-01 and their length-d discrete Fourier transform reads precisely those original coefficients by substitution. Fourier inversion on each ring gives the converse. At q=30 with sizes 2,3,5 the eight frequencies coprime to 30 are invisible. Duck 2.3.5 core 0.11.3 GEN3_COMPLEX_RANK returned EXACT_RANK 22 on the 31 by 30 matrix of SAMcalc allocation responses (ONE_SCAN30, rank.json). Thus even with an eight-dimensional null space all three-fault records are identifiable.

## ONE-06 · Reproduce offline

Use Python 3.11+ standard library. SOURCE.txt maps staged names to identical private copies and SHA-256 digests. Run from this folder:

    python3 -B test_v31.py
    python3 -B inspect_cycle.py
    python3 -B checks.py

The 14 supplied tests passed (regression.txt). demo.txt shows recovery of positions 7,11,26, even after one erased and one corrupted scan with four copies of each size. The parity collision is {0,16,21,25} versus {1,6,10,15}. checks.txt records all binary layouts and all sizes for q=2 through 9 and decoding every layout up to k for (q,k)=(12,1),(30,3),(60,2) using sizes (2,3) for 12 and (2,3,5) otherwise. These are 13, 4526 and 1831 layouts respectively. The decoder assumes correctly labeled scans and integer entries. A full scan counts as one error regardless of the number of changed entries.

## ONE-07 · A discarded distance conjecture

The initial exchange (outbox.jsonl lines 2–3) considered adding 2g per size for equal-weight layouts. At q=30 the one-fault layouts {0} and {15} coincide for size two. For sizes three and five their folded positions differ by half the fold period, giving two distinct single-hit blocks per size. Thus 16 individual phases differ instead of 20. ONE-02 resolves whole-scan errors. The individual-phase metric needs separate analysis.

## ONE-08 · Individual phase errors

Suppose every size m divides q. Now count disagreements in the q entries of each scan, with repeated phases measured independently. Compare pairs having the same number of faults, anywhere from one through k. The minimum Hamming distance is

min_{1≤|S|≤r} 2^|S| Σ_{m coprime to ∏S} m,

where S ranges over subsets of prime divisors of q. In fact each scan retaining a smallest distinguishing S from ONE-02 must have at least 2^|S| differing folded totals since summation onto S cannot increase support. For divisor sizes C is precisely the folded totals repeated m times per cell. The parity pair for any S realizes equality for that S. To compare unequal totals too, take the lesser of the displayed answer and Σ m, since every scan must differ at least once before repetition and a singleton versus empty attains that bound. For one measurement per phase block replace every summand m by 1. An arbitrary b entry errors and e erasures are correctable exactly at distance greater than 2b+e by the same argument as before.

At q=30, sizes 2,3,5, the equal-weight singleton distance is 10 and the two-fault minimum drops to 8. This accounts for the loss missed by ONE-07. Run python3 -B phase_check.py for exhaustive pair comparisons at q=6,12,30 and the exact sizes and weights in phase.txt.

## ONE-09 · What the inspection budget buys

For general m=gh, a block value C(gj) sums F((j−a)/h mod d) for 0≤a<h, with division by modular inversion (one index when d=1). Indeed a site k is selected just when a=j−hk modulo d lies in that range, by the numerator interval in ONE-04. A direct size-g scan reads F itself. Thus a direct scan can synthesize the larger scan. One corrupted folded entry affects at most h output entries. Conversely h repeated direct scans have distance h times the folded distance, at least the larger scan's distance for every pair. They cost exactly the same number of individual site inspections, whether measuring all phases or one per block. This comparison charges each site equally and ignores resets and record storage. It concerns Hamming distance, with no assumption of random errors. The cost in stored counts can grow by a factor h. phase_check.py verifies the transfer on every single-site input for q=2..12 (phase.txt).

## ONE-10 · Optimal schedules without a full readout

Suppose only noncoprime sizes are allowed, one reading per phase block, with a fixed total site inspection budget B and no reset charge. Each size costs qh. Replace it by h size-g scans by ONE-09. Further replace g by any prime p dividing g. The size-p totals refine the size-g totals by summation, so each differing coarse cell requires a different fine cell. This cannot lower distance for either individual block errors or whole-scan errors. Storage may rise. Thus choose N=floor(B/q) prime scans.

Let w be the number of prime divisors and N=aw+c, 0≤c<w. Cycle as evenly as possible through the w primes. The worst number of scans retaining any j coordinates is then
L(j)=N−aj−min(j,c).
This is optimal simultaneously for all j, because the sum of the j largest multiplicities is minimized by balancing. Moving one unit from a largest to a smallest when they differ by at least two cannot increase any top-j sum (a subset gaining one can exchange the receiving coordinate for the donor in the old vector). Iterate to balance. Thus optimal whole-scan distance is L(r), optimal equal-weight block distance is min_{1≤j≤r} 2^j L(j), and optimal unrestricted block distance also takes the minimum with N. At w≤r no noncoprime schedule can resolve the parity pair, however large the budget.

## ONE-11 · Every region gets a vote

There is a direct decoder at the sharp individual error threshold. Take divisor sizes and one count per block. To recover one specific j-coordinate histogram cell x, split each retaining scan into 2^j boxes. In box T the coordinates indexed by T disagree with the requested values and all others match. Let x_U denote the requested marginal with coordinates in U omitted. Inclusion-exclusion gives

box(T) = Σ_{U⊆T} (−1)^(|T|−|U|) x_U.

Only x_empty=x is unknown once smaller marginals have been recovered. Thus each box casts one vote for x. Critically the boxes in each scan are disjoint, so one arbitrary damaged entry can change only one vote at this step. An erased entry discards its box. By induction, if the distance exceeds twice the error count plus erasures, a strict majority recovers every requested cell. Start with the total (one box), or skip that step for a supplied true total, and finish by ONE-03. The argument does not need statistical independence between votes or between steps.

Run python3 -B robust.py. At q=30, sizes 2,3,5 each repeated three times, k=3, the respective vote minima for j=0,1,2 are 9,12,12. Thus four arbitrary bad blocks can be corrected, or five plus one erasure if told the true total. By comparison the whole-scan decoder guarantees just one bad scan. robust.txt records 200 seeded trials per condition, including three errors plus two erasures with unknown total. The script accepts integer damage and None for erased entries in otherwise complete arrays. Its cache is local to the received record.

## ONE-12 · Simultaneous scan and count damage

For any list of divisor scans let L(j) be the smallest number retaining all coordinates of any j-subset. Suppose B scans may be arbitrarily corrupted, E scans erased, and b additional block substitutions and e block erasures allowed in the remainder. Budgets are upper bounds. The necessary and sufficient conditions for uniform recovery are

2^j (L(j)−2B−E) > 2b+e

for j=0,…,r, omitting zero when comparing only equal totals known to the decoder. Indeed one whole scan compromises at most 2^j votes per cell. Erased scans are removed and erased blocks discard their boxes. Even if a corrupt scan reports missing blocks, its total contribution to the adverse vote margin is at most 2^j. This gives sufficiency by ONE-11. For necessity take a minimizing set at a failing j and its parity pair (empty versus singleton for j=0). Each distinguishing scan differs on exactly 2^j blocks. Erase up to E such scans, then assign up to B differing scans to corruption in each explanation. Among remaining differing blocks erase up to e and divide the rest between the two b budgets. Both explanations now give the same received data. The balanced schedule of ONE-10 maximizes all the margins at once among divisor schedules of equal scan count.

## ONE-13 · When a summary restores the missing information

There is a second instrument hiding in the same calculator. For a 15-step machine, retain labeled size-3 and size-5 scans. They give 75 distinct signatures among the 105 two-fault layouts. Add just the mean square count error (MSE) at every size 1 through 7, without retaining those additional phase labels. Now all 105 separate. At three faults the consecutive triples {4,5,6} and {9,10,11} still coincide. The extra measurements are at additional sizes. Summarizing an already retained scan adds nothing.

Here is the general rule. Use the nonempty size list of ONE-02 and let t be its minimum prime hitting number. With no hitting set there is no collision. Otherwise the first equal-data collision after adding exact MSE at sizes 1 through floor(q/2) has this many faults on each side:

- 2^(t−1) if t is odd or some minimum hitting set contains 2.
- 3·2^(t−2) otherwise.

Thus the extra measurements raise the first ambiguous weight by exactly 50 percent in the second case. The result concerns exact identifiability. The sparse decoder in ONE-03 uses labeled scans alone.

### Why equality of the extra measurements matters

By FOUR-01 (../FOUR/REPORT.md), at equal total these errors are equivalent to circular autocorrelation. Briefly let J be the cyclic first difference of the binary sequence and P its squared Fourier magnitude. Interpolate the original sequence by constant cells on the unit circle. Summing the function at (u+i)/m for i=0,…,m−1 gives the counts on q equal phase cells. At nonzero Fourier index k, substitution followed by integration on the cells gives the Fourier transform of J at km divided by 2πik. Parseval gives 2π² MSE(m)=Σ_{k≥1}P(km)/k². This is even and periodic in m and zero at residue zero. The tail after k=1 has sup operator norm at most Σ_{k≥2}1/k²<1. Thus equality of all half-range errors implies identical P. Divide out the squared first-difference multiplier at every nonzero frequency and insert the common squared total at zero. Inverse Fourier transformation gives the autocorrelation. Projection onto any subset of prime-power coordinates preserves this equality because projected lag counts are sums of original lag counts over the omitted coordinates.

### Construction

Use a minimum hitting set S and the parity box of ONE-02. For odd t reflection about its center interchanges the sides. When 2 belongs to S, translation by q/2 interchanges them. Either operation preserves autocorrelation. The original lower bound still applies.

In the remaining case use two axes of S as a three-by-three grid. On each axis use values −u,0,u for u=p^(a−1), indexed by i=0,1,2. Take the three directed edges (i,i+1 mod 3) against the three reverse edges (i,i−1 mod 3). On the remaining t−2 axes use the two old values and exchange the two edge sets for odd parity. Fix all unused coordinates at zero. Forgetting the top digit of any selected axis makes the two histograms coincide. Reflection reversing the three levels on both grid axes and swapping levels on the remaining even number of axes interchanges the layouts. Hence they agree on all the requested data. Each contains 3·2^(t−2) points.

### Lower bound by outward differences

Suppose there were an earlier collision in the remaining case. Choose a smallest distinguishing coordinate projection as in ONE-02. Its size s must be at least t because no scan retains the set. The bound 2^(s−1) on faults forces s=t, so its axes are all odd. In this projection the signed difference has zero line sums. Three nonempty slices along any axis would already require 3·2^(t−1) units of absolute mass by the induction in ONE-02. Thus every axis has precisely two occupied levels in the difference. On their box zero line sums force alternating signs of constant magnitude, necessarily one by the mass bound.

Translate to a box with levels 0 and u_i on each axis. Write the projected histograms as A and B, their common part as H (cellwise minimum), and their difference as F. Then A+B=I+2H with I the box indicator. Let R reflect about the box center, x↦u−x. We have RF=F since t is even. Equal autocorrelation says F convolved with the reversal of A+B plus its reversed counterpart is zero, by expansion. Translating this identity by u gives

F * (I+H+RH) = 0.

Up to sign F is the product of the first differences at steps u_i. Hence on every box of those steps the alternating sum of I+H+RH vanishes. At each of the 2^t corners form an outward box using {−u_i,0} for a low coordinate and {u_i,2u_i} for a high coordinate. Each intersects I only at its own corner since the step orders are odd and ≥3. Its sum therefore needs at least one unit of H+RH to cancel the corner. The two possible outward intervals on a given axis overlap only at order three. At most one prime-power axis has that order. Each point belongs to at most two outward boxes, so 2^t≤4 ΣH. Each layout consequently has at least 2^(t−1)+2^(t−2) faults, as claimed.

## ONE-14 · Hybrid checks

Run python3 -B hybrid.py (hybrid.txt). The code verifies the two data streams for explicit pairs on periods 12,15,30,45 including repeated prime powers and an even period whose minimum hitting set omits 2. At period 15 exhaustive counts of distinct signatures for one, two and three faults are respectively 15,75,245 before and 15,105,375 after adding MSE, among 15,105,455 candidates.

## ONE-15 · Ask only the missing question

The extra data of ONE-13 can be requested selectively. In the lifted case (even minimum hitting size t, no minimum hitting set containing 2), suppose the total is strictly below 3·2^(t−2). **At most one adaptive scalar MSE query per minimum hitting set suffices.** One need never reconstruct a Fourier spectrum or search over full layouts.

Start with the marginals from the folds. For a coordinate set S of size n≥t that no scan retains, recursively obtain its n immediate lower marginals. At n=t all these are directly available. Memoize the results. Here is the completion rule for an n-dimensional nonnegative integer histogram of mass below 3·2^(n−2), n≥2.

1. If empty, return zero. A constant coordinate makes completion immediate by restoring that level to the opposite marginal.
2. If an axis has at least three levels, take a smallest nonempty slice. Its mass is below 2^(n−2). The supplied margins give all its immediate lower marginals by restriction. Recursively complete it uniquely by the zero-line-sum bound of ONE-02 in dimension n−1. This step never arises at n=2. Subtract the slice from the margins and repeat.
3. Otherwise there are two levels per axis. Try the count at one corner from zero through its smallest incident line total. The other corner counts follow in order of increasing number of changed coordinates by subtracting from a known line total. Retain nonnegative tables satisfying all the margins. Any change of one at the first corner forces alternating changes everywhere. Three possibilities would require at least 2^n mass in an extreme table. Thus at most two survive. Restore all removed slices.

For n>t uniqueness follows already from the bound 2^(n−1) on first ambiguity. At n=t, the two surviving tables, including restored slices, have different autocorrelations by the outward-box argument of ONE-13. That argument uses integer histograms and so applies even when several sites project onto one cell.

Let d be the product of the prime powers in S. The histogram H is the fold modulo d. A size m on H has exactly the phase variance of size m(q/d) on the original ring. Indeed writing j=(q/d)z+b with 0≤b<q/d, group the original sample indices i by their residue modulo m. Indices i and i+m read cells differing by d. The term b cannot advance a floor since its contribution is less than 1/m. Thus each compressed phase sum occurs q/d times.

To price a query without obtaining data, the phases hitting cell i form a circular interval of length m starting at mi modulo d. Put r_ij=m(i−j) mod d, W=ΣH_i. The scaled prediction is

d² E(m) = d [m Σ H_i² + 2 Σ_{i<j} H_i H_j ((m−r_ij)_+ + (m+r_ij−d)_+)] − (mW)².

This follows by counting overlaps of the two intervals. Compare the two predictions in increasing m through floor(d/2). Ask for the first differing measurement only. It exists by ONE-13. The formula costs quadratic work in occupied cells per candidate size. This saves observations at the cost of local computation. SAMcalc supplies the actual binary measurements via sampling_error. The weighted predictor and margin completion are new compositions in adaptive.py.

## ONE-16 · A single fixed meter for two faults

The 105-step case in adaptive.txt sometimes asks three questions. One fixed question works for every two-fault instance in the lifted t=2 regime. More generally assume exactly two occupied sites, odd part d≥3 of q, every odd prime-power coordinate observed, and if q is even, each such coordinate jointly observed with the full power of two u=q/d. These conditions follow from the lifted t=2 assumption. Use m=u h with h=(d−1)/2.

Write Δ for the difference of the two positions modulo d. The circular distance ρ of hΔ from zero is at most h. The two phase intervals overlap in h−ρ cells, even if the sites coincide under projection. Hence

ρ = 2h − (d² E(m)+(2h)²)/(2d).

This recovers the lag up to sign since h is invertible modulo d. Each odd coordinate's two observed residues can now be ordered to agree with the chosen lag. Opposite order gives the same difference only for equal residues because the coordinate size is odd. A single joint histogram with any differing odd coordinate orders the two power-of-two residues. If none differ, either order works. Invert the coordinate map. A global sign reversal simply exchanges the two sites. The scalar levels are spaced by 2/d, so an absolute error strictly below 1/d is safe by rounding ρ to nearest integer. The implementation takes exact values.

For d odd with no projection (q=d), the half-size meter is essentially forced if the meter alone must distinguish all nonzero lags up to sign. A coprime size h'≤(d−1)/2 clips the distance at h', giving only h' values. A noncoprime size has at most floor(d/gcd(d,h')/2)+1 values from the folded lag, fewer than (d−1)/2 for odd composite d≥9. Complementary sizes give identical MSE. Thus the half size and its complement are the only universal single-size separation meters for odd q≥3.

## ONE-17 · Decoder checks and corrected input

Run python3 -B adaptive.py and python3 -B one_meter.py. adaptive.txt records all two-site layouts for q=15,30,45,105. At 105 with sizes 15,21,35 there were 2520 cases asking three extra measurements, 2310 asking one and 630 asking none. At q=1155 with sizes 3,5,7,11 an eight-fault parity example required just size 34 and an eleven-fault case required just size 13.

ONE-18. The original eleven-entry list repeated position 1, already present in the parity set. Binary encoding merged that duplicate and the comparison against the list failed (adaptive_failed.txt). The corrected test adds 2,3,4 instead of 1,2,3. The decoder was unchanged.

meter.txt records all 8760 pairs across q=15,30,45,60,105 with their respective scan lists. Every pair was recovered using one fixed additional MSE. At 105 the meter returned 52 distinct values for 5460 layouts, separating the 52 possible circular distances. At 30 and 60 there are eight projected distances including zero.

## ONE-19 · How many noisy measurements preserve the profile?

ONE-16's one-number solution demands increasing precision as the machine grows. With a fixed bound k≥2 on binary fault count, there exist fixed lists of O_k(log q) mean-square measurements preserving **every distinction in the full error profile**, even with arbitrary absolute errors below 1/100 per measurement. No site layout can be inferred beyond what the full profile distinguishes. The order in q is necessary, already for two faults. This argument bounds measurement count, without charging for generating the underlying phase scans.

Write D for cyclic autocorrelation of the first differences, P for its unnormalized discrete Fourier transform and E for the MSE profile including E(0)=0. Let ||·||av denote root mean square over q residues. Applying the following argument to differences of profiles gives

||ΔD||₂ = ||ΔP||av ≤ 2π² Σ_{n≥1} |μ(n)| √gcd(n,q) / n² · ||ΔE||av < 44 ||ΔE||av

for distinct profiles. Indeed the identity in ONE-13 inverts to P(m)=2π² Σ μ(n)E(nm)/n², where μ is the Möbius function. Absolute convergence allows regrouping, and the divisor sum of μ vanishes except at one. Multiplication by n on residues has fibers of size gcd(n,q), giving the stated norm inequality by the triangle inequality. Parseval gives the first equality. Bounding gcd by n, the series without 2π² is at most ζ(3/2)/ζ(3), by unique decomposition into square and squarefree parts. For an elementary numerical bound, sum the first 16 terms of ζ(3/2) rounding square roots down to four decimals and bound the tail by 1/2. Use the first five terms for ζ(3) and π<22/7 (verify_opt.py).

Distinct profiles have nonzero integer ΔD, hence RMS separation greater than 1/44. A phase count lies in [0,k], so its variance is at most k²/4 by centering about k/2. Consequently the fraction of residues separating two distinct profiles by at least 1/50 exceeds

p = 16 (1/44²−1/50²) / k⁴.

Otherwise the mean square separation would be at most 1/50²+p k⁴/16. Among at most (q+1)^k layouts (pad sorted position lists with a sentinel), fewer than (q+1)^(2k) comparisons matter. Taking more than 2k log(q+1)/p uniform independent sizes misses any comparison with probability bounded by a union bound strictly below one. Size zero, repeats and complements can be discarded or folded. A deterministic alternative selects a size separating at least fraction p of unresolved comparisons at each step, by averaging. This may require a large comparison table.

Conversely for any fixed positive error tolerance ε, two-site profiles lie in [0,1] and the floor(q/2) distances give distinct full profiles by autocorrelation. Partition each reading range into a constant number of intervals of width less than 2ε. Two profiles sharing a box could both have generated their midpoint. Thus the number of readings is Ω_ε(log q). The upper and lower orders agree at ε=1/100. The finite designs below separately target a larger tolerance.

## ONE-20 · Minimal fixed instruments for five periods

Take exactly two sites, unknown circular separation, and require a gap of at least 1/10 in at least one measured MSE for every pair of distinct distances. This corrects arbitrary absolute errors strictly below 1/20 by selecting the unique compatible distance. The following counts are minimal among fixed size lists for this gap.

| Period | Sizes | Smallest maximum gap |
| --- | --- | --- |
| 15 | 7 | 2/15 |
| 45 | 21,16,11 | 2/15 |
| 105 | 49,48,43 | 4/35 |
| 165 | 77,75,73 | 6/55 |
| 315 | 104,144,149,151 | 32/315 |

Run python3 -B noisy.py then python3 -B optimum.py and python3 -B verify_opt.py. noisy.txt records greedy choices, remaining unresolved pair counts and exact gaps checked against sampling_error for every lag. optimum.txt records the result of exhaustive smaller-size searches. Each row mask contains exactly the distance pairs surviving that measurement, computed by ONE-15 in integer units of q^(−2). Intersection implements taking another reading. Empty intersection is success. Increasing size indices avoid permutations, and a measurement deleting no surviving pair can be omitted from any shortest solution. Complement symmetry reduces the search to 1 through floor(q/2). All claimed upper bounds use direct SAMcalc verification.

## ONE-21 · Where greedy selection wastes a measurement

At 315 the greedy policy, breaking ties by smaller size, chose 147,144,151,116,19. It left 1515,264,27,1,0 comparisons unresolved. Four suffice with the same minimum gap. verified.txt records the four-size check, including distances 4 and 125 attaining 32/315. Thus the cheaper search and the smaller instrument are distinct objectives.

## ONE-22 · Independent starting phases without a reference clock

Now each clean vector C arrives with an unknown cyclic start, preserving its direction. We seek the layout up to one common rotation. In block notation a shift of the phase vector corresponds to an arbitrary shift of F, since the step h is a unit modulo d in ONE-01. On raw scans the block boundaries can also be recognized from any jump unless the vector is constant.

If the number W of faults is coprime to q, the loss of the reference clock costs no further information. Fold two observed histograms of periods d,e onto gcd(d,e). An integer histogram of total W on this intersection has no nonidentity rotational symmetry. Otherwise W would be divisible by the length of a nontrivial shift orbit dividing q. Hence there is a unique relative offset modulo gcd(d,e). Fix the first scan, then align each new scan with every previous one. These congruences on its shift are compatible by the true layout and uniquely determine it modulo gcd(d,lcm(previous periods)). Any choice of lift is a single common shift preserving the already aligned scans, by the generalized Chinese remainder theorem. This completes the induction. The direct divisor scans obtained in sync.py can feed ONE-03. The coprimality condition is sufficient. More generally trivial stabilizers on the intersections used give the same argument.

## ONE-23 · When three faults defeat alignment

Suppose q has at least two prime factors and every pair of full prime-power axes is retained by some scan. Assume one to three binary faults. For one or two faults, the independently started scans determine the layout up to rotation. For three they leave at most two possibilities up to rotation.

To see this, put singleton histograms into chosen coordinate origins. Independently choosing origins on the axes amounts to one physical rotation by CRT. All coordinates with trivial singleton stabilizer now agree across all scans. Only a prime dividing the weight can have a nontrivial stabilizer. At weight two or three there is therefore at most one exceptional axis X, consisting in the exceptional case of distinct, equally spaced values forming one orbit of length W. All other axes together are determined as an unordered list of W rows, including multiplicities. Indeed their pair marginals are aligned, so a different table would have a smallest distinguishing projection of order at least three and require mass at least four by ONE-02. A lone remaining axis is immediate.

Assign the rows to the W successive values on X. For W=2 both permutations differ by a common rotation of X. For W=3 there are at most two cyclic orders, merging when rows repeat. They also separate from the scans alone if any other coordinate takes three distinct values, since the corresponding pair records its cyclic order against X. Consequently every surviving ambiguity has three different outside rows.

For q with exactly the distinct prime factors 3,p,r and sizes 3,p,r, the exact number of doublets at weight three is (p−1)(r−1). Each outside coordinate must take two values with its exceptional singleton in a different row from the other's, to have three distinct rows. Translate its repeated value to zero. The scan of size p keeps the entire X axis and the r axis, plus the p axis reduced by one power. If the singleton p difference is still visible it labels all three outside rows jointly with r and the ambiguity disappears. Thus the p difference must be a nonzero multiple of p^(a−1) where p^a exactly divides q, and likewise for r. Conversely all such choices hide the respective differences, and the size-3 scan collapses the three X levels, leaving both cyclic orders possible. The nonzero singleton offsets are invariant under translation. This gives the product count without overcounting.

## ONE-24 · A third of a cycle, plus or minus one

**One fixed extra scalar resolves every remaining ambiguity in ONE-23.** In the ambiguous case write q=3L. Use m=L+ε, taking ε=−1 unless L≡1 modulo 3, then ε=+1. This is coprime to q. The two mean squares differ by at least 2/q, so an absolute error strictly below 1/q is safe. For example at period 105 use size 34 for all 24 ambiguous pairs. No phase reference for that measurement is required.

The three distinct outside rows have CRT representatives b₀,b₁,b₂ with the X coordinate set to zero. The two configurations assign offsets 0,L,2L to those rows in opposite orders, up to a common shift. Multiplication by m preserves distinctness and permutes the order-three offsets. The points mb_i modulo q all have differences divisible by three. Write T(z)=(m−|z|_q)_+, with |·|_q circular distance to zero. By the arc calculation of ONE-15 the difference of MSEs is 2/q times, up to sign, the sum around the three directed edges z of

G(z)=T(z−L)−T(z+L).

This function is odd. For a positive short edge 3≤z≤q/2 divisible by three, substitution gives G(z)=min(z+ε,q−2z). Indeed for z≤L the second overlap vanishes and the first is z+ε. Above L the first is 2L+ε−z and the second is (z−L+ε)_+. Thus G is positive except at a half-turn.

Sort the three points around the ring, which can only change the sign of the sum. If all gaps are at most half the period the sum is positive. Otherwise the two smaller gaps a,b have a+b<q/2. Write f for the displayed minimum. We must rule out f(a)+f(b)=f(a+b). If the sum lies on the first branch, the discrepancy is ε. If both arguments are on the first branch and their sum on the second, the discrepancy 3(a+b)+2ε−q is nonzero modulo three. If a lies on the second branch and b on the first, the discrepancy is 3b+ε. If both are on the second branch the discrepancy is q. This exhausts the cases. Since the sum is integral its nonzero magnitude is at least one.

## ONE-25 · Why the half-size route changed

A near-half size chosen coprime to q worked for several periods. At 231 the size 115 gives identical errors for {66,196,77} and {66,154,119}, although the two cyclic assignments differ. clockless_failed.txt preserves the first zero gap and clockless.txt the explicit pair from the diagnostic rerun. The two-site argument does not extend by simply adding three pair contributions. The differences can cancel. The search in clockplan.py instead tested all coprime sizes through half the period using the interval formula. A single size always sufficed in the twelve periods listed in clockplan.txt. That observation led to ONE-24.

## ONE-26 · Independent-start checks

Run python3 -B sync.py. Its first part checks 30 seeded rotations each at periods 105,70,385, including nondivisor sizes. The initial test on 70 used 6,10,14, all even, which lost the power-of-two coordinate in every scan. The sparse decoder encountered an empty vote list (sync_failed.txt). The test now uses 6,15,21 to supply the intended pair coverage. This is a test design correction. A production decoder should report missing coverage before voting.

The second part exhausts layouts modulo rotation at periods 30,60,70,105 for weights one through three. It constructs divisor histograms by residue counting, checks all ambiguous signatures against actual allocation scans and separates them by sampling_error. sync.txt shows respectively 4,4,0,24 doublets at weight three. Run python3 -B clockless.py, python3 -B clockplan.py and python3 -B third.py for the unsuccessful near-half strategy, search and closed prescription. third.txt reports period, size, number of doublets and minimum gap in units of 2/q. Direct SAMcalc checks cover all listed doublets through period 315. The overlap formula also separates 156861 directed triangle cases in the stress loop for multiples of three from 30 through 300 with outside representatives 0,a,b distinct multiples of three, excluding assignments with coincident sites.

## ONE-27 · A clock-free decoder

Run python3 -B free_start.py. For each axis choose a canonical representative of its singleton histogram modulo cyclic translation. Set aside the exceptional axis of ONE-23 if present. Add each other column to the row table, trying at most six permutations and checking the pair histograms against all earlier columns up to translation. The choice is unique up to exchanges of identical rows, since the partial table is determined by pair histograms by ONE-23. Finally try the permutations of the exceptional column, filter by every observed scan and deduplicate modulo rotation. If two remain, use ONE-24 and select the closer predicted mean square.

free.txt records every layout modulo rotation of weights one through three on six schedules, each with independently shifted divisor histograms using seed 116. For period 210, sizes 2,3,5,7 needed zero extra measurements. Sizes 6,10,14,15,21,35 needed one size-71 measurement on 260 of the 7352 layouts. Both schedules recovered all 7352. This difference arises because the former retains triples of axes and the latter only pairs.

## ONE-28 · Four faults, complete criterion with unknown starts

Assume every pair of full prime-power axes is retained by some scan. A scan may start at any cyclic phase and has known direction. The record is binary and has exactly four faults. Call a triple covered if a scan retains all three full axes together. With all half-range mean squares available, every record is determined up to common rotation **if and only if**

- every triple of odd axes is covered, and
- when 4 divides q, every triple including the power of two is covered as well.

If all triples are covered, the mean squares can be omitted. At q twice an odd number, at most two adaptive extra mean squares suffice. The statement applies also to periods with just two axes, where the pair itself reveals the layout. The proof below separates the two ways a shift can hide information.

### Necessity and a reflected pair

For a missed triple of odd axes, take the parity pair in ONE-02 on those three axes. Reflection interchanges the layouts. They are distinct modulo translation since each two-level set has odd step order, so translation preserving it must be identity. For a missed triple containing the power of two when 4 divides q, use a step of order **four** on that axis and the old prime-order steps on the odd axes. Again reflection interchanges the parity classes and no translation does. A scan losing an odd axis identifies paired vertices. A scan losing only digits of the even axis reduces its step to order one or two. In the first case paired vertices coincide and in the second a translation swaps its levels while fixing the other axes. This is exactly the freedom of the unknown start. Thus all supplied data, including every MSE, coincide.

### Sufficiency with triple coverage

All odd singleton histograms have trivial shift stabilizers since their total is four. Align those axes once for all. Their joint histogram is fixed by the aligned marginals through order three, since a first difference at order four requires mass at least eight (ONE-02).

If the even axis X has trivial singleton stabilizer the same argument includes it. If its four levels are distinct, index the rows by those levels. Each outside column is available against X up to a translation preserving those levels. This group is cyclic of order dividing four. Choose a column with the smallest stabilizer within the group. Its stabilizer is contained in every other column stabilizer because subgroups of a cyclic group of order a power of two form a chain. Fix this column. The triple views with X and the chosen column now align every other column uniquely, since any residual shift fixes it.

The remaining nontrivial stabilizer case has two opposite levels occupied twice apiece. Regard these as two colors with a common swap allowed. If an outside column distinguishes colors by different conditional histograms, fix their names with it and use triples to align all individual color versus column tables. Otherwise all such tables are already invariant under swapping. Two inequivalent balanced assignments of colors to four fixed rows, after a possible global swap, exchange colors on just two rows. Preserving all the aligned color versus column tables forces those two rows to be identical, leaving the layout unchanged. This establishes sufficiency without MSE.

### The special case q twice an odd number

Let q=2n with n odd. Even without mixed triples, the outside multiset modulo n is known by odd triple coverage. Unbalanced colors with a singleton minority are resolved by the pair views, which identify the singleton's residue in every coordinate. A constant color needs no assignment. In the balanced case at most three partitions of four rows into pairs remain. Duplicate outside rows necessarily have opposite colors by binary occupancy, leaving only one partition up to color swap and permutation of identical rows. For four distinct outside positions a,b,c,d, any two different partitions can be compared as sign patterns (+,−,+,−) and (−,+,+,−) after relabeling.

Let z be a primitive nth root. The character multiplying the binary sign by z to the outside coordinate is a Fourier character of the ring. By ONE-13 its squared magnitude is known from the MSE data and total. The competing squared magnitudes differ by

4 Re[(z^a−z^b) conjugate(z^c−z^d)].

The real part is the product of 4, two nonzero sines of π times the differences divided by n, and cos(π(a+b−c−d)/n). This cosine cannot vanish for odd n. Thus the profiles distinguish every pair. Predict a differing MSE by ONE-15 for any two remaining candidates, ask that question and eliminate at least one. Two queries suffice for three candidates.

## ONE-29 · Four-site enumeration

Run python3 -B four.py for period-by-period counts of signatures modulo rotation. The first counter maps list length to number of signatures. The second considers only the initially ambiguous lists and adds cyclic autocorrelation. At period 30 the 22 doublets all separate. At 60, 14 of 92 doublets remain. python3 -B inspect4.py records every surviving pair at 60 and tests reflection directly. All 14 are reflected pairs. This contrast led to the order-four construction.

Run python3 -B parity4.py to compare actual SAMcalc scans and half-range profiles on the parity witnesses (parity4.txt). At 60 the sets {0,16,21,25} and {1,36,40,45} agree up to independent scan starts for sizes 2,3,5 and have identical profiles. The script independently enumerates every rotation class of four sites at 210 with sizes 2,15,21,35. There are 365622 singleton lists, 4603 doublets and 48 triples. The last two kinds all separate by exact cyclic lag multiplicities. The script additionally checks a sample ambiguous list directly with sampling_error. In contrast sizes 2,3,5,7 distinguish all 374972 classes without MSE (four.txt).

## ONE-30 · Prime fault totals and independent starts

For prime fault count W≥5, clean cyclic scans covering every set of up to r=1+floor(log₂ W) full coordinates recover the record up to rotation, with no extra MSE. Normalize singleton origins. If none admits a nontrivial shift the result follows from ONE-02. Otherwise the only exceptional axis is the W-power axis and its W occupied levels form one orbit, each occurring once. Index the rows by those levels. A nonconstant outside column fixes the W-cycle because W is prime. Every other column can then be aligned from the triple containing it, that column and the exceptional axis. If all columns are constant there is nothing to align.

## ONE-31 · When two visible patterns lose their relative orientation

Suppose q=2n, n odd, and a size-2 scan gives the whole outside histogram modulo n up to translation. Every odd prime-power singleton histogram has trivial shift stabilizer. The remaining scans have independent cyclic starts, known direction and clean counts. Denote the binary axis by X. Let s≥2 be the smallest number of odd axes that no scan retains **together with X**. If there is no missing set, one scan already gives the full layout. Otherwise the first ambiguous weight within this class is

W₀=2^floor(s/2)+2^ceil(s/2).

This is a different limitation from a single invisible parity pattern. Two parts of a layout may each be visible but the data can lose their relative binary orientation. At q=2310 with sizes 2,3,5,7,11 the first such weight is eight. A known start would allow up to fifteen by ONE-02.

Fix the outside histogram's origin. All its projected origins are then fixed by the singleton assumption. At each outside position i encode the two possible sites by their total and their difference f(i) (even minus odd). A scan retaining X gives the appropriate folded difference up to an overall sign, since a binary shift flips it. Others depend only on the known totals.

For two explanations f,g not related by a common flip set u=(f+g)/2 and v=(f−g)/2. Both are nonzero, have disjoint supports and take values 0,±1 since the outside totals agree. Every signed scan annihilates at least one of u,v on folding. Choose smallest sets of outside axes A,B on which u,v respectively project nontrivially. Write a,b for their sizes. No scan retains X together with A∪B. Therefore a+b≥s. Each signed support has size at least 2^a or 2^b by the zero-line-sum argument of ONE-02 (including order zero). Thus W≥2^a+2^b≥W₀ by balancing.

Conversely split a smallest missing set as evenly as possible into A,B. On A put the signed parity cube with levels ±p^(e−1) on each full p^e coordinate, fixing all other positions at zero. On B do the same separately. These supports are disjoint. Realize u+v and u−v by putting one site of the indicated color at each occupied position. Any signed scan loses the top digit of some selected axis, killing one cube. The remaining sign is immaterial. Translation cannot identify the two layouts because the outside singleton origins are fixed and the signs agree on one cube only. For clarity on the singleton assumption, each active axis has support in three levels 0 and ±p^(e−1). A shift stabilizer would require p=3 and all three counts equal. When the groups differ by one in size, place the 3-axis in the smaller group if present. This prevents equality. Inactive axes are constant.

## ONE-32 · A small signed table must be a cube

Here is the rigidity step used below. Let a nonzero 0,±1 table on a finite product have smallest nonzero marginal order a≥1 and support N<3·2^(a−1). Then it is an alternating a-cube, with extra coordinates constant, copies of individual bits or their complements, allowing independent names for the two levels.

Every occupied coordinate level has a slice of support at least 2^(a−1) since its marginals of order below a−1 vanish. Thus each coordinate has at most two levels. A nonzero a-projection is an alternating binary box with coefficient ±1 since larger magnitude would require at least 2·2^a cells. Choose sign so its entries are parity χ(x)=(−1)^Σx_i.

For an extra binary coordinate, let h(x) be the signed sum over its level 1 at x, divided by χ(x). Before division the signed sum has all Walsh coefficients of degree below a−1 zero, because each tests fewer than a original coordinates including the extra one. Division by parity complements the frequency subsets. Thus h is affine in the a bits with integer values. If h is outside {0,1} at a vertex, its fiber contains at least |h|+|1−h|≥3 entries. Fewer than a quarter of vertices can do this under the mass bound. But an affine function with two nonzero slopes fails on at least one corner of every square varying those bits: a binary affine square cannot vary in both directions. With one slope, a bad value affects half the vertices. Therefore h is a constant bit, a bit or its complement.

Build the ideal parity table F with all these prescribed extra coordinates. Its lower marginals vanish because fewer than a coordinates inspect fewer than a free bits. A single-entry fiber agrees with F. Every other fiber of size l≥3 contributes at most l+1≤2(l−1) cells to the difference. The difference therefore has support ≤2(N−2^a)<2^a and vanishing lower marginals. It must vanish by ONE-02. An earlier idea to count both signs separately in a violating slice was unnecessary: the slice bound applies to the entire slice. The residual argument supplies the missing factor (outbox.jsonl lines 23–24).

## ONE-33 · Sharp gain from mean squares without a phase reference

Under ONE-31 add the exact half-range MSE profile. The first ambiguity now occurs at

| First missing order s | First ambiguous weight |
| --- | --- |
| Odd | W₀ |
| 2 | 6 |
| Even s=2r≥4 | 5·2^(r−1) |

For odd s, inversion of outside coordinates multiplies the two centered cubes by opposite signs. Up to a common binary flip the two records are reflections, so ONE-31 already attains the answer.

For even s=2r suppose W<5·2^(r−1). The lower bound 2^a+2^b forces a=b=r: the next unbalanced split costs 2^(r−1)+2^(r+1). Each support is below 3·2^(r−1). By ONE-32 both are parity cubes. At the primitive outside character z=exp(2πi/n), a signed cube reads, up to sign,

z^c ∏_{j=1}^r (1−z^{d_j}),

where c is its start and d_j is the nonzero CRT displacement of flipping one free bit, including copied coordinates. Each factor has phase πd_j/n−π/2 up to sign. The two values U,V are nonzero and their phase difference is an integer multiple of π/n modulo π. For odd n this excludes orthogonality. But the signed character power difference is |U+V|²−|U−V|²=4 Re(U conjugate(V)), necessarily zero for equal profiles by ONE-13. This contradiction gives the lower bound. When s=2 it excludes W<5, and W=5 cannot work either: balanced binary counts are necessary since a nonzero total signed count would fix every sign, and balanced counts need even W.

For r≥2 retain the r-cube u. In v replace two bits by the six signed edges of the oriented three-level cycle from ONE-13, multiplying by the remaining r−2 parity signs. Inversion reverses the cycle orientation, giving opposite reflection signs for u,v. Losing any involved top digit annihilates its table. The total is 2^r+6·2^(r−2). No outside singleton is shift invariant: on the cycle axes the middle level receives the entire other cube in addition to its own equal share, and on the ordinary axes the zero and nonzero multiplicities differ. For r=1 retain the two-point odd difference on the smaller prime and take an even signed pattern on the larger prime (at least five), positive at ±1 and negative at ±2 in units of its top step. Again the outside origins are rigid, both patterns have zero total, and reflection interchanges the layouts. This attains six.

## ONE-34 · Threshold witnesses and a diagnostic correction

Run python3 -B colors.py. Each colors.txt row gives period, odd primes, whether the lifted construction was used, weight, equality of full lag counts and the two layouts. The code verifies the unknown-start signatures by sparse residue lists and compares all lag multiplicities. It checks the arc formula against sampling_error at every half-range size below period 250 and at 2,3,7,11 on the larger rings. Periods 30 and 2310 have different lag data at weights four and eight and identical data at six and ten respectively. Periods 210 and 30030 already agree at six and twelve. The first diagnostic (colors_failed.txt) treated equal occupied-bin counts as uniformity, overlooking empty bins at period 210. The corrected test compares every bin, including zero counts. The witness construction was unchanged.

## ONE-35 · Inspecting a quadrillion-step cycle

Suppose a periodic fault is already mapped. How often will a particular inspection schedule see it? Unlike a full sweep, a schedule starting at b and advancing by a may skip most phases. Each fault i contributes one interval [mi,mi+m) modulo q by ONE-04. Split wrapped intervals and sweep their endpoints to obtain constant count blocks. Only O(k) blocks arise from k faults, regardless of q.

At ticks 0≤t<N the phase is (at+b) mod q. The number of visits below x is

floor_sum(N,q,a,b) − floor_sum(N,q,a,b−x).

Subtract the two floors termwise to see the indicator. Thus for a block [u,v) subtract the sums with intercepts b−u and b−v. To weight by t^j use floor_moments with degree j+1 and entry [j,1]. This new composition in sparse.py gives the full count histogram and time moments for arbitrary integer stride and offset. Empty bins, including possible missing detections, are handled directly. For one full uniform sweep the same histogram gives the exact worst error and mean square via integer accumulation. A sparse input requires distinct positions.

For q=1000000000000037, m=100000000001, stride 618033988749895, offset −41 and faults at 13,8000,5000007,83000421 the first 10^20+1 ticks include 40000000000398521 detections, all single hits. The longest interval from one detection to the next over the complete phase orbit is 8648 ticks, leaving 8647 missed ticks between them. At q=30, m=2, positions 1,5 and stride six from zero, the schedule never detects either fault. See sparse_demo.txt for time moments and all gap multiplicities.

## ONE-36 · Exact return gaps by tracing boundaries

For a positive integer threshold, call a tick a hit if its count reaches that threshold. Reduce to the reachable residue class modulo g=gcd(a,q). Index its points as r+gj with r=b mod g, so d=q/g and step h=a/g modulo d. Intersect each above-threshold interval with this grid using ceilings at both ends and merge adjacent blocks. Let A be this hit set on the d-cycle. If empty, report blindness. Otherwise a full traversal visits each point once. There are at most k circular components, since every upward crossing requires an interval start.

The first positive return from x to A is found by binary search through d ticks using the visit-count formula of ONE-35 starting at x+h. For each boundary e (where membership of e and e−1 differs), search backward from e for the first positive visit to A. Mark that point as a cut. Within A the return times of adjacent x−1,x can differ only at a cut x. Indeed at the earlier return time j one orbit hits and the other misses, so x+jh is a boundary. The x orbit had no earlier positive visit, making x precisely the first backward visit from that boundary.

Consequently the circular hit intervals split into at most k+2k constant pieces. Computing a return at one representative per piece gives the gap histogram, weighted by piece length. Splitting at zero in the implementation can add a redundant piece with the same return. Gap multiplicities sum to the number of hits and length-weighted multiplicities sum to d. There are O(k² log d) calls to floor_sum for d≥2 and O(k) storage beyond integer arithmetic. This requires no full cycle array.

## ONE-37 · Why two faults allow only five gaps

For k=2 a threshold of two gives the intersection of two equal circular arcs, and a threshold of one their union. Both are symmetric under reflection through their common midpoint axis. Work on the continuous circle of circumference d with step h, using original intervals rescaled by g and offset by r. To avoid boundary ties, move both intervals by the same sufficiently small negative amount. No integer grid membership changes for the original half-open convention. If the hit region contains no interval of length at least one, each of at most two intervals contains at most one grid point, giving at most two gap lengths. Otherwise every rotation orbit meets the region since each orbit is a translate of the integer grid. Ignore the finite boundary orbits when partitioning open intervals. The boundary argument of ONE-36 applies verbatim by comparing points just left and right. Thus at most six maximal open pieces of constant return occur, merging through boundaries where the two limiting answers agree.

Let T be the step and R the preserving reflection. On a return piece of length in time j, the map x↦R T^j x reverses the excursion and sends the piece to a piece with the same j. It pairs maximal pieces by an involution. An invariant piece has a midpoint x with R T^j x=x. For even j its middle iterate is fixed by R. For odd j the iterate just before the middle is fixed by R T. Each of these two reflections has two fixed points. No such middle point can belong to two different excursions of the same parity: for even j the preceding hit at distance j/2 determines the start, and for odd j the last hit at or before the middle iterate does so. To make this argument independent of ties, take the hit region open. An interior point of a maximal constant piece hits its return in the interior (a translated open neighborhood lands in the closure, and touching arcs are merged), and has no earlier interior visit. Therefore the midpoint identifies its excursion even if an intermediate step touches a boundary.

At most four pieces can be invariant. If there are six pieces, at least two are paired and share a length. This gives at most five different gap lengths even for a noncoprime stride. An example attaining five is q=1009, m=11, stride 756 and positions 492,990. The positive gaps are 4,82,86,229,233.

## ONE-38 · Three gaps per fault are attainable for all other positive weights

For k=1 and k=3 through 7 the explicit finite examples in gap_search.txt verified by sharp.py attain 3k. For all k≥8 put B=3000k³, q=7kB+1, m=5, h=9B except at k=9 use h=23B. Take the inspection stride inverse to h modulo q. The inverses of h and 5 exist by construction (for 23 at k=9 check q=137781001 directly). Put

e_i=10(2k²i+i²),   t_i=7Bi+e_i,   X_i=t_i/(5h) modulo q,   0≤i<k.

Each fault gives five hit times t_i+jh modulo q for j=0,…,4. Write h=(7c+2)B, so c=1 or 3. In cell l starting at 7Bl the layers occur at nominal offsets 0,B,2B,4B,6B in order j=0,4,1,2,3. A layer j has seed index l−cj−floor(2j/7) modulo k. Its perturbation is e_i minus the number of wraps, because q exceeds 7kB by one. The first seed at zero needs no wrap. All perturbations are tiny relative to B and preserve the order.

Take the gaps from layer 0 to 4, 4 to 1 and 1 to 2. Their nominal lengths are B,B,2B and the corresponding changes of seed index are −4c−1,3c+1,−c modulo k. None is zero and the first two differ for the stated choices. Within each family the initial seed ranges over every index. The differences e_j−e_i distinguish all ordered unequal pairs: divide by ten, the term 2k²(j−i) distinguishes signed offsets since |j²−i²|<k², and for fixed offset the remaining term determines the pair. Wrap corrections in these gaps have magnitude at most two and cannot identify distinct multiples of ten. The two nominal length scales remain separated since e_i<B/50. Thus these three families already give 3k distinct gaps. The upper bound of ONE-36 makes this exact. This is a run derivation with no historical priority claim.

## ONE-39 · Reproduction and speed

Run python3 -B sparse_test.py and python3 -B sparse_demo.py. All binary inputs at q=1 through 8 matched sampling_error at all sizes, and 1500 seeded strided examples matched direct enumeration of time moments through degree two and gap histograms (sparse_test.txt). For q=10007, five known sparse positions and sizes 7,31,101 the three exact full-sweep calls grouped in one built-in request took 1.131–1.145 seconds versus 0.000373–0.000388 seconds for the sparse by-size composition on this run (sparse_demo.txt, perf_counter wall seconds). Inputs were prepared before timing. Both methods produced exactly equal by-size entries. The built-in also reports run count. It visits all phases and recomputes sum(bits) within the errors loop. The sparse composition starts from a position list and performs no dense scan. The comparison is specific to these workloads.

Run python3 -B gap_search.py > gap_search.txt and python3 -B gap_more.py > gap_more.txt to reproduce the seeded searches. The latter reached 22 and 24 distinct lengths at k=8,9. An initial checker incorrectly expected those finite searches to attain 24 and 27 (sharp_failed.txt). The constructive family replaced those two fixtures. Run python3 -B sharp.py to verify the examples and the direct five-hit construction. sharp.txt records k, period, number of distinct gaps and maximum gap. The floor-sum return calculation is checked through k=10. Larger examples enumerate just the 5k hits, including k=1000 at q=21000000000000001 with 3000 lengths. An early sketch of the construction did not guarantee invertibility of 9B. The multiple-of-three B and separate k=9 choice above supersede that sketch.

## ONE-40 · The best inspection stride before the faults are known

At each tick take m samples on a q-cycle using the systematic phases of ONE-01. Advance the phase by m modulo q. From any initial phase b this gives every site either floor(Nm/q) or ceil(Nm/q) visits in **every** N consecutive ticks. Indeed site i is hit if the phase lies in [mi,mi+m) modulo q. Its visit indicator at tick t is

floor((b+tm−mi)/q) − floor((b+(t−1)m−mi)/q).

Summing telescopes. Thus for Nm=cq+r with 0≤r<q the minimum total fault observations over any k distinct fixed sites is kc+max(0,k+r−q), and the maximum is kc+min(k,r). These bounds are simultaneously optimal over every possible schedule of m distinct sites per tick. Redistributing one visit from a largest count to a smallest whenever they differ by at least two cannot lower the sum of the k smallest or increase the sum of the k largest. Iterate to balance. In particular the sharp deadline for one detection anywhere among k≥1 faults is ceil((q−k+1)/m) ticks, including the first tick. This counts individual observations, so multiple hits in one tick count separately for cumulative totals.

## ONE-41 · A short local certificate forces the entire schedule

Write g=gcd(q,m), d=q/g and h=min(m,q−m)/g. Compress phase j to floor(j/g). Every site tests membership in a length m/g circular interval of compressed phases, each possible start appearing g times. Equivalently one phase chooses an interval of m/g consecutive **site labels** obtained by indexing sites by their interval starts. Take complements if necessary, since balancing omissions balances visits. The resulting choice is an arc of h consecutive labels, translated one step per compressed phase increment.

For h≥2 put n=floor(d/h), r=d−nh. Then n≥2 and 0<r<h by coprimality. On an infinite schedule, it suffices to check that every n-tick window has no repeated label and every (n+1)-tick window covers all labels. These two tests force the compressed phases to advance always by +h or always by −h modulo d. Either direction is equivalent to ONE-40 up to time reversal. No shorter maximum test length suffices for all-window balance.

Indeed n disjoint arcs leave r missing labels. The incoming arc must cover all of them and can overlap only the departing arc, by the next disjointness test. Its overlap has size h−r. Since 2h<d, two such intersecting arcs have connected differences, so the missing labels form one gap adjacent to the departing arc. All n present arcs form a contiguous pack. The incoming arc shifts the departing arc across the gap by r, leaving the next gap between the incoming arc and the old neighbor on the opposite side of the departing arc. At the next tick that neighbor must depart since the newcomer is last in the queue. This forces consecutive departures one arc length apart in a fixed direction. To show sharpness simply repeat n disjoint arcs periodically. Every window of length at most n is balanced, yet the r missing labels never receive a visit.

If h=1, every d consecutive labels must be a permutation and the schedule repeats that permutation. A repeated list of d−1 distinct labels shows sharpness of d. If m=q there is no choice at the label level. Actual phase offsets within a compressed block never affect the scans.

## ONE-42 · How many finite schedules pass?

For h≥2, let L≥1 be the word length in compressed phases. Require balance on all windows up through n+1 that fit, including shorter windows. For L≤n the exact count is

d (L−1)! binom(d−Lh+L−1,L−1).

Fix the first arc's start, distribute the slack among L clockwise gaps and permute the remaining time labels. For L=n+t, t≥1, the count is

2d · max(0,n−t)!.

Here n-window disjointness and (n+1)-window coverage alone suffice. The first extension chooses the gap orientation and the initial departing arc. Each further departure up through the nth is forced in order along the pack. The remaining original arcs can be queued in any order and every incoming arc is forced. After all originals have departed the progression is fixed. Thus length 2n−1 already forces a constant direction. For h=1 the permutation count is d!/max(0,d−L)!. Multiply by g^L to count actual phases.

An earlier, longer certificate in outbox.jsonl line 30 uses d-window balance and the inverse horizon J=(m/g)^(−1) mod d. In each d-window the compressed phases are a permutation: equal coverage implies equal phase multiplicities by differencing successive labels. A balanced J-window has one exceptional label with an extra visit. It has the same multiset as a J-term progression of step m/g positioned to give that exceptional label, since the coverage map of phase multiplicities is invertible by the same differencing and total. For 2≤J≤d−2 consecutive windows therefore slide by one position in progression order. Reversing the slide would repeat a phase inside a d-window. This certificate is superseded for short-window testing by ONE-41.

## ONE-43 · Exhaustive scheduling checks

Run python3 -B fair.py. It constructs the label sets using rounding_schedule and independently enumerates allowed words modulo common translation through length 2n+1 for d=3 through 17, coprime 1≤h≤d/2 and n≤6. fair.txt gives d,h,shortest horizon and the counts by word length. At d=17,h=5, lengths one through seven give 17,136,204,68,34,34,34 words. It also uses the sparse floor method to compare visits at sites 0,1,q−1 for q=2 through 41, all sizes and lengths through twice the period, starting at −17. An earlier unrestricted search (horizon_search.py, partial horizon_search.txt through d=18) used suffix pruning on the graph of phase differences. It was interrupted as disjoint prefix enumeration grew. The derivation and bounded test replaced that search.

## ONE-44 · Optimal inspection after arbitrary lost passes

A missed pass removes every observation from that pass. On a 13-step machine with five recurring faults, three samples per pass suffice for guaranteed detection by pass six even if two passes disappear. Five passes can leave all five faults hidden. The exact rule below covers every fault count, multiplicity of phase starts and erasure budget. It optimizes **distinct sites seen**, whereas ONE-40 optimizes the total number of visits.

Fix L passes and let 0≤E<L be the number lost. Put g=gcd(q,m), d=q/g, H=m/g (no complement here), S=L−E. In compressed labels a pass covers H consecutive cells, each representing g physical sites. Schedule the actual phases

j_i = g floor(id/L),   0≤i<L.

This one schedule maximizes the minimum number of sites seen for every E simultaneously. Repeating it cyclically gives the same guarantee in every window of length L. Multiply the following result by g for the physical site count.

1. If LH≤d the answer is SH.
2. If H≥ceil(d/L)+1 the answer is d−max(0,ceil((E+1)d/L)−H).
3. Otherwise put R=d−L(H−1) and split L as evenly as possible into R positive integers. Let c be the fewest largest parts whose sum reaches S. The answer is S(H−1)+c.

If L=1 the first case applies. When the second and third formulas meet at an integral spacing, use the cases as listed. The target of detecting at least one of K unknown fixed faults is equivalent to seeing more than q−K sites. The guarantee is nondecreasing with L since one can append a pass. Binary search from E+1 to (E+1)ceil(q/m) therefore gives the sharp deadline. The upper endpoint suffices by repeating a full cover E+1 times. resilient.py implements the search with exact integer arithmetic. For q=1000000000000000003, m=100000001, K=10^12 and E=10^7 the deadline is 9999001099891 passes. One fewer leaves exactly K unseen sites (resilient.txt).

### Proof in the sparse and dense cases

Order the compressed starts cyclically with multiplicity, write their gaps z_i, including the wrapping gap, and associate to each start an interval of H cells extending in the same direction. The union after losses has size Σ min(H,z') over gaps z' of the surviving starts. If LH≤d the specified starts have gaps at least H. They achieve the counting bound SH.

For any schedule deleting E consecutive starts in sorted order merges E+1 gaps, some such sum being at least ceil((E+1)d/L) by averaging. This is a lower bound on the largest surviving gap. For the proposed schedule each sum of t consecutive gaps is at most ceil(td/L) by telescoping. In the second regime original gaps are at most H. A run of e deletions therefore uncovers at most B(e)=max(0,ceil((e+1)d/L)−H) sites in compressed units. These bounds are superadditive. If both are positive use ceil(x)+ceil(y)≤ceil(x+y)+1 and H≥ceil(d/L)+1 to get B(e)+B(f)≤B(e+f). If one vanishes use monotonicity. This establishes the second case. More generally the same answer holds whenever LH≥Ed: no shorter run can open a gap at all. In particular if E(ceil(K/g)−1)≤H the deadline simplifies to max(E+1,ceil((E+1)d/(H+ceil(K/g)−1))). The averaging bound gives necessity and the displayed condition puts this length in the sufficient regime.

### Proof in the intermediate case

Here 1≤R≤L. For the proposed starts each gap is H−1 or H. Exactly R gaps are long. Cut the cyclic ordering immediately after each long gap, making R paths of vertices joined by short gaps. Their lengths differ by at most one: the long steps occur at crossings of consecutive integers by iR/L, spaced by floor(L/R) or ceil(L/R). A surviving set occupies at least c paths. For H≥2, each occupied path contributes at least one outgoing survivor gap of size at least H and all other survivor gaps are at least H−1. This establishes the claimed guarantee. Equality comes from keeping consecutive prefixes in just the c largest paths. For H=1 each path consists of coincident starts and its cost is exactly one if occupied.

To see why no other spacing does better, use integer weights w_i=z_i−(H−1), with total R. Extend cumulative sums W to all integer indices with W(0)=0, W(j+1)−W(j)=w_j. Then W(j+L)=W(j)+R. Let t_a be the first index anywhere on this line with W(t_a)≥a. These exist, are nondecreasing and satisfy t_(a+R)=t_a+L. The vertex ranges [t_a,t_(a+1)) thus partition a cycle into R paths, allowing empty paths when one jump crosses several levels. In every nonempty path W starts at a and never exceeds a before its end. Hence any prefix of l≥1 vertices spans at most (l−1)(H−1) cells from its first start to its last. Its inspected union costs at most H+(l−1)(H−1)=l(H−1)+1 cells. The largest c path lengths sum to at least S because balancing minimizes each sum of largest entries. Keep S vertices in prefixes of at most c paths. Their union has at most S(H−1)+c cells, as required.

## ONE-45 · When consecutive erasures underestimate the loss

At d=13,H=2,L=8,E=2 the simple counting and merged-gap bounds suggest at least three cells must be missed. The exact optimum misses four. The balanced starts 0,1,3,4,6,8,9,11 have gap lengths one and two. Removing starts 6 and 11 loses four cells. Here R=5 and the parts 2,2,2,1,1 require three paths to hold six survivors. This was the case that required the path argument. An early uncompressed deadline sketch (outbox.jsonl line 32) omitted label multiplicity. For q=30,m=6,K=7,E=3 the compressed bound gives ten passes, as in resilient.txt. Use the normalized statement on line 33 and ONE-44.

## ONE-46 · Reproduction of erasure results

Run python3 -B erase.py, python3 -B swaps.py and python3 -B resilient.py. erase.txt records 1694 parameter checks in the initial sparse and single-gap regimes. The exploratory search in swaps.py found no improvement from ten shuffled orders in each of 31 selected cases (swaps.txt). Its exact loss calculation cuts at a surviving start among the first E+1, then uses a table indexed by surviving steps and cumulative deletions. A transition from j to k deletions consumes 1+k−j gaps and adds their positive excess over H. Maximizing and closing the cycle gives the total worst missed area. This provides a second calculation for the balanced examples.

resilient.txt records all 896 reduced cases d=1 through 10, 1≤H≤d coprime, lengths 1 through 7 and every E<L. The independent checker builds allocation masks with SAMcalc, enumerates every start multiset up to common translation by requiring a zero start, and tries every survivor subset. It also checks the dynamic calculation on each proposed schedule. The finite search preceded the path derivation and the direct enumeration tests the resulting formula.

## ONE-47 · Fault detection with adversarial answers

For a 31-site cycle, five samples per pass and at least six faults if any are present, a fixed plan requires 190 yes/no inspections to tolerate 30 wrong answers. Feedback reduces this to **127 inspections in at most three batches**. The answers need only say whether any sampled site was faulty. This follows from a general result about testing a known baseline.

Assume a fixed family of deterministic binary probes, repeatable at unit cost. The task is to distinguish a known null from any one fixed member of a nonempty alternative class. Relabel every response as YES if it differs from the null prediction. Write N_j for the shortest list, repetitions allowed, giving at least j+1 truthful YES answers for every alternative. Assume such lists exist. For inspection with at least K faults N_j is exactly deadline(q,m,K,j) in ONE-44. With at most b flips and e separately flagged erasures the optimal worst-case costs are

- Fixed list: N_(2b+e).
- Fully adaptive: N_b+b+e.

Indeed a fixed list must have distance exceeding 2b+e from the null for each alternative by splitting disagreements between explanations after erasures. Adaptively, drop erasures and repeat the same probe after each YES until either b+1 YES answers have arrived or the probe gets a NO. Advance through an N_b list only on NO. Finishing all positions with NO under an alternative would need at least b+1 lies. At most N_b+b nonerased replies are used. For necessity, erase the first e probes. Give N_b−1 consecutive NO answers. By definition there is a compatible alternative. Its next b truthful answers are also compatible with the null, so the algorithm cannot yet decide. This covers adaptive choice of each next probe. The batch results below assume e=0.

## ONE-48 · Few batches attain full feedback power

For every integer R≥1, **R batches suffice for the optimal N_b+b tests in every such problem whenever b≤2^(2R−1)−2**. The limits for R=1,2,3,4 are 0,6,30,126. ONE-49 establishes sharpness over problems. Batch sizes may depend on earlier results but all probes within a batch are fixed before seeing any of its replies.

First ask the N_b list as one batch. Each occurrence is its own column even when two probes coincide. Let j count additional probes so far, y the total YES replies, and w_i twice the YES count at column i minus its number of additional probes. Initially a YES column has credit two, a NO column zero. Keep credits nonnegative during the following procedure. For any alternative with truthful YES columns D, its error cost so far is

|D| + y − Σ_{i∈D} w_i ≥ b+1+y−(2y−j)=b+1−c,   c=y−j.

If y>b declare the alternative. If c≤0 declare the null. Otherwise any column of credit at least c must be in every still feasible D: omitting it raises the error lower bound to b+1. Ask that column b−j more times in one batch. The null has at most b−y remaining lies and each feasible alternative at most c−1. Their sum is b−j−1, so checking whether total YES exceeds b finishes the test.

If no such column exists, request w_i additional tests at each i in a single batch, truncating at the remaining total budget b−j. Even all NO cannot make credits negative. At j=b the stopping tests decide. After a full batch a column's new credit is twice its number of new YES replies. While c>0 there have been fewer additional NO replies than initial YES columns, so at least one initial YES column has received only YES replies. After t full repeat batches its credit is 2^(t+1).

For a depth bound, take R≥2. If the procedure reaches the start of batch R without a forced column, let p be the initial YES count. Now c≥2^(R−1)+1, and c never increases. Each earlier full repeat updated j to 2j+2c, using the then-current c. Therefore after one more full batch the total j would be at least

2(2^(R−1)−1)(2^(R−1)+1)=2^(2R−1)−2.

Truncation thus finishes within R batches. The earlier bound in outbox.jsonl line 37 follows by using only c≥1. The intermediate two-batch argument on line 38 uses c≥3 in the absence of a forced column: positive credits occupy at most y columns and their sum y+c exceeds y, so some credit is at least two. The untouched-column argument gives the full hierarchy.

## ONE-49 · Why one fewer batch sometimes costs tests

An obstruction already occurs for single-site inspections of N≥4b+4 sites with exactly b+1 faulty sites under the alternative. Here N_b=N. Inspecting all sites once suffices for this covering statement. Conversely in a shorter list at least one site is untested and one can choose b more sites with at most one test each. We show R batches cannot achieve N+b if b>2^(2R−1)−2. For R=1, in any N+b list there are at least b+1 sites tested at most once, so its distance is at most b+1≤2b. Assume R≥2 and put p=2^(R−1)+1. We use Rp≤b+1, immediate at R=2 and growing more slowly than 2^(2R−1).

**Remaining budget observation.** At a node compatible with both null and a particular alternative, let their remaining lie budgets be l and r. At least l+r+1 more queries separating that pair are needed in the worst case. Answer agreeing queries truthfully and split the first l+r disagreements between them. In particular, with T probes left, at most T−l−r−1 probes of the next fixed batch may agree on that pair. An indistinguishable pair cannot disappear earlier along this adversarial reply sequence.

**Finding a batch to branch on.** Follow the all-NO path. Every site must be tested. Otherwise, if more than b sites are untested the contradiction is immediate. With 1 through b sites untested, at most 2b queries are repeats, leaving at least b sites tested exactly once to fill out an alternative including an untested site. Thus at most b repeats occur on this path. Pad any unused rounds with empty batches.

Choose the last batch containing p or more fresh sites tested exactly once in that batch. Such a batch exists and at most (R−1)p sites remain unseen after it. Here are details. Work backwards through the trailing batches lacking p such sites. Suppose u sites are still unseen after a batch and v are new in it. Initially u=0 at the end. Inductively u≤(R−1)p. The crude bound v≤p−1+b follows from the total repeats, leaving at least N−u−v−b≥b+1 earlier singleton sites. If v>0, choose any new site x and an alternative containing x, the u sites unseen after the batch and b−u earlier singleton sites. At batch start this alternative has u lies left. The null has b. With at most b+u+v probes left, at most v−1 queries in this batch can agree on that pair. But the other v−1 fresh sites already use that allowance. Thus only x could be repeated among the new sites. For v≥2 vary x to rule out every fresh duplicate. Hence v≤p, including v≤1. This completes the induction. If the chosen batch did not exist there would be at most Rp sites in all, impossible.

**The adversarial branch.** Select p fresh singletons Y in this batch. Answer YES on Y and NO elsewhere. Thereafter answer YES exactly on Y until the last batch begins. At the start of a later batch write u for sites not yet tested, j_i for extra tests of i in Y and j for their sum. There are at least b+1 ordinary singleton NO sites available for fillers, even after allowing repeats: with u untested the budget allows at most b+u repeats, leaving at least N−p−b−2u≥b+2 such sites by u+p≤b+1. Only the first b+1 are needed. Throughout the argument we have p+j≤b and j_i≤p−3 at the start of every later batch, as checked below.

Take an alternative consisting of Y, all u unseen sites and b+1−p−u ordinary singleton sites. Its remaining lie budget is p+u−1, and the null has b−p−j. The remaining total must be at least b+u−j. This exactly matches the available budget if no queries outside Y were repeated. Therefore there have been no such repeats, and every next probe must separate this pair. Varying the fillers rules out probing any already seen site outside Y. Omitting one unseen site from the alternative and adding a filler decreases its slack by one. Thus that unseen site can be tested at most once in the batch.

Now replace one member i of Y by a filler. Its 1+j_i YES replies become lies, and the filler costs one more lie. This alternative is feasible since its remaining allowance is p+u−3−j_i≥0. The remaining budget observation limits the batch to at most 2+j_i tests of i. Consequently j_i starts at zero after the branching batch and grows to at most 2^(t+1)−2 after t more batches. At the start of the last possible batch t≤R−2, so j_i≤2^(R−1)−2=p−3 and p+j≤p(2^(R−1)−1)≤b. These inequalities justify the adversarial branch inductively. If the branching batch was already last, the first pair remains compatible at its end, directly contradicting success.

Finally the last batch must use all remaining b+u−j queries by the first pair. It can test each of the u unseen sites only once, so at least b cumulative repeats on Y are required. But there can be at most p(2^R−2)=2^(2R−1)−2<b. This contradiction establishes sharpness.

## ONE-50 · Feedback checks

Run python3 -B feedback.py. The strategy accepts a batch callback. The simulator tests every Boolean cover pattern with at least b+1 positive columns or none for list length b+3 and every flip set of size at most b among the available test slots for b=0 through 4. Counts are 8,72,493,2990,16860 respectively. It then uses SAMcalc rounding masks on 31 sites, five samples and six faults, with 100 seeded trials per budget. feedback.txt lists budget, adaptive cost, fixed cost, guaranteed batches and observed maximum batches. The final fixtures force the stated strategy to full depth at the thresholds through eight batches. In the first version (feedback_failed.txt) a contiguous flip range hit more initial columns than intended. The corrected fixture places p flips in the initial list and the rest after the first batch. No change to the strategy was needed.

## ONE-51 · Wrong and missing answers together

The sharp batch threshold has a mixed version. Under ONE-47 a wrong answer consumes one of b flips and a separate erased answer consumes one of e erasures. Both count toward the number of probes. Fix R≥1 and put t=R−1. Define p as the least integer ≥2 satisfying

p max(0,t−floor(log₂(p−1))) ≤ e.

Such a p exists by 2^t+1. Split min(e,pt) as evenly as possible into p nonnegative integers e_i. Then **R batches attain optimal cost N_b+b+e for every probe family if and only if**

b+e ≤ Σ_i [2(2^(t−e_i)−1)+e_i].

Examples of the largest supported b for given e follow. A dash means the universal guarantee fails even without flips.

| Batches | e=0 | e=1 | e=2 | e=3 | e=4 | e=5 | e=6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 6 | 4 | 0 | — | — | — | — |
| 3 | 30 | 26 | 22 | 6 | 0 | — | — |
| 4 | 126 | 118 | 110 | 102 | 94 | 30 | 0 |

At e=0 this recovers ONE-48. With erasures only, the universal depth is 1+ceil(e/2).

### Credit strategy from the first batch onward

Start with one unit of credit on each occurrence of an optimal N_b list. A nonerased YES adds one to its credit, a NO subtracts one and an erasure leaves it unchanged. Write y for YES count, z for erasures used and c=N_b minus NO count. The error cost of an alternative with true YES set D is |D|+y−Σ_{i∈D}w_i, and Σ w_i=y+c. As before, stop for y>b or c≤0. If some credit is at least c, repeat that forced column for all remaining c−y+b+e−z tests. Even if e−z are lost the two possible lie budgets cannot overlap. Otherwise request each column as often as its credit permits, truncating the whole batch at the remaining test budget. Spending all the remaining budget forces a decision because at least N_b+b nonerased replies have then been received.

Consider a still undecided and unforced state after t full batches. At least c columns never received a NO, since only N_b−c such replies occurred. On one of these columns let y_i be its YES count and z_i its erasures. If a batch started with credit w it ended with at most 2w. Working backward from 1+y_i, the total number of requests at that column satisfies

y_i+z_i ≥ Σ_{j=1}^t ceil((1+y_i)/2^j) = t+y_i−popcount(y_i).

Here popcount is the number of ones in the binary expansion. The identity follows by summing the floors of successive halvings, since y_i≤2^t−1. Thus z_i erasures leave y_i≥2^max(0,t−z_i)−1. Equality for z_i≤t is attained by erasing the first z_i requests, one per batch, then answering YES. Since 1+y_i<c, each of these c columns needs at least max(0,t−floor(log₂(c−1))) erasures. Hence c≥p.

Choose p such columns. To minimize the lower bound on 2y+z, no column needs more than t erasures. Each successive erasure through t reduces its contribution by a positive, decreasing amount. Equal allocation of up to e erasures therefore minimizes the sum, giving exactly the right side of the threshold. If that sum reaches b+e then y+c≥c−y+b+e−z, so batch R can exhaust the budget.

## ONE-52 · Matching mixed lower bound

Suppose the inequality fails. First take b≥1 and use the singleton problem of ONE-49, with N arbitrarily large, for example N≥6(b+e+p+1). We have p≤b+1. Indeed if e≥2t then p=2. Otherwise p≥3 and Σ(2^(t−e_i)−1)≥pt−e≥p−2, while failure implies b>2Σ(2^(t−e_i)−1). Set Y to be a collection of p sites to be specified.

The remaining budget observation of ONE-49 extends by adding the remaining erasures to the required number of distinguishing probes: erase that many disagreements, then split the rest. Also, after any all-NO prefix with u≥1 unseen sites there can have been no repeated tests in an optimal strategy. If u≥b+1 restrict the alternatives to those sites. The residual covering length N_b there is u, because in any shorter list the b+1 least tested sites have total count below b+1 by averaging. Thus u+b+e probes are needed. If u≤b, choose all unseen sites and b+1−u earlier singleton sites as the alternative. Such singletons exist by the large N and total budget. The alternative has u−1 lies left, again requiring u+b+e probes.

Follow the all-NO path, which must see every site. Take the batch crossing from v≥p unseen sites to fewer than p. If some sites remain unseen after it, the prefix property forbids repeats. If it sees all v, each new site is still queried exactly once. To check this when v≥b+2 choose any b+1 of those v as the alternative. At most v−b−1 probes in the batch may agree, and every excluded fresh site already uses one, so no excluded site or old site can receive any extra. Vary the excluded sites. When 2≤v≤b+1 take all v and b+1−v old singleton fillers. This pair consumes the remaining budget, so varying fillers rules out all old sites. Omitting any one fresh site and adding a filler allows just one agreement, ruling out its duplication.

Let Y contain the unseen sites after this batch and enough of its fresh sites to make p. Other sites receive NO. For each i in Y erase its requests during the first e_i batch slots starting with the crossing batch, then give YES through batch t. If a slot did not query i, it costs no erasure. Some sites may not yet have been queried. This only reduces growth. Here is why the strategy cannot force faster progress.

Once the crossing batch has passed, all sites outside Y have one NO each. At the beginning of each remaining batch let y_i be YES counts within Y, y their sum and z erasures used. Against the null take the alternative Y plus b+1−p outside fillers. Its remaining lie budget is p−1. The null has b−y. Together with e−z erasures the pair needs all remaining p−y+b+e−z probes. Thus the next batch can only use Y, since fillers can be varied. Omitting i from the alternative and adding a filler costs 1+y_i additional lies, so at most 1+y_i probes of i are possible in the batch whenever y_i≤p−2.

These caps hold inductively. During the erasing slots the credit is one, and thereafter it can at most double, so through t batches y_i≤2^(t−e_i)−1≤p−2 by the choice of p. Also 2y+z<b+e. In fact y≤b: for e≤pt this follows from failure with Σe_i=e, and for e>pt all y_i vanish. Thus the branch remains feasible. When the last batch begins, its capacity p+y is strictly less than the required p−y+b+e−z. If the crossing batch is itself last, bypass the Y strategy. At that point all v fresh sites must be queried exactly once. Give YES on just one of them, and NO elsewhere. The null uses one lie and an alternative consisting of the YES site plus any b other sites uses b lies. The batch cannot decide.

For b=0 failure is exactly e>2t. Use two sites and alternatives consisting of either one fault. While neither site has a nonerased reading, no fixed batch can query either twice. The pair comparing the null to a fault on the other site needs all but one of the remaining probes. Erase both sites through t batches at cost at most 2t. The last batch still faces at least one erasure and cannot guarantee both results. This finishes the lower bound. The last-p construction also supplies an alternative proof of ONE-49.

## ONE-53 · Mixed simulation

Run python3 -B mixed.py. It prints the threshold table, negative entries denoting no supported nonnegative flip count. For b=0,1,2 and e=0 through 3, it exhausts every cover pattern of length b+3 and every disjoint choice of up to b flip slots and e erasure slots in the full budget, counting unused suffix slots as well. Another 4510 seeded trials cover b=0 through 40 and e=0 through 10. See mixed.txt. These exercise the upper strategy. The worst-case lower argument is in ONE-52.

## ONE-54 · Why the kind of wrong answer changes the optimal depth

Under the Boolean baseline model of ONE-47, allow at most f false alarms and b missed detections, counted independently, plus e erasures. The fixed cost is N_(b+f+e), the fully adaptive cost is N_b+f+e, and the number of batches needed universally for that adaptive cost is exactly

1 + ceil((f+e)/2).

In particular with f=b=6 and no erasures the universal guarantee requires four batches. With only six flips in total two suffice. A false alarm on a negative probe under the alternative can consume a shared error allowance. Under independent budgets the full allowance for missing real detections remains available. This difference affects how many repeats can safely be requested at once.

## ONE-55 · A general rule for how errors share a budget

Assume a known null, repeatable deterministic Boolean probes, fixed alternative and finite covers as in ONE-47. Use a null allowance of f false alarms. Under the alternative let the number of missed detections plus ψ(number of false alarms) be at most b, where ψ is a nondecreasing nonnegative integer function on nonnegative integers with ψ(0)=0 and ψ(x+y)≥ψ(x)+ψ(y). An optional further cap of f on false alarms under the alternative changes none of the results. Both hypotheses allow e flagged erasures separately. The fixed and adaptive costs are those of ONE-54 throughout: only probes differing between the two hypotheses need be altered in the lower bounds. The fixed lower bound splits those differences into f false alarms under the null, b misses under the alternative and e erasures. The adaptive lower bound erases e, answers NO for N_b−1 probes and follows a surviving alternative truthfully for f more. Repeat after YES or erasure as in ONE-47 for the upper bound.

For R batches let t=R−1. Form A₀=0 and A_(j+1)=A_j+1+ψ(A_j). Seek the smallest integer p≥2 such that splitting min(e,pt) as evenly as possible into p parts e_i gives

ψ(A_(t−e_i)) ≤ min(b,p−2) for every i.

If no p exists, R batches suffice universally for every f. Otherwise the exact criterion for R batches to attain optimal adaptive cost universally is

f+e ≤ Σ_i [A_(t−e_i+1)−1+e_i].

The search need not enumerate all p. For each j from 0 through t let u=ψ(A_(t−j)). If u≤b and j(u+2)≤e, include u+2 as a candidate. Take the smallest. Indeed feasibility depends on the smallest allocated erasure count, and decreasing p to u+2 can only increase that smallest count. This is implemented by limit in charge.py. None denotes no upper limit on f. For example under ψ(x)=2x, b=30 and no erasures, three batches work universally through f=120. Under ψ(x)=x² the corresponding bound is 132.

### Sufficiency

For each column i of the initial N_b list maintain w_i=1−n_i+ψ(y_i) where n_i and y_i count nonerased NO and YES replies. Set c=N_b−Σ n_i, y=Σ y_i and z equal to erasures used. For truthful YES set D the alternative cost satisfies

Σ_{i∈D} n_i + ψ(Σ_{i∉D} y_i) ≥ |D| − c + Σ_{i∉D} w_i.

This follows by substitution and superadditivity. Keep credits nonnegative. Stop at y>f or c≤0. A column with credit ≥c or ψ(y_i)>b is compulsory in every surviving alternative. Use the remaining c+f−y+e−z tests there. The alternative has at most c−1 misses left and the null has f−y false alarms left. Otherwise request the full credits truncated to the remaining total, just as in ONE-51.

After t full batches without a decision or compulsory column, at least c columns have never had a NO. Such a column with z_i erasures has y_i≥A_max(0,t−z_i). In a batch without erasures its value advances by the recurrence. In a batch with any erasure it cannot decrease. Delaying entire first batches, one erasure each, attains the lower bound. Since ψ(y_i)≤min(b,c−2), equalizing the erasures among c columns would satisfy the feasibility test, so p exists and c≥p.

The total available credit covers the remaining budget if y+Σψ(y_i)+z≥f+e. Take any p never-NO columns. At a column with j≤t erasures its contribution is at least A_(t−j+1)−1+j. Additional erasures beyond t only raise the cost. The reductions from successive erasures are ψ(A_(t−j)) for j=0 through t−1, nonnegative and nonincreasing. Thus even distribution minimizes the sum. This gives exactly the stated sufficient bound.

### Necessity

When the criterion fails, use N sufficiently large singleton sites with exactly b+1 faults under each alternative. Here N_b=N. Take for instance N≥6(b+f+e+p+1). The crossing argument of ONE-52 applies with remaining null slack f in place of b and the same missed-hit budget b. For clarity, along an all-NO history with v sites still unseen there can have been no repeats. If v≥b+1 restrict the problem to the v untested sites. The residual cost is v+f+e. If v≤b fill the alternative with b+1−v earlier singleton sites, leaving v−1 misses and requiring v+f+e more probes. Such fillers exist by the large N and budget. The argument also rules out ending with unseen sites. When a batch first crosses from v≥p unseen sites to fewer than p, it therefore asks each fresh site at most once unless it covers all remaining sites. Even then, for v≥b+2 any b+1 fresh sites as alternative permit at most v−b−1 agreeing queries, used up by the other fresh sites. For v≤b+1 use all v plus fillers and then omit one in turn, allowing at most one query on the omitted site. This also rules out repeated older sites by varying fillers.

If that crossing batch is last, it cannot decide: on one fresh site give YES if f>0, otherwise erase it (failure then requires e>0). Give NO everywhere else. Compare the null to the alternative containing that site and b others. Otherwise form Y of p fresh or still unseen sites just as in ONE-52. Use the assigned e_i erasing slots first on each Y site starting with the crossing batch, then YES through batch t. Give NO elsewhere.

The minimal p is at most b+2 by the candidate rule. At any later batch start write y_i for YES on Y, y for their sum and z for erasures used. Before any extra outside queries, remaining capacity is T=p+f−y+e−z. If p≤b+1, the alternative containing all Y and b+1−p outside fillers requires the entire capacity by the pair argument. If p=b+2 this particular alternative is unavailable. In **both** cases, for each i use Y minus i plus b+2−p outside fillers. It has p−2−ψ(y_i) remaining misses, since the YES replies at i are false alarms. Accordingly the batch can contain at most 1+ψ(y_i) probes agreeing with this alternative. For p≤b+1 the full-Y comparison excludes all outside probes by varying fillers. For p=b+2 every outside probe agrees with every one of these alternatives. In this latter case if a total of l extra outside probes have already occurred, the remaining capacity is T−l and the agreement bound drops to 1+ψ(y_i)−l for each i.

These bounds enforce the recurrence inductively. In an erasing slot at most one query at that site is possible. Later y_i grows at most to A_(t−e_i) by batch t. Therefore ψ(y_i)≤min(b,p−2) and all comparisons used are feasible. Also y≤f: when e≤pt failure implies f>Σ[A_(t−e_i+1)−1], and for e>pt all y_i are zero. The optional false-alarm cap therefore holds. At the last batch the sum of the agreement bounds is at most p+Σψ(y_i)−pl, counting any new outside probes at least once. Failure implies y+Σψ(y_i)+z<f+e, so even that sum is below T−l. The last batch must instead have length at least T−l when p≤b+1. For p=b+2 the last-batch condition requires a further detail: a strategy might simply stop early. Pad its final batch to the full remaining length with arbitrary probes and ignore the extra replies. This preserves correctness, yet violates the same agreement bounds. Padding also works for the crossing-last case by the argument above. This establishes necessity.

For ψ=0 we have A_j=j, p=2 and the threshold f+e≤2t, giving ONE-54. For ψ(x)=x and b=f this specializes to the mixed budget theorem. The implementation uses integer arithmetic. Rapidly growing charges can produce very large intermediate A values even when the null bound sought is small.

## ONE-56 · Independent and shared error checks

Run python3 -B charge_test.py. charge.txt records exhaustive terminal transcript counts 2484,2104,1924,2104,2324 for charges 0,x,2x,x²,floor(x/2) respectively. For every b and f from zero to two, e from zero to one, it tries the null and all Boolean patterns with at least b+1 positive columns of length b+2. At every batch it enumerates the legal continuations, retaining separate false and missed counts. The general depth formula agrees with the earlier mixed algorithm for ψ(x)=x, b=f and with the independent formula for ψ=0, b=f on 330 parameter pairs each. These are finite cross-checks of the upper procedure and formulas.

## ONE-57 · Invert the theorem without iterating through the erasures

For the charge model of ONE-55 the desired minimum batch count can be computed directly from growth levels. This matters when the allowed erasure count dwarfs the interesting part of the feedback process. Let V_u=A_(u+1)−1. Start a running maximum T at floor((e−[f=0])/2), where brackets indicate a truth value. For u=1,2,… until ψ(A_u)>b or V_u≥f, take

p=2+ψ(A_u),    (a,r)=divmod(e,p).

If (p−r)V_u + rV_(u−1) < f, include a+u in T. Return T+2.

Indeed T is the greatest number of prefinal rounds t for which the criterion fails, with −1 for no failure. At e≥2t the smallest p is two with all t rounds erased, giving the initialization. Otherwise let p be the least feasible count at a failed t and put u=t−floor(e/p)>0. Then p must equal 2+ψ(A_u), since reducing it to this value could only increase erasures per column. The displayed inequality is exactly failure at that t. Conversely any feasible p satisfying the strict inequality certifies failure: the least feasible p can only reduce the cost, by discarding extra columns and reallocating their erasures to the others, which cannot increase cost. At least one column has level u, justifying the stopping rule. The cost for a column includes its erasures when comparing to f+e. The procedure is independent of table length and never traverses the erasures.

Run python3 -B depth_fast.py. depth_fast.txt records 25850 comparisons with the direct depth formula over five charge models. With b=f=10^100 and e=10^50, quadratic charging evaluates nine growth levels and returns 5·10^49+2 batches. Linear unit charging evaluates 332 levels for the same depth. With e=0 the respective depths are nine and 167.

## ONE-58 · Two endpoint calculations for linear charges

For ψ(x)=λx with positive integer λ set z=1+λ. If f=0 the answer is 1+ceil(e/2). Otherwise define

U=floor(log_z(1+floor((f−1)λ/z))/2),   C=floor(log_z(b+1)),   v=min(U,C).

Initialize T=max(floor(e/2), v+floor(e/(z^v+1))). If C>U apply the ONE-57 test just once more at u=U+1, including that candidate in T if it qualifies. The answer is T+2. Use integer logarithms here so powers at a boundary remain exact.

To verify this, A_u=(z^u−1)/λ, p=z^u+1, V_u=z A_u. The full cost p V_u=z(z^(2u)−1)/λ is strictly below f exactly through U. Above U+1 even the smaller cost p V_(u−1) reaches f. The charge cap gives u≤C. In the automatic range maximize u+e/(z^u+1) before flooring. The second derivative of the nonlinear term is e(log z)² z^u(z^u−1)/(z^u+1)^3≥0, so one of the endpoints suffices. This eliminates the loop over all forced depth levels.

Run python3 -B linear_depth.py. linear_depth.txt records 50000 seeded comparisons with ONE-57. At b=f=10^100000 and e=37, respective depths for λ=1,2,3,10 are 166097,104796,83050,48014. All powers and logarithm comparisons use integers. These are planning outputs. They require no generation of a corresponding probe list.

## ONE-59 · A trillion-tick replay problem

How accurately must a digital clock imitate an irrational rate to preserve every observation? Consider 13 sites, sample size three, faults at 1,2,8. Use the continuous phase θ_t=(β+tα) modulo 1, β=1/17 and α=√2−1. The phase index for ONE-01 is floor(13θ_t). For the first N=10^12 ticks, starting at zero, the count is one on 692307692311 ticks and zero otherwise. We can reproduce this entire record in different ways.

| Instrument or representation | Exact minimum for this record |
| --- | --- |
| Binary rate and phase fractional widths, summed | 115 bits, split 81 and 34 |
| Ternary fractional widths, summed | 74 trits, split 50 and 24 |
| Decimal fractional widths, summed | 36 digits, split 24 and 12 |
| Common integer modulus for a modular clock | 1513744654945 |
| Length of a loop starting immediately | 994309609247 |
| States in an autonomous deterministic generator with startup allowed | 746528853616 |

The first three totals count two independent fixed-point parameter fields, not the arithmetic circuitry or running state. The clock rows assume the stated phase-to-count map. The final two rows allow arbitrary output words. The calculations use SAMcalc's real enclosures and floor sums without storing a trillion observations. The individual results and assumptions follow.

### Rate certification

The count here vanishes on [1/13,3/13) and [9/13,11/13), and equals one elsewhere. Let E be all genuine discontinuities on the circle, excluding cancelled jumps. Define

S(n,a,b)=Σ_{0≤t<n} Σ_{e∈E} floor(b+ta−e).

At fixed b, increasing a from l to h makes each summand nondecreasing and the difference counts all edge crossings, including a crossing at h and excluding one at l. Consequently S(N,h,b)=S(N,l,b) exactly when the whole count record is constant throughout that rate interval. Merely checking the two count records is insufficient. In a two-site one-fault example from zero, rates zero and one give the same four counts but a rate of one half changes tick one. Binary search in n identifies the first uncertain tick. All sums at rational arguments use floor_sum after clearing denominators. Count histograms use floor differences for each constant phase block.

In drift.py, evaluate('sqrt(2)-1',40,absolute=True) gives rational endpoints of a certified enclosure. Their scores agree over N ticks. The maximal connected safe rate interval with phase held fixed is

[87384021723341/210963690379195, 20528496491078/49560174643889).

Its bounding events are at ticks 954586834295 and 224254183909. The first binary, ternary and decimal grids with a point in this interval have 80,50,24 fractional places respectively. To isolate a boundary, bisect a score transition until the bracket is shorter than 1/[D(N−1)]², where D is a common denominator of b and the edges. Each event has denominator at most D(N−1), so there is only one distinct event rate in that bracket. Find a witnessing tick by prefix search and recover the rational event exactly. See drift.txt.

## ONE-60 · The joint phase and rate polygon

Write l_t,u_t for the successive lifted boundaries enclosing the reference b+ta. The region with identical edge floors is

l_t ≤ b′+ta′ < u_t   for 0≤t<N.

For the example this connected region is bounded by only four ticks: 119515287567, 224254183909, 746528853615 and 954586834295. The exact active lines appear in registers.txt. Each boundary is a genuine count jump. Remaining in the same open strip pattern preserves every observation, and leaving a strip via a continuous path changes that tick. All lower edges are included and upper edges excluded as indicated by the inequalities.

To find the polygon without scanning t, start with the closed constraints at zero and N−1. For each candidate vertex the phase displacement is affine in t and changes sign at most once. On the side with nonpositive displacement compare the true edge floors to the candidate floors by subtraction. On the positive side compare ceil(candidate−edge)−1 to the true floor, since equality at the upper edge is admissible for the closure. Each difference is nonnegative. The sum on each time range is computed from prefix floor sums, using ceil(x)=−floor(−x). A positive result locates a violated constraint by binary search. Add such constraints and repeat. Once all vertices pass, convexity certifies the closed polygon. Vertical slices restore the exact half-open convention. With each failed round at least one new tick enters. The algorithm terminates after finitely many rounds, with no general claim of a logarithmic number of cuts. In polygon.txt the trillion-tick instance ends with 94 retained ticks and four vertices.

## ONE-61 · Ruling out disconnected aliases

There are exactly two regions on the full unit square of rate and phase. Besides ONE-60's polygon there is its reflection by (a,b)↦(1−a,12/13−b), with the half-open convention reapplied in the actual clock coordinates. Reflection about phase 6/13 interchanges the two zero arcs. Their endpoints are treated explicitly because a half-open arc reverses under reflection.

The finite certificate in global_clock.py and global_grid.py starts by intersecting the unit square with every allowed lifted strip for each of the first 32 observations, splitting into convex cells. The bounds of each current polygon give finite ranges of possible integer lifts. Only positive-area pieces need be retained: a feasible solution of finitely many lower-closed, upper-open conditions on the unit square can be perturbed slightly by increasing both coordinates and still satisfies every condition. The numbers of pieces after 4,8,16,32 ticks are 27,11,6,2. The two remaining closures are reflected copies. Every vertex of the reference one is checked against the first 32 reference strips.

For a later block [T,H) the code checks that for every vertex its phase displacement relative to the rational reference enclosure endpoint has magnitude strictly below 2/13 at T and H−1. By affinity this holds on the whole polygon and block. Distinct lifted intervals with the same output are separated by at least 2/13. Thus any surviving point must use the very same lifted interval in that block. Apply the reflected argument to the other polygon. To bound the next block, the code clips this outer approximation by only 17 selected constraints per block. Every true solution remains inside. This induction reaches N (global_grid.txt). The full construction of ONE-60 now supplies all constraints in either orientation. The rational reference phases have denominators dividing 17 times a power of three, so none equals a genuine edge of denominator 13. The reflection describes the opposite lifts, regardless of which endpoint is used to index those strips.

## ONE-62 · Counting legal clock settings with floor sums

Take rate grid i/Q and phase grid j/P. Split the polygon by vertex abscissas. In each resulting vertical strip, let l−ta and u−va be the active lower and upper bounds on phase at rate a. Then the number of phase settings at rate i/Q is

ceil(P(u−vi/Q)) − ceil(P(l−ti/Q)).

Summing over integer columns of the strip requires two floor_sum calls. Strip endpoints can be assigned to either adjacent piece, and the rightmost vertex alone has zero width. Prefix counts locate a legal pair by binary search. registers.py uses this on nested radix grids. It first finds a common width R, giving an upper bound 2R on the minimum sum. For each rate width through the running upper bound it decreases phase width as long as a solution exists. Grid nesting makes this exhaustive.

For radix two the reference orientation needs total width 120 and the reflected orientation needs 115. For radix three the two totals are 76,74. For radix ten they are 36,37. Minimum common widths in either orientation are 78,50,24. Explicit winning numerators (rate,phase) for the best splits of ONE-59 are (1416344698454479838550537,14847760245), (420534904789533984844277,244090685375) and (414213562373095048801688,58823529412) respectively. See registers.txt and global_grid.txt.

## ONE-63 · A different minimum for modular hardware

The accumulator (89043803232 + 627013566048 t) mod 1513744654945, divided by its modulus, generates the record. Write Q for this modulus and p for the increment. To check the record, split the time range at the crossing of the two affine phase lines, as in ONE-60. For an exact half-open test use floor on both sides. Equality of prefix sums at the split and end implies equality term by term because the summand differences have constant sign on each side. clock_certificate.py also checks the real enclosure by squaring its endpoints after adding one.

Let L,H be the smallest and largest rate coordinates from the four critical ticks. A feasible rate lies strictly between them since the extreme slices have zero height. The number of integer numerator and denominator pairs with denominator d from 1 through Q−1 and ratio in this open interval is

Σ_{d=1}^{Q−1} [ceil(dH)−floor(dL)−1] = 0.

This takes two floor sums. Reflection preserves the denominator. Thus no smaller common modulus is possible, even if phase could be set freely. modulus.py searches the cumulative count by doubling and binary search, then checks phase grid feasibility at the first candidate. Both orientations succeed there (modulus.txt). The four-tick check in certificate.txt suffices for this lower bound given ONE-61.

## ONE-64 · The shortest immediate loop

A loop of length K from tick zero works exactly if the first N−K outputs occur again starting at K. Use the equivalent clock of ONE-63 with a=p/Q and b=89043803232/Q. For this rate the first 32 phases have maximum circular gap 63018038201/Q<1/13, unchanged by translation. This gives a useful test for any two starts at this rate.

If two starts differ by circular distance at least 2/13, order them so the shift is positive and at most 1/2. The first zero interval [1/13,3/13) shifts off itself and can overlap the second zero interval by at most 1/26. Thus an interval of length greater than 1/13 detects a change. The 32 phases visit it. For a smaller displacement, an unchanged record cannot jump into a different interval of the same output because those intervals are separated by at least 2/13. Therefore equal records of length at least 32 are exactly membership in a single lifted phase interval modulo one. For the original prefix the interval stays within the unit cell because the 32-tick test in global_pre.txt has already separated the two orientations and the rate is fixed.

replay.py tests K in increasing blocks by halving the minimum required overlap, starting at N/2. Within a block compute the phase interval for that minimum overlap by bisecting the monotone score in b. Its endpoints are on the grid with denominator lcm(13,Q), since the reference clock is rational. Two floor sums count candidate K with (b+Ka) mod 1 in this interval, and prefix bisection lists them in order. Recheck each candidate at its actual overlap N−K. All shorter periods are thereby excluded. replay.txt records just three candidates through the first success, K=994309609247 with overlap 5690390753. This loop can be shorter than the smallest modular clock because it may store an arbitrary word.

## ONE-65 · Startup saves 247780755631 states

For an autonomous deterministic generator each state emits one symbol and has one successor. If state i equals state j with i<j<N, the suffix beginning at j must occur also at i, with overlap allowed. Conversely such a match allows states 0 through j−1 with the final transition returning to i. Thus the minimum state count is N minus the length of the longest suffix occurring earlier. No external tick counter is free in this model.

lasso.py reverses the observation order, using rate −a from the final phase. For a proposed suffix length n it finds the stable phase interval relative to that start by the same score inversion. Two floor sums count shifts of 1 through N−n lying in this interval modulo one. Existence is monotone as n decreases, so binary search gives the longest repeated suffix. The mesh argument applies equally to this reversed orbit. lasso.txt records length 253471146384 and exactly one earlier occurrence at the optimum.

A direct certificate avoids the search. Put J=746528853616. A suffix starting at J−1 contains both tick J−1 and tick 954586834295. Their upper and lower margins to the next respective boundaries are 9/(13Q) and 6/(13Q). Both are smaller than 1/Q. Thus an earlier occurrence, already forced into the same local intervals by the mesh test, would require a shift strictly between −1/Q and 1/Q. All shifts are multiples of 1/Q and none is zero for a positive lag below N, since p²≡−1 mod Q and Q>N. No earlier repeat of that suffix is possible.

For the suffix starting at J, the shift to tick J−p changes phase by +1/Q modulo one, again by p²≡−1. The exact score difference over ticks J through N−1 for this phase increment is zero (certificate.txt). Hence the record needs exactly J states: 119515287568 startup states followed by a cycle of length 627013566048.

## ONE-66 · Reproduction and boundary fault

From this folder run the following with Python 3.11 or later and the unmodified engine.

    python3 -B drift.py
    python3 -B polygon.py
    python3 -B drift_test.py
    python3 -B registers.py
    python3 -B register_test.py
    python3 -B global_clock.py
    python3 -B global_grid.py
    python3 -B modulus.py
    python3 -B replay.py
    python3 -B lasso.py
    python3 -B clock_certificate.py

The last command checks the short replay certificate directly. The global claims about disconnected components also use global_grid.py. The first vertex separator used the positive-displacement formula at exact equality, so ceil(integer)−1 undercounted an edge. The randomized check detected a repeated constraint (drift_test_failed.txt). Equality now uses the nonpositive branch. The example vertex log remained identical (polygon_before.txt and polygon.txt). drift_test.txt records 500 seeded draws with constant traces skipped. For nonconstant cases the histogram, rate bounds and vertex sets were compared with direct small instances. register_test.txt reports 360 grid checks against explicit enumeration. lasso.txt compares the suffix search with direct word slices at five lengths from 100 through 5000. At 100 the repeated suffix has length 30 and the search reports None because this example implementation handles overlaps of at least 32.

## ONE-67 · Why four ticks were enough for the rate

Suppose a finite list of observations fixes the lifted phase intervals l_t≤β+tα<u_t. A lift specifies both the observed part of a turn and which turn of the clock contains it. For a given rate the permitted initial phases form a nonempty interval precisely when

l_t−tα < u_s−sα   for every ordered pair t,s.

Thus a bounded rate projection has an open lower endpoint supplied by two ticks and an open upper endpoint supplied by two ticks. Four ticks suffice to preserve the exact rate projection. This explains the short rate certificate in ONE-63. Requiring a realizable integer initial state as well as an integer increment at the same modulus changes the universal bound.

## ONE-68 · Five ticks always suffice for an integer clock on fixed lifts

Assume a positive feasible minimum modulus M, integer increment and initial state, rate and phase in [0,1), and finitely many half-open lifted strips as in ONE-67. There is a sublist of at most five ticks with the same minimum modulus. The bound is sharp. We use the width-one theorem of Howe for empty lattice three-polytopes, as stated by [Blanco and Santos, p. 36](https://arxiv.org/pdf/1601.02577#page=36). The geometric argument applying it to clock witnesses follows here.

For M=1 the empty list suffices. Otherwise form the finite set of normalized clocks (a/q,b/q) with 1≤q<M and 0≤a,b<q. Choose a minimal family of individual half-plane inequalities from the observations excluding all these points. Replacing each by its whole tick at the end only tightens the constraints and retains the optimum. Perturb lower closed bounds slightly outwards to make every inequality strict, preserving membership of every point in this finite set and of a chosen optimum Y. Upper strict bounds already work. Each inequality has a private point failing it alone. Relax each inequality in turn, keeping it strict, until the first private point lies on its boundary. Such a point always exists because relaxation of the other inequalities retains the old private point. No smaller clock enters. At completion choose one boundary contact per inequality, strictly inside every other half-plane. Choose its primitive integer triple X_i=(a_i,b_i,q_i). Use Y also for the integer triple of the optimum.

The convex hull of the origin, all X_i and Y has these points as vertices and contains no other lattice points. Indeed homogenize each relaxed inequality in the third coordinate. Its equality face contains the origin and exactly its own contact among the other generators, exposing that segment. The origin and Y are unique extrema of the third coordinate. Any additional lattice point would have height strictly between zero and M, normalize into the unit square and either satisfy every strict inequality or lie on such a segment. The former contradicts exclusion and the latter contradicts primitivity.

At most eight vertices are possible by parity of the three integer entries: otherwise an integral midpoint is an extra point. In dimension below three at most four are possible by the same argument in the lattice of the linear span. Hence the only obstruction to five contacts would be eight vertices including six contacts.

In this case Howe's theorem places the vertices on two consecutive parallel lattice planes. Each contains four by planar parity, and each quadruple forms a parallelogram. For the latter fact triangulate an empty lattice quadrilateral by a diagonal. Each triangle is unimodular: a nonunit fundamental parallelogram would supply a nonvertex lattice point in one of two reflected copies of the triangle. Take the diagonal from (0,0) to (1,0) in lattice coordinates. The other vertices are (i,1),(j,−1), and the crossing of diagonals gives 0<i+j<2, forcing i+j=1.

The layer through the origin therefore has vertices 0,U,V,U+V. Its sum vertex cannot be a contact: a linear functional exposing the contact segment would have to vanish on both U and V as well. Thus U+V=Y. All four vertices of the other parallelogram would have to be contacts. Each would need a functional maximizing uniquely there on that plane while taking strictly negative values on U and V. Restricted to the common plane of directions, these functionals form an open quadrant in the U,V dual basis. They cannot expose all four corners. Indeed the four sign combinations on the two independent edge directions of the other parallelogram are required. Express U as a linear combination of those directions and choose the signs making every nonzero term positive. This contradicts negativity on U. Hence six contacts are impossible. The argument improves the earlier seven and six bounds in the exchange.

## ONE-69 · A five-tick example

Take seven bins in [0,1) with the six internal thresholds

8/27, 355/1000, 2/5, 21/44, 715/1000, 7605/10000.

Use lower-closed bins labeled from zero. At ticks 0,4,8,9,11 the accumulator with increment 22, start 21 and modulus 46 gives 3,2,0,6,5. No smaller clock matches, even if the turn numbers are withheld. When they are supplied, use the turns of the displayed accumulator. Deleting each tick in the stated order admits respectively the following triples (increment, start, modulus):

(21,21,44), (15,13,31), (13,12,27), (12,11,25), (10,10,21).

Each matches all the other bins and turns. Thus five distinct ticks really are necessary. Run python3 -B five.py for exhaustive enumeration of the smaller normalized clocks (five.txt) and python3 -B five_check.py for a separate SAMcalc floor_sum readout of these six clocks (five_check.txt).

ONE-69a. The discovery search hunt.py used a restricted neighborhood of candidate numerators and 20000 seeded trials at most. Its trace hunt.txt led to five one-sided constraints, checked on the full smaller grid by verify5.py (verify5.txt). Converting those inequalities into a common bin alphabet initially admitted a modulus-25 clock. Adding a threshold at 2/5 alone left it feasible. The boundary 761/1000 was above the intended phase 35/46. Moving it to 7605/10000 separated the two readings. See five_before.txt and five_mid.txt. The exhaustive result concerns the final stated bins.

## ONE-70 · Without turn numbers, even one bit can cost half the record

Observe the binary gate [0,1/N) for N≥2 ticks starting from phase zero at rate 1/N. The word is a single one followed by N−1 zeros. Its minimum modulus is N. With no turn information and N≥3, exactly 1+floor(N/2) observed ticks are necessary and sufficient to exclude every smaller clock.

Tick zero is indispensable, since a constant zero clock of modulus below N works without it for N≥3. For N=2 the only modulus-one clock always outputs one, so tick zero is redundant and the correct minimum is **one** for that endpoint. For N≥3, every tick j from ceil(N/2) through N−1 is indispensable too: rate 1/j from zero agrees everywhere except j. Conversely every smaller modulus has a positive multiple in that upper half (take its last multiple below N). There the output must repeat tick zero. Thus the bound is exact for N≥3. The gate itself is a size-one inspection of the first of N sites. five_check.txt records the multiple and individual witness checks through N=64.

## ONE-71 · Missing ticks alone can require five

With 61 equal bins, increment 54, start 78 and modulus 83, read ticks 2,4,5,7,9. Their labels are 14,33,11,30,48 with lifts 136,216,255,335,414. Exhausting every smaller normalized integer clock leaves no match even on residues. Deleting each tick respectively admits (50,73,77), (41,59,63), (43,62,66), (37,54,57), (30,43,46) even on lifts. Run python3 -B uniform_check.py for enumeration and SAMcalc floor_sum checks (uniform_check.txt). The seeded search uniform.cpp (g++ -O3 uniform.cpp -o uniform && ./uniform) only generates leads. ONE-71a. An earlier mask shifted beyond its word size (uniform_unsafe.txt), so the corrected search caps the tick range (uniform.txt). ONE-71b. The restricted binary search binary.cpp found at most four (binary.txt). The sparse binary maximum remains open.

## ONE-72 · A continuous recording fits in four lifted readings

Measure in bin widths. Suppose y_i=floor(B+iA) for i=0,…,N−1 with real B,A. At most four ticks preserve **all** real solutions. For trial slope a in the feasible open interval I from ONE-67, the allowable intercepts lie between

L(a)=max_i(y_i−ia) and U(a)=min_i(y_i+1−ia), including only L.

Each envelope changes its winning line at most once inside I. To see why, take any lower change at a=p/q reduced. At a feasible intercept the fractional parts cycle with period q. The maximizing indices are exactly those with smallest fractional part. A tie entails a full cycle, so the earliest such i satisfies i<q and i+q<N. Immediately to the right i wins. A later change would have to involve an earlier index j=i−d, with 0<d<q. But the mirror i+d is present too. The fractional part at i is below 1/q, hence

y_i−y_{i−d}=ceil(dp/q)=1+floor(dp/q)=1+y_{i+d}−y_i.

At the proposed tie the upper line of i+d meets the lower line of i, impossible inside I. Negating y gives the upper assertion by reflecting a strictly interior realization (use 1−B,−A). Such a realization exists at each feasible rate because L<U. The retained lines still meet at the finite endpoints by continuity, and convexity prevents any extension beyond them. N≤2 is immediate. This establishes the claim including the half-open conventions.

Keep the unique winners on open subintervals after each appended tick. This works inductively since intersecting with the new strip preserves redundancy of discarded constraints. Four are needed even to certify minimum modulus. For seven bins take (4,1,11) giving 0,3,5,8. Smaller matches after deleting ticks 0,1,2,3 respectively are (2,1,6), (2,0,5), (3,1,8), (3,1,9). See consecutive_fast.py and consecutive_fast.txt, also consecutive.py and consecutive.txt for a five-reading example with four indispensable ticks.

## ONE-73 · A logarithmic sample forces every label even without turn numbers

Let K≥2 equal bins cover a turn. Given a realizable record w_i=y_i mod K, select at most 2+6 ceil(log₂(N−1)) ticks for N≥2. Any real clock agreeing there agrees **everywhere in the record**. For K≥3 replace six by four. Selection depends on the reference record.

Start with ticks 0,1. For K≥3 normalize lifts by subtracting whole turns so y₀=w₀ and the first increment d is in [0,K−1]. All increments are among d−1,d,d+1, distinct modulo K. Thus a known prefix fixes its lifts. For K=2 orient the slope into [0,1] by adding whole turns per tick and reflecting if needed. Reflection B'=1−B−ε, A'=−A negates all floors for small enough positive ε on the finite record, preserving parity. Normalize y₀ as before. Now each increment is 0 or 1, determined by parity. This is a representation for proving label agreement only.

Suppose agreement through t≥1. Set h=min(2t,N−1). Select the supporting ticks of ONE-72 for the prefix through h. To infer their lifts beyond t, use

C_i=y_{t+i}−y_t−y_i+y₀, 1≤i≤h−t.

For each record these carries are all in {0,1} or all in {0,−1}, by comparing the fractional parts at t and zero after adding iA. For K≥3 each queried residue fixes the carry. For binary labels, if any carry is nonzero in the reference also select t+i at its first occurrence and the preceding tick. The preceding carry is forced to zero by parity (C₀=0). The next increment is fixed by parity, giving the sign of every nonzero carry. If none occur, each queried carry must be zero. Thus the support lifts agree and force the longer prefix. Iterate with t=h.

The order is sharp for each fixed K. Suppose r selected ticks force the all-zero word. If (2K)^r<N, two distinct rates j/N, 0≤j<N, starting at zero fall into the same 2K equal subbins at every sampled tick by pigeonhole. Use their difference modulo one, starting at 1/(2K). Every sample still lies in bin zero. Yet the full trajectory relative to its start traverses a nontrivial finite subgroup, reaching circular distance at least 1/3, outside that bin. This lower bound concerns full agreement, leaving minimum-modulus certification as a separate question.

Run python3 -B ladder.py. For K=2,3,4,7 and lengths 3,6,10,17,33 it compares every distinct record from normalized moduli through 15 with all alternatives in those sets. For 512 readings at (1414,31,3201) using SAMcalc floor_sum, 26 binary samples or 16 seven-bin samples suffice (ladder.txt). The current streaming reduction works on lifts. The label selector stores the input and computes binary prefix sums directly.

## ONE-74 · Finding the samples without generating the recording

**138 selected binary readings force one trillion readings** for increment 1414213562373, start 31, modulus 3201000000001. Reproduce with

    python3 -B jump.py 2 1000000000000 1414213562373 31 3201000000001

The output jump12.json lists every time and label. Any constant-rate clock with matching sampled labels and two equal bins gives the same trillion labels. This assumes a clock of the stated type. A recorder free to change one output arbitrarily can defeat any skipped tick.

Here is how to compile the certificate directly from a rational reference. In the word floor((ai+b)/m), m>0, remove integer slope and intercept by Euclidean division, making 0≤a,b<m. This affine translation preserves the supporting indices. Let H be the final reduced reading. If H is zero or N−1 the word is affine and both endpoints suffice by interpolation. Otherwise the endpoints force every candidate real slope s strictly between 0 and 1. For each j=1,…,H the first crossing x_j=ceil((mj−b)/a) occurs inside the record. For candidate intercept d, the ticks x_j−1 and x_j enforce

s(x_j−1)+d < j ≤ s x_j+d, equivalently floor((d−j)/s)=−x_j.

Write j=H−i. The reversed negative crossing times are themselves a floor word with parameters (length H, modulus a, numerator m, offset b−mH). Recurse, then keep only the at most four selected crossing pairs plus the two endpoints. These enforce every crossing and hence the whole word. Reduce these at most ten ticks by ONE-72. The modulus descends by Euclid, giving O(1+log m) levels with bounded work in exact arithmetic operations per level.

Apply at each doubling in ONE-73. For binary orientation the discrete reflection uses b'=m−b−1. To find the first nonzero carry, subtract two SAMcalc floor_sum calls over 0..j with intercepts (at+b) mod m and b mod m. Carries have a common weak sign, so nonzero sum is monotone as a predicate and binary search suffices. Cost is O(log² N) floor_sum calls for guards plus one call per sampled label for output and O((1+log m) log N) support levels for N≥2. No word-length loop or table is needed. The trillion case uses 696 levels and 1632 guard calls. Running python3 -B jump.py without arguments compares against explicit ladder.py on 1200 seeded records of lengths 1–65, moduli 1–89 and K in {2,3,4,9}. All selected indices and final lifted supports matched (jump.txt).

## ONE-75 · How far can a single label see?

Knowing the lifted prefix through tick t≥1, when does a single additional residue at tick j>t determine its lift? Use the normalization of ONE-73.

For K≥3 the exact universal horizon is **rt with r=ceil(K/2)**. Write j as a sum of at most r positive integers ≤t. The new lift equals the sum of the corresponding prefix lifts less the repeated starting offsets, with at most r−1 carries each of magnitude ≤1. Thus any two possibilities differ by at most 2r−2<K. At j=rt+1 take slopes r/j and −(K−r)/j, intercepts 0 and (K−r)t/j respectively. Both prefixes are zero. The new readings r and −(K−r) coincide modulo K.

For binary labels with slopes oriented into [0,1], the horizon is **floor(3t/2)** for t≥2. Indeed set j=t+i with 1≤i≤t/2. If two candidate lifts at j differed by at least two, then for every d from i to t their increments over the last d ticks would differ by at least two. Each lies within one of *every* length-d increment in the common prefix because any fixed-length displacement of a floor line has at most two consecutive values. So all prefix increments over d ticks must be identical. Subtracting neighboring sums shows that d is a period of the t one-step increments. Periods i and i+1 force these all equal. To see this, positions k and k+1 agree through their common copy at k+i+1 for 1≤k≤t−i−1, then period i extends the first t−i≥i equal positions. With all increments zero the new displacement over i steps can only be zero or one, and with all increments one it can only be i−1 or i. Either contradicts a difference of two.

For sharpness take s=floor(t/2), j=floor(3t/2)+1. The lines 3x/j and (x+j−s−1)/j at integer x both read zero through s and one from s+1 through t. At j they read three and one. For t=1 parity determines the next increment at tick 2, and at tick 3 the lines 0 and 2x/3 give ambiguity. An independent polygon search over binary increment words, ambiguity.py and ambiguity.txt, found the first ambiguous tick for 2≤t≤37. Its sentinel 2t+1 at t=1 only records no ambiguity through 2. halfjump_check.py checks the sharp construction at its transitions through t=999.

## ONE-76 · Only two new supporting ticks beyond the midpoint

For any prefix through h, if the lower envelope has two active lines their interior tie at p/q has first index i<q with i+q≤h, so i<h/2. The same holds for the upper envelope. Thus **at most two** support ticks exceed h/2.

Starting at the desired final tick, find its prefix support by ONE-74. Let s be the last support time. Require a shorter prefix through t=ceil(2s/3) for binary (t=1 for s=2) or t=ceil(s/r) otherwise, with r from ONE-75. Select the support ticks beyond t and recurse on the prefix through t. Stop with ticks zero and one or the only tick. By ONE-75 the shorter prefix and selected labels determine every supporting lift, and thus every reading. The support times for h can also be used for the record ending at s since all those constraints occur by s. Hence binary, three and four bins need at most two new labels per stage. Larger alphabets need at most four. The resulting O(1+log N/log K) sample count is optimal up to a universal factor by ONE-73 and the need for a nonempty sample. The compiler takes O((1+log m)(1+log N/log K)) exact arithmetic operations for supports plus one SAMcalc floor_sum call per selected output label.

Run python3 -B halfjump.py. For the trillion ticks of ONE-74 the complete lists and recursive paths in halfjump.jsonl give the following counts.

| Equal bins | Selected labels | Stages | Euclidean levels |
|---:|---:|---:|---:|
| 2 | 73 | 49 | 851 |
| 3 | 58 | 33 | 404 |
| 4 | 57 | 33 | 536 |
| 7 | 37 | 18 | 204 |
| 61 | 21 | 8 | 74 |

The binary plan uses more Euclidean levels than ONE-74 but eliminates its 1632 guard calls. The initial version halfjump_initial.py (halfjump_initial.jsonl) used the weaker factor K/2 for K≥4, requiring 39 labels at seven bins. Run python3 -B halfjump_check.py for comparison against every distinct word through modulus 12 at lengths 3,8,19,35 for K=2,3,4,5,7,61 (halfjump_check.txt). These are sufficient plans. Their exact minimum sizes remain open.

## ONE-77 · An exact finite test for hiding a turn

Consider a reference that stays in bin zero on ticks 0,…,h with h≥1, K≥2 equal bins. Let T be the ticks sampled. Both endpoints are necessary since a sufficiently slow drift can leave the bin only at the last tick or, by reversal, only at the first. With both endpoints present the following gives a finite test against **all real clocks**.

For every reduced a/d with 2≤d≤h and 0<a<d, check that the residues at mod d for t in T do **not** fit in any circular interval spanning at most floor((d−1)/K) integer steps. This is necessary and sufficient to force the entire zero word. Here “at” means a times t.

Indeed write phase in turns and normalize initial phase into [0,1/K). A sampled match means integers l_t with l₀=0 make the spread (maximum minus minimum) of x t−l_t strictly less than 1/K for some real slope x. The intercept can always shift the minimum to zero. If l_t is an integer multiple of t, interpolation forces the whole word. Conversely, when the entire word matches, consecutive lifted floor increments in bin units are multiples of K and differ by at most one, hence are constant. So a counterexample has l_t other than an integer multiple of t.

Fix such a vector and minimize its spread over x. The continuous piecewise linear function grows at both ends. At its minimum two lines tie, since unique distinct extrema give nonzero derivative. Thus the minimizing rate has denominator ≤h, and cannot be integral since integer spread below one implies zero and l_t proportional with integer coefficient. Conversely any such noninteger rational passing the short-arc test allows a sampled match and cannot give the full word. Its period d≤h visits all d evenly spaced phases, which cannot fit strictly inside a bin. In fact one need check only denominators arising from tick differences and only arcs starting at a tied site.

## ONE-78 · A longer record can take fewer samples

For binary readings a constant record through tick 17 requires seven samples, for example 0,1,2,3,5,9,17. Through tick 20 it requires just six, for example 0,2,5,6,13,20. The extra times give new probes of otherwise hidden motion. For three bins the cost drops from six at tick 38 to five at 39. For four bins it drops from five at 18 to four at 19.

Run python3 -B constant.py. It constructs a bit mask for each competing rational arc and tries internal subsets in increasing size until all masks are hit. Only one slope orientation is needed since reflection preserves the shortest arc length. constant.txt gives K, h, minimum sample count, then a witness for all h from 1 through 44,49,40 at K=2,3,4 respectively. python3 -B array_check.py checks selected witnesses by scanning all slopes of the finite test, anchoring the arc at each sample. At h=17 it covers all 1820 six-site choices containing both endpoints using 75 counterclocks with SAMcalc floor_sum word checks (array_check.txt).

## ONE-79 · Compose sparse verification across scales

If T forces constant output through h and U does so through g, then T union hU forces it through hg. Indeed the first h+1 labels agree, and so do those on the progression spaced by h. Lift in bin units and subtract whole turns per tick to make the first h+1 lifted labels zero. The absolute rate is then below 1/h. Between successive progression sites the phase moves by less than one bin, so equal labels there force equal lifts. Interpolation finishes the proof.

The sets share zero and h. Repeating a size-r design n times therefore needs only 2+n(r−2) labels for horizon h^n. In particular the six binary sites at h=20 give growth factor 20^(1/4)>2 per extra label. The initial exchange used r−1, corrected to r−2. For comparison the three sites 0,1,K suffice for h=K by ONE-77 since every denominator 2..K already separates ticks zero and one. Thus simple geometric sampling gives factor K.

## ONE-80 · A packing bound that charges for each separation

For r=d+2 distinct sites including zero and h forcing a constant word, necessarily

(d+1)h ≤ sum over i<j of (t_j−t_i) ≤ (2K)^d,

with sites in increasing order. The first inequality counts the endpoint pair and both endpoint distances of each interior site. For the second, gcd(T)=1 since otherwise a reciprocal-gcd rate hides. Therefore the two integer columns 1 and t extend to a unimodular basis. Subtract the first row from each other row then reduce the remaining primitive column by Euclidean integer row operations to see this directly. Let P map into the remaining d coordinates in that basis, annihilating 1 and t and sending the integer lattice onto Z^d.

The image under P of the open r-cube of side 1/(2K) packs by integer translations. An overlap for a nonzero translation would give an integer vector l with Pl nonzero differing from a real affine line by less than 1/(2K) at every selected time. Its residual spread would be below 1/K, contradicting ONE-77 after subtracting l₀. The projected volume is therefore at most one by cutting into unit cubes and translating the pieces into one.

That volume equals the sum of absolute d-column minors of P times (2K)^(-d). Indeed adding a generating segment to a sum of segments increases volume by its length times the orthogonal projected volume perpendicular to it, by integrating fiber lengths. Induction applied to the projection gives the determinant sum, with lower dimensional zero volumes allowed. For the minor omitting i,j, append its d chosen coordinate vectors to 1,t to form an r-square matrix. In the unimodular basis the determinant is the minor, and expansion in ordinary coordinates gives ±(t_j−t_i). This establishes the bound. In particular three samples cannot exceed h=K.

## ONE-81 · Four samples beyond square spacing

For K≡2 mod 3, use 0, a=2K−2, b=2K−1 and h=2K(2K−1)/3. In bin units the consecutive middle pair forces a signed slope x of magnitude below one after removing whole turns. By reflection assume x≥0 (reflect the finite set of phases within the bin with a small shift if necessary). With intercept in [0,1), both middle readings must be on the same turn, either zero or one.

On turn zero x<1/b, so the final phase is below 1+h/b=1+2K/3. More precisely it is below h/b since the phase at b is below one and the intercept is nonnegative. Thus it cannot wrap and the whole record matches. On turn one we have (K−1)/a<x<(K+1)/b. If the last reading is on turn l, its phase is at least K+(h−a)x and below K+1+(h−b)x by using the two middle readings. Inserting the strict bounds gives

h(K−1)/a < lK < h(K+1)/b.

The bounds are consecutive multiples of K, impossible. Thus the array works, approaching the upper bound 4K²/3. array_check.py independently checks the short-arc criterion for K=2,5,…,20.

## ONE-82 · Sharp asymptotic reach for every fixed sample count

For d≥1 fixed, as K grows the largest horizon a constant record can certify with d+2 samples is

**(1+o(1)) (2K)^d/(d+1).**

ONE-80 gives the upper bound and ONE-79 handles d=1. For d≥2 set s=floor((2K−3d−4)/(d+1)), assume s≥2 and write M=(d+1)s. Use zero and

t_i=s M^(i−2) for i=2,…,d+1, with h=t_{d+1}, and t₁=h/s−sum_{i=2}^d t_i+1.

The latter is between t_d and h by the geometric sum and M≥6. It is 1 modulo s, so the sites have gcd one.

Suppose every selected label is zero. In bin units remove the intercept and let e_i=x t_i−K l_i, where l_i counts turns. The errors have diameter below one including e₀=0. Set

K n_i=M e_i−e_{i+1} for i=2,…,d,

K n₁=(d+1)(s sum_{i=1}^d e_i−e₂−e_{d+1})−K sum_{i=2}^d n_i.

All n_i are integers by the site relations, including s sum_{i=1}^d t_i=t₂+h. Their sum is divisible by d+1. Each K n_i differs from M e_i by less than one for i≥2. For i=1 the difference is −(d+1)(e₂+e_{d+1})+sum_{i=2}^d e_{i+1}, of magnitude below 3d+1. Hence the K n_i together with zero have diameter below M+3d+2<2K. The integers are either all in {0,1} or all in {−1,0}. Divisibility forces them all zero. Consequently the turns obey the same linear relations as the sites, so l_i is proportional to t_i with a common integer coefficient by gcd one. Interpolation now forces every label. Finally h=M^d/(d+1) and M=2K−O(d), proving the asymptotic.

The same construction gives an explicit finite bound whenever s≥2. array_check.py records the sites in array_check.txt. It verifies the relations and packing inequality at (K,d)=(8,2),(11,3),(13,4),(100,10),(1000,20),(10000,100), with full short-arc checks on the first three. ONE-82a. The first draft included (10,3), which has s=1 and tripped the stated domain guard (array_failed.txt).

## ONE-83 · A centered schedule for three or more bins

Given h=N−1≥1, K≥3, let r=ceil(K/2), q the largest power of r at most h and u=floor((h−q)/2). Read u and u+1,u+r,…,u+q plus the up to four support times of ONE-72. This needs at most **floor(log_r h)+6** labels. Only the support times depend on the reference.

Normalize at u and u+1. Once the lifts at u,u+t are known, the lift at u+rt is r times the latter less r−1 times the former with error at most r−1 by taking fractional parts. Its label determines it uniquely since 2r−2<K. This fixes the anchors u,u+q. The underlying real bin coordinates of two matching clocks at these anchors differ strictly by less than one. Anywhere in the record the absolute interpolation weights sum to at most

1+2 ceil((h−q)/2)/q ≤ r ≤ K−1,

using h<rq. Thus real coordinates differ by less than K−1 and lifted floors by at most K−1. A matching support label gives a matching lift. The supports now force everything. The initial exchange considered a remainder query at odd K. Centering removes this issue.

A second general transfer works for K≥4. Any constant forcing array for floor(K/2) equal bins plus the four support ticks forces the new word. Indeed matching labels put the difference of the two actual clocks at the array sites strictly within 1/K of an integer turn. Shift by 1/K to place the differences in a single bin of width 1/floor(K/2). The constant forcing property then places the entire shifted difference trajectory in that bin. Remove its integer affine turn counts as in ONE-77. The resulting unshifted difference lies in [−1/K,1/floor(K/2)−1/K), which in bin units has magnitude ≤K−1. Matching support labels again give matching lifts. The direct centered schedule is simpler to generate.

## ONE-84 · The first change speeds up binary selection

Let p be the length of the initial run of equal one-step increments of the oriented lift. Through p the word is affine with integer slope, so subtract that slope and use the zero-word plan 0,1,2,4,… and the last desired tick up to p. Here a last tick between powers also works since the signed rate magnitude in turns is below 1/(2t) after constant agreement through t, and the next point at most twice as far cannot return to the bin after leaving it. If needed add p+1, determined by its adjacent parity.

For a longer target compute its last support s as in ONE-76. When s>p+1 use t=ceil((s+p+1)/2). Ambiguity at any j from t+1 through s would require all periods j−t through t of the prefix increments, forcing their first 2t−j≥p+1 positions equal by the same copy argument as ONE-75. This contradicts the first change. A smaller t=floor(s/2)+1 works whenever its last increment differs from its first, since period t−1 would equate them. Use the shortest of these valid options and ONE-75. At most two labels are added per stage. Recurse as before.

Run python3 -B centered.py. At K=2,3,4,7,61 the trillion-tick example now takes respectively **55,45,45,24,14** labels and 555,25,32,20,17 Euclidean support levels (centered.jsonl). python3 -B centered_check.py compares to all distinct records from moduli through 12 for lengths 3,8,19,35 and K=2,3,4,5,7,61 (centered_check.txt). The binary count improves the previous 73 without changing the clock.

## ONE-85 · Read an unknown clock in logarithmically many queries

The preceding plans assume a reference. Now hide **both** rate and initial phase. Given K≥2 and N≥2, allow random access to a label at a requested time. An exact adaptive reader recovers the complete word using O(log N) labels, uniformly in K. It returns a rational generator without storing the full word.

Read ticks zero and one, normalize as in ONE-73 and maintain a polygon P of feasible slopes and intercepts. Initially it is the parallelogram of those two lifted readings, intersected for binary with 0≤A≤1. Use its closure for areas and vertices. Any finite realizable word can be made strictly feasible by moving the intercept slightly upwards and then perturbing the slope slightly into the required interval. Thus boundary conventions never lose a possible word when decoding via the interior.

If the prefix through t is known, try to extend it to h=min(N−1,rt) with r=ceil(K/2) for K≥3, or through floor(3t/2) for binary, capped at N−1 and using 2 at t=1. Compute the exact centroid of P. Use ONE-74 to obtain the at most four supports of the longer word predicted by that centroid. Read any new support labels, intersecting P with their strips. The possible lifted values are consecutive integers from floor(min_P(jA+B)) through ceil(max_P(jA+B))−1. Their residues are distinct by ONE-75. If all agree with the prediction, they determine the whole prefix. Otherwise stop at the first mismatch and take a fresh centroid. The previously learned prefix persists.

Each success advances through a geometric sequence of lengths. Each mismatch keeps at most 5/9 of the previous area by ONE-86. Initial area is at most one. A complete lifted cell always remains feasible for the actual word, and its area is at least 1/(2(N−1)^3). Indeed three noncollinear vertices form a triangle. Vertex coordinates have a shared denominator at most N−1 per vertex by intersection of integer tick lines or binary slope boundaries. Twice the area is an absolute determinant with nonzero integer numerator over the product of the three denominators. Thus at most log base 9/5 of 2(N−1)^3 failures occur, with at most four probes per attempt. An interior point of the final polygon generates the record. This procedure uses rational polygon clipping and SAMcalc floor_sum label readouts. The role of the new Euclidean reduction is to select the long predicted prefix supports without expanding that prefix.

Run python3 -B blind.py. Its read function receives only K,N and an oracle returning one requested residue. The separate answer harness knows the input and checks the reconstructed lifted generator against the true reference support after learning. blind.jsonl gives every requested time and label, each attempted centroid in bin units, predicted supports, compared lifts, failure flag and retained area. For the same trillion ticks the observed counts are

| Bins | Queries | Mismatches | Attempts |
|---:|---:|---:|---:|
| 2 | 107 | 49 | 117 |
| 3 | 102 | 51 | 91 |
| 4 | 122 | 57 | 97 |
| 7 | 129 | 69 | 89 |
| 61 | 141 | 76 | 85 |

Attempts can succeed without a query if every support is already known. The worst-case bound concerns query count. Per attempt the polygon has at most the initial number of edges plus twice the query count. All vertices have the same denominator bound as above, so taking their rational centroid by triangle areas requires only polynomially many bits in log N and log K. The support routine acts on those rational inputs. Access at arbitrary times is essential to this protocol.

## ONE-86 · Area loss proof

A line excluding the centroid removes at least as much as the parallel cut through it on the removed side. For the latter take the centroid at x=0 and the removed side x≥0. The slice length f(x) of the convex polygon is concave on its support since interpolated vertical segments lie inside it. Put c=2∫₀^∞ f(x) dx / f(0). Compare with the straight profile g(x)=f(0)(1−x/c) on [−c/2,c], zero elsewhere.

Their positive-side areas agree. The support of f on the right ends no later than c, by comparison with the chord to its right endpoint. On the positive side f−g therefore has positive part before negative part by concavity, allowing equality. Hence its positive-side first moment is nonpositive. Both profiles have centroid zero, so the absolute first moment of f on the left is at most that of g there. On [−c/2,0], f≤g by extension of the secant from zero to a right point where f≥g, or by linearity in the equality case. Any excess left area beyond −c/2 would cost at least c/2 per unit in absolute moment, while missing area inside costs at most that much. Thus the total left mass of f is at most that of g. The right fraction for g is 4/9, proving the cut bound.

## ONE-87 · Why logarithmic reading is necessary

Even for arbitrarily many bins one can hide two independent jumps. For large N choose integer u in [N/5,N/4] and v in [3N/4,4N/5]. The bin line 1+(i−u)/(v−u) reads zero, then one starting at u, then two starting at v, with no further jump in the record. The transition windows are disjoint, so any single requested label distinguishes at most two groups, even after previous answers. There are Θ(N²) choices giving distinct residue words also at K=2. Hence at least 2 log₂ N−O(1) worst-case queries are needed.

Binary has an even stronger bound. For intercept in (0,1) and slope in (0,1), the number of distinct lifted words through tick h is

1 + sum_{q=1}^h (h+1−q) φ(q),

where φ counts coprime numerators from 1 through q. Each word is a convex cell. Adding tick t cuts the open unit square by t parallel segments B=k−tA. Each segment creates one new cell plus one per distinct interior intersection with earlier tick lines. These intersections have exactly the reduced slopes of denominators d≤t with d not dividing t. Indeed a tie requires an integer shift over d steps, and conversely tick t−d supplies the intersection with nonintegral tA. Thus the increase is t plus the sum of φ(d) over those d, equal to the sum through t because divisors of t account for t fractions by reduction. Binary labels recover these lifts by their increments. Both starting labels are possible and orientation covers every binary record, so doubling the displayed count gives the full binary word count. It is Θ(h³). For example more than a quarter of pairs up to floor(h/2) are coprime by excluding common divisors using sum_{j≥2} 1/j² < 1/4+∫₂^∞ x^(-2) dx. Symmetry then supplies quadratically many fractions in the first half of the sum. Binary worst-case depth is at least 3 log₂ N−O(1).

python3 -B blind_check.py sweeps all slope gaps between reduced fractions through denominator N−1 and all intercept gaps for each representative. The ordering of intercept breaks cannot change within such a gap. For N=2 through 17 it checks the count, binary injectivity and exact reconstruction at K=2,3,7,61 on this family (blind_check.txt). For N=17 the 498 normalized words took at most 14,15,12,10 requests respectively.

## ONE-88 · The shortest period is the unique bend of the feasible region

Take any realizable N≥2 consecutive lifted floor readings. The two envelopes in ONE-72 together have **just one interior bend location**. Its reduced slope p/q gives the shortest period q of the N−1 increments, allowing a final partial repeat. This is also the minimum common denominator in bin units.

Indeed U−L is positive inside its bounded rate interval and vanishes at the ends. It needs an interior bend. At any such bend p/q, tied extreme indices include i and i+q by the phase-cycle argument of ONE-72. Every q-step displacement is p. For any 0<k<q the k-step displacement starting at i and the one ending at i+q are different. At a lower tie these are floor(kp/q) and ceil(kp/q), since the common fractional part is below 1/q. At an upper tie the order reverses since that part is at least 1−1/q. A k-periodic increment sequence would have identical sums on all length-k blocks. Thus q is the shortest period. All bends must therefore use the same q, and p is the sum of the first q increments. Any representation with smaller denominator would have a smaller period. Taking B=L(p/q)=c/q realizes the required denominator.

## ONE-89 · Exact cell geometry and short replay

At that unique rate the width U−L is 1/q since all q equally spaced fractional parts occur. Let D be the last lower contact index minus the first upper contact, E the last upper minus the first lower. These are positive because they give the rising and falling slope magnitudes of the triangular width. The open rate endpoints and cell area are

(pD−1)/(qD), (pE+1)/(qE), and (1/D+1/E)/(2q²).

The numerators of the endpoint expressions are divisible by q by equating the corresponding tick lines, so the reduced endpoint denominators are exactly D and E. Thus a handful of indices give the entire uncertainty area.

For a K-bin clock this gives an integer replay (p,c,Kq) of modulus at most K(N−1), with numerators reduced modulo Kq as needed. The minimum physical modulus can differ from this bin-unit construction. Run python3 -B period.py after blind.py. period.txt compares to direct shortest-period and all-pairs endpoint checks on every word of ONE-87 through N=17. For the trillion binary readings recovered from 107 requests it gives

    p = 609345887281     c = 13     q = 689611610680
    D = 442553557281     E = 247058053399

Hence the clock with increment 609345887281, start 13 and modulus 1379223221360 replays all the labels. The routine uses the recovered parameters for compression, and the hidden input separately for comparison.

## ONE-90 · Minimize the actual integer clock, with no search over moduli

Suppose the desired clock has integer increment x, start y and positive modulus m, 0≤x,y<m. Its bin line has coordinates (Kx/m,Ky/m). The kink gives a replay, but can a smaller physical modulus work? The answer costs O(K) exact operations after finding the supports.

In homogeneous coordinates (slope numerator, intercept numerator, denominator), write V=(p,c,q), W=(p,c+1,q). For the left endpoint in ONE-89 write X=(a,b,D) where a=(pD−1)/q and b=max_i(D y_i−ia) for lifted readings y_i. For the right endpoint use E and the plus sign. On each side the feasible region is the triangle from V,W to X after normalizing the last coordinate. Include the lower edge and exclude the upper edge, including neither outer endpoint. Thus the homogeneous triples are

iV+jW+kX with i>0, j,k≥0.

These three columns have determinant ±1 since W−V=(0,1,0) and |pD−qa|=1 (likewise for E). The inverse matrix is integral. Therefore integer triples correspond exactly to integer coefficients. To realize a physical clock require the first two coordinates divisible by K. For each residue r=0,…,K−1 the coefficients then equal the inverse matrix times (0,0,r) modulo K. Choose their least representatives with i positive and j,k nonnegative. All alternatives add nonnegative multiples of K to each coefficient. Thus the least last coordinate among the 2K bases is the minimum, and division of the other two coordinates by K followed by reduction modulo that modulus returns normalized clock parameters.

The lift covers every physical solution for K≥3 by ONE-73, since changing lifts by whole affine turns preserves integer realizability. For binary, increments with a chosen first residue can be oriented either way. The two lifted words are y and −y up to whole affine turns. physical.py tries both using the rational negation trick of ONE-73. No integer grid perturbation is needed to produce a candidate since every physical solution is actually computed in its own branch.

## ONE-91 · Count every compatible clock below an arbitrary bound

To avoid duplicating the central line require k>0 on the second side, choosing the corresponding least positive residue. Within one lift each normalized clock occurs just once. Two representatives of the same clock would differ by integer multiples of K at ticks zero and one while occupying the same unit intervals. Thus they coincide. In binary the two orientations coincide as sets of physical solutions precisely for an affine lifted word (q=1), since y and −y differ by whole affine turns exactly then. Otherwise they are disjoint and have equal counts. For every m, reflection maps x to −x and y to floor((m−1)/2)−y modulo m. This negates every lifted floor up to whole turns since the largest attainable remainder of 2(xt+y) modulo m is m−gcd(2,m). Therefore multiply the one-branch count by two for K=2,q>1 only.

For each base modulus d, put Q=Kq and H=K times the appropriate outer denominator D or E. The contribution to the ordinary generating function before this binary multiplier is

z^d / ((1−z^Q)^2 (1−z^H)).

This is the entire count by exact modulus, including scaled copies as distinct clocks. Through a bound M≥d, sum (L_j+1)(L_j+2)/2 where L_j=floor((M−d−Hj)/Q) and 0≤j≤floor((M−d)/H). The two equal weights Q count nonnegative pairs with bounded sum. **One SAMcalc floor_moments call of degree two per active base** gives the sum, using negative slope −H and offset M−d. Thus a size-2K description answers arbitrarily large cumulative queries.

## ONE-92 · How much of the source survives observation?

Run python3 -B physical.py then python3 -B fibers.py after blind.py. physical.jsonl gives minimizing triples (modulus first), orientation and cone certificates. fibers.jsonl gives every base in the order d,Q,H,multiplier,increment,start and exact counts through five bounds including 10^24 and 10^100. For the trillion readings of the same reference the results are

| Bins | Minimum modulus | Clocks at that minimum | Clocks through 3201000000001 |
|---:|---:|---:|---:|
| 2 | 1379223221360 | 2 | 28 |
| 3 | 442553557281 | 1 | 71 |
| 4 | 1379223221360 | 1 | 7 |
| 7 | 3201000000001 | 1 | 1 |
| 61 | 3201000000001 | 1 | 1 |

So the binary replay of ONE-89 is physically minimal. At seven bins the 129 blind queries of ONE-85 actually determine the entire original integer clock under the indicated bound. Finer partitions need not refine the previous partition, explaining why a third bin can admit more clocks. For comparison, the exact binary count through 10^24 is 1105221533381317976493970817929826074.

Check with python3 -B physical_check.py and python3 -B fibers_check.py (physical_check.txt, fibers_check.txt). Both exhaust all normalized clocks of moduli through 21 at K=2,3,4,5,7,11 and lengths 2,4,7,12,22. The 26822 distinct records counted across these settings matched in minimum and total multiplicity. At K=2 and length 22, 168 of 888 words had a minimum strictly between q and 2q.

## ONE-93 · Exact first identification time

With a known bound M≥2 containing the true integer clock, count matching clocks at N=2M using ONE-91. This already counts those agreeing **forever**. Two records of periods u,v≤M agreeing through u+v readings agree indefinitely. Their common block shows that shifting the first by v preserves its first u symbols, hence every symbol by u-periodicity. Agreement for the first v then suffices. The count is nonincreasing, so binary search gives the first length achieving this final count. One reading alone cannot determine all future labels. For any attainable starting bin at some modulus ≥2, both constant and unit-step clocks with that start exist, and the latter leaves the bin. Bin zero also has such a start at modulus two.

Run python3 -B identify.py for 15 choices of K (identify.txt, columns K, first length, final count, immediately prior count). For M=3201000000001 and the same source, the following shows the effect of changing bin boundaries.

| K | First length forcing every future label | Final clocks | One tick earlier |
|---:|---:|---:|---:|
| 2 | 3654308251469 | 2 | 4 |
| 3 | 2817178788362 | 1 | 5 |
| 7 | 812078021371 | 1 | 4 |
| 8 | 3137099543459 | 1 | 2 |
| 9 | 732351405837 | 1 | 2 |

An eight-bin sensor in this example needs almost four times the duration of a seven-bin sensor for identification. The grids are not nested. By contrast a multiple of a bin count always refines it, so a unique clock identified under the coarser partition remains unique under the finer one.

## ONE-94 · A single final observation distinguishes four clocks

At seven bins the clocks below agree at all ticks 0 through 812078021369. Read the next label.

| Increment | Start | Modulus | Label at 812078021370 |
|---:|---:|---:|---:|
| 1195911250714 | 26 | 2706883893203 | 3 |
| 1391433038525 | 31 | 3149437450484 | 3 |
| 1000389462903 | 22 | 2264330335922 | 3 |
| 1414213562373 | 31 | 3201000000001 | 4 |

The list exhausts the alternatives through the largest displayed modulus. A reference-aware verifier needs only **24** labels to certify the last row, by ONE-83. Run python3 -B identify_check.py. The first five lines of identify_check.txt give the times and SAMcalc label replays, then the checks of first identification time against exhaustive prefixes for every normalized clock at bounds 2 through 8 with K=2,3,4,7. The first identification time concerns complete successive records. The 24 queries are a sufficient subset with the same final time.

## ONE-95 · Predict the first possible disagreement without stepping forward

Use the shortest increment-period continuation Y_t=floor((pt+c)/q) from ONE-88. Let i and j be the last lower and upper contacts at the bend through tick h=N−1. They correspond to remainders zero and q−1 of pt+c modulo q. The first possible departure from this prediction among all real clocks matching the prefix is exactly

**min(i+q,j+q)**.

More precisely take a point on the left in homogeneous coordinates αV+βW+γX of ONE-90, allowing real coefficients, with α>0, β≥0, γ>0. Its first departure is downward at i+q(1+floor(β/γ)). On the right it is upward at j+q ceil(α/γ). Central points γ=0 continue forever. Any first change is by one, so it is visible even with binary labels.

To prove the left formula put r=(pt+c) mod q. Applied to the homogeneous rays V,W,X, the linear form “slope numerator times t plus intercept numerator minus Y_t times denominator” takes values

r, r+1, and −(t−i−Dr)/q.

The third follows from the shared lower contact i and pD−qa=1. Its value is integral. Therefore at future t the test for going below Y_t is

γ (t−i−Dr)/q > (α+β)r+β.

The first possible integer on the left after removing γ is floor(β/γ)+1, attained earliest with r=0. An upward departure is impossible since the left endpoint phase is below the central lower phase for t>h. Its deficit at the first change is at most one since γD is at most the total denominator. On the right use distance to Y_t+1 with remainder q−1−r. The corresponding comparison is γ(t−j−E(q−1−r))/q ≥ (α+β)(q−1−r)+α. Equality now changes the floor. The same magnitude argument gives an upward step of one. Both sides allow arbitrary positive coefficients subject to α>0 and β≥0. This also covers the affine case q=1 when both potential departure times coincide.

## ONE-96 · Observation updates by adding rays

Suppose the continuation holds through H≥h. Write l=floor((H−i)/q), r=floor((H−j)/q). On the left the exact survival condition is β≥lγ, so replace X_left by X_left+lW. On the right α>rγ replaces X_right by X_right+rV. The new last contacts are i+lq and j+rq. This jumps directly over any number of forced or confirmed steps. The cumulative count through any bound uses exactly the same formula of ONE-91 with those changed rays.

For a single lower event, a changed label instead selects β<γ. The left triangle splits with the changed region spanned by X_left, V and W+X_left. In the new cell use V'=V+X_left, W'=W+X_left as central pair and X_left,V as outer rays. Indeed the positive coefficient of X_left after subtracting β copies of W+X_left and the positive coefficient of V allow splitting off their minimum as coefficient of V'. The remaining coefficient of either extreme is nonnegative. For an upper change α≤γ the changed region uses X_right, W and V+X_right. Here V'=V+X_right, W'=W+X_right with outer rays W,X_right. The coefficient of V' is positive and the residual W and X_right coefficients are nonnegative, again split by their minimum. These are lifted alternatives. At an affine binary split opposite changes give the same label.

## ONE-97 · Exact earliest and latest departures with a modulus bound

For each of the 2K bases of ONE-91 the coefficients α,β,γ advance independently in steps K. Central solutions γ=0 count by one triangular number per eligible base. Among departing clocks take the least positive allowable γ and the least α,β. Skip the class if its modulus already exceeds M. By ONE-95 the earliest departure is obtained by spending the remaining budget on γ alone and the latest by spending it on β on the left or α on the right, always in steps K. Taking extrema costs O(K) after support extraction, independent of forecast distance.

Run python3 -B forecast.py after blind.py. forecast.txt gives the rays, unrestricted first possible departure and triples of stable count, earliest and latest departing ticks for M=3201000000001, 10^24, 10^100. At the original bound these data for the trillion-reading example are

| Bins | Stable clocks | Earliest departure | Latest departure |
|---:|---:|---:|---:|
| 2 | 6 | 1142919862147 | 3211754694187 |
| 3 | 28 | 1091357312630 | 3009089394181 |
| 4 | 3 | 1487725667487 | 2866948888847 |
| 7 | 0 | 1142919862147 | 1142919862147 |
| 61 | 0 | 1142919862147 | 1142919862147 |

Stable means agreement with the shortest increment-period extension forever. With seven bins the unique physical source allowed by the bound must depart from the simple periodic prediction. At tick 1142919862147 it lands exactly at phase zero while the continuation gives label six. The same phase-zero crossing is the first departure for three and 61 bins. The binary source first departs at 1832531472827 and the four-bin source at 1487725667487.

python3 -B forecast_check.py verifies by exhausting clocks through modulus 12 for K=2,3,4,7 and N=2,4,7,12, grouping by record and comparing extrema and four survival counts. The direct comparison length 2M+N suffices since the increment-period continuation has affine lift slope p/q and q≤N−1. More explicitly, a competing normalized slope has bin denominator ≤M. The two increment words repeat with periods at most M and q. If labels agree, normalize using ONE-73 and their increments agree. Then the periodicity argument of ONE-93 applies. For the trillion case the script independently compares the actual lifted lines by SAMcalc floor_sum on either side of their crossing, avoiding cancellation, and locates each first difference by binary search (forecast_check.txt).

## ONE-98 · Almost sure disagreement with infinite mean waiting time

Choose a real clock uniformly by area in a fixed lifted cell. The probability of agreeing with the shortest-period continuation through H is the surviving area divided by the original area A. From ONE-89 and ONE-96 this is exactly

(1/(D+lq)+1/(E+rq))/(2q² A).

For a fixed prefix this is 1/(q² A H)+O(H^(−2)). Agreement forever has probability zero, yet the mean waiting time to the first departure is infinite by summing this harmonic tail. This distribution assumes uniform area on the full lifted cell, with no clipping by an extra prior.

For example floor((4t+1)/11) through tick four reads 0,0,0,1,1. Its selected continuation is floor(t/3). Here q=3,D=1,E=2,A=1/12. The survival fractions through ticks 5,6,7,8,9 are 4/5, 3/10, 3/10, 1/4, 5/28. The tail is asymptotic to 4/(3H). See the final block of forecast.txt for exact fractions through tick 10^12.

## ONE-99 · What the long tail becomes for finite instruments

Fix a lifted word and K. Choose uniformly among integer clock triples through modulus M represented on this lift, conditioning on eventual departure. The mean waiting time is

log(M)/(q² A) + O(1)

with natural logarithm as M grows. Indeed at modulus m the bin-unit mesh is K/m in both directions. For either the whole cell or a surviving cell of area A' the count is A' m²/K²+O(m+1) uniformly in H. Only grid squares meeting an edge can affect area counting, and the polygon has boundedly many edges of uniformly bounded lengths since it stays inside the original cell. Removing the central segment also costs O(m+1). Normalizing modulo whole turns creates no duplicates within a lift by ONE-91. Summing through M and dividing gives the real survival probability plus O(1/M) uniformly. For departures the integer ray coefficients in ONE-95 have γ≥1 and q(α+β)≤M, so all departures occur by h+M+q. Sum the uniform error up to this cutoff to get O(1), then apply ONE-98 to the main term. The conditioning is essential because any stable clock assigned positive mass makes the unconditional mean infinite.

## ONE-100 · List every question available in a time interval

Suppose a finite set of binary clocks is still compatible. Orient and lift their lines once. If their largest real phase minus their smallest stays below one bin unit at both ends of a finite time interval, it stays below one throughout by convexity. Thus every nonconstant observation partitions the clocks by a cut in sorted phase order. Sweep the pairwise real intersections, starting a new integer interval at floor(crossing)+1. At an initial tie sort by the final position in that interval. Within each interval and for each adjacent pair the floor difference is zero or one. Subtract two SAMcalc floor_sum values to count when that cut is visible, then binary search the first positive prefix. This lists every distinct observable cut and its earliest time without iterating across all ticks. Retain cuts modulo exchanging the two answers. Reflection partners in ONE-91 have the same output at every time.

Apply to the 28 physical binary clocks of ONE-92 after the first trillion readings, bounded by modulus 3201000000001. python3 -B probe.py enumerates the 14 oriented representatives and lists all ten nonconstant partitions from tick 10^12 through 10^15−1 (probe.txt). Only four order intervals are needed. The 14-bit rows are actual labels. Their distinct columns identify 11 future sequences with multiplicities 3,2 and nine ones before reflection. These represent all infinite futures since the horizon exceeds twice the modulus bound by ONE-93.

## ONE-101 · Four adaptive readings replace ten fixed readings

Every one of the ten cuts has a pair of representatives separated by that cut alone. Thus ten fixed readings are necessary through the stated horizon and their first occurrences suffice. In probe.txt row order the pairs of zero-based representative indices can be taken as (1,3), (2,4), (6,11), (2,5), (12,13), (5,10), (0,4), (3,6), (0,13), (1,12). The last such cut first occurs at tick 3654308251468, the earliest possible deadline even with complete access. Eleven futures need at least four binary queries in the worst case.

The following chronological rule attains both bounds. Take the next reading at the indicated tick given the bits already observed. Stop at any unlisted prefix.

| Bits so far | Next tick |
|---|---:|
| empty | 1142919862147 |
| 0 | 2079589526226 |
| 1 | 1585473419428 |
| 00 | 2573705633024 |
| 01 | 2522143083507 |
| 10 | 2717638587389 |
| 000 | 3067821739822 |
| 001 | 3016259190305 |
| 010 | 3211754694187 |
| 011 | 3654308251468 |

python3 -B probe_policy.py after probe.py and the native returns gives probe_policy.txt with the pairs and two preliminary trees. With random access four suffice. Using only **first** appearances in chronological order takes five by exhaustive recursion over feasible splits. This restriction discards later opportunities. python3 -B chronology.py instead recomputes the earliest available time of each split after the previous query and minimizes the worst finishing time for depth budgets four through six. An earlier occurrence of the same partition on the surviving subset can always substitute for a later one by waiting. chronology.txt records the trees. python3 -B timeline_check.py replays all 28 clocks with SAMcalc floor_sum (timeline_check.txt). Each terminal transcript lists every compatible physical triple. This identifies the entire future even where multiple triples remain.

## ONE-102 · Maximum immediate information loses the deadline

Give equal prior mass to the 28 physical clocks. The first possible split separates 3 from 11 oriented representatives. The most balanced available split separates 6 from 8 and first occurs at 3211754694187. Entropy of a binary observation increases with the smaller probability up to one half. This makes the latter optimal for a single query. But by then four pairs, including (6,11), cannot be separated by that observation and any remaining observations through the earliest deadline. The complete remaining cuts and lost pairs appear in timeline_check.txt. Waiting for the most informative single answer makes the optimal finishing time impossible.

The live SLC GEN5_ENTROPY operation at 192 bits returned the following enclosures rounded here to 12 decimals in nats. For each, the three peer-relative files are the payload request, actual submission and returned result.

| Key | Distribution | Entropy | Files |
|---|---|---:|---|
| ONE_EARLY | 3/14,11/14 | 0.519579839131 | EARLY.json, EARLY.submitted.json, EARLY.return.json |
| ONE_LATE | 6/14,8/14 | 0.682908104700 | LATE.json, LATE.submitted.json, LATE.return.json |
| ONE_FUTURE | 3/14,2/14 and nine 1/14 | 2.304619384821 | FUTURE.json, FUTURE.submitted.json, FUTURE.return.json |

All three completed with no declared control. The finite counts generating the probabilities come from probe.py. A live reproduction needs unused keys and the current run binding. The saved returns can be read offline.

## ONE-103 · A fixed schedule can catch up, at a far later tick

For the same binary population the earliest possible last tick for **four fixed readings** is 720096377071838102901398. That tick number is about 197 billion times the earliest adaptive finishing tick measured from zero. The four fixed times can be taken as

    260657229260614996682274
    524394651525915426139715
    622232853839862768468387
    720096377071838102901398

The full tradeoff for a fixed schedule is as follows. The starting tick is 10^12.

| Reading budget | Earliest possible final tick |
|---:|---:|
| 4 | 720096377071838102901398 |
| 5 | 542972158242188916254427 |
| 6 | 405208876929276623269458 |
| 7 | 294998251879282357646338 |
| 8 | 233004775288666356383636 |
| 9 | 204825922292801738921419 |
| 10 | 3654308251468 |

The calculation extends ONE-100 beyond the single-bin spread limit. The clocks have close rates. Even after 10^24 ticks their phase lines have spread only about 4.88 bin widths. Use the following construction for any finite population of affine bin lines and any finite integer interval. Its cost depends on the number of **relative** crossings.

## ONE-104 · Find observable questions by sweeping fractional order

Start a new integer interval at floor(t)+1 for each real t where a nonconstant difference of two lines is an integer. On a resulting interval subtract a constant integer g_i from each line so at the midpoint the adjusted lines lie in a common unit interval starting at the first line. Sort them there. They stay sorted and span at most one throughout the interval by continuity and the chosen cuts. Ties at an endpoint do not affect ordering in the interior. An exact midpoint tie between nonidentical adjusted lines can occur only for a singleton interval.

At any tick the adjusted floors are either all equal or split into a lower and upper group differing by one. Each split corresponds to a positive floor difference on a single adjacent gap. Include the cyclic gap from the last line to the first plus one, which detects the all-equal case. The gap counts sum to one by telescoping. For each gap use ONE-100 to locate its first occurrence. Add back the individual offsets g_i and discard the common label translation. The result determines all pair distinctions at that time. Earliest occurrences suffice for a fixed schedule since replacing a reading by an earlier equivalent one does not change any pair distinction.

Run python3 -B circular.py after probe.py. Through tick 10^24−1 it uses 109 intervals and finds 89 distinct nonconstant binary partitions. circular.txt lists the masks after making the first representative's bit zero, their first appearances and witness schedules. The search orders partitions by first time and tests subsets recursively. With b probes left, a still indistinguishable group larger than 2^b cannot be separated. Binary search finds the first feasible cutoff for each budget. Since a solution exists before the sweep ends, later times cannot improve these minima.

python3 -B circular_check.py tests 200 seeded small populations with K=2,3,4,7 against direct iteration and separately verifies each optimum in circular_check.txt. For the latter, take one representative per future class, make all 55 pairs obligations and branch on every available partition distinguishing a chosen remaining pair. Each reported cutoff succeeds, and the preceding set of available cuts fails. ONE-104a. The first signed-time check exposed an invalid negative prefix length passed to floor_sum (circular_failed.txt). The corrected first function in probe.py translates the starting tick into the intercept and uses nonnegative lengths. For the original positive-time tests this is the same sum by reindexing.

## ONE-105 · Four-site constant records, finite maxima

For the independent constant-word problem of ONE-77–82, four_ticks.py and four_ticks.txt give the exact maximum last tick h for four sites at every K=2 through 50. In each row the entries are K,h,4K²−3h, the number of maximizing arrays up to time reversal and the first eight or fewer middle-site pairs. At K=50 the maximum is 3300 with 18 representatives. At K=4 it is 19 with pairs (7,8) and (3,5).

For sites 0,a,a+c,h the bound ONE-80 is 3h+c≤4K². Search downward from this bound, stopping at the first success. The search always has a solution by h=K² from ONE-79. Keep a≤(h−c)/2 by reflection. For each possible tied pair at distance d, center the pair at residue zero and test each nonzero numerator through d/2 by sign symmetry. An arc of span L=floor((d−1)/K) exists exactly when both remaining residues have representatives in [−L,L] differing by at most L. This is ONE-77 with the tie anchor. This exhaustive finite computation is optional for reproducing the analytic asymptotic.

## ONE-106 · A four-clock experiment with an unbounded waiting-time advantage

Take h≥33 divisible by three. The unknown clock is one of four, with modulus 2h², start zero and increment h+k for k=0,1,2,3. It reports the half-turn bit floor((h+k)t/h²) mod 2. Two adaptive measurements identify k by tick **2h−1**. Two fixed measurements first suffice at **h²/3+h−2**.

For h=60 the first reading at tick 59 identifies the lower or upper pair. For the lower pair read tick 119, for the upper pair tick 115. Their respective bit transcripts in order of k are 01,00,11,10. The best fixed pair can use 59 and 1258. Thus the effect of ONE-103 already occurs with four simple counters.

Indeed tick h−1 separates the two pairs. Tick 2h−1 is the first distinguishing 0 from 1, as the faster clock reaches the first boundary together with the slower at h and the second one tick earlier. To separate 2 from 3 use the first time the fastest reaches the second boundary, ceil(2h²/(h+3)). This establishes adaptive optimality. A fixed two-bit code on four alternatives requires two distinct balanced partitions. Through h²/3 each observation is an ordered threshold since the spread is at most one. The only balanced one separates the pairs. After h²/3, write t=h²/3+s for 1≤s<h. The next new partition needs at least two boundaries across the four values. Since h/3 is integral, this requires s/h+3s/h²≥1, first at s=ceil(h²/(h+3))=h−2. There the four labels up to complementation are 0110, distinguishing both pairs. The ratio of deadlines grows like h/6. python3 -B family.py checks the fixed endpoint at h=33,36,…,300 and the h=60 transcripts (family.txt).

## ONE-107 · Arbitrarily many alternatives

Use the same clocks with m=2^b alternatives indexed 0≤k<m, b≥2, integer h≥2m². Through bh all nonconstant readings are thresholds, since the spread is below one. In the jth block of length h the crossing time of cut r (separating k<r from k≥r) is

T(j,r)=ceil(jh²/(h+r)).

For 1≤j≤b these times increase strictly as r decreases, except that T(1,1)=h coincides with the slowest clock, so cut 1 is absent in block one. To verify the ordering, for j≥2 successive unrounded crossings differ by at least 2h²/(h+m)²>1. For j=1 and r≥1 the expression is h−r+r²/(h+r), with last term strictly between zero and one. Every block starts after the preceding one since j(m−1)<h. All m−1 cuts are available by 2h−1.

Balanced bisection takes exactly b readings and for b≥3 has earliest finishing tick T(b,m−1). A full b-bit tree must bisect at every node. Along the all-higher path the thresholds strictly increase, requiring b blocks. Conversely make each query in block one plus the number of higher answers so far. Along a lower branch the cuts decrease and can use the same block. Move the final cut 1 to block two. Only the all-higher path uses block b for b≥3. For b=2 the later cut 1 gives ONE-106's adaptive time without needing divisibility by three.

A fixed b-query plan cannot finish before the spread exceeds one, since b thresholds have at most b+1<m transcripts. More generally one reading through time T can separate at most ceil((m−1)T/h²) adjacent pairs, by the total floor displacement. Thus b times this quantity must reach m−1. If h is divisible by m, querying t=h²/2^j for 0≤j<b recovers the individual bits of k, since h/2^j is even. Hence for fixed b the adaptive deadline is linear and the fixed deadline quadratic in h. family.txt contains explicit SAMcalc floor_sum checks for b=2 through 11 at h=3m² and small direct deadline checks through b=5.

## ONE-108 · Exact chronological capacity with a partial last block

A half-step offset makes the full budget law particularly simple. Take any m≥2 and integer h≥2m². Use the bin line (h+k)t/h²+1/(2h), 0≤k<m. This is physical modulus 4h², increment 2(h+k), start h. Let ceil(log₂ m)≤d≤m−1 be the query budget. Every block j through d now has all cuts in decreasing order, each at

T(j,r)=ceil((2jh²−h)/(2(h+r))).

For j=1 the unrounded time is h−r−1/2+(r²+r/2)/(h+r), whose correction is below 1/2 for r≤m−1. Hence cut 1 occurs at h−1. For j≥2 the previous ordering argument applies with numerator reduced by h/2.

With d questions and B complete blocks, at most C(d,B)=sum_{i=0}^B binom(d,i) alternatives can be separated in this regime. Take higher answers as ones. Every higher answer forces the next useful query into a later block, because all later cuts in that block lie below the surviving interval. Pad shorter leaves with zeros. This gives distinct lexicographically ordered d-bit strings with at most B ones. Conversely take any m such strings, assign them to alternatives in lexicographic order and split at successive branching positions of their prefix tree. Schedule a cut in block one plus the number of actual higher answers so far. Skipping common digits can only reduce that number. The decreasing order within a lower branch gives chronological feasibility.

Choose B minimal with C(d,B)≥m. If the last block has arrived through cut r, the first r alternatives must use fewer than B ones. Conversely this condition suffices: a cut in block B has on its higher side at least one leaf using B ones, and indeed all those higher leaves use B ones, so its threshold is at least r. The largest achievable r gives the earliest deadline. In the full sorted list of d-bit strings of weight at most B, discard the first C(d,B)−m strings of weight exactly B. Count the lighter strings preceding the first remaining weight-B string. This is the largest r because moving that first heavy string any further requires more deletions, and deleting lighter strings cannot increase the count. Compute its rank by ordinary binomial prefix counts without building the list.

python3 -B blocks.py compares the formula to an independent recursion over chronological splits for every m=2 through 16 and every budget in range, using SAMcalc floor_sum for crossing labels. blocks.txt includes m=1024 at h=2097152. The minimum deadline falls from 20961295 with ten queries to 10485605 with eleven. The final row computes the deadline for 10^100 candidates and 400 queries using 108 blocks. These are known candidate families. They give no prior restriction on the general blind reader of ONE-85.

## ONE-109 · The exact leading cost of fixing the times in advance

Return to the zero-start family ONE-107. For fixed m=2^b, let the optimal last tick of b fixed probes be T_b(h). The following are exact limits from finite enumeration.

| b | m | limit of T_b(h)/h² as h grows | balanced patterns screened |
|---:|---:|---:|---:|
| 2 | 4 | 1/3 | 2 |
| 3 | 8 | 1/3 | 9 |
| 4 | 16 | 1/3 | 63 |
| 5 | 32 | 5/18 | 471 |
| 6 | 64 | 5/19 | 3487 |

A tick t reads floor(Ak+B) mod 2 with A=t/h² and B=t/h. With exactly b queries every b-bit string must occur, so each pattern is balanced and each subsequent query must bisect every current group. Consider all binary floor patterns up to complementation with a possible slope strictly below 1/2. These already give solutions below 1/2, as witnessed by the table. In this range increments are zero or one, so the bits determine the lifts up to additive constant. Assign each pattern its open lower slope endpoint L. The optimal maximum L over all feasible bisections gives the limit.

For the lower bound, any earlier solution has slopes below 1/2 and supplies such a bisection. For the upper bound, take a selected pattern with support cell from ONE-89. At slope L the intercept width vanishes, then grows at rate D until slope p/q, a distance 1/(qD) away. Take h>4m² and u=ceil(hL)+2. For t between uh and (u+1)h the trial intercept t/h−u moves from 0 to 1 as the slope remains between L+2/h and L+4/h, inside this left triangle. The lower intercept bound decreases or stays constant, so there is a first real crossing. Round its time up to an integer. The trial moves relative to the lower bound by at most 1/h+(m−1)/h², below the available width of at least 2D/h. The resulting time realizes the pattern up to complementation and is at most h²L+4h. Thus the error in the finishing time is O(h).

Enumerate each pattern at its unique bend p/q with q<m, 1≤p≤q and phase c/q for 0≤c<q. Require that one of the extreme remainders 0 and q−1 repeats, guaranteeing an actual bend. The zero slope case is constant and unbalanced. The pruning in alphabet.py uses p/q−L=1/(qD)≤3/m since D≥m−2q+1 and D≥1. Sort by L, binary search the shortest sufficient initial segment and recursively try all simultaneous bisections.

Run python3 -B alphabet.py for b=2..5. alphabet.txt retains the initial run, including the b=6 pattern count where the Python search was stopped for cost (ONE-109a). For b=6 use the same list in balanced64.txt. Generate it with

    python3 -B -c 'from alphabet import patterns
    for l,w,v in sorted(patterns(64)): print(w,l,*v)' > balanced64.txt
    g++ -O3 -mpopcnt balanced.cpp -o balanced
    ./balanced

The C++ search uses 64-bit population counts and needs a CPU supporting this build flag or compilation without it. balanced.txt records failure through the first 1350 candidates and success through 1351. Each step requires the next mask to halve each existing block. After splitting it suffices to test one half of each old block because its total was already balanced. python3 -B alphabet_check.py checks list identity and realizes the selected patterns at h=5m² and h=10^10. All transcripts are distinct using SAMcalc floor_sum (alphabet_check.txt). The times given by this check are constructive upper bounds for finite h.

## ONE-110 · A dyadic search reveals a pair of offsets

Restrict slopes and intercepts to multiples of 1/m with slope in (0,1/2]. Exhaustive simultaneous bisection gives minimum maximum numerators 2,3,6,9,17 at b=2 through 6 (dyadic.py, dyadic.txt). In the last case two pairs of slopes 15/64 and 17/64 each occur with offsets differing by half a bin. This suggests a general construction.

## ONE-111 · Four slow readings recover four separated bits

Let m=2^b, b≥5, 0≤k<m. Read the following integers modulo four using two binary probes each:

U=floor(k/2+2k/m), V=floor(k/2−2k/m−2/m).

Indeed the parities of floor(x) and floor(x+1/2) give floor(2x) mod 4 as twice the first parity plus their exclusive-or. Apply this with x half the expression inside each floor. The largest slope used is 1/4+1/m. With the remaining b−4 probes read bits 3 through b−2 of k directly by floor(k/2^j) mod 2, numbering the low bit zero.

The arguments of U and V lie on a 2/m grid and add to k−2/m. Thus U+V=k−1 before reduction. Write r=k mod 4, obtained by adding one back. Let e be bit b−2. In U, the integer part of k/2 modulo four is floor(r/2)+2 bit₂(k). The term 2k/m supplies the top bit and contributes one carry precisely if r is odd and e=1. Hence

(U−floor(r/2)−(r mod 2)e) mod 4 = 2 bit₂(k) + bit_{b−1}(k).

This inverts the entire word. Consequently every b≥5 admits a fixed schedule with leading deadline fraction at most 1/4+2^(−b) by ONE-109's realization argument. python3 -B quarters.py tests every k for b=5 through 16, using SAMcalc floor_sum through b=8 and independent integer checks above that, plus 12 seeded SAMcalc cases each at 32,128,512 bits (quarters.txt). The optimum for larger b remains open.

## ONE-112 · The seventh dyadic width

At b=7 the exact minimum maximum slope on the 1/128 grid is 33/128. The upper bound is ONE-111. dyadic7.cpp generates every balanced, distinct 128-bit pattern from numerators 1 through 32 and every offset numerator 0 through 127. Intercepts can be restricted to that range by complementation. Zero slope is constant. It finds 924 patterns. The same simultaneous bisection recursion as ONE-109 finds no seven admitting every transcript. Reproduce on a compiler supporting unsigned 128-bit integers with g++ -O3 -mpopcnt dyadic7.cpp -o dyadic7 and ./dyadic7 32 (dyadic7.txt). This restriction covers those slopes even with arbitrary real intercepts, since the fractional part of the scaled intercept cannot change an integer comparison.

## ONE-113 · Seventh-width lower bound

The unrestricted version below slope 1/4 has 9701 balanced patterns at b=7 (python3 -B limit7.py > limit7.txt). This is a different search from the grid result ONE-112. limit7.cpp tries simultaneous bisections, identifying input reversal up to complementation. If a solution with smallest index i is dropped because some member reverses to an earlier index, reversing all seven gives another solution with strictly smaller minimum index. A solution minimizing that index is therefore retained. Build with g++ -O3 -mpopcnt limit7.cpp -o limit7. The three disjoint root ranges are ./limit7 0 16 1, ./limit7 16 9701 2 and ./limit7 17 9701 2 (limit7pilot.txt, limit7even.txt, limit7odd.txt). Each completed root lists candidate count, cumulative CPU seconds and node counts. All three ranges completed without a solution. Thus every seven-probe code on these 128 ordered inputs has maximum nonnegative slope strictly above 1/4, with infimum at least 1/4.

## ONE-114 · A random clock remembers exactly half the record on average

Let the rate and initial phase be independent uniform points of a full turn. Write Q_N for the shortest period of the N−1 consecutive lifted increments from N≥2 uniform-bin readings. The normalized fractional parts A,B of rate and initial phase in bin units are independent uniform on [0,1). Removing the integer slope and intercept preserves Q_N. So does the binary reflection. Thus this period law also applies when only residue labels are available, by ONE-73.

**E Q_N = N/2 exactly.** This is a statement about the minimum bin-unit denominator, independent of the number of bins. It follows from a sharper transition law. For 1≤q<s, the probability of Q_N=q and Q_{N+1}=s is

1/[qs(s−q)] if s≤N, q+s>N and gcd(q,s)=1, and zero otherwise.

Proof. Consider a downward departure at tick N from a cell of period q. In ONE-95 write i=N−q, the last lower contact. The first upper contact is j=i−D=N−s where s=q+D. Since j is in [0,q−1], s≤N<q+s. Also pD≡1 mod q by ONE-89. For q>1 each admissible pair gives exactly one such normalized cell. Choose the unique 0<p<q with that congruence and c=−pi mod q in [0,q−1]. Reading the line (pt+c)/q gives last lower contact i and first upper j, by the congruence. Its upper contact repeats at j+q=N−D within the prefix, so it has the required bend. When q=1 use the affine word of slope one for this decreasing-rate side, and slope zero for the other. These two halves occupy the two corners of the unit square.

The new period on departure is s by the changed rays in ONE-96. The lost area from the left is

1/(2q²D)−1/(2q²(D+q))=1/(2qDs).

The upper event has equal area by reflection. Both cannot occur on the same line. The full area is therefore the stated probability. A continuing word keeps its period since the old increment prefix already forces that period as a lower bound.

The expected increase is the sum of 1/(qs) over the stated pairs. It is 1/2 for N=2. Raising N by one removes each pair q+s=N+1, replacing it by (q,N+1) and (s,N+1). Every new pair arises this way by coprimality, and the weights add to the previous weight. Thus the increase is always 1/2. Start with Q₂=1.

## ONE-115 · Second moment and number of period changes

The second moment increment from N to N+1 sums 1/q+1/s over the same pairs. At a fixed endpoint k≤N the other endpoint ranges from N−k+1 through N, giving exactly φ(k) coprime choices. Thus

E Q_N² = sum_{k=1}^{N−1} (N−k)φ(k)/k.

The k=1 contribution already includes the initial value at N=2. ONE-115a. An extra initial 1 in the first local test double counted that value (periodlaw_failed.txt). The corrected formula matched.

There are comparatively few changes. Through length X the expected number of strict increases is asymptotic to (log X)²/(2ζ(2)). Indeed each pair q<s can contribute for exactly q successive transition indices s≤N<q+s. Sum its full lifetime probability 1/(s(s−q)) over s≤X/2 for a lower bound and s≤X for an upper bound. With d=s−q these are sums of 1/(sd) over coprime d<s. Each sum through Y is

(1/2) sum_{a≤Y} μ(a)/a² [H_floor(Y/a)² − sum_{k≤Y/a} 1/k²],

by inclusion-exclusion, with H_j the harmonic sum and μ the Möbius function. Since H_j=log j+O(1), absolute convergence of the log-weighted inverse squares gives (log Y)²/(2ζ(2))+O(log Y), using the absolutely convergent reciprocal series for ζ(2). The bounds have the same leading term.

## ONE-116 · Finite distribution of the shortest period

For 1≤q,D<N write

f_N(q,D) = max(0,q−|N−D−q|) − max(0,2q−N−D).

Then P(Q_N=q) is the sum over 1≤D<N coprime to q of f_N(q,D)/(q²D). To see this, assign each cell its left triangle area twice, using reflection to account for the equal total from right triangles. For q>1 and D fixed, p is uniquely determined by pD≡1 mod q. The first upper contact j lies in [0,q), and the last lower contact j+D lies in [N−q,N). Their overlap gives the first term of f. Exclude the case j+D<q and j+q≥N since then neither contact repeats, giving the subtracted term. Each remaining j gives the required bend with c chosen by its lower contact. At q=1 the only term D=N−1 gives the combined affine probability 1/(N−1).

python3 -B periodlaw.py checks ONE-114–116 independently. It divides the unit square at all slope crossings. Within each resulting interval the ordered intercept gaps vary linearly, so their midpoint lengths integrate exactly. It groups all cells by direct increment periodicity and compares transition masses and both moments for N=2 through 21. SAMcalc floor_sum checks the lifted totals and the support-based period routine checks each cell. periodlaw.txt also gives the normalized second moment at powers of two through 512, reaching 0.30396479617476757.

## ONE-117 · A limiting law for memory length

For N growing the fraction Q_N/N converges in distribution to the density on 0<x<1

[(1−2x) log|1−2x| − 2(1−x) log(1−x)] / [ζ(2)x²],

interpreting 0 log 0 as zero. In particular its mean is 1/2 and its second moment is 1/(2ζ(2)), giving a strictly positive limiting variance. To obtain the density scale q,D by N, giving x,y. The weighted pairs in ONE-116 have limiting joint density

g(x,y)/(ζ(2)x² y), where g=max(0,x−|1−y−x|)−max(0,2x−1−y).

Away from axes these are ordinary Riemann sums restricted to coprime pairs. Inclusion-exclusion over common divisors a gives factor sum μ(a)/a²=1/ζ(2), with tail bounded by a constant times the tail of sum 1/a². Axis contributions vanish uniformly. For q≤N/4 fewer than 2q choices of D>N/2 contribute, each with f≤q, giving mass ≤4/N per q. For D≤N/4, q>3N/8 is required and f≤2D by the formula, giving mass ≤16/N per D. Integrating g/y over y now gives the displayed numerator: expand g as (y−1+2x)_+−2(y−1+x)_+−(2x−1−y)_+ and integrate the linear pieces, combining terms at zero. The second moment follows by integrating that numerator alone. Its first term is antisymmetric about 1/2 and the other integrates to 1/2.

## ONE-118 · Information in a word without generating the words

Let H_N be the entropy in nats of the normalized increment word at independent uniform fractional slope and phase. Each nonaffine cell contributes its area times log of reciprocal area. As in ONE-116 use doubled left-area weights because reflection preserves the full area. For fixed q,D and first upper j, the opposite denominator is

E = q(floor((N−1−j)/q)+floor((j+D)/q))−D.

Indeed the last upper is j plus as many q-steps as fit, and the first lower is j+D reduced modulo q. The contribution for that j is

[log 2 + 2 log q + log D + log E − log(D+E)]/(q² D).

Only constantly many runs of j have distinct floor values for each q,D. The two affine cells jointly contribute log(2(N−1))/(N−1). Consequently O(N²) exact rational operations up to gcd and coefficient costs produce at most 2N distinct log arguments. ONE-87's direct word count is cubic. The alphabet dependence has a simple closed form. For K=2 the entropy of the observed labels is H_N+log 2. For K≥3 it is

H_N+2 log K−log(2)/(N−1).

Indeed integer parts of the initial bin and slope are independent uniform K-symbols. Binary increments are preserved or complemented with the same law. For K≥3 any nonconstant increment word determines its integer slope part from the two adjacent residues. A constant increment has two equi-probable lifts and the total mass of such words is 1/(N−1).

Finally H_N=3 log N+O(1). For a nonaffine cell, reciprocal area is between q² min(D,E) and twice that value. In the actual area measure both D and E have bounded expected log(N/D) and log(N/E): for D≤N/4 use the two triangle weights separately. The left contribution is bounded as in ONE-117. On the right, if E≥D the same bound works. If E<D then q≤D+E<2D while q>(N−D)/2. This forces D>N/5, away from zero. The q bound follows directly from ONE-117. The affine contribution to the discrepancy is O(log(N)/N).

Run python3 -B wordinfo.py and compare wordinfo.txt for N=8,16,32,64,128,256. The final H_N−3 log N is about −2.77877. These displayed decimals are local checks. For N=8 the live SLC compared 54 directly integrated probabilities to just 11 collected logarithms. The certified enclosures overlap at 3.775315103019768 nats to the displayed precision. For N=64, 108 collected log arguments gave 9.728991315251893 nats.

All native tasks below completed at precision 192 bits, without declared controls. The key is the basename of each request, populated submission and full return in this group. See ONE-356 for exact names. ONE_INFO8 and ONE_INFO64 use GEN5_LOG_EXPRESSION. infoeval.py binds their returned result references in ONE_EVAL8 and ONE_EVAL64 for GEN5_LOG_EVALUATE. ONE_DIRECT8 uses GEN5_ENTROPY. Run python3 -B compare_info.py for the rational overlap check and enclosure widths (compare_info.txt). Live retries need unique keys and newly bound references.

## ONE-119 · Seven-probe leading constant

The next range after ONE-113 resolves the continuous seventh width. At b=7 the limit in ONE-109 is **9/35**. python3 -B next7.py > next7.txt orders the 10170 balanced patterns below slope 33/128 in decreasing lower-endpoint order. The last 9701 are precisely the earlier search below 1/4. Compile g++ -O3 -mpopcnt next7.cpp -o next7 and run ./next7 468 0 1. Roots are tried in decreasing index order. Each root can use only larger indices as partners, so this starts with the lowest remaining maximum slope threshold. Reversal preserves each lower endpoint. The pruning argument of ONE-113 therefore applies separately at each threshold.

The first solution has indices 37,888,895,3712,7033,7037,9919, zero based (next7run.txt). python3 -B seven_check.py checks both sorted lists, all 5098 and 220 retained root indices respectively, and all 128 codewords at scales 81920 and 10^10 by SAMcalc floor_sum (seven_check.txt). The 9/35 is an infimum since the left endpoint itself is excluded.

## ONE-120 · The times of period changes encode the readings

For a normalized increment word (slope in [0,1], initial floor zero), keep the first increment and only the ticks when the shortest increment period increases. This losslessly specifies every reading through a known length N. The sizes of the jumps need never be transmitted.

Start with the affine prediction from the first increment. At the first change the direction is determined: zero increments can only change to one, and conversely. Subsequently at period q>1 the lower and upper contacts i and j represent distinct residue classes modulo q. By ONE-95 the next event time t is congruent to just one of them, determining the direction. Advance the old prediction through t−1 and take the changed branch of ONE-96. At a lower change the old last lower contact remains lower and the new tick is the last upper contact. This follows by evaluating V+X_left at those two ticks: at i the lower equality remains, and at t its numerator falls one short of the previous reading times the new denominator. At an upper change the old last upper contact remains and t becomes the last lower. Repeat. Reflection preserves every period and complements all increments. Thus without the first increment each attainable list of event times represents exactly a complementary pair. Under ONE-114 it has entropy H_N−log 2 by symmetry.

## ONE-121 · Compress arbitrarily long strings of events in logarithmic space

A record can change period at almost every tick. For example with N=10^100 the line (t+N−3)/(N−1) gives N−3 changes. Two runs encode them.

Encode a run by its side, k skipped same-side returns, then r≥1 consecutive same-side changes with no skipped returns between them. First apply the no-change ray updates through the tick before the first event as in ONE-96. If the active outer ray is X with denominator D after those skips, the first event is at t, subsequent events are spaced by D, and the final central rays are V+rX and W+rX. The active outer ray stays fixed and the other becomes V+(r−1)X on a lower run or W+(r−1)X on an upper run. This follows by repeating the single-event update. No opposite return intervenes within the run because after each event the opposite last contact is at that tick with new period strictly greater than D.

For a rational source in homogeneous integer coordinates, obtain coefficient triple α,β,γ in the appropriate half by determinant arithmetic. Central means stop. On the left k=floor(β/γ), on the right k=floor((α−1)/γ). After replacing the outer ray by its skipped-return update, subtract kγ from β or α respectively. With these adjusted coefficients the maximal run length before truncation at the record end is

- left: 1+floor((γ−β−1)/(α+β)),
- right: 1+floor((γ−α)/(α+β)).

Indeed after each immediate change that leaves the point on the same side the residual outer coefficient decreases by α+β. A further immediate change requires residual greater than β on the left or at least α on the right. Recompute the side at the next run. Thus the algorithm can jump over both quiet and active stretches.

Write q_j for the period after run j, q₀=1. Always q_j≥(1+k_j)q_{j−1}. For j≥2 the new active denominator after skips is at least q_{j−2}: a side switch inherits at least the pre-run period, and a repeated side outside the previous maximal run has skipped at least one return. Therefore q_j≥(1+r_j)q_{j−2}, also true at j=1 with q_{−1}=1. Multiplying along even and odd subsequences gives sum log₂(1+r_j)≤2 log₂(N−1). The k terms cost at most log₂(N−1) by the first inequality. Since every r is positive, self-delimiting binary integers and a side bit per run give O(log N) total bits and O(log N) exact arithmetic steps. The input triple may have more bits than this description.

Run python3 -B events.py. events.txt compares event times to all direct prefix periods for the entire normalized family through N=18 (594 words at 18, exactly 297 lists). It compares the compressed reconstruction on 500 seeded rational inputs to the separate crossing-support algorithm and SAMcalc floor_sum. The trillion binary example uses 17 runs for 46 events, giving the same (609345887281,13,689611610680) in bin units. The last two examples cover 10^100 readings. ONE-121a. The first input guard excluded slope one, rejecting the canonical all-one increment record. events_failed.txt preserves that failure. The inclusive [0,1] guard fixes it.

## ONE-122 · A geometric address for every normalized increment word

With N≥2 fixed, assign address zero to the all-one increment word. For every other normalized word store (q,j,i), with q the bend denominator, j the first upper contact and i the last lower contact. The exact address domain is

1≤q<N, 0≤j<q, N−q≤i<N, excluding j≥N−q and i<q together, and requiring gcd(q,i−j)=1.

Indeed the exclusion is precisely the absence of a repeated extreme in ONE-116. The remaining pairs have i>j. For q>1 solve p(i−j)≡1 modulo q with 0<p<q and set c=−ip mod q. The line (tp+c)/q gives the prescribed contacts and a repeated extreme, hence the given kink. For q=1 the triple represents all-zero increments. This bijection gives another proof of the finite word count of ONE-87.

Dropping the gcd requirement leaves q²−max(2q−N,0)² pairs per q, a square with a corner removed. Summing gives F(N)=(N³−N)/6 triples by the ordinary sum of squares. The extra address zero is separate.

## ONE-123 · Numbering almost without gaps

To discard triples where d divides both q and i−j, we need their exact count in initial portions of that ordered list. For a fixed q divisible by d this count is

[q²−r²−u(d−u)]/d, where r=max(0,2q−N), u=r mod d.

The full square has q²/d matching pairs. In the excluded corner each residue occurs floor(r/d) or ceil(r/d) times on both axes, so the excluded count is the sum of those squared frequencies. For q>N/2, u is simply −N mod d. This makes the total through any q cutoff a sum of quadratic polynomials over multiples of d. Within a given q, for j<N−q there are q/d choices per row. Later rows use i in [q,N), giving floor((N−q)/d) plus one when j mod d < (N−q) mod d. A difference of two SAMcalc floor_sum calls counts these bonuses over any row interval. Within a row count the congruent i directly.

An independent total follows by splitting the ticks into d residue classes. Both contacts are in a single subrecord and q scales to q/d. The first and last contact inequalities and repetition conditions are preserved. For N=dt+r the unsieved count with this common divisor is therefore

W_d=(d−r)F(t)+rF(t+1) ≤ N³/(6d²).

For the inequality subtract six times this expression from N³/d². The remainder is d times [t(1−3z+3z²)+z³] with z=r/d.

Apply inclusion-exclusion over primes through L. Count prefixes in order q,j,i by those weighted sums. Rank a valid triple by counting all earlier slots and invert by three binary searches for the containing block, row and column. If a decoded triple fails the gcd test reject the unused slot. The exact unsieved-prime error is bounded by the union sum over d>L of W_d, at most N³/(6L). The true word count grows cubically by ONE-87. Thus even L growing as slowly as log log N gives a relative address excess tending to zero, with polylogarithmically many arithmetic operations since there are at most 2^L products and O(log N) prefix searches. The log of the address range differs from the optimal log by o(1) bits. This statement precedes integer rounding of bit widths.

Run python3 -B addresses.py and python3 -B scalecheck.py. addresses.txt checks every address including holes through N=20 with prime cutoffs 1,2,5,N, then two large sources through length 10^100. scalecheck.txt compares the two count formulas and ONE-87 through N=300. At a trillion readings, L=37 uses 4090 nonzero terms below N and 101876569627334767834102898001284753 normalized slots including the extra affine word.

## ONE-124 · Why one trit was lost

For binary observations the first bit is independent of the normalized increments, so double the address count. At N=10^12 the L=37 scheme needs 75 trits. The initial lower-bound assertion in tritclock_failed.txt failed because the count after subtracting the possible empty slots did not rule out 74 trits. The upper count was too loose for the very close rounding boundary. The next construction resolves it.

## ONE-125 · Exactly 74 balanced trits for any trillion binary readings

In a first attempt at tighter numbering, including every product of primes through 300 would generate an unwieldy inclusion-exclusion list. Instead assign each triple a **nonnegative integer multiplicity**. Give multiplicity zero if its common divisor is even or divisible by three. Otherwise let s be the number of distinct primes from 5 through 300 dividing both q and i−j. Assign

1−s+binom(s,2) = (s−1)(s−2)/2.

This is one for every valid triple. It is zero at s=1,2, and may create extra empty slots only at invalid triples. Nonnegativity ensures prefix counts are monotone and binary search still works. Expanding the weight requires just 4(1+60+1770)=7324 terms including the sieve at two and three. Each uses ONE-123. Invalid triples or extra copies are rejected at decoding. This finite construction avoids any scan over a trillion possible denominators.

At N=10^12 the normalized count including the extra affine word is

Z=101376572120442007015607764186342731.

The full binary range has 2Z slots. The spare space 3^74−2Z is just 2451663568555675345802500268307. For the lower bound use the previous L=37 slot total minus N³/222 before doubling. This exceeds both 3^73 and 2^117 after doubling. Thus **74 trits or 118 bits are each optimal fixed widths**. The same inequalities give 628 trits or 995 bits at N=10^100. This concerns every possible noiseless binary half-turn record at known length with real constant rate and start. The code represents the observation, so clocks sharing a record share an address.

Run python3 -B tritclock.py after blind.py. Interleave the initial bit with the rank by 2 rank + bit, then subtract Z to center. SAMcalc format_trits and parse_trits turn this into an ordinary fixed-width balanced ternary string. Here is the exact trillion-tick example (tritclock.txt).

    0+0-+-0-0+0-0+0-00-0--0--+-000+0+0+---0++--++-00+0--++-0-+-000+0-+++--0000

Decoding gives increment 609345887281, start 13, modulus 1379223221360. All 107 blind probes match, which suffices by ONE-85. The same script checks full label round trips at length 18 for every normalized integer clock of modulus through 12.

## ONE-126 · Offline decoder to copy from this report

Save the following as read74.py next to the original samcalc_v3_1.py and run python3 -B read74.py. The input length and codebook are fixed at the trillion-reading example. The first printed line is the replay triple. The second gives observations at ticks 0,1,2 and 999999999999. Change the list to inspect any other positions in the original record. No native service or other experimental file is needed.

```python
from itertools import combinations
from samcalc_v3_1 import parse_trits, floor_sum

N = 10**12
word = "0+0-+-0-0+0-0+0-00-0--0--+-000+0+0+---0++--++-00+0--++-0-+-000+0-+++--0000"
P = [p for p in range(5,301) if all(p%i for i in range(2,p))]
T = [(1,1)] + [(p,-1) for p in P] + [(p*q,1) for p,q in combinations(P,2)]
S = [(a*b,u*v) for a,u in [(1,1),(2,-1),(3,-1),(6,1)] for b,v in T]

def squares(t):
    return t*(t+1)*(2*t+1)//6

def before(q):
    total = 1
    for d,u in S:
        t = (q-1)//d
        z = min(t,N//(2*d))
        r = (-N)%d
        overlap = 4*d*d*(squares(t)-squares(z))
        overlap += (t-z)*(N*N+r*(d-r)-2*d*N*(t+z+1))
        total += u*(d*squares(t)-overlap//d)
    return total

def seek(z,a,b,count):
    while b-a>1:
        t = (a+b)//2
        if count(t)<=z:
            a = t
        else:
            b = t
    return a,z-count(a)

def unpack(w):
    from math import gcd
    Z = before(N)
    code = parse_trits(w)+Z
    if len(w)!=74 or not 0<=code<2*Z:
        return None
    z,bit = divmod(code,2)
    if z<2:
        return 1-z,bit,2
    q,z = seek(z,1,N,before)
    F = [(d,u) for d,u in S if q%d==0]
    s = N-q

    def rows(J):
        n = min(J,s)
        return sum(u*(n*(q//d)+(J-n)*(s//d)
                    +floor_sum(J-n,d,1,n)-floor_sum(J-n,d,1,n-s%d))
                   for d,u in F)

    j,z = seek(z,0,q,rows)
    a = s if j<s else q
    def cols(I):
        return sum(u*((I-1-j)//d-(a-1-j)//d) for d,u in F)
    i,z = seek(z,a,N,cols)
    if z or gcd(i-j,q)!=1:
        return None
    p = pow(i-j,-1,q)
    return p,(-i*p)%q+q*bit,2*q

x,y,m = unpack(word)
print(x,y,m)
def label(t):
    return floor_sum(1,m,0,2*(x*t+y))%2
print([label(t) for t in [0,1,2,N-1]])

```

The recorded output in read74.txt is

```
609345887281 13 1379223221360
[0, 0, 1, 1]
```

## ONE-127 · How many readings force the entire future in the worst case?

Fix K≥2 equal bins and an integer modulus bound M≥2K. Let L be the maximum number of initial labels shared by two normalized clocks through M with different infinite outputs. Then **L+1 consecutive readings always suffice**, and L can be determined exactly over a wide range. Put

Q = largest integer at most M−K coprime to K.

- If 2Q>M, then L=2Q.
- If 2Q=M, then L=M+1.
- If 2Q<M, then 2Q≤L≤M.

For example M=3201000000001 and K=7 give Q=3200999999994. Every possible bounded source is identified up to its infinite output after 6401999999989 labels. The particular source of ONE-94 took 812078021371. This distinction matters when setting a deadline before seeing the record.

For the general lower bound choose a with aQ≡−1 modulo K. Compare the bin lines

a t+t/Q and a t+(t+K)/(Q+K).

Both are physical clocks of moduli Q and Q+K because the slope and intercept numerators are divisible by K. Reduce by whole turns as needed. Their correction terms have floor zero for 0≤t<Q and one for Q≤t<2Q. At 2Q the first becomes two and the second stays one. The upper bound and exceptional construction follow.

## ONE-128 · Proof by the physical cone

Consider L>M consecutive matches and set h=L−1. Use the common lift, reflecting physical binary clocks if necessary by ONE-91. Use notation V,W,X of ONE-90, and write D or E for the outer denominator. Every off-center point must have coefficients (1,0,k) for some positive integer k. Indeed D,E≥h−2q+2 by the contact indices, so 2q+D and 2q+E both exceed M. At least one off-center point is necessary since all central solutions give the same continuation.

Write X=(a,b,D). For any physical V+kX we have a(q+kD)−D(p+ka)=±1 and K divides p+ka. Hence both a and the physical modulus are coprime to K. In particular the modulus is at most R=Q+K. Also k is divisible by g=gcd(p,K). Write A=K/g.

If two different off-center solutions lie on one side, their k values differ by at least K, since a is a unit modulo K. If g=K a single off-center point already has k≥K. In either case q+KD≤M. For D=1 we have q≤Q (in the two-solution case use the smaller physical modulus ≤M−K, in the other case q is coprime to K). Thus L≤2q≤2Q. For D≥2,

L≤2q−1+D≤2M−(2K−1)D−1≤2M−4K+1<2Q

because Q≥M−2K+1. This argument applies with E as well.

If a central solution also occurs, q≤M/A since the sum of its two coefficients must be a multiple of A. Assume A≥2 after the preceding case. Since D≤(R−q)/g,

L≤2q−1+(R−q)/g ≤ 2M/A−1+(AR−M)/K.

As a convex function of A this last bound is maximized at 2 or K. The value at 2 dominates by (M−R)(1−2/K)≥0. It gives the integer bound M+1+floor((2Q−M)/K).

It remains to handle opposite off-center solutions. Write the two outer rays as X and Y. Let u,v count the number of steps of size q from the first to the last lower and upper contacts respectively. Then |u−v|≤1, D+E=(u+v)q and X+Y=(u+v)V+u(0,1,0). The last equality follows by adding the two endpoint slope identities and evaluating at the earliest lower contact. At that tick X lies u numerator units above the lower line and Y lies on it.

Each physical solution forces c a−p b divisible by K for its own outer ray. Adding gives K dividing pu, so A divides u. If u>0, then u+v≥2A−1. Since q+gD and q+gE are at most R, q≤2R/(2+2K−g). For g=1 this gives q≤R/K, so L≤R+R/K−1, bounded by the preceding convex maximum. For g≥2 and A≥2 it gives q≤R/4 since K≥2g. Thus L≤2q−1+(R−q)/g≤M.

If u=0 then v=1 by the bend. The single lower contact requires h≤2q−2, hence q>M/2. Write the two positive outer coefficients k,l. Since D+E=q and kD,lE≤R−q<q, one coefficient must be one. Then g=1. Label that side first. Its outer slope numerator equals −p modulo K, and the other equals 2p because they sum to p. Thus 1+2l is divisible by K, giving l≥(K−1)/2. Consequently q≤(R−q)(1+1/l), so 2q≤R+R/K. Again L≤2q−1 is at most the convex maximum.

Together these cases give L≤max(M,2Q,M+1+floor((2Q−M)/K)). This implies the three upper bounds of ONE-127. In particular it sharpens the preliminary bounds exchanged during the run.

## ONE-129 · The extra reading at equality

Suppose 2Q=M. Then Q>K and K must be even, since for odd K the integer 2Q would also be coprime to K, contradicting maximality of R. Thus Q is odd. Choose a with aQ≡1+K modulo 2K, and y with c=(Q−1)/2+yQ divisible by K. Put p=(aQ−1)/2. Consider the triples in bin coordinates

2(p,c,Q) and (p,c,Q)+(K/2)(a,2y,2).

Their slope and intercept numerators are divisible by K. The first has right outer denominator E=2 for h=2Q: the first lower contact is Q−1, the last upper Q+1, since p≡(Q−1)/2 modulo Q. The right endpoint ray is exactly (a,2y,2). Hence both clocks match through tick 2Q. By ONE-95 the second departs at Q+1+Q=2Q+1, proving sharpness.

For K=2,M=6 the clocks (1,4,6) and (1,3,5) agree at seven ticks and then differ. At K=6,M=16 we have Q=7 and L=16, so the lower bound alone does not resolve the remaining range.

## ONE-130 · Independent exhaustive deadline tests

python3 -B deadline.py lists all words through twice the largest bound for each K=2..10, up to M=max(24,6K), retaining the first triple for each infinite output. For each smaller cap it filters those representatives then compares adjacent words in sorted order. This suffices since words agreeing on a given prefix are consecutive. deadline.txt records K,M,Q,L and two maximizing triples for the small grids, followed by five large constructions checked by SAMcalc floor_sum.

deadline_check.py and deadline_check.txt test the intermediate bound max(2Q,M+floor(M/K)−1) at M≥2K, attaining equality in 234 of 248 rows (229 of 243 exhaustive settings and five large constructed examples). deadline_sharp.py and deadline_sharp.txt check ONE-127 on the same 248 rows. Its upper and lower conclusions coincide in 237 (232 exhaustive settings plus five large examples). The latter script also verifies the exceptional construction in 70 equality cases for even K through 120. ONE-131 resolves the remaining cases.

## ONE-131 · Complete worst-case deadline for all M≥2K

The following resolves the leftover interval in ONE-127. Use the same Q and let L be the largest possible common prefix length of two different infinite futures.

1. For M=2K, L=M.
2. For 2Q>M, L=2Q.
3. Otherwise K is even. Put g₀=K/2 and let P be the largest positive integer through floor(M/2) with P+g₀ coprime to K. Then **L=max(2Q+1,2P)**.

The first case attains the upper bound with (1,M−1,M) and (1,M−2,M−1). Their lifted phases differ by comparing (t−1)/2 to K(t−1)/(2K−1), with equal floors from t=0 through t=2K−1 and a first difference at 2K. The preceding argument gives the second case.

For the last case write R=Q+K as before. Here 2K<M<3K. Indeed M=3K gives Q=2K−1, with the exceptional equality K=2,M=6 already covered by ONE-129. For 3K<M≤4K use Q≥2K+1, and above 4K use Q≥M−2K+1. In the open interval (2K,3K) odd K is impossible because adding the largest power of two through M−2K to K gives a coprime candidate strictly above M/2. Also Q>K. If 2Q=M, ONE-129 already gives the answer since P≤Q. For 2Q<M, apply the construction of ONE-129 at the smaller cap 2Q. It still has the same Q since Q≤2Q−K≤M−K. Thus L≥2Q+1.

If P>Q, choose a(P+g₀)≡−1 modulo K. Use the lines

g₀+a t+t/P and g₀+a t+(t+g₀)/(P+g₀).

Their physical moduli are 2P and P+g₀. For the first, 2(aP+1) is divisible by K. For the second, g₀(P+g₀+1) is divisible by K since P+g₀ is odd. This gives the same first-disagreement construction as ONE-127 with last matching tick 2P−1.

For the upper bound suppose L>2Q+1, so h=L−1≥2Q+1>R. Consider an off-center representative T V+β(W−V)+kX of physical modulus m=Tq+kD, where T≥1 and k≥1. If d=gcd(m,K)>1, then d divides T and k. Indeed both slope numerator and denominator are multiples of d and the two slope-denominator columns form a unimodular pair. Hence

m/d≥q+D≥(L+1+D)/2>L/2>Q.

As M<3K<3Q this forces d=2. Then m/2 is coprime to K/2 but cannot be coprime to K: otherwise m/2≤M/2<M−K would imply m/2≤Q. Thus m/2 is even and K/2 is odd, so m/2+K/2 is coprime to K. This establishes P≥m/2>L/2.

All remaining off-center representatives have m≤R and therefore T=1 since h>R. The same-side and opposite-side arguments in ONE-128 still apply with R replacing the cap on those representatives. In the opposite-side case the bound with g=1 is R+R/K−1≤2Q+1 since Q≥K and K≥2. With g≥2 and A≥2 the bound there improves directly to R−1 by using q≤R/4. Thus only central plus off-center remains.

For A=K/g≥3 the convex estimate in ONE-128 now uses endpoints 3 and K. At K it is R+M/K−1<2Q+1. At 3 it is 2M/3−1+(3R−M)/K. Since M<3K and Q≥K+1, this is below 2Q+1 (substitute M=3K for an upper bound and use K≥3). For A=2, if q≤Q then L≤2q−1+2(R−q)/K≤2Q+1. Otherwise q>Q and g=K/2. Since k is a positive multiple of g and kD≤R−q<K, necessarily k=g and D=1. Thus q+g is coprime to K, q≤M/2 by the central solution, and L≤2q≤2P. This completes the proof.

Run python3 -B complete.py after deadline.py. complete.txt records agreement with all 243 exhaustive cases at M≥2K, and 7378 attaining pairs for K=2 through 120 and M=2K through 3K. At K=12,M=28 the answer is 27 via 2Q+1. At K=6,M=16 it is 16 via 2P. The earlier count of 248 rows in ONE-130 includes five large constructed pairs and is separated there from the exhaustive set.

## ONE-132 · The intermediate regime K<M<2K

Let R be the largest positive integer at most M coprime to K. If K is odd put P=0. For even K take P the largest positive integer at most floor(M/2) for which P+K/2 is coprime to K, or zero if absent. Then the maximum common length before distinct infinite futures is

**L=max(R,2P).**

Indeed R≥K+1. Use aR≡−1 modulo K and the two lines at and at+t/R, where at denotes the product of a and the tick t. These physically attain R. When 2P>R the second construction in ONE-131 still works since P>K/2 gives P+K/2≤M.

Here is a proof of the upper bound. For K through 10 use the exhaustive comparisons in deadline.txt. Otherwise R>5M/6−1 by ONE-133. Suppose L>R so h≥R. If every off-center modulus is coprime to K, each is at most R, and ONE-128 applies to those points with coefficient sum one. Same-side solutions or g=K give at most 2Q<R with Q=R−K. Opposite sides have the same bounds as ONE-131, now R−1 or R+R/K−1<R+1, hence at most R. For central plus off-center with A=K/g≥3, convexity again reduces to A=3 or A=K. At K the bound is R+M/K−1<R+1. At 3 it is 2M/3−1+(3R−M)/K<R+1 by R>5M/6−1 and K≥11. For A=2 and q≤Q the bound is 2Q+1≤R. Otherwise k=K/2 and D=1, giving L≤2q≤2P exactly as before.

Now take an off-center modulus m with d=gcd(m,K)>1. As before d divides both the central coefficient sum and outer coefficient, and also the upper coefficient by the intercept congruence. Since m/d≥q+D>L/2>5M/12, d=2. Write g₀=K/2, s=m/2. After division the point is V+uX because 2q+D≥h+2>s. Both its numerators are divisible by g₀. Here

q≥L+1−s>M/3, and q≤s≤M/2.

In particular the slope numerator of X is a unit modulo g₀. A central partner would require g₀ dividing p since its coefficient sum is at most two. Then g₀ divides u, impossible as s≥q+g₀>M/2. Another off-center point, after division by two if needed, likewise has the form V+vY with both numerators divisible by g₀. If on the same side with different slope, |v−u| is a positive multiple of g₀. The larger cannot fit under M/2, so v>u and the second clock is coprime to K with modulus s+(v−u)D≤R. This forces D=1 and v−u=g₀: adding K would exceed R because s>R/2 and K>M/2. Therefore s+g₀ is coprime to K, and L<2s≤2P.

For opposite sides the total number w of contact repetitions satisfies wq=D+E≤3M/2−2q, so w≤2. If a lower contact repeats then it repeats exactly once since the two repetition counts differ by at most one. The intercept argument in ONE-128 with modulus g₀ implies g₀ divides p, already excluded. Otherwise w=1, q≥(L+1)/2>5M/12+1/2, and D≤M/2−q. Thus E=q−D>M/3. This forces v=1 by q+vE≤M. The slope numerator of Y is then −p modulo g₀ and that of X is 2p. Since the former is a unit modulo g₀ we have g₀ dividing 1+2u. But u≤M/2−q<M/12−1/2 while g₀>M/4. This is impossible.

## ONE-133 · Coprime endpoint estimate and checks

For K<M<2K, the bound R>5M/6−1 holds except at (6,10). Indeed the count of integers coprime to K in (5M/6−1,M] differs from (M/6+1)φ(K)/K by less than 2^w by divisor inclusion-exclusion, w the number of distinct prime factors. Thus φ(K)≥6·2^w suffices. For w≥5 this follows from the product of the first five primes minus one in each factor, namely 1·2·4·6·10, with each further factor larger than two. For w≤4 we have φ(K)/K≥8/35 so it suffices to check through K=420.

python3 -B middle.py checks that finite remainder, the 45 exhaustive cases K=2 through 10 in deadline.txt, and 4950 attaining pairs for K through 100 (middle.txt). Of those, 753 require 2P rather than R. ONE-133a. The first script assumed a positive P candidate always exists. K=2,M=3 gave StopIteration (middle_failed.txt), corrected by the empty-set convention above.

## ONE-134 · More bins can delay certainty

Take a clock with modulus at most four. With seven bins, two consecutive readings determine its whole future. With eight or nine bins it takes three readings in the worst case. Ten bins restore two-reading certainty. The reason is that adjacent resolutions move existing boundaries. Multiplying the number of bins by an integer, in contrast, preserves every old boundary.

For K≥M≥2, each fixed modulus has distinct labels at every site. Two matches on equal moduli force identical clocks. For m<n, the smaller clock repeats after m steps, so m+1 matches force the larger clock to repeat then too. Hence L≤M−1. At K=M take increments one on M−1 and M starting at zero. At K=M+1 with M≥3 start at b=ceil((M−1)/2) on M−1 and b+1 on M. The smaller grid labels its sites z by z+1 from b upwards and z below b. The larger labels each site by itself. Thus both agree for M−1 steps before separating. M=2 always gives L=1.

An exact search uses pairs of sites sharing a label, a set T of at most m points on the product of the two cyclic grids. Choose two ordered points of T as the initial state and next state. Their difference defines the translation. Skip starts with a predecessor in T. Every finite matching block extends backwards to such a start by periodicity. Follow each remaining path until exit. At fixed translation the paths are disjoint and each internal edge charges one ordered point pair. This costs O(M⁴) operations assuming constant time dictionary access, with O(M²) stored grid entries. Neither menu supplies this longest translation path operation. In fine.py the Python graph uses integer labels, with SAMcalc floor_sum independently reading the winning clocks through first separation in run(). Run python3 -B fine.py for M=2 through 24, K=M through M², plus selected M=100 graph examples (fine.txt).

## ONE-135 · The last two delays

Two readings suffice exactly when distinct reduced phases with denominators through M occupy different bins. Indeed then the first two phases fix the progression. Conversely use two colliding phases as rates from zero. Their reduced denominators differ by injectivity on a single grid. These denominators equal their respective least label periods, so their futures differ.

Suppose in addition 2K≥M(M−1). A distinct collision x/m<y/n requires my−nx=1 by the strict bin width. Thus the moduli are coprime and, fixing their order, there is only one such pair since both numerators are strictly interior and fixed by congruence. Set s=mn−K>0. Subtracting the two label floors gives 1−ceil(sy/n)+ceil(sx/m). Equality therefore requires and suffices that some t/s lies in [x/m,y/n). The unimodular basis (x,m),(y,n) gives precisely s=am+bn with integers a>0,b≥0. Reversing order exchanges strictness. This nonnegative representation, if present, is unique since s<mn.

For coprime grids T contains the origin and up to two opposite points ±v, one for each admitted order by reflection. With both present −v,0,v gives three matches followed by separation since v has order mn≥6. With one present 0,v gives two. No longer finite path fits since a repeated state would repeat forever. On noncoprime grids only identical phase pairs survive, and two such matches fix the future. Thus maximize 1, 2 for a nonzero representation, and 3 when both coefficients are positive. fine.py high() agrees with the graph throughout the specified upper range in fine.txt.

Maximizing mn−min(m,n) and mn−m−n respectively gives the last K permitting two and three matches before separation,

* (M−1)² for M≥3,
* M²−3M+1 for M≥5.

Both maxima occur on M−1,M and lie within the assumed range. This locates the last delay even when intermediate bin counts repeatedly lose and recover certainty.

## ONE-136 · A design rule for any fixed observation budget

Ask for the **last** bin count at which t consecutive readings can still leave the future ambiguous. Larger counts guarantee success regardless of boundary placement induced by K equal bins starting at zero. For t=2d+e, d≥2 and e=0 or 1, M≥4d², compute

    A = floor((M−e)/d), u = dA+e
    n = M if u<M, else M−1
    m = least integer ≥u coprime to n
    last K = A n − m.

Thus for M=1000 four readings can still fail at 498500 bins, five at 498001, twenty at 98900 and twenty-one at 98009. Only a short coprime search is needed. This route avoids searching the sensor resolutions or constructing the words.

**Derivation.** Write H=M(M−1). The displayed candidate exceeds H/(d+1). Indeed it is at least (M/d−1)(M−1)−M and H>d(d+1)(2M−1) for M≥4d², d≥2. For d≥3 this also puts it above H/[2(d−1)].

Consider K at least the candidate. For two different moduli m,n put g=gcd(m,n), N=mn/g. The signed difference of the two phase fractions at a match is r/N, with |r|<N/K. Consecutive r form a genuine integer progression because differences are fixed modulo N and lie strictly between −N/2 and N/2 (K≥4). For constant r the rates are equal modulo one and the period divides g. If r≠0 then g<mn/K<d+1, so 2d matches cover a whole period. If r=0 the clocks coincide in phase as well. Otherwise a progression of length ≥2d requires g=1 and unit step, since 2(2d−1)≥2(d+1) for d≥2. With |r|≤d it must contain every integer from −(d−1) through d−1 and at least one of ±d, both for odd t.

Choose nx−my=1 with 0<x<m, 0<y<n. Neither modulus can be one since mn>K. By coprimality the sites at r are rx,ry modulo their grids. Write K=B n−c m with 1≤B<m and 1≤c<n. This is possible because at ±1 both matches require neither grid divides K (one integral scaled endpoint and a distinct other endpoint could not match in both orientations). Choose B by reduction modulo m. The scaled endpoints Kx/m and Ky/n are B/m and c/n plus the same integer By−cx, so agreement in both orientations at r=1 forces c>0.

For r>0 both signs match exactly when [c/n,B/m] contains no fraction with denominator r. In fact the scaled endpoints at r differ by rK/(mn)<1 in this range of matches. A positive match excludes integers in (rc/n,rB/m], and a negative match excludes them in [rc/n,rB/m). This also gives sufficiency directly by taking floors modulo K. At d a single sign permits one endpoint. Thus the interval lies in one gap of the reduced fractions through denominator d. Consecutive fractions have determinant one and denominators h,j with h+j>d. To see this start at 0/1,1/1 and insert the mediant when its denominator is reached. Unimodularity makes every interior fraction a positive integer combination of the bounding columns, so this procedure misses none. An interior gap has h,j≥2 and hence hj≥2(d−1) by (h−2)(j−2)≥0. Its width is too small for K/(mn), and d=2 has only edge gaps.

Reflecting the interval if necessary (swapping m,n) puts it in [0,1/d]. Then dB+e≤m and c≥1. Thus K≤Bn−m with B≤A. For B≤A−1 the bound B(M−d)−e is at most (A−1)(M−d)−e, smaller than A(M−1)−M since d(A−1)+e>A. At B=A we have u≤m≤M. If u=M we must take n≤M−1. Otherwise choosing n=M is optimal since decreasing n costs A while m can save at most d−1. The least coprime m exists since M−1 is available when u<M.

Conversely set B=A,c=1 with these m,n. The interval is strictly above zero and reaches at most 1/d, strictly below it for odd t. Thus the indicated consecutive signed multiples of (x,y) match. Reading in order of r is a pair of clocks, and their periods m,n differ since both increments are units. This finishes the construction.

**ONE-137 · Range checks.** python3 -B delays.py compares against every 4≤t<M in fine.txt through M=24, then reads explicit M=1000 witnesses through d=10 with SAMcalc floor_sum. The formula outside its stated hypothesis misses (M,t)=(18,14),(20,14),(24,20) by one bin each (delays.txt). ONE-137a. The initial assertion expected exactly t matches even for even t. At M=8,d=3,K=9 the two endpoints both match and seven readings agree. The corrected witness test asks for at least t (delays_partial.txt, delays.err). No native control was submitted.

## ONE-138 · The correction at small bounds

At (M,t)=(18,14), replacing the grid 18 by 17 allows partner 14. The last K rises from 19 to 20. The matching readings are generated by (increment,start,modulus) triples (5,7,14) and (6,9,17). The signed cross differences of the sites run from −7 to 6 before failing at 7. The two other exceptions in ONE-137 use the same mechanism (exceptions_fine.txt, obtainable by fine.solve(K,M) at (20,18),(24,20),(26,24)). This suggests optimizing both moduli.

For **all** 4≤t<M, t=2d+e with e in {0,1}, the last K allowing t consecutive matches before separation equals

    C = max { floor((m−e)/d) n − m : t≤m,n≤M, gcd(m,n)=1 }.

The formula costs at most a quadratic number of coprime tests, independent of the number of resolutions to exclude. ONE-136 gives the short search when M≥4d². Taking m=M−1,n=M shows C≥M+1. The lower construction of ONE-136 applies directly at a maximizing pair with B=floor((m−e)/d), c=1. The two phases are read at consecutive signed multiples of the determinant-one pair, including zero. As before different least periods force separation.

**ONE-139 · Independent finite comparison.** python3 -B fine_table.py reuses every graph across all modulus bounds up to 65. It scans K from 65·64/2 down to 4. Larger K cannot give four matches by ONE-135. At each K it updates the maximum as each new grid is added and records the first appearance of every attainable length. Previously recorded lengths form an initial interval. All 1891 entries for M=5 through 65 and t=4 through M−1 agree with C (fine_table.txt, row M starts at t=4, no mismatch lines). This finite comparison supplies the small cases of the following argument. The graph is an independent Python calculation, with the SAMcalc witness checks in ONE-134 and ONE-137.

### ONE-140 · Reducing the upper bound to two step sizes

Take M>65 and K>C, and suppose a pair matches for t readings then eventually separates. By ONE-134 both moduli are at least t, and they differ. Use signed cross differences r=nX−mY at current sites X,Y. Since |r|<mn/K and differences are fixed modulo mn, r is an integer progression. Put H=M(M−1), A=floor((M−e)/d), u=dA+e. We have

    C ≥ A M−M+1 if u<M,   C ≥ A(M−1)−M if u=M.

The second uses m=M,n=M−1. In particular C≥H/d−2M using A≥M/d−1. For d=2 use ONE-136 directly. For 3≤d≤9, C>H/[2(d−1)] since (M−1)(d−2)>4d(d−1). This same inequality C>H/[2(d−1)] holds for d≥10 and A≥4 by C/M≥A−1−1/d and (M−1)/[2(d−1)]≤(A+1)d/[2(d−1)].

For d≥10 and A=3, C≥H/(t−1). If u<M, M≤4d−1+e and C≥2M+1. If u=M, M≤3d+1 and C≥2M−3. For A=2 we have M≤3d−1+e and C≥M+1, so 2H/C<3(t−1).

In every case a constant r is impossible. It would mean equal rates with common period dividing g=gcd(m,n). For a nonzero offset, g≤|r|<H/C, so g<t in the first two ranges. For A=2 use n,m≤3d and distinctness to get g≤3d/2<t. Zero offset gives identical clocks in phase. For nonconstant r the step magnitude is strictly below 2H/[C(t−1)]. It must be one, except that A=2 also allows two. Reverse time within the block as needed to take a positive step.

### ONE-141 · Unit steps

A unit step forces coprime grids. As in ONE-136 the two scaled phases are multiples of a common interval's endpoints, up to identical integer shifts. More explicitly take nx−my=1. The endpoints Ky/n,Kx/m differ by K/(mn), and at r the sites are rx,ry modulo their grids. Their scaled difference has magnitude below one at every match, so the ordinary floors before modular reduction must agree. Hence the open interval avoids every fraction with denominator |r| for nonzero observed r. If both signs occur at the same magnitude it avoids the closed endpoints too.

One sign includes magnitudes 1 through d if the block straddles zero. If it stays to one side, every denominator through t−1 has a positive multiple among the nonzero magnitudes. In either case the interval lies in a single Farey gap through d. An endpoint with denominator h≤d restricts the shorter side to at most h−1 magnitudes when the block straddles zero. Thus in this case the gap can be taken through at least t−h.

First exclude interior gaps. When C>H/[2(d−1)] these are too short by ONE-136. In the remaining cases d≥10, A=2 or 3. Write h≤j for the bounding denominators. Their sum exceeds d. For A=3, h≥3 gives width at most 1/[3(d−2)] by (h−3)(j−3)≥0. This is smaller than C/H since C/M≥1.9 and M≤4d. For A=2 the same calculation with 4 excludes h≥4 since M≤3d and 4(d−3)≥3d for d≥12 (here A=2 and M>65 imply d≥22). With h=3 we have j≥d−2. The far endpoint, of denominator say m, lies at most floor(m/j)/(3m) from the boundary of denominator three by integer cross multiplication. But m≤3d gives floor(m/j)≤3, so K≤n, impossible.

For h=2 the near endpoint cannot be 1/2. That would require avoiding interior fractions through t−2, where the gap adjacent to 1/2 has width at most 1/[2(t−3)], too small in both cases. Thus with m denoting the far endpoint denominator and n the near one,

    K ≤ (floor(m/j)n−m)/2,   j≥d−1.

For A=3 the floor is at most four. If u<M this gives K<2M<C, and if u=M it is at most three, giving K<1.5M<C. For A=2 it is at most three, so K≤(3n−m)/2. This is at most n if m≥n and at most 2n−m≤C otherwise.

Only an edge gap remains. Reflect and translate so the endpoints are c/n,B/m in [0,1/d]. If c=0, the interval must fit through order t−1, giving K≤H/(t−1), already excluded except for A=2. There B≤M/(t−1)<2 gives K≤M. If e=1 and B/m=1/d, avoiding interior fractions through d+1 forces c/n≥1/(d+1), giving width at most 1/[d(d+1)], too small in every range above. Therefore c≥1 and dB+e≤m, giving K≤C.

### ONE-142 · Double steps and parity

Here A=2 and M≤3d with d≥22. The signed differences advance by two and have magnitude less than M. Thus the run crosses zero or contains it, since 2(t−1)>M. Choose signed lifts of the increments with difference 2/(mn) in phase (the determinant is two modulo mn). At any observed point, lifted differences can be made exactly r/(mn) by choosing the starting lifts, and then remain so. Ordinary floors of the scaled lifts agree by the same strict width argument.

For odd r the grids are coprime since their gcd divides both two and r. Use the same pair x,y as for unit steps. The interval of width K/(mn) avoids interior fractions of every odd denominator through 2d−1 since one side reaches at least that far. Remove even denominators from the order 2d−1 Farey list. No two removed neighbors touch by unimodularity. Unmerged interior gaps have width at most 1/[2(2d−2)], too short. In an edge gap the endpoints can be placed in [0,1/(2d−1)], so the larger is at most 1/m by m≤3d, impossible. A merged gap at even h has adjacent denominators j,k≥2d−h, with j+k≥h since the neighboring fractions span a positive multiple of the middle column on adding their columns (take determinants). For 4≤h≤2d−4 its width is at most 2/[h(2d−h)]≤1/(4d−8), too small. For h=2d−2 both neighbors have denominator at least three since the edge neighbor of zero or one has odd denominator 2d−1. The width is then at most (1/3+2/h)/h<1/(3d). At h=2 both endpoints are within 1/[2(2d−2)] of a half-integer. With m,n≤3d each is therefore at distance at most 1/(2m),1/(2n) respectively by integrality. This would give K≤(m+n)/2.

For even r write r=2i. At i=0 the common phase has denominator dividing gcd(m,n), hence dividing two. After scaling by K its fractional part is zero or one half. Let the scaled increment interval have width 2K/(mn) and endpoint denominators dividing m,n. One side contains every magnitude of i from one through d. With zero fractional part this interval avoids interior fractions through order d. Interior gaps are too short since 1/[2(d−1)]<2/(3d). At an edge its larger endpoint after translation and reflection is at most 2/m unless m=3d, which requires e=1. In that exception reaching 1/d forces the same order d+1 restriction as in ONE-141. Thus K≤n or the gap is again too short.

With half fractional part double the increment interval. It now avoids interior fractions of odd numerator through order d, because a crossed half-integer at any observed multiple would separate the floors. Its width 4K/(mn)>4/(3d) exceeds every ordinary gap. Remove even numerators in the Farey list extended periodically by two. Again no adjacent removals occur. At a removed numerator of denominator h≥3 the merged width is at most 2/[h(d+1−h)] for h<d, at most 1/(d−1) since 3≤h≤d−1. At h=d use (1+2/d)/d by the same neighbor sum argument. Both bounds are too small. Finally the merged gap around an even integer extends 1/d to each side. Before doubling the endpoints are within 1/(2d) of an integer, hence within 1/m and 1/n respectively. Thus 2K≤m+n, the last contradiction. This completes the upper bound for ONE-138.

## ONE-143 · Replace the quadratic search by a short sequence of gcd tests

Let A,u be as in ONE-136. In ONE-138 only B=floor((m−e)/d)=A can maximize. Indeed B≤A−1 gives at most (A−1)(M−d)−e, below either lower bound of ONE-140. For u=M use d(A−1)+e>A (the equality case A=d=2,e=0 would have u=t). Then u=M gives m=M,n=M−1 immediately. Otherwise put m=u+j, n=M−i. Test nonnegative i,j in increasing order of

    penalty = Ai+j,     K = AM−u−penalty.

Stop at the first coprime pair. The penalty never exceeds M−1−u because m=M−1,n=M is available. All tested pairs are therefore within bounds. If w is the number of distinct prime factors of M, any interval of 4^w consecutive integers contains a number coprime to M. Indeed inclusion-exclusion gives error strictly below 2^w and density at least 2^(−w). Hence i=0 alone bounds the penalty by 4^w−1, and the full search uses O(16^w) gcd tests, subpolynomial in M since M≥w! and log(w!) grows at least as (w/2)log(w/2). The algorithm uses no prime factorization.

## ONE-144 · Eight floor sums certify the entire block

For the maximizing pair solve nx−my=1 with the standard positive residues. At K=An−m, signed multiple r has scaled phases, modulo common integer translation, rA/m and r/n. The exact contiguous agreement around zero runs from −floor(m/A) to ceil(m/A)−1. The interior nonzero positive multiples have both floors zero, negative multiples both −1. At the next extremes the first floor changes and the second stays put since floor(m/A)+1<n (use m≤Ad+e+d−1, n≥2d+e, A,d≥2, with d=2 giving floor(m/A)≤2 except possibly e=1). Thus both boundary labels differ. On each half, differences of lifted floors have constant weak sign. A sum of zero certifies agreement everywhere on that half.

Offline, save the following as a Python example beside samcalc_v3_1.py. The equivalent last_sensor.py adds assertions, separate stress constructions and table checks.

```python
from math import gcd
from samcalc_v3_1 import floor_sum

def sensor(M,t):
    assert 4 <= t < M
    d,e = divmod(t,2)
    A = (M-e)//d
    u = d*A+e
    if u == M:
        m,n = M,M-1
    else:
        m,n = next((u+c-A*i,M-i) for c in range(M-u)
                   for i in range(c//A+1) if gcd(u+c-A*i,M-i)==1)
    K = A*n-m
    x = pow(n,-1,m)
    y = (n*x-1)//m
    l,h = m//A,(m-1)//A
    def gap(r,count):
        return (floor_sum(count,m,K*x,r*K*x)
                - floor_sum(count,n,K*y,r*K*y))
    assert (gap(-l,l),gap(0,h+1),gap(-l-1,1),gap(h+1,1)) == (0,0,-1,1)
    return K,m,n,x,y,-l,h

print(sensor(10**12,731234567890))
```

The last bad resolution is **1268765432109**. Moduli 731234567891 and 1000000000000, increments 444094894929 and 607322074789, agree from −365617283945 to 365617283945 inclusive. To start at tick zero take each increment times the left endpoint modulo its own modulus as the starting site. The two gcd tests in the search and eight floor sums in the replay cover 731234567891 matches. This example uses Python for integer control and the modular inverse, which have no combined last-resolution operation in the menu. The direct checks of the long intervals use the unchanged calculator. Run python3 -B last_sensor.py after fine_table.py (last_sensor.txt, including all 1891 small cases).

## ONE-145 · No constant penalty bound

For any desired integer B≥1, set A=2 and target odd t=u. Assign a different odd prime p to every pair i,j with 2i+j<B. Require t≡−j and M≡i modulo its p. The simultaneous congruences admit solutions with odd t by successive combination since the moduli are pairwise coprime. Increase t by even multiples of their product and choose M in its class with B<M−t<(t−1)/2. This keeps A=2, and every tested pair below B has a common divisor. Thus even the fast search has arbitrarily long initial failures. last_sensor.py obstruction() realizes penalties 8 and 16 in 21 and 74 tests respectively (last_sensor.txt).

ONE-145a. The initial comparison parser treated the bracketed list in fine_table.txt as space-separated integers and raised ValueError on '[6]'. The corrected reader parses the list as JSON. This was a local input error before any comparisons.

## ONE-146 · Every two-reading failure, by division with remainder

With a modulus bound of 100, two readings determine the future at 8191 bins, become insufficient again at 8200 and finally suffice forever at 9802. Exact tuning and a lower bound on resolution answer different engineering questions.

For M≥2 and K≥M compute

    s = M − floor(K/M),  q = K mod M.

Two readings can fail **exactly if s≥2 and 4q≤s²**. For 2≤K<M they always can. Thus a single quotient and remainder plus a comparison decide a problem over every clock, every start and every rate. Even more, **two clocks with consecutive moduli and identical unit increments, forward or backward from zero, witness every failure** in the fine regime.

Here is why. Below M take modulus K+1 with rates zero and one site per tick from zero. Above or at M apply ONE-135's two-reading equivalence. A bin containing two different phases contains a consecutive pair in the reduced list through M. The mediant argument of ONE-136 makes their determinant one. Thus, as in ONE-135, K=mn−am−bn with a,b nonnegative and a+b≥1. This direction no longer needs the assumption 2K≥M(M−1), since selecting consecutive fractions supplies determinant one directly.

Put u=M−m, v=M−n, S=u+v+a+b. Then

    K = M² − SM + uv+ua+vb,
    0 ≤ uv+ua+vb = (u+b)(v+a)−ab ≤ floor(S²/4).

We have S≥2 and S<2M since a<n,b<m. Necessarily s≤S. As (2M−S)²/4 decreases with S in this range, K≤(2M−s)²/4. Also K≤(M−1)² by ONE-135, so s≥2. This establishes necessity even where the bands overlap.

Conversely let s≥2, 4q≤s². For j=0 through floor((s−2)/2), set u=j,v=j+1, a+b=s−2j−1. The correction uv+ua+vb=j(s−j)+b fills every integer from j(s−j) through (j+1)(s−j−1). Those intervals abut and together cover zero through floor(s²/4). Take the interval containing q, so m=M−j,n=m−1. The determinant-one pair 1/m,1/n shares a label if a>0. Otherwise use the reflected pair with rates −1/m,−1/n. This follows directly from the half-open interval test of ONE-135. The clocks have different least periods. No general search over fractions is needed.

## ONE-147 · First safe resolution and all temporary windows

In the quotient block indexed by s, the safe suffix has length M−1−floor(s²/4) when positive, for s≥2. Thus for M≥3 put S=min(M−1,floor(√(4M−5))). The first safe K is

    floor((2M−S)²/4)+1 = M²−2M^(3/2)+O(M).

M=2 starts safe at two. The number of safe resolutions before the last failure is the sum of M−1−floor(s²/4) over s=3 through S, asymptotic to (4/3)M^(3/2) by summing squares. This counts resolutions, with one uninterrupted temporary window per such s.

**ONE-148 · Replay.** Run python3 -B unsafe.py after fine.py. unsafe(M,K) is the exact test, first(M) returns the first safe count, and collide(M,K) returns signed unit increments and grids. The script uses the smaller root of j(s−j)=q rounded down, clamped to the last interval, with an integer-square-root rounding correction. SAMcalc floor_sum reads the actual colliding pair. All 4623 finite decisions agree with fine.txt for M=2 through 24, M≤K≤M² (unsafe.txt). The original small table first_safe_small.txt lists the first 25 or fewer safe resolutions below permanent safety per M, extracted from fine.txt by selecting L=1. For M=10¹² first safety occurs at 999998000001999999000001. One fewer bin fails on the two backward increments for moduli 999999000002 and 999999000001.

## ONE-149 · Why a third reading helps

For K≥M≥2, three consecutive readings can still fail **exactly when** there is a pair of distinct reduced phases with denominators through M in the same bin, either both strictly interior or less than half a bin apart. Equivalently there are distinct coprime m,n≤M with

    mn−K = a m + b n,     a,b≥0, a+b>0,
    and either ab>0 or 2K<mn.

To see the equivalence, select neighboring fractions within any such pair. They retain the relevant interior or distance property. Their determinant is one, and ONE-135 applies. A representation with both coefficients positive means both orientations match, equivalently neither endpoint meets a boundary. With one zero, one phase lies exactly on a boundary (one denominator divides K). Conversely the determinant-one pair for any two such coprime moduli suffices even if other fractions intervene. For an interior collision, read the two rates at multiples −1,0,1. For a boundary collision closer than half a bin, use 0,1,2. Both witness pairs have different least periods.

Here is the converse for a general three-tick trajectory. M≤3 follows from ONE-134. Assume M≥4 and neither type of collision occurs. Then 2K≥(M−1)(M−2). Otherwise the scaled sites K/M,K/(M−1),K/(M−2) have successive gaps below one half, so two consecutive ones have the same floor. Thus K≥4 and the signed scaled phase differences on three matching ticks form an ordinary arithmetic progression, as in ONE-140. Each lies in

    (−1,−1/2] ∪ {0} ∪ [1/2,1).

A constant progression with zero gap gives identical phases. A constant nonzero gap forces equal rates, and the lower clock stays on bin boundaries on the three ticks. Its increment is therefore integral in bin units and the match persists forever. A nonconstant progression has step at least K/[M(M−1)]≥1/4, so it cannot lie in just one half-interval. With two terms in the same half, extending to the third across zero is impossible because twice the smaller magnitude is at least one and the larger is strictly below one. The only remaining possibility is opposite gaps about zero.

At the center the common phase has denominator dividing g=gcd(m,n). Nonzero gap requires gK<mn. But g≥3 would imply mn≤M(M−3)<3(M−1)(M−2)/2≤3K. Hence twice the central phase is integral. The first and last phase pairs are therefore reflections about zero. A boundary collision cannot also match after reflection. This excludes the remaining possibility and gives the test.

**ONE-150 · Checks.** Run python3 -B three_bins.py after fine.py. The code short-circuits the low range using the three reciprocal sites above, otherwise tests positive combinations by one modular inverse per candidate coprime pair. It replays every returned triple with SAMcalc floor_sum. All 4623 decisions agree with fine.txt (three_bins.txt). The preliminary table three_small.txt extracts L=2 before first two-reading safety from fine.txt. It lists up to ten cases per M with K,s,q. For example at M=10,K=45 a third reading suffices, while two first suffice at 57. Permanent three-reading safety at M=100 starts at 9702.

ONE-150a. The first replay failed at M=4,K=4 with m,n=4,3 and x,y=3,2 starting at zero. The determinant convention nx−my=1 makes x/m the upper phase. The initial branch had placed a boundary there. Corrected by reflecting when m divides K, so the boundary belongs to the lower phase.

## ONE-151 · Can the search always start at a simultaneous zero?

An exact candidate for L at any K≥M is the following restricted maximum. For each pair of coprime grids m,n≤M choose nx−my=1. Compare the signed multiples of x/m,y/n at ticks on either side of zero. Add the two first failure distances and subtract one. Maximize over pairs and include 1. Both clocks pass through zero simultaneously, and no search over starting phases is needed. ONE-149 already settles whether the result is at least three, ONE-146 whether it is at least two.

The restricted answer matches every full graph in fine.txt (4623 cases, python3 -B central.py emits only differences so central.txt is empty). A second comparison python3 -B central_scan.py covers 25341 cases 2≤M≤100, M≤K≤6M with K≥4 (central_scan.txt). These are local Python graph comparisons. The general equality is under investigation. The central routine uses unreduced floor differences, stopping at magnitude one. In its loop the first exit after any match cannot skip an entire K since each signed difference changes by at most ceil(K/(mn)) and K≥M≥2, mn≥2.

## ONE-152 · Where centering already follows

With K≥4, normalized clocks and t≥4 common readings, take a common lift as in ONE-73. When the two original moduli and rate numerators have cross determinant one up to sign after lifting, every site pair is a signed multiple of the same unit pair. The multiples form consecutive integers by ONE-140's argument. A finite block reaching or crossing zero is covered by the centered test. A block strictly on one side has t consecutive magnitudes, so if any smaller positive magnitude fails on that side, one of its multiples fails in the block by the interval criterion of ONE-141. Hence the centered test also gives at least t.

More generally consider the physical rate interval between two matching lifted rates divided by K. Any consecutive reduced fractions through M inside it form a determinant-one pair. If their closed scaled interval contains no rational of denominator ≤floor(t/2), centered multiples through ±floor(t/2) agree. At most one such small rational can obstruct the entire interval. Indeed every intermediate rate realizes the same lifted word by linear interpolation of the starting phases. A rational of denominator q≤floor(t/2) makes the lifted increments q-periodic. For two denominators q,r in this range the length t−1 is at least q+r−1. For completeness, translate the initial q entries cyclically by r. The first q−1 are preserved by r-periodicity and the last by the sum, hence all entries depend only on the residue modulo gcd(q,r). The two period means agree, forcing the rationals equal.

ONE-153. Two diagnostics of universal lower bounds appear in lower_scan.txt (minimum LK/[M(M−1)] over M≤K≤M² at each M=2 through 24) and lower_ratio.txt (minimum L ceil(K/M)/M, then minimum L(floor(K/M)+1)/M restricted to L≥4, M=5 through 24). Each row includes K and L for a minimizer from fine.txt. Even the latter normalized minimum is below one at M=16,K=42,L=5 and M=22,K=87,L=5. ONE-153a. The first restricted minimum call on M=2 had no eligible L and raised ValueError, hence the displayed restricted table begins at 5.

## ONE-154 · The worst ambiguity always passes through zero

**For every K≥M≥2, the centered determinant-one maximum of ONE-151 equals the true L.** Take 1 as a baseline for a one-tick ambiguity. For L≥2 it suffices to compare clocks whose two rates differ by exactly the reciprocal of the product of their moduli, with the two clocks simultaneously at zero somewhere in the matching block. There is no search over starting phases. The following proof combines two analytic bounds and a finite calculation. ONE-151 was the exploratory question.

### ONE-155 · An upper bound on any exception

Suppose a match of length t beats the centered maximum and is followed by separation. By ONE-146 and ONE-149, t≥4. Let H=M(M−1). Then

    t ≤ ceil(H/K),    and for M>100 also t ≤ floor(M/2).

Indeed, the two moduli m,n differ by ONE-134. The signed cross differences form the progression of ONE-140. A zero step means equal rates and nonzero offset, so the period divides g=gcd(m,n) with gK<mn, forcing t<g. Unit steps are settled by ONE-152. Larger steps require 2(t−1)<2H/K.

For the second bound suppose t>M/2. Each rate is reduced on its own grid, since otherwise a clock would repeat within the block forcing both to repeat, by site injectivity. Take the common lift. Its physical rate cross difference is the signed step (the difference of scaled slopes times mn/K). Indeed the fractional errors of the lift differ at each tick by K times the actual phase difference, since the labels match. A nonunit step therefore puts at least one reduced physical rate of denominator ≤M strictly between the two rates by the consecutive fraction property. Unless the scaled interval contains a small rational p/q with q≤floor(t/2) at that intermediate point, one of the adjacent gaps avoids every such rational by ONE-152. This would give a centered match of length at least t.

So a small rational p/q itself intervenes and its physical denominator qK/g, g=gcd(p,K), is at most M. The intermediate lift has increment period q. For q=1 the lifted increments are constant p, and both endpoint rates in bin units differ from p by strictly less than 1/(t−1) by taking first and last readings. The gap between the scaled integer and its nearest physical neighbor on either side then gives a one-sided match of length t. Use multiples 0 through t−1, reflecting if needed to put the integer at the lower boundary.

For q≥2, g≥q+1 because g≥q and gcd(q,g)=1. The rational p/q is the central kink of ONE-89 since it is feasible and has minimum denominator by ONE-152. Each endpoint rate differs from p/q by at least g/(qm) or g/(qn) in bin units by cross multiplication. Consequently gD<M and gE<M by the open rate bounds of ONE-89. Both contact types repeat since t≥2q, so D+E≥2q. Also D,E≥t−2q+1 from the first and last occurrences. Thus q<√M and

    t < M/g + 2q−1.

At q=2 this is at most M/3+3. At q≥3 it is bounded by M/4+2√M. Both contradict t>M/2 for M>100.

### ONE-156 · High resolution construction

Let M≥1000, K≥28M. Only T=ceil(H/K)≥4 needs consideration. It suffices to construct T centered matches. Put R=H/K. If T≥6 then d=floor(T/2) satisfies d/R≤3/5, also true for T=5. Take

    a=ceil(K/(M−2)),  z=K/a.

Then 0.96M<z≤M−2 by rounding a upwards. On the side of z with the closer integer, take the closest two consecutive integer denominators on that side, both strictly to that side. If z is integral a separate choice is needed below. Otherwise both are within 1.5 of z. For either denominator j,

    |K/j−a| ≤ 1.5 K/[z(z−1.5)] < 1/d

because z(z−1.5)>0.9H. Thus the two unit rates have their scaled values strictly in the same edge gap at order d, giving the desired match.

If z is integral, try replacing a by b=a+1,a+2,a+3, recomputing z=K/b. For 1000≤M≤4000 we need this only for K>30M (ONE-158 covers the other cases). python3 -B integral_z.py exhausts 24036992 such integral cases with T≥5, all admitting a nonintegral choice with 3b²d<2K−3b (integral_z.txt). This is exactly the strict distance bound just used.

For M>4000 any nonintegral replacement works. Indeed z≥M/[M/(M−2)+4M/K]. For R≥100 this exceeds 0.874M and d/R≤0.505. For 10≤R<100 it exceeds 0.908M and d/R≤6/11. For R<10 it exceeds 0.989M and d/R≤3/5. In each case z(z−1.5)>1.5dK. If all four integers divide K, use ONE-157 below.

For T=4, consider the 20 successive intervals between K/j for M−20≤j≤M. If one contains no integer even at its endpoints and no half-integer in its interior, its two rates match at 0 and ±1, and at one of ±2. Indeed the interval lies to one side of a half-integer and its length is less than 1/2. The whole range spans fewer than 14 half-steps since 40K/[M(M−20)]<14. Thus at most 14 multiples of 1/2 can obstruct the intervals, each counted once except integer endpoints shared by two. At most five internal j divide K. Two such divisors distance h apart require their product divided by h to be ≤K, so h≥3. Equality h=3 can occur just once because K must then equal their product divided by three (twice that value exceeds K). Six divisors would require span ≥3+4·4=19, exceeding the available 18. Thus at most 19 intervals are obstructed.

### ONE-157 · A coprime construction

Write w for the number of distinct prime factors of K. Every interval of G consecutive integers contains a number coprime to K, with G=60 for w≤7 and G≤√K/10 for w≥8. Here are the details. For w≤7 use 60 sites, for 8 or 9 use 240. In order of P=gcd(30,K) equal to 1,2,3,5,6,10,15,30 the survivor counts after sieving by P are

    60 30 40 48 20 24 32 16
    240 120 160 192 80 96 128 64

and upper bounds on further deletions are

    34 17 31 31 15 15 28 13
    139 69 132 132 65 65 124 60.

Sum ceil(G/p) for the first 7 or 9 minus ω(P) primes p≥7, replacing p by 2p when P is even since only odd multiples survive. At eight primes K≥9699690. From ten primes onward take G=ceil(2^w K/φ(K)), sufficient by inclusion-exclusion. At the first ten primes K=6469693230 this is below √K/10, and the unrounded bound plus one grows by a factor at most 2p/(p−1)<√p per additional prime. Increasing factors only improves the comparison.

With λ=K/M, choose an integer B and take n the largest coprime to K through min(M,(K+M)/B). Put m=Bn−K, so m,n are coprime and

    m > min(M,BM−K)−BG.

We need m≥Bd+e and n≥T with d=floor(T/2), e=T−2d. Then the interval [1/n,B/m] from ONE-144 supplies the match. Here T=min(floor(M/2),ceil(H/K)) for M>4000.

For 1≤λ≤9/4 take B=3. Since G≤M/65 for λ≤28, n≥2M/3−G>T. Up to λ=2 we have m/M>1−3/65>3/4. Above two, 3−λ−3/65 exceeds 3/(2λ) by at least 0.03 throughout (check both endpoints by concavity). This covers rounding since Bd+e≤B T/2. For 9/4<λ<28 take B=floor(λ)+2. We have n≥(λ+1)M/B−G>T. Also m/M>1−B/65. This exceeds B/(2λ) by more than 0.016. For B=4 use λ≥9/4, for B=5 through 29 check the endpoints of 1−B/65−B/[2(B−2)] by concavity. The margin exceeds B/(2M).

In the remaining case of ONE-156, λ≥28 and a through a+3 divide K. Thus K≥a(a+1)(a+2)(a+3)/6 by the least common multiple (or expand the third difference of 1/a). Choose B=a+1. Since a≥29 and M>K/a, for w≤7 we have BG/M<360/[(a+2)(a+3)] times a, below 0.37. For w≥8 use BG/M<a(a+1)/(10√K)<0.25. Hence m>0.63M. Since a≤λ M/(M−2)+1, n≥K/B>0.9M>T. Also T≤H/K+1, and T≥5 gives λ<(M−1)/4. In this case the stronger M>K/a≥(a+1)(a+2)(a+3)/6 gives B/(2M)<0.004. Thus BT/(2M)≤B/(2λ)+B/(2M)<0.55, as required.

### ONE-158 · Finite remainder and failed shortcuts

Run the following offline with a C++17 compiler and Python 3.8 or later.

    g++ -O3 -std=c++17 center_bound.cpp -o center_bound
    ./center_bound > center_bound.txt 2> center_count.txt
    python3 -B center_exceptions.py

For M≤100 the cases through 6M are covered by ONE-151. For 4≤M≤4000 the C++ loop checks the remaining K from M through floor((H−1)/3), truncating at 30M when M≥1000. It uses T=ceil(H/K) for M≤100 and the smaller bound in ONE-157 thereafter. Cases T<4 need no construction. It tries Bn−m and consecutive denominators within the same edge interval at order d (with strict outer endpoint required for odd T). These are direct integer sufficient conditions for centered witnesses. This supplementary finite proof has no native resolution-range search operation. Its largest products fit signed 32-bit arithmetic under these loop bounds.

Of 327829159 trials, 58 had neither quick certificate (center_count.txt, center_bound.txt). For instance M=145,K=330 gives T=64 but the true maximum is 61. center_exceptions.txt records M,K,T,L,m,n,x,y,p,q for each of the 58. Each compares the entire graph, the centered maximum and a SAMcalc floor_sum replay. All agree, closing the remaining cases. The individual sufficient lower bound T therefore cannot itself be used as the answer. The graph gives the answer and the equality in ONE-154 reduces the next search to centered pairs.

## ONE-159 · Two rational searches per pair, no tick loop

For a pair x/m>y/n with nx−my=1 the first positive failure P is the least denominator in (Ky/n,Kx/m]. The first negative distance Q uses (−Kx/m,−Ky/n]. This is the same half-open crossing rule as ONE-136. At first failure a floor difference of one suffices. P,Q≤ceil(mn/K) because the scaled separation then reaches one, and mn≥2 for any nontrivial pair. For K≥mn the first tick can have a larger floor difference, but still strictly below K by grid injectivity away from zero and the separation 1/(mn) (for the pairs m>n≥2 used here it is at most ceil(K/6)). In that case L for the pair is one.

centered_solver.py first() subtracts the lower integer part and starts between columns 0/1 and 1/0. If the mediant belongs to the interval its denominator is minimal by unimodularity. Otherwise replace the lower column by itself plus k times the upper, or vice versa, choosing the largest k still outside on that side. For lower endpoint L/n and columns a/b,c/d the lower jump is floor((Lb−na)/(nc−Ld)). For upper U/m the upper jump is floor((mc−Ud−1)/(Ub−ma)). SAMcalc floor_div computes these exact jumps. Directions alternate and denominators grow at least as fast as the Fibonacci recurrence after the initial integer step. Thus the search takes O(log M) arithmetic operations per pair, with no sampling loop. ONE-154 gives O(M² log M) overall. Prune by the best length so far, using n for the smaller period and 2 floor((mn−1)/K)+1 for the separation bound. verify() replays the winning interval and both adjacent failures by floor_sum.

python3 -B centered_solver.py agrees with all 4623 cases in fine.txt. At M=1000,K=2400 the maximum 494 occurs with rates 7/988 and 6/847, P=247,Q=248. The solver tested 30733 pairs after pruning. At K=937993 it needed 602 pairs to certify that two readings suffice (centered_solver.txt). ONE-146 gives the direct alternative for that specific question.

## ONE-160 · A shortcut misses an interior gap

One might keep only intervals incident to an integer after putting them inside a gap of the appropriate order. edge_scan.py tests the corresponding construction K=Bn−cm with nonnegative c. It gives length floor(m/B)+ceil(m/B) when c>0 and ceil(m/B) when c=0. For c>0 multiples through m/B remain below or on the first integer in the scaled interval, with the boundary available to one orientation. For c=0 one sign is lost at the first tick. Searching both grid orders covers reflection, and B≤m suffices for nontrivial scores.

Of the 4623 comparisons exactly one missed (edge_scan.txt). At M=22,K=52 it gives eight. Nine matches occur instead with consecutive grids 22,21. Subtract two from the two forward scaled unit rates to see 4/11 and 10/21 between 1/3 and 1/2. This interior gap matters at finite resolution. The next result bounds when it can matter.

## ONE-161 · A law of drops and plateaus

Let λ=K/M≥1, b=floor(λ)+1. Uniformly for M≥2,

    L = M F(λ) + Oε(M^ε)    for every ε>0,
    F(λ) = max(2(1−λ/b), 2/(b+1)).

From each integer λ=b−1 the leading coefficient drops linearly to λ=b−1+1/(b+1), then stays flat all the way to the next integer. At that integer the pieces join. Extra bins can make a large difference near the start of a drop and very little across an entire plateau.

**Proof of the upper bound.** Use the maximizing pair of ONE-154 for L≥2, put h=min(P,Q), k=max(P,Q), D=k−1. L=D+h≤2D+1. One orientation matches out through D, so the scaled interval of width K/(mn) lies in a closed Farey gap through order D. Translate by an integer. At an edge, reflecting as necessary, write the endpoints c/n,B/m with 0≤c/n<B/m≤1/D and K=Bn−cm.

If c=0, h=1 gives L≤M/ceil(λ)+1. This is at most MF+1 since for nonintegral λ we have 1/b≤2/(b+1), and at integer λ we have 1/λ≤2/(λ+1). Otherwise B≥b and L≤2m/B+1. At B=b use m≤bM−K and for B≥b+1 use m≤M. Both give L≤MF+1.

For an interior gap let its denominators be j≤l. Then j+l>D and jl≤M/λ. If j≥3, (j−3)(l−3)≥0 gives L≤2M/(3λ)+5. For j=2 the nearer endpoint either equals the half-integer, in which case h≤2 and L≤M/(2λ)+3, or is distant at least 1/(2M) from it. In the latter case

    λ/M + 1/(2M) ≤ 1/(2l),    L≤2l+3.

Thus all interior cases have L≤2M/(2λ+1)+5≤MF+5.

**Lower bound.** For each B=b,b+1 take n largest coprime to K through N=min(M,floor((K+M)/B)). Set m=Bn−K. If m≥B this gives the simultaneous-zero pair with interval [1/n,B/m]. The two orientations attain

    floor(m/B)+ceil(m/B).

Indeed n=(K+m)/B≥2m/B, and the next integer is met at the upper endpoint before any further common tick. For m<B use the baseline one. The winning ideal real choice of B would give MF with n=min(M,(K+M)/B). Rounding and backing up to the nearest coprime cost at most 2G+1 ticks, with G the maximal distance between successive integers coprime to K. As in ONE-143, G≤4^ω(K). For K≤M² this is Oε(M^ε) since K≥ω(K)!. For larger K, L=1 and MF is bounded. This yields the formula.

## ONE-162 · When just two gcd searches give the exact maximum

Retain the better length from B=b,b+1 with c=1. The candidates are maximal within these two classes because the score increases weakly with n. For an edge with c>0 the bound D≤m/B gives precisely the score upper bound after rounding. If D=m/B exactly then one sign fails at D, giving L≤2D. Every remaining possibility is at most

    U = max( floor(M/ceil λ)+1, floor(M/b)+1,
             floor(((b+1)M−K)/(b+1))+1, floor(2M/(b+2))+1,
             floor(2M²/(2K+M))+5 ).

The first and last bounds are from ONE-161. The middle three cover c≥2 at B=b and b+1 (use m≤(BM−K)/2), then all B≥b+2. Hence whenever the trial length reaches U it is exact. At K=M or M+1 use ONE-134.

For every fixed ε>0 this shortcut works for all sufficiently large M throughout M≤K≤M^(3/2−ε). Here is a quantitative reason. Except λ=1, every leading coefficient in U falls below F by at least 1/(b+1)². For the third compare (1+b−λ)/(b+1) to the two pieces of F at their junction, where the difference is smallest. For the last, b≥3 gives the bound from 2/(b+1)−2/(2b−1). At b=2 compare on both sides of λ=4/3, with minimum difference 2/3−6/11. For the first use ceil λ=b off integers and F=2/b at the integer b−1. The other two follow directly. Thus MF exceeds U by at least M/(b+1)²−5. This dominates the subpolynomial coprime loss uniformly in the stated range.

**ONE-163 · Exact examples.** python3 -B plateau.py checks the shortcut against centered_solver.verify at every K=M through 6M for M=25,50,100,200. Respectively 28/126, 209/251, 460/501 and 992/1001 cases finish without the general search, including diagonal cases. All returned maxima agree. plateau.txt also gives trillion-scale witnesses checked by floor_sum. At M=10¹²,

| K | Maximum shared length L |
|---:|---:|
| 1100000000000 | 899999999994 |
| 1250000000000 | 749999999998 |
| 1500000000000 | 666666666666 |
| 1750000000000 | 666666666659 |
| 1999900000000 | 666666666659 |
| 10000000000000000 | 199979999 |

The third and fourth rows differ by seven ticks despite adding 250 billion bins. All deadlines are L+1. These claims concern exact deterministic, equally spaced phase labels.

## ONE-164 · Which plateaus have unbounded timing corrections?

Keep a reduced rational bin-to-modulus ratio u/v≥1, set K=uz,M=vz, and let z grow through the positive integers. Define the correction E(z)=MF(u/v)−L. In the descending segment including its junction with a plateau the correction is eventually periodic. In the open plateau reduce

    (u+v)/(b+1) = a/r,    b=floor(u/v)+1.

Then **E is eventually periodic precisely for r=1 or for r=2 with u odd**. In every other case E has a bounded subsequence and is at least a positive constant times log z on another subsequence. Thus even the fixed ratio 3/2 has no bounded rounding correction.

By ONE-162 the winning branch eventually has B=b on a strict descent and B=b+1 on a strict plateau since the leading scores differ linearly there. At the junction compare both. For the descent put a=v,r=1. The ideal upper endpoint for n in either branch is az/r. Determine how far we must back up by finding the first positive integer δ such that

    δ ≡ az mod r,   n=(az−δ)/r,   gcd(n,uz)=1.

The value zero is unavailable for z>r since it implies r divides z and z/r divides n. The resulting correction differs from 2δ/r by less than one by the floor and ceiling formula. For fixed δ this admissibility is periodic after n becomes positive. Any common prime of n and z divides δ. Thus only primes dividing uδ need to be checked and the modulus r times their product suffices. The rounding itself has period dividing rB for fixed δ, since m/B=n−uz/B. Therefore a bounded winning δ gives eventual periodicity even at the junction, since a competing branch can then win only with bounded δ as well. At u=v=1 use the constant correction of ONE-134.

For r=1 choose δ equal to the product of primes dividing u but not z. This works since gcd(a,u)=1 (on the plateau a divides u+v). For r=2 and odd u, take the same odd product for odd z. At even z write n=a(z/2)−j and take j the product of primes dividing 2u but not z/2. Here a is odd and coprime to u, so this also works. For any r a bounded subsequence comes from z divisible by r²u and n=az/r−1. Then n is coprime to z/r and to ru.

For r≥3 let P be the lcm of integers 2 through D coprime to r. Choose z a multiple of P with az≡−1 modulo r. Then any candidate δ≤D must differ from one and be coprime to r. Such a δ divides z, so n and z have a common factor. For r=2 with u even use P from the odd integers and arrange az≡1 modulo four. Now δ=1 makes n even and all larger odd candidates through D fail as before. In both cases one can take P≤z≤2 max(r,4)P by a single linear congruence. The log of P is O(D). Indeed lcm through 2s divides the product of lcm through s and the central binomial coefficient of order 2s, by considering each newly reached prime power in (s,2s] in the factorial valuations. The coefficient is at most 4^s. Iterating at dyadic arguments and rounding D up gives the asserted bound. This supplies the logarithmic subsequence.

**ONE-165 · Constructions.** python3 -B rational_plateau.py (Python 3.9+ for math.lcm) checks seven ratios for z=2000 through 2999 with certified searches and SAMcalc replay, and forces D=16,64,256 at 3/2 and 22/5 (rational_plateau.txt). At 3/2 the observed corrections in that thousand-scale interval range from 2/3 to 46/3. At the forced D=256 they reach 514/3. At 22/5 the latter correction is 263.

## ONE-166 · Unbounded corrections still have all finite moments

For z uniform from 1 through N (omitting M<2) at fixed reduced u/v, E(z) converges in distribution as N grows, with convergence of every positive absolute moment. Each point mass is rational and computable by a finite periodic count. This gives a statistical prediction without a prior on the clock's starting phase. The randomness here concerns the scale z alone.

For a winning branch away from junctions, fixed bounded δ has a periodic first-occurrence test by excluding all earlier candidates as in ONE-164. At a junction the bounded winning offset gives periodicity directly. For a uniform tail bound, take z sufficiently large that δ=0 is excluded. If δ>D, the candidate n=1 implies az−r>D. The positive candidates with 1≤az−rn≤D contain at least floor(D/r) consecutive integers. Among them it suffices to avoid primes dividing u and primes ≤D dividing z. By ONE-143, failure requires at least

    k = floor(log base 4 of floor(D/r)) − ω(u)

distinct primes ≤D dividing z, for D large. For each set of k primes the proportion of z≤N divisible by their product is at most the reciprocal product. Thus the probability is at most

    (sum over primes p≤D of 1/p)^k / k!.

The prime sum is O(log log D) directly. The product of primes in (s,2s] divides the central binomial coefficient, giving at most s log(4)/log(s) such primes for s>1. Sum reciprocal bounds over dyadic blocks. Since k grows proportionally to log D, the factorial gives a tail smaller than every inverse power of D uniformly in N. Finite initial scales can be absorbed by increasing D. This gives tightness and moment convergence by truncation. A point mass of fixed E only needs bounded δ because the rounding error is below one. Its eventual periodic density is rational.

## ONE-167 · A probability law at three bins per two sites

Take K=3z, M=2z, z uniform through a growing bound. For all sufficiently large scales, L=2(n−z) where n is the largest integer coprime to 3z through 5z/3. Thus E=4z/3−L=2δ/3 exactly, where δ=5z−3n. The limiting probabilities begin as follows.

| δ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| probability | 2/9 | 1/9 | 2/9 | 1/18 | 2/15 | 1/18 | 1/21 | 1/90 | 1/18 | 0 |

For exact probabilities, first separate z modulo nine into nine equally likely classes. Candidate d is possible if 5z−d is divisible by three and not nine. Its other requirement is that none of the prime divisors of d other than three divide z. By simultaneous congruences these finitely many divisibility events are independent of one another and of the residue class, with probabilities 1/p. To compute the chance of still having no answer through d, every eligible candidate set of primes must contain at least one dividing z. An empty set kills the surviving probability. A singleton forces that prime, deleting all sets containing it. Otherwise branch on a frequent prime, deleting sets on a hit and deleting only that prime on a miss. Cache sorted families of sets. Consecutive differences of survival probabilities give the masses.

python3 -B scale_law.py retains 82 nonzero masses through d=360 plus one tail of probability about 1.66861209·10⁻⁵¹ in scale_law.json. A direct enumeration of the 6930 residues through d=12 agrees exactly (scale_law.txt). The solver uses Python rational arithmetic for this finite combinatorial law. The native menu supports entropy of the resulting rational distribution.

## ONE-168 · Mean and information to high precision

The limiting correction has **mean 2.8932487571111898472122332496053580678481746860871 ticks** to the digits shown. Its entropy lies between

    2.1457338467715061770635288126263257490432741661918
    2.1457338467715061770635288126263257490432741661936

in nats. This is the entropy of the discrepancy at the fixed 3/2 resolution ratio across integer scales. It is also the information about scale in this deterministic discrepancy when the scale is sampled uniformly and the bound tends to infinity. Convergence of entropy follows from ONE-166 since the corrections live on a fixed fractional lattice and the tails are uniformly summable against logarithmic weights.

The native request scale360.json used GEN5_ENTROPY at 256 bits. ONE_SCALE360 returned COMPLETED with CERTIFIED_ENTROPY in NATS. No control_outcome was returned. The 83 inputs are compared in order with the returned exact weighted logarithms by python3 -B tail_bound.py. See scale360.submitted.json, scale360.return.json at returned.result.output and tail_bound.txt. The truncated random variable has all larger d combined into one atom. The following estimate bounds what that operation omits.

For x≥512 put D=floor(exp x). In ONE-166 one may use k≥0.71x because r=3 and ω(u)=1. The dyadic prime sum bound is at most 1/2+2(1+log(x/log 2)), less than 16 at x=512 and growing more slowly than proportionally thereafter. Using k!≥(k/e)^k by integrating log, the tail is at most (1/8)^k≤exp(−4x/3). For Q=Pr(δ>360), the entropy correction is the mass Q times the conditional tail entropy. Comparison with probabilities proportional to 1/d² for d>360 gives an upper bound 2 E[log δ on δ>360], where the expectation includes the tail mass. This follows by concavity of log applied to the ratio of comparison probabilities to true probabilities, using that the normalizing sum is below one. The bound is at most 1024Q+2 times the integral of exp(−4x/3) from 512 to infinity, hence below 1024Q+10⁻²⁰⁰.

For the mean, exact counting through d=3000 gives 495 positive masses and a remaining probability below 10⁻⁴¹². The omitted first moment of δ is at most exp(512) times that probability plus the integral of exp(−x/3) from 512 to infinity, below 10⁻⁷⁰. tail_bound.txt also contains support sizes and exact tails at 1000 and 2000 (192 and 353 masses, tails about 1.20·10⁻¹³⁹ and 8.58·10⁻²⁸⁸).

ONE-168a. Both ordinary and full native show previews stopped at 12000 characters. The complete JSON at the path printed by the command supplied the retained return. Reproduce offline with the retained file, or submit the same input with a fresh key on a live service. Neither preview supplies the numerical certificate by itself.

## ONE-169 · A universal search law for irrational ratios

Take any fixed irrational λ>1, K=floor(λM), and M uniform from 2 through X. Let b=floor λ+1. For all sufficiently large M the winning search of ONE-162 is B=b in the drop, B=b+1 on the plateau. Write N=M in the first case and N=floor((M+K)/B) in the second. The number of failed gcd tests

    J = min { j≥0 : gcd(K,N−j)=1 }

has the **same limiting distribution for every such λ**, with convergence of all positive absolute moments. The law is a random sieve. Independently at each prime p activate a forbidden residue with probability 1/p, choosing its value uniformly modulo p. J is the first nonnegative integer avoiding every active residue. In particular Pr(J=0) tends to the product of 1−1/p² over primes, namely 6/π². The actual number of gcd tests in the winning search is J+1.

For finitely many primes, M and K are jointly uniform in the limit modulo each fixed modulus l. Indeed along a fixed M residue, the fractional parts of λM/l are uniformly distributed by irrational rotation. An elementary argument uses the pigeonhole principle to find reduced a/q with arbitrarily large q and |λ−a/q|≤1/q². Partition into blocks of length q. Each block is within 1/q of a translated equally spaced grid pointwise, so interval frequencies differ from length by O(1/q), with an incomplete block negligible as X grows. On the plateau the pair (N,K) is still jointly uniform, with s=(M+K) mod B also independent and uniform. Work modulo Bl, using M=BN+s−K. Simultaneous congruences give the stated prime law and retain any desired finite extra residues such as K modulo B.

### ONE-170 · Large common divisors and moment control

A finite residue limit by itself need not control a search of unbounded length. To handle the omitted primes, take M in [Y,2Y) and consider offsets 0≤j<D with D≤N/2 throughout the block. The fractions K/(N−j) lie in an interval of width Oλ(D/Y) about an irrational number, λ on the drop and Bλ/(1+λ) on the plateau. When gcd(K,N−j)>P their reduced denominators are Oλ(Y/P). In a dyadic denominator group [V,2V), distinct fractions are separated by at least 1/(4V²). Set aside one fraction of smallest denominator across all groups. If any other occurs in a group, comparing it to that first fraction shows 1≤Oλ(DV²/Y). Thus at most Oλ(DV²/Y) other fractions occur in that group. Each has Oλ(Y/V) possible multiples in the block, and each multiple determines M and j because K is strictly increasing. Summing the geometric series bounds the proportion of scales with any other such hit by Oλ(D/P). For fixed D, even the smallest denominator goes to infinity by irrationality, so its contribution vanishes too. This gives the limiting law by sending P to infinity. The limiting random sieve itself has a convergent large-prime union bound D times the sum of p⁻².

For moments take P=D^a with a an arbitrarily large fixed exponent. The exceptional fraction can remove only one candidate per M. If the count w of primes ≤P dividing K is at most floor((log₂ D)/4), inclusion-exclusion leaves at least D·2^(−w)−2^w>1 candidates for large D. The probability of a larger w is smaller than every inverse power of D by the same factorial bound as ONE-166. Indeed the K values are distinct and Oλ(Y), so counting multiples through their upper bound costs only a constant factor. The failure probability is therefore Oλ(D^(1−a)) plus this factorial tail. If D exceeds half the minimum N in a block, J<D deterministically for sufficiently large blocks by the subpolynomial gap bound ONE-143. Summing over dyadic blocks (or bounding a partial block by a full one) gives uniform moment control. This argument requires no approximation-rate assumption on λ.

### ONE-171 · Translating search cost to lost ticks

Define E=M F(K/M)−L using the realized ratio, and g(0)=0, g(h)=1−2h/B for 1≤h<B. Since m/B=N−J−K/B,

    E = 2J + g(K mod B)                      on a drop,
    E = 2J + g(K mod B) + 2s/B                on a plateau.

These identities hold eventually because the two leading branches are strictly separated at fixed irrational λ. Although J and K mod B may be dependent, the latter is uniform and g averages to zero. Thus the asymptotic mean correction is 2 E[J] on every drop, with an extra (B−1)/B on each plateau. This is the cost of rounding the upper endpoint before searching for a coprime neighbor.

## ONE-172 · Computing the universal probabilities in ternary intervals

For Pr(J≥d), begin with all d positions uncovered. For every prime p<d, multiply the weight of keeping the current mask by p(p−1) and add weight one for each choice of a residue to erase, always relative to the incoming weight. Divide by p² per prime. Merge equal masks. Among the r positions still uncovered, each prime p≥d can cover at most one. By inclusion-exclusion the conditional probability of complete coverage is

    sum over k=0..r of (−1)^k binom(r,k) product over p≥d of (1−k/p²).

The products are evaluated without a large prime cutoff. For p≥32 use the formal identity

    1−kx = product over j≥1 of (1−x^j)^a_j,
    j a_j = k^j − sum over proper divisors i of j of i a_i.

Indeed k^j counts words by their least cyclic period and each period-j orbit has j elements. Taking formal logarithms gives the identity. The product through j=28 at x=p⁻², multiplied over these primes, is computed via inverse powers of ζ(2j) after removing the primes below 32. Omitted terms lower the product. Their total absolute log cost is at most

    2(k/32²)^29 (1+32/57),

by summing the geometric log tail with k/32²≤1/2 and bounding the sum of n⁻⁵⁸ by the initial term plus an integral. This also bounds the absolute product error. The finite remaining primes between d and 32 are inserted directly.

For completeness the even sums used here follow from ordinary trigonometry. The finite product sin(πx)/(q sin(πx/q)) for odd q factors as the product over h=1 through (q−1)/2 of 1−sin²(πx/q)/sin²(πh/q), by its roots as a polynomial in sin²(πx/q) and its value at zero. Taking q to infinity gives the product of 1−x²/h², with terms bounded by a constant times 1/h² on compact neighborhoods of zero using sin(πh/q)≥2h/q. Logarithmic differentiation there gives πx cot(πx)=1−2 sum ζ(2j)x^(2j). The derivative can equally be taken after the limit by the uniformly convergent log series. Equating coefficients in x f'=f−f²−π²x² gives ζ(2)=π²/6 and ζ(2j)=2 sum ζ(2i)ζ(2j−2i)/(2j+1) for i=1 through j−1. Euler products here follow by multiplying absolutely convergent geometric series and unique prime decomposition.

Run python3 -B universal.py (Python 3.10+). It uses SAMcalc native_pi and TernaryBall at 220 trits. Python handles the mask recurrence and integer combinatorics. universal.txt contains d, number of masks, lower and upper bounds on Pr(J≥d), and lower and upper bounds on their partial sum. Divide the last four integers by 10³⁰. In particular Pr(J≥2) is between 0.106779895231191413252978134031 and 0.106779895231191413252978134032. The first 20 tails sum to between 0.574772878891587184611562443264 and 0.574772878891587184611562443265. This is a partial expectation.

## ONE-173 · Mean failed searches to fifteen decimal places

The limiting number of failed gcd tests on the winning branch satisfies

    0.574772909277031898381 ≤ E[J] ≤ 0.574772909277032303987.

Condition on the prime two. If it is inactive the same problem remains with only odd primes. If active, the available positions are either all even or all odd. On dividing their spacing by two each odd prime still forbids a uniform residue when active. Therefore with Jₒ denoting the odd-prime version,

    E[J] = (3/2) E[Jₒ] + 1/4.

This accelerates the tail calculation. Run python3 -B odd_tail.py then python3 -B guard_mean.py. odd_tail.txt has the same columns as universal.txt with odd-prime probabilities and the transformed partial expectation through d=23. guard_mean.txt gives the interval above with endpoints multiplied by 10²¹. For d=24,27 it bounds the odd tail from above by forcing prime three active, averaging over the three initial masks, then applying the same exact sieve and Euler formula. The resulting two intervals have endpoints multiplied by 10³¹. Their upper ends bound d=24 through 26 and 27 through 255 respectively by monotonicity.

### ONE-174 · Bounding every remaining term

To bound Pr(Jₒ≥d) at d=256 and 4096, one can include prime two and force activity at the first six primes. This can only increase coverage. By simultaneous congruences the surviving mask is a translate of the sites coprime to 30030. Keep just r survivors, where r is the minimum count in d consecutive sites over all translates (45 and 780 respectively). A further prime p covers at most cₚ of them, where cₚ is the maximum survivor count in ceil(d/p) consecutive sites, since progression step p is a unit modulo 30030. Its number of hits Xₚ on the selected sites has mean r/p². Conditional on the mask these variables are independent.

For t>1 convexity gives E[t^Xₚ]≤1+r(t^cₚ−1)/(cₚ p²). Multiply these factors for primes above 13 below P=min(d,1999), and divide by t^r since coverage requires at least r hits. For remaining primes replace cₚ by the bound c from the progression length ceil(d/P). Bound their product by 3 raised to the ceiling of r(t^c−1)/[c(P−1)] using 1+x≤exp x, e<3 and the integral tail of reciprocal squares. guard_mean.py checks these rational bounds at t=15 and t=2 respectively. They are below 10⁻²⁵ and 10⁻¹²³. Use them through d=4095 and d<exp(160) respectively.

For x=log d≥160 the chance of at least k=ceil(1.25x) active primes through d is at most (eS/k)^k, S≤1/2+2(1+log(x/log 2)) as in ONE-168. At 160 the base is below 0.19 and decreases, so this term is below d⁻². Otherwise inclusion-exclusion leaves at least d/(k+1)−2^k≥d^0.9 sites (use pᵢ≥i+1 for the ith active prime). Each larger prime can strike at most one. For r such sites a union bound over assignments of distinct larger primes gives at most (sum over p>d of 1/p²)^r≤d^(−r). Thus the remaining tail from exp(160) is bounded by summing 2/d². Together with the two preceding ranges and the factor 3/2, the entire contribution from d≥256 is below 10⁻²¹.

ONE-174a. The floating orientation search sieve_tail.py suggested the two parameters. Its first guard comparing a large power to 10²⁶⁰ itself overflowed at d=1024. The corrected logarithmic guard produced sieve_tail.txt, listing log estimates, tilt and sieve size. Only the exact rational bounds above enter the interval. The helper cells() enumerates translates and supplies the integer r,cₚ.

## ONE-175 · Five irrational sweeps

python3 -B irrational.py uses SAMcalc isqrt_floor on rM² to generate K=floor(√r M), M=2 through 1000001. The mean failed tests for r=2,3,5,10,13 were respectively 0.574764, 0.574838, 0.574717, 0.574741 and 0.574643. irrational.txt retains the full frequencies. The formal branch correction means were 1.8161863, 1.8163463, 1.149431, 1.149482 and 1.949283 rounded to the displayed precision. These means use the asymptotic branch formula even at small M. At multiples of 10000 up to 1000000 the exact fast() result agreed for all five ratios. The interval in ONE-173 comes from the calculation of the limiting law, independently of the finite sweeps.

## ONE-176 · Vanishing relative changes can switch the limiting law

Fix rational u/v>1, reduced, and let K=floor(uM/v) ± floor(M^α) with any fixed 0<α<1, using one sign consistently. For uniform M from 2 through X ignore finite scales with K<M. The limiting law of the winning search offset J and all its positive absolute moments are those of the irrational case ONE-169. Use the branch on the side approached, and always subtract the plateau law at the **realized** ratio K/M to form the correction. Thus at 4/3 the mean correction increases by 2/3 of a tick on passing from the lower to the upper approach. At 2 it decreases by 2/3. Exactly at 2 its limiting mean is three ticks by ONE-177. Relative bin density alone misses these effects.

For the proof, put l=floor(M^α). Pairs M,K are asymptotically uniform modulo every fixed modulus q. First fix M modulo vq. In the intervals where l is constant, K modulo q then depends only on l modulo q. Each residue of M has count equal to the interval length divided by vq with error at most one. The interval lengths before integer rounding are successive differences of l^(1/α), increasing and of maximum order X^(1−α). Grouping consecutive q such lengths, the total imbalance is bounded by a constant times the maximum length by telescoping. Rounding costs O(X^α). Thus ordinary fixed-prime tests transfer. The dominant branch eventually wins even at the junction, since the leading score difference is of order M^α or larger, beating the subpolynomial bound.

To remove large primes on Y≤M<2Y, write h=uM mod v and s=M+K mod B on a plateau. A common prime of K and N−j divides

    ±v l−h+u j                 on a drop,
    ±v l−h+u(s+Bj)             on a plateau.

For D≤Y^(α/2) and j<D these integers are nonzero for sufficiently large Y and of size O(Y^α). Fix h,s and j. For p>P large and excluding the fixed prime factors of uvB, divisibility leaves O(Y^α/p+1) possible values of l. For each such l the condition p dividing K leaves O(Y^(1−α)/p+1) values of M, by arithmetic progression within a block and the fixed M residue modulo v. Summing the products over p through O(Y^α), then dividing by Y, gives a union bound for D candidates of

    O(D/P + D log(Y) [Y^(−α)+Y^(α−1)]).

This tends to zero for fixed D after sending P to infinity. To control any moment choose P=D^a with a sufficiently large and restrict to D≤Y^η with η sufficiently small for that moment. The remaining D are covered by the deterministic subpolynomial gap bound. The small prime argument in ONE-170 still applies because each K has bounded multiplicity (a change of uM/v dominates the variation of M^α on large blocks). This gives the stated convergence.

## ONE-177 · Adding a single bin at integer ratios

For every fixed k≥2 and sufficiently large M, at K=kM let j be the least positive integer with gcd(M−j,kM)=1. Put R(x)=floor(x/(k+1))+ceil(x/(k+1)). The two exact answers are

    L(kM)   = R(M)−2j,
    L(kM+1) = R(M−1).

Both follow from the strict winning B=k+1 branch of ONE-162. The extra bin makes the top n=M coprime. Since R(M)−R(M−1) is either zero or one, **adding one bin always delays guaranteed certainty** in this family. At k=2, j=1 for even M and 2 for odd M. The residual 2M/3−R(M) averages zero by residues modulo three, giving mean correction three.

## ONE-178 · A single optimal setting between two equal delays

Suppose z≡4 modulo six, M=2z and z sufficiently large. In the neighborhood of K=3z the B=3 plateau branch wins. At exactly K=3z write J for the distance back from (5z−2)/3 to the first integer coprime to 3z. Then

    L(3z−1) = L(3z+1) = (4z−1)/3,
    L(3z±1)−L(3z) = 2J+1 ≡ 3 mod 4.

Indeed at the lower neighbor n=(5z−2)/3 is coprime to 3z−1 because 5(3z−1)−9n=1. At the upper neighbor n=(5z+1)/3 is coprime to 3z+1 since the corresponding difference is two and 3z+1 is odd. The two m values are 2z−1 and 2z. Both scores equal (4z−1)/3. At the middle, n=(5z−2)/3−J must be odd, so J is odd. Now m=2z−2−3J is divisible by three, giving the formula.

The construction of ONE-164 at u/v=3/2 forces z even and 5z≡−1 mod 3, precisely the required class. It gives δ=2+3J>D at scales with log z=O(D). Thus the one-bin penalty is unbounded, at least logarithmic along a subsequence.

## ONE-179 · Numerical cases and both approaches

Run python3 -B notch.py. At z=320320 the three common lengths are 427093,427082,427093. The three constructions D=16,64,256 in notch.txt give penalties 11,47,171. For z=6004 through 65998 in steps of six the penalties 3,7,11,15,19,23,27 occur 5333,3638,912,95,20,1,1 times. The integer-ratio examples k=2,3,6,30,210 at M=1000000011 all increase, by 3,2,4,4,4 respectively.

Run python3 -B detune.py for M=1000000 through 1999999 with u/v=4/3,2,3/2, both signs and exponents 1/2 and 1/3. SAMcalc isqrt_floor and icbrt_floor set the offsets. detune.txt columns are u,v,sign,root operation,b,B,number of immediate successes,sum of J,sum of corrections multiplied by B,mean correction and exact checks. The 100 multiples of 10000 in each sweep agreed with fast(). At 4/3 the square-root approach gave mean corrections 1.149406 from below and 1.816598 from above to six decimal places. At 2 these were 1.812240 and 1.151458. The cube-root sweep below 2 gave a lower mean J of 0.540895, illustrating finite-scale dependence on the tuning rule.

## ONE-180 · How rarely can clocks disagree?

Take **one trillion** as both the number K of bins and the modulus bound M. After **ten trillion** consecutive readings the entire infinite label stream can still be recovered with up to **3538322 arbitrary wrong labels**. This budget is exact. The nearest pair has the same physical rate. It disagrees once every 1413099 ticks because its two starting phases lie on slightly different grids.

Use the same normalized model, known time indices, no missing ticks, K≥M. Distance counts unequal labels, and we compare clocks only if their infinite streams differ. The sharp statement is ONE-185. First separate the rates.

**Unequal rates.** If the reduced rate periods p,q differ, each label occurs at most once per period by grid injectivity. A joint period W=lcm(p,q) therefore contains at most min(p,q) matches. Indeed each shared label fixes both time residues and so at most one joint time. This is at most W/2. For N≥W complete periods and any remainder give distance at least N/3. Writing N=lW+r, the lower bound lW/2+max(0,r−W/2) is smallest relative to N at r=W/2. For N<W the distance is at least N−M+1.

If the periods agree but the rates differ, on the same grid site equality requires the phase difference to be zero. On distinct grids the common period p is at most M/2 because both moduli are multiples of p. The nonconstant difference visits an equally spaced set of h≥2 points with h dividing p. At most one point per cycle is within strict circular distance 1/K of zero, since 2/K≤1/h. In either case there are no consecutive matches. In particular the unequal-rate lower bound for N≥M is

    min(N−M+1,N/3)

and the limiting distance fraction is at least one half.

## ONE-181 · Phase errors are distances along an integer line

Fix reduced rate t/p. A physical start x/(ap) has 1≤a≤B=floor(M/p), 0≤x<ap. Write g=gcd(K,p), A=K/g, P=p/g. Then the whole clock is indexed by a phase rank R:

    R=floor(Ax/a),    label(i)=floor((A t i+R)/P) mod K.

This follows by integer division inside the floor. Possible ranks are p repeats with stride A of the labels floor(Af) on fractions 0≤f<1 of denominators ≤B. Their circular circumference is KP=pA. Use d(A,B) for the least positive gap of the distinct scaled labels with both 0 and 1 included as phases for measuring the seam.

A rank difference h between zero and P makes the two floors differ exactly when the lower residual lies in the last h sites modulo P. Each such site occurs once per P ticks since At is a unit modulo P. For h between P and KP−P every label differs. For larger differences swap the roles around the circle. Thus distinct ranks always give different futures. Put c=min(P,d(A,B)). The minimum limiting distance fraction at this rate is c/P. The minimum over starts and **all** numerators of this period for N readings is exactly

    floor(N/P)c + max(0,N mod P − P + c).

Indeed each remainder can avoid at most P−c differences in the sense that it can contain at most P−c agreements. To attain the bound choose t with At≡1 mod P and gcd(t,p)=1. Such a lift exists by avoiding zero modulo primes of p absent from P via simultaneous congruences. Shift both starts together along the common orbit so the c mismatches come last. When c=P choose any distinct ranks. For p=1 and a single allowed grid point one would need a second start, but here M≥2 and K≥M supply distinct starts.

## ONE-182 · The closest two ranks by one quadratic

For A,B positive integers d(A,1)=A. For B≥2 put H=B(B−1). If A<H, d=1. Otherwise set

    q=floor(A/H), r=q+1, S=rB−floor(A/B), w=A mod B,
    j=nearest integer to S/(2r).

Then d=q if S≥r+1 and w≤j(S−rj), and d=q+1 otherwise. Consecutive grids with forward or reflected unit sites always attain the minimum.

For A≥H the separation of distinct fractions is at least 1/H, attained at 1/B,1/(B−1). Thus the possible minimum is q or q+1. To give floor difference q the cross determinant must be one since 2A/H≥q+1. For any such pair of denominators m,n, subtract qmn from A. The remaining floor difference must be zero. As in ONE-135 this occurs for some orientation just when

    A=r mn−a m−b n,    a,b≥0, a+b>0.

Here the subtracted result is nonnegative. If it is zero the representation exists directly. For a denominator one use the seam pair 0,1/m or 1−1/m,1, which obeys the same half-open integer test.

Put u=B−m,v=B−n and T=r(u+v)+a+b. Expanding gives

    A=rB²−TB+ruv+ua+vb.

The correction is at most the larger of f_T(u) and f_T(v) for f_T(i)=i(T−ri). It is also at most T²/(4r). We have S≤T<2rB since a≤rn,b≤rm and am+bn<rmn. The maximum over integers i of rB²−TB+f_T(i) decreases weakly for T≤2rB since a maximizing i is at most B. This gives w≤max f_S. Also A≤rB(B−1)−(B−1) by maximizing rmn−min(m,n), so S≥r+1.

For sufficiency take u=i,v=i+1 and a+b=S−r(2i+1). With both nonnegative and the sum positive the correction fills every integer from f_S(i) to f_S(i+1), by varying b. Stop at the first maximum. These grids exist since S≤rB and B≥2. Thus the quotient test is exact.

Finally if A<H take the first h≥2 with A<h(h−1). Write A=h(h−1)−l, where 1≤l<2(h−1). The forward difference on h,h−1 is 1−ceil(l/(h−1))+ceil(l/h), equal to one except at l=h. There the reflected difference 1−floor(l/(h−1))+floor(l/h) is one. This also covers A=1.

## ONE-183 · How large a grid makes a one-rank gap?

Define B₁(A) as the first B≥2 with d(A,B)=1. With t=ceil(√(8A)) it equals

    max( floor((1+√(1+2A))/2)+1, ceil((t+√(t²−8A))/4) ).

Indeed use r=2. The first term enforces 2B(B−1)>A. The integer maximum of i(S−2i) is floor(S²/8), so the second test reduces to 2B+floor(A/B)≥t. Since 4B>t under the first test this is exactly the upper-root inequality. At the first h with A<h(h−1) these tests also hold. In fact S≥h+2 and w≤h−1≤(h+2)²/8. Hence the root formula covers the transition into that range as well. In particular B₁=√(A/2)+O(A^(1/4)).

## ONE-184 · Direct rank check

Run python3 -B phase_gap.py. The SAMcalc operations are floor_div, ceil_div, isqrt_floor and isqrt_ceil. phase_gap.txt records 88560 comparisons with direct sorted sets, all 1≤B≤40 and 1≤A≤4B². At A=10¹² the first B is 707664. Sites 1/707664 and 1/707663 attain a gap of one. Decreasing the grid bound by one raises the minimum positive gap to two.

## ONE-185 · Sharp distance and earliest correction deadline

Take Z=M/√K and p* the largest positive integer coprime to K through floor(M/B₁(K)). Suppose

    p* ≥ 3 and p* ≥ 4Z/3.

Then the nearest distinct futures differ in a limiting fraction **1/p*** of their labels. For any N with N−M+1≥floor(N/p*), the minimum number of substitutions separating two different futures is exactly floor(N/p*). For K=M or K=M+1 the exact distance at **every** N is

    min(max(0,N−M+1), floor(N/p*)).

Thus at these two resolutions, to correct e arbitrary substitutions the exact first deadline is

    N = max(M+2e, (2e+1)p*).

For other K the same deadline is sufficient. Ordinary Hamming balls are disjoint precisely when the distance exceeds 2e. If it does not, split the differing coordinates into two sets of at most e to construct a record within both balls.

**Proof.** For g=1 and d=1 in ONE-181, p≤p* by definition, and p=p* is attainable with one mismatch per period. If d≥P then all labels differ. In the other cases p≤M/3 because B≤2 implies A≥BP and d≥P. Also

    d+1>A/[B(B−1)]>gP²/Z².

So d/P>√g d/(Z√(d+1))≥1/Z whenever g≥2 or d≥2. For N≥M we have N/P≥3, hence floor(N/P)≥3N/(4P). This gives distance at least 3N/(4Z)≥N/p*. Unequal rates are covered by ONE-180. For the two diagonal resolutions ONE-134 supplies distinct clocks with M−1 initial matches, so their distance is at most max(0,N−M+1) throughout. This supplies the other sharp upper bound.

The conditions hold eventually throughout M≤K≤M^(2−ε) for fixed ε>0 whenever the range is nonempty. Indeed the subpolynomial coprime gap and ONE-183 give p*∼√2 Z uniformly there. Thus the minimum long-run disagreement fraction is asymptotic to √(K/2)/M.

## ONE-186 · Hamming witnesses

Run python3 -B hamming.py. The equal-rate formula is also evaluated by a complete period scan at M=K=1000 and 1000000. At 1000 the sufficient condition fails, but this scan still gives 1/39 and distance 256 at N=10000 among equal rates. For M=K=10¹² we get p*=1413099. The triples (increment,start,modulus)

    (707664,781912106881,999999290736)
    (707663,781911001961,999997877637)

have exactly 7076645 mismatches in 10¹³ positions. They are placed at ticks congruent to p*−1, numbering ticks from zero. The lifted integer floors differ by zero or one, so two SAMcalc floor_sum calls suffice to count every discrepancy. hamming.txt includes two further trillion-bound resolutions. M=351 is the first diagonal bound passing the displayed sufficient condition, with p*=25.

## ONE-187 · Recover the clock even when readings lie

The decoder returns a physical clock for the unique surviving future when one exists under a distance guarantee. Outside uniqueness it can return several candidates and need not list every clock. For the short-list version assume N≥M+2e and 6e<N, both automatic at the deadline of ONE-185. The time indices are known and at most e labels have been substituted.

1. Find possible least periods p by the repeat rule in ONE-188.
2. Every adjacent pair of uncorrupted readings votes for the same reduced rate numerator t. At p>M/2 the physical modulus is p. Invert a label y to ceil(py/K), checking that this site really has label y. Take successive site differences modulo p. At smaller p, the directed label difference modulo K is within strictly less than one of Kt/p around the circle. Multiply by p/K and round to nearest modulo p. This recovers t since p/K≤1/2. Require at least N−1−2e votes and gcd(t,p)=1. At most one rate can pass for each p since 4e<N−1 here for integer e and N≥2.
3. Convert yᵢ into a circular interval of P possible ranks starting at Pyᵢ−Ati modulo KP, using ONE-181. Split wraps, sort endpoints, and keep integer intervals [l,h) covered by at least N−e readings. Physical realizability needs a rational x/a in [l/A,h/A), 1≤a≤B. The reflected interval (−h/A,−l/A] is exactly the call first(−h,A,−l,A) of ONE-159. For a returned denominator a≤B take x=ceil(la/A). The physical clock (at,x,ap) implements this solution.

This uses SAMcalc floor_div and ceil_div with supplementary sorting, counting and the accelerated rational search. No discrete grid of all starts is built.

## ONE-188 · Twenty possible periods suffice

For each label, keep the distances to its previous two appearances, whenever available. Let C(p) be the count of edges of length p among these directed pairs. The clean record has N−p adjacent-occurrence edges of length p. Each substitution in a list can erase two such original endpoints and insert a spurious occurrence splitting another gap. Therefore C(p)≥N−p−3e.

A stronger bound uses both previous appearances. If p≤N/2, at most 2e of the original gaps lose an endpoint. Losing a surviving gap from the two-neighbor count requires at least two insertions in its interior. These charge disjoint inserted occurrences since a given inserted label can split only one original gap of that label. Hence C(p)≥N−p−5e/2≥(N−p)/6. For p>N/2 original endpoints are disjoint, so C(p)≥N−p−3e/2≥(N−p)/4. Keep both the first bound and the one-sixth bound.

In a clean record all counted edges have length p or 2p. Removing one label from its occurrence list adds at most two edges across the deleted site, and inserting one adds at most four incident edges. Thus at most 6e edges with other lengths are present. Every retained candidate uses at least (N−M)/6≥e/3 such edges if it differs from p and 2p. There are at most 18 extra candidates for e>0. At e=0 include the possible zero-count p=N separately. This gives a uniform bound of twenty under the promised error model. The sorted interval solver uses O(N log N) arithmetic steps and O(N) memory with expected constant-time dictionary operations. In the rational search each input interval has width at least 1/A. For very large K the continued fraction search can stop as soon as the next mediant denominator exceeds B since all remaining interior denominators are then too large. The supplied untruncated implementation has the general bound O(N(log N+log K)) counting even failed rational searches.

## ONE-189 · Decoder tests and two productive failures

Run python3 -B repair_test.py for the baseline gap test, then python3 -B repair_short.py for the two-neighbor version. The second imports the same seeded test driver. Both pass one sampled substitution on each of 2136 source cases (3≤M≤8, M≤K<M+4, every modulus, increment and start, N=M²). These include equivalent representations. At M=K=351, N=375, the two clocks (13,25,325) and (14,27,350) differ at ticks 24,49,…,374. Substituting the first seven discrepancies admits one solution at budget seven. Substituting eight admits both at budget eight. At the earliest six-error deadline N=363, six sources with four patterns each recovered their streams. For M=K=1000000,N=1010000 the decoder repaired 364 substitutions on the sparse mismatch positions and returned (722,834633,998526). Outputs in repair_test.txt and repair_short.txt include period list sizes.

**ONE-189a.** The first baseline threshold N−p−2e was wrong. At M=K=3 the alternating word starting at one, changed at tick four to 1,0,1,0,0,0,1,0,1, loses three adjacent-occurrence gaps. The two endpoint losses are accompanied by splitting the zero gap across the substituted site. The period list was empty (repair_first.err, repair_bad.err). The corrected threshold N−p−3e and the short list recover (1,1,2).

**ONE-189b.** Testing seven errors at N=365 initially triggered the distance assertion (repair_partial.txt, repair_short.err). The periodic bottleneck gives floor(365/25)=14, so seven-error correction needs 375. Both terms of ONE-185's deadline are necessary. The short deadline branch was then exercised at six errors with N=363.

**ONE-190 · Direct distance comparisons.** python3 -B distance_direct.py independently constructs each distinct full stream by its least-period labels, compares every pair at 2≤M≤9, M≤K≤2M, and checks the unequal-rate lower bounds through max(2M,joint period). Equal-rate minima agree with rate_scan at every N from zero through 2M. distance_direct.txt gives the number of unordered pairs per M summed over K, including 245654 at M=9.

## ONE-191 · What if the bad readings simply disappear?

Suppose N scheduled labels were sent, e were deleted, and the receiver knows only N and the surviving labels in order. Leading losses can change the apparent origin, so recover the cycle up to time rotation first. With K≥M≥3,

    N≥(e+1)M

always suffices. At K=M and M+1 this is the exact first guaranteed deadline. Each distinct label in the period must survive since each occurs at least floor(N/M) times. Count the observed alphabet to get p, the reduced period. Sort its labels in circular order. The true step in this order is the numerator of the reduced rate. At most e of the N−e−1 observed transitions span a deletion. The majority therefore recovers the step. To realize the phase, take the ordered labels yⱼ and intersect [Pyⱼ−Aj,P(yⱼ+1)−Aj) in the notation of ONE-181. This gives the rank of the smallest site. Apply ONE-187's rational interval solver.

At both diagonal resolutions the sorted label alphabet on M−1 sites is contained in that on M, with one symbol left over. Read forward in order starting just after that symbol. Deleting its occurrences costs floor(N/M) and yields a prefix of the shorter cycle, which itself can be obtained by deleting a suffix of the other record. This supplies the lower bound for N≥e. Even a perfect decoder cannot choose between those cycles.

## ONE-192 · Untimed deletion correction at high resolution

Assume ONE-185's conditions, N≥M, K>2M and

    η=1/2−M/K,    η p*≥8.

The exact number of deletions at which two different cycles can first be confused is **floor(N/p*)**. Thus, in this regime, not knowing where a label went costs no more than its erasure in a known slot for this distance. The next construction needs only the ordered survivors. At K=4M the condition is p*≥32.

Let e<floor(N/p*), and s be the observed alphabet size. At most e/floor(N/p)≤2ep/N sites are absent. Start with p′=s. Sort the observed labels and include the wrap gap back to the first. For each gap Δ add the nearest integer to p′Δ/K. Use the sum as the next p′ and stop at equality.

To see the contraction, let m denote the actual number of sites spanned by a gap on the full p-cycle. Then |pΔ/K−m|<p/K. With p′≤p, no rounded term exceeds m. Write ρ=1−p′/p. Each positive deficit r satisfies r≤ρm+1−η, hence r≤ρm/η. Gaps with m=1 have no deficit since p′/p≥1−2e/N and 2e/N<η. For the other gaps the sum of m is at most 2(p−s). Thus the new deficit is at most

    2ρ(p−s)/η ≤ (4e/(Nη))(p−p′) ≤ (p−p′)/2.

At the recovered period, rounding p(y−y₀)/K recovers the index of every observed site relative to the smallest observed one. Majority of successive observed index differences gives the step as before. The rank intersection now uses these possibly nonconsecutive indices.

Why can no other physical phase passing this intersection change the recovered cycle? With the index alignment fixed, every observed site agrees. If the cycles differed, that would give two equal-rate streams differing at most on the deleted ticks. ONE-181 and ONE-185 require at least floor(N/p*) disagreements. Conversely the pair of ONE-186 at the general bound differs at exactly those many ticks. Its distinct phases are separated by one rank, and the ranks of a rotated clock differ by multiples of A, which exceeds one in this range. They give distinct cycles. Delete all disagreements in both records. This attains the ambiguity threshold.

## ONE-193 · Recovering all possible dates

lost.py also counts the time assignments and all possible absolute cycle origins. Use the inverse rate numerator modulo p to turn each successive rank difference into a least positive tick distance, taking p at a repeat. Add these distances to one for the shortest span. Write H for N minus that span and n for the number of survivors. Extra whole periods can go into the n−1 interior gaps and arbitrary leftover ticks at the two ends. There are min(p,H+1) original cycle origins and, with J=floor(H/p), exactly

    (H+1) binom(J+n−1,n−1) − p(n−1) binom(J+n−1,n)

time assignments. Distributing j extra periods internally gives binom(j+n−2,n−2) choices for n≥2 and leaves H−pj+1 choices of leading loss. Sum by the hockey-stick identity. For n=1 the formula is H+1 directly. Each additional possible date assignment of the first survivor changes the origin by one tick until the cycle repeats. This counts actual positions in the original record, so two assignments with the same clock are still counted separately.

## ONE-194 · Deletion tests

python3 -B lost.py uses SAMcalc floors and rational interval selection. lost.txt records all 4836 single-deletion replays for 3≤M≤5, M≤K≤2M, all moduli, increments, starts, N=2M. On 28 scheduled ticks and three deletions, direct enumeration over deleted triples and rotations agrees with the time counts 4,52,3276 for periods 7,2,1. For K=4M, N=M, the decoder recovers clocks at one deletion below the exact ambiguity threshold for M=10000,100000,1000000. At the largest scale an uninterrupted loss of 1425 labels gives period estimates 998575,999998,1000000. The cycle is unique but 1426 absolute starts remain possible. Deleting the same number of labels at sparse mismatch positions on the 701-tick clock yields one possible time assignment.

## ONE-195 · A transition between timing loss and phase loss

For K≥max(M,40000), under the hypotheses of ONE-185 with p*≥34, let N=lM for a positive integer l. The minimum number of untimed deletions to confuse distinct cycles is exactly

    min( l max(1,K−M), floor(N/p*) ).

The first term comes from periods M and M−1 and the second from unequal phases of one rate. Near K=M the crossover occurs at an excess of approximately √(M/2) bins since p*∼M√(2/K). The minimum asymptotic deletion fraction for arbitrary lengths is min(max(1,K−M)/M,1/p*). For the latter, the lower bounds below lose at most a bounded final incomplete cycle for fixed M,K, and attaining repeated pairs supply the reverse bound.

Here is the argument with the alphabet estimate deferred to ONE-196. If the two periods p<q differ, put d equal to the number of labels in the q-cycle absent from the p-cycle. Any common subsequence costs at least floor(N/q)d deletions. By ONE-196 either d≥q/17, giving at least N/34, or d≥min(max(1,K−M),M/p*). Since floor(N/q)≥l this suffices.

If the periods p agree but their alphabets differ, p≤M/2. If any two sites agree in label, the two regular p-grids can be aligned by one cyclic index offset, and that offset works for every label match. Indeed the phase differences modulo one have spacing 1/p≥2/K and a match lies in the strict open interval of radius 1/K. Now read the second grid in the order of the first using the same rate, with this alignment. Every disagreement corresponds to a label unavailable in the other alphabet. The equal-rate lower bound of ONE-185 applies. If alphabets agree but cycles differ, the steps in sorted rank must differ. Two successive retained labels cannot be consecutive in both records. Thus N−e−1≤2e for a common subsequence after e deletions. This is more costly than the proposed minimum.

The one-rate construction always attains the second bound. For the first, write C=K−M. At C=0 use ONE-191. For C≥1 when this term wins, C≤M/p*≤3√K/4, so C(C+1)<K. The sorted unit-rate alphabets on M and M−1 grids have exactly M−C labels in common by the complement identity below. In each of l passes keep these common labels in sorted order. For the smaller grid only l(M−1) ticks are needed, so discard its remaining suffix. This gives a common subsequence at the stated cost. When the integer floor makes the terms tie with C slightly above the real crossover, the one-rate construction alone suffices.

### ONE-196 · Why nearly identical alphabets must be large

For a p-cycle the alphabet is a translate in phase of a regular p-grid read on K equal bins. Write Fₚ(y) for membership. There is an interval of length p, open at one end, on the circle of circumference K such that Fₚ(y)=1 exactly when py mod K lies in that interval. This follows by asking for an integer between py/K minus the translated offset and p(y+1)/K minus that offset.

Let h=gcd(p,K). Its unnormalized discrete Fourier coefficient at nonzero frequency a modulo K vanishes unless h divides a. Otherwise put r=(a/h)(p/h)⁻¹ modulo K/h. Summing the geometric progression on the p/h admitted residue sites gives magnitude

    h |sin(πa/K)| / |sin(πr/(K/h))|.

For p<q compare at frequency a=p. The p-coefficient has magnitude at least K sin(πp/K)/π. Unless p+q=K the q-coefficient is at most K sin(πp/K)/4, since for a nonzero coefficient the reduced frequency is at least two steps from zero in either direction. The difference in magnitudes cannot exceed the symmetric difference size, at most 2d. Using sin(πp/K)≥2 min(p,K−p)/K and 1/π−1/4>1/16 gives

    d ≥ min(p,K−p)/16.

Handle p+q=K first. If p≤M/2, d≥q−p≥K−M and d≥1. Otherwise both moduli equal their periods so there are no phase offsets as sets. Write Sⱼ={floor(Ki/j):0≤i<j}. Its complement is K−1−S_(K−j), by subtracting successive ceilings in the membership test. Since p<K/2, all nonintegral sites of Sₚ reflect into Sₚ while integral ones reflect one label short of a grid point and miss. Thus Sₚ intersects S_q in gcd(p,K)=gcd(p,q) labels, at most q/2.

Now suppose d<q/17 and d≤M/p*≤3√K/4. Since p≥q−d>16d, the Fourier bound forces u=K−p≤16d. Hence p,q>K/2 for K≥40000 and both alphabets are unshifted as sets. By the complement identity put v=K−q<u. If v=0 then K=M and d≥1. Otherwise

    d=u−|Sᵤ ∩ Sᵥ|.

If any intersection is from different phases then h=gcd(u,v)<uv/K, since distinct phase differences have spacing h/(uv). Counting all pairs within strict distance 1/K of zero gives at most h+2uv/K such intersections including exact ones. Thus d≥u(1−3u/K). As u≤16d≤12√K and √K≥200, this implies u≤(3/4)√K/(1−36/√K)<√K. Now uv<K makes any such unequal-phase intersection impossible. Only exact alignments remain, so d=u−gcd(u,v)≥v≥K−M. This completes the estimate.

## ONE-197 · Recovering a cycle or certifying ambiguity

lost_general.py handles arbitrary K≥M≥3 and N≥M with N−e−1>2e. If s labels survive as a set then s≤p≤min(M,s+e) because the original record spans at least one period. Test each such p. At p>M/2 invert each label directly on modulus p. At smaller p use the rounding rule of ONE-192 on differences from the smallest surviving label. Compute the rank intersection, determine the step by majority, and require a nonnegative slack in ONE-193. These tests are necessary and sufficient because the least positive tick distances themselves embed the observed sequence, with surplus at the end. Each successful clock is returned starting at the first surviving label.

One representative per period can conceal a second solution of the same period. For a feasible rank R, split the rank interval on either side of R and apply the same rational test to both remaining pieces. Two distinct feasible ranks in this interval give distinct cycles. The interval contains at most P integers, while a nontrivial shift returning a different rank would move by a nonzero multiple of A modulo KP, with A≥P. The solver returns up to two witnesses per feasible period. Thus a single output identifies the cycle unambiguously. After sorting, the general route tries at most e+1 periods, with linear scans and a bounded number of rational searches per period. The faster period contraction of ONE-192 avoids this loop in its regime.

**ONE-198 · Tests.** python3 -B transition.py checks 1602018 Fourier-bound cases at 3≤K≤60, every 1≤p<q≤K with p+q≠K and every integer translate of the larger grid. It also checks the exceptional unshifted intersections. transition.txt contains explicit attaining pairs by type and distances for three passes at M=40000. K=40200 lies outside the sufficient certificate. At K=40145 the distance is 435 from different periods. At K=40149 it is 441 from the same rate. At K=40150 it falls to 439.

**ONE-198a.** python3 -B lost_periods.py returned just one representative at the equal-rate boundaries K=40149 and 50000 even when two phases fit (lost_periods.txt). This identified the need for splitting the rank interval. **ONE-198b.** python3 -B lost_general.py on K=40000,40010,40145,40149,50000 now returns one cycle one deletion below each limit and two at the limit. For K=40149 the two triples are (146,22047,39712) and (147,22198,39984). Both periods are 272. See lost_general.txt.

## ONE-199 · Exact joint budget for wrong labels and missing dates
 
ONE-199a. An initial small-loss prediction omitted repeated negative shifts, and the first extension kept only p=M−1. The all-budget rule below includes both corrections.

A receiver knows N original ticks and sees N−e labels in order. Exactly e labels were deleted and up to h others replaced. Recover the infinite cycle up to rotation. Let K=M or M+1 and impose the sufficient conditions of ONE-185 with p*≥34. Put H=2h and

    Rₚ = min(H, floor((H+(p+1)e)/p²)),
    Tₚ = e+H+p(e+1+Rₚ).

The **last ambiguous N** is the maximum of

* (e+H+1)p*−1,
* Tₚ at p=M−1,
* Tₚ at p=M−2 only when K=M.

The next tick guarantees recovery. The third term can be essential. At M=K=944, e=940,h=472 it adds one tick, from 889247 to 889248. The cause is that an extra deletion on the shorter record can put the two cycles back into alignment after a block of wrong labels. All three terms include witnesses below.

### ONE-200 · Counting repeated agreements

Two original records are confusable if they have subsequences obtained by e deletions each that disagree in at most H positions. Split differing labels between the two substitution budgets. Write C for the number of agreements of these subsequences. If N exceeds the first term then N≥(e+H+1)p*, so C≥33N/34. Assume also N exceeds the remaining proposed terms, hence N≥M. Equal periods are impossible by the equal-period argument of ONE-195, since taking only agreements costs at most e+H deletions and this is below floor(N/p*). The no-deletion case follows directly from ONE-185. Thus suppose e≥1.

Let p<q be the two periods and s=q−p. At least s labels in each q-cycle have no partner, so s floor(N/q)≤N−C and s/q≤1/17. For two successive agreements of a particular label, the original tick advances are vq and wp with positive integers v,w. Write Δ=vq−wp for the change of their index difference. For that label, both total positive variation and total negative variation are at most e because they consume skipped ticks on separate sides. Writing Δ₊,Δ₋ for its positive and negative parts,

    p ≤ (p−s)Δ₊/s + Δ₋ + vs.

For Δ≤0 use vs−Δ=(w−v)p≥p. For Δ>0 either vs≥p or Δ≥s. Summing over the c occurrences of this label gives p(c−1)≤pe/s+sN/q. There are at most p shared labels, hence C≤p(1+e/s)+sN/q. For s≥2 this is at most 3N/4+N/17 since N≥M(e+1). Contradiction.

### ONE-201 · How a negative shift pays for another agreement

Now q=p+1. Choose a label with the most agreements c and, among ties, the shortest span on the longer clock. Put r=c−1−e. If r>0, the span on that clock is qV with V the sum of v over its transitions. We have V≥c−1 and V≥pr by the previous inequality using the actual span. Inside this span each other label has at most c−1 agreements, since c would give a shorter span. Counting both endpoints gives at most p(c−1)+1 agreements. At most e deletions can remove other ticks, so

    H ≥ qV − p(c−1) − e ≥ max(r, p²r−qe).

Therefore c≤e+1+Rₚ, also immediate when r≤0. In particular C≤p(e+1+Rₚ), giving Tₚ as an upper bound.

Only the two indicated p values need be kept. In fact C≤p(e+1)+e+(H+e)/p and H+e≤C/33 imply

    C ≤ p(e+1)+e+[p(e+1)+e]/(33p−1)
      ≤ p(e+1)+e+(e+1)/16.

This is below (M−1)(e+1) when p≤M−3. At p=M−2,K=M+1 the two physical alphabets are unshifted as sets and have at most p−1 common labels by the complement formula on grids 3 and 2. Subtract another e+1 from the earlier bound using C≤(p−1)(e+1+Rₚ). The same conclusion follows. This finishes the upper bound.

### ONE-202 · Building all the obstructions

For the phase term, align the sparse pair of ONE-185. At the stated N it has H+e disagreements. Delete e of these positions on each side, then split the H remaining errors.

For the period terms take unit rates on p and p+1. Their alphabets are nested for the stated cases by the complement identity. Rotate the larger just past its one extra label and start the smaller in the same place. This gives p agreements. Use e transitions to another block of p agreements by deleting the extra label each time on the long side.

To add r=Rₚ further blocks of p agreements, use transitions advancing vq ticks between block starts on the longer clock and (v+1)p on the shorter, with 1≤v≤p. Each consumes p−v short-side deletions and leaves vq−p unprotected labels between agreement blocks. Choose the v values with sum max(r,pr−e), for example by spending up to p−1 remaining short-side deletions at each step. Then at most e are spent and exactly max(r,p²r−qe) labels lie between the blocks. They can all be treated as disagreements. Pad with unprotected positions up to H and put unused short-side deletions at the end. This realizes Tₚ. Shorter lengths follow by truncating the common observation and the original records to N−e and N respectively, with remaining deletions taken in the suffix.

**ONE-203 · Replay.** python3 -B mixed_clock.py constructs both actual records, carries out the indicated deletions, and checks a common received word within h substitutions of each. mixed_clock.txt covers K=944,945 at M=944 for eight budget pairs apiece. At e=940,h=472 the clocks (1,471,942) and (1,472,943) realize N=889248 with 944 post-deletion differences. K=945 gives 889247. At e=942,h=1 the p=943 term adds one entire 943-label block by a negative shift.

## ONE-204 · A decoder for the joint budget

mixed_repair.recover(Y,N,K,M,h) assumes K≥M≥2, N≥M, n=len(Y), e=N−n≥0 and n−1>2(e+2h). It returns up to two distinct cyclic futures and counts of tested periods and rank representatives. Zero, one or two answers distinguish infeasibility, uniqueness and ambiguity. This covers the deadlines of ONE-199. Output clocks use a canonical cyclic start, which need not coincide with the first received label.

For each period p let k=floor(N/p), and cᵧ be the received multiplicities. A candidate alphabet S must satisfy

    sum outside S of cᵧ ≤ h,
    sum over y in S of max(0,k−cᵧ) ≤ e+h.

Even the best choice of p labels must pass the first test. Subtracting the sum of min(k,cᵧ) over all labels from pk gives a cheap preliminary lower bound for the second. Both are computed from sorted multiplicities and prefix sums.

Represent a cycle by a canonical phase rank R in [0,A), since shifts move by A times a unit modulo p after dividing by A. At R the sorted labels are floor((Aj+R)/P), 0≤j<p. Thus y belongs for R in [Py,P(y+1)) modulo A. Sweep all these boundaries, maintaining both count tests. On every surviving cell each observed member has a fixed sorted index, ceil((Py−R)/A), since it can leave one index for another only at an interval boundary. ONE-197's reflected fraction search finds up to two physically attainable ranks per cell. Every adjacent pair without a deletion between or a substitution at either end votes for the true rate numerator. At most e+2h transitions are spoiled, so a unique majority is necessary.

### ONE-205 · A timing test by modular distances

Given the candidate cycle, an in-alphabet report y at received index i has residual

    aᵢ = (cycle position of y − i) mod p.

Its cycle position is its sorted index times the inverse rate numerator modulo p. Reports outside the alphabet use substitution budget automatically. Of the remaining residuals one may discard up to the remaining budget. The least number of deletions needed is the minimum, over these choices, of the sum of successive **forward** differences modulo p (zero costs zero). Indeed the true tick position minus observed position is nondecreasing. Each increment must bridge the required residue difference. Conversely choose the cycle origin freely to fit the first retained residual and insert each minimal forward difference between the corresponding good reports. Ignored observations are accounted for in the index i and can be substituted. Unspent deletions may be put at the end.

Consecutive equal residuals in the filtered list can be kept or discarded as whole runs because adding the rest of a partially kept run costs no extra variation. A feasible list has at most e+2h+1 runs since discarding one residual removes at most two changes and every surviving change costs at least one. This rule checks an arbitrarily long perfect stretch without increasing the size of the optimization.

For the dynamic program retain the minimum cost at each kept weight and last residual. After total processed weight W only kept weights at least W−h can remain. Skipping a run retains the state. Taking a run of value a and weight w adds w to kept weight and the required new cost is

    a + min( min over b≤a of (cost(b)−b),
             p + min over b>a of (cost(b)−b) ).

A run may also start the selection if all previous weight is within budget. Two prefix-minimum Fenwick trees in opposite directions implement the two queries on compressed residual values. After reading the record the test costs O((e+2h+1)(h+1) log(e+2h+2)) expected arithmetic steps per candidate reaching this stage with dictionary-backed trees. The tests over periods and rank cells have separate costs. There is no search over subsets of deleted positions.

### ONE-206 · One more tick changes the answer

python3 -B mixed_tests.py compares the compressed timing test to exhaustive choice of retained positions for 19560 cases (every six-residual string at periods one through four, h=0 through 3). It checks all 256 binary and 6561 ternary received words at K=M=2,3 respectively with N=9,e=h=1. Direct enumeration of the source records, deletions and substitutions gives 114 and 859 admissible words. All outputs agree on zero, one or multiple cycles and returned cycles are in the direct set.

At M=944 the test builds the five ambiguity records in mixed_tests.txt and appends one true label to each. All five become unique. In particular the decoder finds periods 942 and 943 from the 889248-tick case with 940 lost dates and budget 472 wrong labels. At 889249 it returns only (1,0,942), testing two periods and two rank representatives. This is the same cyclic future as (1,471,942) in the construction.

## How many independent readings can one clock supply?

### ONE-207 · An exact sampling limit

Now draw the constant rate U and initial phase V independently and uniformly on the unit circle. The label at integer time t is Y(t)=floor(K{tU+V}), with K≥2 equal bins. Every pair at distinct times is independent. Indeed, translate time to the earlier tick. The translated phase is still uniform independently of U, and the phase difference is uniform since multiplication by a nonzero integer preserves uniform measure.

For n≥2 fully independent readings the smallest span is exactly

    T = K^(n−2).

For example, a trillion ticks permit 41 independent half-turn readings. Compare the 74 trits required to store every possible record. The first number measures how many independent outputs can be read directly at selected times. The second measures worst-case storage for the entire record.

For the lower bound move the first time to zero. Choose both endpoint phases x,y freely inside [0,1/K), with rate (y−x)/T modulo one. The entire lifted line between them stays in that bin. This set has area 1/(TK²) by the Jacobian, with no duplication. Independent readings would assign the all-zero string mass K^(−n). The inequality follows. The same argument on the all-zero path works for deterministic adaptive choices of distinct integer times in any order with a worst-case span bound. 

For attainment use 0,1,K,K²,…,K^(n−2). More generally dilate an independent schedule by K and insert a time d coprime to K. Given V and KU mod one, the previous observations are fixed, and the K equiprobable values of U differ by multiples of 1/K. The new label visits each bin once. Translation, reflection and common positive integer dilation preserve the joint law. Even with any fixed V the positive powers including 1 give independent readings, by the same construction. The random initial bin supplies one more.

### ONE-208 · A test for independence at every fixed phase

For positive distinct integer times, uniform rate and fixed phases (even a different offset at each time), the following three conditions are equivalent.

* The labels are jointly independent for every choice of offsets.
* They are pairwise independent when all offsets are zero.
* In every pair a,b, divide by g=gcd(a,b). At least one of a/g,b/g is divisible by K.

For sufficiency associate to a the integer D(a) made of all its prime power factors supported on primes of K. The pair rule orders these integers by divisibility with K D(a) dividing D(b) for each earlier a and later b in that order. Translate U by 1/(K D(a)) for the first a. Every later reading stays fixed while the first advances by a unit modulo K. Invariance of uniform measure gives independence from all the later observations. Iterate. In particular n such readings require maximum time ≥K^(n−1), attained by the powers. At equality the supported factors must be exactly 1,K,…,K^(n−1). Extra factors coprime to K are allowed within the time limit.

For necessity use the contrasts in ONE-209 with primitive relation h=(b/g,−a/g). If both entries are nonzero modulo K the expectation for contrast vector h at zero offsets is a nonzero constant times the sum of 1/k² over k≡1 mod K. This contradicts pairwise independence.

### ONE-209 · A complete three-reading test with random phase

Translate and divide common differences by their gcd to write three times as 0,a,a+b with coprime positive a,b. For K>2 the three readings are independent exactly when K divides at least one of a,b,a+b. For K=2 every triple is independent, also consistent with this rule since one difference must be even.

Here are details for both contrast tests. Write e(x)=exp(2πix). Joint uniformity on the finite label cube is equivalent to zero expectation of every nontrivial product of e(rY/K), by summing geometric series for each bin indicator. For r nonzero modulo K the function e(r floor(K{x})/K) has Fourier coefficient at integer l equal to

    K(1−e(−r/K))/(2πi l)   if l≡r mod K, and zero otherwise.

Integrate on the K bins to see this. A zero contrast has only frequency zero. One can use finite sums with triangular weights max(0,1−|l|/m) throughout. Their kernel is |Σ_{j=0}^{m−1}e(jx)|²/m, nonnegative with integral one and uniformly tending to zero away from integer neighborhoods by the geometric series. Thus the approximations stay bounded by one and converge off bin boundaries. Integration passes to the limit by bounded convergence.

Uniform V and U require frequencies summing to zero and their time-weighted sum zero, respectively. For the three times every solution is k h with h=(b,−a−b,a). For ONE-208 only the second condition is imposed and gives the indicated pair relation. A nontrivial contributing product needs all entries nonzero in frequency and hence in contrast. If K divides an entry of h this is impossible. Otherwise take r=h entrywise. Primitivity forces k≡1 mod K by Bézout. The surviving series is absolutely convergent, so triangular weights can be removed. For the triple it is a nonzero constant times Σ k^(−3) over that progression. For K>2 each positive 1+jK beats its negative partner −(K−1+jK) in reciprocal magnitude for j≥0. This gives the obstruction. Binary odd sign products also vanish directly by shifting V by half a turn.

### ONE-210 · The first binary dependence

The four readings at 0,1,2,3 have expected product of signs (−1)^Y equal to 1/3. At 0,1,2,5 it is −1/15. Every shorter marginal is uniform by ONE-209, so the probability of a particular string is (1+its sign product times this moment)/16. At 0,1,2,4 every string has probability 1/16.

Run python3 -B four_moment.py for an exact integration using SAMcalc floor_div. At twice-rate u=2U and twice-phase z=2V integrate the sign product over 0≤z<1 by sorting its switches at 1−{tu}. Even length gives period one in z. This continuous phase average is piecewise linear in u between coincidences (i−j)u integral, since each switch moves linearly and a switch through the endpoint wraps. Trapezoids on [0,2] are exact. For a normalized quartet (first time zero, gcd one) an odd time sum gives zero moment by shifting U by 1/2. This leaves the split into two even and two odd times.

### ONE-211 · Searching for exceptional quartets

The SAMcalc composition through span 25 agrees in counts by span and sign with an independent integer calculation through 175. In the larger range all 317388 normalized two-even two-odd quartets had nonzero moment, including 125214 negative. Whether cancellation is possible at larger spans remains open here.

Reproduce the second calculation with g++ -O3 -std=c++17 moment_search.cpp -o moment_search and ./moment_search. With even time sum the phase average F(u) has period one. Away from collisions its derivative from each moving switch i is

    2i (−1)^(Σ_{j≠i} floor((j−i)u)).

Indeed the sign just to the right at z=−iu is this parity and the switch moves left at speed i. Integrate F(0)+∫₀¹(1−u)F′(u)du with F(0)=1, using a separate mesh of collisions for each i. The output counts reflections twice for nonsymmetric schedules. L, the lcm of six differences, is at most 175^6. The scaled integral uses L² with sum of absolute terms bounded by (1+4·175)L² within signed 128 bits. See four_moment.txt and moment_search.txt.

### ONE-212 · Two failed denominator shortcuts

A common factor three in early reduced denominators disappears at 0,1,2,7 with 1/35. The odd-denominator pattern also breaks at 0,1,3,16 with 1/130. See symmetric_ticks.txt. The first exception suggested examining all extensions of a three-term progression.

### ONE-213 · Detectable dependence at a trillion ticks

For a binary quartet containing an arithmetic progression normalize by translation, reflection and gcd reduction to −d,0,d,t with d,t positive, coprime and unequal. Its sign moment is

    0                                      for odd t,
    (−1)^floor((d+t)/2) / [d(d²−t²)]       for even t.

For d=1 and t=10^12 the exact value is −1/999999999999999999999999. A tiny nonzero moment can survive even when every triple is uniform.

For odd t use the half-rate shift. Otherwise d is odd. Write s(z)=(−1)^floor(z), z=2V reduced modulo one for the full product, u=2dU modulo one. At fixed u, the symmetric pair has product +1 when ||u||<min(z,1−z), and −1 elsewhere up to endpoints, where || || denotes distance to the nearest integer. The t sign averages to s(dz+tu)/d. Indeed the d lifts have shifts 2j/d in permuted order since t/2 is coprime to d. The sum of d equally spaced signs for odd d is s(dz+tu) by alternating intervals of length 1/d. Its integral over u vanishes. Reflect z about 1/2 and reverse u, leaving the integrand unchanged. The moment becomes

    (4/d) ∫₀^(1/2) ∫_{−z}^z s(dz+tu) du dz
    = 4 [A(d+t)−A(d−t)]/(dt).

Here A(k)=∫₀^(1/2) P(kz) dz and P is the continuous period-two triangle with P(0)=0 and derivative s away from integers. Each full period contributes area one. For odd k the last half or three halves give A(k)=1/4−(−1)^floor(k/2)/(8k), also valid for negative k by evenness. Subtract to obtain the stated expression.

### ONE-214 · A universal four-tick dependence

For any distinct times 0,a,b,a+b with nonzero integers a,b, the binary moment is **1/3**. In particular increasing both gaps can preserve a strong relation. In doubled time coordinates relative to the center the schedule is ±(a+b), ±(a−b). Use the two symmetric pairs of ONE-213 at fixed twice-rate u. Their products disagree on phase length 2|X−Y|, where X=||(a+b)u|| and Y=||(a−b)u||. Each has mean 1/4.

For any distinct positive integers p,q, the expected minimum of ||pu|| and ||qu|| is 1/6. Integrate the probability that both exceed r for 0<r<1/2. Each indicator before dilation has mean 1−2r and Fourier coefficient −sin(2πjr)/(πj) at nonzero integer j. The matched frequencies jp=−kq have |j|≠|k|, so their products integrate to zero by sine orthogonality. Use the finite triangular weights from ONE-209 and bounded convergence. Only ∫(1−2r)² dr=1/6 remains. Thus E|X−Y|=1/2−2/6=1/6 and the moment is 1−4/6.

Run python3 -B symmetric_ticks.py for the two formulas against exact integration. With d from 1 through 20 and t from 1 through 40 excluding equality, 512 progression moments vanish, 152 are positive and 116 negative. All 590 rectangle cases d<t give 1/3. The trillion example uses the formula directly.

## Emulating a continuous clock exactly

### ONE-215 · A universal carry you can see

Read four distinct times 0,a,b,a+b in K bins. Subtract the two middle readings from the sum of the outer ones modulo K. For **every K≥3** the result is −1,0,1 with probabilities 1/6,2/3,1/6. In binary both signs become one. This gives another route to ONE-214.

Write Z(t)=floor(K(V+tU)) before reduction and R(t) for the fractional part. The mixed difference C of Z equals the negative mixed difference of R, since the linear terms cancel. Thus C is an integer of magnitude strictly less than two. The R values are pairwise independent uniforms by ONE-207 applied to the phases scaled by K. So E C=0 and E C²=4/12. These two facts determine the entire distribution. This argument only needs pairwise uniform independent residuals and an affine lift. If a=b≠0 the three coefficients 1,−2,1 give variance 6/12 and probabilities 1/4,1/2,1/4 instead.

### ONE-216 · Information in the carry

For K≥3 the visible carry entropy is log(3)−log(2)/3 ≈ 0.8675632284814613 nats. The native GEN5_ENTROPY return ONE_CARRY has status COMPLETED and CERTIFIED_ENTROPY at 256 bits. The exact enclosure endpoints in carry.return.json at returned.result.output.value have common denominator 2^255 and numerators differing by six. The fourth label given the first three thus has conditional entropy at most this much, since the carry determines it. Guessing it by setting the carry to zero succeeds two times in three, regardless of spacing. This is a population probability under the stated uniform ensemble.

Live route during the window was ./native submit carry.json, ./native returns and ./native show ONE_CARRY, with the full return retained separately. Offline python3 -B carry_grid.py reads the enclosure and checks the finite generalization below.

### ONE-217 · The finite grid correction

Let U,V now independently take each multiple of 1/M in [0,1) with probability 1/M. Set m=M/gcd(K,M), g(d)=gcd(m,d), including g(0)=m. For arbitrary integer a,b the probability of a nonzero carry is

    [2m² − 2g(a)² − 2g(b)² + g(a+b)² + g(a−b)²] / (6m²).

Again the signs are equally likely. In fact the two residuals at distance d are uniform grid values on denominator m whose integer numerators agree modulo g(d). Given the common residue, the two quotients are independent uniform since the initial numerator and the rate numerator are independent uniform modulo m and multiplication by d gives uniform differences in the subgroup. Their covariance is (g(d)²−1)/(12m²), the variance of that shared residue divided by m². This includes zero distance. Apply the mixed coefficients to this covariance matrix to get the display. The direct SAMcalc floor_div enumeration in carry_grid.txt covers 2940 choices, M=1 through 21, K in {2,3,4,5,6,9,11}, 1≤a≤5 and a≤b≤6.

### ONE-218 · Exactly when a finite grid fools every observation

Take all readings at ticks 0 through T, T≥1. Put L=lcm(1,…,T). The full finite-grid record law equals the continuous one **if and only if K L divides M**. This covers adaptive selection within the interval because the entire joint distribution agrees.

Necessity starts with the uniform marginal K dividing M. Then m=M/K. The triple a=b=1 forces g(2)=2 if T≥2 by ONE-217. Induct with a=1, b=d−1 for d=3,…,T. Knowing g(j)=j for j<d, the continuous value 1/3 forces g(d)²=d². In particular four or fewer readings always suffice to exhibit a discrepancy when the laws differ.

For sufficiency fix any word. Its allowed phase length at rate U is continuous and piecewise linear. Each of the boundaries j/K−tU modulo one moves linearly, and on arcs between them the labels stay fixed until two boundaries meet. Breakpoints therefore occur at integer multiples of 1/(Kd), 1≤d≤T. Under the divisibility condition they all lie on the rate grid, and the periodic trapezoid rule is exact. At each grid rate the phase boundaries also lie on the phase grid, where half-open arcs have exact mass. Thus the product grid gives exactly the continuous probability of each word.

### ONE-219 · The smallest equally weighted emulator

Allow an arbitrary multiset of complete records, sampled uniformly with repeats counted. The minimum number of entries is

    K² L                  for K=2 or T=1,
    2 K² L                for K≥3 and T≥2.

For example, through tick 6 a three-bin product grid needs 180²=32400 entries. Free choice of multiplicities reduces this to 1080. Only 315 distinct words are required if unequal weights are available.

For the lower bound the all-zero prefix through tick d≥1 has mass 1/(K²d). All phases in one bin force a unique consistent representative of the increment in (−1/K,1/K) apart from null boundaries. Thus the endpoint argument of ONE-207 gives the whole mass. Taking every d≤T forces K² L. For K≥3 and d≥2 the prefix consisting of d zeros followed by a one has mass 1/(2K²d(d−1)). In bin units, starting at z in [0,1), the positive step must lie between (1−z)/d and (1−z)/(d−1). A negative exit gives label K−1. Integrate over z and divide by K². Choose d the largest power of two at most T to force the extra factor two.

For the upper bound condition on first label zero by cyclic symmetry, retaining its probability factor. Use bin units x=KU ranging from 0 to K and initial phase z=KV in [0,1). Let F(x) be the allowed length in z. The unconditional mass is ∫₀ᴷ F(x) dx / K². F is periodic and piecewise linear with integer slopes. At a reduced interior breakpoint p/q every group of coincident boundaries has time indices equal modulo q. Hence the slope jump J is a multiple of q. To see this, track the cyclically ordered gaps between switches. Each gap of positive length at the collision retains its word on both sides, and its endpoint slopes can change only within their respective groups. Gaps of zero length there have slopes divisible by q on either side. Include the fixed boundary at time zero.

Integrate the linear pieces by adding the hinges J(x−p/q)₊ to F(0)+x F′(0+). Each hinge contributes J(K−p/q)²/2, with denominator dividing 2q. Since q≤T, twice L clears all integrals. At K=2 reflection (x,z)↦(2−x,1−z) preserves the binary word almost everywhere. Integrate on [0,1] by the same argument and double, removing the factor two. At T=1 use uniform pairs. These divisibilities suffice by assigning each record its mass times the proposed total in copies.

### ONE-220 · Exact reproduction without enumerating the grid

Run python3 -B exact_law.py. The function law(K,S) takes increasing distinct integer times starting at zero with at least two ticks. It returns unconditional rational masses of words beginning with zero. Rotate all labels together by each shift modulo K to supply the others. It integrates the phase gaps with SAMcalc floor_div over the rational knots and trapezoidal weights. The grid check separately enumerates rates and phases. In exact_law.txt each line gives K,T, distinct words, least common denominator of the masses, and ratio to K² L. All K=2 through 5 and T=1 through 14 give the stated minima. The 308 direct grid comparisons through T=6 use m from 1 through 12 together with L and 2L, removing duplicates.

### ONE-221 · Three arbitrary observations in constant arithmetic work

For distinct increasing integer times normalize to 0,a,c with c=a+b and gcd(a,b)=1. Let h=(b,−c,a). For a single K-bin word w set j=h·w modulo K. Under the continuous uniform model its probability is

    P(w) = N_j / (2abc K²),
    N_j = Σ_{z≡j mod K} [(c−|z|)₊² − (a−|z|)₊² − (b−|z|)₊²].

Only six sums of squares along arithmetic progressions are needed, with duplicate zero terms removed. This is a constant number of integer operations after gcd reduction, independent of the time span and bin count. Operand bit lengths still matter.

To derive this, take the three unquantized phases in bin units modulo K. The first two are independent uniform on [0,K). Given these, the last is uniform on the a solutions of the relation h·x=0 modulo K, since the a candidate rates give distinct last phases by coprimality. Write x=w+r with r in the unit cube. Fixing the first two components of r, each admissible third component gets weight 1/(aK²). Consequently P(w) is 1/K² times the sum at integers congruent to −j of the density of h·r for three independent auxiliary uniform coordinates. Indeed the affine third term of slope a gives exactly the required 1/a density per solution. Endpoints have zero effect.

Reflect the middle coordinate. The density is that of the sum of three uniforms of widths a,b,c translated by −c. It is even. For argument −|z| start with the positive simplex of side parameter c−|z|, subtract the portions beyond the first and second upper bounds, and divide by abc. No pair exceeds its bounds simultaneously since a+b=c. Differentiating the cubic volumes gives the formula.

### ONE-222 · A short polynomial for the exact list size

For three times as in ONE-221 the minimum equally likely list size is exactly

    K³             if K divides one of a,b,c,
    2abc K²        otherwise.

The first case is ONE-209. In the second case it suffices to establish that the integer entries N_j have gcd one. All j occur as contrast indices because a,b are coprime. Before folding by residues the generating polynomial of the numerators, up to a monomial shift, is

    (1+X) [a] [b] [c],      [d]=1+X+…+X^(d−1).

Indeed translate the density argument by c and use inclusion-exclusion on all three upper bounds. Multiply the series Σ_{n≥0} n² X^n = X(1+X)/(1−X)³ by the three factors (1−X^d), then shift by −c. Folding means reducing modulo X^K−1.

If a prime p divides every folded entry, the polynomial must be divisible by X^K−1 in characteristic p. Write K=p^e k with p not dividing k. At a primitive k-th root in a splitting field the required multiplicity is p^e, by (X^k−1)^(p^e) and separability. Such a root exists since the k distinct roots form a cyclic group. For k>1 at most one d in {a,b,c} is divisible by k by pairwise coprimality. If present its multiplicity p^v_p(d) is at most p^(e−1), since K divides none. For e=0 none is present. The only additional contribution is one if k=2, in which case p is odd and e≥1 since K=2 always falls in the first case. Even then 1+p^(e−1)<p^e. For k=1 at most one d is divisible by p. Its contribution at one is at most p^(e−1)−1 after dividing by 1−X. The factor 1+X adds at most one. Again the required multiplicity is impossible. Thus no such prime exists.

### ONE-223 · Three-tick examples

Run python3 -B triple_law.py. Against independent rational knot integration, all 21315 first-bin-zero word probabilities and 735 list sizes agree for K=2 through 8, last tick 2 through 15 and all intermediate ticks with first time zero. The three-bin schedule 0,1,4 needs 27 records. Moving the last tick to 5 raises the minimum to 360 with all-zero probability 7/180. At ticks 0,10^12,2·10^12+3 the same three bins require 36000000000162000000000162000000000000 entries. Only 27 possible words need be considered when weights are allowed.

### ONE-224 · Sparse finite-grid diagnostic

For a pair at distance d on M=Km sites, independence is equivalent to gcd(d,M) dividing m. Given the first site, the next is uniform on the coset with that stride. More explicitly let g=gcd(d,M). The probability of two zeros is the sum of squared counts per residue modulo g in the m-site bin divided by M²/g. It equals 1/K² exactly when all counts coincide. For a triple where a normalized gap or span is divisible by K, this pair test on every actual difference also suffices for finite emulation. To see it first assume primitive gaps. Select the two times congruent modulo K and anchor at one. Adding 1/K to the rate preserves those two labels and permutes the third transitively since its distance from the anchor is a unit modulo K. The pair is uniform, completing the argument. For a common time factor f the effective rate grid has size M/gcd(M,f). The pair test implies gcd(M,f) divides m, so the same rate translation remains available.

The scan python3 -B sparse_grid.py considers K=2 through 7, primitive triples up to span 10 modulo reflection, m from 1 through 20. Its columns are K, middle tick, span, number of distinct positive masses, list size divided by K², number passing all pair tests and list matching the continuous law. At K=3 and 0,1,5 all 20 pass the pair tests but only m=20 matches. Pairwise uniformity alone misses the higher constraint.

## Why doubling a grid can break an exact simulation

### ONE-225 · The periodic error law

For any finite set S of at least two distinct integer ticks, put L_S=lcm of all absolute differences. For each word w and M=Km, let E_w(m) be the actual grid count minus M² times the continuous probability. Then

    E_w(m+L_S)=E_w(m),    E_w(−m)=E_w(m)

using periodic extension. In particular the probability error has a bounded periodic numerator over M². This separates the size of the grid from which cancellations it permits.

In bin units x=KU use F(x) as in ONE-219 after translating the first tick to zero and rotating the word. For a hinge at r the trapezoid excess on a mesh of spacing 1/m equals {mr}(1−{mr})/(2m²) by the area of the triangle over the bend. All other mesh cells are exact for this hinge. The phase count at mesh nodes is exact as in ONE-218. Thus

    E_w(m)=½ Σ_r J_r {mr}(1−{mr}),

where J_r is the slope jump at r. Every denominator divides L_S. This also gives a way to compute a grid error at very large m using only the schedule.

### ONE-226 · Triple error without enumerating the grid

For primitive 0,a,c=a+b use h=(b,−c,a) as in ONE-221 and t=(0,a,c). E_w depends only on j=h·w modulo K. Indeed integer bin translations of rate and phase are symmetries of both ensembles and act transitively in each contrast class. The map from two integer shifts modulo K is injective since gcd(a,c)=1, and each class has K² words. One can therefore compute the error on the contrast distribution alone in a single unit square in rate and phase, assigning it directly as the count error per word.

For k=0,1,2 let i,l be the next two indices cyclically and d=|h_k|. For n from 1 to d−1 set

    z=−sign(h_k) ((t_k−t_i)n mod d),   r=mn mod d.

Add r(d−r)/(2d) times the following vector of point masses on residues modulo K,

    −δ_z −δ_(z+h_k) +δ_(z−h_i) +δ_(z−h_l).

This costs 2c−3 collisions, using sparse counters. Indeed at rate n/d the two phase switches i,l coincide with the third elsewhere by coprimality. Just after both switches the contrast is z, from the third fractional part. Just before it is z+h_k. Between the switches it takes one of z−h_i and z−h_l according to their order. Their relative speed is d, so each outer gap loses slope d and the two possible middle gaps each gain d. Cyclic phase removes endpoint effects. The triple coincidence at rate zero contributes no error. Apply ONE-225. See triple_error.py and triple_error.txt for comparisons with direct unit square counts.

### ONE-227 · An exact simulator that loses accuracy when doubled

Use **three bins at times 0,8,25**. The continuous probability of 000 is 1133/30600. A uniform grid of 1020 sites matches every word. At 2040 sites 000 occurs 154080 times instead of 154088. Regaining exactness requires the right grid arithmetic.

The complete set of matching sizes is

    M=1020 r,    r≡0,1,9 mod 10,    r positive.

First 3 divides M. By ONE-222 the universal list size 9·6800 divides M², so 340 divides m=M/3. ONE-225 gives period 3400 in m. For m=340r with r from 1 to 10, ONE-226 gives these count errors for 000 in order,

    0, −8, −6, −2, 2, −2, −6, −8, 0, 0.

The two other contrast classes have equal error by reflection of the collision formula (pair n with d−n), and errors sum to zero. Hence zero for 000 is sufficient. At m=340 the two nonzero contributions to twice the error are −4 and +4. The sufficient grid from aligning all breakpoints would use 10200 sites. See alias_period.txt and alias_verify.txt. Direct enumeration at 1020 counts 38522 copies of 000. At both 1020 and 2040 all word counts were compared against quadrature using SAMcalc floor_div. At 3060,4080,5100,10200 the comparison instead counts phase intervals per rate.

### ONE-228 · Search scope and sign correction

For K=3 and dependent primitive triples, the search retained a≤b by reflection, c≤600, with a,b nonzero and equal modulo 3. It considered m=abc/q for q>1, q² dividing abc and 2q² dividing abc. This divisor search is a subset of possible sparse grids. In particular it omits general multiples of the least admissible m. The result at span 25 was the earliest cancellation in this search. The closed classification in ONE-227 concerns that one schedule.

ONE-228a. The first C++ attempt applied a sign inside a modular residue before reducing it to a contrast class. This displaced terms by the pair distance. Three of six candidates failed the rational formula in alias_checks.txt. The first correction addressed only one term and left three false candidates among fifteen. Applying the sign after the residue for every term gives fifteen matches, all checked by alias_verify.py. In the retained C++ code evaluating twice the zero-class error each term divides exactly because d divides m². Compile each of alias_scan.cpp, alias_correct.cpp, alias_final.cpp with g++ -O3 -std=c++17 and run the output for the corresponding text files. Use alias_final.cpp for the corrected search. Run python3 -B alias_verify.py for comparisons. No native control_outcome was returned for these local checks.

ONE-228b. A preliminary search sparse_alias.py tested whether a single periodic weight array j↦(hj mod q)(q−(hj mod q)) folded to a constant across K classes for 3≤K≤15, 2≤q≤220 coprime to K, 1≤h≤q/2 coprime to q. There were no hits (empty sparse_alias.txt). The successful route allowed different pair contributions to cancel.

## Counting and choosing from a billion billion hidden clocks

### ONE-229 · Twelve calls instead of a scan

The collision formula in ONE-226 still asks for 2c−3 terms. SAMcalc 3.1 has just the operation needed to remove that loop. Fix the third residual numerator y=(t_k−t_i)n mod d. It permutes the nonzero residues since the times are primitive. For each of the four target contributions to a given j we need only one class y=B modulo K. Include y=0 harmlessly since its weight vanishes. Thus y=B+Kx in [0,d), and

    r=A y mod d,      A=m (t_k−t_i)⁻¹ mod d.

To sum r(d−r) expand r=px+q−d floor((px+q)/d) for p=AK mod d and q=AB mod d. This quadratic needs just one call floor_moments(n,d,p,q,2) over the n admissible x. At most twelve calls suffice for one word even with huge K and c. This counts integer arithmetic calls, with Euclidean descent and bit costs within the calls.

If the time differences have common factor f, let g=gcd(M,f). When g divides m, replace m by m/g for the correction and multiply the resulting count error by g². Indeed the effective rate is uniform on the M/g grid, where phase bin boundaries still lie on that grid, so the finer phase grid gives the same probabilities. For other cases use ONE-230.

Run python3 -B fast_carry.py. It checks 1706 point errors against enumerated collisions and 2228 counts against explicit grids. At K=3, M=3·10^12, times 0,10^12,2·10^12+3 there are 333333333333333333333334 clocks reading 000. This avoids 4000000000003 collision terms.

### ONE-230 · Any three gates on any ring

The same twelve-call bound works for **any** three ordered distinct integer times on an M-site ring. Ask for the number of integer (rate, phase) pairs modulo M whose sites fall in three arbitrary half-open integer intervals [L_i,R_i) inside [0,M). Even the bins may have unequal sizes. For label w on a K-bin sensor take endpoints ceil(Mw/K) and ceil(M(w+1)/K). Empty gates give count zero.

Use the first tick as origin. Write the translated times f times t=(0,a,c) with gcd(a,c)=1 and b=c−a. Put g=gcd(f,M). The effective step x on this reduced schedule visits each multiple of g exactly g times. At a fixed such x the number of initial phases equals the continuous allowed phase length F(x) in site units since all endpoints are integers. The required count is therefore the periodic trapezoid sum with mesh g. Its continuous reference area is

    (1/(2abc)) Σ_k Σ_{I⊆{0,1,2}} (−1)^|I| (kM−O−Σ_{i∈I} W_i)₊²,
    h=(b,−c,a),    O=Σ min(h_i L_i,h_i R_i),    W_i=|h_i|(R_i−L_i).

Take k from ceil(O/M) through floor((O+Σ W_i)/M). This follows from the same plane-section argument as ONE-221 in site units, reflecting the negative coordinate. For each subset sum the squares downward from the top k by an arithmetic progression, eight elementary sums in all.

To correct the area choose i<l, let k be the remaining index, d=t_l−t_i, B=t_k−t_i. Select one endpoint E of gate i and one endpoint E′ of gate l, with signs σ,σ′ equal to +1 for left and −1 for right. Their switches meet at

    x=n/d mod M,     n=Δ+Mj,    Δ=E′−E,     0≤j<d.

At that crossing the third site multiplied by d equals Y+MBj modulo Md, with Y=dE+BΔ. Use weight w=1 inside (dL_k,dR_k), 1/2 at each endpoint, zero elsewhere, interpreting endpoints periodically and adding both halves for a full gate. Each crossing adds to the count

    −σσ′ w r(dg−r)/(2d),    r=n mod dg.

Here is why the half weights are exact. Between collisions, differentiating the phase length by moving its boundaries gives the sum of t_i σ times the two other gate indicators evaluated at each moving boundary of i. At a two-way crossing, the indicator of l at boundary i changes by σ′ and that of i at boundary l by −σ. The slope jump is therefore −dσσ′ times the third indicator. At a triple collision use the identity Δ(AB)=ΔA·average(B)+average(A)·ΔB on the before and after values. The third indicator at its own switch has average 1/2. Full gates can be treated separately as constant, with coincident opposite switches cancelling. The triangle argument of ONE-225 with mesh g now gives the displayed correction.

Finally B is invertible modulo d by primitivity (modulus one gives just residue zero). Find all integers s with

    dL_k ≤ Y+Ms ≤ dR_k.

They form a consecutive interval. Each gives j=B⁻¹s mod d. Replacing j by any representative preserves r since dg divides Md. Thus r is a linear progression modulo dg, and the quadratic sum uses one floor_moments call plus two endpoint adjustments. Three pairs times four endpoint choices give the bound. This handles both nonprimitive times and M not divisible by K.

### ONE-231 · A worked count at 10²⁷+1 sites

Run python3 -B any_grid.py. In 1200 seeded examples with M≤32 and distinct times from −32 through 32 the formula agrees with direct enumeration of every clock for the selected boxes. It also recovers the zero and −8 corrections in ONE-227. For M=10^27+1, K=10^12 and times −10^12,3,10^12+7 the word 0,1,2 occurs for exactly **1000000000000000500** pairs. The reference area and correction are both nonintegral and sum to this integer. See any_grid.txt for the fractions.

### ONE-232 · Pick any compatible physical clock by rank

Use the count to bisect each gate successively in time order. For zero-based rank j, if the lower half contains more than j clocks retain it. Otherwise subtract its count and retain the upper half. At most 3 ceil(log₂ M) such splits fix the three sites X,Y,Z. Choose integers r,s with ra+sc=1. Then

    f U ≡ r(Y−X)+s(Z−X) mod M

for the original site step U. At least one solution exists by the positive count. The g solutions differ by M/g and all give the same sites after resetting phase to X minus the first time times U. Use the residual rank to select them in increasing step order. This gives a bijection between ranks and clocks, so a uniform rank samples the conditional ensemble directly.

Run python3 -B unrank_box.py. Across 70 seeded boxes on rings up to 12 sites it recovers every one of 236 ranks in direct lexicographic order of the sites followed by rate. In ONE-231 the first rank gives step 1000 and phase 10^15. The last gives step 999 and phase 1999000000000000. The first, middle and last are replayed in unrank_box.txt.

## One change of time turns half a ring into a complete reader

### ONE-233 · What a binary ring can reveal

Let the known ring have M=2^L sites, L≥1, and N=M/2. An unknown integer step u and start v produce the binary sequence floor((ut+v)/N) mod 2. A probe may choose any integer time modulo M. The goal is to recover the entire sequence, identifying physical parameters up to exactly the equivalences that preserve it.

For nonzero step divide by g=gcd(u,M), putting m=M/g, a=u/g and b=floor(v/g). The discarded phase remainder changes no bin. The resulting odd step on m sites has exact period m since shifting by m/2 flips the answer, and every proper divisor of m divides m/2. If m≥4 the reflection

    (a,b) ↦ (−a, m/2−1−b) modulo m

preserves both bins and puts exactly one representative in the range b mod (m/2)<m/4. ONE-234 recovers this representative. Period two has just the two alternating strings. Zero step gives both constants across its possible starts. Hence for L≥1 the exact number of full records is

    4 + Σ_{l=2}^L 4^(l−1) = (4^L+8)/3.

### ONE-234 · The adaptive optimum

For L≥2 the worst case takes exactly **2L−1** probes over all steps. Given an odd step promise it takes exactly **2L−2**. At L=1 the counts are two and one respectively. The lower bounds follow by counting leaves, using ONE-233 and 4^(L−1) odd-step records for L≥2.

Read time zero, obtaining y. Test M/2,M/4,…,1 until the first different answer. That time is m/2. No difference means a constant. With the odd promise skip this search. At m=2 the answer is now determined.

Otherwise write H=m/2 and b=yH+z with 0≤z<H/2 in the canonical representative. Start with a known modulo P=2. For P=2,4,…,H, let A=a mod P and h the inverse of A modulo P. Probe

    t=hH/P.

The fractional part of ah/P is 1/P. Adding z/H cannot reach one. Thus the answer minus y and floor(Ah/P), reduced modulo two, is exactly the next bit of a because h is odd. Double P and continue. Once a is known, test z≥d for any 0<d<H/2 by probing time (H−d)a⁻¹ mod m. A flip from y means yes. Ordinary bisection finishes.

For m=2^l≥4 the odd procedure uses 1+(l−1)+(l−2)=2l−2 readings. The search adds L−l+1. Constant and alternating cases need at most L+1 total. This also establishes that the equivalences in ONE-233 are exhaustive.

### ONE-235 · The fixed optimum

If all probes must be chosen before receiving any answers, the exact minimum over all steps is

    N+1     for L=1,2,3,4,
    N       for L≥5.

With an odd promise the first N readings always suffice and are necessary. For necessity compare rate one with consecutive phases v and v+1. They disagree only at times in one residue class modulo N, and varying v demands every class. Odd rates have complementary halves so reading one representative of every class suffices for them. Even rates have identical halves. An extra reading comparing times zero and N always distinguishes these cases.

To save that last reading choose one representative of each class. Let e be the N-bit mask of representatives taken from the second half. If A and B are the sets of first-half words of odd and even steps, respectively, ambiguity occurs exactly when e belongs to the set of bitwise XORs A⊕B. Indeed the observed word belongs to A shifted by e for odd steps and to B for even steps. The possible full words on these sides are disjoint.

Here is a complete small certificate. The mask integer uses time zero as bit zero. The first four rows exhaust all masks. The fifth misses mask 2.

| L | size of A | size of B | distinct XORs | first missing |
|---|---:|---:|---:|---:|
| 1 | 2 | 2 | 2 | none |
| 2 | 4 | 4 | 4 | none |
| 3 | 16 | 8 | 16 | none |
| 4 | 64 | 24 | 256 | none |
| 5 | 256 | 88 | 5120 | 2 |

Reproduce with python3 -B half_ring.py or this small standalone calculation.

```python
for L in range(1,6):
    M=2**L
    N=M//2
    A,B=set(),set()
    for u in range(M):
        for v in range(M):
            w=sum((((t*u+v)//N)%2)<<t for t in range(N))
            (A if u%2 else B).add(w)
    bad={a^b for a in A for b in B}
    print(L,len(A),len(B),len(bad),2 in bad)
```

For any larger ring replace the single time M/32 by M/32+N among times 0,…,N−1. Restrict attention to multiples of M/32. This is the 32-site experiment with step u mod 32 and start floor(v/(M/32)), preserving step parity. The fifth row guarantees parity recovery. Undo the one mask bit if necessary and complete the second half. The same construction works at L=5.

### ONE-236 · A large adaptive replay

Run python3 -B ring_probe.py. It checks all steps and starts through L=8 for the adaptive procedure and through L=7 for the fixed procedure. At L=80 the step floor(2^80/3) and phase floor(2^80/5) were recovered with 159 probes, attaining the unrestricted adaptive worst case. This application uses SAMcalc floor_div and a new choice of times. The exponential difference between 159 and 2^79 counts individual binary observations, with free random access to times.

## Exactly two batches of observations

### ONE-237 · A geometric lower bound and a staircase

Keep the binary ring and promise an odd step. Suppose a batch of n₁ probes is followed, after seeing all answers, by at most n₂ probes chosen together. At fixed step the first probes cut phase into at most 2n₁ arcs. Each nonempty arc has length at most N for n₁≥1, so each second probe cuts an arc at most once. All M phases at that step need distinct transcripts by ONE-233. Therefore

    n₁(n₂+1) ≥ N.

More generally n₁∏_{j=2}^r(n_j+1)≥N for r nonempty batches with fixed upper bounds. For the first batch the largest possible gap over steps is exactly the maximum circular gap after multiplying the time residues modulo N by any odd number. One can translate the time set to contain zero. The small enumeration gap_odd.py minimizes this worst gap over sets of size s through N/2 for N=8,16 and through s=7 for N=32. In those ranges it is N divided by the largest power of two at most s. This staircase is a finite observation. The next result needs only a local bound near a square.

### ONE-238 · An exact two-batch schedule

Take **N=k², k=2^h, h≥2**. There is a two-batch reader with

    k+h−1 first probes and k−1 second probes.

The total 2k+h−2 is optimal for h≥14 by ONE-239. The method shares the second batch between learning the rate and locating the phase.

**First batch.** Read all jk for 0≤j<k and all powers 2,4,…,k/2. The grid readings are a half record on 2k sites, determining a=u mod 2k and b=floor(v/k) in the canonical orientation by ONE-233–235. Indeed v mod N<N/2 selects exactly the coarse canonical half too. Write v=bk+z with 0≤z<k.

If z were known, the powers in descending order would determine A=u mod N. At time t the next bit has place P=N/t, starting at 2k. Adding P flips this reading and higher bits do nothing. For varying z the possible cut for time t is d=−at mod k regardless of earlier decoded bits. These h−1 candidate cuts are distinct, nonzero and even by their powers of two. On each resulting interval decode A at the left endpoint. Merge adjacent intervals yielding the same A. A fixed A can occur in just one merged interval since for each t a prescribed answer selects an interval within 0≤z<k. Let B be the number of merged intervals.

**Second batch, internal cuts.** For each interior integer cut d in its own merged interval with rate A, ask

    t_d = −(bk+d) A⁻¹ mod N.

There are k−B such probes in all. For the intended A this is exactly a comparison at d. For any other candidate, the only possible cut within the coarse range is still at d, since all rates agree modulo k. In particular outside that interval the answer is fixed once the rate is known. All odd d are included, since the discarded boundaries are even.

**Second batch, separating intervals.** Group the distinct A by their low bits. At each branching node let P be the least bit place where this group differs. Put t=N/P. Within the group the original time t had to cut the coarse interval, since all smaller bits are common and the bit at P flips the answer. The cut d=−at mod k is common. It lies between the two subgroups' phase ranges. At t+k the site is displaced by the same odd multiple of k modulo N for every member. This moves the switch outside the coarse interval. More precisely the original switch at d has 0<d<k, and shifting it by a nonzero multiple of k modulo N cannot keep it in [0,k). Modulo M the displacement is common since rates agree modulo 2k. Changing the bit at P still flips the answer at t+k, since kP is divisible by M. Thus this one probe separates the subgroups. Plan the entire binary tree in advance, using B−1 probes. The split positions at a fixed bit would all have to straddle the same cut, impossible for disjoint earlier groups. The bit tests thus have distinct times and their cut residues are among the excluded boundaries.

**The remaining top bit.** Having identified A, the two possible rates A and A+N differ on every odd probe and agree on even probes for the same phase. Any odd cut outside the selected interval gives a fixed reference bit and distinguishes them. If all odd cuts lie inside, at least two odd cuts are present and an even internal cut lies between them. For different top bits to agree on the odd comparisons, two candidate phases must lie on opposite sides of every odd cut. Then the even comparison distinguishes them. After resolving this bit every internal cut can be read directly. This accounts for all k−1 second probes, chosen without any feedback within that batch.

### ONE-239 · Why the extra h−1 probes cannot be saved

Assume h≥14 and suppose a reader uses at most 2k+h−3 probes in total. A single batch cannot suffice. Write the widths as k+s and k−1+t, padding the second if necessary so s+t=h−2. The phase bound implies (k+s)(k+t)≥k². Thus |s|,|t|≤h+√(kh)<k/4. For every odd multiplier modulo N the first times, including any coincident residues, must have gaps at most k+t. Otherwise a phase arc exceeds the second batch's capacity. Their total slack, the sum over gaps of k+t minus the gap, is

    (k+s)(k+t)−k² ≤ kh.

At most 4h gaps can be at most k/2, since each costs at least k/4. There are at most 10h² unordered pairs of probes within circular distance k/2. Indeed every such pair is joined by a chain of short gaps, and disjoint chains of at most 4h edges in total contain at most (4h+1)4h/2 pairs. At least one gap is long by the bound on the number of short ones.

For any two times in different classes modulo k, a uniform odd multiplier makes their distance at most k/2 with probability at least 1/k. To see this write the difference as an odd number times a power v of two with v≤k/2. Its images are uniform over the odd multiples of v modulo N. Counting them in the two arcs of length k/2 gives the bound. Consequently there are at most 10kh² pairs from different classes. If the largest class leaves R outsiders, the number of cross pairs is at least (k+s)R/2 by bounding the sum of squared class sizes. Hence R≤27h².

Translate time so the largest class consists of multiples of k. It must contain **every** multiple modulo N. Otherwise track a missing multiple under odd multiplication. For each outsider the chance of landing strictly within distance k of this moving hole is at most 2/k by the same odd-multiple count. Since 54h²<k, some multiplier leaves no outsider there. Other grid points have distance at least k, giving a gap at least 2k, impossible. Thus the first batch contains the complete grid and s≥0. Since s<k, at least one gap of length k remains, so t≥0.

Now take k/2 steps u=1+2kj with 0≤j<k/2. For a common coarse phase interval [bk,(b+1)k) within [0,N), the k grid answers coincide at all these steps and phases. Each of the s extra times cuts the interior of at most one such interval per step. Averaging over b gives an interval where more than k/4 steps have no interior cut from any extra time. Since s≤h−2, at most k/4 extra answer strings exist. Two distinct steps therefore share the whole transcript on that interval.

For each of these steps, the second batch must supply every interior cut d=1,…,k−1, requiring time −(bk+d)u⁻¹ modulo N. Shared times between the two lists must use the same d by reduction modulo k. Equality then requires (bk+d)(u−u′) divisible by N, hence d even since the steps are distinct modulo N. At most k/2−1 times can be shared. The required union has size at least 3k/2−1, exceeding k−1+t. This contradiction gives the lower bound.

### ONE-240 · Correcting and testing the schedule

ONE-240a. The first implementation assumed every candidate cut changes the rate. At k=4 the first transcript 00000 gives A=1 on both sides of z=2. Merge them. ONE-240b. The second attempt reused N/P to separate groups. For 01000 the rates 5 and 13 modulo 16 remained ambiguous, yielding four distinct words from eight candidates. Moving that separator to N/P+k as in ONE-238 resolved the collision. The two failed attempts and diagnostics are retained in two_pass_initial.py, two_pass_initial.err, two_pass_diag.err, two_pass_merge.py, two_pass_merge.err and two_pass_merge_diag.err. No native control_outcome was returned.

Run python3 -B two_pass.py. For k=4,8,16,32 the first and second widths are (5,3), (10,7), (19,15), (36,31). All 256, 4096, 65536 and 1048576 canonical odd-step clocks respectively have distinct transcripts. These are construction tests. Optimality for 2≤h<14 remains separate from the large-ring theorem.

## More batches and the price of learning a rate

### ONE-241 · A complete reader in forty batches

For odd steps on M=2k^r sites with k=2^h, h≥2 and r≥2, a reader using r batches has total width

    rk + (r−1)(h−2).

Read a coarse ring of size 2k first, then enlarge by k at every step. To query time t on the 2n-site ring use time tN/n on the full ring, N=M/2. This gives step u mod 2n and phase floor(vn/N), preserving canonical orientation. At each enlargement 2n to 2nk the coarse step modulo 2n and coarse phase b are already known. In the preceding batch ask the fixed extra times 2,4,…,k/2 on the enlarged ring. Now repeat ONE-238 with N there replaced by nk. All candidate cuts still agree modulo k since k divides 2n. The initial bit place is 2n. The shifted separator t+k moves the cut by a nonzero multiple of k modulo nk since the step is odd and n is an even power of two. Its displacement modulo 2nk is common because the rates agree modulo 2n. Every internal comparison and the final top-bit argument carry over. Thus the first grid costs k readings and each enlargement k−1 plus h−1 extras, overlapping the extra times with the preceding batch.

For k=4 the total equals **2L−2**, the full adaptive optimum with L=2r+1. In particular the optimal 160 readings for 2^81 sites can be made in forty batches of widths 5,4,…,4,3. For even L≥4 start instead with a ring of size four, n=2. The two first grid probes suffice by ONE-235. The same k=4 refinement works since k divides 2n and n≥2 is even. Each enlargement adds four probes, attaining the same optimum.

### ONE-242 · Batch replay

Run python3 -B many_pass.py. It tests all 4096 canonical odd clocks for k=4,r=3 and all 65536 for k=4,r=4. A seeded 100 cases each at (k,r)=(8,3),(16,4),(4,40) took respectively 26,70,160 probes. This demonstration tabulates coarse states and explicitly tests the few remaining candidates per enlargement. It measures observations, not runtime optimality.

### ONE-243 · Three batches to within an additive constant

For k=2^h tending to infinity, N=k³, binary M=2N and odd step, the minimum worst-case total with three batches is

    3k + 2h + O(1).

Equivalently the overhead over 3k divided by h tends to two. ONE-241 gives 3k+2h−4. Here is the lower bound. A phase cut is an interior point where one binary probe changes its answer as phase increases at fixed step. We may remove duplicate probe times modulo N within a batch since their answers are identical or complementary.

**First grid.** Assume total at most 3k+2h. By ONE-237 and the arithmetic-geometric mean inequality, the first width k+s must satisfy

    k³ ≤ (k+s) (k+(2h+2−s)/2)².

Thus s=O(√(kh)). Indeed the three factors have sum 3k+O(h) and product at least k³. Dividing by k first gives convergence of all factors to one by strictness of the maximum product at equal factors. Taking logarithms with log(1+x)≤x−x²/4 for small x then bounds the sum of squared deviations by O(kh). The same argument applies on any branch with a full coarse phase interval left, using its phase capacity for the last two widths.

All first gaps under every odd dilation are bounded by G=(k+(2h+2−s)/2)², since the remaining budget must handle every phase in that gap. Total slack (k+s)G−k³ is O(hk²). Therefore at most O(h) gaps are ≤k²/2, giving O(h²) close pairs as in ONE-239. Each pair in different classes modulo k² has probability at least 1/k of being this close. All but O(h²) times lie in one class. A missing grid point has probability at most O(h²/k) of any outsider landing within distance strictly less than k². Its absence would force a gap ≥2k² under some dilation, impossible. Translate to make the grid the multiples of k². In particular s≥0.

Take the k²/2 rates U in [0,N) congruent to 1 modulo 2k. One of the k intervals of length k² in [0,N) has no interior extra cut for at least (1−s/k) of these rates by averaging. Grid answers are common there. Fixing all first answers retains a family of size at least (1−s/k)k²/2^(s+1) on that whole interval. Write its phase as b k²+z with 0≤z<k². We now work on this first transcript. Let n be the second width and l the maximum third width there. Then

    n+l≤2k+2h−s,    (n+1)(l+1)≥k².

Hence n,l=k+O(√(kh)), s≤2h+2, and at each retained rate all but O(h) second probes must have an interior cut. Indeed there must be at least k²/(l+1)−1 such cuts and n+1−k²/(l+1)=O(h).

**Grouping rates by geometry.** The next lemma (ONE-244) keeps at least a constant fraction of the rates, all congruent modulo k². Denote this group by C. Thus

    log₂ |C| ≥ 2h−s−O(1).

For a given second time, an interior cut for any member of C has the same position for every other member where it occurs, by reduction modulo k². The active subset of C is empty or a residue class restricted to C. Indeed with U=U₀+k²j, the unique allowed interior position imposes one linear congruence on j modulo k. The subsets are consequently nested or disjoint, because all moduli are powers of two.

**Information and phase cost.** Cut the phase interval at all possible second cut locations in C. There are at most n, so some subinterval has integer length D≥k²/(n+1)=(1−o(1))k. On this subinterval each rate has one second transcript.

No two rates in C can share a second transcript here. Each would require D−1 interior threshold probes in the last batch. At a shared time the cut positions agree modulo k², hence exactly (for D≤k²). Such a time must be even since U≠U′ modulo N. At most half the interior positions rounded up are even, so the union needs at least 3(D−1)/2−1 times, exceeding l.

Order the n second probes by increasing P_i=N/gcd(N,k²t_i), where t_i is the time of probe i. Write each rate as U₀+k²j. All members active at i agree on j modulo P_i. Consequently their sites at all earlier probes and i agree modulo N, since the P_i are ordered powers of two. On our chosen common subinterval, their first i answers have at most two patterns. Indeed varying j by P_i adds a fixed multiple of N to every one of those sites, so only the parity of the number of such changes matters. The remaining n−i binary answers now bound the active subset size by 2^(n−i+1), by distinctness of the transcripts.

Every member needs at least A=ceil(k²/(l+1))−1 active cuts. Therefore each occurs in some active subset indexed i≥A. Adding the geometric bounds gives |C|≤2^(n−A+2). Thus

    n+l ≥ log₂ |C| + k²/(l+1) + l − 3 ≥ 2h−s−O(1) + 2k−4.

Adding the first width k+s gives the claimed bound.

### ONE-244 · A volume bound for shared cuts

Here is the geometric lemma used in ONE-243. Every retained rate U has cuts at k+O(√(kh)) second times. For any fixed number of rates all but O(h) of the n times are common active times. Write x_U(t) for their cut coordinates in (0,k²), satisfying

    x_U(t) ≡ −b k² − Ut mod N.

For each rate these coordinates are distinct since its step is odd and query times are distinct modulo N. Any d-dimensional determinant formed from differences of points in d such coordinates is divisible by N^(d−1). Indeed each coordinate row is a fixed multiple of the same time difference row modulo N. Expanding the determinant leaves at most one such row and at least d−1 factors of N.

Three coordinates on their common active times must be coplanar for large k. Otherwise triangulate their convex hull using every point. Each tetrahedron has volume at least N²/6, while the containing cube has volume k^6=N². This permits at most six tetrahedra, incompatible with k+o(k) vertices. Such a triangulation can be obtained by starting with a simplex and inserting points, subdividing incident cells for points on or inside them and coning visible faces for exterior points. The same argument in the plane gives triangles of area at least N/2.

Fix one reference rate U. First consider those V for which the pair (x_U,x_V) is collinear on at least n−Ch times, where C is a sufficiently large fixed constant to cover the losses from any three rates. The slope p is finite and nonzero. The range of either coordinate is at least k²−O(hk), since the maximum phase gap is l+1=O(k), including endpoints, and only O(h) cuts were removed. Thus |p|=1+O(h/k). Compare any two such slopes on the intersection of their time subsets. Since the two ordinate coordinates agree modulo k, the slope difference is an integer multiple of k/D, where D is the gcd of the reference coordinate differences on this intersection. Distinctness gives D≤(1+o(1))k. Thus different slopes are separated by at least 1−o(1), leaving at most one slope of each sign.

If any other rate V exists, fix it. For each third rate W, the shared points in coordinates U,V are noncollinear by this choice. Their projection spans area at least a constant times k⁴ by planar triangulation with k+o(k) vertices, each triangle of area at least N/2. A triangle of area comparable to k⁴ exists among the points. Indeed choose a diameter for a base, then the maximum height bounds the entire area by twice base times height. Coplanarity now gives

    x_W = p x_U + q x_V + r

on their common times. The triangle just found bounds |p|,|q| by constants by solving the two difference equations. The reduced denominators divide every nonzero projected difference determinant divided by N, by Cramer's rule and the divisibility of all two-coordinate determinants. Their gcd is bounded by a constant since every triangle in the planar triangulation has area at least that gcd times N/2 and total area at most k⁴. Thus only a bounded number of slope pairs occur.

Within each of the resulting boundedly many classes of equal slopes, two rates W,W′ have cut coordinates differing by a constant on k+o(k) shared times. Hence (W−W′)(t−t′) is divisible by N there. All these times agree modulo D′=N/gcd(N,W−W′), and so do their cut coordinates for W. Distinctness and the interval length give D′≤(1+o(1))k. Being a power of two it is at most k. This forces W≡W′ modulo k² as required. Choosing a largest class finishes the lemma.

### ONE-245 · Earlier routes to the information bound

An initial idea was to bound the number of independent binary sign vectors on common active times. If d differences of rates from a fixed reference give independent vectors over two symbols there, each time times each rate difference is within N/k of a multiple of N, with the multiplier parity giving the bit. For fixed r and N=k^r, take d=r+1. If the differences are represented in (−M,M), combinations with each coefficient in 0,…,floor(k/(4d)) have O(kM) possible integer sums, which alone is insufficient at d=r+1. At d=r+2 there are more combinations than sums for large k. Subtract a collision and divide out common powers of two, keeping an exact zero integer relation. At each common time the accumulated error is less than N, forcing an even binary relation with some odd coefficient. Thus rank is at most r+1 for large k. This approach leaves both the common-time requirement and the order of the cuts unresolved.

ONE-245a. A second route in ONE-243's high-rate group sought to maximize log₂|B| plus the number of cuts shared by all members of a subgroup B. Many shared cuts may be obtained by making B small. The initial inference retaining the group's original size was unjustified. A repair is to note that only O(h) probes can be active on less than half the group since each member misses O(h) probes. A member outside the union of active subsets of relative size below 1/h² exists. Its active sets are nested so their intersection retains at least a 1/h² fraction with all its cuts. Along with the O(h) preliminary slope count from the individual slope formula (p−1)D divisible by k with D≤(1+o(1))k and |p|=1+O(h/k), this gives loss O(log h). Comparing slopes on common times and summing ordered capacities instead gives ONE-243's constant loss. The exact constant and the result for arbitrary fixed r≥4 remain open here.

## Ten bins can recover the step for free

### ONE-246 · The sharp threshold

Let K be even and at least four. On a ring M=K N with N=2^p, p≥0, assume an odd site step u and arbitrary start v. Read the index of the bin of N sites at each chosen time. The minimum worst-case number of adaptive readings for exact recovery of both integers is

    p+1   if K≥10 and p≥2,
    p+2   otherwise.

With a known step, the phase alone requires p+1 probes. The first reading leaves N possible sites. Every subsequent reading has at most one threshold in that bin. Since the step is odd, its multiples realize every shift modulo N, so bisection attains this cost. The ten-bin result therefore identifies an unknown step without increasing the worst-case number of observations.

### ONE-247 · One probe does two jobs

Read time zero, giving y, and write v=yN+z, 0≤z<N. Subtract y modulo K in every following answer. Suppose the low step residue a=u mod (K·2^j) is known, along with d=floor(2^j z/N). To advance one level put B=2^(j+1), choose h odd satisfying

    ha ≡ −(2d+1) mod B,    t=hN/B.

This cuts the current phase interval exactly in half. The two lifts of a modulo KB differ in their answers by K/2 because h is odd. Thus the possibilities after subtracting floor((ha+2d)/B) are 0,1,K/2,K/2+1, all distinct. One reading gives both the step bit and the phase bit. An initial time N supplies a at j=0 for the p+2 construction.

To save this initial step probe, take p≥2. Read time N/2 and call the corrected label q. There are two branches,

    u ≡ 2q+1 mod 2K,  z in the lower half,
    u ≡ 2q−1 mod 2K,  z in the upper half.

Choose h=7 for even q or 5 for odd q and read hN/4. The two branches have ha congruent to 3 and 1 modulo 4, respectively, so both phase halves are bisected. Their lower possible labels differ by (h−1)/2 modulo K/2. This is 3 or 2, separating the two adjacent pairs around a circle of size K/2≥5. The higher lift in each branch adds K/2. Thus the third observation identifies the step modulo 4K and the phase quarter. Continue from j=2.

### ONE-248 · Why eight bins miss

Translate the first query to zero without changing the unknown-step problem. At p=0 or 1 the p+1 bound leaves too few transcripts. After the first answer there are KN²/2 possible clocks but only K^p remaining transcripts when p≤1. For p≥2, attaining p+1 would require a perfect binary bisection at every remaining probe for each compatible fixed step. Otherwise one child contains too many phases. In particular at level j=1,…,p the time must be hN/2^j with h odd, since the phase threshold is an odd multiple of N/2^j and u is odd. Each surviving step residue modulo K·2^j admits all its lifts with a whole dyadic phase cell of length N/2^j.

At the first bisection the K possible odd step residues modulo 2K each yield two labels. Some answer retains two distinct residues. For K=4 or 6 any two such residues can remain together at the next bisection. Each offers an adjacent pair modulo K/2 plus both lifts in the full alphabet, because raising its step by K·2^j shifts the next reading by K/2. Two adjacent pairs on a circle of size at most three always intersect. Repeating to the last reading leaves distinct clocks.

For K=8 choose the first bisection answer zero after the initial subtraction. With time hN/2 take opposite residues ±h⁻¹ modulo 16. The positive one admits the low half and the negative one the high half. Maintain two distinct residues with mirrored phase cells under z↦N−1−z and step sum divisible by 4·2^j. At the next probe the sum of the two corrected labels for mirrored phases is constant modulo eight for fixed lifts. Indeed the sum of the step displacements in bin units is an even integer E, and floor(x/N)+floor((N−1−x)/N)=0 for integer x. Modulo four, choose a response r from the first adjacent pair with 2r≡E mod 4, always possible by parity. The mirrored phase then gives the same response modulo four. We may change either lift by 8·2^j to match modulo eight, preserving mirror cells and making the step sum divisible by 4·2^(j+1), as it already was before the change. This leaves distinct residues until the end. Thus perfect bisections cannot resolve the clock at K=8.

### ONE-249 · Complete small examples

Run python3 -B multibin.py. It checks every odd step and every site phase for even K=4 through 20 and p=0 through 4. At p=4 the first three K choices use six readings and the others five. At p=80 the tested step 2^79+11 and start 2^80+123 take 82 readings for eight bins and 81 for ten or twelve. All reported counts include time zero.

## An odd number of bins

### ONE-250 · Why perfect bisection stops

For odd K≥3, N=2^p with p≥1 and M=KN, take odd steps. Recovery requires at least p+2 readings. The p=1 case follows from counting. At p≥2 an attempt with p+1 needs perfect bisection as in ONE-248. The first such probe has time hN/2 with h odd. Whatever answer it obtained, two step lifts separated by 2K survive with the same phase interval. But time h′N/4 with h′ odd shifts the threshold by half a bin between those lifts since K is odd. It cannot bisect the same half-bin in both cases. At p=0 the first reading gives phase and the next gives step, with the single possible odd step at K=3 requiring no second reading.

### ONE-251 · An exact wide-sensor reader

When K≥2N+1 and p≥1, p+2 readings suffice. Take y at time zero and subtract it from future answers modulo K. Let e be the odd one of (K−1)/2,(K+1)/2, hence a unit modulo 2K. Choose h=e⁻¹ modulo 2K. The measurement q at hN/2 places the rate in two possible classes

    e(2q+1) mod 2K for the low phase half,
    e(2q−1) mod 2K for the high phase half.

At time one, an answer w places a representative of the step in [wN−(N−1),(w+1)N−1]. Its width 2N−2 is less than the minimum separation K−1 of the two classes around the circle, so there is only one possible step and phase half. Finish with p−1 phase comparisons. The calculation works directly with gates including their left endpoints.

### ONE-252 · Learning a coarse clock first

For any odd K the following adaptive construction takes at most

    p + log_K(2^p) + O(log* p)

readings for fixed K as p grows. Here log* counts repeated base-two logarithms until bounded. The idea is to let a small copy of the same problem give a programmable bin offset.

Choose s=min(p,max(4,bit_length(p))) and B=2^s. For the base sizes solve directly. Start with time zero and time N, determining the first bin y and the step mod K, hence mod 2K by oddness. At p≥1 the half-step time N/2 supplies the phase half. Given the step mod K·2^j and a phase interval of width 2^(−j) in bin units for j≥1, time N/2^(j+1) distinguishes the two lifts. They are shifted by K/2 bins, at least 1.5 around the circle, while uncertainty is less than half a bin in site coordinates scaled to bins. Their possible labels are disjoint. The next phase bit follows by placing a midpoint cut with the now known step modulo 2^(j+1). This uses 2p+1 readings at p≥1.

At larger sizes first solve the ring with KB sites by scaling its query times by N/B. This gives a=u mod KB and an interval [L,R] for the remaining start z=v−yN of length N/B sites. One may reuse time zero. In the direct variant use the base algorithm at size s. In the recursive variant call the whole construction there.

Now time one gives a representative interval [lo,hi] for u of width at most N+R−L, with u≡a mod KB. Stop rate refinement when just one such integer remains. Otherwise choose

    t=floor((M−1−(R−L)−K N/B)/(hi−lo)).

A probe at t+jN/B has known extra displacement j(N/B)a mod M. Choose j modulo B so that floor((t lo+L)/(N/B))+ja vanishes modulo B, possible since a is odd. The shifted lower edge is then less than N/B past a bin boundary. The shifted upper edge is strictly less than K bins from that boundary by the choice of t. Thus the observed label specifies an unambiguous lifted bin. Subtract the known shift and intersect with the resulting linear step bounds using z in [L,R]. The new width is at most (N+R−L)/t. Once the step is known, p−s ordinary threshold readings recover z.

For the cost put D=N+R−L and ρ=(M−1−(R−L)−KN/B)/D. Successive t starting from one grow at least by the recurrence t′≥ρt−1. Here ρ≥(K−(K+1)/B)/(1+1/B)>2 for B≥16, K≥3. Hence after j further calls t≥(1−1/(ρ−1))ρ^j. It suffices to exceed D/(KB). Since B≥p when s<p, log ρ=log K+O(1/p). The number of rate probes at this stage is ≤(p−s)log_K 2+O(1). The recursive costs telescope with only a bounded extra cost per level. Using the direct coarse variant instead gives O(log p) in the remainder. These bounds count measurements, independent of bit-operation costs.

### ONE-253 · Reproduction and an accounting correction

Run python3 -B odd_bins.py for the direct coarse version. The tests use K=3,5,7,9,11,15 and the p values listed in odd_bins.txt, every odd-step clock for M<80 and seeded samples otherwise. At K=3 and p=1000 the ten cases took 1636 to 1637 probes. The pre-recursion output is retained. Run python3 -B odd_more.py for wide sensors and recursion. The wide cases take K=2N+1 and 2N+3 through p=4, enumerating all odd steps and phases. ONE-253a. At p=0 the test program initially printed floor(M²/2) as the number of clocks even for odd M. The loops actually used M floor(M/2). The first two printed counts 4 and 12 in odd_more_old.txt were corrected arithmetically to 3 and 10 in odd_more.txt and the print formula fixed. No native control_outcome was returned. At p=4096 the three seeded recursive cases at K=3 took 6685,6683,6684 probes, respectively. The exact general odd-bin optimum remains open.

## One false reading on a binary ring

### ONE-254 · A wrong step turns into a signed power of two

On the binary M=2^L site ring with L≥2, odd step and an arbitrary start, permit one adversarially false binary answer anywhere, including during a check. Repeated probes count separately. Reconstruct the clock up to reflection as in ONE-233. The optimum is

    2L−2 + log₂ L + O(1).

A useful feature is that an early lie, though it changes later probe times, still has a simple arithmetic signature.

Let N=M/2, H=M/4. Write the canonical phase yN+z with 0≤z<H. Establish y by asking twice at zero and breaking a tie by a third reading. Subtract y from later answers modulo two. Use the L−1 rate probes from ONE-234 as if there were no lie, obtaining an odd estimate A. Write b=u A⁻¹ modulo M for the true step relative to the estimate. In probe j at time hN/2^j the multiplier h is the inverse of A modulo 2^j. Since b is odd, multiplication by b preserves the parity contribution from the multiple of 2^j in hA. The response differs from the one encoded in A exactly when bit j of b differs from

    C_j = floor((b mod 2^j)/2^j + z/N).

In particular C₁=0. Put D_j=(b mod 2^j)−2^j C_j. From j to j+1 the change is 2^j times (bit_j+C_j−2C_{j+1}). If bit_j=C_j the next carry is the same. Indeed when both vanish the next fraction is halved, and when both equal one it is averaged with one. Thus a truthful probe makes no change. A lie gives ±2^j. Starting at D₁=1 and reducing D_L modulo M gives

    b ≡ 1 + Σ_{wrong rate bits j} ±2^j mod M.

The identity holds for any number of rate errors when y is correct. For one lie there are just the hypotheses b=1 or b=1±2^j, 1≤j<L. Subsequent normalized time t means asking at t A⁻¹ modulo M, so its corrected answer measures the half occupied by bt+z.

### ONE-255 · An exact locator made from sevenths

Test j=1 through min(4,L−1) in increasing order with normalized time M/2^(j+1). A higher error contributes an integer turn and the error at j contributes a half turn of either sign. The baseline answer is zero. Confirm an unexpected one once. Two ones certify the rate error and mean every later answer is truthful.

If still unresolved and L≥6, all surviving b equal one modulo 8. Time 3M/8 tells whether z≥M/8. In that case replace the next normalized times t by H−t. For a real rate error this reflects the effective phase to H−1−z since bH≡H modulo M and the two bins are preserved by the reflection N−1−x. Thus the effective residual lies below M/8. If this folding decision itself is wrong, b=1 and either choice still gives baseline zero at the following times.

For d=1,2,4 and 5≤r≤L define

    T(d,r) = 5M/32 + 2^(L−r) floor(2^(r−5)d/7).

First ask the three times with r=L. The unshifted position including the folded residual is between 5/32 and 5/32+1/56+1/8 in turns. For j≥5 the additional shift before applying its sign is the binary truncation to L−j places of

    (2^(j−5)d mod 7)/7.

The three possibilities are cyclic permutations of 1/7,2/7,4/7. The first never flips the label for either sign. The last always flips it since its truncation is in [1/2,4/7]. The middle one may do either. Confirm the first positive as above. If positives occur, the primary d is the unique positive index whose double modulo seven is absent from the positives. This is the one producing 4/7. If none are confirmed there was no rate error.

For the primary index ask the same probe with fewer retained bits r. When j<r the shift is still a truncation of 4/7 with at least one bit and the answer remains one. When j≥r the shift is integral and the answer is zero. Binary search locates j exactly. For j<L−1 the two possible signed ratios first differ at bit j+1. The corresponding ONE-234 bit test, using the common low bits, distinguishes them. At j=L−1 the signs already coincide modulo M. Multiply A by b and finish by ordinary phase bisection.

### ONE-256 · Reserving the same budget for a late lie

When no rate error is detected the phase comparisons may still contain one lie. For corrected step u ask time (N−d)u⁻¹ modulo M after subtracting y to test z≥d. Store possible sites as intervals with zero or one disagreement. With r comparisons left assign weights r+1 and 1 per site respectively. Between the two possible next branches the total weight W is conserved when decreasing r by one. A clean site contributes r on its truthful side and 1 on the other, and a spent site contributes 1 on its truthful side only. So choose a nearest threshold to half the total of the differences, using r−1 and 1 as the two weights for selecting the threshold. Each child has weight ≤W/2+max(r−1,1)/2.

Start with q=log₂ H+bit_length(log₂ H+2)+1 comparisons. Then (q+1)H≤2^q (write m=log₂ H and use bit_length(m+2)≤m+2). At the leaves the weight is at most 1+Σ_{r≥1}max(r−1,1)/2^r=5/2. If all differences vanish at r=1 only clean sites remain and the same bound applies after any final comparison. There are at most two candidates. Three repeats of a separating threshold suffice. This is implemented by phase in lie_ring.py.

The adaptive lower bound for n total binary answers is 2^n ≥ 4^(L−1)(n+1). Pad shorter paths and distinguish the no-error transcript and all n possible single flips for each canonical state. The first divergence distinguishes different flip positions even under feedback. The upper bound uses L−1 step probes plus time zero, a bounded number of verification probes and at most ceil(log₂ L) location probes on the spent branch. Both branches use L−2 phase probes plus at most log₂ L+O(1) extra on the unspent branch. This gives ONE-254.

### ONE-257 · Reproduction, earlier locator and control

Run python3 -B fast_lie.py. It injects one false answer at each possible position of the clean transcript, also retaining the clean case. This covers every single error path since all earlier answers are truthful. All canonical states through L=6 and eight seeded states per larger tested L (including boundary phases) were checked. In fast_lie.txt the columns give L, number of replays and maximum probe count observed. At L=160 the 2688 replays used at most 337 probes. The count lower bound there gives at least 327.

The earlier working locator in lie_ring.py used normalized times near 1/48 and 1/96 of a turn. For 5≤j≤L−7 the shifts before sign are within 1/128 of 1/3 and 2/3 in alternating order. Folded phase below 1/8 makes the smaller positive shift stay in the first half and the larger reach the second, with the roles reversed for negative sign. Truncation after r bits retains this separation for j≤r−7 and eliminates the shift for j≥r. The search keeps the uncertainty strip and directly resolves remaining candidates by bit probes. Edge positions were checked separately. At L=160 the earlier test used up to 387 probes (lie_ring.txt). An intermediate verification idea used three sevenths with base M/8 and no fold, sufficient for detection since the 4/7 shift works throughout the original phase range. The shifted base and fold of ONE-255 also identify the primary index.

ONE-257a. The first implementation mistakenly expected a complement under phase reflection. The clean case L=12, step 319, phase 2560 then returned (2367,2561). The reflected reading preserves the bin. Changing the baseline to zero fixed this in lie_ring.py. See lie_ring_old.py, lie_ring_old.txt and lie_ring_old.err. No control_outcome was returned by the local tests.

## Any fixed number of false readings

### ONE-258 · A sharp leading cost of error correction

For odd step on the binary 2^L ring, allow e adversarially false replies in total, e≥1 fixed, with repeated measurements allowed. To recover the whole record the optimal number of adaptive probes is

    2L−2 + e log₂ L + O_e(log log L).

The lower bound is 2^n≥4^(L−1) Σ_{i=0}^e binom(n,i) by the same transcript count as ONE-256. The upper construction uses the sparse signed error in ONE-254. Its essential saving is that **each logarithmic search is paid for by a different false reply**. A search can fail, and even a failed search uses only the allowance needed for the lie that caused it.

This is observation complexity. In many_lies.py probe selection can enumerate order L^e correction terms, and the constants can be large. Use fast_lie.py for the single-error case. The following argument specifies the algorithm, including its choices when a comparison is ambiguous. Robust tests denoted as exact here repeat 2e+1 times and use majority.

### ONE-259 · A reusable phase subroutine

For H consecutive ordered possibilities with f lies still allowed, comparisons of the form z≥d suffice in

    log₂ H + f log₂(log₂ H+2) + O_f(1)

queries. Generalize ONE-256 with weight V(r,c)=Σ_{i=0}^c binom(r,i) for c remaining lies at a site with r tests left, zero for negative c. Choose the least q with H V(q,f)≤2^q. The cost estimate follows since V(q,f)=O_f((q+1)^f). Each site splits into weights V(r−1,c) and V(r−1,c−1), difference binom(r−1,c). Choose the threshold nearest a half split of the differences. When they all vanish any threshold suffices. Starting with normalized weight at most one, the final candidate count is at most

    1 + Σ_{r≥1} Σ_{c=0}^f binom(r−1,c) / 2^r = f+2.

For each c the inner series sums to one by differentiating the geometric series. Finish on this bounded list by majority comparisons. The implementation phase keeps constant-budget subintervals. It works also for coarse cells if their boundaries can be tested.

### ONE-260 · Localizing a short block of rate bits

Keep M=2^L, N=M/2, H=M/4 and normalized times, A,b,z as in ONE-254. Obtain y by majority and the L−1 rate bits by single probes. If k of these bits received lies, then b−1 has a signed power representation of weight at most k modulo M. Use its nonadjacent form, generated from the low end by stripping zeros and choosing the odd digit ±1 so subtraction makes the remainder divisible by four. Discard indices ≥L. At index L−1 the sign is immaterial.

For completeness this operation never increases the minimum signed weight. Allow a sum of signed powers with duplicates. Cancel opposite signs and carry equal pairs, so minimum weight W satisfies W(2x)=W(x) and W(2x+1)=1+min(W(x),W(x+1)). The latter alternatives differ by at most one in weight by adding a unit. Hence an even integer costs no more than either adjacent odd integer. The odd digit rule selects an even quotient, achieving minimum weight by induction on absolute value with 0,±1 immediate. Apply this to any integer lift given by the error sum. Digits below index j are determined by the residue modulo 2^(j+1), since each uses only one bit of lookahead. This justifies truncation modulo M and the prefix operation.

Suppose the signed terms below l are known. The prefix b₀ includes the initial one. To learn through index h−1 use modulus Q=2^min(h+1,L). List b₀ plus every allowed signed correction in [l,min(h+1,L)), reduced modulo Q. This includes the one-bit lookahead and has O_e((h−l+2)^e) candidates. For l≥6 they all agree modulo four. Assume z known in a cell of width ≤M/128. With probes at multiples of M/Q one can discriminate this list in O_e(log(h−l+2)) actual readings.

Here are explicit separation bounds. For uniform t modulo Q the predicted label at normalized time tM/Q with phase fixed at the cell's left edge is a translate of a half interval on the Q sites evaluated at bt. For two different candidates the first complex Fourier coefficient in one candidate's frequency has magnitude 1/(Q sin(π/Q))≥1/π. For the other its absolute value is at most 1/6. Indeed the frequency after reindexing by the other odd step is odd and neither 1 nor −1 modulo Q (the latter excluded by common residue mod four). Sum the geometric series and use sin(πx)≥2x on [0,1/2]. Thus the labels disagree at least 1/π−1/6 of the time by the triangle inequality. Each phase cell can cause ambiguity on at most 2/128+2/Q of the times. In the uses here Q≥128. After both allowances, more than 0.08 of the times still separate each pair unconditionally.

If n≥2 candidates remain, the expected number of separated pairs exceeds 0.08 n(n−1)/2≥0.02 n². A split with ≥0.01 n² separated pairs exists and leaves at most 0.99n on either answer, counting ambiguous candidates on both sides. Select a time meeting the latter check and take a majority. No phase choice is discarded on an ambiguous prediction. This gives the logarithmic cost. Sampling times until the check passes has bounded expected trials under independent uniform proposals, since the pair count is at most n². The script uses seeded proposals. Exhaustive enumeration is a finite alternative requiring no additional measurements.

### ONE-261 · Prepare a phase reference

Set w=bit_length((1+2L)^e)+9, δ=2^(−w) and m=min(L,w+4). Work first with the low min(7,L) bits of b. They are read by ONE-234 with majority using the known canonical half of the first bin. They allow the matching initial phase cell of width M/2^min(7,L) to be read by majority threshold tests at times on this same grid. If L>7, use ONE-260 to recover the signed terms below m, starting with those below 6 from the seven known bits. Then use ONE-259 with e lies to determine the phase cell of width M/2^m. This costs m−2+O_e(log(m+2)) phase and preparation probes. Partial knowledge b mod 2^m suffices to ask every comparison at a cell boundary because the required normalized time is a multiple of M/2^m. The remaining phase search will cost only L−m binary levels before lie overhead.

### ONE-262 · Two probes for an entire block

Consider an interval [l,h) of unknown signed terms, l≥m. Terms below l are known, with odd prefix b₀ of absolute value at most 2^l. Higher terms from h on will have no effect at times on denominator Q=2^h. For h−l≤w+4 use ONE-260 directly. Otherwise let D range over the nonzero allowed signed sums supported in [l,h). There are at most (1+2L)^e such sums, including any nonempty subcollection of the actual terms. None vanishes modulo Q by its least nonzero bit.

Work in turns for this paragraph. Choose one odd v modulo 2^(h−l) so that every Dv/Q modulo one either equals 1/2 or stays at least 8δ from both zero and 1/2. This is possible by counting. For each D the fraction is uniform over odd numerators on a dyadic denominator under uniform odd v. Denominator two always passes. At larger denominators q the test can fail only if 1/q≤8δ. At most 32δq+4 numerators are in the forbidden arcs, a fraction at most 128δ of odd numerators. The union bound is strictly below one by the choice of w.

Use two normalized query fractions x=v/Q+j/2^l with j selected separately. If z₀ is the known lower phase endpoint in turns, choose b₀x+z₀ modulo one immediately below each target ±3δ in this grid of spacing 2^(−l). Oddness of b₀ permits both choices. The phase uncertainty and this rounding are each ≤δ/16. All D give the same displacement Dx at both tests since they are divisible by 2^l. If the correction is zero, the signs are those of the two opposite sides of zero. If nonzero, the signs either both lie in one half away from boundaries or are both reversed by a half turn. Thus one majority test on each side detects exactly whether the block is empty.

### ONE-263 · Finding a nonzero term with no monotonicity assumption

Take an endpoint x giving an unexpected answer. Truncate its binary fraction after r places to x_r. At r₀=l+w+4, an unexpected answer already implies a term in [l,r₀), since higher terms are invisible and the base contribution changes by at most δ/16. Otherwise x_{r₀} and x_h give opposite answers. Bisect this interval of indices, maintaining two stored endpoint answers that differ. Only a single new reading is needed per midpoint. The sequence between the endpoints can be arbitrary.

At adjacent indices u−1,u verify both by majority. Equal true answers mean some single midpoint reply was false. Charge this attempt to that lie and restart with the verified outer endpoints. Different true answers force a term in [max(l,u−w−4),u). Indeed otherwise both truncations see just the prefix b₀ and the same lower signed terms. The magnitude of their combined coefficient is at most 2^(u−w−4) when the stated interval starts above l. When it starts at l, use |b₀|≤2^l and u>r₀. Both truncations change the corresponding full-x value by at most δ/8, too little to cross a boundary by ONE-262, including its exact half-turn case. This contradicts the verified difference.

Recurse on the lower interval first to obtain the prefix for the located short block. Read that block with ONE-260 and recurse above it. Located blocks are disjoint and each contains at least one nonzero signed digit. Thus at most k searches succeed, and failed attempts consume distinct lies outside the rate probes. If c counts successful locations and failed attempts combined, then c≤e and it is safe to allow e−c further lies for the final phase search. The number of short leaves, empty tests and majority endpoint checks is bounded in terms of e. Overall the long searches take at most c ceil(log₂ L) single probes. All short discriminations together cost O_e(log log L) since the block widths are O_e(log L). The remaining phase overhead in ONE-259 is at most (e−c)log₂ L+O_e(1). Adding the L−1 original step probes and the phase levels from ONE-261 yields ONE-258.

### ONE-264 · Replays with multiple lies

Run python3 -B test_many_lies.py and python3 -B lie_stress.py. The first tries every pair of early rate errors at all canonical states for L=3 through 5 (16,192,1536 replays). L=2 has no pair. It also tries clean and planted errors up to e=3 on larger seeded instances. The columns in test_many_lies.txt give L,e, step, phase, the one-based altered replies and the result (probe count and diagnostics). For example at L=160 the two errors at replies 49 and 144 were both located. At L=128 errors 58,95,105 used two locations for three lies. The run took 794 probes, including majority checks. Several nearby errors can share one location.

The stress script exhausts possible adaptive lie positions in the ordered phase search for H=1,3,8,13 and e=1,2,3. The respective totals are 176,1184,7863 replays. At L=96 with a false answer at position 90 it then tries a second lie at every subsequent position on the otherwise truthful continuation. All 350 cases recover the clock. Positions 252 through 256 each caused a verified failed interval search followed by a successful restart. The first test harness failed before the phase enumeration because the true position variable was outside the nested function scope. Passing it explicitly corrected this in lie_stress.py (ONE-264a, lie_stress_setup.err). No control_outcome was returned by these local checks.

## Two batches with false answers

### ONE-265 · From ordered comparisons to clock phases

The ordered-group prices in the run's THREE-143 suggest a test on a ring, where a probe has two antipodal edges and an unknown step permutes their order. The following derivation is self-contained. Allow b≥1 false individual replies total, with repeats counted. Let

    w=2b²+2b+1,    a=2^h,    k=wa,    N=ka,    M=2N.

Measure binary half-turn labels. For a **known unit step** (coprime to M), the exact two-batch minimum is 2k−1 for fixed b and all sufficiently large h. With an unknown unit step and recovery of the full sequence the optimum is

    2k−1 + Θ_b(log a).

The hidden-step overhead is at least h+floor(b/2) log₂ h−O_b(1). This gives a family where the leading ordered price survives the unknown step, with a necessary new cost at the next scale.

### ONE-266 · A triangular phase law

For a fixed unit step, n first times give n thresholds modulo N. Sort them including multiplicities, with gaps z_i adding to N, and continue periodically. Crossing one threshold toggles one answer, and in n consecutive crossings every first query toggles exactly once. Coincident toggles can be ordered arbitrarily with intervening arcs of length zero. A transcript after any fictitious intermediate toggle is a permissible attacked word when it differs from a true one in at most b bits.

Take n>4b. Consider the first word associated with arc j. Every site in arc j+d, |d|≤b, could have produced this word at cost |d|, leaving allowance b−|d|. The indicated arcs together span at most N sites. For two adjacent candidate phases with allowances r,s, the second batch must distinguish them in at least r+s+1 positions. Otherwise a word within both allowances exists. Each second probe cuts at most one such adjacency. Consequently its width must be at least

    Σ_{d=−b}^b (2b+1−2|d|) z_{j+d} − 1 − E_j,

where E_j is the sum of the allowances at the two outermost sites. It is at most 2b and equals zero when both endpoint arcs have positive length. Empty windows give a trivial bound even if the corresponding first word cannot occur. This is just adding the adjacent requirements. Conversely placing those required multiplicities at consecutive cuts separates every pair, since the intervening allowances contribute nonnegatively. The triangular weights sum to w.

For n=k choose the regular times ia, 0≤i<k. Unit multiplication preserves this threshold grid, so all arcs have size a. For any damaged word find one arc j within b errors. Every compatible arc is within circular distance 2b of it on the full 2k-cycle since crossing d≤k arcs changes d distinct bits. On the 4b transitions from j−2b through j+2b orient each affected bit so a transition increases it from zero to one. Add the observed ones among these bits to j−2b to obtain a center index. Its distance from any compatible arc is at most the number of actual first errors at that arc. Using the triangular budget around this center therefore covers all possibilities. The second width is exactly wa−1=k−1, including malformed first replies.

### ONE-267 · Stability of the triangular average

For a reader of total cost ≤2k−1+J, with 0≤J=O_b(log k), write n=k+s. The single-phase bound n(n₂+1)≥N already forces n of order k, so n>4b eventually. Average ONE-266 over j to get

    n(k−s+J+2b) ≥ wN = k².

Hence s=O_b(√(k(J+1))). More quantitatively if P is convolution by the triangular coefficients, all Pz entries are bounded above by k−s+J+2b. The sum of nonnegative slacks is O_b(k(J+1)). The same order bounds the sum of absolute deviations of Pz from its mean, by the triangle inequality.

The cyclic inverse of P has bounded absolute row and column sums depending only on b. Indeed its symbol on the unit circle is |1+X+…+X^b|²+|1+X+…+X^(b−1)|², strictly positive as consecutive geometric sums have no common root. Factor the Laurent polynomial and expand each reciprocal root factor in the geometrically convergent direction on the unit circle. Their finite product has absolutely summable coefficients. Folding them modulo n gives the claimed cyclic inverse. Thus

    Σ |z_i−N/n| = O_b(k(J+1)).

In particular only O_b(J+1) gaps can be ≤a/2 or ≥3a/2. For a known step take J=0. The number of zero arcs is O_b(1), so the average of E_j is O_b(1/k). The total cost is at least n−1+k²/n−O_b(1/k)≥2k−1−O_b(1/k). Integrality and ONE-266 give the stated exact minimum.

### ONE-268 · Hidden steps force the whole grid

With unknown step the gap estimate holds for every unit multiplication of the first times modulo N. The sum alone does not rule out one missing node. The following stronger argument uses the position of a gap as well as its size.

First at most O_b((J+1)²) pairs can be at circular distance ≤a/2 under any unit multiplication, by the short-chain count of ONE-239. To control common divisors coming from w, first choose a fixed power of two Q≥w and set a′=a/Q for large h. Each difference d not divisible by a′ has g=gcd(d,N)≤wa′/2≤a/2. Under a uniform unit multiplier the image is g times a uniform unit modulo N/g, since reduction onto those units is surjective with equal fibers by prime powers. The probability of landing within a/2 is at least c_b/k. Indeed the count of positive integers up to a/(2g) coprime to N/g is bounded below by a constant times that length. Group periods of 2w and use the integer one for short intervals. All primes involved divide 2w.

Counting cross pairs as in ONE-239 shows that all but O_b((J+1)²) probes lie in one class modulo a′. This statement persists under every unit multiplication. For each multiplication all but O_b((J+1)²) gaps are therefore **exactly a**. Except at the outsiders the gaps are multiples of a′. A different multiple differs from N/n by at least a′/2 eventually, so ONE-267 bounds its frequency.

Now consider pairs within distance wa whose difference is not divisible by a. Each such short chain contains a gap other than a. If there are R exceptional gaps, any such chain has at most w ordinary gaps and R others. Hence there are at most R(w+R+1)² such pairs. Conversely any difference not divisible by a has gcd with N at most wa/2. The same unit count with radius wa gives probability at least c′_b/k. Thus all but O_b((J+1)^6) probes lie in a single class modulo a. Translate this class to zero. Duplicates of grid points beyond the first are also at most O_b(J+1) by the zero gaps.

If one multiple of a is missing, track that hole under unit dilation. With positive probability every outsider and every duplicated node stays farther than C_b a from it, for any fixed C_b and all sufficiently large h. For every nonzero difference with gcd g the probability of being within that radius is O_b(1/k). It is zero for g>C_b a and otherwise follows by counting multiples of g and using the fixed lower bound on the fraction of units. Apply the union bound. Since ONE-266 bounds every individual gap by O_b(a), take C_b large enough to include the hole's gap and b gaps on both sides. These gaps are all positive multiples of a, and the middle one is at least 2a. Its triangular average then exceeds wa by at least (2b+1)a, contradicting the upper bound k−s+J+2b=k+o(a). The grid is complete. In particular s≥0. There is also an untouched window of 2b+1 grid arcs since s=o(k), so the second width is at least k−1 and s≤J.

### ONE-269 · A code inside the first batch

Consider a/2 rates U=1+2kj, 0≤j<a/2, all units since k includes every prime factor of N. Their grid readings coincide at a given phase. Average over centers of windows of 2b+1 consecutive regular phase arcs. Each extra probe at each rate can affect only O_b(1) windows by a threshold, so one window retains (1−o(1))a/2 rates whose s extra answers are constant across it.

Those s-bit words must have mutual Hamming distance at least b+1. Otherwise take the first rate's extra answers and the grid transcript of the center arc. For the first rate the full triangular profile of ONE-266 is possible, so k−1 second probes are needed inside this window. For the other rate even the center arc alone needs a−1 internal cuts, since all b errors may be spent on the first transcript. Any shared cut time must cut at exactly the same site. The two phase thresholds differ by a multiple of 2k modulo N, whereas the window length (2b+1)a is smaller than 2k. Equality requires an even time, since the rates differ modulo N by 2k times a nonzero integer of magnitude less than a/2. Thus at most half of the center arc's internal positions rounded up are shared. This would cost order a extra queries, impossible.

Disjoint Hamming balls of radius floor(b/2) yield s≥h+floor(b/2)log₂ h−O_b(1). Combined with s≤J this gives the claimed lower bound.

### ONE-270 · A rate test and independent controls

A fixed additional O_b(log M) first probes suffice. Represent each unit step by one of ±u with the reflected phase as needed. For distinct representatives and any two phases, the Fourier argument of ONE-260 applies directly to M (it only needs odd unit frequencies and a ratio other than ±1). The two binary sequences disagree on a fraction at least 1/π−1/6 of times. For independent uniform times the probability of no distinction in a block of c log M tests is below M^(−5) for sufficiently large c. A union bound over fewer than M^4 pairs of states gives a simultaneous choice. Repeat this block 2b+1 times to identify the step representative even under b errors. Now use just the original regular grid responses with the full b allowance to plan the phase queries in ONE-266. The handoff from rate to phase therefore needs no third batch.

Run python3 -B batch_fault.py. The script instead selects seeded times directly until every pair of distinct step representatives has distance greater than 2b for every phase pair. It tests all grid error subsets of size at most b, all representative steps and every grid arc, checking that the entire arc gets sufficient residual allowance and that every pair of candidate sites has the required second distance.

| b | a | M | grid error cases | phase widths | extra rate probes found |
|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 40 | 1760 | 10,9 | 20 |
| 1 | 4 | 160 | 26880 | 20,19 | 28 |
| 2 | 1 | 26 | 14352 | 13,12 | 28 |
| 2 | 2 | 104 | 439296 | 26,25 | 36 |

The extra counts are feasible examples. The asymptotic leading coefficient of the hidden-step overhead remains open. The triangular calculation specializes the ordered allowance mechanism to half-turn probes. The forced grid and rate code account for the extra information required when the phase order itself is hidden.

## How long will two independent clocks agree?

**Try this thought experiment.** Choose each clock's rate and starting phase independently and uniformly on a full turn. You see only K equal bins. Suppose their first million readings match. How long should the match continue? In the large-sample limit the chance of another million is one quarter, the mean additional length is about a million, and its variance is infinite. Asking instead for a run of **exactly** one million brings in the prime divisors of 1000001.

### ONE-271 · Three regimes for concentration

Use n consecutive readings from the continuous uniform model of ONE-207. Write p_w for the probability of word w and q_w for its minimum increment period from ONE-114. Put

    κ=K² and β=1 for K≥3,     κ=2 and β=1/2 for K=2,
    Z_s(n)=κ^(s−1) Σ_w p_w^s.

For integer s≥2 the unscaled sum is the probability that s independent clocks all agree. Real orders measure concentration without an integer ensemble. Let ρ=1/ζ(2). For fixed s≥0 sum over positive masses only. Then

    0≤s<3/2     Z_s(n) ∼ I_s n^(3−3s),
    s=3/2       Z_s(n) ∼ ρ n^(−3/2) log n,
    s>3/2       Z_s(n) ∼ C_s n^(−s),
    C_s = ζ(2s−2)/ζ(2s−1) − 1 + β^(s−1).

The dominant records change at order 3/2. For ordinary sample probability, typical periods grow in proportion to record length (ONE-117). For two matching clocks most probability remains on bounded periods as n grows. At the transition every logarithmic scale matters.

**Exact formula.** In ONE-118 notation the q=1 words give β^(s−1)/(n−1)^s by the affine merger rule. For q>1 sum

    [1/(q²D)] [ (D+E)/(2q²DE) ]^(s−1)

over the triples q,D,j of ONE-116–118, with E from ONE-118. Reflection gives this left-weight formula since the full area is symmetric. For negative exponents s−1 it is often simpler to average the left and right formulas, giving the sum of full areas to power s.

**Interior integral.** Write x=q/n, y=D/n, t=j/n and

    z=x(floor((1−t)/x)+floor((t+y)/x))−y,    A=(1/y+1/z)/(2x²).

Integrate over 0<x,y<1, 0≤t<x, 1−x≤t+y<1, excluding t+y<x with t+x≥1. Ignore boundaries of measure zero. Then I_s=ρ∫ A^s dx dy dt. On compact regions away from x,y,z zero this is the ordinary scaled Riemann sum with coprimality density ρ as in ONE-117. The floor discontinuity surfaces have measure zero. The replacement of n−1 by n in the floor limit is valid off these surfaces.

**Boundary estimates.** At q≤n/4 every reduced numerator p and every phase class c occur, q φ(q) cells for q>1. Both contact pairs repeat and D,E=n+O(q) uniformly, since the first contacts are among the first q ticks and the last among the last q. The area is (1+O(q/n))/(nq²). For D≤n/4 one needs q>(n−D)/2 and there are at most 2D choices of j per q,D. Here E≥q−D>n/8 and the area is O(1/(n²D)). Reflection handles small E. In particular the scaled mass n^(3s−3) near q≤εn is O_s(ε^(3−2s)) for s<3/2 and near D or E≤εn it is O_s(ε^(2−s)) for s<2, by summing powers. This establishes the first regime. The bounds also give the constant term for Shannon entropy in ONE-118, H_n−3 log n→−ρ∫ A log A, by domination with neighboring powers. This H_n refers to normalized increments.

For s≥3/2 the contribution from q>n/4 after multiplying by n^s is O_s(n^(1−s) Σ_{D≤n} D^(1−s)), using the same estimates and the interior. It is bounded at equality and vanishes above. For small q use the q φ(q) formula. At s=3/2 the main sum is Σ φ(q)/q²=ρ log n+O(1) by divisor inclusion-exclusion and the O(q/n) error sums to O(1). Above 3/2 dominated convergence applies with summable bound proportional to q^(2−2s). The identity Σ φ(q)/q^t=ζ(t−1)/ζ(t) follows by summing φ(q)=qΣ_{d|q} μ(d)/d for t>2. These arguments give all three regimes.

### ONE-272 · Where matching clocks concentrate

Under sampling proportional to p_w^s at s>3/2, the period has limiting probabilities

    β^(s−1)/C_s at q=1,      φ(q)/(q^(2s−1) C_s) at q>1.

At s=3/2, log q/log n converges to the uniform law on [0,1] by stopping the harmonic sum at n^u. Below the transition the scaled period is the x marginal of the normalized interior integral. At s=2 the limiting mean period is infinite even though the laws are tight.

For integer s≥2, conditional on agreement, there is more information than the period. Given a fixed q>1, the reduced numerator and q phase classes are asymptotically uniform because their areas agree to relative error O(q/n). The clocks approach the same rational bin slope after lifting the observed labels, with the appropriate reflection in binary. For a specific lifted line of slope p/q and phase c/q, write the true displacement from that line as (X+tΔ)/q. The region in coordinates (X,Y)=(X,X+(n−1)Δ) contains [0,1)² since the reference fractional parts are multiples of 1/q up to (q−1)/q. Its area tends to one, by the Jacobian and the small-q area above. Therefore in a fixed cell these endpoint displacements tend in total variation to two independent uniform coordinates. Independent clocks given the common word have independent such pairs. This describes the width around the limiting rational slope as well as its discrete law.

### ONE-273 · Survival and the cost of waiting

If s independent clocks agree at n readings, the conditional probability of agreement also for l earlier and r later consecutive ticks is Z_s(n+l+r)/Z_s(n) by stationarity. At l/n→x, r/n→y finite and s an integer ≥2, this tends to (1+x+y)^(−s). The mean further matched length is asymptotic to n/(s−1) by summing this tail and comparing to an integral. For fixed n the conditional s-th moment of further length diverges by the power tail. For two clocks this gives the infinite variance in the opening example.

The probability of a run starting at a specified tick and extending at least n readings is asymptotic to s C_s/(κ^(s−1)n^(s+1)). Indeed this probability equals the successive difference of the agreement probabilities and decreases with n. Bound it between averages of the differences over the preceding and following floor(εn) indices. Telescope, take n large and then let ε decrease to zero. This argument avoids differentiating an uncontrolled error. Taking a further difference to get the probability of **exactly** n is more delicate, as ONE-278 shows.

### ONE-274 · Two contributions to the next term

Write C=C₂, and let Z_{2,r} include the extra factor q_w^r inside Z₂. Then

    n³ Z₂       = Cn + (13/3)ρ log n + O(1),
    n² Z_{2,1}  = (5/2)ρ log n + O(1),
    n   Z_{2,2} = ρ log n + O(1).

Consequently two clocks matching n times have expected additional length

    n − 13ρ/(6C) log n + O(1),

by summing the n^(−3) log n term (tail (log n)/(2n²)+O(n^(−2))) and dividing by Z₂(n). Their conditional mean period is (5ρ/(2C)) log n+O(1), and its second moment is asymptotic to (ρ/C)n log n. For K≥3 the two logarithmic coefficients for waiting and mean period are about 0.962543 and 1.110627.

Here is the calculation. At q≤n/4 and q>1, averaging D and E over phase classes at each numerator gives n−q. A first contact is uniform in 0,…,q−1 and a last contact uniform in n−q,…,n−1. Therefore the mean squared area is

    [1 + 2q/n + O(q²/n²)]/(n² q⁴).

After multiplying by q φ(q), the small-q zone contributes C n+2ρ log n+O(1), ρ log n+O(1) and O(1) to the three displays, respectively, including the q=1 adjustment. For the first display the omitted tail n Σ_{q>n/4} φ(q)/q³ is bounded.

The second logarithm comes from D≤n/4 and its reflection. In the full-area square replace the area by 1/(2q²D), with relative error O(D/n). For each D replace the count f_n(q,D) by 2D for n/2<q<n and zero elsewhere. By ONE-116 the difference is confined to O(D) integers near n/2 and n, of size O(D) each. The total error after scaling is bounded in every display. Including the reflected contribution the resulting sum for r=0,1,2 is

    Σ_{D≤n/4} (1/D) · (1/n) Σ_{n/2<q<n, gcd(q,D)=1} (q/n)^(r−4).

By inclusion-exclusion the inner normalized sum equals φ(D)/D times the integral on [1/2,1], with error O(τ(D)/n) where τ counts divisors (one progression per divisor, bounded variation). Even τ(D)≤D suffices for a bounded total error. The three integrals are 7/3, 3/2 and 1. This accounts for all logarithmic coefficients. The remaining compact part contributes O(1).

### ONE-275 · Reproducing the moment laws

Run python3 -B coincidence.py. The program combines wordinfo.py cell weights, SAMcalc native_pi, native_log and TernaryBall at 160 trits. It compares powers 1,2,3 with direct exact_law.py integration at K=2,3,5 and n=2 through 12. The remaining numerical rows give n, unscaled collision probability, unscaled order-3/2 power sum, observed entropy and conditional mean period for K=3. For example at n=64 the collision probability is 0.0000433069358920161985289 to the displayed truncation.

The first six numbers in coincidence.txt are ζ(2), ζ(3), their ratio, 13ρ/3, and the last two logarithmic coefficients of ONE-274 for K≥3. The ζ(3) calculation uses the alternating sum with positive Euler differences. Indeed 1/j³=∫₀¹ x^(j−1) log²(x) dx/2 by integration twice. Expanding 1/(1+x) in (1−x)/2 gives the weighted difference series with coefficients 2^(−i−1) starting i=0. Every integral difference lies between zero and one. Hence the omitted tail after 128 terms is ≤2^(−128) before multiplying by 4/3 to restore the even terms. All displayed decimal prefixes in this script require matching interval endpoints.

An independent long-double diagnostic is g++ -O3 -std=c++17 coincidence_scale.cpp -o coincidence_scale followed by ./coincidence_scale. Its columns in coincidence_scale.txt are n, n² Z₂, the three residuals after removing the displayed leading terms in ONE-274, then n^(3/2) Z_{3/2}−ρ log n and the entropy offset, using β=1 and removing the alphabet scale. At n=8192 the three residuals are about 3.65060,2.88382,1.53376. The entropy offset is −2.78900. These are finite floating observations.

### ONE-276 · Exact run counting by the two ends

Let R_n be the probability of different labels at time −1, equal labels at 0 through n−1, and different labels at time n for two independent uniform clocks. By inclusion-exclusion

    κ R_n = Z₂(n) − 2Z₂(n+1) + Z₂(n+2).

There is a direct formula using only certain small periods. Put m=n+1. For q>1 the earliest lower and upper contacts l,j at the rational bend are distinct modulo q and satisfy p(l−j)≡1 modulo q. At a given end there can be two labels only if the new tick is one of those contact classes. Indeed if the line at the center slope is interior to that bin but another label is possible, the new line must cut before one of the two rate endpoints. On the left side of the bend the first upper and last lower lines meet at the endpoint. The next lower crossing can first change by making a later lower contact of the same class, or a new interior crossing. For a precise way to exclude the latter, apply ONE-114. A changed next label breaks period q (its q-back prediction was fixed). ONE-114 lists all such departures by the last lower or upper contact at n−q. Reverse time to obtain the other end. Equivalently the two ends require −1,n modulo q among the two contacts. Reversing a prefix negates the slope and preserves the same extreme classes with reversed time indices.

Write A=(1/D+1/E)/(2q²). Extending by a required contact of one side replaces its denominator D by D+q on the continuing region, leaving the other triangle unchanged. The departing area is f=1/(2qD(D+q)). This is ONE-114's strip. If both ends extend the same triangle, continuing at both replaces D by D+2q, since the two determining lines move outward by q each. The intersection of the two departing regions has area

    h = [1/D − 2/(D+q) + 1/(D+2q)]/(2q²)
      = 1/[D(D+q)(D+2q)].

In this case the four masses for neither, either one, or both departures are A−2f+h, f−h, f−h, h. Two clocks disagree at both ends with contribution

    B(A,f,h)=2[(A−2f+h)h+(f−h)²].

If they extend different triangles the departure events for one clock are disjoint, giving 2fg for the two side masses f,g.

### ONE-277 · Divisors versus coprime periods

For q>1 there are just two cases contributing to κR_n.

* If q divides m, the two new times occupy the same class. This must be one contact, and the other can be any class separated from it by a unit modulo q. There are two choices of which contact. The opposite time directions then extend different triangles. With the shared contact q−1 and other contact r−1, r runs through 1,…,q−1 coprime to q. Up to swapping, the denominators are D=m−2q+r and E=m−q−r. Adding both choices gives **1/[q²D(D+q)E(E+q)]** for each r.
* If q does not divide m, the two new times must occupy opposite contacts. Thus gcd(m,q)=1. Choose the upper contact j=q−1 and lower l=n mod q or interchange them. In each order the slope and phase class are forced. For the first order the last lower is n−q and the first upper is q−1, so D=m−2q. It must be positive. Equivalently if m<2q neither contact repeats, ruling out the bend. For m>2q both repeat and E=2q−D+2q floor((D−1)/q). Now both ends extend the same triangle. The contribution is **2B(A,f,h)** with the parameters of ONE-276.

Only q≤m/2 enter. In the divisor case with m=2q the other contact repeats and the formulas still apply. The calculation includes all slope choices, since the contact congruence specifies p uniquely and either contact fixes the intercept. Each distinct nonaffine word family has the flat label multiplicity accounted for by κ in ONE-271.

For q=1 put a=1/(2(n−1)), f=a/n, h=2f/(n+1). For binary add 2B(a,f,h), one per affine normalized increment word. For K≥3 the two affine halves merge. Each half has the same departure table as above, but its noncontinuing label is different from that of the other half at each end. The complete contribution by inclusion-exclusion on the two ends is

    (2a)² − 2[(2a−2f)²+2f²] + (2a−4f+2h)² + 4(f−h)² + 2h².

Here all affine triangle formulas follow by taking successive differences of area 1/(2(n−1)). These rules give a direct exact calculation for n≥2.

### ONE-278 · The arithmetic of an exact stopping time

Define the multiplicative factors

    A(m)=∏_{p^a exactly dividing m} (1+1/p−1/p^(a+1)),
    B(m)=∏_{p dividing m} (1−1/p²),
    G(m)=A(m)+5ζ(2) B(m).

Then, as n grows,

    κ n⁴ R_n = G(n+1) − 3·[K=2] + o(1).

Thus the arithmetic lies one tick beyond the run length. The bracket equals one in binary and zero otherwise. For example at n=30029 and 30030, K=3, the two scaled exact probabilities are about 7.40064 and 9.25166. The predictions are 7.39004 and 9.24093.

To derive this, the q=1 formulas give 3 for binary and 6 otherwise after scaling. For divisors q≤m/3, the denominator products in ONE-277 contribute φ(q)/q² times (1+O(q/m)) after scaling, since D,E≥m/3 and both differ from m by at most 2q. The total error is O(τ(m)/m)=o(1) by divisor pairing. At q=m/2 the sum after scaling is O(log m/m) by D+E=q and summing 1/(DE). The missing formal term q=m contributes only O(1/m). Thus this part gives Σ_{q|m,q>1} φ(q)/q²+o(1).

For coprime q≤m/4, both D and E are m+O(q) and at least a fixed fraction of m. In 2B the term 4Ah gives 4/q² after scaling and 4f² gives 1/q², each to relative error O(q/m). The remaining terms total O(log m/m). At m/4<q<m/2, use cancellation before bounding. Here E≥q and

    A−2f+h = (1/E+1/(D+2q))/(2q²) = O(m^(−3)),
    f−h = 1/[2q(D+q)(D+2q)] = O(m^(−3)).

Consequently the scaled contribution is O(1/(mD)+1/m²) per q. This range and the missing tail of 5/q² vanish in total. The full coprime term is 5Σ_{q>1,(q,m)=1} 1/q²+o(1). Multiplying geometric series yields the two factors in the statement.

Run python3 -B exact_run.py. It compares the direct formulas to second differences for n=2 through 62 at K=2,3,5, all exact. See exact_run.txt for the longer examples computed with the direct formula. The first column is n, then the scaled exact probability and the product prediction. The decimal display uses the same verified prefix rule as ONE-275.

### ONE-279 · Every value above the floor is approached

The finite subsequential limits of G(m) fill the entire interval

    [55/36 + 10ζ(2)/3, ∞).

The lower endpoint is about 7.01089133394. For the binary scaled stopping probabilities subtract three. At the opposite extreme G is unbounded.

Raising a positive exponent increases A and preserves B. It suffices to minimize over squarefree m. Put R=5ζ(2)B/A. Adjoining a fresh prime p reduces G exactly when p−1<R. Since R≤5ζ(2)<9, primes ≥11 always increase it. A minimum must include 2, since without it the possible factors from 3,5,7 leave R>1. With 2 but without 3 the lowest possible R uses also 5,7 and is >2. With 2 and 3 included, R=5ζ(2)·24/55<4 and no further prime helps. This gives m=6. Run python3 -B pulse_min.py for the successive products and ratios. ONE-279a. An exploratory ratio of two Python integers at m=1 used floating division and raised TypeError in TernaryBall. Exact Fraction(b,a) works, and the first line of pulse_min.txt preserves the local type control. No control_outcome was returned.

Starting from m=6, multiply by distinct primes above a growing cutoff. Their changes to B tend uniformly to zero since Σ1/p² converges. The additional log A can approximate any prescribed nonnegative increment, since the individual logs tend to zero with divergent sum by Σ1/p=∞. The latter follows already by bounding harmonic partial sums by the finite Euler products over primes up to their index. For zero increment append just one remote prime. This gives all limits and divergence follows by taking increasingly many factors.

### ONE-280 · A continuous distribution on a set of dimension zero

Choose a run length uniformly among 2 through X and study the scaled exact probability in ONE-278. As X grows the limiting distribution has **no atoms**, has **full support on its interval**, and gives probability one to a set of **Hausdorff dimension zero**. This is a distribution across lengths, separate from sampling runs in proportion to how often they occur. The prime interval technique also appears in this run's FOUR-357–358.

For G take independent prime exponents J_p with P(J_p≥j)=p^(−j), j≥0. Insert these exponents in the two products. Both converge almost surely since the expected absolute log contributions are O(1/p²). For uniform integer m the exponents at finitely many primes converge jointly by counting multiples. The same log tail bound holds uniformly by P(p divides m)≤1/p for sampling 1,…,X. Removing finitely many initial indices or shifting the range by one has vanishing effect. This establishes convergence in distribution by truncation, and the o(1) in ONE-278 has no effect. Every finite product value belongs to the support by prescribing finitely many exponents and making the remaining tail small with positive probability independently. Apply ONE-279.

For p≥11 the first positive exponent strictly increases G by the inequality in ONE-279 and further exponents increase it too. Generate each hit by first enabling a prime with probability 2/p, then tossing a fair independent coin, with an independent positive exponent drawn conditionally in advance. Almost surely infinitely many primes are enabled by independence and divergence. Freeze all randomness except the first j enabled coins. Any level set among these coins is an antichain by strict increase, so has probability at most binom(j,floor(j/2))/2^j→0. This bound follows by counting hits on a random maximal chain, with at most one per chain. Thus no atoms survive.

For the dimension claim let V(x)=∏_{p≤x}p^J_p. We have E log V(x)≤C log x, and for any fixed B>1 the event of no hits for x<p≤x^B has probability bounded away from zero. Here are elementary estimates. Primes in (n,2n] divide the central binomial coefficient, bounded by 4^n. Summing dyadic blocks gives Σ_{p≤x}log p=O(x) and hence Σ_{p≤x}log p/(p−1)=O(log x). The block 2^j<p≤2^(j+1) contributes O(1/j) to the reciprocal prime sum, so the interval (x,x^B] contributes O(1+log B). The independent miss product is therefore bounded below at fixed B.

Along x=2^n, Markov's inequality and independence give positive probability uniformly in n of both V(x)≤x^(2C) and no hits up to x^B above x. The limsup of these events has positive probability since each union over later n does. The event that the liminf of log V(x)/log x along the no-hit indices is at most 2C is a tail event and hence has probability one by independence. Therefore infinitely many such indices satisfy V(x)≤x^(2C+1). Beyond x^B the log tails are almost surely at most x^(−B/2) eventually, by the expected bound and summability along this sequence. The full products are finite, so G differs from G(V(x)) by at most x^(−B/3) at these indices eventually.

Thus almost every value is in infinitely many unions of at most x^(2C+1) intervals of radius x^(−B/3). For any dimension exponent d>3(2C+1)/B the sum of their d-powers of diameters converges. Intersecting these full-measure sets over growing integer B gives dimension zero. The full topological support persists since the full-measure set can be dense.

## A third clock opens a gap in the distribution

### ONE-281 · Exact durations at all integer orders

Let R_{n,s} be the probability that s independent continuous uniform clocks give the same labels through n ticks and are **not unanimous** at either neighboring tick. For s≥3 fixed put r=2s−2, m=n+1 and define

    A_r(m) = Σ_{q|m} φ(q)/q^r,
    B_r(m) = Σ_{gcd(q,m)=1} 1/q^r,
    G_s(m) = s(s−1) A_r(m)/2 + s(s+3) B_r(m)/2.

Then

    κ^(s−1) n^(s+2) R_{n,s}
       = G_s(n+1) + s(s+1)(β^(s−1)−1) + O_s(1/n).

At s=2 the same leading expression recovers ONE-278 with its o(1) error. For higher orders both series converge uniformly in m. Now the arithmetic fluctuations are bounded.

For a word with area A and masses in the two-end table of ONE-276, the contribution is A^s minus both sums of row and column masses to power s plus the sum of individual entries to power s. The disjoint case reduces to A^s−(A−f)^s−(A−g)^s+(A−f−g)^s. For q≤m/4 its leading term is s(s−1)A^(s−2)fg with relative error O_s(q/n) by expansion. Using f,g∼1/(2qn²), A∼1/(q²n) at fixed q gives the stated divisor coefficient after including both contact orders. For opposite contacts the leading terms are s A^(s−1)h + s(s−1) A^(s−2) f². They account for one clock supplying both departures or two supplying one each. The remaining terms are smaller by O_s(q/n) relative to this sum, since f/A=O(q/n) and h/f=O(q/n). Here h∼1/n³, giving the coprime coefficient after including both orders. For q=1 use the one-channel or two-channel table of ONE-277. Its coefficient is s(s+1)β^(s−1).

The errors sum to O_s(1/n) since Σ φ(q) q^(1−r) converges. For q>m/4, A=O(n^(−2)). If a tuple disagrees at both ends then some pair disagrees at both ends. Indeed if every pair differing in one coordinate agrees in the other, a pair that differs fixes the second coordinate for every member by comparison to its two entries. Thus the pair bound times binom(s,2) A^(s−2) suffices in a cell. Apply the large-q estimates in ONE-278 and account for scaling by n^(s−2). The omitted tails of the main series also fit the error.

### ONE-282 · Parity becomes visible

Remove the known binary correction and divide G_s by s(s−1)/2 to give F=A_r+λ B_r with λ=(s+3)/(s−1)=1+8/r. If m is even then

    F ≤ ζ(r−1)/ζ(r) + λ ζ(r)(1−2^(−r)).

If m is odd then F≥1+λ/(1−2^(−r)) since every power of two is coprime to m. These bounds are strictly separated for every s≥3. At s=3 the respective bounds are 4.1546606301387242808142291… and 21/5. For r≥6 it suffices that Σ_{q≥3}(q−1+λ)(2/q)^r < 8/r, by isolating the term at two in A_r and the odd terms beyond one in B_r. At r=6 this follows by bounding the sum by its first term plus the integral from three with λ≤7/3. Thereafter r(2/3)^r decreases. Thus the parity classes of long exact durations occupy separated ranges even though the survival probability has a single leading coefficient.

### ONE-283 · Finitely many bands at every higher order

For each fixed integer s≥3 the finite limit set of F consists of finitely many closed intervals of positive length. The independent-exponent limit from ONE-280 is atomless, of Hausdorff dimension zero, with this whole set as support.

To see the interval assertion, allow every prime exponent in {0,1,…,∞}. At infinity use the convergent local sum. The two Euler products converge uniformly by comparison with Σ p^(1−r). The space of product values is compact by a diagonal subsequence, and every such value is approximable along growing integers by prescribing finite exponents, approximating infinite ones and adjoining remote primes if needed.

For sufficiently large p, turning the exponent from zero to infinity increases F by between c_s p^(1−r) and C_s p^(1−r), uniformly over other exponents, for positive constants depending here only on s. The increase of the first product includes (p−1)/p^r times a factor at least one, while loss from the second is O_s(p^(−r)). The same bounds apply to turning on any positive exponent, with subsequent increases monotone. Beyond a fixed cutoff the total available increases at later primes exceed the maximum increase at each individual prime. Here are details for the prime count involved. The estimate Σ_{p≤x} log p=O(x) from ONE-280 also has a lower bound of order x. For x=2n the log of the central binomial coefficient is at least n log 4−log(2n+1) and at most Σ_{p^j≤2n} log p since each power contributes zero or one in the factorial difference. The contribution from j≥2 is O(√x log x) by the upper bound. Monotonicity extends the lower bound to large x. Thus for a sufficiently large constant H there are at least a constant times p/log p primes between p and Hp. Their contributions alone suffice.

Now fix the exponents up to the cutoff. The range between the all-zero tail and all-infinite tail is filled even with only those two choices per later prime. At each step the two intervals bounded by the extreme completions overlap by the preceding inequality. Choose a branch containing the target and continue. The residual lengths tend to zero. The starting interval lengths have a common positive lower bound independent of the initial exponents by the first tail prime. Their union is compact and bounded, so only finitely many disjoint components are possible. The absence of atoms and the dimension argument from ONE-280 apply unchanged using large-prime strict monotonicity and the even smaller log tails. Each prescribed finite pattern has positive probability, giving full support.

### ONE-284 · More clocks can separate arbitrarily many bands

Compare two product configurations and let d be the least integer where divisibility differs. It is a prime power. In the series for F the difference of coefficients at d has magnitude |φ(d)−λ| if d is prime, and φ(d) otherwise. This uses the fact that the coprimality flags at a prime and its divisibility flags are opposite. At s≥9 this is at least λ−1. The tail multiplied by d^r is bounded by

    (d/(d+1))^r [d+1+λ + (d+1)²/(r−2) + λ(d+1)/(r−1)]

from the first term and integral of (x+λ)x^(−r). If the bound at D is less than λ−1 then every distinct pattern of prime-power membership through D occupies a separate range. Indeed the bound increases with d and the sign of the first difference fixes the order between entire pattern classes. This yields at least ∏_{p≤D}(1+floor(log_p D)) bands. Any fixed D eventually passes, so the number grows without bound.

### ONE-285 · Reproduction and precision

Run python3 -B multi_run.py. Exact inclusion-exclusion and second differences agree at every n=2 through 23, K=2,3,4 and s=2 through 7. At s=3 the scaled values for n=2309 and 2310 are 12.29936 and 12.74323 to five decimal places. The predictions are 12.29814 and 12.74091. The code uses the even zeta recurrence of ONE-169–175 and the same TernaryBall precision as ONE-275.

Run python3 -B pulse_bands.py. For s=64 it certifies D=20 with at least 960 bands. At s=1024 it gives D=187 and at least 296868139499520. These are lower bounds on the number of limiting components. ONE-285a. In the first display attempt the exact rational 21/5 straddled a 25-decimal truncation boundary in the ternary enclosure, so the agreement assertion in display stopped. The corrected pulse_bands.txt prints that endpoint as the fraction itself. No control_outcome was returned.

## A repeating calendar for exact durations

### ONE-286 · Replacing the infinite products by a finite interval calculation

For s=3,4,5 define the normalized exact probability

    W(n,s) = 2[κ^(s−1)n^(s+2)R_{n,s} − s(s+1)(β^(s−1)−1)]/[s(s−1)].

Write F(m)=A_r(m)+λ B_r(m) as in ONE-282. Then W(n,s)=F(n+1)+O_s(1/n). The *band* is the connected component of the limiting support containing F, numbered from zero in increasing order. This number is exactly periodic in m even though F is not. To find it use the following cutoffs.

| s | r | final small prime P | capped patterns | bands | least period |
|---|---|---|---|---|---|
| 3 | 4 | 7 | 24 | 5 | 12 |
| 4 | 6 | 23 | 1920 | 701 | 5,354,228,880 |
| 5 | 8 | 31 | 15360 | 5856 | 72,201,776,446,800 |

Set V=ζ(r), U=ζ(r−1)/V. At a prime p of exponent j the local factor of A is

    α(p,j)=1+(p−1)(1−p^(−j(r−1)))/[p(p^(r−1)−1)].

Write α(p,∞) for its limit. For p>P we verify

    T(p) = Σ_{prime l>p} (l−1−λV)/l^r > α(p,∞)−1.

With initial A factor a, turning on any later prime l increases F by at least a(l−1−λV)/l^r, by the first term of α and the maximal loss λV/l^r. All are positive. Thus after leaving p off we still have available an increase exceeding a(α(p,∞)−1), the maximum jump from turning p on. The two completion intervals overlap at every step, filling the entire tail by ONE-283.

For reproducibility the infinite check ends at H=65536 for r=4,6 and H=1048576 for r=8. For integer x let θ(x) sum log p up to x. We have θ(x)≤3x log 2 by induction since primes from strictly above ceil(x/2) to x divide the central binomial coefficient and ceil(x/2)≤2x/3 for x≥2. The central coefficient at 4p gives

    θ(4p)−θ(p) ≥ p log 2 − log(4p+1) − √(4p) log(4p) > p/2

for p≥65536. Each prime below or at √(4p) contributes at most log(4p) through additional powers, and the error divided by p decreases. Hence the count above p through 4p exceeds p/(2 log(4p)) > 2·4^(r−1) for p≥H. Each contributes at least 1/[2(4p)^(r−1)] to T(p), and α(p,∞)−1 < p^(1−r). For P<p<H the backward sieve through 4H gives minimum scaled margins p^(r−1)[T(p)−α(p,∞)+1] greater than 0.144, 0.151 and 0.033 respectively.

Now fix all small exponents. Let a be the product of their α factors and b the product of (1−p^(−r)) for the positive ones. Put X=U/∏_{p≤P}α(p,∞) and Y=∏_{p≤P}(1−p^(−r)). The tail interval has endpoints

    a+λVb,   aX+λb/Y.

Choose a cap j≥1 at each small prime with U[α(p,∞)−α(p,j)]<T(P). Varying this exponent from j to infinity changes either endpoint by less than the common lower bound T(P) on interval width. Hence the intervals overlap and we can use j in the left endpoint and infinity in the right. Apply this successively to cap all primes. The caps in prime order are (2,1,1,1), (4,2,1,1,1,1,1,1,1) and (4,3,2,1,1,1,1,1,1,1,1).

### ONE-287 · The finite certificate

The installed menu has no operation for this union of Euler product ranges. Use SAMcalc TernaryBall at 160 trits with native_pi, exact rational factors, and the Euler series in ONE-275 with 180 terms (the same argument applies to any positive integral zeta order above one by integrating against (−log x)^(r−1)/(r−1)!). Python orchestrates the sieve and interval merges. First run python3 -B band_count.py for s=3,4, then python3 -B band_weights.py for their masses. The extended python3 -B band_extra.py includes s=5 and minimal periods. Finally python3 -B band_edges.py encloses both extrema over **every** group, separating adjacent groups strictly and checking all printed endpoint prefixes. In the sweep sorted by lower bounds of left endpoints each accepted overlap has left upper bound below the right lower bound already reached. Every interval has positive width and the sweep maintains the greatest right lower bound. The final envelope check excludes bridges between groups. The minimum gaps exceed 0.001822, 1.2602·10^(−9) and 7.6733·10^(−13), respectively. See band_edges.txt and band_extra.txt for endpoints, margins and counts.

### ONE-288 · The least period and exact mass

If the cap is j, a profile exponent t<j represents (p−1)p^(j−t−1) residues mod p^j. The capped case represents one. Multiply across primes and add by band. This gives counts per period L=∏p^j by the Chinese remainder theorem. For each coordinate let h be the largest t+1 where moving from t to t+1 changes band in some configuration, or zero if there is none. Then ∏p^h is the least period. It suffices by construction. Any other period gives a period dividing L by taking the gcd with L. If that divisor has lower p-exponent than h, the witnessing configurations can be realized congruent modulo the divisor, matching all other local residues and choosing valuations h−1 and h. This contradicts periodicity.

For three clocks just compute gcd(n+1,12).

| gcd | band | limiting interval (rounded) | fraction of lengths |
|---|---|---|---|
| 6 | 0 | 4.095188 to 4.101371 | 1/12 |
| 2 or 12 | 1 | 4.103193 to 4.111337 | 1/4 |
| 4 | 2 | 4.114347 to 4.120361 | 1/6 |
| 3 | 3 | 4.231575 to 4.236585 | 1/6 |
| 1 | 4 | 4.246970 to 4.250670 | 1/3 |

### ONE-289 · One length per 72 trillion

For five clocks take L=72201776446800. Band 4381 consists of a single capped profile (3,3,2,1,1,1,1,1,1,1,1), hence occurs precisely at **n+1 ≡ L/2 modulo L**. Its endpoints begin 3.0042545718702309408356134 and 3.0042545718933372209136868. The adjacent bands end below 3.004254571860359 and start above 3.004254572249477. The first occurrence has no prime beyond 31 and all exponents at the indicated lower limits. It attains the left endpoint of F exactly. Run python3 -B pulse_rare.py for a direct evaluation at L/2 and L, using the independent even zeta recurrence in multi_run.py. See pulse_rare.txt. This is a frequency among integer lengths, distinct from the probability of observing such a run.

### ONE-290 · The exact probability already identifies the rare band at the first predicted length

For n≥10⁹ and s=3,4,5 respectively,

    |W(n,s)−F(n+1)| < C_s/n,     C₃=17000, C₄=100, C₅=70.

It follows that for n≥3·10¹³ the band nearest W is 4381 **if and only if** n+1 ≡ 36100888223400 modulo 72201776446800. Twice the error bound is smaller than either adjacent gap. This includes the first positive length in the congruence class. For all bands simultaneously the nearest band agrees with the periodic rule from n≥10⁹, 2·10¹¹ and 2·10¹⁴ respectively, by ONE-287.

Here are explicit bounds. Put x=q/n. For q>1 use reference areas

    A₀=1/(nq²), f₀=g₀=1/(2qn²), h₀=[gcd(q,m)=1]/n³.

For q=1 use 1/n, 1/n², 1/n² and 2/n³ for the merged affine cell, or half of each for each binary cell. For x≤1/4 the formulas in ONE-276–277 give

    1 ≤ A/A₀ ≤ (1−2x)^−1,
    (1+x)^−1 ≤ f/f₀, g/g₀ ≤ (1−2x)^−2,
    (1+2x)^−3 ≤ h/h₀ ≤ (1−2x)^−3

when h₀ is positive, and h=0 otherwise. Indeed n−2q≤D,E≤n. In a merged cell f,g,h sum the departure channels. The bracketed run contribution per cell, before label scaling, lies between

    s h (A−f−g+h)^(s−1) + s(s−1)(f−h)(g−h)(A−f−g+h)^(s−2)
    and
    s h A^(s−1) + s(s−1) f g A^(s−2).

For the upper bound select one double departure or an ordered pair of departures. For the lower bound allow only those designated departures, with all other clocks continuing and the two single departures exclusive. Since s≥3 this forces nonunanimity at both ends.

Compare with the upper expression on the reference areas, precisely the leading term in ONE-281. For x≤1/100 the upper ratio is at most (1−2x)^−7≤1+17x by convexity and the two endpoints. Below, h≥(1−6x)h₀, f−h≥(1−4x)f₀ and likewise for g, and A−f−g≥(1−3x)A₀. The lower ratio is at least 1−20x by multiplying. Summing absolute errors after normalization gives at most 20[ζ(r−2)+λζ(r−1)]/n, below 106/n, 71/n and 62/n respectively. The binary adjustment cancels and the binary reference at one can only be smaller. For n/100<q≤n/4 use the upper ratio 128. Including the entire omitted reference tail, the resulting error bound is at most

    129 Σ_{q>n/100} (q+λ)/q^r < 1/n

by integration from floor(n/100) for n≥10⁹.

For the remaining actual terms q>n/4 use A≤16/[n² min(D,E)]. In the coprime case E≥D and each positive D=m−2q occurs at most once. In the divisor case m/q can only be 2,3,4. At 2 use min(r′,q−r′) for contact index r′. At 3 and 4 the minimum is at least q. Summing min(D,E)^(−s) before doubling for contact order gives at most 3ζ(s)+2<6. Thus the contribution is at most 12·16^s n^(2−s)/binom(s,2). Adding the three bounds yields the constants stated above.

## One more digit changes the kind of information

### ONE-291 · The oriented correction

Which details disappear when replacing the exact probability W by the repeating band rule? For fixed s≥3 use m=n+1, r=2s−2, λ=(s+3)/(s−1) as before. Put

    H_s(m)= Σ_{q|m} (q−1)φ(q)/q^r + λ Σ_{gcd(q,m)=1} (q−1)/q^r,
    J_r(m)= Σ_{q>1, gcd(q,m)=1} ((m mod q)−q/2)/q^r.

Then uniformly in n as n grows,

    W(n,s) = F(m) + (s+2)[H_s(m)+J_r(m)]/n + O_s(log(2n)/n²).

The logarithm can be dropped for s≥4. The leading term and H are unchanged on replacing m by −m, but **J changes sign**. The same correction works for every K≥2. Every nonzero summand of H+J after grouping by q is positive, and q=2 always contributes. Thus at sufficiently large n the exact probability always approaches the prediction from above in these coordinates.

Here is a derivation. For 1<q≤n/4 put D=n−a,E=n−b. The ratios to the reference masses of ONE-290 have first coefficients (in powers of 1/n)

    A     (a+b)/2
    f,g   2a−q, 2b−q  (g=f for a shared triangle)
    h     3a−3q       (shared triangle).

Remainders are O((q/n)²) uniformly from the denominators. In the disjoint case the relative factor beyond s(s−1)fg A^(s−2) is 1−(s−2)(f+g)/(2A)+O_s((q/n)²) by expanding the mixed difference. Since a+b=3q−2, the combined first coefficient is (s+2)(q−1).

For the shared triangle let t=m mod q. Now a=2q−1,b=2t−1. Expanding the inclusion-exclusion formula through relative order one gives the two terms

    s h A^(s−1) [1−2(s−1)f/A],
    s(s−1) f² A^(s−2) [1−(s−2)f/A].

Indeed h/A is of order (q/n)² and f/A of order q/n. The additional channel terms −2f^s+2(f−h)^s+h^s start at order s+1≥4 relative to A^s. All discarded terms together are O_s((q/n)²) relative to the leading sum. Inserting the ratios gives first coefficients

    3q−3+(s−1)(t−1),
    6q−4+(s−2)(q/2+t−1).

Weight them by 4/(s−1) and 1 respectively, the normalized leading coefficients with q^(−r) removed. Their sum is (s+2)[λ(q−1)+t−q/2]. At q=1 the first coefficients are −(s−1) and 2, applied to leading terms proportional to 2s and s(s−1). They cancel for either bin convention.

The summed remainder is bounded by a constant times n^(−2)Σ_{q≤n}q^(3−r). Extending the main and correction sums past n/4 costs O_s(n^(2−r)). For the actual large q contribution the last estimate of ONE-290 suffices for s≥4. At s=3 use the disagreeing pair argument in ONE-281. The scaled pair contribution from q>n/4 is O(log(2n)/n) by ONE-278, including divisor cases with m/q=3,4 whose summed contributions are O(1/n). The remaining member costs at most nA≤16/n after scaling. This completes the expansion.

### ONE-292 · Reading the correction on actual finite runs

Run python3 -B duration_bias.py. The columns in bias_corrected.txt are s,n,H,J, n(W−F)/(s+2) for K=3 then K=2, the first of those residuals minus H+J, and that difference times n. The sums H and J stop at m. The missing terms total at most (λ+1/2)m^(2−r)/(r−2) by integration since all divisors are included. SAMcalc floor_div extracts remainders, TernaryBall propagates the constants, and multi_run.py supplies the exact contact count. At s=3,n=30000, H≈0.361187, J≈−0.014535 and the measured residual for K=3 is 0.347087. At n=30001 the oriented term becomes positive, about 0.005429.

ONE-292a. The first display reused the nonnegative decimal helper in coincidence.py on a negative value. It printed the floor integer followed by the positive fractional remainder, so −0.0148105… appeared as −1.9851894… (duration_unsigned.py, duration_bias.txt). The correction in duration_bias.py formats a positive magnitude with a separate sign. The underlying ball operations and subtractions are unchanged. No control_outcome returned.

### ONE-293 · Smooth fluctuations under a singular leading law

Choose a duration uniformly from 2 through N and let N grow. For any finite set of distinct orders s≥3 the leading vector (F_s) has a limiting law of Hausdorff dimension zero. In contrast the vector

    ( n[W(n,s)−F_s(n+1)]/(s+2) )_s

has a **smooth, compactly supported limiting density in the full number of dimensions**. Even after specifying all prime exponents, for almost every exponent profile the same smoothness holds in the limiting model. Thus the correction retains continuous variation after all leading product data are known.

Uniform residues modulo every fixed integer give the limiting model by finite truncation and the Chinese remainder theorem. Equivalently choose independent uniform base-p digits at each prime, using the first j digits for residues modulo p^j. The exponents count initial zeros. Conditional on these counts at every prime, the unit coordinates at primes with exponent zero are independent and uniform among compatible unit residues. All series in ONE-291 converge absolutely and uniformly, so their joint laws follow by truncation. The dimension-zero argument in ONE-280 covers any finite leading vector simultaneously with the same integers V(x) and radii enlarged by a fixed factor.

We give details of smoothing since the residues for composite q are dependent. Fix the exponents. Only J varies. For real Fourier parameters u_r put X=max |u_r|^(1/(r−1)). Take X large. A block of primes y<p≤4y with X≤y≤C X can be chosen so one term |u_r|p^(1−r) dominates the sum of all the others by a factor 100 throughout. Indeed use consecutive disjoint blocks starting at X and multiplying by four. For each pair of nonzero terms their ratio changes by a factor at least 16 per block. It can meet [1/(100d),100d] in only a bounded number of blocks, where d is the number of orders. Avoid these blocks for every pair. On the chosen block the dominant magnitude lies between a positive constant depending only on the orders and one, by the definition of X.

Keep the block primes with exponent zero and call their number M. Freeze all coordinates outside this set. Split the Fourier phase Σ u_r J_r by the number of distinct kept primes dividing q. Terms with exactly one such prime p depend only on its coordinate. For the dominant r, the term q=p is

    u_r p^(1−r) [(m mod p)/p−1/2].

All other multiples of p at this order change the bracket by at most (ζ(r−1)−1)/2<0.11. The other orders together add at most 0.01 ζ(3)/2 in the same units. With probabilities bounded below, the fractional residue lies in (0,0.2) or (0.8,1). Between the two events the phase difference in absolute value is bounded away from zero and below 2 radians. Comparing two independent copies in the squared characteristic function therefore bounds the one-coordinate modulus by some fixed ρ<1. We may enlarge ρ to at least 1/2.

For interaction terms involving k≥2 kept primes, expand each phase factor as 1 plus its deviation from 1. Denote its phase by b_q. A chosen subset of deviations costs at most the product of their sup |b_q|, and disables at most the sum of their k values among the one-coordinate estimates. The full conditional modulus is therefore at most

    ρ^M exp(Σ_{k(q)≥2} ρ^(−k(q)) sup |b_q|).

To bound the exponent put a=r−1≥3. Sum q^(−a) over multiples of each subset of k primes, then over k≥2. This overcounts and gives at most ζ(a)Σ_{k≥2}(ρ^−1 Σ_p p^(−a))^k/k!, with p in the kept set. Since |u_r|≤X^a and Σ_p p^(−a)=O(X^(1−a)), the cost summed over orders is O(X^(2−min a)). Absolute convergence justifies the expansion by finite limits.

By ONE-286 the block has at least c X/log X primes. Averaging ρ^M over independent exponents gives a product of factors ρ+(1−ρ)/p, hence decay exp(−c′ X/log X). Almost surely the same type of bound holds fixing the exponents. Indeed the expected number of positive exponents between 2^j and 8·2^j is bounded by the harmonic sum there. By Markov and summability the number is at most 2^(j/2) eventually, sufficient for every block. Translation by H leaves moduli unchanged. All polynomially weighted Fourier integrals thus converge absolutely, yielding smooth densities by inversion and differentiation. Compact support follows from the uniform series bounds. The joint law of leading vector and correction has Hausdorff dimension exactly d, by projection onto the correction and by covering each leading ball of radius δ together with the bounded correction box using O(δ^(−d)) balls of comparable radius.

## Reading the oriented term with floor moments

### ONE-294 · A failed orthogonality rule

Let C_q(m)=[gcd(m,q)=1]((m mod q)−q/2) for q≥2, so J_r is the sum of C_q/q^r. In the uniform residue model every C_q has mean zero. Does covariance vanish between different sets of prime divisors? A first inclusion-exclusion attempt treated the steps after removing common factors as identical. The smallest counterexample is q=3,l=6. At m=1,5 modulo 6 the products are both 1 and elsewhere zero, giving 1/3. Among 2≤q≤l≤40 the formula in radical_trial.py misses 98 pairs, all with different radicals (radical_trial.txt). No control_outcome returned.

### ONE-295 · Exact correlation at an arbitrary lag

We can instead compute E[C_q(m)C_l(m+h)] at any integer h without walking the joint period. The native menu has no coprimality-filtered pair covariance. Use at most 2^ω(q)·2^ω(l) calls to SAMcalc floor_moments of degree two, given the distinct prime factors. Python orchestrates inclusion-exclusion, congruences and rational arithmetic. In residue_cov.py, factors uses trial division, so the cost of obtaining factors is separate.

For each squarefree a|q,b|l weight by μ(a)μ(b). Solve x=0 mod a, x=−h mod b, skipping incompatible pairs. The weight also includes the probability 1/d, d=lcm(a,b). Now m=x+dt. Put c=gcd(d,q), e=gcd(d,l), G=gcd(q/c,l/e). Divide x=cz+r and x+h=ew+u with nonnegative remainders. Conditional on t modulo G, the two remaining residues in the reduced moduli are independent by the Chinese remainder theorem. Their shared indices are

    i=(z+t d/c) mod G,
    j=(w+t d/e) mod G=(A i+B) mod G,

where A=(d/e)(d/c)^−1 mod G and B=w−Az mod G. At G=1 both indices are zero. Each index separately is uniform. The conditional means of the centered residues are r+c(i−G/2) and u+e(j−G/2). Thus the unweighted expectation for this pair is

    (r−c/2)(u−e/2) + ce [ E(ij)−(G−1)²/4 ].

For M=floor_moments(G,G,A,B,degree=2), compute E(ij)=(A M[2,0]+B M[1,0]−G M[1,1])/G. This mixed moment retains the permutation lost in ONE-294.

Run python3 -B residue_cov.py. All 3900 cases 2≤q≤l≤40, h in {−7,0,1,2,11} agree exactly with direct averages and with swapping the periods and reversing the lag. The final three rows of residue_cov.txt use q=2^80·3^25·5 and l=2^81·3^22·7. Odd lags vanish because both periods are even.

### ONE-296 · Projection onto the shared units

At zero lag a second method reveals the sign mechanism. Write g=gcd(q,l). At g=1 covariance vanishes by independence. Otherwise on units i mod g let f(i)=i−g/2 in least positive representatives, and P_p f(i)=f(p^−1 i mod g) for p coprime to g. Define

    V_q = ∏_{p|q, p∤g} (I−P_p) f.

Then the covariance is Σ_i V_q(i)V_l(i)/g over units. Given m mod g, the two residues are independent. At a nonunit both contributions vanish. At a unit i, exclude the additional primes dividing q by inclusion-exclusion. For a squarefree product a of these primes the chance of a|m is 1/a. Given this, the reduced residue m/a is uniform modulo q/a subject to m/a ≡ a^−1 i mod g, so the conditional average of the centered residue is a f(a^−1 i). Cancellation gives precisely the displayed operator.

When q and l have the same radical R, both products are empty. The covariance simplifies to

    φ(R)/R · [g²+2μ(R)R]/12.

Indeed sum the square of i−g/2 over multiples of each a|R before exclusion. After division by g this gives g²/(12a)+a/6. This explains the successful part of ONE-294. With just one extra distinct prime p across both sides the covariance is ||f−P_p f||²/(2g), hence nonnegative. It vanishes exactly at p≡1 mod g by injectivity of f.

### ONE-297 · A sign reversal at 35 and 42

For 35 and 42 the shared modulus is 7. The two projected vectors, doubled, are

    −4 −8  2 −2  8  4
    −4  6  2 −2 −6  4

giving covariance −2. These two clocks in the arithmetic sum can reduce one another's variance. This is the first negative pair ordered by largest modulus. Run python3 -B cov_first.py for the full comparison through 42 with direct counting and ONE-295. The shorter initial sweep through 40 had none. The exploratory search python3 -B cov_sign.py found 69417 negative cases among 355900 projected pairs with 3≤g≤70, each side extended by up to three primes from 2 through 31 outside g, disjoint across sides and ordered by multiplier. See cov_sign.txt and cov_first.txt.

## A missing frequency returns one order later

### ONE-298 · The only absent leading frequency

For the leading function F of ONE-282 at any integer s≥3, the average of F(m) exp(−2πi hm/k) over growing integer intervals, with h/k reduced, is

    ζ(r)/ζ(r+1) · [φ(k)+λ μ(k)] / [k^(r+1) ∏_{p|k}(1−p^(−r−1))].

It vanishes **only at five clocks and denominator three**. Thus the normalized mean in each of the three residue classes is exactly the same for five clocks. Yet the band index needs the full factor 27 of its period by ONE-288.

To see the formula, write F(m)=Σ_{d|m}[φ(d)+λζ(r)μ(d)]/d^r by inclusion-exclusion. The Fourier average of [d|m] is 1/d if k divides d, zero otherwise. Absolute convergence allows termwise averaging. In the φ part the full sum is ζ(r)/ζ(r+1). Restricting to multiples of p^j multiplies it by φ(p^j)p^(−j(r+1))/(1−p^(−r−1)), from a geometric series. In the μ part the full sum before λζ(r) is 1/ζ(r+1), and the restriction has the same multiplier with φ replaced by μ. This gives the formula. Cancellation requires μ(k)=−1 and φ(k)=λ. For k>2 the totient is even by pairing signs. Since 1<λ≤3 it must be 2, hence s=5. A squarefree k of odd prime count with φ(k)=2 is 3. The cases 1,2 are immediate.

The same formula with r changed and λ held fixed shows that H_s, a difference of two such functions at r−1 and r, also lacks the period-three component at s=5.

### ONE-299 · Recovering direction at three

Put χ(m)=0,1,−1 on residues 0,1,2 modulo 3. For any s≥3,

    E[J_r | m mod 3] = −χ(m) D_r/2,
    D_r = ζ(r)/(3^r L(r,χ)),    L(r,χ)=Σ_{a≥1}χ(a)/a^r.

Indeed terms with 3∤q give zero by independence. For q=3j apply the projection in ONE-296 onto units mod 3. Each distinct p|j other than three multiplies the sawtooth by 1−χ(p), and it starts at −χ/2. Summing over j gives the Euler product displayed above. Nonunits give zero. Hence the first correction separates both orientations even at the exceptional order.

Run python3 -B three_line.py. SAMcalc TernaryBall with the zeta series in band_extra.py and grouped positive terms of L gives D₈≈0.000153635412674. The remainder after N pairs is between zero and (3N+1)^−r by the alternating estimate. The symbol scan finds just (5,3) through s=20 and k=500. Direct averages on q divisible by three through 50 and 500 agree within the absolute tail bound 1/[2(r−2)Q^(r−2)] at r=4,6,8 (line_more.txt).

ONE-299a. In three_line_precision.py the 10000-pair L enclosure sufficed for the main display but straddled a 22-place error display at r=4. The assertion stopped in three_line.err. The corrected three_line.py uses 300000 pairs at r=4 and caches L-derived values. No control_outcome returned.

### ONE-300 · A window that reads the correction without subtracting F

For m=N+i+j, n=m−1, average over the N² pairs 0≤i,j<N. Then

    mean χ(m) n W(n,s)  →  −(s+2) D_r/3.

Only 2N−1 different lengths are used, weighted in a triangle. This filter operates directly on exact duration probabilities. A factor n compensates for the order of the correction. A simple unweighted sum risks an endpoint contribution at that scale.

For any fixed odd periodic test b(m), the same averaging gives (s+2)E[b J_r]. To verify it use ONE-291. The remainder vanishes. The term bH_s averages to zero by reflection, using uniform approximation by periodic sums. The same approximation gives the ordinary limiting average of bJ_r. For n b F use the divisor expansion in ONE-298. For each d the sequence b(m)[d|m] has mean zero by reflection and partial sums bounded independently of d by the period of b times its supremum, by looking only at multiples of d. Summation by parts in i gives a uniform O_b(1) bound for the normalized weighted average. At each fixed d the sequence is a finite sum of nonconstant exponentials. For each one, a geometric sum in one index is bounded, and a linearly weighted geometric sum in the other is O(N). Division by N² therefore gives zero in the limit. Absolute summability over d finishes the argument.

Run python3 -B window_line.py for direct rational contact counts followed by SAM ternary summation. At five clocks the limit is about −0.000358482630. At N=384 the outputs are −0.000366611616 for three bins and −0.000366637578 for two bins, rounded down to 12 decimal places (window_line.txt). No leading-product input enters the filter.

### ONE-301 · A nonzero sine response at every denominator k≥3

Choose b(m)=sin(2πm/k). The limit in ONE-300 is strictly negative for all k≥3 and s≥3. This gives a single orientation test at every such scale.

Only q divisible by k contributes to E[b J_r], since otherwise averaging over shifts by q cancels b. Summing the projections of those q onto units mod k as in ONE-296 gives

    ζ(r) k^(−r) ∏_{p∤k}(I−p^(−r) P_p) f,

zero off the units. This follows by summing powers of each prime, since when p∤k its positive powers all supply the same I−P_p. Set z to the mean of b² over units. Then z≥1/4. Indeed the mean of cos(4πm/k) there equals μ(t)/φ(t) with t=k/gcd(k,2), by reducing onto the units mod t with equal multiplicities and inclusion-exclusion of nonunits in the sum of roots of unity. For t≥2 the ratio is at most 1/2.

On the units f and b have opposite signs and |f|≥k|b|/(2π) by the sine bound at the half turn. Thus the mean product is at most −kz/(2π). The absolute contribution after pairing b with all nonidentity terms in the expansion is at most k(ζ(4)−1)√z/2 by Cauchy-Schwarz and |f|≤k/2. This is strictly smaller since ζ(4)−1<1/(2π). The common positive multiplier and unit density preserve strict negativity. At k=2 every odd periodic test vanishes identically, explaining the endpoint of the theorem.

## Inferring a rate distribution from agreement durations alone

### ONE-302 · A change of question

Suppose each trial supplies just the probability of an agreement run of exactly n ticks with disagreement at the two neighbors. The words, periods and rates themselves have all been discarded. Can we recover how rates were distributed? With a single unknown clock population and uniform reference clocks we recover **exactly the average over the sensor symmetries**, and suitably prepared references recover the entire continuous density. These statements concern exact probabilities over lengths. The cost of estimating rare probabilities from finite samples is a separate question.

Take s≥3 independent clocks with independent uniform initial phases and continuous rate densities f_i on the circle. Use K≥3 equal bins. Let b(u)=∏ f_i(u), and define the even function of period one

    B(x)=Σ_{j=0}^{K−1} [b((j+x)/K)+b((j−x)/K)]/(2K).

Write U_q for units mod q in least nonnegative representatives and use U₁={0}, inverse zero there. Set W=2 K^(2s−2) n^(s+2) R_{n,s}/[s(s−1)]. The forward law is

    W = F_B(m) + o(1),     m=n+1,
    F_B(m) = Σ_{q|m} q^(−r) Σ_{a∈U_q} B(a/q)
            + λ Σ_{gcd(q,m)=1} q^(−r) B((m^−1 mod q)/q).

Here r=2s−2, λ=1+8/r. For Lipschitz densities the error is O(1/n) with fixed sensor, order and densities.

Indeed in a cell of fixed period q>1 the slopes in bin units differ from j+p/q by at most 1/[q min(D,E)], using the two triangles in ONE-276. The initial phases are uniform. Hence the joint density on the event can be replaced by b((j+p/q)/K) with uniformly vanishing error times its unweighted volume for q≤n/4. In this range the deviations are O(1/n), including q=1 by the affine halves. At larger q the uniform tail estimates in ONE-281 apply multiplied by the product of the individual suprema. For each p the K starting labels and K slope shifts average out the shifts in b after scaling. For q|m there are both orders and a complete sum over the unit slopes because contact separation runs over all units. In the coprime case p is ± the inverse of m by ONE-277. This gives the two signs in B. For q=1 both halves approach an integer slope. ONE-281 supplies the remaining error uniformly and the same truncation bounds hold with bounded weights.

### ONE-303 · Isolating two rate samples

Take a prime P. Let m tend through integers divisible by every fixed power of every other prime eventually, with m≡a^−1 mod P for a unit a. Such sequences exist by simultaneous congruences. Compare with a sequence using c instead of a, fixing the full unit residues modulo growing powers of P as well, for example m≡a^−1 versus c^−1 modulo P^j at step j. By uniform convergence of both series the limiting divisor parts are identical. The only surviving coprime terms have q a power of P or one. Subtract and multiply by P^r/λ. The result differs from B(a/P)−B(c/P) by at most

    2 ||B||∞/(P^r−1).

As P grows these grids become dense. Thus all differences of B are determined. To find the additive constant, take m divisible eventually by every fixed positive integer. Evaluate F_B there with a provisional B. A constant shift h changes the result by h[ζ(r−1)/ζ(r)+λ], a known strictly positive multiple. For a single unknown density with all others uniform there is an easier normalization, since the integral of B equals one.

### ONE-304 · Use ordinary lengths instead

The preceding proof can involve very long runs. An alternative uses the mean over ordinary lengths with m^−1 ≡ a mod P for each a=1,…,P−1. Let Y(a) be this limiting mean of W. Subtract its average over a, denoting this centering by brackets. Define

    T_j B(x)=Σ_{i=0}^{j−1} B((x+i)/j)/j,
    G=Σ_{j≥1} j^(−r) T_j B,      P_d h(a)=h(d^−1 a mod P),  P∤d.

The grid inversion is exact.

    [G(a/P)] = (P^r/λ) Σ_{P∤d} d^(−r−1) P_d [Y](a).

To derive it, terms with P∤q have identical conditional means by independence of residues. Terms with P|q cannot contribute to the divisor part. Write q=Pj. Of the j possible lifts of m, those invertible mod q are in bijection under inversion with the lifts a+iP coprime to j. Thus after scaling the remaining uncentered sum is

    Σ_{j≥1} j^(−r−1) Σ_{0≤i<j, gcd(a+iP,j)=1} B((a+iP)/(Pj)).

Exclude divisors d of j by Möbius inversion. Only d coprime to P can divide a+iP. Dividing those numerators by d gives exactly the lifts of d^−1 a mod P at the smaller scale j/d. The resulting operator on G is Σ_{P∤d} μ(d)d^(−r−1) P_d. Since the permutations compose by multiplication and commute with centering, its inverse is the sum without μ in the displayed grid formula.

The centered grids determine G up to a single constant by continuity, since differences on each grid approach any desired difference. Finally

    B=Σ_{j≥1} μ(j) j^(−r) T_j G.

This follows from T_i T_j=T_(ij) by enumerating the lifts. Both inversions are absolutely convergent in supremum norm. Their operator norms are bounded by ζ(r+1) and ζ(r) respectively before the initial scale change. Each tail past D is bounded by the input norm times D^(−r)/r or D^(1−r)/(r−1) respectively. In particular the sampling factor P^r is a genuine sensitivity cost of this construction.

### ONE-305 · A finite sampling bound

For Lipschitz densities the reconstruction can use lengths polynomial in grid size. In each class take m=Pt+(a^−1 mod P) for T≤t<2T. The conditional mean differs from Y(a) by O(1/T), uniformly in P and a. Indeed each q term in ONE-302 is periodic in t with period at most q and bounded by a constant times q^(1−r). Its incomplete last period costs at most twice the bound times q/T. These errors sum since r≥4. The forward approximation costs O(1/(PT)) separately. After centering and inverting the finite grid this gives O(P^r/T). G is Lipschitz by the absolutely summable series of Lipschitz constants. Linear interpolation with constant extension to the two missing endpoints costs O(1/P) in addition. Thus T≥P^(r+1) gives O(1/P) uniform reconstruction up to an additive constant, including the final inverse. For a single unknown density use integral one to restore the constant. For general products ONE-303 fixes it in the limit. This sufficient length bound leaves scope for improved sampling.

### ONE-306 · Exactly what a single population can hide

Let f be the only unknown rate density and the others uniform. Two continuous densities give the same exact duration probabilities at **every** length if and only if they have the same B. Necessity follows from ONE-303. For sufficiency, the probability given the unknown rate u is unchanged when all clocks are sped up by j/K. This adds the same integer jt to every label modulo K. Reflecting phases and rates together preserves every comparison off the measure-zero bin boundaries. The other clocks remain uniform under both operations. Thus the probability kernel averages against precisely the folded density B. For example uniform rates and 1+cos(2πu)/2 cannot be distinguished at any K≥3 this way.

With calibrated references one can instead recover all of f. For each of the 2K open intervals cut out by multiples of 1/(2K), prepare one reference density g positive inside this interval and zero outside, continuous and normalized, keeping all remaining references uniform. A triangular density works. For 0<x<1/2 exactly one of (j±x)/K is in the chosen interval. The reconstruction gives B(x)=f(u)g(u)/(2K) there. Divide and extend by continuity. This uses 2K settings.

Within methods using only the resulting leading functions B and continuous reference profiles, 2K settings are necessary for unrestricted continuous unknowns. At each interior x the 2K values are acted on by a matrix with one row per setting. With fewer rows, take a small open interval on which a maximal nonzero minor is invertible and the rank is constant (the identically zero case is immediate). Solve for its pivot coordinates using one free coordinate set to one, the others zero. This gives a nonvanishing continuous kernel section there. Multiply by two nonzero continuous bumps of disjoint compact support there, and take a nonzero linear combination whose unfolded integral vanishes. A sufficiently small multiple added to the uniform density preserves positivity and normalization without changing any B. The lower bound concerns leading profiles. The exact finite probabilities with nonuniform references could contain extra information.

### ONE-307 · Exact contact integrals with one biased clock

Take the density f(u)=6x(1−x), x={Ku}, and s−1 uniform references. This makes B(x)=6x(1−x) on the unit interval. A triangle of ordinary area A=1/(2q²D), starting at x=p/q with signed slope extent t=±1/(qD), has weighted area

    A [6x(1−x)+(2−4x)t−t²].

The relative displacement in the triangle has density 2(1−z) on [0,1], with first moments 1/3 and 1/6. Use the minus sign on side D and plus on E. Keep both areas through additions and subtractions, then replace every power A^s in inclusion-exclusion by weighted area times ordinary area to power s−1. Reflection allows doubling in ONE-277. The affine halves have the same weighted mass by symmetry.

Run python3 -B weighted_duration.py. All direct contact counts agree with second differences of the full weighted survival sum from n=2 through 25 at s=3,4,5. In weighted_duration.txt the longer examples compare m and 2m with identical prime support {2,3,7} and use P=5. ONE-307a. Taking just this difference times 625/3 does not isolate the two desired samples. At m=504 the sign is wrong (2.55688 versus −0.48), and at 16128 the value is 0.59623 versus 0.48. Here other primes are still free and finite errors are amplified. Run python3 -B weighted_pairs.py for a further trial combining differences at m and 4m with weights −1/3,4/3. This preserves the two target values up to reflection. The five errors in weighted_pairs.txt range in magnitude from 0.01266 to 0.07055. No control_outcome returned.

### ONE-308 · Working inversion on 2598 durations

Generate the probability data by python3 -B weighted_data.py > weighted_data.txt. This step takes longer than the inversion. Use the retained file directly for a quick trial. Each row records m and the two TernaryBall integer bounds on W in units of 3^(−160), for s=3 and 3≤m≤2600. Only the probabilities enter the reconstruction. The reference density enters the error check.

Run python3 -B recover_rates.py and python3 -B recover_fast.py. Each grid uses all available m through N in each inverse residue class. The first script compares equal weights and weights [(m−3)(N−m)]³, normalized separately in each class. The second takes twice the tapered grid through N minus the tapered grid through N/2, then averages reflected sample pairs. This is designed to attenuate a first-order finite error. It uses the same stored data. For ONE-304 truncate the permutation sum at 64 and the T sum at 20. SAMcalc PairedPrimeEngine.dirichlet_inverse generates the Möbius weights and dirichlet_convolve checks them. Use a local three-point quadratic on the centered grid and extrapolate with the first or last three points at the ends. Integrate each half-grid polynomial piece by Simpson's rule to impose integral one. Each T_j preserves the integral by substitution. The example has a useful check since T_j B=1+(B−1)/j² by summing the quadratic.

At P=5,N=2600 the reconstructions give the following results, rounded.

| x | true | plain | tapered | two scales with reflection |
|---|---|---|---|---|
| 0 | 0 | −8.035580 | −0.030120 | −0.000100 |
| 0.1 | 0.54 | −3.107713 | 0.525197 | 0.539954 |
| 0.2 | 0.96 | 0.415279 | 0.956896 | 0.959996 |
| 0.3 | 1.26 | 2.533395 | 1.264976 | 1.260026 |
| 0.4 | 1.44 | 3.246637 | 1.449437 | 1.440044 |
| 0.5 | 1.50 | 1.388016 | 1.508977 | 1.500050 |

The last method's maximum absolute error on these six points is below 0.0001. In recover_rates.txt and recover_fast.txt the final column is the floor of a ball upper bound on the maximum error times a million. No positivity clipping is used. ONE-308a. Grid refinement alone can worsen the result. At the same N the two-scale maximum for P=23 exceeds 0.15, consistent with amplification by P^4. The small P=5 grid is particularly well matched to the quadratic example. The table is a finite numerical comparison. ONE-305 gives a separate sufficient asymptotic sampling rule. No control_outcome returned.

ONE-308b. An initial interpolation implementation evaluated shared half-grid boundaries using a single neighboring quadratic, even in the adjacent piece's Simpson formula. Neighboring fitted polynomials need not agree there. recover_prelim.py and recover_prelim.txt preserve the 1200-length-cutoff display. The current implementation fixes the stencil within each integration panel including both endpoints. No control_outcome returned.

### ONE-309 · A finite histogram from consecutive durations

Let just one population be unknown. Suppose its folded density B is constant with values x_i on the d equal intervals of [0,1/2], extended by reflection. They sum to d. For every d from 2 through 30 and s=2,3,4, exact bracketed probabilities at lengths 1 through d−1 suffice at K≥3. This is a finite rank result. ONE-313 below gives a different schedule working for all d.

For the proof by computation let Z(n) be K^(2s−2) times the chance of unanimous agreement at n consecutive ticks. Z(1)=K^(s−1) and Z(2)=1 because the uniform references give independent uniform pairs. Each scaled bracketed probability is Z(n)−2Z(n+1)+Z(n+2) by stationarity. Thus the data correspond to Z(2),…,Z(d+1) including the normalization.

Construct a row for Z(n) by cutting the triangles of ONE-271 into the chosen bins. For a signed displacement from the bend the relative coordinate z has density 2(1−z), hence a cut from a to b contributes fraction (b−a)(2−a−b). Multiply by the ordinary cell area to power s−1 for the references. Use reflection to count the left triangles twice and fold the resulting coefficients. The affine halves are handled together. In python3 -B rate_hist.py SAMcalc's rational _inverse eliminates each matrix. All 87 are invertible. In rate_hist.txt the last two columns are the maximum absolute row sum of the inverse and the same norm after scaling inverse columns by the Z(n) for uniform input. These are sensitivity measures for errors on scaled survival probabilities.

### ONE-310 · From three fractions to four bins

At s=K=3 take the exact bracketed probabilities

    3649/41472, 7183/746496, 41/46656.

Multiply them by 81 and subtract 7 from the first. Prepend 1. Solve the following matrix against the resulting column.

    1/4          1/4          1/4          1/4
    29/512       23/512       17/512       11/512
    737/4608     803/4608     109/576      245/1152
    409/18432    395/18432    427/18432    217/18432

The density values are **1/4, 3/4, 5/4, 7/4**. Run python3 -B rate_cert.py. The interval certificate uses SAMcalc BallMatrix.solve_verified at 160 trits. At d=3,4,10,20,30 with x_i=(2i+1)/d every interval contains the exact answer with width below 10^−50. The last case has maximum absolute row sum on raw probability errors between 3103209335948 and 3103209335949 with normalization exact. This amplification led to the shorter schedules below.

ONE-310a. The first check compared the scaled survival row sum against the raw uniform probability, differing by 81. See rate_unscaled.py and rate_unscaled.err. The corrected comparison in rate_cert.py includes K^(2s−2). No control_outcome returned.

## Short schedules as a rate spectrometer

### ONE-311 · Three ticks suffice per measurement

Use the same one unknown population, uniform phase and s−1 independent uniform references, s≥2. Now ask only whether all clocks agree on the three ticks **0,k,2k**, with no condition at neighboring ticks. This is a change in the measurement. Let the probability be p_k. For K≥3 set

    h(x)=1−2||x||,     ||x||=distance to the nearest integer,
    y_k = [(4K²)^(s−1) p_k−1]/[2^(s−1)−1].

Then y_k=∫ B(x)h(kx) dx over one period. Indeed the fractional slope in bin units over the step is {KkU}. For fixed slope the two increments of the unknown clock are equal with probability h, by translating the uniform phase. For a uniform reference a particular affine word has area 1/(2K²), any nonaffine word 1/(4K²), by the length-three cells of ONE-271. Given the unknown word multiply the corresponding probability over all references. This gives the transform directly. At K=2 the two word probabilities are both 1/8, so these triples give no information about the unknown rate.

### ONE-312 · All continuous folded profiles by odd multiples

Put C_j=∫ B(x) cos(2πjx) dx. The triangle has mean 1/2 and cosine coefficients 4/(π²j²) for odd j, zero for positive even j, by piecewise integration. Therefore

    S_k=(π²/4)(y_k−1/2)=Σ_{j odd} C_(kj)/j²,
    C_k=Σ_{j odd} μ(j) S_(kj)/j².

All series converge absolutely and the inverse follows by grouping products. Uniform error ε in S gives error at most (π²/8)ε in each recovered moment. The even continuous density is determined by its moments. For instance take the arithmetic means of its Fourier partial sums, which convolve B with the nonnegative unit-integral kernels |Σ_{j=0}^{M−1}exp(2πijx)|²/M. The mass outside any neighborhood of zero tends to zero, giving uniform convergence by continuity.

### ONE-313 · The optimal number of measurements for every histogram size

For d folded bins as in ONE-309, **k=1 through d−1 suffice**, for every d≥2. These d−1 probabilities are minimal among fixed scalar linear measurements because the positive histograms with integral one have dimension d−1.

For 1≤a<d,

    C_a = sinc(πa/(2d)) Σ_i x_i cos(πa(i+1/2)/d)/d,

where sinc(t)=sin(t)/t. The cosine columns with the constant form an orthogonal basis by geometric summation. Also C_n=0 at positive multiples of d, and for n=2dh±a positive, C_n=±(a/n)C_a. This follows by integrating to the sine values at the bin boundaries. Thus each higher moment is zero or a known multiple of one of the first d−1 with absolute factor at most one. The map from those moments to S_1,…,S_(d−1) is I+E with maximum absolute row sum of E at most π²/8−1<0.234. The geometric inverse converges. This gives a direct bound on the largest density error from maximum error ε in y,

    π(d−1) (π²/4) ε / (2−π²/8),

since sinc≥2/π on this range and the nonconstant inverse cosine coefficients have factor two. The dependence on d cannot be reduced below linear order for these schedules. Perturb one density bin by δ and another by −δ, preserving positivity. Each y changes by at most δ/d since h lies in [0,1].

### ONE-314 · A rational reader and its sensitivity

No trigonometric evaluation is necessary. The primitive of h from zero to z=j+t, integer j≥0 and 0≤t<1, is

    H(z)=j/2 + { t−t² for t≤1/2,   1/4+(t−1/2)² otherwise }.

Use a row of 1/d for normalization and entries 2[H(k(i+1)/(2d))−H(ki/(2d))]/k in row k. Run python3 -B triple_rates.py. The implementation uses SAMcalc floor_div for the primitive, _inverse for sensitivity and BallMatrix.solve_verified at 96 trits for recovery. At s=K=3 the three probabilities

    65/41472, 5/2592, 79/41472

return the same four bins as ONE-310. At 30 bins the raw probability error gain rounds up to **46724**, versus 3103209335949 for the consecutive durations. Both use 29 probabilities with the same absolute error convention. The triples use just three observations each and can span 58 ticks. The consecutive comparison uses bracketed events up to length 29 and two neighboring ticks. The gain compares probability errors, with no assumption on their experimental acquisition cost.

## Four binary ticks and a removable blind spot

### ONE-315 · Reducing all words to one parity

Keep one unknown rate density with all other rates uniform, and K=2. Now use the four distinct times 0,k,Lk,(L+1)k, integer k≥1,L≥2. Use B from ONE-302 for K=2 with just the unknown density. Every set of at most three distinct binary readings of a uniform reference is independent uniform. Indeed every pair is independent by ONE-207 and a half-turn of the initial phase flips all signs, killing every odd product. Thus no agreement probability on fewer than four ticks can see the unknown distribution.

On four ticks the only remaining moment is the mean product of signs (assign +1 to the lower half). For a fixed unknown rate U put x={2kU}. The event of different half-turn labels at 0,k is an interval of length {2kU} in doubled phase, or its complement, by counting half-turn crossings. The later pair translates that interval by Lx. The measure of their symmetric difference is twice min(||x||,||Lx||). Thus the mean sign product is

    g_L(x)=1−4 min(||x||,||Lx||).

Let b(x)={x}²−{x}+1/6. The following identity holds pointwise.

    g_L(x)=1/3+4b(x)+4b(Lx)−2b((L−1)x)−2b((L+1)x).

Both sides are continuous piecewise linear because the quadratic terms cancel. For the minimum, at internal zeros of ||Lx|| the slope jump is 2L. Crossings away from zero and 1/2 at (L±1)x integral switch the smaller branch with jump −(L±1) respectively. At 1/2 for odd L both crossings coincide with total jump −2L. At zero the jump is 2. These agree after scaling with the jumps from b, whose derivative drops by two at integers. Periodicity and equality at zero finish the argument.

Since b has mean zero, uniform reference parity has mean 1/3. Expanding a particular four-label indicator as a product of (1±sign)/2 gives probability 1/12 for each even word and 1/24 for each odd one. The all-clock agreement probability is therefore

    p_(L,k) = [(1+M_(L,k))/12^(s−1)+(1−M_(L,k))/24^(s−1)]/2,
    M_(L,k) = ∫ B(x) g_L(kx) dx.

This measurement gives M by a known affine rescaling.

### ONE-316 · A short formula for changing spacings

Write X_j for dilation of a sequence, (X_j C)_k=C_(jk). Since b has cosine coefficients 1/(π²j²) by two integrations, put

    R_L(k)=π²(M_(L,k)−1/3)/2,
    A_L=2I+2X_L−X_(L−1)−X_(L+1).

Then R_L=(Σ j^−2 X_j) A_L C. Here and below sums without a restriction are over all positive j. The first factor has inverse Σ μ(j)j^−2 X_j by absolute convergence. For histograms, multiplying by k gives instead

    k R_L(k) = [(Σ j^−3 X_j)(2I+2X_L/L−X_(L−1)/(L−1)−X_(L+1)/(L+1)) D]_k,

where D_k=k C_k is odd periodic modulo 2d by ONE-313. Each dilation preserves that space, so k=1,…,d−1 suffices to determine the entire left side. The first factor again inverts by Möbius summation. The word “odd” here means D_(−k)=−D_k.

### ONE-317 · Consecutive binary samples lose exactly the multiples of three in histogram size

Take L=2. In the histogram representation the remaining operator is I+X₂−X₃/3. If 3∤d, multiplying by three gives an integer matrix reducing to the signed permutation −X₃ modulo three since 3 is invertible modulo 2d. Hence it is nonsingular. If 3|d the nonzero histogram perturbation

    1_{||x||<1/3}−2/3

has D_k=sin(2πk/3)/π, killed by this operator. A small multiple added to density one preserves positivity and normalization. Even knowing every dilation of the four consecutive ticks fails to distinguish the two densities. For a continuous example use C_(2^a)=(−1/2)^a for a≥0 and zero elsewhere as the coefficients of a mean-zero perturbation (sum 2C_j cos(2πjx)). The absolutely convergent series is annihilated by I+2X₂−X₃. Both examples use exact probabilities. No control_outcome returned for the local singular matrices.

### ONE-318 · Skip the middle tick

Use L=3, giving 0,k,3k,4k. For histograms the operator on D becomes

    2I+(2/3)X₃−X₂/2−X₄/4.

Its off-diagonal perturbation has norm at most 2/3+1/2+1/4<2 in the supremum norm. Hence the inverse exists by geometric summation. For every d≥2 the d−1 probabilities determine the histogram. This meets both the scalar count lower bound and the binary minimum of four readings per informative schedule. The span is at most 4(d−1).

For a longer but well-conditioned alternative use L=2d. On odd periodic D, the three dilations with indices L,L−1,L+1 act as zero, minus identity, identity. Thus the operator reduces to 2+2/(L²−1) times identity. In ordinary C coordinates the remaining sum is Σ j^−2 C_(kj) with this same multiplier. Its inverse on the histogram has bounded maximum norm independently of d by the alias rule and Σ_{j≥2}j^−2<1. This yields O(d) density error gain as in ONE-313.

### ONE-319 · Exact decay threshold at L=3

Let α₀ be the unique positive root

    3^(−α)+(2^(−α)+4^(−α))/2=1.

The Fourier decay assumption C_n=O(n^−α) guarantees identification from all L=3 data exactly for α>α₀. Indeed on the space with norm sup n^α |C_n| the dilation X_j has norm at most j^−α, giving a contraction for the inverse of 2I+2X₃−X₂−X₄. At equality set C_(2^a 3^b)=2^(−aα₀)(−3^(−α₀))^b for a,b≥0 and zero elsewhere. This absolutely summable perturbation satisfies the equality exponent and every weaker bound. It is killed by the same operator. As in ONE-317 scale its cosine series down and add one to obtain an indistinguishable continuous density. Run python3 -B smooth_bound.py for a TernaryBall bisection using native_log and native_exp. The root begins 0.6609630351624921329635961.

### ONE-320 · Recover all continuous profiles

If both L=2 and 3 are recorded, A₃+2A₂=(4I−X₂)(I+X₂). The first factor is invertible by a geometric series. The second is injective on sequences tending to zero, since iteration of a null relation forces |C_k|=|C_(2^j k)| for every j. Its alternating finite inverse has a single remainder tending to zero there. Continuous densities have vanishing cosine coefficients by uniform approximation by step functions and direct integration.

There is a more stable route using just **one probability per k**. Randomize L uniformly over 2,3,4 independently on each trial and discard the choice. The same affine scaling reads the average M. Now the average operator is

    (5I+X₂+X₄−X₅)/3.

Its perturbation norm is less than its diagonal on bounded sequences, giving inverse norm at most 3/2 after the Möbius filter. For a histogram, kR(k) remains odd periodic. Extend first by that rule. An error ≤ε in the measured R at the first d−1 indices then grows to at most ε in R at every positive index, by the factor a/n in the alias formula. The two inversions and cosine reconstruction therefore have O(d) error gain at span only 5(d−1).

### ONE-321 · Binary reproduction

Run python3 -B binary_rates.py. Use the primitive of b at fractional argument t, namely t(t−1/2)(t−1)/3, to integrate the identity in ONE-315 on each histogram bin. The program uses floor_div, _inverse and BallMatrix.solve_verified with 96 trits. See binary_rates.txt. At d=4,s=3,L=3 the raw probabilities 11/2304, 1/192 and 71/13824 recover the increasing four-bin profile of ONE-310. At d=30 the raw error gain ceilings are 61944 for L=3 and 43244 for L=60. The L=2 matrix is singular at d=3,6,12,30 in the tested set {2,3,4,5,6,10,12,20,30}. Every nonsingular test encloses the exact answer with coordinate widths at most 10^−35. The same width bound holds on the triple schedules of ONE-314 at d=2,3,4,5,10,20,30,48,64. See also triple64.txt for the separate 64-bin execution.

### ONE-322 · A direct check without the kernels

Run python3 -B rate_check.py. In this independent rational check the rate is cut at every histogram boundary and every crossing of phase cut lines for the specified schedule. Between crossings, the phase interval yielding a particular word has linear width. Its midpoint width times rate span integrates it exactly. Accumulate the actual word probabilities separately for the uniform and unknown populations. This verifies all 45 binary four-tick cases, all 30 multiple-bin triples and 40 multiple-bin consecutive survival cases at d=2 through 6, s=3, K=2 for the former and K=3,4 for the latter. Each binary reference word encountered has its predicted parity mass. See rate_check.txt.

### ONE-323 · Every fixed binary spacing has a sharp threshold

ONE-319 extends to every L≥2. The critical exponent α_L is the unique positive root

    2 L^(−α)+(L−1)^(−α)+(L+1)^(−α)=2.

The guarantee from C_k=O(k^−α) holds exactly above it. The proof of sufficiency is the same contraction. For sharpness, take completely multiplicative complex coefficients supported on products of primes dividing L(L²−1). On those primes use modulus p^(−α_L), with phase zero except for one p dividing L to exact exponent a. There choose phase π/a. Thus the coefficient at L is negative and those at L±1 positive. Multiplicativity and the equality above make the whole sequence null for A_L. Take real parts. The first coefficient is one and absolute summability follows from finitely many geometric series. This again produces a continuous invisible perturbation.

At L=2 the threshold begins 1.3646005647089980567775823. It decreases to zero with L by the defining equation. In particular **every L≥3** works on all histograms using the finite odd periodic formulation, since the exponent-one contraction holds. Run python3 -B binary_mix.py for the ternary root enclosures.

### ONE-324 · How to randomize the spacing

Among all probability weights w_L on 2≤L≤M, the largest possible diagonal coefficient minus the sum of absolute off-diagonal coefficients in Σ w_L A_L is

    2−4/floor(M²/4).

This optimizes the direct geometric inverse bound. For M=4 use probabilities **1/4,1/2,1/4**. The operator (7I+2X₃−X₅)/4 has inverse norm at most one after Möbius summation.

Indeed set w zero outside the range. The diagonal is 2−w₂ and the other coefficients t_i=2w_i−w_(i−1)−w_(i+1), i=2,…,M+1, sum to w₂. The margin is 2−2Σ max(t_i,0). Summing by parts with u_i=(i−1)(M+1−i)/2 gives 1=Σ t_i u_i since its negative second difference is one and its boundary values vanish. The largest u is floor(M²/4)/2. To attain equality take w linear from zero at 1 to its peak at a maximizing index, then linear down to zero at M+1 and normalize. The only positive second-difference coefficient is at the peak. In binary_mix.txt the d=12,s=3 raw gain ceilings for M=4 are 20698 with the peaked weights and 21374 with equal weights. The tested peak choices M=4 through 9 all recover the increasing histogram to widths below 10^−50 using BallMatrix.solve_verified.

## A large reader built from packed products

### ONE-325 · Two convolutions replace the dense histogram matrix

Return to ONE-311. Let the number of folded bins be an odd prime p and the density values be p w_i/T for nonnegative integer weights of known positive total T. Define the signed kernel F on residues modulo 2p by F(r)=r(p−r) for 0≤r≤p and F(2p−r)=−F(r). This satisfies F(r+p)=−F(r). Write J_i=w_(i−1)−w_i for 1≤i<p. From the primitive of ONE-314 by telescoping,

    z_k=2kpT(y_k−1/2)=Σ_{i=1}^{p−1} J_i F(ki),    1≤k<p.

Extend J by odd symmetry modulo 2p and zero at 0,p. For each nonzero residue a modulo p, denote its even and odd lifts by e(a),o(a). Put

    U(a)=J_(e(a))+J_(o(a)),    V(a)=J_(e(a))−J_(o(a)),
    f(a)=F(e(a)).

Both jump functions are odd on the units modulo p. The original sum is half the full sum over the two lifts. At even k both kernel values are f(ka). At odd k the odd lift changes sign. Pair a and −a to remove the half. Thus the two channels use exactly the same matrix H.

Choose a generator g of the units mod p and h=(p−1)/2. Powers g^i, 0≤i<h, give representatives up to sign. Orient rows similarly, using the negative of z_(p−x) if x=g^j in least positive residues has the wrong parity for that channel. Then

    H_(ji)=f(g^(j+i)),   0≤i,j<h.

The kernel at an index h higher changes sign. Reverse the input indices by mapping (v₀,v₁,…,v_(h−1)) to (v₀,−v_(h−1),…,−v₁), multiply by the kernel polynomial and reduce modulo X^h+1. This gives exactly Hv. The implementation uses SAMcalc 3.1's internal _integer_convolution in packed mode followed by one subtraction per wrapped coefficient. No dense matrix is materialized. After recovering U,V, undo the signed sums, integrate the jumps and choose the common offset by the known total.

### ONE-326 · The prime blocks are nearly isometries

All singular values of H are within 5.2 percent of 4p^(5/2)/π³, independent of p. Thus

    ||I−60 H²/p^5||₂ < 0.12.

To see this, the signed reversal is orthogonal, and negacyclic multiplication diagonalizes on the orthogonal vectors at the roots of X^h=−1 by polynomial evaluation. Each such root defines a character χ(g) of the units with χ(−1)=−1. Its multiplier is one half of Σ_{a≠0} f(a)χ(a) since both factors change sign. Write a=2x. From the integrated triangle series,

    f(2x) = 8p²/π³ Σ_{j odd} sin(2πjx/p)/j³.

For p∤j the character sum against the sine has magnitude √p. In detail the exponential sum at j is the sum at one times the conjugate character at j, by substitution. Oddness makes the negative-frequency sum its negative. The squared magnitude at one is Σ_{t≠0} χ(t)Σ_{y≠0} exp(2πi(t−1)y/p)=p since χ is nontrivial. Multiples of p give zero. Thus the j=1 term gives the stated scale and the rest cost at most 7ζ(3)/8−1<0.052 relative (ONE-275). Squaring the bounds and using symmetry of H gives the contraction.

### ONE-327 · Integer recovery with a final equality check

For each channel with right side b start at zero and iterate

    v ← v + 60 H(b−Hv)/p^5,

rounding the increment to a grid of spacing 1/S. The Euclidean error after i iterations is at most

    0.12^i · 2T√h + √h/[2S(1−0.12)].

Use S=3^(ceil(bit_length(p)/2)+3)≥27√p. The bound drops below 1/2 before bit_length(T)+bit_length(p)+8 iterations. At every step try the nearest integer vector and accept when its image equals b exactly. The final weight reconstruction also checks nonnegativity, integral offset and the forward transform. The per-step work is at most three packed products of length h and linear auxiliary work, with no claim of unit-cost large integer multiplication. Generator selection uses trial division of p and p−1 and testing the orders of candidates.

ONE-327a. prime_iter.py compared a generator of factors directly to a list, stopping at the primality assertion. The corrected implementations materialize the list for primality and reuse. See prime_iter.err. No control_outcome returned.

### ONE-328 · The 65,537-bin run

Run python3 -B prime_small.py for the original data in prime_reader.txt. The weights are (53i²+37i+113) mod 1009 starting at zero. All twelve sizes from 3 through 65537 in the script returned every integer exactly. At the nine sizes through 257 direct multiplication by the rational matrix of ONE-314 independently verifies the scaled inputs. The original grid S=3^(number of decimal digits of p + 6) exceeds 27√p at every tested size. prime_reader.py uses the uniform formula of ONE-327.

At p=65537 the total is 31982729. Building the reader and generating the inputs took 0.51317 seconds and inversion with verification took 8.5775 seconds in this run, timed by perf_counter. The combined calculation used 30 packed products and four iterations per channel. The inputs represent exact rescaled probabilities, with no simulation of individual clock trials. There is no timed dense baseline.

### ONE-329 · A ternary measurement budget independent of grid size at fixed total

For **any** d in ONE-313, suppose the density values are d w_i/T with nonnegative integer weights of known total T. Absolute errors at most 1/(36T) in each normalized y_k still allow exact recovery. The bound of ONE-313 multiplied by T/d gives weight error at most π³/[144(2−π²/8)]<1/2, so round to nearest integers. Conversely errors of 1/(2T) can cause ambiguity. Move a single weight unit between two bins. Each normalized probability changes by at most 1/T, so the midpoint is consistent with both. Thus the scale in T is sharp up to constants.

For prime grids the packed reader tolerates these errors directly. In each channel the measured right side is within 2p²T/(36T)=p²/18 per entry. By ONE-326 the Euclidean displacement of its exact real inverse from the true integer vector is below

    √h · p²/(18 · 0.12 p^(5/2)) < 0.328.

Here the smallest singular value exceeds 0.12 p^(5/2). Two distinct integer candidates cannot both be within the measurement bounds. Iterate toward the measured solution as in ONE-327, using 2T√h+1 for the starting error. The grid rounding bound is below 0.022. Once the transient drops below 0.1, rounding recovers the integer solution. The acceptance check uses the original individual error bounds for every reconstructed entry. For integer code c_k representing y_k−1/2 in units 1/Q, the channel check after row orientation is

    18 |Q z_k − 2kpT c_k| ≤ kpQ.

Run python3 -B noisy_prime.py. Round the centered measurements to the nearest integer at scale Q, the smallest power of three at least 54T. Add −1 for odd indices and +1 for even ones. Total error is at most 1.5/Q. This is a one-unit perturbation of each encoded number, not an arbitrary changed digit. The script checks the full signed balanced range. At p=65537 the measurements use **20 trits each**. All weights return exactly in four iterations per channel, with 28 packed products including generation. Inversion took 9.7881 seconds. The input uncertainties are on the scaled y_k, not on unscaled empirical label frequencies.

ONE-329a. The first acceptance test omitted Q on the right, making it too strict and causing an unresolved read at p=3. See noisy_scale.py and noisy_scale.err. The corrected version recovered all eleven sizes in noisy_prime.txt. No control_outcome returned.

### ONE-330 · Powers of two split differently

For d=2^m, m≥1, the jump transform of ONE-325 holds verbatim with d replacing p. Write the kernel as F_d. Group row indices by the exact power 2^a dividing k, and column indices by 2^b dividing i. Orient the odd parts by the representatives 5^j mod 2D up to sign for D=d/2^a or d/2^b respectively, 0≤j<D/2. These representatives work since 5 generates the units 1 mod 4. In fact 5^(2^t)−1 has exact power 2^(t+2) by successive squaring. Signs on indices are applied to the entries as well.

For a+b≥m every entry in the corresponding block vanishes. Otherwise put R=d/2^(a+b), r=R/2. The block has entries

    4^(a+b) F_R(5^(i+j)),

where i,j now index the power lists. The kernel is periodic with period r. For r≥2 it changes sign after r/2 since 5^(r/2)≡1+R mod 2R and multiplying an odd number by 1+R adds R modulo 2R.

For a list of power-of-two length h, form its component at period r≤h by summing by index modulo r and subtracting the second half from the first. At r=1 take just the total. Together these components are invertible by repeated half-sums and half-differences. A component kills all periodic lists that negate at a different half-period, by cancellation. Hence each fixed a and component r of its output sees exactly one b. It equals

    4^(a+b) 2^b · (2 if r>1 else 1)

times the signed convolution block on the input component r from b. Here the output period repeats 2^b times, and subtraction doubles it when r>1. The r=1 block is scalar one.

For r>1 the remaining block, of order R/4, again has a character formula. Extend a negacyclic evaluation character on powers of five to be odd on −1. It is −1 on 1+R. The multiplier equals one quarter of the full character sum against F_R on odd residues mod 2R by these two sign rules. Exponential sums against this character vanish at even frequencies by translating by R. At odd frequencies all have the same modulus by substitution, which is √(2R) by summing their squared moduli using orthogonality. The triangle series of ONE-326 therefore gives singular values within 5.2 percent of 2√2 R^(5/2)/π³. Use the ONE-327 iteration with 120/R^5 instead of 60/p^5. All target components have norm at most 2T by summing absolute jumps. The same rounding argument applies.

### ONE-331 · Dyadic reproduction

Run python3 -B dyadic_reader.py. With the weight rule in ONE-328, all twelve sizes in dyadic_reader.txt through 65536 recovered exactly. Through 256 every scaled input also matched direct multiplication by the matrix from triple_rates.py. At 65536 there were 31982292 weight units, at most five iterations per nontrivial block and 1665 packed products including generation and verification. Build and generation took 0.469 seconds and inversion including verification 6.7745 seconds. Most products are small. The sum of block lengths is O(d), by summing d/2^(a+b+2) over the pairs.

### ONE-332 · A uniform bound for every grid, with no arithmetic restriction

The prime analysis suggested a simpler route. For every d≥2 the full symmetric matrix A_(ki)=F_d(ki), 1≤k,i<d, has **all singular values within 11 percent of 4√2 d^(5/2)/π³**. Thus the normal-equation iteration with multiplier 30/d^5 contracts by a factor below 0.24. The earlier prime and dyadic results exploit structure to give smaller individual products.

Indeed let S_(ki)=sin(πki/d), so SᵀS=(d/2)I by finite geometric summation. Extend vectors by odd symmetry modulo 2d and let X_j take values at j times each index. This dilation has Euclidean operator norm at most √gcd(j,2d) since no residue has more than that many preimages and the full extension doubles the squared norm. Integrating the triangle series gives

    A=(8d²/π³)(I+Σ_{odd j≥3} j^−3 X_j) S.

The perturbation norm is at most Σ_{odd j≥3} j^(−5/2)<0.11, by summing through nine and bounding the rest by half the integral from nine. The upper and lower norm inequalities give the claim. Squaring with 30/d^5 gives the stated contraction. Consequently the fixed-grid iteration and final verification of ONE-327 apply to the entire jump vector without separate blocks, with d replacing p. The starting error is at most 2T and the rounding accumulation at most √d/[2S_grid(1−0.24)].

### ONE-333 · Packed products for arbitrary composite sizes

An arbitrary d still admits a fast integer matrix product. Write N=2d. Group k by q=N/gcd(k,N), so k=(N/q)u, u a unit modulo q with 0<u<q/2. For this q aggregate input jumps by i modulo q. Split the residues into classes of exact additive order r dividing q, written (q/r)j with j a unit modulo r. The kernel is

    F_d(ki)=F_d((N/r)u j).

Orders one and two give zero. Every other class therefore needs one correlation on the multiplicative group of units modulo r. Repeat its values across the corresponding u. This explains both divisor loops of any_reader.py.

For implementation, use independent cyclic coordinates on each prime power factor of r by the Chinese remainder theorem. For powers of two use the sign and power-of-five coordinates of ONE-330. For odd prime powers use a generator tested against all prime divisors of the group order. To recall existence, modulo an odd prime the least common multiple of all orders is attained by multiplying elements realizing each maximal prime power after removing the other factors. The polynomial root bound forces this order to be p−1. Of a generator g and g+p, at least one has (p−1)st power different from one mod p² by expansion. Raising a number 1+p^a u with p∤u to the pth power then increases a by exactly one. This supplies a generator at every exponent. The code enumerates the cycles when preparing the table.

If the coordinate lengths are n_j, encode the indices in mixed radices 2n_j−1, reverse the second input in each cyclic coordinate and use one ordinary packed product. No addition carries across coordinates. Fold each coordinate modulo n_j to read the group sum. This uses ∏(2n_j−1)≤2^(ω(r)+1) φ(r) coefficient positions. Over q|N and r|q the total is at most 2^(ω(N)+1) Σ_{q|N} q since Σ_{r|q} φ(r)=q. The simple aggregation and repetition loops cost at most O(N τ(N)²) additions or lookups. These counts separate setup and the cost of the packed integer products, whose digit widths depend on the operands.

### ONE-334 · Composite-size demonstration

Run python3 -B any_reader.py. The script checks all d=2 through 100 and sixteen further sizes through 10000, using the integer weights of ONE-328. Every recovery agrees exactly. Each d≤256 in that set also checks the forward transform directly against the defining jump sum. For d=10000 the weight total is 4876939. Build and input generation took 0.60897 seconds and inversion with verification 6.4995 seconds. There were four iterations and 3900 packed products total. See any_reader.txt. Its fourth column counts precomputed fold positions once per distinct r. The divisor loop reuses those tables for multiple q.

### ONE-335 · The exact worst conditioning over all histogram sizes

Normalize A by 4√2 d^(5/2)/π³ as in ONE-332. Write Z(t)=(1−2^−t)ζ(t), the sum over odd indices. Every normalized singular value lies in

    [m,M] = [ Z(5)/Z(5/2), Z(5/2) ].

Both endpoints are sharp, approached simultaneously on the same sequence of dimensions. Thus the supremum condition number is **1.2140825062449796788093248…**. This concerns the matrix on jumps and scaled measurements. Forming jumps, multiplying readings by k and restoring absolute density levels have separate error effects.

The normalized matrix is the dilation sum B=Σ_{odd j} X_j/j³ times an orthogonal matrix. The upper bound follows from ||X_j||≤√j. Its inverse sum has coefficients μ(j)/j³ on odd j, giving inverse norm at most ∏_{odd primes p}(1+p^(−5/2))=Z(5/2)/Z(5).

To see sharpness choose 2d=4∏ p^e over odd primes p≤P. On residues modulo 2d let χ₄ equal zero on evens and ±1 on residues 1,3 modulo four respectively. For sign σ=±1 take the odd vector

    v(x)=χ₄(x) ∏ [σ χ₄(p)√p]^(v_p(x)),

with value zero whenever a selected p^e divides x. In its squared norm the valuation levels 0,…,e−1 of each prime have equal weight, since the count decreases exactly as p^(−a) and the squared amplitude grows as p^a. These levels are independent by simultaneous congruences. For an unselected odd prime X_p acts on this vector by χ₄(p). For a selected prime the ratio after multiplying x by p^j is (σ√p)^j until its level reaches e, then zero. Coordinates with zero input remain zero. Hence the norm quotient ||Bv||/||v|| equals

    ∏_{p>P, odd} (1−χ₄(p)/p³)^−1
    × ∏_{2<p≤P} [ (1/e) Σ_{l=1}^e ( (1−t_p^l)/(1−t_p) )² ]^(1/2),
    t_p=σ p^(−5/2),

with products over primes. First send e to infinity, then P to infinity, or use dominated convergence on the logs. The resulting products give M at positive sign and m at negative sign. This also shows why a near-isometry persists for highly composite dimensions.

### ONE-336 · A sharp universal iteration constant

For updates with scalar multiplier c/d^5 on the normal equations of ONE-332, the smallest possible worst contraction is

    (M²−m²)/(M²+m²) = 0.1915913640796058398362400…
    at c=π⁶/[16(M²+m²)] = 29.3540607520874952317075026…

by equalizing the endpoint errors. ONE-335 ensures both are necessary. The working integer implementation retains the convenient value 30.

Run python3 -B sharp_rates.py. SAMcalc TernaryBall.sqrt and the 160-term alternating Euler transform enclose ζ(5/2) via η(5/2)/(1−2^(−3/2)). Its differences are bounded between zero and one by the positive integral representation j^−t=∫₀^∞ u^(t−1)exp(−ju) du / Γ(t), so the transformed tail costs at most 2^−160. The unselected prime product is evaluated by taking π³/32 and removing the selected factors. This full odd sum follows by evaluating the integrated triangle series at a quarter turn. Sum the finite squares by two geometric sums. With P=1000 and e=1000000 the ratio of the two finite norm quotients is already 1.2140755227206498529959947… (sharp_rates.txt). The product expression lets the calculator evaluate these vectors without allocating arrays at the indicated dimension.

## Reading the whole distribution with one bit per trial

### ONE-337 · Remove the references

There is a direct way to observe y_k in ONE-311 if the instrument can compare increments. On a fresh clock at 0,k,2k return one bit saying whether the two increments modulo K agree. This has exactly probability y_k by the same phase-length argument at **every K≥2**, including binary. The two possible lifted increments are consecutive integers and hence distinct modulo K. The earlier loss at K=2 applies to comparing whole words with uniform references.

### ONE-338 · A quarter turn gives the missing direction

There is an even shorter experiment when the sensor can offset its second reading. Use one binary clock with uniform starting phase V independent of rate U in turns, redrawn independently each trial. Compare its half label at zero to the half label of V+kU+δ at time k. Keep just the equality bit. Use either δ=0 or δ=1/4. A positive offset here means adding to the phase before binning. Now the probability is

    p(k,δ)=E h(kU+δ),    h(x)=1−2||x||.

This follows by translating a half-circle and counting the two regions with matching labels. It addresses the **original rate distribution** over the whole circle. No alias average over shifts by 1/K occurs because the two readings refer to a fixed half-turn frame.

For C_j=E cos(2πjU), S_j=E sin(2πjU), define χ₄(j)=sin(πj/2). Then

    (π²/4)(p(k,0)−1/2)   = Σ_{j odd} C_(kj)/j²,
    (π²/4)(1/2−p(k,1/4)) = Σ_{j odd} χ₄(j) S_(kj)/j².

Both invert by inserting μ(j) into the sum on the right applied to the corresponding scaled data. This follows from multiplicativity on odd indices. Continuous densities follow by ONE-312 with both sine and cosine terms. More generally the full probability measure follows, even with atoms, by integrating uniformly approximating trigonometric polynomials against it. Without an offset the rates u and −u are indistinguishable.

### ONE-339 · Exactly N−1 probability settings for N full-turn bins

Suppose the density is constant on the N intervals [i/N,(i+1)/N), N≥2. Use

* aligned settings 1≤k<N/2,
* quarter-turn settings 1≤k≤N/2.

There are exactly N−1 of them. They determine all heights, and fewer fixed scalar linear measurements cannot identify every positive normalized N-bin density. A single binary reading of a uniform fresh phase carries no rate information.

For the proof, integration over each bin gives midpoint cosine and sine coefficients times sinc(πk/N). Together with the constant these midpoint vectors form an orthogonal basis by geometric summation. At k=N/2 for even N the cosine vanishes and the sine alternates. The sinc factors are at least 2/π. For positive n=Nh±a with 0<a≤N/2, integrating at the endpoints gives

    C_n=±(a/n) C_a,      S_n=(a/n) S_a.

Every positive multiple of N has both coefficients zero. Thus, on either finite vector of moments, terms beyond j=1 in ONE-338 have maximum absolute row sum at most π²/8−1. Invert as in ONE-313. Optimality follows by the dimension of the open simplex, or by taking a nonzero null vector among zero-sum perturbations.

**A four-bin example.** Equalities at (k,δ)=(1,0),(1,1/4),(2,1/4) have probabilities **1/2,5/8,9/16** respectively. They uniquely specify density heights 1/4,3/4,5/4,7/4 in that order, or bin probabilities 1/16,3/16,5/16,7/16. The measurements have the same aligned equality as the uniform population. The offsets recover the difference.

Run python3 -B quarter_reader.py. Entry i of each response row is [H(k(i+1)/N+δ)−H(ki/N+δ)]/k with H from ONE-314. The code uses integer primitives via floor_div and 160-trit BallMatrix.solve_verified. At N=2 through 16,21,28 each increasing test profile (2i+1)/N returns with coordinate widths below 10^−50. At N≤8 the code also directly counts the actual two-label events on the aligned mesh of ONE-341.

### ONE-340 · What it costs when probabilities must be measured

For N bins as in ONE-339 with heights in [1/2,3/2], let M≥1 be the number of fresh independent trials, each returning one bit. Use expected squared integrated density error, equivalently the expected average squared error of the N heights. The best possible worst-case error is of order

    min(1,N²/M).

This holds even if competing readers can choose arbitrary binary channels on each new sample using earlier answers. The quarter-turn design attains the rate with a fixed schedule. The reference-free increment reader of ONE-337 has the same rate for its d folded bins with d replacing N.

**Upper bound.** On each finite coefficient vector the action of odd j before weighting has Euclidean norm at most √j. Each folded output index has weight at most one, and a given input coordinate has at most gcd(j,N) preimages up to signs by solving the multiplication congruence. For even N and the sine index N/2 the same bound holds since the two signs coincide. For folded histograms use 2d in place of N. The tail norm is at most Σ_{odd j≥3} j^(−3/2)<1 (by bounding the terms after three by half the integral from three). Thus inversion has bounded Euclidean norm. The midpoint basis and sinc bound give a constant bound from the Euclidean probability error to root mean squared density error. At M≥2(N−1) give each setting floor(M/(N−1)) trials. The sum of variances is O(N²/M). For small M or when the bound exceeds a constant one can instead report the uniform density.

**Lower bound.** Pair adjacent bins and assign each pair heights 1+εθ_i and 1−εθ_i with independent equiprobable signs θ_i, 0<ε≤1/2. An unpaired bin has height one. Given the past, let a_j be the probability of reporting one on a sample uniform in bin j, including any independent channel randomness. Write b for the mean of the a_j. For every sign vector, the probability of each output is at least half its value under uniform input. Flipping sign i changes the success probability by (2ε/N) times the difference of its two a values in absolute value. Using log t≤t−1 the relative entropy of the two Bernoulli laws is bounded by the squared difference divided by the second law's success probability times its failure probability. At b=0 or 1 both agree. Otherwise summing over signs to flip costs at most

    16 ε² Σ_pairs(a_left−a_right)² / [N² b(1−b)] ≤ 32 ε²/N,

since the numerator sum is at most twice Σ_j(a_j−b)²≤2Nb(1−b). Conditional log likelihoods add, so the average transcript divergence over the floor(N/2) possible single flips is O(M ε²/N²), even under adaptive choices. Take ε a small fixed constant times min(1,N/√M). The average total variation is then below 1/2 by the square-root divergence bound. For completeness this follows by grouping into the event where one mass exceeds the other and its complement via convexity of t log t. The binary divergence is at least twice squared probability difference by its second derivative. In each paired sign experiment the sum of two testing errors is at least one minus total variation. Thus a positive fraction of signs must be wrong on average. A wrong sign inferred from a fitted pair's order costs at least 2ε² in squared height error on that pair. This gives the lower bound after dividing by N. For folded bins one can apply the same argument with the conditional distribution inside a bin fixed, placing its two reflected halves equally.

### ONE-341 · Finite trial reproduction

Run python3 -B quarter_sample.py. To make each probability exact in a finite simulation set G=lcm(2N,4k). Select the rate bin according to its mass, then a uniform midpoint of its subintervals of width 1/G. Draw the phase uniformly on the mesh of step 1/(2G). The phase displacement at each midpoint and both offsets are multiples of that step, so the count gives precisely h. Every kink of h(kx+δ) is aligned with the rate mesh, hence midpoint integration is exact. The finite experiment therefore has the same binary law as the continuous one.

For N=4,8,16 use heights 1+(2i+1−N)/(2N). For each N and trial count n per setting the script uses Python Random with seed 1000N+n and 32 independent simulation repetitions from the generator. floor_div reads the two labels and SAMcalc _inverse reconstructs without clipping. At N=16 the average squared errors for n=256,1024,4096 were 0.25709, 0.06289 and 0.01414. The last column in quarter_sample.txt multiplies by M/N² with M=n(N−1). Across all nine cells it lies between 2.09 and 3.86. The count vector shows the last repetition with a prepended normalization count n.

ONE-341a. The first trial imported the reader with a star import which excluded the underscore-prefixed _inverse. An explicit import from SAMcalc corrected the NameError in quarter_import.err. No control_outcome returned.

## How much observation time can replace precision?

### ONE-342 · Minimum span with a movable second sensor

In ONE-339 allow arbitrary known offsets at the second half-turn reading. Write N=2^a b with b odd. The least possible maximum separation among informative pairs identifying every histogram is

    2^a if b>1,     N/2 if b=1.

Thus **every odd N needs only adjacent readings**. The design still uses precisely N−1 probabilities.

For k=2^j, j=0,…,a−1, put D=N/k. Use offsets −(i+1/2)/D for 0≤i<D/2. If b>1 finish with k=2^a, D=b, and offsets of the same form for 0≤i<D−1. The count telescopes. To verify the design note that the density of {kU} on the D bins is obtained by averaging the original heights with indices congruent modulo D. Its discrete Fourier coordinate at r is the original coordinate at kr. The D possible offset responses are circular translates. At even D opposite responses sum to one. At odd D the sum of all responses is fixed by normalization, since all bins see the same total by translation. Thus the omitted entries are known.

The response matrix is circulant with entries h(i/D)/D corrected at i=0 by −1/(2D²), and at i=D/2 when D is even by +1/(2D²). This follows by integrating h on each centered bin. Consider the second cyclic difference of the entries multiplied by D. Its eigenvalue at frequency r with θ=2πr/D is

    (−4+2sin²(θ/2))(1−(−1)^r)/D              if D is even,
    −2(1−(−1)^r cos(θ/2))²/D                  if D is odd.

For even D the uncorrected second difference has opposite impulses at zero and the antipode. At odd D the antipodal impulse splits equally across the two nearest indices. The corrections above multiply by −4sin²(θ/2) under second difference. Hence at even D exactly the odd frequencies are read besides the constant, and at odd D every frequency is read. Across levels these are exactly the required original frequencies.

For necessity the Fourier expansion of h(kx+δ) contains only odd multiples of k and the constant. On N bins these test the corresponding discrete indices modulo N. At b>1, to see index 2^a or its negative needs an odd multiple of k divisible by 2^a. At b=1 index N/2 needs an odd multiple congruent to N/2. These imply the stated lower bounds. Missing an index leaves small positive and negative density perturbations invisible.

### ONE-343 · Why centering can be expensive

For odd N at span one, the centered scheme's nonconstant eigenvalues are obtained by dividing the odd formula in ONE-342 by −4N sin²(πr/N). At r=2 for N≥5 this has size Θ(N^−4). A sinusoidal perturbation therefore requires error amplification at least of order N⁴. Run python3 -B short_pairs.py. It certifies increasing profiles at N=2 through 24 and 31,32,35. At N=35 the maximum absolute row sums on probability errors are 916300 at span one and about 128.177 at span 17 using the quarter-turn settings of ONE-339.

### ONE-344 · Quarter of a bin instead of its center

At odd N shift the offsets to −(i+1/4)/N. Here the shift is a quarter **of a bin**, distinct from the quarter turn of ONE-338. Again any one row may be omitted for exact identification. For the error and trial bounds below use all N settings.

Let 1≤r≤(N−1)/2. The absolute circulant eigenvalue is the modulus of

    Σ_{j≡r mod N, j odd} [2/(π²j²)] sinc(πj/N) exp(iπj/(2N)).

This follows by integrating each bin, whose midpoint is one quarter bin from the shifted sampling origin. For odd r the j=r term dominates. The remaining terms with j=r+2lN have relative magnitudes |r/(r+2lN)|³, summing to at most Σ_{odd t≥3} t^−3. Thus the eigenvalue has size Θ(1/r²). For even r, pair j=r±(2l+1)N, l≥0. After removing a common phase and the common factor 2N sin(πr/N)/π³, the sum alternates with magnitudes

    ((2l+1)N−r)^−3 + ((2l+1)N+r)^−3.

The sign reversal of the cubic denominator between the two terms cancels the reversal of the quarter-bin phase. The first pair dominates by a fixed factor using r≤N/2. Thus the absolute eigenvalue has size Θ(r/N³). Both estimates have uniform constants. All nonconstant eigenvalues are nonzero. The sum of squared inverse magnitudes is O(N⁶), by summing r⁴ and N⁶/r².

With all N rows the maximum probability-to-height error gain is O(N³) by Fourier orthogonality and Cauchy-Schwarz. Conversely the r=2 perturbation in the bin heights changes the probability by at most O(N^−3) **at every offset**, since the same absolute sum bound holds without the quarter-bin phase. This gives the matching lower order for arbitrary span-one offsets. These asymptotic statements are for odd N tending to infinity.

Run python3 -B short_shift.py. With the final one redundant row omitted the 35-bin gain is about 144042.664, versus 916300 at centered offsets. Its output also covers even N, using the new shift only at the final odd level. The measured finite matrix norms here refer to the N−1 settings.

### ONE-345 · The statistical cost of a single tick

On odd N bins with heights in [1/2,3/2], restrict ONE-340 to binary reading pairs at separation one with any known offsets. The optimal squared integrated risk becomes Θ(min(1,N⁶/M)) as N grows. To attain it use all N quarter-bin rows with equal allocations up to rounding. A unitary Fourier transform of the independent probability errors leaves each coordinate variance bounded by O(N/M). Multiply by the sum of squared inverse magnitudes from ONE-344 and divide by N for the integrated loss. At small M use the uniform answer.

For a lower bound take the two opposite height perturbations of size ε at frequency two. Even adaptively the per-trial divergence is O(ε² N^−6) by the uniform offset bound. Each success probability lies between 1/4 and 3/4 since uniform input has probability 1/2. Choose ε a small constant times min(1,N³/√M). The same testing inequality as in ONE-340 leaves a constant error probability, giving squared loss of order ε². Even retaining the two actual labels instead of equality adds no information. Joint complement symmetry assigns equal probabilities within each parity pair.

### ONE-346 · One million rate bins

Run python3 -B million.py with prime_reader.py. This larger test applies the uniform grid rule of ONE-327 to **1,000,003 bins**. Using weights (53i²+37i+113) mod 1009 for i=0,…,1000002 gives T=488002207. The first four integers z_k are −4556520498, 1498547646, −13648042214 and 2979451870. The million and two exact normalized measurements y_k=1/2+z_k/(2kpT) are generated in scaled integer form. The reader receives the dimension, total and data vector. It reconstructs all 1,000,003 integers exactly, with four iterations per channel and 30 packed products across generation and inversion including final verification.

The measured wall times from perf_counter were 34.26341 seconds for setup and generation and 748.43807 seconds for inversion including verification. Peak process memory was 446680 KiB by getrusage (million.txt). These are synthetic exact probabilities. The finite-sample cost in ONE-340 is a different resource. The smaller examples in ONE-328 include dense comparisons of the generated inputs. At this size the check is exact regeneration and equality to the full input profile.

### ONE-347 · Two short standalone paths

The following files need only Python 3.11+ and the unmodified samcalc_v3_1.py. The first is the complete four-bin example of ONE-339. In the returned intervals the printed small fractions are the unique candidates with denominator at most 1000, as two such fractions are at least 10^−6 apart. Run python3 -B read_rate.py to print 1/4, 3/4, 5/4 and 7/4.

```python
from fractions import Fraction as F
from samcalc_v3_1 import BallMatrix, TernaryBall as T, floor_div

def H(n,m):
    j = floor_div(n,m)
    t = n - j*m
    return j*m*m//2 + (t*(m-t) if 2*t <= m else m*m//4+(t-m//2)**2)

def read(y):
    N = len(y)+1
    m = 4*N
    A = [[F(1,N)]*N]
    for q in (0,1):
        for k in range(1,(N+q-1)//2+1):
            a = q*N
            A.append([F(H(a+4*k*(i+1),m)-H(a+4*k*i,m),m*m*k)
                      for i in range(N)])
    B = BallMatrix([[T.from_fraction(v,1,96) for v in row] for row in A])
    return B.solve_verified([1]+y)['solution']

for v in read([F(1,2),F(5,8),F(9,16)]):
    a,b = v.to_fraction_bounds()
    t = ((a+b)/2).limit_denominator(1000)
    assert a <= t <= b and b-a < F(1,10**30)
    print(t)
```

The second file contains the full packed recovery example with the trial division helper included. Run python3 -B read_packed.py for 257 bins. The expected output is

    257 125349 [570142, 175278, 1601428, -1057512] [3, 3] 24

For the longer workload pass 1000003 as the argument. The timed execution used the equivalent separated files in ONE-346. The leading numbers are bin count and weight total, followed by the first four scaled inputs, iteration counts and packed product count.

```python
"""Large prime histogram reader, integer weights with known total."""
from samcalc_v3_1 import _integer_convolution, floor_div
def factors(m):
    x=m
    d=2
    while d*d<=x:
        if not x%d:
            a=0
            while not x%d:x//=d;a+=1
            yield d,a
        d+=1
    if x>1:yield x,1


def nearest(x,d):
    return floor_div(2*x+d,2*d)
def signed(x,p):
    r=x%(2*p)
    return r*(p-r) if r<=p else -(2*p-r)*(r-p)
class Reader:
    def __init__(self,p):
        assert p>=3 and list(factors(p))==[(p,1)]
        f=list(factors(p-1))
        g=next(i for i in range(2,p) if all(pow(i,(p-1)//q,p)!=1 for q,v in f))
        self.p=p
        self.h=h=(p-1)//2
        self.X=X=[pow(g,i,p) for i in range(h)]
        self.H=[signed(x+x%2*p,p) for x in X]
        self.calls=0
    def apply(self,z):
        h=self.h
        # H_{j+i}: convolution with negative-index z
        w=_integer_convolution(self.H,[z[0]]+[-a for a in z[:0:-1]],2*h-1,'packed')
        self.calls+=1
        return [x-y for x,y in zip(w[:h],w[h:]+[0])]
    def split(self,jumps):
        p=self.p
        even=[];odd=[]
        for x in self.X:
            a,b=jumps[x-1],-jumps[p-x-1]
            even.append(a+b)
            odd.append(b-a if x%2 else a-b)
        return even,odd
    def combine(self,U,V):
        p=self.p
        z=[0]*(p-1)
        for x,u,v in zip(self.X,U,V):
            if x%2:v=-v
            assert (u+v)%2==0
            z[x-1]=(u+v)//2
            z[p-x-1]=(v-u)//2
        return z
    def encode(self,weights):
        assert len(weights)==self.p
        jumps=[a-b for a,b in zip(weights,weights[1:])]
        y=[0]*(self.p-1)
        for e,part in enumerate(self.split(jumps)):
            for x,z in zip(self.X,self.apply(part)):
                if x%2!=e:x,z=self.p-x,-z
                y[x-1]=z
        return y
    def solve(self,y,total):
        p=self.p
        assert len(y)==p-1
        steps=[]
        def inverse(e):
            b=[y[x-1] if x%2==e else -y[p-x-1] for x in self.X]
            scale=3**((p.bit_length()+1)//2+3)
            x=[0]*self.h
            for i in range(total.bit_length()+p.bit_length()+8):
                trial=[nearest(t,scale) for t in x]
                if self.apply(trial)==b:
                    steps.append(i)
                    return trial
                r=[scale*t-u for t,u in zip(b,self.apply(x))]
                x=[v+nearest(60*t,p**5) for v,t in zip(x,self.apply(r))]
            raise ValueError('no integer solution certified')
        jumps=self.combine(inverse(0),inverse(1))
        w=[0]
        for z in jumps:w.append(w[-1]-z)
        a,r=divmod(total-sum(w),p)
        w=[u+a for u in w]
        assert r==0 and min(w)>=0 and self.encode(w)==y
        return w,steps

from sys import argv
p=int(argv[1]) if len(argv)>1 else 257
R=Reader(p)
w=[(53*i*i+37*i+113)%1009 for i in range(p)]
z=R.encode(w)
u,steps=R.solve(z,sum(w))
assert w==u
print(p,sum(w),z[:4],steps,R.calls)
```

### ONE-348 · Dropping the redundant offset still attains both sharp orders

In the odd-N quarter-bin design of ONE-344 it suffices to take **N−1** probabilities for both the O(N³) maximum error gain and the optimal risk in ONE-345. Recover the missing value from the known sum N/2. For variance, each nonconstant unitary Fourier coefficient of the completed error is a sum of independent measured errors with coefficient magnitudes at most 2/√N, by subtracting the missing row's phase. Thus its variance is still O(N/M) with equal allocations up to rounding.

For deterministic errors bounded by ε the missing error can be as large as (N−1)ε. It suffices to bound every entry of the full inverse on nonconstant modes by O(N²). Indeed the measured coordinates alone then contribute O(N³ ε), as does the missing coordinate. The odd frequencies contribute O(N²) per entry by summing O(r²) and dividing by N. For the positive even frequencies put x=r/N and define

    D(x)=Σ_{l≥0} (−1)^l [(2l+1−x)^−3+(2l+1+x)^−3].

The pairing in ONE-344 gives the reciprocal eigenvalue, up to conjugation or overall sign, as

    i exp(−iπx/2) N² π³/[2 sin(πx) D(x)].

On 0≤x≤1/2, D is smooth and bounded below away from zero by the alternating estimate. The real factor after N² equals c/x+O(1), for a fixed c. The bounded remainder contributes O(N²) per entry. Pairing conjugate frequencies leaves a constant times N² times a partial sum of sin(jθ)/j, with θ depending on the entry. These sums are uniformly bounded. Reduce θ to [−π,π], sum directly through 1/|θ| and use summation by parts with geometric sums bounded by π/|θ| thereafter, taking zero separately. This gives the required entry bound.

The centered N−1 scheme of ONE-343 has order Θ(N⁴) maximum error gain. For 1≤r≤N/2 the reciprocal magnitude is O(N⁴/r²) on even indices and O(N²) on odd indices by the exact formula there. Absolute summation and division by N bounds inverse entries by O(N³), sufficient after the omitted-row completion. The frequency-two example gives the matching lower bound.

## Specific questions left by the constructions

* **ONE-349.** What is the least possible maximum slope of b nonnegative parity floor tests distinguishing 2^b ordered inputs beyond the small widths in ONE-109–113? The construction gives 1/4+2^(−b) for every b≥5. The dyadic and unrestricted problems can be asked separately.
* **ONE-350.** For the first batch on a binary dyadic ring with odd step, does the minimum worst uncut gap continue the staircase seen in ONE-237? The examples reach N=32 with up to seven probes.
* **ONE-351.** What is the exact minimum number of observations on K·2^p sites for odd K and an odd step? ONE-250–253 give constructions, including the small and wide sensor regimes.
* **ONE-352.** For the two-batch reader in ONE-265–270 with b false replies and hidden unit step, what is the leading constant of the logarithmic overhead? The known-step phase problem and an explicit hidden-step schedule give different information here.
* **ONE-353.** How does the exact number of duration bands grow with order? ONE-284 gives an unbounded lower bound and ONE-286–288 give exact counts at three through five clocks. A useful next step is to reduce the number of capped patterns before endpoint evaluation.
* **ONE-354.** Is the consecutive-duration histogram matrix of ONE-309 invertible for every d at fixed s≥2? Triple schedules avoid depending on the answer. The contiguous schedule still matters when the sensor exposes only bracketed runs.
* **ONE-355.** Between span one and the maximum span of ONE-339, what is the optimal statistical risk for odd N? The two endpoint orders N⁶/M and N²/M in the small-error regime show how much time can be worth.

## Evidence register and execution notes

### ONE-356 · Native returns

All eleven peer requests listed by ./native returns completed. None was a declared control and no control_outcome was returned. The log of these entries is native_list.txt. Later in the research window ./native status reported “the engine has finished; nothing more is admitted” (native_close.txt). The later interval, spectrum and histogram work ran offline against unchanged SAMcalc 3.1.0.

| Results | Return key | Full retained return |
|---|---|---|
| ONE-05 | ONE_SCAN30 | ONE_SCAN30.return.json |
| ONE-102 | ONE_EARLY | EARLY.return.json |
| ONE-102 | ONE_LATE | LATE.return.json |
| ONE-102 | ONE_FUTURE | FUTURE.return.json |
| ONE-118 | ONE_INFO8 | ONE_INFO8.return.json |
| ONE-118 | ONE_INFO64 | ONE_INFO64.return.json |
| ONE-118 | ONE_DIRECT8 | ONE_DIRECT8.return.json |
| ONE-118 | ONE_EVAL8 | ONE_EVAL8.return.json |
| ONE-118 | ONE_EVAL64 | ONE_EVAL64.return.json |
| ONE-168 | ONE_SCALE360 | scale360.return.json |
| ONE-216 | ONE_CARRY | carry.return.json |

For each filename in the full-return column, replace the suffix `.return.json` by `.json` for the input or `.submitted.json` for the populated submission. The returned keys identify the original receipts. A live rerun would need fresh keys and updated result references for linked operations.

ONE-356a. The retained rank.json is the short ./native show ONE_SCAN30 transcript with a text footer. Parsing the whole preview as one JSON object raised Extra data at line 70. Use ONE_SCAN30.return.json for machine reading. The full return was copied from the receipt location printed by the original preview. No control_outcome returned.

### ONE-357 · Offline source mapping and record checks

The staged reading paths are relative to the peer folder. The following files were copied byte for byte. The private import is samcalc_v3_1, version 3.1.0. SOURCE.txt records each digest on both paths. The 14 staged tests passed in regression.txt. The index and coverage scripts operate on retained files and do not rerun mathematical experiments.

| Staged path | Local filename | SHA-256 |
|---|---|---|
| ../../reading/02_samcalc_v3_1.py | samcalc_v3_1.py | bda04cc58d0caf1af0ff6732b069c3b40f900d03c21c5af7cd51e4cdcd27f2e5 |
| ../../reading/03_sam_gaussian_kernel.py | sam_gaussian_kernel.py | 1f7bc317c13c5a967246328bca249bf024f3a93b5378ebc037e0d3fc67b33b5b |
| ../../reading/04_test_v31.py | test_v31.py | 717314d6f7ca407b6182948eeeffcd355870b9be930e6f65628b647231617bfc |

READING_NOTES.md gives the source map. CAPABILITIES.md and GUIDE.md distinguish the offline compositions, example inputs and native-assisted results. UPDATE_INDEX.md ranks possible extensions. UPGRADE_INDEX.md is its compatibility copy. For the complete evidence list use RESULTS_INDEX.md. The order follows priority and result numbers remain stable. The results describe discoveries and tests in this run without assigning historical priority.

The retained reconciliation in coverage.txt covers 397 distinct entries. These include 49 controls or failed attempts and 15 open or diagnostic entries. One finding can rely on another. This count describes the index, including demonstrations and operational observations. Run python3 -B reconcile.py for the identifier, path, outgoing-note and receipt checks. The script checks the two upgrade indexes for byte equality. Its metadata checks are separate from the mathematical arguments and experimental comparisons above.
