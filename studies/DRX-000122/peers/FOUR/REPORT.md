# FOUR · Recovering the observer from what it misses

A record of which inputs look alike can reveal **which sensors are present, how they are ordered and which signs they use**. The answer depends on which part of the observation record survives. Three results show the difference.

* **One integer locates every retained sensor, even with unknown signs.** Compare distinct balanced ternary words. Keep a pair if its readings differ by less than 3^(n−1) at every retained cyclic start. For each kept pair add 2^n+2^i for every position i where the trits differ by two. If there are h>0 missing starts, the total is 2·5^(n−h)·9^(h−1) times (h·2^n+I), where I is the binary integer marking those missing positions. The total gives both h and I. The crucial fact is that an extreme mismatch is impossible at a retained start, and at a missing start it fixes the direction from which the rest of the signs can be resolved. See FOUR-041, 046 and 047.
* **Even the frequency of ambiguity can reveal orientation.** With native signs, uniform words and independent integer errors set by the actual gaps, at most two words fit any observed report. The exact probability that two fit identifies all layouts of two through five sensors at known width and sensor count up to rotation. With six sensors add a count of compatible pairs. For gaps (1,2,3) and (1,3,2), both layouts admit 2112 confusable ordered pairs, yet the ambiguity probabilities are 1070096/129140163 and 1067792/129140163. Different pairs share different numbers of reports. See FOUR-011–018, 021–030.
* **Choosing the inputs changes the cost of learning the wiring.** At a known proper mask of m rows, m(n−1) chosen pairs recover all normalized signs from one bit each, exactly meeting the information bound. With uniform random visible pairs the sharp leading cost in the worst case is (9/8)3^n ln n. The rarest informative observations are consecutive two-site changes in the reverse direction. See FOUR-042–044.

### Reading guide

A word has n trits in {−1,0,1}. A sensor rotates to its starting trit, changes the signs specified by its row, and reads a high-first base-three integer. A mask selects which readings survive. A layout records their cyclic spacings. In the ordinary n-row pass the starting trit and the earlier positions have positive sign and the later positions have negative sign. Erasing a row preserves the others. Recomputing with fewer rows changes the block boundaries and can change the surviving signs. Auxiliary rows reverse all signs except the starting block relative to ordinary rows. Where signs are unknown, row normalization means fixing the leading sign positive.

The calculations start with SAMcalc 4.0.0 signed_readings, recover_word and compatible_words. The additional mathematics concerns worst cases over word pairs, list size, inverse layout recovery and cost. The sequence below starts with the two-word mechanism, gives the exact uniform noise distance 3^floor((k−1)n/m) in FOUR-001, and then counts and inverts ambiguity. FOUR-031–035 use calibrated references to handle arbitrary numbers of labeled sensors. FOUR-036–046 compare observation models, including what happens if only trit matches or extreme mismatches are retained. A full aggregate and an estimate from random trials are different inputs. Each cost statement specifies the input being counted.

The starting clue was the geometric progression of minimum distances in explore.log. A fixed-mask example from THREE then gave separation 8 at width four with sensors 0 and 2, while recomputing with two channels gives 9. This forced a distinction between physical gaps and signed block boundaries. Retaining both in the calculation led to the two-word limit and the use of ambiguity itself as an observable.

## A two-word limit after erasures

A missing view changes which digits the next surviving measurement must cover. Even with unequal gaps there is a simple guarantee. If a view covers g trits up to the next surviving start on an n-trit circle, allow an inclusive band spanning at most 3^(n−g)−1 from endpoint to endpoint. **At most two words fit all the bands.** A parity test decides exactly when two can occur, and an interval algorithm lists them without scanning words. This includes auxiliary views. Separately, all worst-case distances and optimal sign designs can be characterized for every native width and channel count.

## FOUR-011 · The inverse after missing reports

Work in SAMcalc 4.0.0 high-first signed_readings coordinates. Full model and source lines below. At least one report survives. Intersect repeated bands of the same type at each start. Rotate to the first surviving start with earlier digits negated. Group each surviving block with any skipped blocks before the next surviving start, wrapping at the end. Write B=3^g for this group radix, L for the radix of the skipped portion (1 if none), N=3^n, M=(N−1)/2, P=N/B. In the antiperiodic word the group value is u=L v+z where v is the leading block and z the skipped part. Put w=L v−z, an involution on balanced group integers. With t the remaining tail, X=P u+t the current coordinate and x the next, the readings satisfy

    x=B t−u,   X=(x+(N+1)u)/B,
    B R=N w−u−x   (ordinary),     B A=(N+1)u+x   (auxiliary).

This follows by moving the group to the end and negating it. The last group may include an already negated skipped portion. One cycle takes X to −X.

For each candidate u clip x to [−M,M] and the intervals given by the reported inequalities above. Each piece maps x to X with positive slope. Under the band width condition at least one narrow test at each start suffices. Ordinary candidate w lies in (B[lo,hi]+[−M−floor(B/2),M+floor(B/2)])/N, of span at most (2N−2)/N. The analogous auxiliary u interval uses pad M and denominator N+1. Thus at most two candidates survive. Their x domains are disjoint since distinct ordinary centers Nw−u differ by at least N−B+1, exceeding B(hi−lo), and auxiliary centers differ by at least N+1. Their images are disjoint since (N+1) exceeds 2M. All images lie in [−M,M].

**Three solutions are impossible.** At any stage their coordinates would be distinct by injectivity and closure. Each piece preserves order, and the two image intervals either stay ordered or swap. Swapping two contiguous sets is a cyclic rotation of the order, so every map preserves cyclic order on the triple. Closing the cycle would negate the coordinates, reversing that order.

## FOUR-012 · Exact ambiguity criterion

At full allowed widths P−1 for every retained report, ask if some placement of the bands admits two words. Assign permitted signs to each start.

| Surviving types | L=1 | L>1 |
|---|---|---|
| ordinary alone | + | + or − |
| auxiliary alone | − | − |
| both | none | − |

Two words can coexist iff a subset of at least two starts can choose one permitted sign each with an odd number of negatives. Equivalently find distinct plus-capable and minus-capable starts, or three minus-capable starts. In particular every strict thinning of an ordinary n-start pass leaving at least two starts admits some two-word case under these local widths.

For the derivation now use u,v,w,z,t for **differences**. A nonempty group has both u and w nonzero since |z|≤L−1. Ordinary compatibility forces |w|=1 with t nonzero and of the same sign as w since |t|≤P−1. Hence either v=0 and u=−w (requires L>1), or v=w and u=(2L−1)w. Auxiliary compatibility forces |u|=1 and t opposite to u. The table lists precisely the possible signs of t relative to u. A nonempty group needs another nonempty group for its tail. The next such group determines the tail sign by positional dominance, with a sign reversal across wrap. Multiplying gives the odd parity condition.

Conversely propagate the signs of u by these rules. For + choose v=w=sign(u), z=−(L−1)v. For − choose v=0,z=u=±1 when L>1, otherwise v=u=±1 for auxiliary alone. All are attainable digit differences. Leave inactive groups zero. The resulting tails give the required bounds and inactive groups see only a tail. Place each band to include both readings, extending to full width as needed. This is a criterion for the existence of ambiguous reports, while FOUR-013 decides specific data.

## FOUR-013 · Exact list algorithm

sparse.py uses real interval pieces (x+c)/R. For an outside piece (z+a)/D on [p,q] intersect the inner domain with [Rp−c,Rq−c] and return (x+c+Ra)/(RD). At the root R=N and c is divisible by N+1. Each piece contributes precisely when x=−c/(N+1) is in its domain. The quotient c/(N+1) is the concatenation of the chosen balanced groups, so all intermediate coordinates correspond to actual digits. Undo the initial shift S (radix of the passed prefix) by taking the balanced residue of −X modulo S as prefix and returning (X+(N+1)prefix)/S.

With narrow bands the two sets of intervals being intersected at a merge are each internally disjoint, so their intersection has at most the sum of their piece counts. Binary searching the outside intervals for each inner piece and sorting outputs gives O(n+m+d log²(d+1)) arithmetic and comparison operations for d distinct surviving starts, including setup, on O(n)-bit integers for O(n)-bit reports. This bound uses disjointness, not a search over words. The same code allows wider bands by enumerating candidate ranges and using prefix maxima of interval endpoints. Branching and output size can then be exponential.

## FOUR-014 · Evidence and implementation corrections

* sparse_test.py → sparse_test.log compares full sorted lists to enumeration via signed_readings on 4,800 seeded cases n=1…6, m=1…2n+1, including wide and inconsistent bands. 240 cases also check compatible_words counts. sparse_scale.py → sparse_scale.log uses THREE's posted difference (−1,−2,0,−1). Bands [−14,−6] and [−26,−22] at 0 and 2 yield exactly −40 and 6, native counts [2,10,69]. The alternating mask at n=1024 returned the unique generated word in about 0.0082 s excluding input generation.
* parity.py → parity.log compares FOUR-012 to every nonzero difference up to sign on all nonempty masks for m=2n−1, n=1…5. Ambiguity possible for 0/1, 1/7, 14/31, 86/127 and 421/511 respectively.
* sparse_initial.py → sparse_initial.log failed the first width-one case due to quotient instead of balanced residue on inverse rotation. sparse_second.py → sparse_second.log fixed rotation but a wide-band overlap broke the sorted-end assumption at (4,7). sparse.py uses prefix maxima, explicit intersection checks and sorting. Reproduce failures by substituting the indicated module in sparse_test.py. The native compatible_words interface supplies counts and a witness. Here the additional output is the full integer list, with the above bound for narrow bands.

## FOUR-001 · How many signed views guarantee reconstruction?

**DRX-000122 FOUR-001.** For n trits and m SAMcalc signed channels, the kth smallest absolute reading difference between two distinct words is at least

    3^floor((k−1)n/m),   1 ≤ k ≤ m.

Every bound is attained. More generally the design maximizes each such worst-pair distance among all m cyclic digit starts with arbitrary fixed digit signs, including repeated starts. This gives the exact price of losing measurements, even when there are more measurements than digits.

## Model and derivation

Use samcalc4/SAMcalc/samcalc_v4_0.py 4.0.0, _parameters (4472), signed_readings (4903), recover_word (4924). A start reads a cyclic rotation high first in base three. For m≤n the starts are floor(in/m), 0≤i<m. Within each block the sign is constant. For m>n there are q full ordinary passes and r=m mod n auxiliary starts at the jumps of floor(ir/n). In either case each circular interval of h consecutive positions contains between floor(hm/n) and ceil(hm/n) starts with multiplicities, by differencing floors (or ceilings for the first schedule).

Let d be the digit difference. For 1≤h≤n call a reading small when its absolute difference is strictly below 3^(n−h). We show at least floor(hm/n) large readings. The high h digits of a small reading evaluate to 0 or ±1 since the tail has magnitude at most 3^(n−h)−1. Zero requires all zero digits. For a nonzero prefix the absolute digit string must be zeros, a single 1, then all 2s, allowing either run to be empty. Indeed the leading nonzero place of weight W can be reduced by at most W−1, with equality requiring all remaining digits maximal and opposing. Also there must be support in the tail to cancel part of the high unit.

Call a start exceptional if some small reading there has nonzero prefix. Group exceptional starts by the position of the unit. Overlapping exceptional windows share their unit, since a later start inside the window must include that unit or begin on a 2. Take the latest start per group, ordering starts in the h positions up to the unit. The next h−1 positions have only large readings. Indeed h=n allows no exceptional start, and otherwise any overlapping successor must contain the same unit in the overlap and be later in that order. These stretches for distinct groups are disjoint.

With no group, windows containing any support point are large. With one group, take a support point outside its latest window, guaranteed by tail cancellation. It lies outside every group window since any earlier-only portion is zero. Again all windows containing that point are large, giving the required count.

With at least two groups and m≤n, put b=floor(hm/n). If b≤1, any start immediately following a latest exceptional start within distance h−1 suffices. When none exists, we handle b=1 separately below. For b≥2 each stretch contributes at least b−1, enough in total.

For m>n and h≥3, twice floor((h−1)m/n) suffices since this floor is at least ceil(m/n). For h=1 at least one ordinary position is large in all q passes. A digit of magnitude 2 suffices. Otherwise for every support position to be small, the next nonzero digit would have to agree in sign if ahead and disagree across the wrap (first tail digit dominates). This is impossible around a cycle, including singleton support.

For m>n and h=2 only b=2q+1 needs more than two stretches of one position. Every adjacent pair contains an auxiliary start then. Three groups suffice, so consider exactly two. Unless already done both following positions lack auxiliaries, hence both latest starts carry auxiliaries. If either starts on a unit, ordinary and auxiliary tails have opposite signs, so at least one reading there is large. Otherwise both patterns are 01 in magnitude. Any additional support position gives another large ordinary reading there unless it too is exceptional. For h=2 a further exceptional start on support must be a 12 pattern, making it the latest for its unit, excluded here. With just two support positions, smallness at each preceding zero requires opposite signs at successive units without wrap and equal signs across wrap, impossible. Here the tail order is taken from the unit, since the preceding digit vanishes and all nonleading signs reverse together for auxiliary views.

For m≤n and b=1 it suffices by monotonicity to take h=ceil(n/m). Suppose all readings small. No block starts with magnitude 2. A short block of length h−1 must be zero, since a nonempty such block would force the next block to start on a 2 to finish the pattern. Every nonempty full block therefore has block difference before applying channel signs ±1. In the ordinary view starting there, cancellation requires the next nonempty block to have the same sign without wrap and opposite sign across wrap, impossible. This uses the block sign convention directly, including for a singleton, whose tail is zero.

Take h=n−floor((k−1)n/m). Then floor(hm/n)≥m−k+1. Conversely a single unit change gives powers of three. For any schedule, averaging over the changed position gives m(t+1)/n channels with exponent ≤t on average, where t=floor((k−1)n/m). This exceeds k−1, so some position attains at least k, establishing sharpness and optimality. Costs here are m fixed readings, with no adaptation, and no charge for decoding.

## FOUR-002 · Recovery

Given e arbitrary known erasures and at most f arbitrary false reports on surviving channels, all other integer reports within integer T≥0 of truth, unique recovery for every permitted input holds iff

    e+2f < m and 2T < 3^floor((m−e−2f−1)n/m).

Indeed two explanations share at least m−e−2f good readings. Conversely choose a sharp pair, erase e of the largest differences and split the other disagreements between fault sets of size ≤f. On shared channels choose integer midpoints rounded down. The same construction with no shared channels handles e+2f≥m (0≤e≤m).

## Evidence and correction

Run from FOUR with PYTHONPATH=$PROJECT/samcalc4/SAMcalc and python3 -B on each named script. menu.txt records the installed menu. No retained operand was supplied for this family. The fixed-word native API supplies the readings and exact feasible counts. Python enumerates differences and aggregates order statistics across pairs, a universal optimization absent from the fixed-input recovery call. These direct API checks have no controller keys or declared controls. FOUR-045 gives the separate controller returns.

* explore.py → explore.log checks n=m=1…8. mixed.py → mixed.log checks n=1…6 and m=1…2n. Each difference in {−2,…,2}^n up to sign is realized by two valid words. Every minimum matched, with [] denoting no exceptions.
* boundary.py → boundary.log retains all ten recover_word returns at adjacent tolerances in five configurations. For n=6,m=13,e=f=2 the sharp distance is 9. T=4 gives one feasible word and T=5 gives two.
* FOUR-003 correction. The first board sketch wrongly excluded all overlapping patterns. For n=m=5,h=3, difference (−2,−2,0,0,−1) gives readings (−107,−161,1,3,−153). Starts 2 and 3 both give small nonempty windows, sharing the unit at 4. Two unverified draft examples (0,1,2,1) and (0,1,2,2) were discarded because the first start is large. The grouping argument above only needs different units to be disjoint.

## FOUR-004 · Which sign designs work?

For m≤n, **all** ranks achieve the optimal worst-case distances iff starts are balanced and the following sign test passes. This turns a search over word pairs into a test on pairs and triples of blocks. Balanced means every h consecutive positions have floor or ceiling of hm/n starts. Necessity follows by single-digit changes, which require at least floor(hm/n) starts per interval (use k=m−floor(hm/n)+1 when the floor is positive), then take complements. In particular starts are distinct and gaps are floor or ceiling of n/m, by testing intervals of those lengths.

Partition from each start up to but excluding the next. Set H=ceil(n/m). Only full blocks of length H participate in the test. Let A[i,l] be the fixed digit sign used at position l by row i. All positions in full block j are eligible except possibly its first. When the previous block p is short, the first is eligible iff A[p,l]A[j,l] agrees at the first two positions of j.

1. For distinct full blocks i,j, require A[i,l]A[j,l] constant over eligible l of j. Call it Cij.
2. Require Cij Cji = −1 and Cij Cjk Cki = +1 for cyclically ordered distinct full blocks i,j,k.

To derive this, the preceding counting argument for m≤n uses signs only when all starts are small at h=H. In that case short blocks vanish as before. Each active full block j has a leading unit at some l, with row-j sign included giving u_j=±1. Every later digit of that block has signed value −2u_j. If l is the first and the previous block short, its spilled unit in row p must be cancelled by a tail starting with the next digit of magnitude 2. This is exactly the eligibility condition. All other short rows have zero prefix.

With at least two active blocks, smallness at active i requires

    u_i = −A[i,l]A[j,l] u_j

where j is the next active block and l its leading position. The first nonzero tail digit dominates. Conversely these equations suffice by constructing the indicated digits and taking zero elsewhere. A singleton has no cancelling tail. On any active cycle the multiplier product must therefore be −1 to exclude a collision below threshold. Two-block cycles with independently variable eligible positions force constancy and antisymmetry. Three force the triple test. Conversely, ordering full blocks and setting g_1=1, g_j=−C1j gives Cij=−g_i g_j for i<j via the triples, and the opposite for i>j. The cycle product of −Cij is then −1 because just one edge wraps. For n=m this says SAMcalc's ordinary signs are forced up to row and column sign changes.

## FOUR-005 · How often does a random sign design work?

For fixed balanced starts let F count full blocks and S count short-to-full boundaries. Under independent fair signs the exact fraction is

    2^((F−1)(1−FH)) ((1+2^(F−1))/2)^S.

Normalize each digit column by its own block's sign. Other entries remain independent fair signs. Each of S eligibility coins uses a separate short row and is independent of the full-row constraints. With x exclusions, (F−1)(FH−x) independent signs must realize one of 2^(F−1) distinct gauge patterns. Average over x binomial(S,1/2). For n=m this gives 2^(-(n−1)^2).

## FOUR-006 · Failed join and retest

The initial rule excluded every spilled position. signs_initial.py and signs_initial.log preserve the first discrepancy at n=5,m=3. A short row can cancel its spilled unit using the next digit, leading to the eligibility condition. signs.py and signs.log independently enumerate all normalized sign matrices (first column positive by row symmetry) and all nonzero differences up to sign, for 1≤m≤n≤6 with m(n−1)≤16. The native signed_readings API fixes signs, so this independent check implements arbitrary signs explicitly. Both the corrected predicate at H and the count agree throughout, including 768 of 4096 at (5,3). Use the results of FOUR-004 for design selection and FOUR-002 for the resulting guarantee.

## FOUR-007 · Redundant sign designs (m>n)

The remaining classification has a different form. Require balanced starts as before. Put q=floor(m/n). Then test only the following.

* FOUR-007a. On any cyclically ordered subset of at least two positions with signs u_i=±1, give the edge i→j cost equal to the number of rows starting at i with A[row,i]u_i=A[row,j]u_j. Require minimum total cycle cost ≥q (empty minimum infinite). This is exactly h=1. Any magnitude 2 gives q large readings automatically and a singleton gives at least q. Otherwise the first nonzero tail digit decides whether a leading unit is reinforced. Compute by fixing the first vertex with positive sign, taking shortest paths in increasing index order with both signs, then closing to the first vertex. With pair costs precomputed in O(mn) sign operations the paths take O(n³) integer additions and comparisons and O(n²) storage.
* FOUR-007b. If 2(m mod n)≥n, check every difference supported on two disjoint cyclic adjacent pairs with magnitudes 01 or 12 on each, signs arbitrary. Require ≥2q+1 large readings at h=2. This is O(n²) candidates with bounded support, costing O(mn²) signed power additions and comparisons after tabulating powers up to n digits in base 3. This is a feasible validation algorithm.

Necessity follows from the rank bounds. For sufficiency the grouping argument already covers h≥3 and h=2 except when exactly two groups supply just q readings each at their following positions. In a failure every other position has all readings small. Any other support position must thus be exceptional and begin with a unit followed by a 2. It is automatically latest in its group. Hence support lies in the two latest windows, precisely the second test.

## FOUR-008 · The second test matters

n=4, m=6, starts 0,0,1,2,2,3 with sign rows +−−+, +++−, ++++, +++−, ++−−, ++−− pass the cycle test. Difference (0,1,0,1) gives absolute readings 8,8,30,8,8,24. Only two reach 9 where three are needed. Thus optimizing the largest separation alone can lose a lower rank.

Independent check redundant.py → redundant.log compares the shortest cycle and two-pair predicate against direct enumeration of all differences for n=2…5, n<m≤2n+1, starts floor(in/m). First column normalized positive. Exhaustive matrices when (n−1)m≤14, otherwise 200 seeded draws per size, seed 122. Columns count pass both, fail only second screen, fail only first, fail both. At (4,6) counts are 19,3,145,33. Python implements arbitrary signs because native signs are fixed.

## FOUR-009 · Direct recovery by composing monotone maps

For no erasures or faults and integer tolerance 2T < 3^(n−ceil(n/m)), a histogram is unnecessary for finding the unique compatible word or determining inconsistency. The following algorithm takes O(n + m + d log d) arithmetic operations for d=min(m,n), counting integer products and floor divisions as single operations on O(n)-bit values for reports of O(n) bits. It makes no preprocessing assumption. For m>n use the first ordinary pass for construction and all reports for verification.

Write N=3^n, M=(N−1)/2, D=N−1. At block i with radix B let P=N/B and v be its balanced value. Let X_i be the rotated word with previously passed blocks negated. It starts at the original integer and ends at its negative. Writing X_i=P v+t gives

    R_i=P v−t,     X_next=B t−v,     B R_i+X_next=D v.

Thus given x=X_next, an integer report y determines v by rounding (B y+x)/D to nearest and clamping to [−floor(B/2),floor(B/2)]. Indeed 2BT≤N−B<D. Invert by

    F_i(x)=floor((x+(N+1)v)/B).

At the true input this is exact. On all integers in [−M,M] the map is nondecreasing into that interval by the clamp and floor. With ties rounded up, the rounded value jumps at most once since the domain has span D.

Compose in order F_0∘…∘F_(d−1). Represent each piece as floor((x+c)/R). Composing outside floor((z+a)/L) with inside floor((x+c)/R) gives floor((x+c+R a)/(LR)). Each outside breakpoint z=b pulls back to x=Rb−c within the inner piece, or is crossed at an inner jump. Monotonicity permits one merge scan, with total cuts at most the sum of the two cut counts. Balanced recursion gives O(d log d) operations, linear live storage. On each final piece a solution F(x)=−x requires x=−floor(c/(N+1)), checked for membership and equality. There is at most one by monotonicity. Verify −x by extracting v=floor((X_i+floor(P/2))/P), computing ordinary 2Pv−X_i and auxiliary X_i, then advancing X_next=B X_i−(N+1)v. This also rejects artificial fixed points from clamping or flooring. Every compatible word supplies a fixed point, so rejection decides infeasibility.

## FOUR-010 · Decoder checks

direct_native.py → direct_native.log checks the candidate through native signed_readings. direct.py → direct.log replaces the final quadratic rotation loop by the linear recurrence, retaining native _parameters, pow3 and int_to_trits. The new operation is a direct inversion within the unique radius. Native recover_word uses a histogram and nearest path (lines 4924, 5163, 5192). Both scripts use seed 122, all words through width five, all m=1…2n and three noise patterns at maximal T (both constant extrema and random errors), 9,846 cases total. They also compare with recover_word on 300 random reports. Single measured decode calls for n=m=1024 on identical input took 0.157 s with native final rotations and 0.00489 s with the recurrence, excluding input generation. These are timings of the two verification variants. Neither timing includes a native histogram.

## FOUR-015 · Counting ordered pairs by parity

Count distinct ordered words that can share some reports at the maximal local widths of FOUR-012. In each group let C=B/L be the original block radix. The numbers p,r of realizations **per fixed sign of u** for positive and negative transitions are

| views | p | r |
|---|---:|---:|
| ordinary | C−1 | C(L−1) |
| auxiliary | 0 | B−1 |
| both | 0 | C(L−1) |

For ordinary + the leading block difference is a unit and skipped difference maximal. Ordinary − fixes the leading difference to zero and skipped difference to a unit. Auxiliary alone just needs a group unit. Inactive groups have B realizations. With two or more active groups odd parity allows exactly two choices of initial sign, the rest fixed. Thus

    Z = ∏(B+p+r) − ∏(B+p−r) − 2N Σ r/B.

The subtraction excludes singleton negative groups. weighted.py → weighted.log checks this against native readings on the 677 masks of FOUR-014. Initial unweighted.py → unweighted.log omitted the multiplicity ∏(3−|d_i|) of digit differences. It counted two signed differences at (n,mask)=(2,5) instead of eight ordered pairs. This is a test harness correction.

## FOUR-016 · A change at four sensors

Retain d≥2 ordinary starts in the original n-channel pass, with gaps g summing to n. Here B=3^g, C=3. Placement varies, each gap has its own maximal local width. Count Z, with arbitrary integer band centers, as above.

    Z = ∏(2B−1) − 5^d − 2N Σ(1−3/B).

Call gaps balanced if they differ by at most one, concentrated if all but one equal 1. Order is immaterial. The exact extrema are

| d | minimum Z | maximum Z |
|---|---|---|
| 2 or 3 | balanced | concentrated |
| 4 | two ones and a balanced split of n−2 | concentrated through n=7, balanced thereafter |
| ≥5 | concentrated | balanced |

For two selected radices A,B fix AB and all others. The coefficient of A+B is

    2 ∏other B_j · (3 − ∏other (2−1/B_j)).

Balancing lowers A+B. The coefficient is positive at d≤3 and negative at d≥5 because (5/3)^3>3. At d=4 it is positive exactly when both other gaps are ones. To minimize, while three or more gaps exceed one, concentrate any two of them into one gap and a unit, decreasing Z. Then balance the two available gaps. To maximize, with two or more nonunit gaps and n≥7 one can balance toward the globally balanced pattern by always choosing a longest and shortest gap, leaving a nonunit among the others. With n=6 two nonunits are already balanced. Compare this candidate to the concentrated one. At n=6,7,8 balanced minus concentrated is −48, −96, +864. Thereafter compare (Z+625)/N. For balanced gaps this expression increases with each radix from 9 upward, since the product of the other three (2−1/B_j) exceeds 6. For concentrated gaps it is 2(5/3)^3−2+(6−125/27)/3^(n−3), decreasing. The smallest cases n=4,5 have one gap multiset each. placement.py → placement.log checks extremal multisets at every 2≤d≤n≤17.

## FOUR-017 · Counting pairs versus actual ambiguity

Assume a uniform word and independent uniform integer errors in [−(P_i−1)/2,(P_i−1)/2] per retained ordinary reading. Given the reports, call the result ambiguous if a second compatible word exists. Each distinct ordered compatible pair shares exactly ∏(P_i−|ΔR_i|) integer report vectors. Since FOUR-011 excludes three, summing these products and dividing by N∏P_i gives the exact probability. The denominator N^d is independent of placement at fixed d,n. An active factor equals |t_i| and an inactive one P_i−|t_i|, so risk.py can enumerate only the three choices inactive, +, − per group with the multiplicities in FOUR-015.

At d=2, radices A,B, one group must be negative, one positive. The absolute tail of each is the other group's absolute difference. Hence

    Z=4(A+B−6),
    Pr(ambiguity)=4[(A−3)(2B/3−1)+(B−3)(2A/3−1)]/N²
                 =4[4N/3−3(A+B)+6]/N².

Thus the extremizers **reverse**. At n=6, (1,5) gives 960 pairs and probability 320/177147, (3,3) gives 192 pairs and 1088/177147. Even gap order can matter for risk. (1,1,2,2) and (1,2,1,2) both give 4656 pairs but respective probability numerators 1075308080 and 1076670992 over 94143178827. risk_check.py → risk_check.log independently sums the native reading overlaps for all 62 ordered compositions through n=6 starting at n=2. The task varies gap-dependent widths together with placement, so the reversal concerns that noise model.

## FOUR-018 · Exact noise risk in polynomial time

The sum in FOUR-017 seems to need exponentially many patterns. It suffices to propagate d+1 polynomials and retain their diagonal coefficients. The reason is that every contributing cycle has the **same slope**, while its offset and overlap product vary.

Use differences throughout. Orient each coordinate X_i by the sign σ_i of its first nonzero group, continuing antiperiodically. Write y_i=σ_i X_i/(N+1), a=|u_i|, e=σ_i σ_next. For inactive, positive and negative groups respectively the triples (a,e,multiplicity) are

    (0,+1,B),   (2B/3−1,+1,2),   (1,−1,B−3).

Then y_i=F(y_next)=(a+e y_next)/B. Since X_next=B t−u, the overlap h as a function of y=y_next is

    h(y) = (N−(N+1)y)/B       inactive,
           ((N+1)y+e a)/B      active.

Indeed the nonzero tail points in the next orientation, and for a singleton negative group the active factor vanishes. With odd negative parity the normalized y closes periodically.

Starting with f(y)=y^k for k=0,…,d, advance in gap order by summing multiplicity times h(y) f(F(y)), retaining even and odd parity separately and toggling on a negative group. After d steps take the odd part. Each contributing branch now acts as

    W(y) f(b−y/N)

for some b and polynomial W of degree ≤d including all multiplicities. Its desired value is W(b/(1+1/N)). Let T_k denote the coefficient of y^k for initial monomial k, summed over odd branches. Expanding the binomial gives

    T_k = Σ_{j≤k} binom(k,j)(−1/N)^(k−j) U_j,
    U_j = Σ_branches [y^j]W(y) b^j
        = Σ_{k≤j} binom(j,k) N^(k−j) T_k.

Hence the probability is 2 Σ_j U_j (N/(N+1))^j / N^d. The 2 restores the two orientations. This is a finite identity, requiring no limiting trace or approximation. More generally this diagonal inversion applies to any finite weighted affine family of common slope λ≠1 and polynomial weights of bounded degree, substituting λ for −1/N in the triangular transform and evaluating at b/(1−λ).

trace_risk.py scales each step by B^(2d+1), since degrees never exceed 2d. It uses O(d⁴) arithmetic operations and O(d²) live integers of O(nd) bits (precompute binomials and powers within the same bound). This computes one fixed schedule, without optimizing over schedules. Python implements the weighted affine operator because the supplied native histogram counts words at given observations, not products of pairwise overlaps over all observations. trace_risk.log matches risk.py on all 511 compositions through n=9 and retains exact fractions, including risk approximately 1.2971903709767935·10^−19 at gaps (1,2,3) repeated ten times. The final division by the common denominator before normalization was checked exact.

## FOUR-019 · Balancing noise risk for all widths, d=3…7

For every n with d=3,4,5,6,7 ordinary surviving starts, **concentrating all missing positions together minimizes ambiguity probability** under FOUR-017. Every maximum has gaps differing by at most one. The argument is an exact finite polynomial certificate with unbounded gap lengths.

Write x_i=B_i/3. Expand the numerator N^d Pr(ambiguity) using FOUR-017. It is polynomial: for each signed pattern take t_i with its prescribed orientation (sign of next active difference, with wrap negation). Each tail is the mixed-base value of all groups after the current one, wrapping through its predecessors. For x_i≥1 integer its sign follows by dominance even at interpolation points outside powers of three, since group magnitudes are 0, 1 or 2x_i−1, less than 3x_i. Zero-weight negative patterns at x_i=1 contribute zero.

Degree in each x_i is at most d−1. The local overlap is independent of x_i. Each other overlap is at most linear in x_i. A positive group has constant multiplicity. For a negative or inactive group the multiplicity is linear, but the preceding active group's tail is independent of x_i: all intervening digits vanish and the current digit is constant. Thus a tensor grid on 1,…,d suffices.

Take any two gaps differing by at least two, x_0≥9x_i. Substitute x_i=1+v, x_0=9x_i+3u and all remaining x_j=1+w_j. Form the difference new minus old when replacing (x_0,x_i) by (x_0/3,3x_i), preserving N. Every coefficient is nonnegative, with strictly positive constant, for every distinct offset i at these d. Thus each balancing step strictly increases risk. Conversely if two gaps exceed one, transfer a unit from the smaller to the larger to strictly decrease risk. Iteration yields the stated extrema.

Certificates: symbolic.py → symbolic.log and smoothing.py → smoothing.log expand d=3,4 directly. grid.py 3 4 5 → grid.log and grid.py 6 7 → grid_more.log use integer Lagrange interpolation, scaling by ((d−1)!)^d before exact division. For exponents a,b of x_0,x_i, the difference factor is (3^b−3^a)(3x_i+u)^a x_i^b; binomial shifting the other variables finishes the certificate. Offset indexing runs in reverse tensor order in grid.py. Independent full polynomial equality checked at d=3,4. grid_initial.py and grid_initial.log preserve the erroneous reversed comparison; grid_second.py and grid_second.log preserve the subsequent tensor-stride error, fixed by reducing the low index modulo its stride. SAMcalc 4.0.0 supplied the reading checks, with the multivariate gap expansion and coefficient shifts implemented separately because the packed polynomial operations address univariate coefficients.

## FOUR-020 · Order matters even at a balanced maximum

Let short gaps have length h=floor(n/d), long ones h+1, r=n mod d. For r=0,1,d−1 there is one cyclic order. Otherwise, among balanced gaps:

* d=4, r=2. Alternate at h=1, put the long gaps together for every h≥2.
* d=5, r=2 or 3. Separate the minority pair at h=1,2,3. Put it together for every h≥4. This changes the answer at n=22 and 23.
* d=6, r=2,3,4. Space the minority evenly (alternate at r=3).
* d=7, r=2…5. Separate minority positions as evenly as possible. For d=8,9 this same rule was verified among balanced layouts only (order.py 8 9 → order_more.log). Global smoothing beyond d=7 remains open.

To verify all widths, set x=3^(h−1). Each x_i is x or 3x. For each r compare all cyclic representatives by a univariate polynomial of degree ≤d(d−1). order.py 4 5 6 7 → order.log visits x=1,3,… until the winning polynomial minus each rival has positive constant and nonnegative coefficients after translating by x. This certifies the entire remaining ray. It uses Newton forward differences at consecutive integers, scaled by the degree factorial. Log columns are d,r,h−1, pattern, number of necklaces, current ties, and whether the ray certificate succeeded. False records certify only the individual point. For d=4 alternation.py → alternation.log also gives alternating minus adjacent coefficients about x=1; the difference goes from 4088736 there to −289390462560 at x=3 with a single sign variation.

## FOUR-021 · Reconstructing sensor order from ambiguity

Retain exactly three ordinary starts, n known. Under the uniform noise model of FOUR-017 let F=N³ Pr(ambiguity), an integer, and write f(x,y,z)=F in gap order with x=3^(a−1), y=3^(b−1), z=3^(c−1). Then

    f(x,y,z)−f(x,z,y)=72(y−x)(z−x)(z−y).

Indeed the antisymmetric difference has degree at most two per variable and is divisible by the Vandermonde product. The coefficient of yz² is −180−(−252)=72 by symbolic.log. Thus order is resolved whenever all three gaps differ; with repetition the two orders agree up to rotation. The two layouts (1,2,3) and (1,3,2) both have Z=2112, yet their probabilities are 1070096/129140163 and 1067792/129140163.

A first method recovers the multiset from Z: (Z+126)/2−N=Σ(3^a+3^(n−a)). Unless all gaps are equal, no exponent occurs three times, since two different gaps cannot sum to n and the middle exponent can only be doubled by one gap. The ternary digit sum is six, or two for all equal after carrying. With a≤b≤c the two smallest exponents including repetitions are a,b since n−c=a+b. The last gap follows from n. invert3.py → invert3.log checks all 6544 necklaces for n=3…50.

## FOUR-022 · One probability is enough

In fact the exact probability by itself recovers the complete oriented cycle. Write a≤b≤c for the sorted gaps, x≤y≤z as above. Then

    a=min(floor(n/3), v₃(F−126)),

taking v₃(0)=∞. From symbolic.log the polynomial (f−126)/3 reduces modulo 3 to −x−y−z+xy+yz+zx. If a=1 and one or two gaps have this length the residue is −1. For a>1 divide by 3^(a−1) before reducing. Higher degree terms vanish and the residue is minus the multiplicity of the smallest gap. When all equal the cap gives the correct answer as the valuation is at least a.

Fix a and increase b up to floor((n−a)/2). Even the **smaller** probability at the next b exceeds the **larger** one at the current b. By FOUR-021 it suffices to check

    f(x,z/3,3y) − f(x,y,z) > 0  when z≥9y≥9x≥9.

Substitute x=1+u, y=x+v, z=9y+3w for nonnegative u,v,w. chirality.py → chirality.log expands 37 nonzero coefficients, smallest 23112, constant 138096. Binary search for the first b whose upper endpoint reaches F. Compare the two orders to recover orientation. risk_inverse.py → risk_inverse.log checks the single-probability decoder on the same 6544 cycles. After the valuation this uses O(log n) evaluations of a fixed polynomial with O(n)-bit input and output. The statistic here is exact, with known n and known noise law. Estimating it from sampled reports is a separate question.

## FOUR-023 · Sharp precision for reconstructing a three-sensor layout

The valuation method has a robust replacement. For n≥6 the minimum separation between ambiguity probabilities of distinct oriented three-gap layouts modulo rotation is exactly

    δ_n = (256/27)/N²   if 3 divides n,
          (3328/81)/N²  otherwise.

Moreover the probability intervals for distinct sorted triples are in lexicographic order and separated by more than 42/N². Thus binary search first on a then b, using the monotone interval endpoints, followed by comparing the neighboring candidate risks, decodes with absolute error strictly below δ_n/2. Equivalently binary search the ordered list (a,b,orientation) for the two values bracketing the measurement. The midpoint between a closest pair prevents any better uniform guarantee for adversarial real errors. For n=5 the only spacing is 138096/N³, and n=3,4 have a single layout.

To prove the interval claim, quantitative.py → quantitative.log subtracts 42N=1134xyz from the following larger-minus-smaller F differences. The same-a comparison of FOUR-022 retains 37 positive coefficients including constant 127890. For neighboring minimum gaps a and a+1 the old maximum has balanced remaining gaps, and the new minimum repeats a+1 by FOUR-022. Since a+1 is feasible, yz≥27x². All endpoint comparisons therefore reduce to either

    f(3x,3x,9xt²) − f(x,9xt,9xt), or
    f(3x,3x,3xt²) − f(x,3xt,9xt)

with x,t≥1. Subtracting 42N and expanding about x=t=1 gives 30 positive coefficients each, constants 15563298 and 1570998. Hence no different multisets are closer.

For distinct gaps put r=y/x, s=z/y. FOUR-021 gives the orientation difference in F divided by N as (8/3)(r−1)(s−1)(1−1/(rs)), strictly increasing in both arguments. The minimum r=s=3 is feasible exactly at n divisible by three. Otherwise one ratio is at least 9, and (3,9) or (9,3) attains the bound according to n mod 3. separation.py → separation.log verifies the closest pairs through n=64.

## FOUR-024 · Cost of observing only ambiguity

Suppose each independent experiment yields just the bit “two words fit”, with the hidden fixed layout, uniform source and independent noise law of FOUR-017. The minimum number of such observations needed for success probability ≥2/3 on **every** three-start layout at known n≥6 is Θ(N³). This cost concerns one-bit observations only.

Indeed every risk p satisfies 1/N ≤ p ≤ 60/N. The minimum numerator is f(1,1,z)=2196z²−2328z+132 for z=N/27 by FOUR-019. For the upper bound each monomial is at most (xyz)² and the sum of absolute coefficients is 43200 (symbolic.log). With 10N³ trials the variance of the empirical mean is ≤6/N⁴, giving error probability ≤24/(256/27)²<1/3 by the second moment and FOUR-023.

Conversely take a closest pair p,q and m≤N³/20000 trials. The likelihood ratio L of the q law relative to p has

    E_p[(L−1)²] = (1+(p−q)²/(p(1−p)))^m − 1
                 ≤ exp(2·42²/20000)−1 < 4/9.

The equality follows by multiplying the single-bit second moments. The maximum probability difference on any decision event is at most half the square root by centering L−1 and Cauchy–Schwarz. This is below 1/3, incompatible with success ≥2/3 on both layouts. Exact aggregate access and noisy sampling therefore have distinct costs.

robust.py → robust.log tests both perturbations ±0.49999δ_n at every three-gap necklace through n=22 starting at n=6. It searches by upper endpoints and compares the selected sorted block with its predecessor, including both orientations.

## FOUR-025 · Four sensors, one exact probability, any width

For known n and **four** retained ordinary starts under FOUR-017, exact ambiguity probability uniquely identifies the oriented cyclic layout up to rotation. A finite search over positive compositions of n into four parts, retaining one representative per rotation, is a decoder. It uses O(n³) evaluations of a fixed polynomial. The following finite noncollision argument extends to unbounded n.

Compare the integer numerators F=N⁴Pr(ambiguity) of two candidates. Encode each gap by its rank among the distinct lengths of both candidates taken together. If there are r distinct lengths, their x values in increasing order are

    z_0, 3 z_0 z_1, …, 3^(r−1) z_0 … z_(r−1),

where each z_i is an arbitrary nonnegative power of 3. Each rank pattern thus supplies a polynomial difference P. If the two sorted rank multisets differ, omit componentwise comparable pairs because strict domination changes total width. For each remaining pair compare all cyclic orders. When rank multisets coincide, compare all distinct cyclic representatives. This covers all equal-width pairs. The calculation can safely include assignments of the z variables that would give different widths.

Here is the nonvanishing algorithm in four_tree.py. Factor out coordinatewise minimum powers. A single remaining nonzero monomial cannot vanish. When a constant remains and has strictly smaller ternary valuation than all other coefficients, the sum cannot vanish. Otherwise split a competing variable z_i into 1 or 3 times a new power. When no constant remains split two variables according to z_i≥z_j or z_j>z_i. Substitute respectively z_i=z_j u or z_j=3z_i u. All substitutions are exhaustive in powers of three. Collect like terms. A successful tree has only nonvanishing leaves; no general termination assumption is required.

* four_order.py → four_order.log first tried coefficientwise real comparisons. This separates each chiral order from its reversal, but mixed signs in other comparisons leave cases undecided. four_tree.py → four_tree.log closes all 25 common-multiset comparisons in 125 nodes, maximum depth 12.
* universal4.py → universal4.log covers the other 7925 comparisons in 10569 nodes, maximum depth 24. Both use the FOUR-019 direct polynomial expansion. No numerical tolerance was used.
* collisions.py → collisions.log supplies independent finite enumeration by FOUR-017. There were no collisions in 37312 layouts at d=4 through n=45, 10630 at d=5 through n=25, or 6486 at d=6 through n=20. Comparisons are within each fixed n,d.

## FOUR-026 · Five sensors with known gap multiset

The same method distinguishes every cyclic order of any given multiset of five gaps at every width. five.py → five.log builds poly5.txt via grid.py (degree at most four per variable, 1070 nonzero terms). All 605 comparisons terminate with nonvanishing leaves in 5603 nodes, maximum depth 18. The layout enumeration in FOUR-025 is an independent finite check.

## FOUR-027 · Five sensors, one exact probability, unknown gaps

The probability alone resolves every five-sensor oriented layout at known n. Continue FOUR-026 with all 1,113,227 comparisons of different interleaved gap multisets. All separate. This gives an O(n⁴) search by positive compositions for fixed d=5.

The following stages reproduce the certificate. The additional operations are multivariate coefficient handling and valuation trees, outside the univariate SAMcalc operations. Commands use the earlier PYTHONPATH, python3 -B and local files. Keep assertions enabled.

1. five.py builds poly5.txt and enumerates the 7168 incomparable rank multiset pairs. filter5.py → filter5.log compares their cyclic representatives. Drop the identical constant, divide by z_0 shared by all nonconstant monomials, then retain coefficients modulo 3^8. The exponent contributed by rank j is j per occurrence, so terms using ranks ≥8 can be omitted. This stage uses only splitting into 1 versus 3 times a variable, with no further monomial division. Its success requires a unique least valuation at the constant, strictly below 8. Unresolved cases pass to survivors5.txt (171714 rows).
2. Compile g++ -std=c++17 -O3 exact5.cpp -o exact5 and run ./exact5 survivors5.txt leftover5.txt > exact5.log. This implements the full tree of FOUR-025. A coefficient known divisible by 3^31 may be tracked only by a marker on its monomial. It remains divisible after all substitutions, and the marker participates in exponent minima so no omitted term obstructs the division. Markers never certify nonzero by themselves. Checked coefficient overflow and computational cutoffs pass the case to exact Python arithmetic. For this workload 2772608 visited nodes, maximum depth 40, with just two unresolved rows.
3. python3 -B finish5.py leftover5.txt > final5.log. The unresolved pairs 06321 versus 01425 and 01524 close by full integer trees, 3080 nodes total and maximum depth 30. finish5.py uses base 32 exponent packing before substitution, with exponent ≤20. final5.err is empty.

Performance diagnostics are separate from the derivation. sample5.txt is the first 1000 survivors. finish5.py sample5.txt → sample5.log and the compiled check → ctest.log, leftover.txt agree on 16312 nodes, depth 18. fast5.py sample5.txt left_sample.txt → fast_sample.log is a conservative alternative using approximate exponent minima for excluded terms; it left 244 cases, superseded by exact5.cpp for this step.

## FOUR-028 · Recovering lengths without orientations

For d=3,4,5,6 and known n, Z alone determines the gap multiset at every width. In FOUR-016 expand the product by subsets. Drop the constant terms and the terms common by N. Each nonempty proper subset of size s gives its radix product with coefficient

    2^s(−1)^(d−s) + 6·1_{s=d−1}.

Now perform FOUR-025 rank comparisons using sorted multisets only. count_tree.py 3 4 → count_tree.log and count_tree.py 5 6 → count_tree_more.log return zero unresolved in respectively 40,568,7168,86048 comparisons, depths 0,11,13,18. At d=2 use Z directly from FOUR-017. Z is symmetric and therefore cannot select order. The extra probability statistic of FOUR-017 retains orientation information.

## FOUR-029 · Formal two-word bound

LM-10 accepted Narrow.lean (Narrow.log). For both ordinary and auxiliary observations one may choose an integer q and signed report t so that

    N q − x = B t + u(q),     B X = x+(N+1)u(q).

Ordinary uses q=w, t=R and the skipped-part sign flip. Auxiliary uses q=−u, t=−A and u(q)=−q. Extend the balanced flip by identity outside its balanced domain to obtain an injective integer map. Narrow122.admit places the first expression inside [L,L+N) from band span <N/B and the digit bound, with L=B·lo−(B−1)/2. Narrow122.noThree then excludes any three strictly increasing integers satisfying the sequence of these views and reflected closure. The theorem handles arbitrary finite lists of normalized views. The derivation from native digit signs and uniqueness of balanced expansion are supplied in the text. Both axiom checks report [propext, Classical.choice, Quot.sound].

## FOUR-030 · Six sensors, two numbers

With six ordinary surviving starts and known n, **Z and the exact ambiguity probability jointly recover the full oriented mask up to rotation** at every width. FOUR-028 determines the multiset. Given its lengths, all cyclic orders have distinct probabilities. In particular reversing a chiral layout changes risk. This holds also for binary gap patterns, where some fixed common-threshold pair tests from THREE give identical answers for a pattern and its mirror. The measurements differ in the use of local widths and report-overlap weighting.

six.py → six.log generates poly6.txt via grid.py and pairs6.txt from all 32 sorted multiplicity patterns. For every pair of different cyclic representatives within one pattern run the FOUR-027 tree using six variables. Compile with g++ -std=c++17 -O3 exact6.cpp -o exact6 and likewise for retry6.cpp. ./exact6 pairs6.txt leftover6.txt → exact6.log examined 19792 comparisons and routed 23 to a larger tree allowance. ./retry6 leftover6.txt retry6left.txt → retry6.log resolved all 23 in 82407 nodes, maximum depth 37. The retry output list is empty. Whether just the risk alone always resolves different six-gap multisets remains open here.

## FOUR-031 · Any number of labeled sensors

Reserve positions 0,…,4 of a known n-cycle, n≥7. Place k labeled sensors injectively at unknown positions from 5 through n−1, 1≤k≤n−6, leaving at least one spare. A query activates the known references 0,1,3 and **one or two** chosen labels. It returns the single exact probability of FOUR-017, using the gaps of this active set. Thus the answers are exact summaries of the noise experiment. Computing or sampling a probability has a separate cost.

FOUR-025 and 027 decode the four- or five-point necklace. It has a unique translation respecting the reference positions and reservations. Indeed P={0,1,3} intersects every nontrivial translate in at most one point since its six directed differences are distinct. If two translations fit, two copies of P must fit in ≤5 sites, meeting exactly once. The shift up to sign is 1,2 or 3. In one translation the positive shift gives P+t, containing 2 for t=1,2 or 4 for t=3. Those are reserved empty. Thus one query returns the exact unordered positions of its selected labels. Equivalently precompute the two lookup tables over subsets of the available positions, O(n²) fixed-size risk evaluations reusable across queries. labels.py → labels.log checks table injectivity for n=7…31 and seeded labeled recovery at every k in range.

A second implementation reserves only four sites 0,1,4,6 for n≥13. All twelve directed differences are distinct, so two translated copies cannot fit in six sites. Use FOUR-030 with both Z and risk for a pair query. The following cost statements count activations in the first model.

## FOUR-032 · Exact nonadaptive cost

For k labels as above allow f arbitrary false replies and e flagged erasures. Count one activation per requested subset, with fixed choices, arbitrary repeated queries and zero-error recovery required. Put r=2f+e+1. The minimum number of activations is

| case | number |
|---|---:|
| k=1 | r |
| k=2 | ceil(3r/2) |
| k≥3, r=1 | ceil(2k/3) |
| k≥3, r≥2 | ceil(kr/2) |

Form one binary incidence column per label, and include the all-zero column for vacant positions. All column distances must be at least r: moving one sensor to an empty position or swapping two labels changes exactly the replies where those columns differ. Two strings closer than r can be confused by erasures and splitting remaining disagreements. Conversely each possible position gives an observed membership column, with ≤f changes and ≤e erasures. Decode each to the unique nearby column. Malformed replies may be decoded as arbitrary sets. The criterion is exact.

For two labels sum the three required distances, with contribution two per row. Use singleton, other singleton and pair repetitions floor(r/2),ceil(r/2),ceil(r/2). For r=1 there can be at most one weight-one column per row. If there are q rows then 2q≥2k−q. Group labels in triples and query (a,b),(b,c), with a singleton for one remaining label or pair and singleton for two. This bound also holds adaptively on any truthful path by the same move/swap argument.

Otherwise all weights ≥r give 2q≥kr. Repeat a cycle floor(r/2) times. For odd r add opposite matching edges at even k. At odd k traverse the cycle of step floor(k/2), covering consecutive pairs and connecting the last vertex back to the first. For k≥4 added edges are non-neighbors, so edge multiplicity is at most floor(r/2) and column distance at least r. For k=3 the extra edges have a shared endpoint of degree r+1, giving distance r even across either reinforced edge. protected.py → protected.log checks all k≤100, r≤40.

## FOUR-033 · Exact adaptive cost

For f≥1 and k≥f+2, the minimum worst-case number with feedback is

    ceil(k(f+1)/2) + f + e.

The adversary may first erase e answers. Follow a true layout until one query before the first term. Some label has been queried at most f times. Moving it to a vacant site gives an alternative needing at most f lies so far. Follow this alternative for f more answers, now needing at most f lies under the original layout as well. Both remain feasible, so at least one further query is needed.

For the upper bound repeat erased queries immediately. First ask a connected simple graph of minimum degree r=f+1 with ceil(kr/2) edges. Use all cyclic distances 1 through floor(r/2) and, for odd r, the opposite edge cover of FOUR-032. List all injective assignments agreeing except for ≤f replies. This minimization counts activations and allows exhaustive computation. Any two candidates have graph reply distance ≤2f.

For k≥4, two changed labels without an exact swap cost at least 2r−1. Three changed labels cost at least 3r−3−1 (at most one internal swap preserves a reply). For f=1 the graph is a cycle with no triangle, so improve this last bound by one. Both exceed 2f. With s≥4 changes, at least sr/2 incident edges, plus half the boundary size, minus at most floor(s/2) unchanged swap edges give a lower bound. It exceeds 2f except possibly s=k=4 with two disjoint swaps.

Consequently either candidates vary at a single label, or all candidates have the same positions and differ by swaps. Indeed a single move changes the occupied set, so any third candidate differing by a swap from one member of a single-move pair would have to be a single move from the other. Two moves between these same occupied sets must replace the same uniquely removed position, making such a swap impossible. Three pairwise single-move candidates can only vary one common label. For k>4 there are at most two candidates in the swap case. At k=4 the relative permutations, based at one candidate, are commuting involutions since each pairwise quotient is an involution or identity. If one is a transposition they preserve its pair and the complementary pair. Query one label from each pair to distinguish all. Otherwise the double swaps have distinct images of any fixed label.

For k=3,f=1 a swap plus a third move is possible. Any two correct edge replies determine the assignment by intersection, giving at most three candidates. If three distinct candidates occur, the three two-element sets intersect pairwise in singletons. A triangle would give the same assignment throughout. In a star, any one label takes three distinct possible positions, one from the center and two from distinct leaves. Thus a singleton separates them.

In all cases choose one query separating the feasible list and repeat f times. Since the graph already supplies distance ≥f+1 for distinct assignments (incidence distances ≥2r−2≥r), the combined distance on that list is ≥2f+1, sufficient. adaptive.py → adaptive.log checks the distance cases through k=7 with one spare, including small cliques at k=3,4. The first board sketch missed double swaps on four vertices. adaptive_initial.py → adaptive_initial.log then caught the k=3 swap-plus-move exception. The arguments here replace both shortcuts.

## FOUR-034 · Feedback at any fault budget for k≥5

The cost in FOUR-033 extends to **every** f≥1 for k≥5. It remains to treat r=f+1≥k. Write r=t(k−1)+h, 0≤h<k−1. Use t whole copies of the complete graph followed by the simple graph of FOUR-033 at degree h (empty for zero, minimum edge cover for one). The length is ceil(kr/2), the minimum degree at least r, and maximum edge multiplicity m=ceil(r/(k−1)) satisfies 3m≤r+1.

**Localization.** A pair of feasible assignments differs on at most two labels. Indeed s≥3 changes in a full graph alter at least

    choose(k,2) − choose(k−s,2) − floor(s/2) ≥ 2(k−1)

replies. The inequality follows by checking s=3 and s=k or k−1, since incrementing s adds at least k−s−2. For k≥6 it is strict. The remainder h≥2 contributes more than 2h−2 by FOUR-033; h=0 is immediate. At h=1 and k=5 a minimum edge cover made of one two-edge path and an isolated pair can preserve at most the swap of the isolated pair, so three or more changes alter at least one answer. This exceeds the available 2f errors between two candidates in every case.

In fact the **entire list** varies on at most two labels. Otherwise take two assignments differing at i,j, and a third differing outside those two. The third must agree with each on exactly one of i,j and change one outside label. Thus the three are changes of one distinct coordinate each from a common vector. The common vector is injective since every pair of its entries occurs together in one of the assignments. At each edge touching one changed label the three predictions force at least one error across the list. An edge touching two forces at least two since all three predictions there differ. Summing gives at least 3r errors against budget 3f.

**Allocating the last f queries.** A single varying label is immediate. For two labels i,j write c(U) for the first-stage errors of candidate U. A pair U,V needs at least

    w(U,V)=2f+1−c(U)−c(V)

additional separating answers. This is at most f because their initial distance is at least r. Let w_i,w_j,w_s be the maxima for changes only at i, only at j, and a swap respectively, with empty maximum zero. For a swap the initial distance is at least 2(r−m), so w_s≤2m−1 whenever present. All other double changes are separated by every one of the three query types.

We show w_i+w_j+w_s≤2f. If false all classes occur. Put h_i=f−w_i, h_j=f−w_j, so H=h_i+h_j≤2m−2. The pair realizing w_i agrees at j on position B. Its cost sum is r+h_i, of which at least r is forced by edges at i. Hence among j edges excluding i at most h_i/2 disagree with position B. Similarly at i at most h_j/2 external edges disagree with a position A.

If A=B, both witnesses realizing w_i must differ at i from A by injectivity. Their combined cost is at least 2(deg(i)−m)−h_j plus the actual i,j edge multiplicity, using the actual multiplicity in place of m in both terms. Thus H≥r−m>2m−2. If A≠B, one member of any swap pair differs from both reference positions, so its cost is at least 2(r−m)−H/2 ≥ 2r−3m+1 > f. Both contradictions establish the bound.

Use w_s singleton queries split so at most f−w_j are on i and at most f−w_i on j. Use the remaining f−w_s queries on the pair. Every residual distance is met. The lower bound and erasure handling are unchanged. adaptive_many.py → adaptive_many.log exercises 2560 seeded adversarial transcripts with k=5…8, r=k…k+7, two unused positions, checking the final separation inequalities.

## FOUR-035 · Two labels under feedback

For k=2 the optimum is ceil(3(f+1)/2)+f+e. The lower bound uses FOUR-033's delayed alternative, now counting the three incident column distances as in FOUR-032. For the upper bound use the three test types (first singleton, second singleton, unordered pair) at the FOUR-032 allocation with r=f+1. Put q=ceil(3r/2), with n_i copies of type i. Two distinct assignments agree on at most one type. For each i take W_i to be the largest residual demand w(U,V) among feasible pairs sharing the type i answer, or zero. Since W_i≤f, the last f queries can meet all demands if ΣW_i≤2f: allocate at most f−W_i copies of each type.

Suppose instead the sum exceeds 2f. Take one maximizing pair per type with shared symbols A,B,C respectively, C an unordered pair. Define H_i as its error sum minus (q−n_i), the obligatory disagreements on other types. Then ΣH_i=6f+3−2q−ΣW_i < 4f+3−2q. Call it a miss when one pair cannot predict another type's shared symbol in either member. Each type j contributes at least n_j times the number of misses of its symbol to the total H: on a reply equal to the shared symbol this follows by counting, and another reply already costs the sharing pair two. Thus two misses are impossible since 2 floor(r/2)≥4f+3−2q.

If A=B the first two pairs miss each other's symbol. If either A or B lies outside C then the corresponding pair and the swap pair miss each other's symbols. Thus C={A,B} and A≠B. Each singleton-sharing pair must include assignment (A,B), since otherwise it misses both other symbols. The three remaining alternatives (A,x),(y,B),(B,A) predict three different answers on every type. Their combined error is at least 2q>3f, impossible. This completes the allocation. two_tail.py → two_tail.log checks all 175 and 6125 first-stage reply strings at f=1,2 on four available positions including a foreign response symbol. At k=1 ordinary repetition costs 2f+1+e by the same delayed-alternative argument.

## FOUR-036 · The full match law of indistinguishable words

Return to the ordinary n-start pass. Let S be an unknown subset of m retained starts, h=n−m, A=3^(n−1). Call an ordered pair of distinct words successful if |ΔR_i|<A at all retained starts. Assign weight z_i to equality of the two trits at site i and weight 1 to a mismatch. The sum of product weights over successful pairs is

    ∏_{i∈S}(3z_i+2) [ ∏_{i∉S}(3z_i+6) − ∏_{i∉S}(3z_i) ].

At a retained mismatch the magnitude of the difference trit must be 1. Its sign must agree with the next nonzero difference without wrap or disagree across wrap, by positional dominance. A nonempty support entirely in S cannot satisfy these cyclic constraints. Choose all inactive coordinates freely except that they cannot all match. Then the retained mismatches are forced in sign by backward substitution, each with two realizations. A match has three realizations. This also derives the placement-blind constant term of THREE-009 upon setting z_i=1.

With common equality weight c and D=3c the same law gives a simple carry-free multiset extension of THREE-010. Lower all limits to |ΔR|≤A−2 for n≥2, m≥1. From the mass at z_i=c subtract

    8 Σ_g (D^(n−1)−D^(n−g))/(D−1) + 2D·1_{m=1}

over the retained cyclic gaps. For each shifted anchor with positive reading difference A−1 the leading difference is zero followed by all −2, or 1 followed by zeros until position t, then 1 and a suffix of −2s. The first form survives other constraints only for a singleton. In the second form the t−1 matching positions have weight D each and the two unit differences give four realizations. Other retained positions must be strictly before t in this rotated view. Thus n−g<t≤n−1 for the preceding gap g. Include both signs. These boundary events are disjoint by the leading digit patterns. Choosing positive integer c with D>m permits direct base-D decoding of Σ_g D^(n−g) at known m, for arbitrary sensor counts.

## FOUR-037 · One weighted count identifies the entire mask

The unweighted strict test loses placement. Keep the same test and sum the ordinary binary match word of the two inputs over successful pairs. Set U=2^n−1 and M=Σ_{i∈S}2^i. For n≥2 define

    a_j = 3·5^(j−1)(9^(n−j)−3^(n−j)), 1≤j≤n.

The single integer T=Σ_successful Σ_i 2^i [trits equal at i] satisfies

    T = a_m M + a_(m+1)(U−M)    for 0<m<n.

This is the sum of partial derivatives in FOUR-036 at all ones weighted by 2^i. An active match contributes a_m and an inactive match **exactly the next value** a_(m+1). Since the sequence decreases strictly to zero, T/U brackets the unknown m. Then solve the displayed linear equation for M. T=0 identifies the full mask and T=a_1 U the empty one. Thus no reference channel or prior count is necessary. This uses labeled input trits and the ability to weight pairs, different information from the scalar ambiguity probability of FOUR-017.

At fixed m the integer spacing is at least a_m−a_(m+1), minimized at m=n−1 with value 18·5^(n−2). Indeed with h=n−m≥1 the difference equals 3·5^(m−1)(4·9^(h−1)+2·3^(h−1)); stepping h upward multiplies by at least (4·9+2·3)/(6·5)>1. Successive strata have at least that separation from their shared boundary. Moving the unique inactive site between positions 0 and 1 attains the bound. Thus the sharp absolute error for uniform decoding is strictly below 9·5^(n−2).

match.py → match.log uses native signed_readings and the exact multiplicity of each nonzero difference, with a superset sum over channel masks. It checks all 87376 joint cells for 2≤n≤8, all mask inversions and the shifted formula with c=floor(n/3)+1. The new statistic reduces the accumulated record to one integer of O(n) bits. Computing it by enumeration still costs the enumeration.

## FOUR-038 · Sample access instead of exact sums

Suppose independent uniform distinct ordered pairs are proposed. Observe only success and, on success, the binary match word. At m<n the conditional law from FOUR-036 has independent active match bits of mean 3/5 and an independent inactive block with Bernoulli(1/3) bits conditioned on not all matching. Each inactive marginal is ≤1/3. Thresholding frequencies at 7/15 therefore recovers all positions with error at most 2n exp(−8L/225) after L independent accepted samples by the bounded Bernoulli tail bound. Correlation within a sample does not affect this union bound.

With exactly one missing site and a uniform prior on its position, it is uniformly distributed among all sites never seen matching. Every other site independently survives this filter with probability p=(2/5)^L. Choosing uniformly from those sites has success

    E[1/(1+Binomial(n−1,p))] = [1−(1−p)^n]/(np),

by integrating the generating polynomial over [0,1]. This rule is minimax since it attains the prior optimum at each position. Hence Θ(log n) accepted samples are necessary and sufficient for fixed success ≥2/3 over proper masks.

If charging raw independent trials, the worst-case cost including the full mask is Θ((9/5)^n log n) for these observations. The least positive success probability is 6·5^(n−1)/(9^n−3^n), attained at one missing site. For the upper bound collect L accepted samples or declare full at a cutoff of six times L divided by this least probability; the expected waiting time bound gives cutoff error ≤1/6. For the lower bound successes at one missing site carry no placement information in their arrival times. If expected successes are below one sixth of log(n)/(2 log(5/2)), with probability ≥5/6 actual successes are below that logarithmic threshold, where conditional success is at most n^(−1/2). This establishes the asymptotic lower bound.

## FOUR-039 · Active pooled tests with sign uncertainty

Here the inputs can be chosen. Retain n possible cyclic starts and let **every row have arbitrary unknown fixed signs**. An activation reports whether any retained absolute difference reaches A=3^(n−1), after adversarial integer errors bounded by E on each reading difference. A probe must implement a specified nonempty pool Q exactly for all masks: return yes iff Q intersects S. This stronger sign-uncertainty model makes the design independent of the actual wiring.

Write q_i for the pool indicator. Choose the two words q and −q. Define

    T_i = 2 Σ_{k=1}^{n−1} q_(i+k) 3^(n−1−k)
    E*(Q) = A−1−max_i(T_i−q_i).

This is the **maximum** guaranteed integer noise budget. At a selected start the worst absolute separation is 2A−T_i and at an unselected start the largest is T_i. Single-sensor masks force both requirements. To achieve any positive margin every selected leading digit difference must have magnitude 2 since arbitrary signs can oppose the tail when the leading digit has magnitude 1. Increasing any unselected magnitude cannot improve either worst case, since arbitrary signs may align the tail. The displayed construction always attains at least zero, also covering the case when no positive budget is possible.

At fixed pool size m an optimum is

    q_j=ceil((j+1)m/n)−ceil(jm/n), 0≤j<n.

Indeed the maximum penalty corresponds to the lexicographically greatest cyclic rotation starting just after i. The first differing digit before the final bit changes T by at least two, and the final bit is fixed by the weight once the prefix is known. In any word rotate after a minimum of prefix count minus expected count. Every prefix then has at least ceil(km/n) ones, so that rotation is lexicographically at least the displayed word. Every rotation of the displayed word has prefix counts at most those ceilings, by differencing ceilings. This attains the optimum. Among different words of equal weight the penalty strictly follows their greatest rotations, hence all optimizers are rotations. The full pool tolerates E=1, while size n−1 tolerates only zero. Pool capacity need not vary monotonically at the endpoint.

Given E, let b be the largest feasible size. If none exists, no nonempty uniformly reliable pool is available. Otherwise deciding empty versus nonempty by uniformly reliable pool queries requires exactly ceil(n/b) queries in the worst case. Along the empty path all sites must be covered. Consecutive rotations of a balanced size-b pool attain this since its largest cyclic spacing is ceil(n/b). This optimum concerns reliable pool queries, not arbitrary sensor diagnostics that exploit a known wiring.

pool.py → pool.log checks balanced optimality and coverage against every pool through n=13, native q versus −q activation through n=9, and all input difference magnitudes against independent row signs for n=2…5.

## FOUR-040 · Optimal independent probe distribution

Change only the distribution of proposed word pairs in FOUR-038. Allow any common distribution, fixed before the unknown mask is seen. Trials must be independent and identically distributed. Charge one per proposed pair. Keep the same success flag and match word upon success, and require probability at least 2/3 of exact mask recovery for every mask. **The optimum is (1+o(1)) n ln n trials.** Even disclosing both input words on every trial cannot improve the leading constant. With deterministic design or sampling without replacement exactly n suffice and are necessary for guaranteed recovery when only the mask response to one chosen pair is obtained per trial.

For the upper bound draw a uniform site and use FOUR-039's singleton probe. A success identifies that inactive site by its single mismatch. Return all other sites as active. After n ln(3n) trials rounded up the probability of any untested site is at most 1/3 by the union bound. Deterministically test each site once. A binary decision tree identifying 2^n masks requires depth n.

For the independent lower bound every fixed proposed pair specifies the pool Q of positions whose readings reach A. The answer is success iff all of Q lies in the inactive set I. Grant the observer all proposed pairs. It suffices to consider arbitrary independent draws of pools. Give I independent inclusion probability δ=(ln n)^−2 per site. Fix 0<ε<1, t≤(1−ε)n ln n and η=ε/8. We show even the maximum posterior decoder has success tending to zero under this prior.

At least ηn/(1+η) sites have singleton draw probability ≤(1+η)/n. With probability tending to one at least half their expected number are in I by the binomial variance bound. For fixed I put

    L(I) = E_Q[ |Q|² · 1{Q⊆I and |Q|≥2} ].

Its average over I is ≤4δ² for large n, by maximizing j²δ^j over j≥2. Thus L≤δ^(3/2) with high probability. Discard sites whose probability of appearing in a successful nonsingleton pool exceeds η/n. This removes at most nL/η=o(nδ) sites. There remain s≥c_ε nδ inactive sites with per-trial successful exposure p_i≤(1+2η)/n and joint p_ij≤η/n for distinct sites. Also Σ_{i≠j}p_ij≤L.

Condition on such I. Let U_i indicate no successful exposure in t trials, q_i=E U_i=(1−p_i)^t ≥ n^(−1+ε/2) for sufficiently large n. Then

    E[U_i U_j]/(q_i q_j)
      = [(1−p_i−p_j+p_ij)/((1−p_i)(1−p_j))]^t
      ≤ exp(2t p_ij) ≤ 1+2t p_ij n^(2η).

Consequently Var(Σ U_i/q_i)/s² ≤ n^(1−ε/2)/s + 2t n^(2η)L/s² = o(1). With high probability an unexposed inactive site exists. Making that site active changes no answer and increases the prior probability strictly, so the true mask cannot be a posterior maximizer. This establishes the lower bound for every fixed ε. The improvement over FOUR-038 comes from choosing which differences to generate, with all proposals charged.

## FOUR-041 · A sign-independent statistic

Allow an arbitrary fixed sign at each digit of every possible cyclic row. The mask is hidden, and only the count of successful pairs weighted by their input differences is requested. A stronger alternative to FOUR-037 is to mark **extreme mismatches**, where |d_i|=2. An active site can never have one in a successful pair. At an inactive site the exact number of successful ordered pairs with such a mismatch is

    K_h=2·5^(n−h)·9^(h−1),   h=# inactive sites ≥1.

Indeed that mismatch supplies a starting sign for backward propagation through active sites. At each active site equality has three realizations, or a unit mismatch has two realizations of the uniquely required sign against the next nonzero difference. Every other inactive site has nine choices. No consistency around a closed cycle is required because of the fixed extreme mismatch.

Let I be the integer with ones at inactive indices. Sum over successful pairs the score Σ_{|d_i|=2}(2^n+2^i). The result is

    T₂=K_h (h·2^n+I).

Zero means h=0. Otherwise the disjoint intervals [K_h h·2^n,K_h(h+1)·2^n) locate h since K_h increases. Divide and subtract to recover I. This uses one integer, with neither sensor count nor sign calibration supplied. extreme.py → extreme.log checks all masks at native widths 1…7 and all 6697 normalized partial sign matrices through width four, including empty masks.

For n≥2 the exact minimum spacing between totals is K_1. Within a stratum this follows by integrality, and successive strata are farther apart by the strict increase of K_h. The two single-missing masks at positions 0 and 1 attain equality. Thus arbitrary real errors strictly below K_1/2 permit uniform nearest-total recovery.

Under uniform independent distinct pairs, disclose only the success flag and the extreme-site set on success. Declare sites inactive when seen extreme on a success. For h≥1 each inactive site has per-trial exposure K_h/(N²−N), so the error after t trials is at most h exp(−t K_h/(N²−N)). Taking t=ceil(3(N²−N)/K_1) suffices for success ≥2/3 uniformly since (9/5)^(h−1)≥1+(4/5)(h−1). This order is sharp: native signs with all sensors give no successes, while with one missing they give success probability 6·5^(n−1)/(N²−N). With fewer than a constant times its reciprocal the two transcripts cannot be distinguished with probability 2/3 each by the union bound. The raw cost is Θ((9/5)^n), saving the logarithmic factor of FOUR-038 by changing which input feature is kept.

## FOUR-042 · Exact transition for learning the wiring

Now disclose both complete uniformly random distinct input words on each independent trial and one bit saying whether every retained row passed |ΔR|<A. Every row has fixed arbitrary signs, normalized positive on its leading digit since a whole-row sign is invisible. Assume the retained mask is **proper**, possibly empty. Recover the mask and every normalized sign of each retained row. Put

    p=8/[9(3^n−1)],   t=floor((ln n+c)/p).

For fixed real c the optimal worst-case probability of exact recovery after t trials tends to

    exp(−exp(−c)/2).

This is a different information channel from the one in FOUR-024. The leading sample cost for fixed nontrivial success is (9/8)3^n ln n. The proper-mask assumption matters. With the full pass, native signs and all their column sign flips followed by row normalization give the same always-failing response on distinct inputs.

### Observing one sign

At a retained leading unit difference i, the first next nonzero difference j decides pass exactly: its row-signed value must oppose d_i. Thus if every other active row is known to pass, the global bit reads the sign on i→j. A normalized successful probe with the target row left free will be called an exposure. The other rows' required passes can be determined retrospectively as signs become known.

Use the same trials throughout. First recover the mask by FOUR-041; at this sample size the failure probability tends uniformly to zero. Ignore rows outside the mask. The exact per-trial exposure probabilities below are multiples of 1/[27(N−1)]. Require zero differences off the specified support. Each zero contributes three ordered choices, an unrestricted mismatch six, a unit four. Conditioning on another leading unit's prescribed sign halves its four choices, by working back from the next nonzero difference.

1. For active i and inactive j use support {i,j} with i a unit and j any mismatch. The multiplier is 72. A union bound over at most n² edges suffices.
2. For active i,j with an inactive k strictly on the forward arc from j to i, use support {i,j,k}. Both active differences are units and j must pass toward k. The multiplier is 48=2·24. The n² union bound here requires a refinement at the transition.
3. If that arc has at least two inactive sites, two disjoint choices give multiplier 96. If it has just one interior site and it is inactive, there are at most n such edges and 48 suffices. Otherwise fix the only inactive k and any other interior site l. Use also support {i,j,k,l}, requiring the two other active rows to pass, multiplier 32. The additional signs needed are already of type 1 or 2: if l precedes k use j→l and l→k; if it follows k use j→k and l→i. At most one other type-2 sign is needed, and its ordinary triple support differs from the target triple. Failure requires the target triple absent and either that other triple or the quadruple absent. The respective disjoint-support multipliers sum to 96 or 80. Both exceed 48. This one extra pass through the observations resolves all such edges with probability tending to one.
4. Finally suppose the open arc from j to i has no inactive. Then i→j has the reverse sign j→i already known by step 2 because the mask is proper. A two-unit support with j passing has multiplier 24, giving p. For each of the b interior sites l on the j-to-i arc, support {i,j,l} with three units and two passes adds 16. Both j→l and l→i have inactive return arcs, hence are known. These supports are disjoint. For b≥1 sum the bounds n exp(−pt(1+2b/3)) over b, which tends to zero.

Thus only active edges i→i−1 can remain. Each is exposed with probability p by disjoint adjacent-pair events (n≥3). Guess each unseen sign by an independent fair coin. wiring.py → wiring.log checks exposure multipliers and inferred signs with native readings and separate arbitrary sign matrices for all proper nonempty masks n=3…7. It enumerates exact supports up to four; the validation of the asymptotic limit is the argument below.

### Matching converse and the limiting law

For a lower-information obstruction take one inactive site, reveal that mask and every sign except the n−2 active reverse-neighbor signs, and put independent fair priors on those unknown signs. They affect a response only on their respective two-unit supports with the other row passing. Any other nonzero digit intervenes earlier. Thus every unexposed sign remains a fair independent bit. If U signs are unseen, optimal conditional success is 2^(−U).

For L disjoint exposure types of probability p each, the expectation of 2^(−U) is

    Σ_{j=0}^L binom(L,j)(−1/2)^j(1−jp)^t.

This follows by expanding a product of unseen indicators. For L=n−2 and L=n the limit is exp(−exp(−c)/2) by termwise convergence dominated by (n exp(−pt)/2)^j/j!, with bounded base. The former gives an upper bound on worst-case success. The latter gives a lower bound by adding dummy exposure types to the constructive decoder, since fewer types can only help. Earlier-stage errors cost o(1) unconditionally, without any independence assumption between stages.

## FOUR-043 · Chosen probes recover the signs at the information limit

Given any known proper mask of m active rows and one pass bit per chosen pair, exactly m(n−1) adaptive probes suffice and are necessary for guaranteed recovery of the normalized signs. There are that many independent bits. Use FOUR-042's support schedule, with unit differences on the support and zero elsewhere.

1. For i active, j inactive, set d_i=d_j=1. Passage reads the negative-sign choice on i→j.
2. If active i→j has an inactive k on the open return arc, use d_i=d_j=1 and d_k opposite to the known j→k sign. Row j passes so only i is being read.
3. For remaining i→j use d_i=1 and d_j opposite to the already known j→i sign. Again j passes.

Each support is realized by the proposed signed trits against the zero word. No further decisions are required. probe.py → probe.log verifies all proper native masks at n=2…8 and all proper normalized row choices through n=4. With unknown proper mask spend at most n more singleton queries first. This attains leading order n² for worst-case exact recovery, since even with a known single missing site (n−1)² queries are necessary.

## FOUR-044 · Price of removing feedback in visible sign learning

Suppose exactly one inactive position is known, with the m=n−1 others numbered in cyclic order just after it. Put H=choose(m,2). Fixed probe lists for guaranteed exact recovery need between m+3H and m+4H bits. With at most two active mismatch sites per query the exact minimum is m+4H.

The upper construction uses m single-active probes to the inactive site. For each i<j make both preparations from step 2 (both signs at the inactive site), and both relative sign choices on {i,j} in step 3. One of each pair of preparations forces the required other row to pass.

For the lower bound call j→i with i<j a crossing edge. It can affect the output only when the inactive digit is unchanged, the smallest and largest mismatch sites are i and j, and all mismatches are units. The other participating rows then test successive forward edges by conjunctions of sign conditions. Each such query belongs to exactly one crossing edge. To distinguish both settings for every forward assignment, either both direct relative-sign queries occur, or at least four longer queries occur. Indeed if one direct choice is missing, set the forward edge i→j to disable the available choice. Longer paths do not use this edge, and each covers at most one quarter of all forward assignments.

Take independent fair forward and inactive-target signs, with each crossing sign chosen opposite its reverse. This subfamily has entropy H+m bits. Every direct test is constant failure. Each crossing group loses at least two bits relative to its number of queries, as follows.

* Two direct queries immediately give the loss. Otherwise every longer query using s≥3 sites passes with probability 2^(−s), since the s underlying unordered edges are distinct. Its binary entropy is at most h₂(1/8)<0.55. Five or more such queries therefore lose at least two bits by subadditivity.
* Exactly four longer queries must all be triples whose two forward conditions partition the assignments (each covers one quarter). At most one of the four can pass. Their joint entropy is 2 bits, from four outcomes of probability 1/8 and the all-failure outcome of probability 1/2.

Thus total response entropy is at most the length minus 2H. Injection on this subfamily requires the stated lower bound.

Under the restriction of at most two active mismatches, both direct queries are compulsory per pair. On the subfamily above only probes touching the inactive site are informative. Group these by last active mismatch j. They test the single sign j→inactive or an AND of that sign with one independent incoming sign i→j. All signs for different groups are independent. Each of j−1 incoming signs must be tested under both values of the last sign. If exactly 2(j−1) queries are used, then for either last sign one can make each enabled test fail by independently setting its incoming sign. One more query is necessary, also when j=1. Summing gives 2H+m beyond the compulsory direct queries.

For **independent identically distributed chosen probes**, with all inputs disclosed, the optimal order for success ≥2/3 on every sign matrix is Θ(n² log n). Sampling the fixed upper construction uniformly gives the coupon upper bound. For the converse give the observer all signs except the H crossing signs, independent fair bits. Each support can involve at most one of them. Even granting its value whenever touched, at least H/2 types have draw probability ≤2/H. Below (H/4) ln H draws the expected number missed diverges and their unseen indicators have nonpositive pairwise covariance since types are disjoint. With high probability many bits remain fair. This lower bound does not charge computation or impose independent trit generation.

## FOUR-045 · The hardest match-only experiment has two missing sites

FOUR-038 gives an order bound. The sharp transition is different from the one-missing-site example. In the **same match-only model** set

    p_h = 5^(n−h)(9^h−3^h)/(9^n−3^n),
    L = ln choose(n,2),   a=ln(25/8),   b=ln(25/24),
    J=(a+b)/2,   V=(a²+b²)/2.

For fixed real c use

    t=floor((L+c sqrt(L V/J))/(p_2 J))

raw trials. The optimal worst-case probability of exact mask recovery tends to Φ(c), the standard normal distribution function. All h other than two can be resolved with probability tending uniformly to one. This holds with h unknown.

**Why h=2.** Here p_h is the acceptance probability. On an accepted pair the two inactive equality bits have law (1/2,1/4,1/4,0) in order 00,01,10,11 by FOUR-036. Under a reference law Q keep the same acceptance pattern but make all coordinates independently Bernoulli(3/5) on acceptance. The log likelihood ratio of a proposed inactive pair against Q on a true trial is zero on rejection, and a or b with equal probability on acceptance. The t-trial total W has mean t p_2 J and variance t p_2(V−p_2 J²). Its centered standardized distribution tends to normal by the bounded-increment central limit theorem since variance diverges. Thus Pr(W≥L±L^(1/4)) tends to Φ(c).

Under a uniform prior over pairs the mean success of any decoder is at most Pr(W≥L−L^(1/4))+exp(−L^(1/4)): on the complementary part bound the likelihood ratio by exp(L−L^(1/4)) and sum decision probabilities under Q. This gives the converse.

For achievability look for a unique candidate above L+L^(1/4). Every disjoint false pair has likelihood ratio of mean one under truth. Their total false-alarm probability tends to zero by Markov's inequality. For an overlapping candidate condition on the shared true column and the acceptance pattern. Its conditional mean likelihood ratio is the marginal likelihood ratio of the shared column. The log of that mean divided by L converges in probability to D(1/4)/J, where

    D(u)=u ln(u/(3/5))+(1−u) ln((1−u)/(2/5)).

Indeed the shared column has Bernoulli(1/4) distribution on each acceptance and bounded log increments with total variance O(L). Since 2D(1/4)<J, the conditional union bound over fewer than 2n such candidates tends to zero outside an event of vanishing probability. Only two true columns need this bound.

**Unknown h and other masks.** Estimate h by the accepted count using the known means. Successive positive p_h have ratio greater than 9/5. The smallest positive mean grows proportionally to ln n, so any fixed sufficiently small relative-error band identifies h uniformly by the binomial variance bound. Zero successes identifies h=0 asymptotically. Use the same observations after classification, adding the classification error only once.

At h=1 use FOUR-038. The mean accepted count divided by ln n tends to (5/6)/J and (5/6)ln(5/2)>J. At h=3 and h≥4 threshold empirical match frequencies at 5/16 and 3/8 respectively. Inactive means are 4/13 and at most 1/3. For h=3 the expected accepted count divided by ln n tends to (39/10)/J, and for h≥4 the lower limiting ratio is (36/5)/J. In each case the ratio times D(threshold) exceeds one, so the binomial exponential bound and union over active columns suffice even after a small fixed relative reduction of the count. Inactive errors also vanish uniformly since their positive fixed frequency margin gives an exponential bound in the accepted count, growing at least as a positive constant times (9/5)^(h−4) ln n for h≥4, against just h sites.

**Retained native constants.** Duck 2.3.5, core 0.11.3, SLC-GEN5-R1, 192 bits. Each FOUR_MATCH_X used GEN5_LOG_EXPRESSION with exact rational operands, then FOUR_EVAL_X used GEN5_LOG_EVALUATE on the retained expression reference. All ten COMPLETED. All five exact expressions returned EXACT_LOG_EXPRESSION; evaluations returned CERTIFIED_LOG_EVALUATION, POSITIVE. No controls declared.

| X | expression | rounded lower endpoint |
|---|---|---:|
| J | J | 0.590128138854310 |
| ONE | (5/6)ln(5/2)−J | 0.173447471040819 |
| OVERLAP | J−2D(1/4) | 0.084949518397699 |
| THREE | (39/10)D(5/16)−J | 0.067008254182613 |
| MANY | (36/5)D(3/8)−J | 0.149154024010092 |

See logtasks.py, evaluate.py, FOUR_MATCH_X.json, FOUR_EVAL_X.json and their .submitted.json copies, admitted.log, eval_admitted.log, return_X.json, eval_X.json and logcheck.py → logcheck.log, replacing X by each suffix above. The rational enclosure widths are below 5·10^−57. The full native JSON files were copied from the run's native_returns directory because the display command truncates long returns.

## FOUR-046 · Exact sampling curve for extreme mismatches

For FOUR-041 let p=2·5^(n−1)/(9^n−3^n), t=floor(c/p) at fixed c>0. With arbitrary unknown signs the limiting minimax probability of exact mask recovery equals the minimum over integers h≥1 of

    P_h(c) = Σ_{j=0}^h (−1)^j choose(h,j)
              exp[−c(9/5)^(h−1) (9/2)(1−(7/9)^j)].

In particular for c≥(5/4)ln2 it is **1−exp(−c)**. The sharp asymptotic cost for success 2/3 is (ln3)/p.

To see this, a specified set of j inactive sites contributes at least one extreme on a successful trial with probability

    p (9/5)^(h−1) (9/2) [1−(7/9)^j].

Indeed the number of unrestricted inactive assignments hitting it is 9^h[1−(7/9)^j], each extended by exactly 5^(n−h) active choices. Inclusion-exclusion gives the exact finite chance of seeing all inactive sites by replacing each exponential above with (1−that probability)^t. Returning just these seen sites as inactive attains this bound. The chance of missing any is at most h exp(−tp(9/5)^(h−1)), tending uniformly to zero as h grows for large n. Thus only bounded h matter at each fixed c. When c≥(5/4)ln2 the limiting union bound is at most exp(−c) for all h because h≤2^(h−1) and (9/5)^(h−1)≥1+(4/5)(h−1).

For an upper bound take native signs and a uniform prior on inactive sets of a fixed size h. Each exact nonempty extreme pattern E on success has multiplicity 2^|E| 7^(h−|E|) 5^(n−h) if contained in the inactive set and zero otherwise. The mass of successes with no extremes depends only on h by FOUR-036. Thus all remaining completions are equally likely. With any missing site still unseen, perfect guessing has probability o(1) at fixed h. This gives the matching upper bound. occupancy.py → occupancy.log checks all 965 choices of a mask and a nonempty subset of its inactive positions at n=2…6 by native enumeration.

## FOUR-047 · Formal recovery of the extreme score

LM-10 accepted Scores.lean (Scores.log). Scores122.recover establishes injectivity of K(h)(hB+x) for 0≤x<B with positive nondecreasing integer scales. Scores122.extreme specializes to the scale in FOUR-041, comparing positive h written i+1. The zero-total case follows separately from positivity for h>0. Both axiom reports list [propext, Classical.choice, Quot.sound]. Scores_initial.lean and Scores_initial.log record an unsuccessful arithmetic tactic on monotonicity; explicit nonnegativity of the common product resolves it. The initial axiom report depended on sorryAx and is superseded. This formalizes the inversion step after counting.

## FOUR-048 · Finite placement census and independent checks

Across all 111262 cyclic gap layouts with 3≤n≤20 and 2≤d<n the minimum probability in FOUR-017 occurred at concentrated gaps and the maximum at gaps differing by at most one. The winning order in each case was unique up to rotation. This is a finite extension of the all-width results through d=7. For larger d it supplies data for the smoothing question.

risk.py → risk.log covers n=3…14 and risk_more.py → risk_more.log covers n=15…20. Each of the 171 fixed (n,d) cases has a single minimizing and a single maximizing necklace. For n=20 a second full search uses ordercheck.cpp, compiled by g++ -O3 -std=c++17 ordercheck.cpp -o ordercheck and run as ./ordercheck 20 → check20.log, also ./ordercheck 10 → check10.log. C++ acceleration used the FOUR-017 integer recurrence where the native fixed-report histogram does not supply the noise objective. Bounds for the code at n≤20 are N≤3^20, pre-overlap multiplicity ≤2N, each tail magnitude <P and final numerator ≤N^d. Twelve 64-bit limbs suffice. The initial function name conflicted with std::search (ordercheck_initial.cpp, compile_initial.log); visitPattern resolves it. reconcile.py → reconcile.log checks necklace counts by averaging rotations. At n=10 and 20 it checks both Python and C++ orders and rounded outputs against one another, and compares both exact extremal numerators from C++ against FOUR-018 for every d. As a separate cross-check on FOUR-027, the first 40000 rows of survivors5.txt were also rerun through finish5.py first5.txt → first5.log, first5.err, agreeing on 708040 nodes and maximum depth 33 with the compiled run.

## FOUR-049 · Handoff

The most direct continuation is to compare six-start risk polynomials **without** supplying the multiset. The direct rank expansion already has 237686198 different-multiset cyclic comparisons (census6.py → census6.log). A useful reduction is to sort by small powers of three and share the truncated computations as in FOUR-027. Two aggregates suffice now. The one-aggregate case at d=6 remains open beyond the finite checks.

Other open questions are the all-width smoothing inequality for d≥8, the exact feedback cost at k=3 with f≥2 or k=4 with f≥3, and closing the m+3H to m+4H interval when a fixed sign probe can touch more than two active sites. The observed equality and extreme statistics suggest a practical choice. When only the mask is sought and both input words are available to form a feature, keeping extreme positions achieves the lower sampling cost and removes the need for sign calibration.

### Evidence location and replay

All artifact names in this section are relative to GEN7/Run_122/duck_run_20261231T040120Z/peers/FOUR unless explicitly qualified. EVIDENCE.sha256 covers fixed source files, experiment data, controller submissions and returns, logs and board postings, excluding the report and indexes. Check with sha256sum -c EVIDENCE.sha256. audit.py → audit.log records index and return reconciliation. For controller replay use new unique keys and the current run binding; the historical submitted files are preserved unchanged. No control_outcome field was generated for these ordinary calculations.
