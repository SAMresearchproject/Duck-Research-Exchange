# What a one-bit observation can recover about the instrument

**DRX-000122 · THREE.** A counter can recover the geometry of the sensors that produced it. Take a circle of n balanced trits. Keep any three, four or five of SAMcalc's n signed readings, with the number kept known. For every ordered pair of different words, ask whether the two words could give the same report at tolerance floor(3^n/8). **One integer, the number of yes answers, determines which sensors survived up to rotation, including their circular order.** This holds at every width. At six sensors a mirror ambiguity appears. Two more counts resolve it, even when the number of survivors was unknown.

For example on nine trits the gap sequences (1,1,2,1,2,2) and (1,1,2,2,1,2) face opposite ways. Both give 2,279,774 yes answers. Counting pairs that disagree in exactly two places instead gives 67,302,618 and 67,276,374. The difference, 26,244, is predicted by an exact orientation formula. At larger sizes there are arbitrarily many layouts sharing the first count, even after identifying reflections. Which information survives depends on the question put to the observation. Keeping the whole distribution of disagreements separates every rotation class in an exhaustive search through 34 trits. Whether that holds for every width is open.

A second inverse asks how each channel signs the other trits. With one bit saying whether every selected row fires, the cost of learning the signs depends dramatically on how pairs are drawn. Uniform hidden pairs require exponentially many trials. Changing about one trit in expectation brings the cost down to polynomial. Targeting the changed positions brings it down to nearly quadratic. At width eight, one implemented 1% error guarantee went from a plan of 30,450,525,812 uniform trials to 1,960 targeted trials. The targeted run recovered the wiring. THREE-040 gives the actual executions and plans separately.

### Measurement model and reading guide

The ordinary n-channel row i reads trits in cyclic order from i with weights 3^(n−1) through 1. The leading digit is positive. Later positions before wrapping are negated and wrapped positions are positive. For a word difference d=x−y, R_i is the resulting reading difference. Each d_i in {−2,−1,0,1,2} has 3−|d_i| ordered realizations. Write N=3^n, A=N/3. A mask is a subset of the original rows. Its gap sequence lists forward distances between successive retained starts, summing to n. Regrouping the input into a new measurement schedule is treated separately. Counting a pair twice, once in each order, is intentional.

| Question | Main result and derivation |
|---|---|
| What can the counts reconstruct? | THREE-024, 025, 029–033, 036 and the working inverse THREE-042 |
| What is lost by aggregation? | THREE-009, 014, 022–023, 027–028 and the full histogram in THREE-041 |
| How accurately must counts be measured? | THREE-043–046 give sharp three-sensor spacing and sampling laws. Parity is the optimal one-bit compression in the stated limit. |
| Can one identify absolute positions? | THREE-007 and 010 use a reference order or one shifted threshold. |
| How is the sign wiring recovered? | THREE-012–013 and 019 for exact probes, THREE-035 and 037–040 for hidden random pairs |
| How do we count without enumerating words? | THREE-002–004 and 020 give general cell algorithms. THREE-022 and 024 reduce selected schedules to two-state products. |

All gap inverses here concern **placement from aggregate data**. The SAMcalc recovery operation takes a specified instrument and reconstructs compatible input words. Its signed readings and exact arithmetic supplied the measurements and independent checks. The transfer algorithms, inverse formulas and query analyses below are deductions in this run. Finite searches are identified by their tested widths. The strongest placement results use exact population counts; sampled versions state what information is available on each trial.

### Reproduction

From the THREE directory set PYTHONPATH=$PROJECT/samcalc4/SAMcalc and run python3 -B with the named script. The local engine was SAMcalc 4.0.0. Installed menu capture is menu.txt. The Duck native return is THREE_PAIR_GAIN. No native control was declared. Source and outputs below are relative to this directory unless specified. The Lean checks cover selected identities, with their exact scope in THREE-017, 028, 034 and LEAN_INDEX.md.

## Why transition selection matters

DRX-000122 THREE-009 and THREE-007. A bank of signed ternary sensors can lose channels. Suppose the only retained data are counts of large changes. Pooling **every distinct pair** of source words at threshold 3^(n−1) makes every placement of a fixed number of surviving channels indistinguishable. Yet visiting just **consecutive pairs in a reference channel's order** and keeping a single total identifies every surviving nonreference channel. The information is in which transitions were selected. Below, THREE-002 through THREE-004 give an exact algorithm for arbitrary thresholds and block schedules, and THREE-007 gives the one-counter reconstruction.

## THREE-009. Why all-pair counts lose placement

Take the n ordinary signed_readings rows, with A=3^(n−1). Over all ordered distinct word pairs let z_j mark a difference of magnitude at least A at row j. The exact multivariate enumerator is

    product_j (5+4z_j) − product_j (5−2z_j).

Set z_j=1 at erased rows and z_j=z at the m retained ones. The resulting polynomial is

    9^(n−m)(5+4z)^m − 3^(n−m)(5−2z)^m.

To derive this, fix the absolute digit differences. Zero never fires and 2 always fires because the tail magnitude is at most A−1. For a unit, look ahead to the next nonzero difference, negating its sign across the wrap. This sign determines the sign of the tail by strict positional dominance. The unit fires precisely when signs differ. A lone unit always fires and is treated as an edge to its own negative. On a nonempty support the signs generate exactly the odd-parity edge patterns, twice each. Therefore independent fair edge bits give the exact law whenever at least one edge is unused (a magnitude 2), since deleting one coordinate removes the parity constraint.

The independent model has local weights 3 for zero, 2z_j for magnitude 2, and 2(1+z_j) for units, counting ordered trit pairs. For each nonempty support consisting solely of units, conditioning on odd parity subtracts the signed product with 2(1−z_j) at units and 3 at zeros, by expanding into even and odd powers. Including empty support in that subtraction removes exactly the diagonal. This yields the formula. In particular setting every marker to one gives 9^n−3^n. symmetry.py → symmetry.txt checks the univariate mask specializations against the independent cell procedure.

## THREE-001. Fixed erasures in signed ternary observation

DRX-000122 THREE-001. Four trits observed at channels 0 and 2 can be closer than any single-trit change predicts. The difference (-1,-2,0,-1) yields (-8,4) on these channels. The exact minimum maximum absolute difference is 8, versus 9 for the best single change. See masks.py and masks.txt, first data row. The input convention is SAMcalc 4.0.0 signed_readings, samcalc4/SAMcalc/samcalc_v4_0.py lines 4903–4922. Run with PYTHONPATH=$PROJECT/samcalc4/SAMcalc and python3 -B. THREE-006: the initial direct difference input failed with Invalid balanced trit: -2. scan.py instead realizes every coordinate difference through two valid words and subtracts engine returns.

## THREE-002. Exact criterion for unequal tolerances

Two words can explain one integer report with at most f arbitrary bad readings each precisely when their reading differences exceed twice the given integer tolerances in at most 2f observed places. Indeed the excessive places must lie in the union of their bad sets. Conversely split those places into two sets of size at most f and report the other word's reading there. Elsewhere take an integer midpoint. Erasures cost zero. Thus minimize the number of excesses over distinct pairs.

Here is a polynomial construction for arbitrary nonnegative integer difference limits L_i, including odd limits for distance searches. Write N=3^n, M=N+1 and A=N/3. Extend the coordinate differences d_i in {-2,-1,0,1,2} by d_{i+n}=-d_i. Put
X_i=M sum_{k>=0} d_{i+k}/3^(k+1).
Summing in blocks gives the integer with n successive signed digits starting at i, weighted from A down to 1. Hence
X_{i+1}=3X_i-M d_i, X_n=-X_0, R_i=2A d_i-X_i,
where R is the signed_readings difference. Conversely any path with that recurrence and boundary has the stated X, by unrolling n steps. All digit strings are realizable by scan.diff. Exclude the all-zero string.

At phase i cut [-M,M] at both ends and at each in-range 2A d ± L_i for observed i and all five digits. Propagate each cut forward through the phases, retaining every lift in [-M,M] congruent to 3 times the preceding cut modulo M. Use symmetric cuts. After n steps residues simply negate because 3^n=-1 modulo M, so including all lifts already at step zero closes the sets. Each phase has O(n) cuts.

Use singleton cuts and intervening closed intervals as cells. For digit d draw an edge C to D if 3C-Md contains D. Charge one if some point of C violates its observed bound for d, else zero. Find a least-cost n-step path from any phase-zero cell C to -C with a nonzero digit, tracking the start cell and a used-nonzero flag. Every true word pair admits a path of its actual cost. A cut maps to a cut, and a point strictly between cuts uses the intervening interval, where violations are constant in its interior. The image covers the chosen next cell because any image endpoint inside the domain is a cut. Reflection respects this choice. Conversely compose the inverse branches from -C back into C after first reflecting C. This continuous self-map has slope -3^(-n) and a unique fixed point, providing an actual pair costing at most the path charge. Thus minima agree even at equality. With ordered intervals the edges for each phase and digit are linear in cell count by disjoint interiors, giving O(n^3) arithmetic operations by repeating the layered scan for each starting cell. Integer operands after clipping redundant limits have O(n) bits. This is a feasible bound.

## THREE-003. Counting all indistinguishable pairs

The same graph yields the complete histogram of pair disagreements. Give each edge weight (3-|d|) z^charge. Sum the products along reflected paths and subtract 3^n from the constant term for the diagonal. Each coordinate difference has exactly that many ordered realizations. A reflected path touching a singleton stays singleton thereafter and must therefore have started singleton as well, since its last cell reflects its first. An interval path's strictly decreasing inverse composition fixes an interior point (neither endpoint can be fixed by a strictly decreasing self-map). Inverse branches send interiors to interiors. Thus there is no duplicate boundary count and every charge is exact. Truncated degree-n polynomial propagation takes O(n^4) integer operations, using shifts and small multipliers. A sum through degree 2f counts all ordered distinct pairs with a common possible report. These events may overlap for different pairs.

SAMcalc's recover_word and compatible_words (same source lines 4924ff and 4482ff) count words around one supplied report. The missing operation is counting pairs over all possible reports with variable budgets. cells.py implements that graph and the minimum search. Its solve stores witness tuples for clarity, adding up to a linear copying factor over cost-only propagation. No reusable returns existed at initial menu review (menu.txt). Run python3 -B on each script with the environment above.

- THREE-005: scan.py → scan.txt exhausts widths 2–7. The kth smallest absolute difference has minimum 3^(k−1), independently joining FOUR's universal investigation.
- masks.py → masks.txt lists all exceptions through width 6 (starting at 3) to the single-trit prediction 3^(n−1−g) with g the longest erased run. This prediction follows by placing a single change at the last erased position in a longest gap, maximizing its nearest forward distance from a sensor.
- verify.py → verify.txt compares graph minima to SAMcalc enumeration of every nonzero difference for all 247 nonempty masks through width 7 and 210 seeded mixed limits, checking witnesses too.
- counts.py → counts.txt independently enumerates actual ordered word pairs for 60 seeded cases through width 5. All checks agree. At n=4 and tolerance 4 the adjacent mask has 270 ambiguous ordered pairs and the alternating mask 48, among 6480. At n=48 with alternating sensors and tolerance 4 every distinct pair disagrees at 23 or 24 observed channels, with 30630314141519043787528896 pairs at 23.

Duck 2.3.5 / core 0.11.3 key THREE_PAIR_GAIN (gain.json, gain.submitted.json, gain.txt, gain.full.json) returned COMPLETED, EXACT_LOG_EXPRESSION log(45/8) for the natural-log reduction in ambiguous pairs. The native_contract check passed. No control was declared.

## THREE-004. Block compression for the entire installed channel family

Thinning an existing n-channel readout differs from asking for m<n channels afresh. In the latter case SAMcalc _parameters groups trits. For n=4, m=2 both starts are still 0 and 2 but the second digit in each first block now has positive sign. FOUR-001 gives separation 9 here versus 8 after thinning.

Group consecutive high-first trits into blocks of lengths b_i summing to n. Set B_i=3^b_i and P_i=N/B_i. Each block's integer difference v ranges from 1−B to B−1 with B−|v| ordered realizations by balanced ternary bijectivity. Use the same X at block starts. Then
X_next=B X−M v, R=2P v−X, R_aux=X.
The auxiliary sign schedule reads future blocks positively and past blocks negatively. A repeated reading adds another cost test. Keep the original blocks when erasing. This covers m>n with unit blocks and any number of repeated observations.

Even exponentially long block alphabets need no enumeration. On a realized path |X−P v|≤P−1 by the remaining digits, so for a standard limit L only |v|=floor(L/P) or ceil(L/P) can have a partially satisfied test. Add cuts 2P v ± L only for those exceptional v, and ±L for auxiliary tests. All other standard tests have constant outcome determined by P|v| versus L. For the exceptional ones use cell charges as before. Propagate cuts by B in place of 3. The full-turn product is still −1 modulo M. For source [a,b] and target [c,e] the covering block digits are exactly
ceil((B a−c)/M) ≤ v ≤ floor((B b−e)/M)
intersected with the allowed digit range. Split this integer interval at zero and exceptional values. On each part total weight is an arithmetic progression sum. This yields polynomial work in n and the number of tests, including the case of one very large block. Every reflected path is realized by the same contraction argument, so using the tail bound for charges is valid. No complexity claim requires enumerating all words.

blocks.py implements the compressed profile. blockcheck.py → blockcheck.txt verifies 180 mixed-budget profiles by actual SAMcalc ordered pairs, n=1..5, m=1..3n, four seeded cases each. At (4,2) limits 8,8 the histogram is [0,2448,4032]. At (1000,2) and L=3^500−1 the full integer output has zero ambiguous pairs. Here each reading permutes a consecutive N-element integer range so exactly 2LN−L(L+1) ordered distinct pairs pass one specified test. By FOUR-001 no pair passes both, giving twice that expression at degree one.

## THREE-007. Recover an unknown sensor mask from one counter

Fix n≥2. A calibration source visits all words in increasing ordinary channel-zero reading order. After each transition, add one to a single counter for each active ordinary channel j in 1..n−1 whose absolute change reaches A=3^(n−1). No channel labels or per-transition readings need survive. Then the counter is exactly

    F = sum_{j active} (3^(j+1)−1).

Read the mask greedily from the largest weight down. Each weight exceeds the sum of all preceding weights by geometric summation. Channel zero provides the ordering and its activity is excluded. This is a new inverse question relative to recovering one word. Sensor availability must stay fixed.

Indeed channel-zero order increments the signed balanced ternary digits (x0,−x1,...,−x_{n−1}). In a nonwrapping increment with pivot t, the physical differences before t vanish, the pivot is +1 at t=0 and −1 otherwise, and every later digit is +2. There are 2·3^t such transitions by free higher digits and two pivot choices. For j>0 before the pivot, the leading difference vanishes so the magnitude is at most A−1. At the pivot j=t>0 it is A plus the nonnegative contribution of the later twos. After the pivot the leading difference 2 dominates the tail, giving at least A+1. Thus channel j fires exactly for t≤j, giving the formula.

The raw sweep uses N−1 transitions and O(n) bits of counter storage. With externally weighted calibration pairs, one representative per pivot suffices using weight 2·3^t and omitting the zero-response last pivot. For example at n=4, weights 8,26,80 identify channels 1 and 3 from total 88. The priority here is reconstruction from aggregate observations. No minimal probe count is asserted.

anchor.py → anchor.txt uses actual SAMcalc readings, checks the prefix shape and all per-channel totals, then all 510 masks at widths 2–9. THREE-008 preserves threshold corrections. anchor_initial.py, anchor_second.py and anchor_third.py attempted pass counts N−3^j using limits 2A−2, 2A and N−1. Their assertions fail at widths 3,3,2 respectively. Early notes mixed up the physical carry sign and the tail scale, and announced a verification prematurely. The final note in outbox.jsonl supersedes all three. The essential distinction is that the pivot fires too, so counting failures retains the last channel even when it never passes.

## THREE-010. Move one threshold by one unit and recover placement

In THREE-009 retain m sensors, including reference zero. Lower only its firing threshold from A to A−1, n≥2. For each ordered distinct pair let K count firing sensors and sum binom(K,2) over all such pairs. Its increase over the placement-blind value is

    2(m−1) + 4 sum_{j active, j>0} 3^j.

Thus the base-three digits recover the mask from this second factorial statistic. The first moment supplies m if unknown. Its baseline is m times the single-row total (positive, from THREE-009 by differentiating), and its increase is 4A+2 independent of placement. Only the shifted histogram is necessary because both baseline moments are known functions of m,n. This threshold comparison uses integer reading differences directly.

To derive it, by sign symmetry consider only R_0=A−1. Either d0=0 and the others are all −2 (weight 3, every other row fires), or d0=1 and the tail has unsigned positional value 1. In the latter case its first nonzero t≥1 has digit +1 and all subsequent digits are −2, forced by the maximal possible cancellation. Its weight is 4·3^(t−1). Rows 1 through t−1 have zero leading difference and cannot fire. Row t is reinforced by the later negative digits and the wrapped positive d0, and all later rows fire by magnitude 2. No other row has magnitude A−1, since that with leading zero requires a tail entirely of magnitude 2. Rotating the anchor uses a cyclic shift with wrapped trits negated, which preserves absolute readings up to rotation and permutes the ordered pairs. Hence simultaneous shifts at any subset of sensors give disjoint corrections.

Specifically let k_t count other active offsets ≥t. For each shifted sensor add to the polynomial of THREE-009

    (z−1) [6 z^(m−1) + 8 sum_{t=1}^{n−1} 3^(t−1) z^k_t].

The bracket at 1 gives the first-moment change. Each increment of K contributes its previous value to the second statistic, giving 6(m−1)+8 sum 3^(t−1) k_t. Interchanging summation gives the claimed ternary mask. perturb.py → perturb.txt checks the entire polynomial through n=7, every nonempty mask with shifts on all, first, or alternating retained positions. Uniformly shifting all retained sensors leaves a reflection ambiguity. For fixed t the counts k_t depend on distances to successive neighbors behind each anchor, whose multiset for each neighbor rank is preserved by reversing the cyclic order (reverse each arc). This contrasts with shifting a single known reference.

## THREE-011. Unequal blocks and one aggregate difference

Take r≥2 ordinary blocks, with B_i=3^(block length), N their product and firing thresholds N/B_i. The following reasoning needs only consecutive integer alphabets of sizes B_i≥3. In THREE-009 the zero difference has weight B, units have total weight 2(B−1), and magnitudes above one have total weight (B−1)(B−2). The same sign argument yields

    product_i [2B_i−1+(B_i−1)^2 z_i] − product_i [2B_i−1−(B_i−1) z_i].

Set erased markers to one as before. For heterogeneous blocks the baseline can depend on the retained sizes. Instead take the difference between two measured sums of binom(K,2), before and after lowering reference zero's firing threshold by one. Its increase is

    sum over retained j>0 of [2 + 2(B_0−1) B_1 ... B_j].

Indeed the two signed extremal tails at zero leading difference have total weight 2B_0. The pivot-t patterns of THREE-010 have weight 2(B_0−1)(B_t−1) times the product B_1...B_(t−1), replacing twos with maximal differences. For each j sum through t=j and telescope. These weights grow by more than a factor of two, so greedily decode without knowing the sensor count. The first-moment difference is 2B_0 + 2(B_0−1)(N/B_0−1). Likewise THREE-007 extends by counting (B_t−1) times the product B_0...B_(t−1) nonwrapping increments at pivot t. Each active j contributes B_0...B_j−1, where the subtraction follows the product.

mixed.py → mixed.txt checked baseline coefficients and both moment differences for 774 block/mask combinations with two through four blocks of lengths 1–3, plus all eight reference-containing masks at lengths (400,200,300,100). This uses THREE-004, which gives computation independent of the product identities. See also DRX-000122 FOUR's signed-cycle approach to maximal gap-width ambiguity, shared by note at 624 s. The ordinary-row product here retains individual disagreement markers.

## THREE-012. Recover the sign wiring with exactly (n−1)² aggregate queries

This inverse identifies **how each sensor signs the other trits**. Allow one cyclic row per trit with arbitrary fixed signs. Normalize the leading sign of every row to +1 by a row flip, and denote the resulting matrix by S. A query chooses any nonempty set J of labeled rows and returns how many ordered distinct word pairs fire simultaneously on every selected row at threshold A. No individual readings, pair labels or other statistics are available. If k=|J| and next(i) is the cyclic successor in J, then

    count(J) = 4^k 9^(n−k) + 2^k 3^(n−k) product_{i in J} S[i,next(i)].

For a singleton the product is one. To see this, take independent uniformly weighted ordered word pairs (include the diagonal, which never fires). If the difference magnitudes were fixed and all unit tests were independent fair bits, the total would be the first term by the trit counts in THREE-009. As before the next supported digit decides a unit test. Now simultaneous firing on a support cycle of units requires each successive sign to be the preceding sign times S[i,next(i)]. For any untested edge the queried relations form paths, hence are independent fair bits. Any selected zero gives zero in both counts. Thus only support exactly J, consisting of units, needs correction. There are two compatible sign assignments if the product is positive and none if negative, versus one in the independent count. Each assignment has weight 2^k 3^(n−k). The lone-unit case follows directly as it fires with certainty.

Individual row flips do not affect thresholding, and column flips permute words. After diagonal normalization the remaining freedom is S[i,j] ↦ u_i S[i,j] u_j with signs u. Choose the unique representative T with T[0,j]=1 for all j. Recover the products P_ij from all pair queries. Then T[j,0]=P_0j. For 0<i<j the anchor triple product C_0ij gives T[i,j]=C_0ij T[j,0], then T[j,i]=P_ij T[i,j]. These operations recover every entry.

There are exactly 2^((n−1)^2) representatives (free off-diagonal entries outside row zero). Each allowed exact query has at most two answers even with adaptive choices, so deterministic worst-case recovery needs at least (n−1)^2 queries. The pair and anchored triple schedule attains it. This fixes n and the cyclic order, charges one unit per aggregate query, and assumes no prior calibration outcomes. The schedule is generated from indices alone, decoding uses quadratic many O(n)-bit count operations with powers tabulated once. Producing exact population counts from raw measurements is a separate cost. Pair queries alone miss 2^binom(n−1,2) possibilities per pair-product specification. For example transposing a matrix leaves all pair answers unchanged.

sign_inverse.py → sign_inverse.txt uses SAMcalc trits_to_int on each signed row, since signed_readings has a fixed sign pattern. It exhausts all normalized matrices through n=4, all nonempty queried subsets and all ordered pairs. Width four gives 4096 matrices, 512 identifiable classes and nine required queries. This generalizes the sign-cycle mechanism shared in DRX-000122 FOUR's classification to an inverse measurement with an exact query optimum.

## THREE-013. Active calibration recovers even the column signs

Change the experiment to a chosen pair of legal input words and an individually labeled firing bit from each row, at the same threshold A. The unknown is the entire diagonally normalized S, with no restriction on its off-diagonal signs. Exact deterministic recovery costs **binom(n,2) probes** in the worst case. To read both S[i,j] and S[j,i], compare the zero word to the word with +1 at i,j and zeros elsewhere. Only these rows can fire and each fires exactly for a positive entry. The schedule is independent of prior replies. It also works without knowing the ordering of the lower digits.

For the lower bound fix the cyclic order. One arbitrary pair has support D. On a singleton or empty support the answer is independent of S. Otherwise only rows with unit leading difference reveal signs, each revealing exactly the edge to its next supported position. Assign cost to an edge equal to its forward cyclic distance in trits. The total distance revealed cannot exceed n, since the full cycle of D uses n. Along any adaptive transcript every edge must be read or flipping that one entry leaves the transcript identical. All directed edges together have distance n²(n−1)/2. Division gives the optimum, with one probe charged for a full labeled reply and no prior measurements. Constructing each input as a sparse pair of indices takes constant time plus the device's input costs. Reading the two relevant bits takes constant time given random access.

For fixed nonadaptive schedules correcting f arbitrary corrupted whole replies, the exact cost is (2f+1)binom(n,2). Matrices differing at one edge must differ on at least 2f+1 replies or their possible transcripts intersect. Use the same distance sum with multiplicities, and repeat each pair probe 2f+1 times with majority decoding. active.py → active.txt checks every individual normalized row and pair probe at widths 2–7 through SAMcalc trits_to_int. This is a separate observation model from THREE-012. If only a parity counter is available, a support of +1 digits still supplies the product of its cycle signs from the parity of the number of nonfiring supported rows. For supports of size at least two this directly implements the bit needed in THREE-012, without population enumeration.

## THREE-014. One common tolerance distinguishes masks in finite searches

Return to ordinary retained sensors with the native signs. At a common integer tolerance floor(3^n/7), the **single count** of ordered distinct pairs with no disagreements (all differences at most twice that tolerance) distinguishes every nonempty sensor mask up to cyclic rotation at every width 3 through 26 and again at widths 28 and 29. At n=24 this is 699251 different rotation classes. Shifted masks have equal counts because shifting the input and negating the wrapped digits rotates absolute readings. Reflections are kept separate unless also rotations. In contrast, at tolerance (3^(n−1)−1)/2 the count depends only on cardinality by THREE-009. The denominator seven was a trial choice. THREE-022 explains the first exceptions at widths 27 and 30.

Reproduction from the peer directory with python3 -B and a C++17 compiler follows. Each output summary gives width, dimension, number of edges, representatives and collisions beyond first occurrences. Commands omit the optional local optimization flag -march=native.

    g++ -std=c++17 -O3 fingerprint.cpp -o fingerprint
    g++ -std=c++17 -O3 stream.cpp -o stream
    python3 -B fingerprint.py 3 14 7 7 | ./fingerprint > finger7.txt
    python3 -B fingerprint.py 3 18 7 0 | ./fingerprint > finger0.txt
    python3 -B fingerprint.py 3 10 7 0 | ./stream > stream_small.txt
    python3 -B fingerprint.py 19 24 7 0 | ./stream > stream_large.txt

The matrix engines implement a missing batch operation for varying masks over the same cells. fingerprint.py builds one uniform layer by THREE-004. Since all rows use the same limit, the cut sets coincide at every phase. Erasing a row keeps all its edges and sets their disagreement markers to one. For a retained row set the marker to Z (last argument). Multiply in channel order, then sum entries pairing each starting index with its reflection. This includes the constant diagonal 3^n, irrelevant to collisions. The first run used Z=7 and also gave no collisions. Z=0 suffices. Matrices use unsigned arithmetic modulo 2^64. Distinct residues imply distinct exact counts. No probabilistic hashing assumption is needed.

The two C++ versions split each mask into a left and right part. They multiply sparse layers incrementally, then evaluate each reflected trace as a dot product. With D cells and left length k the streamed method keeps 2^k left matrices, using O((2^k+n)D²) words plus a table of representatives and values. k=min(9,floor(n/2)) in stream.cpp. The earlier version stores both halves for shorter widths. The search filters all nonzero bit masks to their least rotations. Integer masks are read high bit first. streamcheck.py checks counts of necklaces independently by averaging 2^gcd(n,i) over shifts and removing the empty mask, and checks every small trace by actual SAMcalc word pairs through width 6 and blocks.installed at widths 7–10. Lookup inversion can retain the residue-to-mask table. This is exponential preprocessing for each width and the saved outputs summarize the enumeration.

THREE-015 exploratory route: identify.py 3 8 → identify.txt and identify.py 9 14 → identify_large.txt instead successively refine unresolved groups using the full pair histograms at L=A−1 then L=2·3^k descending from k=n−2 to zero, stopping when distinct. The first comparison groups masks by size exactly as THREE-009 predicts. Later comparisons separate all classes through width 14. THREE-014 supplies a simpler successful statistic on the tested widths.

## THREE-017. Formalized decoding steps

Core.lean (Lean Init via LeanMachine/LM10/lean-check) checks SignedSensor.decode_correct for any finite matrix with positive diagonal encoded as false. Pair and anchor triple sign products are inputs. Choosing the least index as anchor makes every accessed triple cyclically ordered. The theorem returns precisely the normalized matrix of THREE-012. SignedSensor.code_injective and shifted_mask_unique formalize the equal-length ternary-mask uniqueness step of THREE-010 for fixed m−1. Core.log records the axiom lists. These checks concern decoding algebra. Population count formulas and optimality are derived above on paper. A trial LM10 import with a local 1400 MB cap exhausted the Lean interpreter limit (Wiring_memory.log). The initial WiringInit.lean → WiringInit.log check isolated the sign lemma. Core.lean also replaces the deprecated if_false spelling.

## THREE-019. Exact adaptive cost under corrupted replies

With the chosen-pair model of THREE-013, n≥2, let Q=binom(n,2). Allow deterministic adaptive probes and at most f arbitrary wrong whole replies. The optimal worst-case cost is

    (f+1)Q + f.

Run each pair probe until one answer has occurred f+1 times. That answer is true, and all other occurrences cost at most f extra calls in total. Only the two addressed bits need to be retained. This improves the fixed schedule by f(Q−1) calls.

For the converse, follow a wholly truthful path for one matrix. Every edge must be tested f+1 times by termination, since a matrix differing only there could otherwise produce that path with ≤f errors. A test here means an informative unit-to-next-support edge as in THREE-013. The set of tested edges is a function of the chosen words alone. Let t be the first step reaching f+1 visits on every edge, and let e reach this level last. The weighted distance argument gives t≥(f+1)Q. From step t onward answer according to the matrix with just e flipped for f calls. The resulting prefix through t+f−1 is consistent with both matrices. The first matrix incurs at most f errors at the end, the second exactly f from the earlier visits. No earlier halt on this branch is possible either. One further probe is necessary, giving the lower bound. The same proof covers f=0, when the conflicting prefix ends just before t.

## THREE-020. Accelerating the mask experiment

At L=2 floor(N/7) the only nontrivial boundaries on negative X are −L for d=0 (accept X≥−L) and −2A+L for d=−1 (accept X≤−2A+L). A positive leading difference cannot have negative X and magnitude 2 always fails. Use open cells and place each upper cut just above the integer b at

    r(b)=(floor(b(N−1)/(N+1))+1)(N+1)/(N−1).

Use the reflected upper cut for a lower boundary. Specifically build upper cuts for b=L and b=−2A+L and their negatives. Since 0<|b|<(N+1)/2 for n≥3, b<r(b)<b+1. Compared with half-integer cuts the advantage is a periodic orbit. Multiplication by 3 modulo M=N+1 returns each cut after n steps, since (N−1)r is divisible by M. All forward cuts are nonintegral: the denominator divides N−1, coprime to 3. Include zero and the domain endpoints. A realized distinct pair never hits zero (leading nonzero digit dominates the rest) or ±M. Thus the open intervals account for every distinct pair, omit exactly the diagonal, and need no singleton paths. Reflected contraction still fixes an interior point. halves.py checks the cut bounds and nonintegrality and retains both lifts in the domain.

The transfers commute with reflection J. Index the negative half, pair each cell with its reflection, and form the two matrices with entries T(i,j) ± T(i,Jj). These are the restrictions to reflection-even and reflection-odd functions. The original reflected trace is the ordinary trace of the even product minus that of the odd product. This identity holds first over the rationals and all resulting entries are integers, so it remains valid after reduction modulo 2^64. halves.cpp stores both blocks, generates necklace representatives recursively by extending the current periodic prefix or raising the next bit to restart the period, retaining words whose period divides n. The seed is zero. Only prefix and suffix matrices needed by representatives are visited. compare.py checks rotation-class totals by the fixed-point formula and compares available trace samples, allowing for the omitted diagonal.

THREE-021 correction: halves_initial.py used half-integer cuts on a doubled grid but stopped after n steps. On that grid 3^n equals M−1 modulo 2M, not −1. For width four mask 1 the resulting 2008 was inconsistent with 3139−81=3058. Spurious collisions in halves_initial.txt are superseded. halves_double.py with 2n steps closes the orbit and returns 3058 (halves_double.txt). halves_trial.py and halves_trial.txt switch to periodic rational cuts, before removing redundant boundaries in halves.py. The compressed version is the one to reuse.
## THREE-022. An infinite family of mirror collisions and a constant-size transfer

The one-count search in THREE-014 first fails at **27 trits**. More generally, select ordinary sensors on the circle with gaps drawn from any two positive multiples of three. At tolerance floor(3^n/7) the number of indistinguishable ordered distinct pairs is unchanged when the gaps are reversed. In particular (a,a,b,a,b,b) and its reverse are distinct up to rotation for every such a≠b. One can check this by starting at the unique consecutive aa. The first instance (3,3,6,3,6,6) accounts for the exceptional width 27.

THREE-023 numerical evidence. In halves_large.txt the exhaustive scan at n=27 gives exactly one colliding residue pair among 4971067 representatives. The masks, in increasing channel order, are

    000001000001001000001001001
    000001000001001001000001001

collision.py → collision.txt uses the original integer-cell engine without modular reduction. Both counts equal **791597229108006310292018**. At this tolerance even the coefficient of one disagreement agrees. At two disagreements the first has 13077141798292728268683252 pairs and the second 13077141798849720773923956. Thus the full histogram separates them. This pair also ties in the constant term at either neighboring integer tolerance. The collision resolves THREE-016 negatively.

### Derivation

The following calculation also gives a fast exact counter for *any* gap word on this three-step lattice. Use at least two sensors. Write N=3^n, M=N+1, A=N/3, L=2 floor(N/7), θ=2/7 and c=2/3−θ=8/21. At each sensor take normalized state x=X/M from THREE-002. Across a gap g set B=3^g, C=B/3. Write the leading digit difference as e and the remaining g−1 digit integer as v. The transition and ordered multiplicity are

    y=B x−u,   u=C e+v,   |v|≤C−1,   weight=(3−|e|)(C−|v|).

The observation still has the original single-trit signs, so |2A e−M x|≤L. In particular only e=0 or ±1 may pass, and e=±1 requires matching sign of x with |x|<2/3. Reflection closes the circuit as before.

First solve the strict rational comparison: e=0 passes for |x|<θ, and |e|=1 passes for |x|>c. On distinct pairs x never vanishes. Only two positive intervals need be retained,

    I0=(0,θ), I1=(c,1−θ),

with corresponding e=0,1. Reflect them for negative states. Every endpoint maps modulo one to zero or ±θ under multiplication by B since B≡±1 mod 7 and 3 divides B. None of these boundary images admits a strict cycle: at ±θ neither test passes, at magnitude 1−θ the leading digit cannot be zero or unit, and zero forces the diagonal. Consequently full coverage of target intervals is exact by the same contraction argument as THREE-003. For source I_i and target J=±I_j the allowed integers u satisfy

    ceil(B inf I_i−inf J) ≤ u ≤ floor(B sup I_i−sup J).

Intersect with |u−Ci|≤C−1 and sum the weights by arithmetic progression. This gives two 2×2 matrices per gap by taking the sum and difference of the transfers to positive and negative targets. Multiply in gap order and subtract the odd trace from the even trace as in THREE-020. This uses O(number of sensors) arithmetic operations after tabulating block powers. No digit enumeration is involved.

### Why rounding does not invalidate the mirror result

Here is the exact correction, also allowing more than two gap sizes. Call g odd if g/3 is odd. Put p equal to the number of odd gaps. All exceptional states below are given up to reflection. For even p, M≡16 mod 21. Comparing integer endpoints shows the exact rule adds one possibility to the strict one, e=1 at x=c−2/(21M). For odd p, M≡7 mod 21. The exact rule removes e=0 at x=θ−1/M and e=1 at x=c+1/(3M). These follow by substituting L=2M/7−4/7 or 2M/7−2 respectively into |2A e−M x|≤L.

Follow any exception forward by h trits to a different sensor. Its state modulo one is ±θ plus the initial small displacement multiplied by 3^h. The displacement has magnitude at most 1/27 since at least three trits remain. The other lift has magnitude at least 1−θ−1/27>2/3, impossible. The near lift has magnitude below c−2/(21M). Thus it must use e=0 and be displaced inward. It cannot be another exception, since its displacement magnitude in integer units is at least 27·2/21>1. For an initial θ the sign at h is (−1)^(h/3). For c it is the opposite. It follows that for odd p all cumulative offsets to other sensors must be even in units of three. Equivalently the sole odd gap enters the exceptional sensor. For even p all offsets must be odd in these units, requiring exactly two odd gaps, directly before and after that sensor.

For completeness the correction to add to the strict count for each eligible anchor is below. Let U and V be B for the incoming and outgoing gaps. Multiply each expression by the product of (B+6)/7 on all other gaps.

- Sole odd incoming gap: −2(U+15)(5V+2)/49.
- Two odd gaps flanking the anchor: +8(U−6)(V+1)/49. Sum over both anchors when there are only two gaps and both are odd.

To verify, every intervening even gap has |u|=(B−1)θ and e=0. With a sole odd gap, incoming |u|=(U+1)θ−1. The two outgoing cases have u=(V−1)θ for e=0 or u=Vc+θ for e=1, giving combined weight (5V+2)/7. With two odd neighbors incoming |u|=(U+1)θ and outgoing u=Vc−θ for e=1. Substitute in the transition weight and double for reflection. All these forced states satisfy their required bounds. This also shows the correction is exhaustive.

A binary circular word with fewer than three instances of either symbol equals its reversal up to rotation: for two, reverse the two intervening runs and rotate. Otherwise p is zero or at least three. Hence for every genuinely chiral binary word there are no corrections. Each sector uses only two 2×2 matrices. Trace of a binary product is invariant under reversal: rotate an adjacent repeated letter into position and reduce its square by Cayley–Hamilton. Both shorter words satisfy the identity by induction. A cyclic word without repeated neighbors alternates and is already reversible. This establishes the mirror equality.

### Checks

mirror.py 3 11 → mirror.txt and mirror.py 12 20 → mirror_more.txt compare (a,a,b,a,b,b) and its reverse at all 1≤a<b with a+b=3..20, using exact integers and the independent periodic partition. binarytrace.py → binarytrace.txt checks the six pairs in that scan having both gaps divisible by three. For example at g=3 the even matrix has rows (237,240),(112,128) and the odd one (27,24),(0,16). exacttrace.py → exacttrace.txt checks the full correction for every rotation class of at least two selected sensors on circles of 2–10 lattice sites (width 6–30 trits). All 241 checks agree.
## THREE-024. A two-state formula for arbitrary placements

Change the common tolerance to floor(N/8), so L=2 floor(N/8). Every positive gap is now allowed. For a gap g set B=3^g, ε=(−1)^g and t=ε B. Use

    E(g) = (1/16) [[5t²+2t+9, 5t²−2t−3],
                   [2t²+4t−6, 2t²−4t+2]]
    O(g) = [[B, 3(B−ε)/4], [0, (B−ε)/2]].

For two or more retained rows, the exact number H of ambiguous ordered distinct pairs is trace of the ordered E product minus trace of the ordered O product, plus the correction below. With exactly two odd gaps, for every adjacent ordered pair of odd gaps of radices U,V add

    (U−3)(V+1)/4 times the product of (B+3)/4 over remaining gaps.

Otherwise add zero. For two odd gaps alone both cyclic adjacencies enter. The matrices give constant state size and linear arithmetic work in the number of sensors once powers are available. Integers have O(n) bits. No preprocessing over masks is needed to evaluate a specified placement.

To derive the matrices replace θ,c in THREE-022 by 1/4,5/12. Multiplication by B now carries both sets of endpoints to ±1/4 modulo one for every g. The strict positive intervals are (0,1/4) and (5/12,3/4). For target (l,h) equal to either of these intervals or its negative, the first source sums 3(C−v) from ceil(−l) through floor(B/4−h). The second sums 2(C−v) from ceil(B/12−l) through C−1. Empty sums vanish. These follow from interval coverage using C=B/3. All lower indices are nonnegative, since l≤5/12 and B≥3. In the first row the possible extra term v=C is zero. Substituting B=3 or 9 modulo 12 and summing the two arithmetic progressions gives E by adding reflected targets and O by subtracting them.

For odd n, L=M/4−1 and the integer test equals the strict test: 5M/12 has fractional part 2/3 and the lower cutoff is 5M/12+1/3. For even n, L=M/4−1/2 and 5M/12 has fractional part 1/6. There is just one exception up to reflection: x=5/12−1/(6M), e=1. At offset h to another sensor the displacement is −3^h/(6M), of magnitude ≤1/18. The other lift has magnitude ≥3/4−1/18>2/3, and the near lift can only use e=0. It must be inward, forcing odd cumulative offsets, so exactly two odd gaps flank the exceptional row. For incoming gap U the forced digit is u=(U+1)/4 of weight (U−3)/4, which vanishes for U=3. For outgoing V the digit is u=5V/12−1/4 of weight (V+1)/2. For every intervening B the digit is (B−1)/4 of weight (B+3)/4. Include both signs. This gives the correction. The same binary trace argument as THREE-022 implies mirror equality for any gap word using at most two sizes, now without a divisibility restriction.

quarter.py and quartercheck.py → quartercheck.txt compare against THREE-004 on every rotation class with at least two survivors through width 9. The code uses the defining sums, independently of the expanded matrices.

## THREE-025. One integer identifies an oriented triple at every width

Fix n≥3 and exactly three surviving ordinary rows. Knowing H at tolerance floor(N/8) recovers the cyclic gap sequence up to rotation, including its orientation. The following derivation gives an explicit inverse. It uses the exact count over all pairs. Obtaining that count from samples is a separate problem.

Sort gaps as a≤b≤c. Put x=(−3)^(-a), y=(−3)^(-b), z=(−3)^(-c), and F=4096 H/N². Then at n≥12 the following bounds hold for either circular order:

    R1 = (F−343)/x
    R2 = (F−343−126x−91x²)/y
    31 ≤ R1 ≤ 380,    77 ≤ R2 ≤ 321.
    If n≥3a+6: R1≥31 for a=1, ≥94 for a=2, ≥79 for a≥3.

For a≥2 the first lower bound improves to 41. For a=1 use 31≤R1≤244. For a=3 use R1≤249.

Thus the sign of F−343 fixes the parity of a. Two possible a values of that parity differ by at least two. If they compete, the smaller satisfies n≥3a+6. In its scale a larger candidate contributes at most 380/9, less than 79. When the smaller is 1 the competing a=3 contributes at most 249/9<31 and a≥5 at most 380/81. These intervals isolate a. Subtract its known contribution. The same parity argument isolates b since 321/9<77. Now c=n−a−b. The candidate power ranges can be located by binary search on exponent for each parity and a constant number of endpoint cases.

To orient three distinct gaps, let X,Y,Z be (−3)^g in their actual order. The strict count minus the reversed strict count is

    −(3/32)(X−Y)(Y−Z)(Z−X).

Indeed the odd products are triangular, and expansion of the even traces gives this alternating cubic (the repeated monomials cancel). The correction can only matter if two gaps are odd. Rotate to odd, even, odd with positive radices A,B,C. The absolute correction difference is |C−A|(B+3)/4. Its ratio to the strict magnitude is 8(B+3)/(3(A+B)(B+C))<1 since A,C≥3 and B≥9. Therefore it cannot erase orientation. With repeated gaps there is just one circular order.

### Finite certificate for the unbounded ranges

triplecert.py → triplecert.txt supplies a rational interval computation covering all n, together with explicit enumeration at n=3..11. Here are the precise steps. In the normalized trace each even factor becomes

    [[5,5],[2,2]] + x [[2,−2],[4,−4]] + x² [[9,−3],[−6,2]]

with x replaced by the appropriate reciprocal power. Subtract 4096 |xyz| [1+(1−x)(1−y)(1−z)/8] for the odd trace. When two gaps are odd add 256 |xyz| times the product of 1+3x at the incoming odd and the even position, and 1−x at the outgoing odd position, always with the local variable. This polynomial has constant term 343, single-variable terms 126x+91x² and cyclic counterparts.

Let d=b−a, h=c−b. A monomial x^i y^j z^k divided by x becomes signed powers at exponents (i+j+k−1)a, (j+k)d, kh. For R2 replace j+k by j+k−1 after deleting the pure x and constant terms. All powers are nonnegative. Treat a,d,h independently by their exact integer value below six and by either even ≥6 or odd ≥7 above it. For a positive power e in a tail class starting at r, bound its magnitude by [0,3^(−er)], retaining its sign from parity. A zero power is exactly one. Multiply interval endpoints and add bounds. Drop only wholly finite classes with 3a+2d+h<12. The output rounds down minima and up maxima; the True flag means 2d+h≥6. The R2 rows group by min(a,3), min(b,4). This explains the complete range calculation without any width cutoff. The script also evaluates all 512 ordered triples of individual gaps 1..8 against quarter.py. THREE-026: triplecert_initial.py initially used 1024 instead of 256, missing the remaining gap factor's division by four. The (1,2,3) assertion failed at 167723008 versus 4096·40732, prompting the correction above.

### Reproduction addendum for THREE-014 through THREE-023

The following completes the finite census. Counts of nonempty masks up to cyclic rotation are independently checked by reconcile.py → reconcile.txt. The degree-zero residue separates every class through width 30 except one pair each at 27 and 30. At 30 the 35792567 representatives include masks 17072713 and 17076745, both with exact H=281232566458715173610143920 by exacttrace.py (called from reconcile.py). Their gaps are (6,3,6,3,3,3,6) and its reflection up to rotation. The two transfer implementations agree on all overlapping saved samples (cross.txt). The complete LM10 run also succeeded without the artificial memory limit: LeanMachine/LM10/lean-check Wiring.lean → Wiring.log reports the same three axiom lists as Core.log. This resolves THREE-018.

    python3 -B fingerprint.py 25 26 7 0 | ./stream > stream_extension.txt
    g++ -O3 -std=c++17 halves.cpp -o halves
    python3 -B halves.py 3 18 | ./halves > halves_small.txt
    python3 -B halves.py 19 26 | ./halves 13 > halves_cross.txt
    python3 -B halves.py 27 29 | ./halves 13 > halves_large.txt
    python3 -B halves.py 30 30 | ./halves 14 > halves30.txt
    python3 -B compare.py halves_small.txt halves_cross.txt > cross.txt
    python3 -B reconcile.py > reconcile.txt

## THREE-027. Arbitrarily many layouts share the same count, even after reflections

For any two distinct positive gap sizes a,b use the tolerance of THREE-024. Start with the one-letter word 1. At each round leave every 0 unchanged and simultaneously replace every 1, choosing either 001011 or 110100 globally for that round. Interpret 0 as gap a and 1 as gap b. After k≥1 rounds the family has

    2^k rotation classes,  2^(k−1) dihedral classes,
    3^k copies of b and 3(3^k−1)/2 copies of a.

Every layout gives the same number of ambiguous ordered pairs. If a,b are multiples of three they also tie under the distinct tolerance of THREE-022. These coincidences therefore survive a second scale of observation. This does not imply identical full histograms.

Indeed all words at each depth agree in trace for *every* two integer 2×2 matrices. Induct on depth. With the last substitution fixed it simply supplies a new pair of matrices for evaluating the preceding words. Reversing a substituted word complements all substitution choices and leaves trace unchanged by binary reversal. This bridges the two last choices. Both letter counts are at least three, so the exceptional parity corrections vanish or no odd gaps exist. The two traces apply separately. Counting substituted digits gives the displayed multiplicities.

To decode the last choice from an oriented circle, in the forward substitution each singleton run of ones is followed after exactly one zero by a double run. The double run is followed after at least two zeros by the next singleton. The reverse substitution exchanges the roles. Thus the orientation is known and every six-letter replacement can be contracted uniquely, returning the preceding circular word. This gives 2^k distinct rotation classes. Reversal pairs complementary histories without a fixed history, giving the dihedral count. For a=1,b=2 and k=2, four rotation classes on 30 trits with 21 survivors have H=395864243789244795682 at tolerance floor(N/8).

Another example uses three arbitrary distinct gap sizes. Let P=(a,b) and Q=(c). The block orders PPQPQQ and QQPQPP agree by binary trace reversal and have three copies of each gap, eliminating the corrections. They are distinct under rotation because each a anchors a P, and under reflection because b follows a in both layouts but would precede it in a reflection. At (1,2,3) both counts equal 73869873109504. hierarchy.py → hierarchy.txt checks the substitution class counts through depth seven and both computed counts through depth four (gaps 1,2 at denominator eight, 3,6 at denominator seven), as well as the nine-sensor example.

## THREE-028. Formal binary trace reversal

Trace.lean → Trace.log checked via LeanMachine/LM10/lean-check with import LM10. BinarySensor.binaryTrace states reversal invariance for every Boolean list and two arbitrary 2×2 integer matrices. It tracks the trace with zero, one or two distinct additional leading factors, and uses the square and sandwich identities to propagate the match on appending a letter. The axiom report lists propext and Quot.sound. This covers the trace identity used by THREE-022, THREE-024 and THREE-027. The sensor-to-matrix reductions and the substitution parsing argument are given above.
## THREE-029. A common threshold reads the gap multiset through six sensors

At the integer **difference limit** A−2, let J count ordered distinct pairs with every retained difference at most that limit. It is an odd limit, realizable as an inclusive observation band of span A−2, for instance allowing errors from −(A−3)/2 through (A−1)/2. Let the number m≥2 of survivors and width n be known, and let g range over their cyclic gaps including repetitions. Then

    J = 5^m (9^(n−m)−3^(n−m)) − 4 sum_g (A−3^(n−g)).

Indeed shift every sensor as in THREE-010 and extract the constant term. The weight-six event has another survivor firing. For a sensor with incoming gap g all other sensors are silent exactly for pivots t>n−g. Sum 8·3^(t−1) over those t. Thus J recovers the integer sum of 3^(n−g).

For m≤6 that sum determines the multiset. Expand ordinary ternary, repeating an exponent for each digit unit. Recovering the original terms requires at most two splits replacing e by three copies of e−1 since the digit sum is positive and each split adds two terms. Each split changes exponent sum by 2e−3, and the required final exponent sum is (m−1)n. One split is therefore determined. With two splits there were at most two initial terms. From exponents e,f the possible split-height pairs are (e,f), (e,e−1), (f,f−1), with the single-root case immediate. Equal height sums force identical unordered height pairs, hence identical resulting terms. Seven can fail: (2,2,2,2,5,5,5) and (1,3,3,4,4,4,4) at n=23 give the same J=144767198184370028064. This concerns this statistic alone.

radixsum.py searches sorted lists of gaps 1..15. mask6.py → mask6.txt implements the decoder, checks all 27118 sorted lists of two through six gaps from 1..13, confirms the seven-sensor tie, and checks J by THREE-004 for sorted placements through width eight.

## THREE-030. The exceptional six-gap order is visible at degree two

Write H_j for the number of ordered distinct pairs exceeding the difference limit 2 floor(N/8) at exactly j retained rows. H_0 is H from THREE-024. Take the gap order (a,a,b,a,b,b) and subtract its reverse, writing Δ for this operation. Then ΔH_0=ΔH_1=0, yet ΔH_2 is nonzero whenever a≠b. Specifically with x=(−3)^a and y=(−3)^b let

    D = (3/32)xy(x−y)^3(x+y).
    ΔH_2 = D + (3/16)(x−y)^3 [a and b both odd].

To check the algebra, let D_k be the sum of H_0 over all deletions of k sensors, merging each removed boundary into its adjacent gaps. Each pair with j disagreements contributes binom(6−j,k−j) if j≤k. Evaluate D_k by THREE-024 and subtract reversals. Expanding the 6, 15 and 20 terms for k=1,2,3 gives ΔD_1=0, ΔD_2 as displayed and ΔD_3=D. For reproducibility resolve6.py → resolve6.txt collects each coefficient by powers of x and y/x in all four parity cases. At k=2 before division by 16^4 the degree-six part is 6144 x^6 times (q−2q²+2q⁴−q⁵), q=y/x. The odd-odd addition is 12288 x³(1−q)³. Binomial inversion gives ΔH_2. The first term is nonzero, and in the odd-odd case |xy(x+y)|>2, so cancellation is impossible. moments6.py → moments6.txt checks the deletion sums at all 28 pairs 1≤a<b≤8.

## THREE-031. Four sensors and the six-sensor classification

For four sensors at known n, H_0 alone reconstructs the layout up to rotation. For six sensors with the gap multiset known, H_0 identifies every order except precisely the pair of THREE-030 (for arbitrary a≠b). Thus **J, H_0 and H_2 recover every oriented six-sensor layout at every width**, by first finding the multiset, enumerating its circular orders and resolving the unique possible tie. These are count statistics, with no original positions supplied. A global rotation remains unobservable. This analysis adapts DRX-000122 FOUR-025's rank comparison method. FOUR's probability and maximal-gap-band statistics address a separate measurement model.

### Signed rank certificate

The comparison below verifies nonvanishing over infinitely many gap lengths by finite integer operations. Write r for the number of gaps. In 16^r H_0 expand the E product as a polynomial in t_i=(−3)^g_i using coefficient matrices T0,T1,T2 from THREE-025 in reverse degree order. The odd trace subtracts 16^r N + (−1)^n 8^r product(t_i−1). If two adjacent odd gaps require a correction, with j the outgoing odd gap, add

    4^(r+1) (t_j−1) product_{i≠j}(t_i+3).

For r≥3 there is at most one such j. Terms common to every comparison at the same n may be dropped: the uniform powers in the strict products depend only on r,n. Keep all terms of the correction including the constant. rankcheck.py → rankcheck.txt checks the expansion on 81,243,729 deterministic examples for r=4,5,6 respectively. THREE-032: qtree_initial.py omitted the uniform terms of the correction too. Its same-multiset trial (qtree_initial.txt) was superseded by qtree.py before comparisons between different multisets.

Rank the distinct gap lengths appearing in either of two candidate words, starting at zero. Enumerate rank multisets with no missing rank and keep every least cyclic representative. Distinct sorted multisets comparable coordinatewise cannot have the same total width and are excluded. Enumerate rank parities. Unequal total parity is impossible; otherwise each word's mode is its total parity and the correction index or absence. Test the polynomial difference once per distinct mode pair. For strictly increasing lengths h_i, put h_(−1)=0 and substitute t at rank i by the product through i of variables u_j=(−3)^(h_j−h_(j−1)). First take u_j=−3 times a free nonnegative power of −3. On an unresolved case with fixed parity take u_j=(−3)^s times a free power of 9, where s=1 for a parity change and 2 otherwise. This covers all possibilities even when the relaxed tree also includes unequal total widths.

At each recursive node remove common monomial factors. A lone term cannot vanish. A constant of strictly smaller 3-adic valuation than all other coefficients cannot cancel. Otherwise, if there is a constant split a variable of a competing term between 1 and the base times a new free power. Without a constant choose two variables and split on the ordering of their exponents. Use u_i=u_j w or u_j=base·u_i w for a free power w. These exhaustive partitions preserve the nonvanishing objective. Each successful tree terminates in the stated leaves. An arithmetic or tree-size bound sends a branch back for another run, never certifies it.

### Execution

Use python3 -B for scripts and g++ -O3 -march=native -std=c++17 for C++ (binary names equal the source stems). The missing operation is a multivariate signed-rank comparison over varying exponents. All inputs and returns are local.

- qtree.py 4 → qtree4.txt: 153 same-multiset mode tests, all closed. qdifferent.py 4 → qdiff4.txt: 7925 different-multiset orders and 94877 mode tests, all closed. Independent implementation qcases.py 4 → cases4.txt, ./rank < cases4.txt → rank4.txt. Its 13 referrals all close by ./rankretry rank4.txt < cases4.txt → rankretry4.txt.
- samecases.py 6 → same6.txt. ./ranksame < same6.txt → ranksame6.txt skips only the proved mirror 001011 versus 001101. It tests 19791 other order pairs, 155110 mode tests. The 14530 referrals passed to ./rankretry ranksame6.txt < same6.txt → ranksame6retry.txt. Its 2048 referrals passed to ./ranktight ranksame6retry.txt < same6.txt → ranksame6tight.txt. The last case, orders 034215 and 054123 with parity mask 17, closes in 1517 nodes via retry.py ranksame6tight.txt → last6.txt. The different programs vary coefficient capacity and the choice of tied monomials; the partition rule is unchanged. Rank digits are concatenated with most significant printed position first. Parity bit i denotes rank i.
- rank.cpp and ranksame.cpp use 128-bit checked coefficient merges and carry powers of three separately. makeretry.py produces rankretry.cpp with 24 balanced radix-3^16 limbs. maketight.py produces ranktight.cpp with a wider exponent field and reversed packing order for the six-rank cases. All unresolved returns are preserved. The C++ field named fail indicates referral, not an application-level counterexample or a native control.

### THREE-033. No prior count required

Even if m is unknown, J first determines m at any n≥2. Let F_m=5^m(9^(n−m)−3^(n−m)). For 2≤m<n the statistic lies between F_m−4mA and F_m. The drop F_m−F_(m+1) is at least 6·5^m·3^(n−m−1)>4mA, using 6(5/3)^m>4m (immediate at m=2, then induction). When m=1 the shift removes 4A+2 by THREE-010, still less than the drop, which is at least 10A. The empty mask gives F_0 and full mask F_n=0. Thus scan disjoint intervals before applying THREE-029. For m=0,1 the mask is already fixed up to rotation. For m=2 the multiset is enough.

### THREE-034. Formal orientation check

Orientation.lean → Orientation.log checks the Vandermonde identity in THREE-025 after scaling each even matrix by 16. GapSense.oriented also rules out a cancellation by the integer rounding term for odd-even-odd gaps, using positive radices a,c≥3, b≥9 and a≠c. GapSense.triangular checks the odd-sector symmetry. The companion GapSense.vandermonde49 covers the strict seventh-denominator transfer. In the latter case for t=(−3)^g the scaled even entries in row order are 16t²+3t+30, 16t²−4t−12, 8t²+12t−20, 8t²−16t+8. This follows from the interval sums in THREE-022, with first source v from ceil(−l) through floor(2B/7−h), second from ceil(B/21−l) through C−1 for target (l,h), substituting B=6,15 modulo 21. The odd sector is upper triangular with rows (B,6(B−ε)/7), (0,4(B−ε)/7), ε=(−1)^g. The formal checks address the polynomial identities and inequality. The derivation of the sector entries from sensor thresholds is separate.
## THREE-035. The sample cost of measuring sign cycles

What if an aggregate query in THREE-012 cannot return exact counts? Suppose each trial chooses any subset of labeled sensors, then receives **only one bit** saying whether all selected sensors fire on a fresh pair of independent uniform words (equal words allowed). Neither word, the individual responses nor a shared random pair across queries are available. The signs stay fixed. For n≥4 and 0<δ≤1/4 the minimax number of trials for recovering the whole normalized sign representative with error at most δ is

    Θ(9^n n² log(n/δ)),

even allowing adaptive randomized choices. This is a fixed worst-case trial budget, with no calibration data. Only trial count is charged. An exact aggregate, an individual labeled response to a chosen input, and a sample of a hidden pair have sharply different information costs in the same measurement system.

For a query of k≥2 rows, THREE-012 gives Bernoulli mean p±h, where

    p=(4/9)^k,    h=(2/3)^k 3^(−n),    h²/p=9^(−n),    h/p≤2^(−n).

The last two identities and bounds explain why using a larger subset cannot improve the order of the signal relative to sampling noise.

For an upper bound use the D=(n−1)^2 pair and triple queries of THREE-012. Repeat each ceil(5·9^n log(D/δ)) times. Decide the sign by comparing the sample mean with p. For Bernoulli mean μ, the centered log moment generating function at ±t is at most μ(exp(±t)−1∓t)≤μt² for 0≤t≤1, by log(1+x)≤x and the exponential series. With t=h/(2p) and μ≤9p/8, a one-sided exponential moment bound gives error ≤exp(−7r h²/(32p)) after r samples. Sum over D. Exact integer counters suffice by comparison with the rational threshold. The schedule needs no distribution fitting or preprocessing over words.

For a matching lower bound fix the first row and diagonal positive. Allow only the signs on directed edges of forward distance strictly greater than n/2 with both endpoints nonzero to vary. These give d=(n−2)floor((n−1)/2) independent bits, since for each allowed distance exactly two starts touch zero. Every cycle uses at most one such edge because its forward lengths sum to n. A query thus distinguishes at most one neighbor of a fixed design x in this d-dimensional cube. Singleton and empty queries carry no information. For either order of the two Bernoulli laws the relative entropy is bounded by

    (2h)²/[q(1−q)] ≤ 6·9^(−n),   q=p±h,

by log u≤u−1, q≥7p/8 and 1−q≥7/9. In the adaptive transcript likelihood ratio, policy probabilities cancel given a common history. Summing conditional expected log ratios over time, then over all single-bit neighbors of x, therefore costs at most 6T·9^(−n) in T trials. Randomization is handled by including the random seed.

Let q_xi denote the probability under neighbor i of x of outputting x. Grouping transcript probabilities by the event “output x” gives relative entropy at least (1−δ)log(1/q_xi)−log 2, by the log-sum inequality and binary entropy bound. Over all directed neighbor pairs the mean q_xi is at most δ/d since at each true design its distinct wrong-neighbor answers together have mass at most δ. Convexity of −log gives

    T ≥ d·9^n [(1−δ)log(d/δ)−log 2]/6.

This gives the order including the logarithm for simultaneous recovery. samplebound.py → samplebound.txt checks the signal identities and entropy upper bound by exact fractions through n=40 and all query subsets for the directed-edge property through n=12. No sample timing is inferred from these algebra checks.

## THREE-036. Five sensors from one integer

With n known and exactly five survivors, H_0 at tolerance floor(3^n/8) determines the whole oriented layout up to rotation. Together with THREE-025 and THREE-031 this gives a single-count inverse at three, four and five sensors. Reconstruction may enumerate all cyclic positive compositions of n of the specified length, evaluating THREE-024. For five sensors this uses O(n^4) integer arithmetic operations including the linear power table. These are feasible costs. The exact population measurement itself is separate. The six-sensor family of THREE-030 is a sharp obstruction to continuing the H_0 statement from five to six.

The signed rank certificate in THREE-031 applies without alteration. qtree.py 5 → qtree5.txt closes 4215 common-multiset mode tests. Different multisets use

    python3 -B qcases.py 5 > cases5.txt
    ./rank < cases5.txt > rank5.txt
    ./rankwide rank5.txt < cases5.txt > wide5.txt

The 7168 interleaved rank patterns give 1113227 distinct circular-order comparisons and 15747418 correction/parity mode pairs. The first pass sent 25350 cases for wider calculation. All 25350 closed (1002604 nodes in wide5.txt). rankwide.cpp is ranktight.cpp with a 128-bit unsigned exponent key for up to ten ranks, compiled as in THREE-031. The main result uses only those closed trees. Auxiliary implementation checks are indexed separately.

## THREE-037. Sparse hidden pairs change the sample complexity from exponential to polynomial

Keep the hidden one-bit trial of THREE-035 but allow the instrument to choose any **i.i.d. symmetric trit-difference law** per query, independently of the unknown signs. Past replies may influence both this choice and the selected rows. For n≥6 and 0<δ≤1/4 the new optimal worst-case trial count is

    Θ(n^5 log(n/δ)).

The benefit comes from keeping most trits unchanged in the hidden comparison. The selected rows may be repeated while the instrument draws new words. The recovery target remains the normalized sign representative. Only the one-bit response is delivered. This differs from the chosen, visible-input model of THREE-013.

Let z be the probability of zero difference and p the probability of absolute difference one. Each nonzero magnitude uses equiprobable signs. These laws are realizable by independently drawing a legal ordered trit pair for each difference. For k selected rows, the success probability is

    (1−z−p/2)^k + C_J (p/2)^k z^(n−k),

where C_J is the cyclic sign product. This is the same support argument as THREE-012. All rows could be treated independently except when exactly the selected positions have units and every other difference vanishes. sparsecheck.py → sparsecheck.txt compares the formula with explicit weighted legal trit pairs via SAMcalc at n=2..6, two laws and two seeded matrices per width, every nonempty selected subset.

**Upper bound.** Choose p=1/n and z=1−p, with no twos. For pairs and triples, write b=(p/2)^k. The two means differ from b by at least b/4 since (1−1/n)^n≥1/4 (monotonicity follows by differentiating x log(1−1/x)). Both means are at most 2b. In the centered moment argument of THREE-035 take t=1/16, obtaining error at most exp(−r b/128) after r repeats. Thus ceil(1024 n³ log((n−1)^2/δ)) trials per query suffice.

**Lower bound.** Fix anchor signs and all entries except symmetric pairs S[i,j]=S[j,i] between nonanchor vertices which are not neighbors on the original circle. This gives d=(n−2)(n−3)/2 independent bits. Singletons and pairs carry no information on this cube. The all-row query also carries none, because its edges join neighbors. For 3≤k<n, a query can distinguish at most k one-bit neighbors. Write l=n−k. If p or z vanishes the responses do not distinguish them. Otherwise either Bernoulli parameter q satisfies

    q ≥ (p/2)^k (1−z^l),       1−q ≥ z.

The first inequality follows from the mean formula, the second because a zero at one selected digit prevents firing. Using 1−z^l ≥ l(1−z)z^(l−1) ≥ l p z^(l−1), the sum of relative entropies against all neighbors per trial is at most

    4 k (p/2)^k z^(l−1)/(l p).

For k≤n/2, p^(k−1)≤p² and z^(l−1)≤exp(−p(l−1)), giving O(n^−3) uniformly by maximizing the quadratic times exponential and using k/2^k≤1. For k>n/2 use p,z≤1 and l≥1 to obtain O(n·2^(−n/2)), also O(n^−3). Summing adaptively and applying the directed-neighbor argument in THREE-035 gives the stated lower bound. Each trial is charged equally here. Producing full pairs explicitly costs O(n) trit draws per trial; generating just changed positions can instead use a binomial count and a uniform subset, with expected count one under the proposed law.

This suggests an experimental choice: for hidden sign calibration with adjustable independent inputs, use one changed trit in expectation. It greatly raises the chance that a pair or triple is a complete support cycle. The price is changing the source distribution, so the resulting frequencies must use the new formula.

## THREE-038. Designing a sparse trial for sign discrimination

For more precise trial design, fix one query size 2≤k<n. Compare the two possible Bernoulli output laws by their Hellinger affinity ρ, the sum of the square roots of corresponding probability products. Independent repeats multiply affinities; the likelihood decision with equal priors has each error probability at most ρ^r after r identical trials, by bounding the smaller likelihood by the geometric mean. Use the dimensionless objective 1−ρ. This is a per-query discrimination criterion, separate from minimizing the whole adaptive budget in THREE-037.

With b=(1−z−p/2)^k and h=(p/2)^k z^(n−k), the objective is

    f(b,h)+f(1−b,h),    f(t,h)=t−sqrt(t²−h²)=h²/(t+sqrt(t²−h²)).

For fixed unit probability p>0 no twos are needed. Increase z to 1−p. The first term increases since b decreases and h increases. For the second term h/(1−b) is nondecreasing: 1−b is a nonnegative concave function of z with nonnegative intercept, so (1−b)/z is nonincreasing. Use f(t,h)=h·(h/t)/(1+sqrt(1−(h/t)²)). Zero signal at an endpoint is interpreted by continuity.

With k fixed and p=c/n, the scaled objective n^k(1−ρ) tends to

    G_k(c)=(c/2)^k [1−sqrt(1−exp(−2c))].

This follows from h/b=(1−p)^(n−k) and the second term being O(b²). The limit is uniform on bounded c intervals. Optimization also passes to the limit: f(b,h)≤b(1−p)^(2(n−k)), and f(1−b,h)≤h²/(1−b). These bound the scaled tails by a constant times c^k exp(−c) for n≥2k. With s=sqrt(1−exp(−2c)), the stationary equation is c=k s/(1+s). The right side is strictly concave, grows like k sqrt(2c) at zero and is bounded, giving one positive intersection. The derivative of log G is k/c−(1+1/s), so this intersection maximizes the coefficient. Optimal finite-width choices therefore have n p tending to this root.

SAMcalc 4.0.0 TernaryBall, scale 220 trits, native_exp and outward sqrt gave these brackets (affinity.py → affinity.txt, 150 rational bisections and both endpoint signs retained):

| k | maximizing c | gain G(c)/G(1) |
|---|---|---|
| 2 | (0.96042325414339, 0.96042325414340) | (1.00151316,1.00151317) |
| 3 | (1.48004953971194, 1.48004953971195) | (1.21366839,1.21366841) |

For triples, c=1.5 comes within 0.026 percent of the optimum in this asymptotic criterion. A simple proposal is expected changes k/2 for the pair and triple queries. The file includes finite-width deficits at n=6,12,24,48,96 for uniform inputs, one expected change and k/2 expected changes. Raw integer endpoints use denominator 3^scale. These are calculated intervals, independent of the bisection's analytic uniqueness argument.

## THREE-039. Targeted hidden pairs attain quadratic cost up to a logarithm

Allow arbitrary joint choices of the difference magnitudes on each trial, conditional on earlier replies, with independent fair signs given the magnitudes. Keep the hidden-pair, one all-fire bit response of THREE-035. The minimax worst-case number of trials is Θ(n² log(n/δ)) for n≥5 and 0<δ≤1/4. The ability to select physical positions changes which cycles a sample can reach.

Force units on the pair or anchor triple J and zeros everywhere else. When its sign product is negative the answer cannot fire. Otherwise it fires with probability 2^(1−k)≥1/4. Repeat each query ceil(log((n−1)²/δ)/log(4/3)) times and declare positive on any hit. Use the decoder of THREE-012.

For the lower bound take the long-edge cube from THREE-035 with all other signs positive. Only support exactly J consisting of units can expose the cycle product. For any other magnitudes, selected unit-sign relations either form paths or some selected zero prevents acceptance. In a query touching an unknown edge whose true sign is negative, let w be the probability of the informative magnitude event. Success has probabilities α and α+w·2^(1−k) before and after flipping that edge, where α≤1−w. The likelihood ratio from the negative side is at most two for either response of positive probability. No query can touch a second long edge. Thus relative entropy against all neighbors obtained by flipping a negative bit sums to at most log 2 per trial. Use the directed argument of THREE-035 only on negative-to-positive cube edges. There are d·2^(d−1) of them and the average probability of the specified wrong output is at most 2δ/d. Therefore

    T ≥ d [(1−δ) log(d/(2δ))−log 2]/(2 log 2).

Neither the lower nor upper bound requires observing the drawn signs. Allowing the observer to know the actual full pair would change the query model.

## THREE-040. Working calibration experiments

hidden.py → hidden.txt, hidden8.json, hidden16.json, hidden32.json, hidden64.json. SAMcalc 4.0.0 native_log and TernaryBall square roots at scale 220 enclose the Hellinger repetition count and determine the likelihood cutoff. Use r=ceil(log(100(n−1)^2)/(−log ρ)) per subset (take the ceiling of the upper enclosure). For two positive means l<h, decide positive at hit count at least ceil(r log((1−l)/(1−h))/(log(h/l)+log((1−l)/(1−h)))). The endpoint ceilings agree. For l=0 require one hit. These are sufficient budgets for total error ≤1%, with the same affinity rule applied to all three protocols. They are not claims of finite minimum trial counts.

| Width | Uniform plan | Sparse plan, p=k/(2n) | Targeted plan |
|---|---:|---:|---:|
| 8 | 30,450,525,812 | 3,910,102 | 1,960 |
| 16 | 7,133,636,710,341,421,170 | 273,271,920 | 10,830 |

The sparse and targeted width-eight experiments both recovered the sign representative, as did the targeted width-sixteen experiment. The other entries, including widths 32 and 64 in hidden.txt, are planning calculations. With seed 122 a fixed hidden matrix is drawn per width. For sparse trials, if any selected digit is zero, the reply is zero for every matrix. Simulate that branch exactly by one uniform draw on (2n)^k outcomes, of which k^k qualify for individual signed-row evaluation. On a qualifying trial use independent fair selected units and the prescribed law elsewhere. For targeted trials only selected units are present. Each simulated difference is a legal balanced word against zero, and SAMcalc trits_to_int evaluates the requested signed rotations. Only accumulated all-fire hits enter the estimator. The JSON preserves input signs, subsets, counts, eligible trials, numerical bounds, thresholds and decoded outputs. The simulation illustrates recovery and the differing trial budgets; the error guarantee is analytic.

## THREE-041. Every coefficient in constant transfer dimension

At floor(N/8), the two-state formula extends to the entire disagreement histogram with arithmetic work O(m²) for m sensors, or O(m) for any fixed low-degree prefix. Let H_0(T) count pairs passing just the retained tests in a subset T of the sensor set. For the full set,

    H(z)=sum_T H_0(T) z^(m−|T|) (1−z)^|T|.

Indeed a pair missing j tests can only keep a subset of its m−j passing tests. Its total weight is z^j. To avoid enumerating subsets, express each gap matrix as a sum of constant matrices times λ^g. E uses λ in {1,−3,9}, O uses {3,−1}. For the correction take the coefficient of y in the trace of a product of

    C(g) = [[even(g)(B+3)/4, odd(g)(B−3)/4],
            [y odd(g)(B+1), 0]],

where even and odd are indicators. A closed path with one y uses one adjacent odd pair and otherwise only even gaps. This realizes exactly the correction in THREE-024, including two possible anchors on a two-gap circle. This matrix uses λ in {1,−1,3,−3}.

For a family with coefficient matrices V_i at λ_i let V have block (i,j)=V_i, and D be block diagonal with blocks λ_i I. Trace the ordered product of

    [(1−z)V + z I] D^g.

Inactive positions concatenate adjacent powers of D. For nonempty T expanding the block indices at active positions gives the desired trace (up to cyclic rotation of gap assignment). Subtract the odd sector and add the y coefficient for C. Treat empty and one-sensor subsets separately by replacing their raw traces with N²−N and 2NL−L(L+1), respectively, since one sensor permutes an N-element integer interval. The corresponding weights are z^m and m z^(m−1)(1−z).

profile8.py implements this using matrices of dimensions 6,4,8 scaled per step by 16. Keep exponents of y through one and z through the desired degree. After tabulating powers (binary exponentiation costs O(sum log(1+g)) integer multiplications), a prefix through degree j costs O(m(j+1)) operations and O(j+1) working integers apart from stored powers. Integer sizes are O(n). profilecheck.py → profilecheck.txt agrees with THREE-004 on all 144 nonempty rotation classes of widths 1–9. Four seeded larger checks with 6,12,24,48 sensors agreed on both the degree-two prefix and the constant term computed separately. Measured times in the log cover the two local profile calls.

## THREE-042. Executable inverse

recover_layout.py exposes decode(n,J,H0,H2) for zero through six active sensors, returning the least rotation of the gap tuple. The engine-independent search over sorted gaps is replaced by the two-split inverse. At most 6! permutations need be generated; cached distinct circular orders are evaluated using THREE-024. The degree-two prefix from THREE-041 resolves the remaining tie. Input counts are exact. Forming counts from experiments is outside this decoding cost.

At n=9 both (1,1,2,1,2,2) and its reverse have J=10916262 and H_0=2279774. Their H_2 counts 67302618 and 67276374 select opposite orientations. See layouts.txt. layoutcheck.py → layoutcheck.txt regenerated all supplied counts via THREE-004 for every allowed rotation class through width nine, starting at two, including empty masks. All 142 recovered. largecheck.py → largecheck.txt formed and decoded four constructed examples through width 3003. The latter uses the same formulas in both directions and tests arithmetic scale. It does not enumerate those word populations.

## THREE-043. Sharp three-sensor spacing

For n≥6 the minimum separation of distinct H_0 values on three-sensor rotation classes is attained by a tight mirror pair. Write (d,e)=(1,1),(1,2),(2,1) according as n modulo three is 0,1,2. Set a=(n−2d−e)/3. The gaps are a,a+d,a+d+e and their reverse. The spacing is

    Δ_n = N·(4/3 if 3 divides n, else 28/9)
          − [n even] · |C−A| (B+3)/4,

where for even n, A,C are the two odd-gap radices and B is the even-gap radix of this minimizing triple. Hence a real error of magnitude strictly below Δ_n/2 in the measured count is correctable by nearest value. The midpoint is a matching obstruction.

For an arbitrary mirror pair with sorted gaps a,a+d,a+d+e the absolute signed Vandermonde divided by N is

    (3^d−(−1)^d)(3^e−(−1)^e)(1−(−1)^(d+e) 3^(−d−e)).

The listed choices minimize the strict formula. Indeed the residue of 2d+e fixes which of the three cases is allowed. All other products of the first two factors are at least 64, the last factor at least 8/9, and the correction reduces the strict difference by at most 2/9 as in THREE-025. Therefore another mirror separation is ≥(3/32)·64·(8/9)·(7/9) N > (28/9)N. For the listed triples the correction has opposite sign to the strict difference whenever it occurs.

Different sorted multisets have still greater separation at n≥12. By the bounds of THREE-025, changing a gives |ΔF|≥3·3^(−min a), since a candidate of like parity at least two larger loses a factor nine (the closest bound is 31−249/9>3). With a fixed, changing b gives |ΔF|≥41·3^(−min b) by 77−321/9>41. As min a≤n/3 and min b≤(n−1)/2, multiplying by N²/4096 puts either lower bound above (28/9)N. spacing.py → spacing.txt enumerates all sorted triples and orientations for n=6..11 to complete this argument, and independently checks through width 90.

## THREE-044. How much sampling resolves orientation?

Each trial now reports only whether a fresh uniform ordered **distinct** word pair passes all three retained sensors at floor(N/8). The unknown is the three-sensor layout up to rotation. For T/N²→t with 0<t<∞, along any one residue class modulo three, the optimal worst-case probability of correct recovery tends to

    Φ(κ sqrt(t)/(2 sqrt(p₀(1−p₀)))),
    p₀=343/4096,   κ=4/3 if 3 divides n, else 28/9,

where Φ is the standard normal CDF. Thus the closest exact-count result has a quantitatively different price when only sampled.

Indeed the trial probability is H_0/(N²−N). The spacing bounds for unequal multisets times N in probability units tend uniformly to infinity, so choosing the nearest mean makes errors to any such class negligible by the variance bound. For mirror pairs whose spread d+e grows, the same holds by the Vandermonde formula. Along any subsequence of bounded spread, pass to fixed d,e. All three gaps diverge and the normalized polynomial in THREE-025 gives probabilities approaching p₀. Their separation times N has limit at least κ, attained for the tight pair because the rounding correction divided by N tends to zero. The binomial central limit theorem at the midpoint gives the displayed worst-case lower bound on success for nearest-mean decoding. Conversely use equal priors on the tight two alternatives. Their likelihood cutoff in sample-mean units is the midpoint up to O(N^−2) by Taylor expansion of the two logarithms at their midpoint (probabilities bounded away from zero and one). The same normal limit upper-bounds minimax success. The argument covers positive finite t; it does not assert a two-hypothesis limit for arbitrarily small sample sizes.

gaussian.py → gaussian.txt uses SAMcalc 4.0.0 native_pi and TernaryBall at scale 170 to enclose the asymptotic 95% design point. The menu lacks a standard normal quantile operation. Integrating the exponential series on [0,x], x≤2, brackets the CDF between partial sums through terms 81 and 82 by alternating tails. The script retains both endpoint signs of 120 bisections. The required limiting T/N² is approximately 0.46707843912244 when n is a multiple of three and 0.08578991738984 otherwise. These are asymptotic constants.
## THREE-045. A better bit: parity alone retains the whole triple

Instead of recording whether all three sensors passed, record whether the number K of disagreements is even, at the same tolerance floor(N/8). **The single population count of this bit also identifies the oriented three-sensor layout for all n≥3.** The least separation of these even counts is exactly 4Δ_n for n≥10.

For a specified triple let P count the even events. Let H(i) denote the all-pass count for two sensors separated by gap i, and H(single) the single-row count. Counting how many surviving subsets each pair passes gives

    P = 4H_0 − 2 [H(a)+H(b)+H(c)] + 3 H(single).

In particular the mirror difference is multiplied by four. For completeness, set G=1024(P−3H(single))/N². With the sorted a,b,c and x,y,z of THREE-025, its constant and pure x terms are −833−18x−13x². This follows by taking the normalized polynomial F of THREE-025 and subtracting eight times the normalized two-gap even-minus-odd expression at each split (x,yz), (y,xz), (z,xy). For each split use the same two even matrix polynomials and subtract 256/N and 64(1−x)(1−yz)/N in the first example. If both split gaps are odd add 64[(1+3x)(1−yz)+(1+3yz)(1−x)]/N. The other splits permute variables.

For n≥49 use U=(G+833)/x and V=(G+833+18x+13x²)/y. The same exact exponent-class arithmetic as THREE-025, now treating a,d=b−a,h=c−b exactly below nine and by parity tails from nine and ten, gives these enclosures. evencert.py, evenbounds.py, evenverify.py → evenverify.txt include all classes with at least one tail, which suffices since 3a+2d+h≤48 otherwise.

| a | U | V | V if h≥4 |
|---|---|---|---|
| 1 | [75,76] if b=1, otherwise [−42,−4] | [14,129] | [27,89] |
| 2 | [−54,−6.4] | [−72,−20] | [−40,−32] |
| 3 | [−28,−13] | [−23,−7] | [−12,−10] |
| ≥4 | [−55,−5], improving to [−39,−11] for n≥3a+6 | [−41,−11] | [−21,−17] |

The exceptional a=b=1 case is isolated by magnitude since 75/3>55/9. Otherwise signs distinguish opposite parities of a. With like parity, compare the smaller a to a competitor larger by at least two. The smaller's scaled magnitude exceeds the larger's by at least 1/4: use 4−28/9 (or 4−55/81), 6.4−55/9, 13−55/9, or 11−55/9 respectively. In the last case the larger candidate requires n≥3a+6. With a known, signs distinguish opposite parities of b. A competitor with b at least two larger requires h≥4 for the smaller candidate. The last column then exceeds the competing magnitude divided by nine by more than one. Thus unequal sorted triples have count separation at least N²·3^(−n/2)/4096, greater than 4Δ_n for n≥49. The mirror pair supplies equality for the minimum. parityspacing.py → parityspacing.txt covers n=6..50 by sorted adjacent differences. Widths 7,8,9 have smaller positive gaps of 15360,75336,9600 respectively. Width six matches 4Δ_6; widths three and four have one class and width five has two distinct values checked by evenverify.py.

## THREE-046. Optimal compression of a three-sensor sample to one bit

Assume the same trials as THREE-044, but let K be available to an instrument that can send just one bit, using any function of the current K chosen from the previously delivered transcript. No other private sample history is used. At T/N²→t>0, the minimax success limit on each residue class is

    Φ(κ sqrt(t I)/2).

For the entire per-trial count K, I=16777216/250047. For any single-bit policy optimized as above, I=16777216/262143, attained by transmitting parity every time. For the original all-pass bit, I=16777216/1287279. Hence parity retains 1323/1387 of the full information in this limit. At the same asymptotic success it needs **1387/6811 as many trials as all-pass**, about one fifth.

Here is the argument. For a triple and its mirror the exact difference of disagreement polynomials is ΔH_0(1−z)^3. They have identical marginals and identical sums of two-row pass counts. Expand THREE-041 for the three-row set to obtain the identity. At bounded gap spread all gaps diverge. The limiting probability of a single pass is s=7/16 from the one-row formula. Joint pass probabilities tend to s² and s³ by the leading even matrix (its rank-one numerator has trace 7). Therefore the four probabilities for K tend to p_j=binom(3,j)s^(3−j)(1−s)^j. The probability displacement is exactly the all-pass displacement times d=(1,−3,3,−1).

For the full K the quadratic information coefficient is sum d_j²/p_j. For an event B it is (sum_B d_j)²/[p(B)(1−p(B))]. parity.py → parity.txt evaluates all seven nonconstant partitions up to complements by rational arithmetic and finds the maximum at B={0,2}. It also checks the exact mirror identity and convergence examples via THREE-041. A randomized bit rule can be generated by a random choice of deterministic rule independent of the class given the past. Revealing that choice only helps; hence it suffices to bound deterministic partitions with known randomization.

The achievability argument of THREE-044 applies directly to parity by THREE-045. For full K, first use the all-pass count to identify the unordered gaps. Errors between different multisets vanish uniformly. Choose between mirror alternatives using the likelihood of the full counts (or the all-pass estimate for diverging spread). One need not know the asymptotic regime to implement this: the full likelihood ratio test has sum of its two errors no larger than the midpoint rule on the all-pass bit, so it too has vanishing errors when spread diverges. With bounded spread, Taylor expansion of the two categorical log likelihoods yields per-trial log ratio mean ±I D²/2+o(D²) and variance I D²+o(D²), D the absolute all-pass probability difference. This follows by expanding log(1+u) to second order; all limiting probabilities are positive. The centered increments are O(D), so the normal limit follows. For the tight pair, N D tends to κ, giving the upper bound by the equal-prior test as well.

For adaptive compression, apply the upper bound only to this tight pair. Let I_* be the best bit coefficient. For a partition with limiting coefficient I_B augment the transcript with an independent conditional Gaussian of variance one and mean ±D sqrt(I_*−I_B)/2 under the two alternatives. Keep the original policy, ignoring the added values. This can only improve discrimination. The augmented log ratio now has conditional mean ±I_*D²/2+o(D²), variance I_*D²+o(D²) and third absolute moment O(D³), uniformly over the finite menu of partitions (including constant rules of zero information). Expanding its conditional characteristic function at each fixed argument gives the same second-order expression at each step with a uniform o(D²) remainder. Iterating conditional expectation accumulates at most T·o(D²)=o(1) error. This gives the same Gaussian limit as the best fixed bit, and hence the asserted adaptive minimax upper bound. This statement concerns per-trial functions of K; cross-trial private encoding is outside the model.

## THREE-047. Direct population replay and certificate coverage

population.py → population.txt constructs the actual SAMcalc signed readings and traverses every unordered distinct pair, assigning weight two. It tests every mask at n=2..6 against the formulas for placement blindness, shifted thresholds, the common eighth-denominator histogram, the triple parity identity and the combined decoder. All 124 masks and 320 choices of an active reference agree. These use the ordinary rows directly, independently of the cell and two-state computations.

The early scans quarter_scan.py with arguments 4 36, 4 120, 5 50, 6 32 (q4.txt, q4more.txt, q5.txt, q6.txt) found no four- or five-sensor ties in range. The six-sensor scan found the binary reversals. The signed rank calculations establish the all-width statements in THREE-031 and THREE-036. As a second arithmetic implementation of the bounded-pass referrals from rank5.txt, retry_live.py rank5.txt → retry5.txt uses Python integers. All 25350 referrals close again in 4787852 visited nodes, without the fixed-width coefficient representation.

## THREE-048. A census of entire disagreement histograms

The six-sensor mirror discrepancy at degree two suggests retaining the full histogram instead of just H_0. At the same fixed tolerance floor(N/8), the entire polynomial distinguishes **every** rotation class of masks through width 34 in the finite census. This includes the mirror families that collide in their constant terms. The general question remains open (THREE-049).

First group by sensor count m. Different m are already separated by the first moment: each row contributes N²−N−[2NL−L(L+1)] at difference limit L, strictly positive. Set z=17. Then 1−z is −16 and cancels the active step denominator in THREE-041. Build the product across the original n positions with per-position factor (17I−V_scaled)D for a retained sensor and 17D for an erased one. Carry the y coefficient by the product rule. Relative to H(17) the trace drops only the two deterministic patch terms of THREE-041 and includes an extra factor 17^(n−m), invertible modulo 2^64. All three changes are identical across the bin. Split the mask into two parts and store the two partial products. Their final trace is a length-180 integer dot product (36+16+2·64). Distinct residues certify distinct polynomials. Equal residues are compared by actual coefficients.

profilebatch.cpp and profileextend.cpp use g++ -O3 -march=native -std=c++17. Run the following. makeextend.py produces the extended source with wider mask indices, preallocated bins by fixed-point count and a witness replay for equal residues.

    ./profilebatch 2 23 1 > batch17.txt
    ./profilebatch 24 30 1 > batch17large.txt
    ./profilebatch 31 31 1 > batch31.txt
    python3 -B batchverify.py 1 batch17.txt batch17large.txt batch31.txt > batchverify.txt
    ./profileextend 2 10 1 1 0 > extendcheck.txt
    ./profileextend 32 33 1 1 0 > extend3233.txt

The first implementation has zero equal residues within any bin, including 69273667 classes at width 31 across all bins. batchverify.txt checks all class totals and 292 saved trace samples by direct profile evaluation. Width 32 has 134219795 classes. At width 33 among 260301175 classes, masks 901774589 and 1055809527 share the raw residue 9534367096816042154 in the 24-sensor bin. Their actual constant coefficients are 2332823790518627278610 and 4223246238254283158702. This is a numerical collision in the compressed comparison, resolved by the full integer return. The empty mask is handled separately. For a shift with cycles of length l dividing m, the number of fixed masks is binom(n/l,m/l); otherwise it is zero. verifyextend.py checks the averages of these counts per bin, the sampled products, and all residue-tie buckets.

Width 34 has 505294127 nonempty rotation classes, all separated without residue ties. For memory economy, process the bins in three batches by m modulo three. The three runs use arguments 34 34 1 3 followed by 0,1,2 respectively (extend34a.txt, extend34b.txt, extend34c.txt). Run python3 -B verifyextend.py extendcheck.txt extend3233.txt extend34{a,b,c}.txt → verifyextend.txt and python3 -B extendties.py extend3233.txt extend34{a,b,c}.txt → extendties.txt in Bash. Only the width-33 tie required exact comparison. Width one is immediate from the first moment. This method is exponential in width; the transfer computes a single histogram in polynomial work, while searching every possible layout costs much more.

## THREE-050. Closing replay

A second build with signed-overflow and shift diagnostics enabled reproduced the five-sensor totals and referral list. The six-sensor first calculation and both wider C++ passes agreed byte for byte, as did the five-sensor wide pass. Run bash replay_checked.sh > replay_checked.log 2>&1. Three disjoint input ranges were processed concurrently at five sensors. The joint totals were 1113227 order comparisons, 15747418 mode pairs, 25350 referrals, 16191917 attempts, 123052353 visited nodes, maximum depth 30. replay_checked.log records exit comparisons. This reruns the arithmetic and coverage of those implementations. The mathematical basis is the rank partition in THREE-031.

The Duck display with --full was itself capped at 12000 characters. gain.preview.txt preserves that display. gain.full.json is the actual complete return copied from the printed native_returns path, verified as JSON with status COMPLETED and result EXACT_LOG_EXPRESSION. No control_outcome applies.

## Handoff

For an exact reconstruction experiment, begin with recover_layout.py and layouts.txt. For arbitrary placements use profile8.py, with THREE-041 as the derivation and THREE-048 as the largest completed census. For sampling design, start with hidden.py and the decision bounds in THREE-035 through THREE-040. THREE-046 provides a different sampling result, about sensor placement when only one bit of a three-row disagreement count can be retained.

The central remaining question is whether two nonrotated placements can have the same entire eighth-denominator disagreement histogram beyond the finite census. The constant-term coincidences in THREE-027 are useful controls. An equality of a modular evaluation must be checked by the coefficient vector, as the width-33 example shows.
