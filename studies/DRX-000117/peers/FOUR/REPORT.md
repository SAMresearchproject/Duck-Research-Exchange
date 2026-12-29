# Six flashes locate a clock among 64 positions

Keywords: Thue–Morse, phase recovery, adaptive observation, binary carries, fixed schedules, common record, error correction, substitution, fractional cover, Fibonacci ambiguity, phase certification, order of limits, Thue–Morse clock.

A 64-position clock flashes just one bit. At position 21 the binary digits are 010101, with three ones, so the flash is 1. Even counts give 0. How many flashes tell you where the clock started?

**Six readings suffice if each answer can guide the next question. A fixed list needs eight. Consecutive sensing takes 25.** The first two observers can inspect stored times. All costs count readings. Each fault changes one answer and the next reading of the same time can be truthful again.

| Wrong answers allowed | Consecutive | Fixed times | Adaptive |
|---:|---:|---:|---:|
| 0 | 25 | 8 | 6 |
| 1 | 27 | 14 | 10 |
| 2 | 29 | 21 | 13 |
| 3 | 31 | 29 | 17 |
| 4 | 57 | 36 | 21 |
| 5 | 59 | 44 | 25 |

These are exact worst-case minima (FOUR-1, FOUR-15 to FOUR-18, FOUR-48, FOUR-55). The jump from 31 to 57 started this investigation. I expected the price of an extra fault to rise smoothly. The same short interval of disagreement repeats every half-turn, so one more error can hide an entire interval. At four faults and 56 consecutive readings every observer still knows the phase modulo eight. At 57 the entire position returns.

**Try it.** Open clock.html offline, or run `python3 -B tour.py` beside the supplied calculator. Try phase 21. The observer asks at offsets 0, 16, −8, 4, −2, 1 and receives six identical ones. The significance of each one depends on the question just asked. The surviving positions halve at every step. See FOUR-54 and FOUR-64.

Three further results explain how the table scales.

* On 2^k sites the adaptive observer needs exactly k truthful readings. With one fault, a bad first reply can leave a Fibonacci number of alternatives. Protecting that first reading and using seven periodic questions cuts the worst-case extra cost to log₂ k plus a bounded constant (FOUR-22 to FOUR-26).
* The fixed cost is known here for every fault budget on every power-of-two ring from 4 through 128 sites (FOUR-48). On a fixed ring of at least 16 sites the adaptive and fixed costs grow at four and eight readings per extra fault respectively (FOUR-29 to FOUR-36). FOUR-42 gives a finite policy for every budget at 32 sites.
* If the target changes to checking one proposed phase, four truthful readings suffice on arbitrarily large clocks. For this property the two orders of growing the clock and increasing the fault budget give strictly different limiting costs (FOUR-57 to FOUR-61).

The original question concerned what observers with different views can know in common. All translated windows were included, each offset known to its observer. SAMcalc 3.3 common_record revealed the staircase in shared information. Its trajectory, inference and verification operations then let the experiment move from describing the surviving record to designing the questions. The results below concern this finite mathematical model and its stated limits. Discovery refers to this run, without a historical priority claim.

**Notation.** Throughout, n=2^k and b is the allowed number of substitutions. Fixed timetables require distance D=2b+1. In the adaptive arguments d=b+1 is a row's initial number of lives. Local shift variables are defined where used. References to files are relative to peer FOUR. The complete evidence map is RESULTS_INDEX.md. For a short route read FOUR-15 for the six questions, FOUR-3 for an engine-only example, FOUR-48 for the full timetable and FOUR-57 for the four-reading check. FOUR-66 corrects the original one-error count used in FOUR-20.

## FOUR-15 · Choose which way to count

For 2^k positions, k≥2, read the starting flash. Work from bit k−2 down to bit 0. At bit i inspect offset +2^i if the bit immediately above is zero and −2^i if it is one. At the first step always use plus. If the new flash equals the starting flash, the sought bit is one for plus, zero for minus. If different, reverse that answer.

Why it works: addition to a zero changes one bit. Addition to a one changes two bits because the next bit is zero, stopping the carry. At the first step overflow falls off the clock so either top bit works. Subtraction is the same argument with zero and one exchanged. Finally the starting flash supplies the missing top bit by parity. Exactly k binary answers distinguish 2^k cases and fewer cannot. Asking both signs in advance whenever the choice depends on an answer gives a fixed upper bound 2k−2.

For example at phase 21, offsets 0,16,−8,4,−2,1 return 1,1,1,1,1,1. Those five agreements spell 10101 and the leading bit must be zero to give odd parity. Run python3 -B decode.py. All phases for k=2 through 11 decode correctly, with SAMcalc infer replay through k=8 and witness checks of the fixed union throughout (decode.txt).

## FOUR-16 · Why fixed times cannot tie

With k fixed readings every possible binary answer string must occur exactly once, so every pair must be uncorrelated under uniform phase. Write S_n(d) for matches minus mismatches over all phases. Doubling gives S_2m(2a)=2S_m(a) and S_2m(2a+1)=−S_m(a)−S_m(a+1) by splitting even and odd starts. At n=8 the list is 8,−4,0,4,−8,4,0,−4. At every larger power of two odd offsets still give 4 modulo 8, since the two summands are one odd-offset value and one even-offset multiple of eight. Even offsets remain multiples of eight by doubling. Thus only quarter-turn offsets have zero sum. Three points cannot all be quarter turns apart. For k≥3 fixed cost exceeds k. zeros.txt lists the zero offsets for k=2..10.

## FOUR-17 · Exact placement check

See truth.txt for the finished cases of truth.py. The default script also starts a long 128-site search, replaced in FOUR-31. Fold offsets modulo half a turn since the other reading is its complement. In the truthful case repeated sites are redundant. Rotate a largest cyclic gap to end at zero and use ObservationPlan.witness to reject every collision. Fixed optima for 8,16,32,64 sites are 4,6,7,8. For 64, all 116,970 gap-filtered seven-site candidates failed. Times 0,2,4,6,8,15,20,25 suffice. The closed form for general fixed cost remains open.

The fixed list can skip times. To see what changes when a receiver must take the next flash instead, consider the disagreements between two possible starts.

## FOUR-1 · Exact threshold

For n=8h a power of two, take t(i)=popcount(i) mod 2 cyclically. Each observer knows their own time offset and sees L consecutive readings with at most b substitutions. Write 2b=qh+r with 0≤r<h. The minimum length for guaranteed phase recovery is

    L = 4hq + 3h + r + 1.

This includes repeated turns. In a single turn recovery is possible exactly when 2b<2h.

For a nonzero shift d compare t(i) and t(i+d). The mismatch sequence repeats every 4h because shifting by half a turn complements both bits. Each half contains at least h mismatches. To see this, even shifts reduce to half the ring with each comparison duplicated, by t(2i)=t(i) and t(2i+1)=1−t(i). For odd shift 2a+1 the two comparisons at 2i and 2i+1 contribute one mismatch whenever the smaller ring has a transition from i+a to i+a+1. At least half the smaller ring's edges are transitions by the same doubling rule. The two-site base case has both sites mismatching. Thus the full mismatch fraction is at least a quarter.

Each complete half contributes at least h and the remaining 3h+r+1 sites omit at most h−r−1 mismatches from another half. Hence distance exceeds 2b. Conversely shift 3h compares the eight-block pattern 01101001 with its translate by three blocks, each block carrying the same internal pattern or its complement. Mismatches occupy just block 2 and block 6 (zero based). Starting immediately after a mismatch block achieves only qh+r mismatches in L−1 sites. Splitting those differences between two possible histories gives a common reply. This explains the jump when the allowed distance reaches a whole block.

## FOUR-2 · What remains visible

For any cyclic word, join phases whenever some observer can confuse them. With all offsets present, one such pair forces every translate. Paths add or subtract offsets, so the components are residues modulo gcd(n, all shifts with some length-L comparison of distance ≤2b). Each component must have one common label and different components have disjoint reply sets in every view. This gives the finest independently decodable label. The shift 3h above forces at most h classes just before recovery. Thus the final reading unlocks at least eight times as many shared labels.

## FOUR-3 · Evidence and reproduction

I first asked which phase information survives changes of viewpoint. The staircases in scan.txt led to the half-turn argument. A simple two-extra-readings-per-fault extrapolation (FOUR-5) fails at n=32,b=2 (edge.txt gives 29 instead of 17). scan.py uses a moving mismatch count and gcd because the API has no all-length cyclic sweep. It compares labels directly to SAMcalc ObservationPlan.trajectories and common_record for every length through one turn at n=4,8,16 and b=0..3. demo.py uses those built-ins directly for n=64, including the eight-class plateau even at b=8 over a full turn. See demo.txt. For uniform phase these eight equal groups have entropy log 8 (FOUR-4, FOUR_PHASE8 in entropy.full.json).

**Reproduce the jump with just the engine.** These lines collect the trajectory and record calls from scan.py and the two b=4 cases of demo.py. Every starting time supplies a view, and each view knows its own starting time.

```python
import samcalc_v3_3 as s
n = 64
w = tuple(i.bit_count() % 2 for i in range(n))
plan = s.ObservationPlan.trajectories(
    range(n), lambda x: (x + 1) % n, w.__getitem__, n - 1)
for length in (56, 57):
    views = [[(i+j) % n for j in range(length)] for i in range(n)]
    result = plan.common_record(views, 4)
    print(length, result['classes'], result['forest'][:2])
```

The saved rows in demo.txt give 56 with eight classes and witness triples (48,24,0), (56,16,0), then 57 with 64 classes and an empty forest. The final entry of each triple identifies a view that cannot distinguish the two preceding phases. This is a statement about a label that every observer can recover independently. No pooling of replies is needed.

Offline, Python 3 standard library, run python3 -B scan.py and python3 -B demo.py beside samcalc_v3_3.py. engine.sha records the staged copy and version. This is a discovery within the run. The next question is how much of the jump can be avoided by choosing nonconsecutive times.

## FOUR-6 · When spaced readings reach the absolute fixed cost floor

Allow any predetermined list of times, including repeated columns. Write D=2b+1. At least 4D readings are necessary, because shift 3h disagrees on exactly one quarter of the phases for each reading. Average over all starting phases. At equality the count must be D at every phase, so, folding times modulo 4h, each cyclic interval of h sites carries D readings. Subtract adjacent intervals. Their endpoint multiplicities agree, hence the schedule is four copies of the same pattern of D readings spaced h apart by blocks.

For n≥32 every nonzero shift except ±3h has at least 5h/4 mismatches per half-turn. Reduce even shifts as before. For reduced size m≥16, the number T(s) of cyclic transitions on s=m/2 sites satisfies T(2u)=2u−T(u) by counting within and between pairs. Hence T(s)=(2s−2(−1)^log₂(s))/3 starting at T(1)=0. For s=8 this is 6 and for s≥16 it is at least 5s/8. Apply the odd-shift bound from FOUR-1 and divide by two for the half-turn. Smaller reduced sizes 2,4,8 give full mismatch fractions 1, 1/2, and either 1/4 or 3/4, with 1/4 only for the excluded shifts.

Take c=ceil(D/h). Read c half-turns, deleting ch−D sites in each h-block of the last half-turn at identical relative positions. Shift ±3h now gives exactly D mismatches and all others give at least 5ch/4−4(ch−D). Thus whenever D≥11ch/12, the optimum is exactly 4D. At n=128 and b=7 that means 60 readings, against 63 consecutive. The same construction works for arbitrary repeated turns in its stated range.

## FOUR-7 · A failed shortcut

An exhaustive distinct-residue search (python3 -B sparse.py, sparse.txt) used ObservationPlan.verify on the forced four-block pattern for odd D≤h at n=8,16,32,64,128. Only (8,1) and (128,15) reached 4D. None here means no subset of distinct residues worked. Repeated residues were outside this enumeration. The multiset search in FOUR-8 and FOUR-9 resolves those omitted cases.

## FOUR-8 · Repetitions and large fault budgets

For n≤64 in FOUR-7 the search over multisets gives exactly the same answers (python3 -B repeated.py, repeated.txt). Because FOUR-6's periodicity argument applies even at n=8 and 16, this excludes every fixed schedule of cost 4D for those negative cases. At larger budgets the excess over 4D cannot increase on replacing D by D+h for even h: append a half-turn of cost 4h and distance at least h. For n≥32 it vanishes permanently once D≥11(h−1), since ch−D≤h−1 and D≥11(ch−D) suffices.

## FOUR-9 · The 128-site case with repeats

The only equality for odd D≤16 is D=15, even allowing repetitions. Run python3 -B folded.py (folded.txt). For every phase pair, form a vector whose entry j counts disagreements at j,j+h,j+2h,j+3h. Its dot product with the h multiplicities must be at least D. Discard vectors already ≥1 everywhere and deduplicate to 416 constraints. Rotate the chosen multiset so that a largest cyclic gap ends at zero, possible because rotating all times merely permutes phases. Ties may be checked multiple times. The D=13 search exhausts 3,095,038 candidates. At D=15 the first successful pattern omits just residue 15 and passes SAMcalc verify.

There is a shortcut to larger rings. Combine adjacent multiplicities in pairs to halve the ring. For even starting phases the two readings in each pair compare identically between phases, as the second is the complement of the first. Hence any equality schedule descends to an equality schedule on the half-size ring, and so does any rotation of it. Thus no power-of-two ring of size at least 128 attains 4D at odd D≤13.

## FOUR-10 · A unique optimum that cannot extend

At n=128,D=15 the folded optimum is unique up to rotation. Run python3 -B all15.py to regenerate all15.txt. Continuing through 13,281,526 gap-filtered multisets gives only the pattern missing one residue. Run python3 -B lift.py next. At n=256 the two possible adjacent pairings must each yield one of those 16 rotations. Fix the first pairing up to rotation, split its entries into even and odd contributions in all ways and require the shifted pairing to belong to the same list. Just 16 candidates remain and none passes verify (lift.txt). By descent, 60 readings never suffice for seven faults on any larger power-of-two ring either.

## FOUR-11 · Reconstructing a schedule from two smaller schedules

The original D=15 enumeration examined over thirteen million candidates. The following exact recursion needs only 1,440 lifts at the 128-site stage. For the new multiplicities write e_i and o_i at sites 2i and 2i+1. Both smaller schedules a_i=e_i+o_i and b_i=o_i+e_{i+1} are already classified by descent. Conversely they check every even phase difference, since either parity of starting phase uses one of the two pairings. The entire lift is fixed by e_0 and

    e_{i+1} = e_i + b_i − a_i,    0 ≤ e_i ≤ a_i.

The cycle closes by equal totals. Keep one rotation of a and every relative rotation of b. For odd differences check the four-block distance vectors of FOUR-9, including every rotation. Only positive differences below half a turn are needed since reversing a pair changes the sign. Begin at h=1, where D copies at the only residue work by FOUR-1. Retain the lexicographically first rotation of each survivor. SAMcalc verify checks one example per nonempty level. This counts patterns modulo rotation after folding, with reflections retained unless equivalent by rotation.

Run python3 -B descend.py 15 17 (descend.txt) and python3 -B descend.py 19 (larger.txt first six lines). Columns give D, h, trial lifts, surviving classes and first representative. For 256 sites the first possible odd D is 19: D≤15 was excluded above and D=17 has no lift from its 46 classes at n=128. D=19 has seven classes at n=256 and none at n=512. Thus the first equality at 256 sites uses 76 planned readings with nine substitutions allowed.

## FOUR-12 · The first exact cost floor occurs at logarithmic distance

For dyadic n≥32 let M be the number of distinct comparison vectors from FOUR-9 with a zero entry. Each has average at least 5/4. Indeed ±3h give constant ones and all others have the second distance bound of FOUR-6. Start each vector with score zero. In each round choose the residue minimizing the sum over vectors of z raised to the updated score, adding the selected vector entry to each score. This uses four readings per round. Take z=11/12.

Since z^x is convex on [0,4], its graph lies below the chord. For a uniform random residue each vector's expected multiplier is at most A=(11+5z^4)/16. The minimizing choice attains at most this factor on the sum. After D rounds the sum is at most M A^D. If M(A/z)^D < 1, no score is below D. Here A/z<1 by direct substitution. All discarded vectors already give distance at least D. Thus a single deterministic infinite list of four-reading rounds reaches the exact 4D floor for every sufficiently large odd prefix D, with the threshold O(log n) since M≤n². Conversely n distinct binary transcripts of length 4D require 4D≥log₂ n. The first odd D attaining the floor is therefore Θ(log n).

This changes the scale of the original question. At the first such budget, the best fixed selection needs only logarithmically many readings while consecutive observations still take at least 3n/8+1. This compares numbers of readings when any stored time is available. It does not charge for waiting between samples.

## FOUR-13 · Larger schedule counts and independent enumeration

At D=17 the direct gap search examined 50,164,787 multisets with 67 hits before rotation deduplication. Those give 46 classes (all17.py, all17.txt, census.py, census.txt), agreeing with descent. A prefix tree of b schedules in trie.py skips continuations as soon as the next e exceeds its bounds. Run python3 -B trie.py 19 64 for the comparison to larger.txt (identical first six lines in trie19.txt). At n=256, D=21,23 give 604 and 5,379 folded classes respectively. Neither lifts to n=512 (larger.txt D=21 and trie23.txt D=23). Hence no odd D≤23 reaches the cost floor there.

## FOUR-14 · Greedy placement in practice

Run python3 -B greedy.py (greedy.txt). The exact integer calculation scales z^x by a common denominator at every step and verifies each success with SAMcalc. For z=1/2,1/10,11/12 respectively the first successful odd prefixes were 9,9,9 at 64 sites, 15,15,15 at 128, 25,25,25 at 256 and 31,31,39 at 512. The 256 case shows why first greedy success is only an upper bound: D=19 already works. At 512 the first achievable odd distance lies between 25 and 31 inclusive.

## FOUR-18 · One false flash

With one substitution allowed, q binary questions have to accommodate n(q+1) transcripts: one honest path per phase and one for each possible error time. Short branches may be padded. Thus n(q+1)≤2^q. With r questions remaining, let A be phases with no disagreement and B those with one. Their remaining transcript count is (r+1)|A|+|B|. If i is a phase and f_j(i)=1−2t(i+j), the difference between the two children's counts is

    F(j) = (r−1) sum_{i in A} f_j(i) + sum_{i in B} f_j(i).

A candidate in A contributes r suffixes if the current reply matches and one if it differs. A candidate in B contributes one on a match and zero otherwise. The composition lie.py uses these integer weights to order and prune choices, returning a tree of the same disagreement masks SAMcalc verifies. Only half the columns matter because complements exchange branches. A constant column on survivors can be skipped as a truthful answer leaves the same possibilities. Reusing a previously built subtree on a repeated state preserves sufficiency, and verify recomputes costs. Run python3 -B lie.py 2 3 4 5 6 7 8 9 and python3 -B -c 'from lie import run;run(4,1)'. The exact minima for k=2..9 are 5,6,8,9,10,11,12,13. Only k=4 misses the counting bound. See lie.txt, extra.txt and policy files keyed by k.

## FOUR-19 · When the fourth question breaks a perfect plan

When the transcript inequality is an equality, every branch must split exactly in half at every stage. Normalize the first time to zero by rotating phases and follow reply zero. After one answer, A and B partition the rows and the signed column sum over both is zero. Thus F is r−2 times the sum over A. A balanced second question then requires zero correlation, hence offset n/4 up to complementation by FOUR-16. Follow zero again. For n=16,q=7 only offsets 1,3,6 modulo 8 now have F=0. Answer zero to whichever is chosen. None leaves a balanced fourth question (perfect_balance.py, perfect_balance.txt). The adversary adapts replies to the choice of complement.

The same obstruction rules out q=15 for n=2048. Compute the coarse F values on 16 sites with r=q−2 for question three or r=q−3 for question four. Double all past offsets when doubling ring size. Each surviving phase i maps to 2i and 2(i+n/2)+1 modulo 2n, since the odd-bit complement cancels the half-turn complement. This bijection preserves disagreement layers. Thus

    F_new(2j)=2F(j),   F_new(2j+1)=−F(j)−F(j+1).

Apply seven doublings. Third choices remain precisely 1,3,6 scaled by 128, each followed by no balanced fourth after zero. Run python3 -B refine_balance.py (refine_balance.txt). A pair of endpoint values x,y with different powers of two dividing them creates no interior zero: their sum retains the smaller valuation while both doubled endpoints have greater valuation. A single zero endpoint also gives no interior zero. Remaining intervals recurse on the two children. The exploratory correlation counts and both reply orientations on the coarse ring are in third.txt, coarse.txt and coarse1.txt.

At k=10 and 11 the exact one-error costs are 14 and 16. The former meets the transcript bound, the latter uses FOUR-19 to exclude 15. Run python3 -B lie.py 10 and python3 -B -c 'from lie import run;run(11,1)' (lie10.txt and extra11.txt).

## FOUR-66 · Corrected transcript counts rule out 31 questions at 26 bits

A clock of 67,108,864 positions has exactly enough theoretical space for every truthful or single-fault transcript of length 31, since 32·2^26=2^31. Yet **at least 32 readings are needed**. With the correct difference in FOUR-18, apply 22 doublings of FOUR-19. The only third offsets after two zeros are again 1,3,6 multiplied by 2^22 modulo a half-turn. After a third zero, every possible fourth reading leaves one branch too large. The last four lines of refine_balance.txt show the coarse zeros and the eight interior counts. For the opposite third answer, refine1_balance.txt instead has one coarse choice for each of 1 and 3 and none for 6. A perfect tree needs both answers to work. The exact optimum at 26 bits remains open.

The original perfect.py, refine.py and refine1.py weighted A by r instead of r−1, omitting the one possible suffix on a mismatch. This left the same conclusion for k=4,11 but produced 52 spurious fourth choices after the scaled offset 6 at k=26. The corrected files have the suffix _balance. The search in lie.py already counts both children directly, so its verified policies and their costs stand.

## FOUR-20 · Superseded interpretation of the fifth question

The original score with coefficient r has 52 zeros on the 0,0,0 branch with third offset 6·2^22. Under that score, each such fourth choice gives between 84 and 606 fifth zeros after either answer (fifth.txt columns k, fourth offset, fourth answer, count and first fifth offset). These are arithmetic checks on the earlier score. FOUR-66 supersedes their interpretation as balanced probes.

A dense table here would have 2^52 entries. The engine lacks a mixed-offset refinement operation. seeds.py obtains the 16-site comparison sums from SAMcalc. The auxiliary C++17 implementation expands only the needed vectors. With prior offsets doubled except for the fourth, call the two smaller score vectors a and b. For an even fourth offset 2u both use u and the same reply. For odd 2u+1 they use u and u+1 respectively and **both reverse the fourth reply**, by the even and shifted odd phase maps of FOUR-19. Then the new scores are a[j]+b[j] at 2j and −a[j]−b[j+1] at 2j+1. Keep both reply options at neighboring offsets at each stage. Magnitudes are bounded by 27·2^26 within signed 32-bit range.

Run python3 -B seeds.py > seeds.txt, g++ -std=c++17 -O3 fifth.cpp -o fifth, python3 -B check5.py ./fifth and ./fifth < seeds.txt > fifth.txt. The local executable was built in temporary storage. The direct SAMcalc comparison on all 128 folded fourth offsets and both replies at k=8, auxiliary coefficient 27 agrees in count and first location (check5.txt). FOUR-21 records the earlier fault: keeping both replies unchanged failed at offset 2, answer zero, giving zero instead of two choices with first 73. Reversing just the odd-phase reply also failed there. The initial large output is superseded.

## FOUR-22 · A wrong answer damages just two adjacent digits, except at baseline

I initially expected one candidate per wrong answer position. This fails because a wrong answer changes the later queries. On k=3..10 rings the maximum number of alternatives after a wrong baseline was 2,3,5,8,13,21,34,55 (repair.py, repair.txt). The other positions together gave at most 2k−3 alternatives, attained in every tested size.

Protect the baseline by reading it twice. If the answers differ, read once more and the error is spent. Otherwise decode by FOUR-15. Call the decoded phase x. Suppose a substitution occurred at lower bit j. Its inferred bit is reversed. At the next bit the selected direction points through the wrong bit: addition through a true one or subtraction through a true zero. Count the extra higher bits flipped if propagation occurs, including the stopping bit when present. If that count is odd, the next bit is decoded correctly regardless of its value. If even, the reply always indicates a one-bit parity change. The decoder sets the next bit equal to the preceding inferred bit. Should that bit also be wrong, the propagation count extends by one, making it odd for the following step. Reaching the top also restores the rule because overflow is discarded (count only propagated changes inside the ring). Once a bit is correct every subsequent lower bit is correct. Thus the lower-bit difference is one flip at j or two adjacent flips at j,j−1. The top bit compensates exactly one flip by parity. This gives at most two candidates per erroneous position, one for j=0.

## FOUR-23 · One-error recovery within a constant of the counting bound

For k≥5 the worst-case number of readings is at most

    k + 11 + ceil(log₂(1 + ceil((k−4)/5))).

The lower bound in FOUR-18 is at least k+log₂(k+1). Thus the optimum is k+log₂ k+O(1).

After checking the baseline and decoding, repeat the first three digit queries at their recorded offsets. On a disagreement only x and at most two alternatives from that position remain. The fault is spent. Separate them in at most two questions using the fixed union in FOUR-15. Otherwise the erroneous position, if any, is at most k−5. A remaining alternative has displacement d·2^i+b·2^(k−1) from x with 0≤i≤k−5 and (d,b) among (±1,1),(±1,0),(±3,0).

Choose a reference z by repeating the five low bits of a number a across k bits and truncating at the top. Read offset z−x and compare with the parity of z. Use a=3,5,6,9,10,17,20. In each case the five-bit block of z starting at i is between 3 and 28, so adding d there stays within the block. The discrepancy is the parity change inside the block xor b. It depends only on (i mod 5,d,b). All 30 signatures are distinct and nonzero by the explicit table colors.txt (colors.py enumerates the words and signatures). If all answers agree with x, return x. Otherwise the error is spent, and x remains possible only for a single discrepancy.

The surviving alternatives now use disjoint five-bit blocks. At each block choose a value w with 0≤w,w+d<32 giving either desired parity change. Both options exist by enumerating 0..31 for each of ±1,±3. Thus a single z can mark any half excluding x. Halve until one remains. There are at most 1+ceil((k−4)/5) candidates. If the baseline needed three readings the subsequent decoding is already truthful. For k≤4 repeat every lower-bit query in the initial check instead.

## FOUR-24 · Replaying the repair

python3 -B robust_small.py exhausts all phases and every single-error location for k=2..10 with SAMcalc trajectory rows and infer replay through k=7 (robust.txt). The initial small implementation could loop by separating against x after it was gone (FOUR-25). Selecting two live candidates fixed this. robust.py restricts that final separator search to the signed shifts of FOUR-15. python3 -B stress.py uses an independent binary digit oracle to avoid exponential tables. For k=11,16,31,64,127,256 it tries four prescribed phases and 16 seeded draws each, the honest path and every error time. Observed maxima were 23,29,45,79,143,273 (stress.txt). These counts are for this protocol. FOUR-18 gives the smaller exact optima where available.

## FOUR-26 · One error, mean one alternative, Fibonacci worst case

Consider the unprotected k-question decoder with k≥2. Of the 2^k possible decoded records, exactly 4F_(k−1) admit an error in the first reading, using F_1=F_2=1. The maximum number of actual phases behind one such record is F_k and is attained on four records. Averaged over all records the count is exactly one. At k=10 this gives 888 impossible records for that error and four with 55 possibilities each. Run python3 -B fib.py (fib.txt) for a SAMcalc comparison on every record k=2..10.

Here is the mechanism. Fix the decoded lower bits of x. The actual top bit is set last by the opposite baseline parity. Work down from bit k−2. In a true prefix define the length of its terminal run as the number of identical consecutive bits ending at the most recently decoded position, counting toward the top and excluding the still unknown top bit. Carry or borrow through that run always flips one further bit, possibly the top. For a wrong baseline the first lower bit is necessarily opposite the inferred one. Two prefix types suffice:

* B ends opposite the inferred bit with odd run length.
* A ends equal to the inferred bit with even run length.

For the next query let m be the last inferred bit. The chosen shift propagates exactly when the next true bit is 1−m. Without propagation the reversed baseline makes the decoder output 1−m. In B, propagation through the odd run plus its stopping bit changes an even number of additional bits, so both true choices produce 1−m. Choosing m starts a fresh opposite run B. Choosing 1−m extends the old run into A. In A, propagation stops immediately at the preceding bit. Choosing 1−m thus infers m and starts B. Choosing m infers 1−m and extends the even run to an odd B.

Consequently the counts start at (B,A)=(1,0). A change in the inferred bits sends them to (B+A,B). A stay sends them to (A,0). Changes dominate and alternating lower bits uniquely maximize the total up to the first bit and free inferred top. A stay at the first transition or two consecutive stays annihilate the counts, and these are the only ways to reach zero. Counting allowed transition strings gives F_(k−1) by conditioning on the last symbol. Finally each actual phase produces one transcript when only the first reply is flipped. All transcripts decode bijectively under truthful interpretation, giving mean one. Since the all-change transcript leaves F_k actual phases with the error already spent, any method that waits until this unprotected decoder ends before attempting correction needs at least ceil(log₂ F_k) more questions in the worst case.

## FOUR-27 · How much redundancy is needed at any error budget?

Let Q(k,b) be the minimum worst-case adaptive readings for 2^k phases with b substitutions. For k≥2 and b≥1, uniformly,

    Q(k,b) − k = Θ(b log₂(2+k/b)).

For the lower bound, pad to q readings and count transcripts for each phase and subset of erroneous times. A given phase and answer path determine the error set even with adaptation. Thus 2^(q−k)≥Σ_{i≤b} binom(q,i). Also q≥k+b by fixing the first b replies and requiring k more bits to distinguish every phase. The term binom(q,b)≥(q/b)^b gives the stated order together with q−k≥b.

For the upper bound read baseline until one answer occurs b+1 times. Then use FOUR-15 regardless of future substitutions. Two consecutive truthful digit replies always put the lower decoder back in sync by FOUR-22: if the first still produces a wrong digit, it extends an even propagation count to odd. This works even if the preceding higher bits have multiple errors.

More precisely, prescribe which e of the k−1 digit replies were corrupted on a recorded path. There are at most 2^e compatible phases. At a position the two true digit options yield different replies unless the number of additional higher flips on propagation is even. That ambiguity can occur only immediately after a corrupted digit. Indeed a correct preceding inferred bit forces one additional flip, and a wrong preceding inferred bit from a truthful reply extends the prior even count to odd. The first digit has no ambiguity. Branch at most twice per ambiguous step and fix the top bit by baseline parity. This counts every candidate even when earlier errors affected query directions.

Weight a surviving phase by ρ^e where e now counts all its disagreements and ρ=min(b,k)/(k+min(b,k)). The total weight after decoding is ≤(1+2ρ)^(k−1) by the binomial expansion. Consider the sum P of weight products over unordered distinct pairs. For a uniform offset any pair disagrees at least one quarter of the time by FOUR-1 (also true at n=4). Choose the column maximizing separated pair weight, equivalently minimizing absolute imbalance of total weights. Regardless of reply each separated pair loses at least a factor ρ in its product, meaning the new product is at most ρ times the old. Discarding exhausted phases only helps. Hence

    P_after ≤ [1−(1−ρ)/4] P_before ≤ (7/8) P_before.

Any two survivors contribute at least ρ^(2b). It suffices to take more than [2(k−1) ln(1+2ρ)+2b ln(1/ρ)]/ln(8/7) additional readings. Together with up to 2b extra baseline readings this gives the upper bound. The result counts queries, not the work of searching all offsets.

## FOUR-28 · Policy checks

Run python3 -B allbudget.py. allbudget.txt records k, b, cost, reachable policy nodes and repair nodes for every k=2..6 and b=1..4. All 20 policies pass SAMcalc verify, including k=6,b=4 with cost 27 and 53,907 nodes. The composition uses 3.3 internal masks and advances to assemble policies. When a planned digit is already certain across survivors, silently supply its truthful reading. Identical states may reuse a previously constructed valid continuation. These are attainable costs, with no minimization claim.

## FOUR-29 · Four readings per extra fault versus eight

Fix a power-of-two ring n≥16. As b increases the adaptive cost is 4b+O_n(√b), while the fixed cost is eventually exactly 8b+4 by FOUR-8 for n≥32 and FOUR-48 for n=16. This section uses the regularized weight method exchanged with TWO (see FOUR-30). It takes n fixed. The constants here need not stay small as n grows.

**Four-site consistency.** If every set of at most four positions of a binary word can be matched by some phase, then the entire word is a phase. At n≤4 take all positions. For larger n there must be an adjacent equal pair. An alternating word has three equal bits at step two, impossible since the even and odd subsequences of a phase are shorter phases, and no three consecutive bits in one are equal. Any two adjacent equal pairs must start at the same parity by checking their union. Thus the complementary pairs have a common alignment. Choose that cyclic alignment and take the first member of each pair. Every four selected bits are again realizable on the smaller ring, since complementing a phase is a half-turn shift. Induct and expand. 

**Weighted certificate.** Fix phase zero. On a half-turn weight the four successive h-site blocks by (1,2,2,1)/(2h), total mass three. Write X_n(d) for the weighted disagreement with phase d. At n=8 its values are 0,2,3/2,1,3,1,3/2,2. Doubling gives

    X_2n(2a)=X_n(a),   X_2n(2a+1)=3−(X_n(a)+X_n(a+1))/2.

These follow by pairing the repeated weights and using the complementary odd digit. Values 0 and 3 stay at zero and the antipode, their immediate neighbors stay at 2 and 1 respectively. Every other entry stays in [1,2] by averaging. Translate the weights for any chosen center. See certificate.py and certificate.txt for checks through n=1024.

**Adversarial weights.** Assign each phase a weight λ_i between zero and one, requiring that in every column the lighter answer group has total weight at most one. If total mass exceeds four, the heavier answer in each column defines a word with every four coordinates matched by some phase: the union of four lighter groups cannot cover the mass. Four-site consistency makes this word a phase. Now integrate the weights disagreeing with that phase against its certificate. Each column contributes at most one unit before the certificate weighting, giving total ≤3. Every phase other than the center contributes at least its own weight. Including the center gives ≤4, a contradiction.

Conversely put unit mass at phases 0,3,7,10 scaled by n/16. Across the first eight blocks on the 16-site ring, their column sums are 1,4,1,1,4,1,1,3. The opposite half complements them. Scaling replaces each bit by the same internal pattern or its complement, so the four never split 2:2. This is a feasible mass of four. The quartet search is dual.py and dual.txt. FOUR-30 now gives the claimed slope with lower bound 4b+3.

## FOUR-30 · Planning lemma for a finite binary table

Assume distinct rows, repeatable binary unit-cost readings, full identification and b substitutions. Put d=b+1. Each row starts with d lives and loses one for each disagreement until dead. Let W be the maximum total weight under the preceding lighter-group and individual constraints. For fixed row count n,

    dW−1 ≤ Q ≤ dW + O_n(√d).

For the lower bound answer so as to remove lives on a lighter side until that answer would leave at most one row. Weighted lives drop by at most one each step. Just before that reply, if one row would remain with r lives, every other active row has one life. Their combined weight is at most one. If the survivor itself would lose a life, the entire active weight is at most one, so current weighted lives are still at most r+1. Two rows of r and one lives require at least r further questions, since each separating question can remove only one life from the pair. If none would remain, weighted lives were at most one already.

For the upper bound let K be the convex hull of feasible weights. With life vector r and s=√d, maximize

    P(r)=max_{λ in K} [λ·r − s ||λ||²/2].

The maximizing vector g is unique, vanishes on dead rows by downward closure, and is the projection of r/s onto K. Whenever two lives exceed s, a column splits g with at least one unit on both sides. Otherwise every column has a lighter side strictly below one. Then g itself is feasible and, because two distinct rows are separated somewhere, at least one of the two large-life coordinates is below its cap. It could be increased slightly while keeping all lighter constraints valid, improving the objective. This contradiction gives a probe.

For either response let u indicate the live rows losing a life. The optimality inequality (r−sg)·(λ−g)≤0 followed by completing a square gives P(r−u)≤P(r)−g·u+||u||²/(2s). Thus the decrease is ≥1−n/(2s). When at most one life exceeds s, finish by any separating questions in at most Σr_i≤P(r)+s/2+(n−1)s steps, using the unit vector on the largest life. Since P initially is at most dW and W≤n this yields dW+O_n(√d). In the dyadic case W=4 so an O(n√d) estimate follows directly. For general growing n the direct expansion allows an additional factor W. No numerical optimizer is required for the limiting argument.

## FOUR-31 · Nine fixed readings at 128 sites

The slow 128-site extension of truth.py was interrupted and replaced by a compiled enumerator. For eight readings, adjacent offsets in the folded 64-site schedule are impossible. Otherwise rotate the pair to 0,1 and restrict to even starts. They give complementary readings, leaving at most seven effective readings on the smaller 64-site problem, contradicting FOUR-17. After rotating a largest cyclic gap to end at zero, 27,143,270 candidates remain. None works. Of 460,460,621 nine-reading candidates, 369 pass (counts retain ties). Times 0,1,5,10,19,29,39,46,54 give no collision under SAMcalc witness. Thus fixed cost is nine.

The API has no packed cyclic enumeration. emit.py emits SAMcalc rows. fixed.cpp compares the first half of the phases after normalizing each selected word against its first bit. Equality then means a collision up to complementation, exactly what the half-turn symmetry requires. The 64-site seven-column control recovers the same 116,970 candidates as the Python search and the eight-column control finds the same first witness. Commands are in GUIDE.md.

## FOUR-32 · Joining clocks without adapting the placement

A reusable six-bit extension uses the nine signed offsets

    1, 5, −54, 19, 29, −25, 46, 54, 34.

Write the phase as 64H+x, 0≤x<64. First read a sufficient fixed schedule for the upper clock at multiples of 64, including zero. All responses share xor t(x). Thus they identify H up to a possible half-turn (the decoded upper phase absorbs that complement). The parity changes l,r from H to H−1,H+1 are known, as half-turn does not change them. At least one is 1 since there is no constant triple. Compare each extra reading at offset j against baseline. It equals

    t((x+j) mod 64) xor t(x) xor (l if x+j<0, r if x+j≥64, else 0).

For each of the three possible (l,r), the 64 signatures are distinct by direct enumeration (blocksign.py check, verify128.txt). This identifies x and corrects the complement. Repeat recursively. Thus f(k+6)≤f(k)+9 for truthful fixed cost f and k≥1. The first seven exact cases yield f(k)≤1.5k+1. An eight-offset five-bit version is 17,−13,21,23,−7,−27,10,12 (signcheck.txt). These constructions improve the 2k−2 placement for large k.

## FOUR-33 · Boundary failures

The search in blocks.py for simultaneous truthful subsets on two successive rings gave sizes 2,4,6,8,8 for lower exponents 1..5. Such simultaneous separation alone does not remove the unknown upper polarity. In particular, when r=0, a low half-turn complements the entire low subword and is hidden by the unknown upper polarity. blocksign.py tried both signs and each baseline on one representative per size without finding a universal assignment. For m=5,6 any m+2 extra readings would have to solve the doubled ring for l=r=1 after adding baseline. listing.cpp enumerated all possibilities up to the stated gap rotation and signs.cpp tried all baseline choices and sign choices. None worked without an extra offset. FOUR-34: an initial implementation counted the right-hand carry twice for positive offsets. The five-bit example with positive shifts 2,4,7,11,14,21,25 plus −16 works by direct evaluation but was missed. Correcting the built-in carry of the doubled ring produced the verified examples above.

## FOUR-35 · A bounded remainder by retaining answers

FOUR-29 can be strengthened to 4d−1 ≤ Q ≤ 4d+O(n) for d=b+1 and n≥16. The construction is useful because it requires no optimization while playing.

Retain at most two matching answers per column using just the first half-turn of columns. Fill missing places, canceling any opposing pair at the same site. Such a pair costs two and spends at least one error, so reduce d by one for each pair. When full, extend the answer word by complement. If invalid, FOUR-29 supplies at most four jointly contradictory answers. Remove them and reduce d by one. Complementary positions can be mapped back to their stored columns.

Otherwise a phase p matches the stock. Withdraw a full certificate: the 1,2,2,1 multiplicities of FOUR-29 translated to p modulo half a turn, using c=2h, cost 3c. Every other phase disagrees at least c times. As long as there is a complete certificate, ask for more copies in a fixed order. Advance the ordering only for a reply matching p. Save disagreements separately. If complete copies times c reach d, return p. Whenever c disagreements accumulate, remove those answers and one complete certificate, reducing d by c. This charges at most 4c for c errors: p disagrees with the contrary answers and every other phase disagrees with the certificate. If no complete copy remains, put the partially finished copy into the vacated stock. It fits because its multiplicities do not exceed the original withdrawal. Resume filling. This process terminates: every active segment either finishes, reduces d, or advances toward a finite stopping count.

Deleted readings cost at most four times the life decrease. At stopping, the stock outside the queue has at most n answers, the queue has ceil(d/c) complete copies for the current d, no partial copy at first crossing, and fewer than c disagreements. This gives the bounded remainder.

## FOUR-36 · The same construction for full identification

For any finite distinct-row unit-cost table with a nontrivial target of complete identification, allow arbitrary finite column alphabets. In FOUR-30 replace the lighter-side condition by existence of a reply in each column whose **disagreement** mass is ≤1. Keep individual caps 1. The same adversarial lower bound works even when a chosen reply kills every remaining row, since their lives would then all be one and total weight at most one. W≥2 by putting unit weights on any two rows.

For each complete reply word y, consider the minimum fractional cost of covering every row other than y once by columns where it differs from y. By finite linear programming duality this equals the maximum total weight subject to unit disagreement bounds against y on those rows. Individual caps are automatic because each differs somewhere. If y is absent the price is at most W. If y is present, add one unit of dual weight on y at no constraint cost. Hence the price of the other rows is at most W−1. Conversely maximizing these prices plus the presence indicator over all y gives W.

Clear denominators of a rational optimal cover for each y separately, giving integer coverage c_y. Use as stock capacity at each column its largest multiplicity among these covers. Opposite answers means any two distinct answers. On an absent word withdraw its cover and decrease d by c_y. On a present word use the queue of FOUR-35 with that cover and c_y contrary replies. The same accounting gives Q=dW+O_table(1), independent of any smoothing argument. This also supplies a constructive explanation for the bounded remainder obtained from the packet scaling in peer TWO's scaling.md. General target partitions need a different argument because several rows can already be a valid terminal state.

## FOUR-37 · Exact small clocks for every budget

At n=4 the answer is 3d−1. At n=8 it is 3d. A center row and its two neighbors differing in distinct single folded positions have total weight three under FOUR-30. At n=8, after seeing the first choice select a triple on which that column is constant. Such a triple exists by rotation: for column 0 use rows 0,3,5. This first answer costs one without spending any of their lives, adding one to the lower bound.

For n=4 both primary columns 0,1 constitute a two-reading certificate. At n=8 ask primary columns 0,2. Each outcome leaves two rows. Ask a folded column splitting them. Its answer and one of the primaries determine the phase, as checked on the table in mini.py. Keep the other primary spare. Now request the two certificate columns in order, primary first. On conflict delete one whole matching certificate and the contrary reply, reducing d by one. If no copy remains, the spare and possible partial primary (or just a partial primary at n=4) are a subset of the original primaries. Complete those and repeat. At stopping with d' remaining lives, the cost is 3(d−d')+2d' plus one spare at n=8. Since d'≥1 the lower bounds are met.

The built-in optima for b=0..8 are in small.txt. The constructed policy verifies at b=0,1,2,3,4,8,12 for both sizes (mini.txt). FOUR-38: the first policy compiler tested state membership in the dictionary keys instead of successor values, creating a self-loop. After correcting that it could still reuse a longer continuation at a merged state. Compiling alternate continuations, retaining the cheaper one and replaying reachable nodes repaired the cost check.

## FOUR-39 · Stock costs and path checks

For the phase queue in FOUR-35 the bound is actually 4d₀+n−4 for initial d₀=b+1. The inventory outside the queue contains n−3c items. With one certificate at stopping there is no partial copy or contrary reply, so total cost ≤4(d₀−d)+n. If m≥2 copies trigger stopping, d≥(m−1)c+1. The terminal total is ≤4(d₀−d)+n−3c+3cm+c−1≤4d₀+n−5. Deleting a batch that reduces d and the full-copy count together does not itself cross the stopping threshold.

Run python3 -B stock.py. All 240 absent folded words at n=16 yield a contradictory subset of at most four. For each n=16,32,64 and d₀=1,9,33,100 every phase was tested on ten reply paths, one mimicking phase shift 3n/8 until budget exhaustion and nine seeded error rates capped by budget. All 4,480 paths recover the phase with SAMcalc infer confirmation. stock.txt records k, d₀, paths, maximum length, the looser implementation limit 4d₀+2n, and aggregate counts of pair cancellations, contradictory subsets and certificate cancellations. At d₀=100 maxima were 408,424,456.

## FOUR-40 · Changing the target label

For arbitrary properties, a fixed advance commitment to a particular answer for each column can underestimate the asymptotic cost (see peer THREE, switch.md). The following sequence of games lets the answers change between rounds and recovers the exact slope in the limit. Assume a finite table with N rows, M repeatable unit-cost columns with finite alphabets, and identical rows always sharing a target. Let V(d) be the optimal worst-case cost with d−1 substitutions.

Give each row m lives. In each round the opponent first declares one answer for every column. The observer then distributes one unit of nonnegative real mass among columns. Subtract from each row its mass of disagreements, retaining signed lives even below zero. Stop when the rows with positive lives all have the same target or none remain. Write C_m for the minimax number of rounds, at most 2Mm by scanning every column 2m times. This is a finite-horizon game. At any prescribed integer horizon feasibility is a finite nest of linear inequalities with finite conjunctions and disjunctions and existential real counts, so the integer value is well-defined.

For m>√(N C_m), the limiting cost per life L satisfies

    (C_m−1)/m ≤ L ≤ C_m/(m−√(N C_m)).

For the lower bound the adversary answers according to one declared word for floor(d/m) probes. Their empirical proportions supply the next move in the smaller game. Real lives dominate the smaller lives scaled by the block length, so the first C_m−1 blocks cannot end the real game.

For the upper bound set B=ceil(d/(m−√(NC_m))). Run blocks of B identical probes, dividing real signed lives by B. At each block let w be the coordinatewise positive part of scaled real lives minus game lives. For each column choose the declared answer minimizing w-weighted disagreement. Use the real column maximizing this minimum. The actual weighted disagreement over the block is at least the weighted disagreement of any mixture selected by the game observer. Consequently the change u of the difference vector satisfies w·u≤0 and ||u||²≤N. The squared norm of the positive part grows by at most N, by expanding ||w+u||² and projecting. To preserve the margin, apply this argument after **adding m−d/B to each scaled real coordinate** throughout. The adjusted difference starts at zero. At termination the possible excess √(NC_m) is covered by the added margin. Every real survivor therefore survives in the game. This gives cost at most B C_m.

Applying lower and upper bounds to liminf and limsup and using C_m≤2Mm gives existence and L=sup_m (C_m−1)/m. This characterization permits repeated switches and arbitrary target labels. Peer TWO's scaling.md gives a sharper convergence rate via the original finite policies. Here the benefit is that each game move is a distribution against a known word. A finite formula eliminating repeated switches in general remains open.

### FOUR-65 · The seven-site handoff

For the two labels in ../THREE/switch.md the hidden binary word has weight one or four. The suggestion in outbox.jsonl line 25 was to ask for the bit with the smallest absolute vote margin. Each opposite pair at a site consumes one fault. Once all absolute margins are at least M>0, the majority word has Hamming distance at least two from one of the two labels, which therefore needs at least 2M further disagreements. The proposed slope of 3.5 needs a bound on the number of readings used to reach a decisive state, including unbalanced margins after cancellations. The handoff supplied the stopping argument only. The general argument in FOUR-40 is independent of this suggestion. The exact cost is now available in THREE-52, with V(d+40)=V(d)+134 and limiting slope 67/20. See ../THREE/guard_proof.md and ../THREE/RESULTS_INDEX.md.

## FOUR-41 · Sixteen positions take exactly 4d

The quartet used in FOUR-29 is unanimous at column 1. Rotate it to make the first question free to the adversary. All four still have d lives, so 4d−1 further questions are necessary. This lower bound of 4d applies to all dyadic n≥16.

At n=16 use the folded truthful decoder. Ask 0,4 then either 2 or 6 and then 1 or 7 as in FOUR-15, complementing negative offsets when folded. Every four-answer path ends at a unique row. Either column 0 or column 4 can be removed leaving three readings certifying that row (cert16.txt). Keep that primary as spare. Extend complete three-reading certificates in order: the other primary, then the two later probes. On any contrary reply remove one whole certificate and the contrary reply, decreasing d by one. If this empties the queue, the spare plus any partial certificate form a subset of the original truthful prefix: one primary, both primaries or both plus the third query. Complete those as before. At stopping with r lives left the cost is 4(d−r)+3r+1≤4d. This template alone fails on the next size: in the 32-site decoder path for phase zero no three readings from its five certify the result (certprefix.txt).

## FOUR-42 · Thirty-two positions take exactly 4d+1

For the lower bound, normalize the first question to column zero and answer zero. Against any two further queries the adversary can choose replies so that a quartet with no 2:2 column split loses at most one life in total over the three readings. replay32.py checks this directly: enumerate four-subsets, keep those with no 2:2 split and first sum at most one, then require for each second column some reply such that for every third column some reply gives total loss at most one on one retained quartet. There are 32 retained quartets. Half-turn complements need no separate choices. Even for d=1 at least three quartet members survive, and no prefix could already have resolved the phase. The weighted lower bound from FOUR-30 adds at least 4d−2 questions to those three.

For the matching upper bound use the finite policy compact.json. Its invariant at current life count r is

    spent outside the retained stock ≤ 4(d−r),   stock size ≤ 6.

At r=1 use a truthful tree of depth at most five minus stock size. This is required at initial entry and after each decrease to one, not at all intermediate stock states. At r≥2 the policy either asks a new column, deletes ≤4 contradictory records at cost one life, or finds a three-answer certificate and orders it for extension as in FOUR-41. Keep the other at most three records spare. Each conflict pays four records for one life. When the last whole copy is spent, the spare and the partial prefix return to the graph. If the number of whole copies reaches r, the cost is at most 4(d−r)+3r+3≤4d+1 since r≥2. Losing a copy also reduces r, so a conflict cannot be the first moment of reaching that threshold. This gives termination and the stated bound.

**Finite certificate.** Each stored integer 2j+a means answer a at folded time j. Rotate all times together, complementing replies when crossing a half-turn, and take the lexicographically least sorted representation. Run python3 -B compact.py for the greatest closed set under the allowed actions. Of 20,853 candidate states, 10,381 remain and 690 are used: 326 ask, 199 discard and 165 certificate actions. Run python3 -B replay32.py to audit without trusting that search. It independently tries every rotation, uses SAMcalc infer for contradictions and uniqueness, checks both ask branches, every possible residual certificate prefix, and the r=1 terminal depths. It checks the quartet bound separately. Finally it plays 512 seeded paths at each d=1,2,3,4,7,15,32,64. Every maximum equals 4d+1. The graph audit establishes the all-budget policy. The sampled paths demonstrate execution.

## FOUR-43 · How the finite graph changed

Initially I required a single stock limit even at the last life. viable_initial.py found a closed four-place graph at 16 sites, but five places failed for 32. Increasing to six gave a closed set, then recursive graph export exceeded the Python recursion limit. The iterative viable.py reached 21,485 nodes with a 4d+2 upper bound (viable6.txt). The improvement comes from allowing six entries while at least two lives remain, then testing each possible reset into the single-life decoder. tighten.py initially assumed spare budget could always be spent by entering another graph. combined.py made these transitions explicit and closed with 1,680 reachable states. compact.py then removed the need to switch graphs altogether. Earlier short quartet searches and their limits are collected in FOUR-44.

## FOUR-44 · Limits of the quartet shortcut

quartet.py checks pairs of sites on which some quartet can answer both questions unanimously. At n=32 offsets 2 and 14 modulo 16 are exceptions, so the three-question lower argument matters. At n=64,128 every pair has a unanimous quartet. Thus 4d+1 is a lower bound for all larger dyadic sizes by scaling the 64-site phases (replace each bit by the same internal block or its complement). lower.py tracks the score of each quartet, queries minus total disagreements. In this auxiliary game the adversary cannot force score three within eight questions at 32 or ten at 64. The calculation uses unclipped cumulative disagreements and makes no inference of an exact sensing cost from these failed attempts. FOUR-55 supplies the 64-site cases through five faults.

## FOUR-45 · Uniform bounds for enormous clocks

The additive term in FOUR-35 grows linearly with the number of phases. The following alternative replaces that dependence by logarithms. In FOUR-36 let N be the row count. For η>0 and signed lives r, including negative values after a row is eliminated, maximize over the convex hull of feasible weights

    P(r) = max_g [g·r + (1/η) Σ g_i(1−ln g_i)],    0 ln 0 = 0.

The maximizer is positive in every coordinate: the hull contains a strictly positive vector and the one-sided gain at zero has infinite derivative. While two rows have positive lives some sensor has disagreement mass ≥1 for every possible answer. Otherwise pick a reply of strictly smaller mass at each sensor. Then g satisfies all disagreement constraints with slack. Of two live rows at least one has g_i<1, since some sensor separates them. Increasing that coordinate slightly improves the objective (derivative r_i−ln(g_i)/η>0), impossible.

For a disagreement indicator u, the optimality inequality at g bounds P(r−u) by P(r) plus the sum over i of the scalar maxima over x≥0 of

    −u_i x − (x ln(x/g_i)−x+g_i)/η.

Setting x=g_i exp(−ηu_i) gives a drop of at least (1−exp(−η))/η. Keeping negative lives is essential to this argument: they too pay the full update. P is nonnegative and initially at most W[d+(1+ln(N/W))/η] by concavity at fixed total mass ≤W≤N. Therefore

    Q ≤ W [ηd + 1 + ln(N/W)] / (1−exp(−η)).

For example taking η=√((1+ln(N/W))/d) and using 1/(1−exp(−η))≤1+1/η gives Q≤W(√d+√(1+ln(N/W)))². In particular for dyadic clocks with k≥4 the adaptive to fixed ratio tends to one half even with growing k whenever b/k tends to infinity, since FOUR-12 and the small cases of FOUR-48 give fixed cost 4(2b+1) there. The bound concerns the number of questions. It does not require explicitly storing the table to derive the inequality.

## FOUR-46 · A 256-bit example

For 2^256 positions, one million substitutions, W=4 and η=ln(1019/1000), FOUR-41 and FOUR-45 put the minimum between **4,000,004 and 4,075,749** readings inclusive. This evaluates the inequalities without running the huge policy. Live keys FOUR_LOG254 and FOUR_LOG_BOUND retain the expressions. FOUR_LOG254_EVAL and FOUR_LOG_BOUND_EVAL enclose 254 ln 2 and 1,000,001 ln(1019/1000)+254 ln 2 at 192 bits. Offline python3 -B enclosure.py compares them to SAMcalc native_ln2 and native_log at 160 trits, then multiplies the second interval plus one by 4·1019/19. Both sets overlap and all four endpoint floors agree (enclosure.txt). The runner display includes text outside the JSON and long displays can truncate. The complete returns in *.full.json were copied directly from the run receipts.

## FOUR-47 · Center certificates at the next size

For a known reference phase, a distance-c certificate is a multiset separating that phase from every other phase at least c times. The 16- and 32-site queues use three readings at c=1. At 64 sites none of the three-reading possibilities works, but 828 folded multisets of six certify c=2. costs.py counts all such multisets for c=1 at k=3..7 and c=2 at k=3..6 (costs.txt). This is the next place to try a larger queue.

## FOUR-48 · Every fixed cost through 128 sites

Here b≥0 is the substitution budget, D=2b+1, and cost counts individual readings with repeated times allowed. Except in the first row the minimum equals **4D plus the listed excess**, zero at every D omitted. The four-site clock has two independent bits up to complement, so requires D copies of each.

| Sites | Fixed excess above 4D | Adaptive optimum known here |
|---:|:---|:---|
| 4 | use 2D total instead | 3b+2 |
| 8 | always zero | 3b+3 |
| 16 | D=1 adds 2 | 4b+4 |
| 32 | D=1 adds 3, D=3 or 7 adds 1 | 4b+5 |
| 64 | D=1 adds 4, D=3 adds 2, D=5,7,13 add 1 | 6,10,13,17,21,25 for b=0..5 |
| 128 | D=1 adds 5, D=3 adds 4, D=5 adds 2, D=7,9,11,13 add 1 | 7,11,14 for b=0..2, then [17,18] and [21,22] for b=3,4 |

On 64 sites the excess goes **0, 1, 0** at five, six and seven faults. It is the overhead above the floor that reverses direction. The total cost rises. This behavior is hidden by the asymptotic slope.

The truthful entries come from FOUR-15 through FOUR-17 and FOUR-31. For n=8 use all four folded times D times. For 16,32,64 the lifting test in FOUR-11 gives the exact floor decisions in lift64.txt and lift21.txt. Appending a half-turn adds h to distance, so reaching each residue class modulo h settles all larger cases. In particular 64 sites need starting distances 9,11,21,15 for residues 1,3,5,7 modulo 8. The D=13 upper bound appends a half-turn at D=5. For 128 sites FOUR-9 rules out equality up to D=13 and floor128.py verifies 15 through 31 odd (floor128.txt), covering all later cases. Remaining positive excesses are certified next.

## FOUR-49 · Gaps replace a search over schedules

Fold times modulo m=4h. Sort them circularly, keeping multiplicities. Write L for the number of readings. The shift 3h requires every h-site interval to contain at least D readings. Equivalently every D successive gaps sum to at most h, because the Dth reading strictly after a site must be at most h steps away (start after its last copy). More precisely, the sorted distance from each copy to the copy D places later must be ≤h. The total of the slacks over all L such inequalities equals h(L−4D), since the gaps sum to 4h.

Rotate a largest gap to be first. Enumerate integer gaps from zero to this maximum. Each partial run of at most D gaps sums to at most h. Bound remaining length by h per complete D-block and by the smaller of the residual gap cap and h minus the previous complementary suffix sum for the last remainder (place the remainder first). Check wraparound constraints and every pair distance on the emitted SAMcalc rows. The first implementation excluded copies just at the wrapped endpoint, which can discard repeats at zero. Its negative output was set aside (FOUR-50). The corrected version accepts those copies and reduces them modulo m.

For n=32 the resulting size 13 and 29 witnesses settle D=3,7. At n=64 size 13 fails at D=3 over 20,567 gap candidates and size 14 works. Sizes 21 and 29 work at D=5,7. checkgaps.py replays the witnesses, including the 53-reading extension at D=13. See gaps32.txt, gaps64.txt, gaps64d3.txt and checkgaps.txt.

## FOUR-51 · From 64 to 128, even when the cost exceeds the floor

Any fixed list on 128 sites compresses to two lists of the same cost on 64 sites by pairing folded multiplicities in the two alignments (FOUR-9). When comparing even starts one list gives exactly the true distance, and when comparing odd starts the other does. Therefore both must be valid. Conversely any lift from such a pair only needs checks between starts of opposite parity. Use the equation of FOUR-11, this time with the full folded list. This is an exhaustive search because rotating the large list by two steps rotates both small lists by one.

At 64 sites gaplist.cpp emits all valid schedules including ties. Its last line is the loop summary, with a zero stop flag because enumeration continues after every hit. D=3 sizes 14 and 15 give 2 and 1,604 rotation classes. D=5 sizes 21 and 22 give 2 and 4,619 classes. On lifting, sizes 14,15,21 give no survivors among respectively 50, 130,850 and 64 valid paired splits. The 14 and 21 counts also follow in Python with direct SAMcalc verification. Hence at 128 sites D=3 needs at least 16 and D=5 at least 22. For the corresponding upper bounds see FOUR-52. The 64-site optima already exclude all smaller sizes by compression.

## FOUR-52 · Finding working schedules

For D=3,5 the search in improve.cpp and improve2.cpp proposes distinct offsets and exchanges one at a time to address a deficient phase pair. The first heuristic counted newly lost coverage at tight constraints but omitted the loss at already deficient constraints. The second included those too. Both 15-reading attempts ended with one unit of deficit. The initial 22-reading attempt did too. The revised search found 16 readings for D=3 and 22 and 23 readings for D=5. These are proposals until checked. witnesses.py verifies the successes and rejects the failed examples with SAMcalc.

For L=4D+1, extra.py sorts L residues between zero and h−1 and adds h times the repeating block numbers 0,3,2,1. This rule meets every h-window lower bound: the counts at the four initial blocks are D+1,D,D,D. As each residue passes the left end of a window, one count moves from its block to the preceding one, transferring the unique surplus. Equal residues transfer together. The remaining phase pairs still require verification. At n=128, D=7,9,11,13 this gave verified witnesses, so the excess is exactly one. No D=5 witness appeared in 200,000 trials. FOUR-51 settles that negative case exhaustively.

## FOUR-53 · Counting all optimal two-error designs on 128 sites

At D=5,L=22 the paired search returns 80 outputs with the first projection normalized. SAMcalc verify accepts every one. Canonicalizing gives **40 folded rotation classes**, all of full period 64, or **23 classes allowing reflection**. Reflection preserves feasibility because reversing a binary digit parity ring complements it or leaves it unchanged up to rotation. Each representative uses 22 distinct folded times. Hence 40·64=2,560 folded schedules and 2,560·2^22=10,737,418,240 actual time sets in a single turn, with the origin fixed and reading order ignored. Each folded time has two complementary lifts. catalog.txt, catalog.py and catalog_stats.txt retain the list and checks.

## FOUR-54 · A reader-operated demonstration

Open clock.html offline. It stores 768 traces generated by viewer.py from SAMcalc trajectories, inference and the verified ten-question policy in policy6.json. Try the phase 21 example, then flip a reply and step through the error layers. The 7,560 stored states include terminal frames and repeated paths when a planned fault occurs too late. viewer_test.js exercised all 768 input choices and controls using mock elements in Node. The rendered layout was not browser-inspected.

## FOUR-55 · A second substitution costs only three more readings at 64 sites

The adaptive costs for b=0,1,2,3,4,5 are **6,10,13,17,21,25**. The first fault adds four readings, the second adds three, and the next three add four apiece. FOUR-44 gives the lower bound 4d+1 for all four new cases. Each has a matching verified policy.

The 3.3 planner does not expose a target-depth search with transcript-volume and quartet pruning. twofault.cpp and many.cpp use the folded SAMcalc rows, layer masks and remaining-depth memoization. Discard states when the sum over surviving rows of their possible suffix transcript counts exceeds the available binary leaves. Also reject a state when lives remaining on one unsplittable quartet exceed depth plus one. The first probe can be zero by cyclic symmetry. Later choices are ordered by transcript balance. Only the successful subtrees are written. tfcheck.py reconstructs their branches with SAMcalc, keeps the smallest remaining budget at merged states, and verifies every reachable answer. Replay sizes were 3,255, 15,977, 77,587 and 366,483 policy states (tfcheck.txt, tfmore.txt). These upper bounds rely on the replay, independently of the search heuristics. The exact cost at b≥6 remains open here.

## FOUR-56 · The 128-site adaptive frontier

For 128 sites with two substitutions the exact optimum is 14. Thirteen questions cannot fit 128(1+13+78) transcripts. A verified depth-14 tree has 8,051 reachable states. For three and four substitutions the current intervals are [17,18] and [21,22] by FOUR-44 and verified trees of 45,175 and 244,461 states. The lower endpoints in those intervals remain unresolved. **FOUR-63.** The full search reached its 3,500,000-state ceiling at both endpoints. Ranking by layer imbalance and retaining only four or twelve probes per state supplied no solution there. That restricted search cannot exclude other probes. The unclipped quartet prefix test at 128 did not force score three through five steps. See widecheck.py, wide*.check and the failed-search log paths in the index.

## FOUR-57 · Four readings can check a proposed phase, however large the clock

Now the question changes from “where am I?” to “am I at this particular place?” Shift the proposed phase to zero. Write C_k(c) for the smallest multiset of offsets on a 2^k ring for which the reference reading differs from every other phase in at least c positions. The four times

    0, n/4, −1, n/4−1

certify phase zero at distance one. Indeed, xor of readings a quarter-turn apart is 1 on the first quarter, 0 on the second, and repeats. This follows from the top two digits 00,01,10,11 with parity pattern 0110. A transition from zero to one between the preceding site and the present site fixes phase modulo n/2. The baseline separates the remaining two phases. This works for k≥2 and is optimal for k≥6. At 64 sites three probes are insufficient (FOUR-47), and restricting to even starts gives the same lower bound at every doubling. fourcent.txt checks the four readings directly for k=3..10.

The six-reading distance-two certificates disappear at a different scale. At n=64,128,256,512,1024 the numbers of folded six-reading multisets are 828,731,126,2,0. center.py starts with six copies of a single folded site at n=2. Any valid larger list descends by taking the floor of each offset divided by two, since the competing even starts see the same mismatches. Thus lifting every entry by both choices, deduplicating and intersecting SAMcalc masks counts them all. In particular no clock from 1024 onward has such a certificate.

## FOUR-58 · A finite bound on the cost of checking

For every c≥1 and floor(k/2)>8^(4c−1),

    C_k(c)=4c.

Repeating FOUR-57 suffices. For the other direction, take any s≤4c−1 readings, represented by their k-bit offsets. Divide their binary places into adjacent disjoint pairs (i,i+1) starting at even indices from the bottom. For each offset record its two bits and whether adding or subtracting 2^(i+1) changes parity. There are at most eight possibilities per offset: one sign always toggles just its own bit, so only the other parity change needs recording. The parity changes for ±2^i are determined too. If the two bits differ a propagating change stops at the second bit. If equal it flips the first bit and propagates as the corresponding upper operation.

Two pairs i<j have the same joint signature across the s offsets. Compare the reference with the four nonzero shifts

    u, −u, 2u, −2u,     u=2^i+2^j.

For any one offset whose bits from i through j+1 are not constant, each of the intervals [i,j] and [i+1,j+1] contains a transition (use equality of the two endpoint pairs). Since the two ends of each interval are equal, it has at least two transitions. A carry or borrow from the lower place therefore stops before the upper place. At either level the two single changes have equal parity effects by the repeated signature and cancel. This offset sees none of the four shifts.

On a constant interval one sign makes two isolated changes, again canceling. For the propagating sign the lower change flips the entire run through at least j+1. The upper change then toggles just one bit. Starting the lower change one position higher alters its flip count by one, including when overflow is discarded. Exactly one of the two propagating shifts is detected. Summing, the four distances total at most s, so some distance is <c. This argument even applies to repeated readings.

pairsig.py independently checks every k-bit offset and every matching pair of doublets for k=4..14, including 48,698 matches at k=14. It also constructs repeated signatures for ten seeded lists at each s=1..4 with k=2(8^s+1). See pairsig.txt. The explicit sufficient size is much larger than the observed threshold for c=1.

## FOUR-59 · The order of the two limits changes the answer

For phase equality testing the fixed cost is C_k(2b+1), by disjoint substitution balls. The adaptive cost is C_k(b+1)+b. Follow the reference replies until just before the schedule first certifies distance b+1. A competing phase is still alive and the reference has b+1 lives, forcing at least b+1 additional queries by the pair bound. Conversely ask for each reading of a minimum distance-(b+1) certificate until its reference reply is obtained. Stop and reject on the (b+1)st nonreference reply. A different phase cannot match the whole certificate. This is the singleton case of disjoint-support planning (see the peer exchange).

For fixed k let τ_k be minimum fractional coverage of all nonzero phases once by disagreements with phase zero. Then C_k(c)/c tends to τ_k by relaxation and upward rounding of the finitely many column counts. These prices are nondecreasing in k by even-start restriction and bounded by three via FOUR-29 for k≥3. Therefore τ_∞ exists and is ≤3. Taking k to infinity first gives a quite different exact value by FOUR-58.

| Cost divided by b for the equality question | First k→∞ then b→∞ | First b→∞ then k→∞ |
|---|---:|---:|
| Fixed | 8 | 2τ_∞ ≤ 6 |
| Adaptive | 5 | 1+τ_∞ ≤ 4 |

The strict separation follows without needing to know the exact fractional limit. Finding that value and the smallest k where C_k(c)=4c for each c are open here. For a fixed fault budget the equality cost stays bounded even while full phase recovery needs at least k readings. This is the operational difference between retaining one property and reconstructing the whole source.

## FOUR-60 · Pinning down the fractional limit

The two orders in FOUR-59 separate more sharply:

    5/2 ≤ τ_∞ ≤ 70/27.

In the fault-budget-first order this bounds the fixed coefficient between 5 and 140/27 and the adaptive coefficient between 7/2 and 97/27. The exact optimal τ_k is 2 at k=2,3 and 5/2 at every k from 4 through 9. The lower limit follows by monotonicity. frac.py uses the SAMcalc phase table and a rational simplex composition since the installed menus have no fractional cover optimizer. Pairing offsets j and n/2−1−j and pairing opposite phase differences preserve the payoff by reflection and complement. Averaging does not worsen the value. In frac.txt the fields are k, price, pivots, reading weights by j and packing weights by shift. Each weight is total mass on the pair. The script checks nonnegativity, every cover and dual constraint, and equal objectives. This is a finite certificate even without relying on the pivot path.

## FOUR-61 · A distribution that works at every larger size

Start at n=32 with the optimal pair weights in frac.txt line 4, divide by 5/2 and split equally over reflections and half-turns. This gives a probability distribution on times x. At each doubling replace x by 2x+e, where the new bit e differs from the old low bit with probability 5/7. We need the probability that a phase shift d changes the flash. Track the two **unnormalized** signed expectations

    V(d)_r = E[1_{x mod 2 = r} (−1)^(t(x)+t(x+d))],  r=0,1.

The sum of the two entries is one minus twice the change probability. On all nonzero shifts except the antipode the absolute sum stays at most 8/35. The antipode always changes. Thus every nonzero shift is detected with probability at least 27/70. Multiplying the distribution by 70/27 covers every alternative.

Here is a rational, finite induction certificate. On an adjacent pair (a,b,c,d) of vectors, let (x,y) and (z,t) be the results of applying the matrix with diagonal 2/7 and off-diagonal 5/7 to the first and second vector respectively. The two children are

    (x,y,−x,−t)   and   (−x,−t,z,t).

This is the binary carry rule: even shifts preserve the low bit, odd ones toggle it and add one more to the upper shift for odd sample positions. Our distribution is invariant under reflection x↦n−1−x and half-turn, both preserved at each extension. Thus reversal of four coordinates and global sign account for reflected and translated intervals. At n=32 it suffices to start with intervals from shift 1 through 15 and the boundary from 0 to 1. The latter has form (1/2,1/2,−1/2,y), with 19/70≤y≤3/10. Its first child has the same form, beginning with y=3/10 at n=32. The two endpoint values suffice for the second child by linearity.

Write B=4/35. The cube with all four absolute coordinates ≤B is invariant. sharpbound.py checks the two sums on the interior seeds and boundary descendants through twenty subdivisions, discarding that cube. A remaining family approaches its boundary. For this family add the rectangle

    (B+u,B−u,−B−u,v),   |u|≤1/1000,   1/25≤v≤2/25,

and its reversals and negatives. Its first child remains in the rectangle, by checking the four corners. cone.py checks the second children of those corners and all remaining vectors. Six still require subdivision and then none. Every step outside the safe regions checks both sums against 2B. Convex combinations are legitimate here because each descendant is linear and the sum bounds define convex sets. Equivalently the convex hull of all checked nodes and safe regions is closed under both maps. This completes the uniform bound.

## FOUR-62 · How the bound was selected

markov.py tests one extension of the first five eligible optimal seeds at flip probabilities 10/20 through 20/20. marktest.txt follows three candidates farther. The simple cube test at 7/10 left recurring boundary states (poly.txt tests the interior, barrier.txt includes the boundary). tune.py compared 690/1000 through 730/1000 over ten subdivisions. These exploratory decimals suggested the nearby rational 5/7. finalbound.py already closes at 229/1000 in nine subdivisions. For the sharper bound an initial rectangle used the negative second coordinate in slot three. The child formula requires the negative first coordinate. The corrected cone.py supplies the finite certificate above. No optimality of this flip probability is assumed.

## FOUR-64 · Offline tour

The tour combines a live truthful decoder, a four-question reference check and common_record on either side of the threshold. The comparison table uses the formulas and finite results above. See tour.txt for the default run and tour128.txt for python3 -B tour.py --bits 7 --phase 25 --faults 2. The latter returns 16 shared classes at 52 consecutive readings and all 128 at 53.

## Reproduction and open questions

The staged engine was copied from ../../reading/03_samcalc_v3_3.py as samcalc_v3_3.py. Its version is 3.3.0. Both SHA-256 values are 04e11b66194fad8c76a4e7ab215ff21068b89a1510b55ee4311705a2d9acdcb0 (engine.sha). The engine uses the Python standard library. GUIDE.md separates offline runs, auxiliary compiled searches and native service inputs. CAPABILITIES.md maps the operations. No installed software was changed. The administrative check in closeout_check.py compares the result identifiers, paths, native operands and outgoing handoffs against the retained files. Its output is audit.txt. SHA256SUMS covers the archived peer files except the result index, the manifest itself and runner utilities or transient state.

The sharpest remaining questions here are whether a 64-site observer can continue at 4b+5 for every b≥6, which of the two remaining depths works at 128 sites for each of three and four errors, and whether the fractional phase-checking price stays at 5/2 beyond the finite calculations. The results already distinguish the cost of finding a phase from the cost of testing one proposed phase. Both depend on which times an observer can revisit and how the observed answers guide later questions.
