# Getting the right number when a readout is wrong

**Keywords** balanced ternary, noisy sensors, signed cyclic shifts, erasures, error correction, digit reversal, interval counting, adaptive questions, transfer matrices, extreme values, information.

One channel reports **999** on a four-trit scale that ends at 40. The other three readings are each off by one. Given (30,999,−34,36), the calculator composition recovers **(1,0,−1,1)** exactly, without being told which channel failed. With one channel erased instead, each remaining reading can be off by four.

A balanced trit is a digit worth −1, 0 or 1. Four places have weights 27, 9, 3 and 1, so the largest possible reading is 40. Read the same four trits a,b,c,d in four orders. Take each in turn as the highest place, negate every later trit up to the end of the word, and keep the original signs after wrapping.

    27a − 9b − 3c − d
    27b − 9c − 3d + a
    27c − 9d + 3a + b
    27d + 9a + 3b + c

For the third row the wrapped a and b are both positive. The clean numbers are (29,7,−33,35). To see how much information survived, try all 81 words and count how many readings each misses by more than one.

| Misses | 0 | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Words | 0 | 1 | 0 | 6 | 74 |

The unique word under one miss is the answer. The same method of forming readings works at every length. With s readings available out of one per trit, b arbitrary faults and s>2b, it guarantees integer error tolerance through (3^(s−2b−1)−1)/2 in the rest. **No signed trit permutation design can guarantee more** across all choices of missing and faulty sites. Even when word length and channel count differ, one construction attains every erasure bound simultaneously (F115-36). Independent readings must be formed before noise enters. The cost is redundancy and growing integer range.

## Try it in under a minute

F115-158. Open **explorer.html** locally to change the readings and see which words remain. For a tested offline Python route use `python3 -B tour.py` from this peer folder and compare with tour.txt. For recovery alone use `python3 -B quick.py`. These are compositions using the supplied SAMcalc 3.0.0 engine unchanged. Python orchestrates the experiments. The short tour uses a retained native result. GUIDE.md separates scalar Puck inputs from the Python demonstrations. CAPABILITIES.md and RESULTS_INDEX.md give the operation map and supporting files. UPGRADE_INDEX.md lists ten proposed upgrades. HANDOFF.md links the peer exchange to the final results.

### Reproduce the opening table

Use Python 3.11 or later and the standard library in this folder. The engine file 02_samcalc_v3_0.py was copied byte for byte as samcalc_v3_0.py. Both SHA-256 digests are `28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a` (mapping.txt). These lines from tour.py show the reconstruction and the separate count.

```python
from universal import encode,signed
from robust import robust
from ledger import intervals
from compact import count

source=(1,0,-1,1)
print('Signed readings',encode(source,signed(4,1)))
observations=(30,999,-34,36)
word=robust(observations,1,1)
print('Recovered',word)
assert word==source
bands=[(x-1,x+1) for x in observations]
hist,stats=count(intervals(4,bands))
print('Words by misses',hist)
assert hist==[0,1,0,6,74]
```

The arguments after the observations in `robust(observations,1,1)` mean one trit per block and one arbitrary fault. The band count tests all four rows, including the outlier. The two algorithms agree on the unique explanation within budget.

With only the Puck prompt, try the clean readouts one line at a time. The predicted values below come from the recorded Python run. These expressions are suggested calculator inputs.

```
27*1-9*0-3*(-1)-1
27*0-9*(-1)-3*1+1
27*(-1)-9*1+3*1+0
27*1+9*1+3*0-1
```

Compare 29, 7, −33 and 35 to the four reports. This checks the fit of the chosen word. For a hand check of uniqueness, the second observation lies outside the legal range even after allowing one unit. It consumes the entire fault budget. In the first row only a=1 can reach 29, in the third only c=−1 can reach −33 and in the fourth only d=1 can reach 35. The first row then reads 29−9b, so b must be zero.

## What the same readings can tell us

* **Recover a signal.** The product experiment and its limitations are in F115-01 to 12. The spacing argument starts with three readings just below. F115-28 to 44 give general fault recovery. F115-69 gives a carry detector. F115-76 changes the layout when squared errors matter.
* **Count every explanation.** F115-60 to 68 turn the 81-word table into a path count for arbitrarily long words. F115-79 to 89 compress repeating sensor schedules. F115-145 to 148 repair rounded interval cuts exactly.
* **Choose how fast ambiguity grows.** At a common threshold between 7/8 and 17/18 of the leading weight, the number of words missing just one reading grows at the golden-ratio rate. F115-113 to 130 show how to choose any rate strictly between one and two and what changes even within a constant-rate interval.
* **Predict extremes.** A moving cut gives every symmetric histogram in F115-132 to 134. F115-135 to 142 estimate the largest reading and count survivors exactly at length 531441. F115-143 characterizes when a recurrence exists.
* **Choose the next question.** F115-149 to 157 turn a noisy set of reports into exact probabilities. For a 512-trit example one adjustable threshold splits probability to within 2^(−697) of half. A retained list of trit prefixes recovers a selected word with 699 accurate yes-or-no questions in 1.64 seconds after setup.
* **Protect the questions themselves.** In F115-159 to 163, the next replies can be independently wrong. The 512-trit replay reached the correct decision despite 1073 wrong replies out of 4106. In F115-164 to 187 even the positions of a fixed number of lies can be adversarial. At a fixed list size the exact worst-case cost eventually rises by three questions per additional lie. A finite method computes the offset. For 13 through 15 alternatives, the exact cost with b≥1 lies is 3b+5.

The results are discoveries and derivations in this run. Classical tools used along the way include generating functions, transfer matrices, finite automata, interval arithmetic and alphabetic coding. Historical priority was not investigated.

## How to read a noisy number by rearranging its digits

**Keywords** balanced ternary, signed permutations, error correction, maximum distance, Latin hypercube, digit reversal, autocorrelation.

Take three trits a,b,c. Read them three ways, highest place first. A minus sign flips one trit.

    a   b   c        9a + 3b + c
    b  −a   c        9b − 3a + c
    c  −a  −b        9c − 3a − b

With (1,0,−1) the readings are 8, −4, −12. Even if the instrument returns 12, −8, −8, the original word can be recovered exactly when every error is at most four. **Four is the most any three reorderings of the 27 possible values can guarantee**, even with arbitrary lookup tables. This example is recorded in demo.txt. The algorithm works for any number of equal blocks and needs no lookup table.

The route began with a different question. Could we use product changes to find missing sensor readings? One change recovered every trit. Two revealed a weakness in ordinary reversal. Two different long words can stay only four units apart in both directions. Changing the order and the signs of blocks removes that weakness. The new readings require independent access to the original trits before measurement noise enters. Reordering a number after it has already been corrupted cannot supply these observations.

## Optimal signed readings (F115-13)

Split dk trits into d blocks of k each (d,k positive). Inside each block read least significant first. Block values a_i range independently over all centered integers of radix M=3^k. Set L=M^(d−1), N=M^d. In channel i read block i as most significant, then the other blocks in increasing index order, **negating every block whose index is below i**. Each reading is a permutation of the same N consecutive integers by uniqueness of balanced expansion. The minimum maximum-coordinate distance between distinct words is exactly L.

For two words choose the first two differing block indices p<q. In channel p the leading difference is at least L in magnitude. The remaining difference has the sign of the difference at q since the first unequal lower block dominates all later places (the total possible later difference at weight w is w−1). In channel q the remaining difference instead has the opposite of the sign at p. Thus one channel reinforces its leading difference, whether the two signs agree or disagree. With a single changed block its own channel already gives at least L. Changing a single block by one attains L.

## Why even arbitrary permutations cannot win (F115-14)

Translate each output range to 0 through N−1. Split each axis into M intervals of L integers. For distance greater than L, each of the M^d boxes holds at most one word, so all boxes are occupied. Fix the intervals in every coordinate except the first. Along this row of boxes adjacent occupants must differ by more than L on the first axis because the other differences are below L. Their within-interval offsets must therefore strictly increase. But some word must use the first coordinate L−1, the last offset of the first interval. Its row cannot increase. This contradiction gives the upper bound for every d, including d=1. Equivalently the largest guaranteed independent integer error per reading is (L−1)/2: the cubes of that radius are disjoint, while increasing it by one allows a shared rounded midpoint of a closest pair. No historical priority claim is needed for this construction.

## Recovery without searching the words (F115-15)

Let e=(L−1)/2. In each coordinate y_i, the lower places total at most e in magnitude and the error is at most e. Hence |y_i−L a_i|≤L−1, leaving at most two consecutive legal choices. Keep these domains. While two or more domains remain ambiguous take the first two p,q. For each of four choices compute the minimum and maximum readings in channels p,q over the remaining independent domains by taking the appropriate endpoints of each signed term. Discard the choice if either interval misses its observed value ±e. Keep the marginal choices of the surviving pairs.

At least one block becomes fixed at each pass. In channel p the low-low and high-high choices have reading ranges separated by at least L+1: the leading change contributes L, the other changed block contributes its positive weight w and later blocks can offset at most w−1. Earlier ambiguous blocks do not exist. In channel q the same separation holds for the other diagonal because p enters negatively. An observation band has width L−1, so at most one pair from each diagonal can remain. Any two corners from opposite diagonals share one coordinate. No true choice can be lost by interval exclusion. Finally check at most two complete assignments. This takes O(d²) integer operations with O(dk)-trit readings, counting operations on growing integers separately from their bit cost. The implementation stores a dense coefficient table. It raises ValueError if no admissible word exists.

## Reproduce the three-trit example

Run `python3 -B channels.py` in this folder with fold.py and samcalc_v3_0.py. The output in demo.txt lists source, clean readings, noisy readings and reconstruction. This is a new composition. SAMcalc 3.0.0 supplies trit conversion, powers of three and balanced_dot_product on exact scale-zero balls. Integer domain pruning implements the new combinatorial rule in Python. No native menu entry specifies this signed-block decoder. For the original route and the separate SLC entropy experiment, see below.

## Reading a whole trit word from a change in one product

**Keywords** balanced ternary, reversal, autocorrelation, differential measurement, positional encoding.

For a known length n, write a word as an integer X in balanced ternary and read the same digits backwards as Y, preserving zeros. Multiply X by Y. Add one to the units digit of the original word and do the corresponding update in both readings, without clipping the digit. Keep only the change in product. **That change identifies the entire original word**, including its orientation (F115-03). For example with low-first digits (1,−1,1,0), X=7, Y=21 and the product rises from 147 to 384. Subtract 27 from the change to get 210. Its centered remainder modulo 27 is −6, whose three low-first digits (0,1,−1) recover the last three digits in reverse. Subtract the known tail contribution 6 from (210+6)/27=8 and halve to get the missing first digit 1.

## From a sensor question to arithmetic

F115-01. Suppose a finite real signal on integer sites is observed through all its aperiodic autocorrelations, before and after adding one at the origin. With Laurent polynomial F and star denoting exponent reversal, the readings are A=FF* and B=(F+1)(F*+1). Then E=(B−A−1)/2 is the even part. The odd part O satisfies O²=E²−A. Two square roots agree up to sign by factoring their difference of squares in the Laurent polynomial domain. Both choices correspond precisely to reflection about the pulse. For an unknown pulse location the same argument recovers relative coordinates, leaving translation free. This explains what positional information survives a perturbation.

F115-02. Instead of collecting every lag, evaluate the two products at base three after clearing negative exponents. With digits a_i in {−1,0,1}, X=Σ a_i 3^i, Y=Σ a_i 3^(n−1−i), Q=3^(n−1), the endpoint data are A=XY and B=(X+1)(Y+Q). Put D=B−A−Q. The roots of Qt²−Dt+A are X and Y/Q. The latter is integral only for a zero tail by uniqueness of centered residues, in which case it equals X. This route motivated dropping A altogether.

F115-03. Put R equal to the unique representative of D modulo Q between ±(Q−1)/2. Since D=QX+Y and Y=Qa_0+R, reversing the n−1 padded trits of R yields T=(X−a_0)/3. Thus a_0=((D−R)/Q−3T)/2. This works even at n=1 with empty tail. The update is a linear pulse on the original positions. Reversing a renormalized X+1 could move a carry and would describe another measurement. One scalar here has roughly twice the input bit length. The advantage is inference from one exact change, with no extraction of individual correlation coefficients.

## What an interior pulse hides

F115-04. Pulse site j by adding 3^j to X and 3^(n−1−j) to Y. Subtract Q from the product change as before. By reversing the word if necessary assume j≤(n−1)/2. Set L=2j+1, h=n−L, q=3^h. Split the word into its first L trits U and the remaining h trits T, using integers with fixed-length reversal denoted by *. Then

    D/3^j = qX + Y = q Z + R
    Z = U + U* + 3^L T,    R = T*.

Centered reduction recovers R, hence T and the palindrome P=U+U*. Its outer coefficient b is the sum of the outer two trits. For remaining degree k≥2, b is in [−2,2], congruent to P modulo three, and |P−b(3^k+1)|≤3^k−3 by summing all interior weights. Two possible b differ by at least three, so only one fits. Remove both ends, divide by three and repeat. The center is twice its original value. Thus ordinary carries lose **only the distinction between ordered pairs having the same sum**. The algorithm in fold.py returns each pair sum at both sites and the original center and tail.

F115-05. With m=min(j,n−1−j) in the original indexing, there are exactly 5^m 3^(n−2m) readings. For pair sums b_i the number of compatible words is Π(3−|b_i|), at most 3^m. This follows independently for each disjoint pair. For uniform independent trits the sum distribution is (1,2,3,2,1)/9. The mean lost information in natural units is m(4 log 2 + 3 log 3)/9 by averaging log multiplicities. The entropy of one pair sum is twice log 3 minus that single-pair loss. Duck 2.3.5 core 0.11.3 GEN5_ENTROPY returned CERTIFIED_ENTROPY (FOUR_FOLD.json, lower and upper rational endpoints). 

F115-08. The control replacing 1/3 by 2/9 gave probabilities totaling 8/9. FOUR_BAD returned control_outcome FAILED_AS_DECLARED (FOUR_BAD.json).

## Exact noise margin

F115-06. Distinct D readings have minimum distance 3^m times 2 for h=0 or 1 and times 4 for h≥2. Normalize by 3^m. Every reading is even by parity of the two digit orders. 
For h=0 and L=1 change the center by one. For h=0 and L≥3 take the palindrome difference with coefficients 4(−1)^(i+1) except change both ends from −4 to −1. Its value is −(3^L+1)+3(3^(L−1)+1)=2. All pair differences from −4 to 4 and even center differences in that range are realizable. For h=1 use the alternating coefficients 4(−1)^i throughout, giving ΔP=3^L+1, and ΔT=ΔR=−1. This yields 3·1−1=2.

For h≥2, a normalized difference two would force ΔZ=0 or 1 since |ΔR|≤q−1. Zero requires ΔT even since P is even, hence zero by |ΔP|≤2(3^L−1), contradicting ΔR=2. One requires ΔT positive by the same bound and parity. Yet ΔR=2−q means going between opposite ends of the centered range with one unit of slack. Reversal gives ΔT=−(q−1)+q/3<0 since moving one unit inward changes the lowest trit alone. Finally take ΔP=1−3^L (zero word to all minus), and tail digit differences −2 in every position except +1 at the highest place. Then ΔT=1, ΔR=4−q, giving four. Consequently errors strictly smaller than half the stated spacing allow unique nearest recovery of the signature. A midpoint is ambiguous.

## Reproduction

F115-07. Run `python3 -B fold.py` with the neighboring engine copied as specified in mapping.txt. Standard library only. The recorded fold.txt tests every word and every pulse through n=8, comparing decoded values with the original mirror sums, counting all multiplicities and measuring spacings. The n=8 endpoint has 6561 readings and gap four. Site 3 has 1125 readings, maximum multiplicity 27 and gap 54. The run uses SAMcalc 3.0.0 exact scale-zero balls, pow3 and both trit conversions. Python orchestrates the new decoder, enumerates words and checks against direct signatures. No engine modifications.

## Two readings that tolerate the most absolute error

F115-09. For n≥2 take unit pulses separately at both endpoints of the same initial word. The adjusted changes are (QX+Y,X+QY). This choice maximizes minimum distance in the maximum norm among **all subsets of pulse locations**, even compared with using every location. Indeed write x,y for differences of the two encoded integers for two words. The absolute response at position j is |3^(n−1−j)x+3^j y|. With like signs it is convex in j. With opposite signs the signed response is monotone. In either case a maximum occurs at an endpoint. This compares fixed unit pulses under equal absolute measurement errors.

F115-10. The minimum distance for n≥4 is exactly 4(Q+1), even though one endpoint alone gives four. To see this let d_i be digit differences in [−2,2]. The witness (1,−2,…,−2,1) gives x=y=4. If M=max(|x|,|y|)≥5 the distance is at least (Q−1)M>4(Q+1). Suppose M≤4. A highest nonzero coefficient at index k gives magnitude at least 3^k−2Σ_{i<k}3^i=1 and fixes the sign. 
If both ends vanish, strip them to obtain a nonzero word of length ≥2 with both magnitudes ≤1. Such an expansion of ±1 has a leading ±1 and every lower digit equal to ∓2, impossible in both directions (a trailing zero also contradicts magnitude one). If just one end is nonzero, orient and negate to make the high end positive. It must be 1, since a 2 gives at least Q+1. Then x=1+Σ_{i<n−1}(d_i+2)3^i≤4. The zero units digit spends two of the three available units, forcing all intervening digits to −2 and giving |y|=3^(n−1)−4>4.

With both ends nonzero the same budget forces every intervening digit at indices ≥2 to −2 and d_1≤−1. The low end must be ±1 by symmetry. If negative, the reverse budget requires d_1=+2 (n≥4), impossible. Thus d_0=1 consumes all three units and the witness is forced. For n=2,3 exhaustive difference enumeration gives 4 and 30 respectively (dual.py, dual.txt).

F115-11. For received values l,r with per-coordinate error strictly below half the distance, (Ql−r)/(Q²−1) differs from X by at most the largest error divided by Q−1, hence by less than three for every n≥2. Check the six integers from floor minus two through floor plus three. Pad to n, reverse and keep the unique candidate within the open radius. Midpoints of closest pairs show sharpness. This is a constant number of candidates, with growing integer widths. The Python implementation accepts exact integer observations.

F115-12. Run `python3 -B dual.py` alongside fold.py. Columns in dual.txt are length, minimum distance, number of nonzero difference patterns, and number of corner-error recoveries. Every pattern for n=2 through 7 was checked by forming two legal words and measuring both. Every word in that range was recovered at all four combinations of signed errors one integer below half distance. Witness distances also matched at lengths 8, 81 and 1000. The short-range enumeration initially sought a spacing growing faster than Q. The fixed difference four in both orders explains why that route ends at linear growth in Q.

## How to invent other optimal readings

F115-17. Consider all signed orders of d whole blocks of k trits. To reach gap L, each block must lead some channel: changing an unrepresented block by one would have smaller effect everywhere. Relabel channels so i leads channel i and negate entire readings as necessary to make every leader positive. Write s_ij for the sign used by channel i for block j. For each subset of at least two blocks draw an arrow from i in that subset to the first *other* member encountered in its reading order. The exact design rule is

    product over each directed cycle of (−s_ij) = −1.

Indeed take a pair of words with all reading differences strictly below L. Every changed block must differ by exactly one unit since lower digits contribute at most L−1. On the changed subset, cancellation requires the sign of the difference at j to equal −s_ij times that at i, forcing product +1 on every cycle. Conversely if a cycle has product +1, change only those blocks by one from zero with signs propagated along the cycle. The first other changed block stays the same upon restricting to the cycle. Every changed leader experiences cancellation, and other channels differ by at most L−1. This constructs a witness. Two-cycles require s_ij=−s_ji. In the proposed increasing-order scheme every subset has its two smallest indices pointing to each other.

F115-18. For fixed reading orders, define one bit for each unordered pair recording whether −s_ij is negative in the increasing direction. Reverse directions complement that bit. Each cycle asks for an odd sum of directed bits. Thus consistent orders have 2^(d(d−1)/2−rank) signings after normalization. The check requires only cycles occupying their entire chosen subset, since dropping vertices off a cycle preserves its first choices. The program cycles.py uses Python for this combinatorial parity system (no generic binary elimination in the staged calculator) and checks small designs independently using SAMcalc dot products.

F115-19. Five is the first block count at which some orders cannot be repaired by changing signs. With leaders 0 through 4, take the remaining orders 1234, 0234, 4301, 0412, 1302. The cycles 023, 123, 124, 134, 0243 each demand odd parity. Every undirected edge occurs evenly across these five cycles, with six descending steps in total. Adding the demands gives an even left side and odd right side. Appending further blocks at the end of these rows preserves the obstruction for every d≥5.

F115-20. Run `python3 -B cycles.py`. In cycles.txt each dictionary maps available signing counts to numbers of order profiles. Fix the first row by relabeling and multiply back by (d−1)!; enumerate every remaining row permutation. For d=2,3,4 all 1,8,1296 profiles admit signs. At d=5 exactly 24,480 out of 24^5 profiles fail. For d=2 and 3 the direct check also tries every lower sign pattern and every nonzero vector of differences from −2 to 2 at k=1, finding 2 and 56 successful signed designs respectively. The counts are for labeled rows with normalized leaders.

## Unequal lengths and general radices

F115-21. For n trits and 1≤d≤n, the best minimum distance among all d signed permutations of individual trits is

    3^(n−ceil(n/d)).

Indeed set k=ceil(n/d). The top k−1 positions across d channels cannot cover every input site. A unit change at a missed site gives the upper bound. Partition the input into d blocks with sizes floor(n/d) and ceil(n/d), and use the same ordering. The worst leading weight now equals that bound. The first-two-differences argument still applies because each place always dominates all lower differences. For nondivisible lengths the upper bound here concerns signed trit permutations only.

F115-22. More generally take d whole blocks of odd radices M_i≥3, each using every centered integer in its range, with N=Π M_i. Each signed order uses ordinary mixed radix, so its outputs permute the N consecutive centered integers. The same scheme has distance N/max M_i and this is optimal for signed whole-block orders: changing a largest block by one affects any reading by at most the product of all other radices. Recovery uses each leading weight L_i=N/M_i and the common error e=floor(min L_i/2). The bound on |y_i−L_i a_i| becomes e+floor(L_i/2)≤L_i−1. Pair exclusion works unchanged since each separated diagonal has separation at least L_i+1. This also gives a quadratic decoder for F115-21.

F115-23. Run `python3 -B mixed.py`. The seven cases in mixed.txt give n,d,radices, minimum gap over all distinct block-difference patterns, and number of recoveries over every word and all extreme signed errors. For seven trits split across four readings, the measured gap 243 permits integer errors up to 121. Every one of 34,992 corner cases recovered. The script constructs powers of three and delegates the signed dot products to channels.py.

## One rotating register survives any number of erasures

F115-24. A second construction prioritizes missing readings. Take d≥2 ordinary cyclic shifts of d equal radix M=3^k blocks, k≥1, highest block first. For every r from 1 through d−1, **the worst minimum distance after losing any r readings is exactly L=M^(d−r−1)**. The same register works for all r. This is optimal among d signed whole-block orders: a fixed block occupies one of the top r places at most r times on average over blocks. Erase those occurrences for a block at or below the average, then a one-unit change in it gives distance at most L. For these rotations a run of r consecutive erasures attains that bound.

Write R=M^d−1. Successive readings satisfy X_(i+1)=M X_i−R a_i where a_i is the leading block. Thus differences C_i between two words obey the same modular recurrence. None vanishes since each order is a permutation. Suppose at least d−r differences were small, meaning |C_i|<L. For two small indices t steps apart with 1≤t≤r, their differences satisfy C_(i+t)=M^t C_i exactly: the discrepancy is a multiple of R of magnitude at most (M^r+1)(L−1)<R. If all cyclic gaps between successive small indices were at most r, multiplication around the cycle would force zero. Otherwise the single gap of at least r+1 consumes all r allowed large sites and leaves d−r consecutive small sites. Along these, magnitude grows from at least one to at least L, a contradiction. When r=d−1 the gap is one directly. This proof also works for signed wrap with modulus M^d+1.

F115-25. Linear recovery in block steps. For integer errors bounded by e=(L−1)/2, begin immediately after the largest cyclic gap in the surviving readings. Each remaining jump t is ≤r because at most one gap can exceed r. Form the centered remainder of y_next−M^t y_current modulo R. It equals error_next−M^t error_current exactly by the same strict bound. Compose these affine updates to get error_last=S error_first+B. The total travel is at least d−r−1 so S≥L. Round −B/S to recover error_first uniquely since |error_last|≤e. Subtract, decode the exact rotation, then verify all available readings. One survivor has e=0 and needs no jumps. The implementation uses O(d) block updates plus trit conversion and final verification; arithmetic widths grow with dk.

F115-26. Run `python3 -B rotations.py`. In rotations.txt each gaps row gives d,k followed by the minimum over all nonzero block difference patterns of the first, second, …, d-th largest absolute response. Each decoded row counts recovery tests over all words, every nonempty proper subset of available readings, and all signed extremes of the allowed errors (zero repeated for both signs). At d=6,k=1 the gap list is 182,81,27,9,3,1 with 484,056 recovery trials. The first entry showed that ordinary rotation gives up some distance when all readings survive. This led to the next calculation.

## The price of using rotations without erasure

F115-27. For all d ordinary cyclic readings the exact gap is

    (M^d−1)/(M+1)                         for even d,
    M^(d−1)−(M^(d−2)+1)/(M+1)             for odd d≥3.

For even d the recurrence bounds the largest magnitude from below by R/(M+1) since some leading block difference is nonzero. Alternating unit differences attain it. For odd d put H=M^(d−1). A candidate below H requires every digit difference in {−1,0,1}, and successive nonzero differences must alternate cyclically: otherwise the next nonzero lower place reinforces the leading unit in some rotation. Hence there are an even number of nonzeros and an odd number of zeros. If two consecutive zeros occur, rotate to a nonzero followed by at least two zeros and normalize its sign positive. Its magnitude exceeds the claimed minimum by lexicographic comparison with the pattern +,0,−,+,−,…,−. Otherwise every zero is isolated. Some run of nonzeros following a zero must have even length by parity. Rotate to the unit immediately preceding that zero and normalize it positive. After the zero the even run agrees with the comparison pattern; if it ends early, the next zero replaces a negative digit, increasing the value. Lexicographic comparisons are valid since the lower digits are balanced and M≥3. The comparison pattern itself attains the stated maximum: all other nonzero leaders have an immediate opposite sign and a zero leader is smaller. Summing its geometric series yields the odd formula.

## Signed reading checks (F115-16)

The full command `python3 -B check_channels.py` records gaps and recoveries in channels.txt. The two integers after each label are d,k. Each gap covers every nonzero difference pattern, and each corners count tests all words with every signed extreme error combination. At d=8,k=1 all 1,679,616 corner trials recovered their words, with measured minimum gap 2187. The four random rows each check 100 additional words with uniform integer errors throughout the allowed range using seed 115. These cover up to 100 channels and up to 200 input trits. The checks use the supplied SAMcalc arithmetic through channels.py. They supplement the general derivations.

## A single sign rule reaches every erasure bound

F115-28. The strongest construction keeps the cyclic orders but changes their signs. **Keep the leader, negate all subsequent blocks before wrapping, then keep the rest positive.** For d blocks of k balanced trits, M=3^k, this one design has sharp worst-case minimum gap M^(d−r−1) after r arbitrary erasures, simultaneously for 0≤r<d. For r=0 it is optimal even among arbitrary permutations by F115-14. For r>0 the comparison is with signed block permutations by F115-24. In particular for k=1 and any s surviving readings, independent integer errors through (3^(s−1)−1)/2 are correctable. The three-trit example at the beginning uses another optimal complete-data design.

Proof. For no erasures apply F115-17. On any changed subset the first-other cycle runs through the subset in ascending circular order. Every transition except the wrap has negative sign, giving the required negative product of negated signs. For r≥1 put H=M^(d−1), L=H/M^r, R=M^d+1. Extend block differences a_i by a_(i+d)=−a_i. Define T_i as the integer with d consecutive differences starting at i, highest place first. The measured difference is C_i=2H a_i−T_i. Both sequences change sign after d steps, and T_(i+1)=M T_i−R a_i. For r=d−1 each reading alone is a permutation. Otherwise suppose at most r sites have magnitude at least L.

If a small site has a_i nonzero, negate to make it positive. Necessarily a_i=1 and the lower part of T_i exceeds H−L. Therefore the next r differences are all M−1, since a deficit at any of their places costs at least L. These r sites are large, leaving every other site small. In particular i−1 is small, and must have zero digit difference: otherwise its next difference would have magnitude M−1, contradicting a_i=1. But at i−1 the leading lower digit 1 at weight H/M and the next digit M−1 reinforce, overwhelming all remaining digits. Thus |C_(i−1)|≥H/M≥L. This contradiction shows every small site has zero digit difference.

At those sites C_i=−T_i and the cyclic gap argument of F115-24 applies with R=M^d+1 and sign reversal across the wrap. Within r steps the small magnitudes must grow by the exact power of M. Neither a closed cycle of such jumps nor d−r consecutive small sites is possible. This supplies the lower bound for every survivor set. A one-unit change with its r highest appearances erased attains the worst-case bound.

### Decoding with missing observations

F115-29. In universal.py, T now refers to actual centered block values, not differences. Start after the largest gap as in F115-25, negating observed readings after passing index d−1. For observation y and error radius e=floor(L/2), at most two consecutive leading values v are possible since |y−Hv|≤e+floor(H/2). Intersect

    |T−Hv| ≤ floor(H/2),     |T−(2Hv−y)| ≤ e.

Maintain closed integer intervals for the initial T, with the current T equal to scale times the initial T plus offset. For jump t multiply by M^t and subtract an integer multiple of R to reach one of the two new intervals. For adjacent readings the multiple is exactly the previous leader. For longer jumps use all multiples giving intersection. These congruences retain the true readings. The final scale is at least L so each surviving initial interval has at most one integer. Decode and check the actual observations to reject any spurious branch.

For r≥1 each branch has current width ≤L−1. At an adjacent jump the scaled width is below H, while distinct target intervals are separated by at least 2H−(L−1). Thus no bifurcation. For longer jumps t<r the width is below H/M, even less than the separation between target intervals across a modular boundary, which is at least R−2H−(L−1)≥H−L+2. A jump t=r≥2 can split into at most two since the width is below H and each target occurs at most once. There can be at most one such jump after excluding the largest gap: three such gaps would consume 3(r−1)>r erasures. Thus at most four branches and O(d) integer updates, excluding conversion. The single-survivor case is direct.

For r=0 process from site zero. At each stage the consecutive leader prefix uniquely determines the affine updates and a single interval. Each surviving prefix has an integer completion satisfying the processed observations, since any centered initial T has a unique full digit expansion and the adjacent update is exact. For any two such prefixes consecutive differing indices i<j must have the same difference sign: otherwise the negative coefficient of j reinforces the leader at i by at least one, contradicting the common band of width H−1. Hence prefixes are totally ordered coordinatewise. Each site has at most two options, so at length p the chain contains at most p+1 members. This gives O(d²) updates for complete data.

### Implementation evidence and repairs

F115-30. The first version initial.py stopped at d=3 after the gap check (initial.txt, ValueError outside radius). It omitted the observation sign flip after wrapping the start. The corrected version prebound.py passed the listed finite tests in prebound.txt but applied the four-branch assertion also to complete data. F115-31 supersedes that bound. These were local checks with no engine control_outcome.

F115-31. At d=6,k=1 the input (125,126,44,138,74,143) reaches branch counts (2,3,4,5,3,1), defeating a universal limit of four. The corrected chain bound in F115-29 is used in universal.py. The seeded stress.py run in stress.txt includes 2000 arbitrary vectors each at d=6,10,20,50 and 200 valid recoveries each at (d,k)=(10,1),(50,1),(100,3),(250,1). Peak live counts for the last valid set were five with all observations and two with missing observations.

F115-32. Run `python3 -B universal.py` for all differences, all source words, every nonempty set of survivors and every signed extreme error pattern for the seven d,k cases in universal.txt. At d=6,k=1 the distances are 243,81,27,9,3,1. All 530,712 recovery trials passed, with peak branch count three in this case. As in rotations.py, zero error is visited for each nominal sign. The exact signed readings come from SAMcalc balanced dot products. Python composes interval, modular and erasure logic. Run `python3 -B stress.py` for the separate seeded diagnostics.

## Arbitrary faulty channels as well as missing channels

F115-33. Suppose s=d−r readings survive, at most b of them are arbitrary integers, and the remaining errors have magnitude ≤e. If s>2b the sharp simultaneous integer error radius is

    e = (M^(s−2b−1)−1)/2.

Indeed two compatible words would share at least s−2b good channels, contradicting F115-28. Conversely take a closest pair after r+2b erasures. At one larger error radius give the common good channels rounded midpoints. Leave r channels missing and split the remaining 2b positions evenly between exact readings of the two words. Both explanations now fit. The same obstruction applies to every signed whole-block design by the upper bound. When s≤2b the split alone produces ambiguity even for zero good-channel error.

F115-34. A sparse decoder avoids guessing the whole set of bad channels. For b≥2 deal the s survivors in increasing position order into b+1 columns round-robin. One column is clean. Each column misses at most b survivors before its start and b after its end, so its total span is at least s−2b−1. Consecutive jumps have size at most r+b+1<r+2b. Apply the affine interval algorithm of F115-29 to each column with effective loss r+2b, preserving ordinary index order. Every jump has the nonbranching bound. Thus at most two candidates per column, and the final scale is large enough for unique rounding within each branch. Verify against all observations allowing b mismatches. This costs O(d(b+1)) integer updates including verification, with a preliminary range check possible on very large input integers. For b=1 and r≥1 the two columns can each encounter at most one jump of size r+2 because that jump must contain every erasure. At most four branches suffice. For b=1,r=0 the implementation simply tries leaving out each position, starting just after the omission. Its jumps are adjacent and its work is O(d²). For b=0 use universal.py directly.

F115-35. Run `python3 -B quick.py`. The four trits (1,0,−1,1) give readings (29,7,−33,35). Both (33,missing,−37,39) with known erasure and error four, and (30,999,−34,36) with one arbitrary replacement and error one, recover exactly in quick.txt. Run `python3 -B robust.py` for the seeded trials in robust.txt. Each row lists d,k,trial count. Every integer b≥1 and r≥0 with r+2b<d was exercised for these sizes. Random replacements included zero, large signed integers and altered nearby observations. Some replacements can remain within the good band. These tests concern recovery under at most b faults.

## Any word length, any number of readings

F115-36. For **every** n,d≥1 there is a fixed list of d signed permutations of n trits such that the minimum distance in the worst set of s surviving channels is exactly

    G(n,d,s) = 3^floor(n(s−1)/d),    1≤s≤d.

No other d signed digit permutations have a larger worst distance for any s. Repeated readings are allowed. With b arbitrary replacements among s survivors substitute s−2b for s and take half the resulting gap rounded down, as in F115-33. This includes nondivisible lengths and more instruments than digits.

Upper bound. Set r=d−s and t=ceil(n(r+1)/d). The top t−1 positions across d readings contain fewer than n(r+1) trit slots. Some trit occurs there at most r times. Erase those occurrences and fill any remaining erasure budget. Changing just this trit by a unit gives maximum distance at most 3^(n−t)=G.

F115-37. When d≤n, group trits in widths floor((i+1)n/d)−floor(in/d), indexed from zero. Apply F115-28 to these varying blocks. In fact for arbitrary positive widths let M_i be the individual radices, N their product, H_i=N/M_i. The sharp worst gap is the **minimum product L of s−1 cyclically consecutive radices** (empty product one). This is attained by changing the block immediately preceding a minimizing stretch by one and retaining the s readings where its place weight is smallest. For the balanced widths every stretch of s−1 blocks has at least floor(n(s−1)/d) trits by telescoping and some has equality by averaging.

For clarity, the lower bound adapts as follows. Complete data use the same first-other cycle argument with each leading weight ≥L. For r≥1 and s≥2 define anti-periodic T_i with mixed weights. Then T_(i+1)=M_i T_i−(N+1)a_i and C_i=2H_i a_i−T_i. At a small site with nonzero digit, magnitude one is necessary and the next r differences must have maximum magnitude, because each of those places weighs at least L. They are large, and the preceding small site would be forced to have digit zero, then see a reinforced contribution at weight H_(i−1)/M_i≥L. This repeats the contradiction of F115-28. For small sites with zero digits, a jump of t≤r multiplies by the product P of the t intervening radix factors starting at the first site. Since at least s factors remain, PL≤N/3 and (P+1)(L−1)<N+1. Therefore the modular jump is exact. A closed growth cycle is impossible, and s consecutive small sites multiply by at least L. One survivor is immediate.

F115-38. When d=qn+v with q≥1 and 0≤v<n, take q copies of the n signed single-trit rotations of F115-28, denoted A. The extra v rows are different. Use the anti-periodic rotation T_i itself, with digits from i onward positive and wrapped digits negative, at indices where floor((i+1)v/n)>floor(iv/n). A consecutive cyclic run of k positions contains at least floor(vk/n) extra rows. Here is why this arrangement works even though the strong A positions need not be consecutive.

Fix a word difference and threshold L=3^(n−k), 1≤k≤n. Call magnitude ≥L strong. The A family has at least k strong readings by F115-28. The T family has a run of at least k−1 strong readings, and at least k consecutive when A has exactly k strong readings. To see the first assertion, put N=3^n. For k≥2 any two weak T positions at forward distance t≤k−1 obey exact multiplication by 3^t since (3^t+1)(L−1)<N+1. Unless all are strong there must be some gap ≥k between weak positions to prevent closed growth. This supplies the run.

For the second assertion take A tight. A weak A position with nonzero digit forces a run of k strong T positions starting there: its T magnitude exceeds 2·3^(n−1)−L and the next k−1 digits have magnitude two. Otherwise weak A sites have zero digit so strong T sites are a subset of strong A sites. For k=1 only one nonzero digit is then possible and its leading T reading suffices. For k≥2 suppose there is no run of length k. At least two gaps of length k between weak T positions are necessary: if only one, the other jumps multiply exactly over total distance n−k giving growth at least L. Thus 2(k−1)≤k, forcing k=2 with two isolated strong T positions. All nonzero digits occur at those positions. At least one T reading has magnitude ≥3^(n−1): a lone digit or a digit of magnitude two suffices, and with two unit digits their next-digit signs reinforce in one of the two orders because of the single sign flip around the circle. The preceding site has zero digit and T magnitude at least 3^(n−2), contradicting isolation.

Consequently the total strong count is ≥qk+floor(vk/n)=floor(dk/n). If A exceeds k, the spare strong reading pays for shortening the run by one since v<n. Choosing k=ceil(n(r+1)/d) finishes F115-36.

F115-39. A tempting shortcut is to repeat selected A positions assuming a run of k strong ones. At n=4,k=2 the difference (−2,0,−1,1) gives alternating strong and weak A positions. This is why the proof uses T for the extra positions. Another early trial, flexible.py, extended floor partitions to widths zero. It matched all listed cases through n=6 and d=2n+1 (flexible.txt). An empty block acts as an auxiliary T up to overall sign. For very many channels this approach can overuse T. For example at n=3 the difference (1,−1,1) has every T magnitude 7 below 9. With d=12 only the three nonempty leaders can reach 9, but the slot bound requires four. The q-copy construction resolves this.

F115-40. Run `python3 -B redundant.py` for all differences through n=6, checking the strong-run assertions at every threshold and the complete distance profiles at d=n+1,2n−1,3n+1 (redundant.txt). Run `python3 -B flexible_demo.py` for direct finite lookup recovery on (n,d)=(5,3),(3,5), every word and every nonempty survivor set with alternating extreme errors (flexible_demo.txt). This short lookup demonstration has exponential cost. The sparse decoder of F115-34 directly targets equal blocks.

## A decoder for the entire range of channel counts

F115-41. The command interface is Python. In anycode.py call send(trits,d) with a nonempty most-significant-first tuple of balanced trits and a positive channel count. Call receive(n,obs,b) with its known trit length, integer observations (None for erased channels) and nonnegative gross fault budget. It returns the unique trit tuple under the F115-36 bound, raising ValueError if none fits. A valid reconstruction cannot identify every faulty site because a bad reading could equal a good one. Encoding uses SAMcalc trit conversion, powers of three and scale-zero balanced dot products.

Here is a polynomial search guarantee, including the more-readings-than-digits case. Write c=r+2b<d, K=ceil(n(c+1)/d), G=3^(n−K), e=floor(G/2). Always verify candidates against every available channel. The scan in anycode.py is F115-29 with N=3^n, R=N+1, individual H_i=N/M_i and jump product P. A T-only reading gives just one interval y±e clipped to the word range. Each transition retains every possible affine wrap compatible with the next interval. The true branch is never excluded on a clean scan. Regardless of pruning, a final branch of scale P_total covers at most ceil(G/P_total) initial integers. Candidate conversion costs polynomially many operations in n and d. The decoder can be much slower than the equal-block version for the small K regime below.

**At most n readings.** Use F115-34 columns or its special cases. Any jump of t≤c blocks has PG≤H_target since at least d−c−1 consecutive blocks remain after excluding target and jump. For t<c this improves to PG≤H_target/3. Consequently all nonbranching bounds of F115-29 still apply: modular separation of distinct leader intervals is at least N+1−2H_target−(G−1) and adjacent jumps use a known wrap. The span of a clean scan covers at least d−c−1 blocks, giving scale at least G. Complete data use the prefix-chain argument with individual leading weights.

**More than n readings, K≥6.** Sort rows by trit site. With zero-based index j their site is ceil((j+1)n/d)−1 because cumulative counts follow floor(id/n). Deal the survivors into b+1 columns as before. At least one column is clean, and each spans at least d−c−1 row steps or at least n−K trit places. Every jump spans at most c+1 row steps and hence at most K trit places. A jump of at most K−2 places multiplies interval width to less than 3^(n−2). This is smaller than the separation between possible target intervals even across the wrap, so there is no bifurcation. A longer jump skips at least floor((K−2)d/n) rows, of which only b can be other surviving rows. Since K≥6 and d/n>1, floor((K−2)d/n)≥Kd/(2n)>c/2. Thus such a jump consumes more than half of all erasures and there is at most one. It scales an interval to width less than N, admitting at most two wraps per target interval and two target intervals. This gives at most eight terminal branches per column.

**More than n readings, K≤5.** For each site take a median of the surviving copies of its q ordinary signed A readings, discarding auxiliary rows in this step only. An absent or unreliable median requires at least q units of local erasures plus twice the local faults; otherwise a strict majority of survivors are good. Thus at most floor(c/q)<10 sites can be unreliable, since c<Kd/n and d/n<q+1. Include all possibilities by omitting at most that many sites, counting absent medians against the same allowance. One retained sequence is clean. At K=1 there are no omissions and the prefix chain applies. Otherwise adjacent retained sites never branch, and at most nine skipped sites can interrupt the chain. A jump across h≥1 skipped sites scales the interval by 3^(h+1), giving only a constant number of wraps for h≤9. The final span is at least n−1−9 places, so there are at most 3^9 initial integers per branch; if no sites remain then n≤9. This deliberately simple fallback enumerates O(n^9) possible omission sets in the worst case. The polynomial bound does not imply a small runtime at that extreme.

F115-42. Run `python3 -B anytest.py` for the seeded end-to-end tests in anytest.txt. Each line is n,d,number of trials. Cases range from one trit with three readings to 100 trits with 120 readings. The last overcomplete cases draw erasure counts from the upper half of the range. These trials include replacements with zero, 10^40 or a nearby value. Success means recovery of the complete original high-first tuple.

## Replacing the omission search with a short list

F115-43. The first complete decoder is retained as baseline.py with baseline.txt. The current anycode.py replaces **only** the d>n, 2≤K≤5 branch of F115-41 by prefix.py. Grow candidate words one trit at a time, highest first. At prefix length p, set the unassigned suffix to zero. For signed channel i<p the unknown suffix contributes exactly a centered interval of radius 3^i floor(3^(n−p)/2) to the range hull. Count its surviving copies outside this interval enlarged by the allowed e. Discard a prefix when the count summed over those channels exceeds b. Ignore auxiliary observations until the final exact check. No true word can be lost. The key point is that **only O(n) prefixes survive at each depth**, uniformly over observations in this regime.

To establish the list bound fix any surviving reference prefix and compare another survivor. Put H=3^(n−1), G=3^(n−K)≤H/3. A site is separated if the two predicted intervals before enlargement have distance at least G. Each separated site consumes q copies from the combined budget r+2b because every available copy conflicts with at least one prefix. Thus there are fewer than 10 separated sites. A digit difference of magnitude two separates its own site. A unit difference also separates unless the next digit is unassigned or differs by two: if the next magnitude is at most one, the total lower cancellation is at most H/3+(H/3−1). Consequently at most 19 indices differ, counting a possible final exception.

Group differing indices into clusters, joining gaps of at most 2K. Each cluster has bounded diameter. Mark sites at which erasures and reference conflicts together consume at least q/10 copies. Fewer than 100 are marked. A cluster meeting a marked site's K-neighborhood or the first or last K prefix positions has only boundedly many possible locations. Consider any other cluster, whose first differing index i has K−1 preceding equal digits and at least K−1 assigned digits following it. We show that at least K−1 sites within K−1 of i are separated.

A magnitude-two difference at i ensures |T_i|≥H in the difference of anti-periodic rotations and separates i and its K−2 predecessors. For a unit difference normalize the sign positive. If i is not separated, the next K−1 differences must all be +2 to cancel the leader below G, separating those sites. Otherwise let h be the initial run of −2 after i, capped at K−2. The site and run give 1+h separated sites. If h<K−2 then T_i≥H/3^(h+1) for every completion: sum the initial geometric run and use that the next difference is at least −1. The K−2−h preceding equal sites are therefore separated by repeated division by three. All comparisons remain valid with independently chosen suffixes for the two prefixes since the bounds use only fixed digits and the full suffix range.

Each such freely located cluster costs the second prefix more than 0.9q(K−1) conflicts in disjoint unmarked neighborhoods. If q=1 it costs at least K−1 and b<K. If q≥2 then b<K(q+1)/2≤0.75Kq. Either way two freely located clusters are impossible. All but one cluster lie in a bounded set of positions and the remaining cluster has bounded diameter and O(n) choices of start. This gives the claimed linear list bound. Sorting the surviving copies and binary-searching the conflict counts takes O(d log(d+1)+n³ log(q+1)+nd) integer comparisons and updates including final verification. Constants in the combinatorial bound can be large. The other regimes retain the affine scan.

F115-44. Run `python3 -B prefixcheck.py` for a separate comparison. Each prefixcheck.txt row gives n,d,trial count and peak retained prefixes. The old and new decoders agreed with the generator through n=17 in these cases. Larger cases used the new decoder and known source. For n=150,d=151 the peak was nine in 32 trials. The finite peaks describe the sampled inputs only. Both versions also completed the same anytest.py workload (baseline.txt and anytest.txt).

F115-45. The longer anycorners.py run loaded the decoder now preserved as baseline.py. In anycorners.txt every listed n,d covers all 3^n sources, each channel independently taking the positive or negative extreme, an erasure or a replacement by zero, restricted to s>2b. Nominal states are counted separately even when numerically equal. The (6,7) row alone has 8,594,910 trials. To reproduce the original decoder specifically use a private copy of anycorners.py with its import changed to baseline. The current default import uses F115-43.

## When simpler design checks miss a carry

F115-46. Consider d readings of d equal blocks in odd radix M≥3. Call a design optimal at every erasure count when the kth largest absolute difference is at least M^(d−k) for every nonzero block difference and every k. Each block must occupy each rank exactly once: the top k positions have kd slots and every block must be there at least k times by a single-unit test. Hence the orders form a Latin square. Normalize leaders and label rows as in F115-17. Latin balance plus optimal complete-data spacing need not imply optimal erasure spacing. At d=4 lower orders in latin.txt give the first failure. In its first design, changing blocks by (0,0,1,−1) gives sorted absolute values (36,18,2,2), failing the third threshold 3. Direct enumeration of all normalized signs with optimal complete data and first order fixed shows 2/2 and 4/4 successes at d=2,3 and 32/64,32/64,8/8,32/32 across the four reduced squares at d=4. Fixing the first row uses a simultaneous relabeling. See latin.py.

F115-47. There is a precise test for unit differences (coordinates 0,±1). For rank k group blocks whose sets of rows containing them among the first k−1 places are identical. For each class and each member use the row where it ranks kth, delete blocks outside the class and normalize its sign positive. Apply F115-17 to these induced lists. This is necessary and sufficient for **all** unit-difference thresholds. Indeed any affected row with a change in the first k−1 places is automatically strong, since later unit changes total less than half the leader's weight. The union of such rows already has size at least k unless the changed sites belong to one class. In that case exactly k−1 are assured. Every other row with a changed kth digit is the designated row of that site. A failure requires simultaneous cancellation at all these rows, exactly the directed-cycle test. Singletons always pass.

F115-48. The full test also has a finite reduction independent of radix. In any row write its signed difference value as P M^(d−k)+T, splitting off the first k places. Since |T|<M^(d−k), the row falls below threshold precisely if P=0 or if P=±1 and T has strictly opposite sign. A zero prefix requires all zero digits. A prefix of value +1 begins after any leading zeros with +1 followed exclusively by −(M−1), by the geometric bound on all lower places. Negate for −1. The tail sign depends only on its first nonzero term. Thus a failure survives replacement of every intermediate magnitude by one and every maximum magnitude by the maximum in any other radix ≥3. The five symbols 0,±1,±(M−1) suffice, and the simultaneous design property transfers across these radices. This is a reduction of the witness alphabet, not a restriction on inputs.

F115-49. Six is the first dimension in which all unit tests can pass but the full erasure property fails. Here are the rows as signed one-based block indices, highest first.

    1  2  3  4  5  6
    2 −3 −1 −5 −6 −4
    3 −1 −4  6  2 −5
    4 −5 −6  2  3 −1
    5 −6  2 −1  4  3
    6  4  5 −3 −1  2

At radix three the all-unit minima are 243,81,27,9,3,1. The full minima are 243,81,27,8,3,1. A single unit of missing separation matters. For differences (1−M,−1,1,0,0,0), the last three rows give −(M−1)², 1−M², −(M+1), all strictly smaller than M² in magnitude. This is a carry across the boundary of the leading places.

F115-50. Evidence for minimality. latin.py enumerates Latin squares with leaders and first row fixed. latintest.py further fixes the signs of row zero positive by independent column negations and compensating row negations, preserving every absolute threshold. At d=4 there are four reduced squares, 21 normalized complete-data successes and 13 unit-test successes. At d=5 the corresponding counts are 56, 298 and 158. All those passing unit tests passed the full difference scan. Here the fast scan uses Python integer sums as an independent combinatorial check of the signed weights built with SAMcalc. The endpoints k=1,d are already settled by the cycle and permutation properties. latinsix.py stopped at its first six-block failure, with a separate witness in latinsix.txt. targeted.py targeted two three-cycles in the second column and found the simpler displayed witness. witness.py directly uses SAMcalc dot products for both complete spectra of this witness and its extension to M=3,5,9,27,81. See latin.txt, latintest.txt, targeted.txt and witness.txt.

## Complete six-block classification

F115-51. Run `python3 -B census.py`. The exact counts below use reduced Latin orders (leaders and first list fixed) and signs normalized at leaders and across the first row. Each entry in the last three columns gives **number of orders admitting at least one solution / total normalized signed solutions**.

| Blocks | Orders | Optimal with all readings | Pass all unit tests | Optimal at all erasure counts |
|---:|---:|---:|---:|---:|
|4|4|4 / 21|4 / 13|4 / 13|
|5|56|56 / 298|41 / 158|41 / 158|
|6|9408|8576 / 317197|7139 / 89007|7085 / 86895|

Thus 2,112 signings at six blocks evade unit-only testing. Exactly 360 fail the fourth threshold alone and 1,752 the fifth alone. In 54 order profiles even the existence of a successful signing changes. Thirty order profiles have 16 complete-data choices, eight unit-compatible choices and **six** fully compatible choices. Consequently the full constraint set in the original sign bits cannot always be a simultaneous system of linear parity equations: a consistent such system has power-of-two cardinality.

Method. Each bit in a Python integer represents one nonzero difference pattern up to overall sign. For each signed order cache masks for prefix zero, plus one and minus one, updating by appending a digit with the F115-48 rules. Intersect with opposite suffix signs to obtain all weak masks. At threshold k take the union of intersections of d−k+1 weak rows. Pair skew from F115-17 reduces the signing search to 2^((d−1)(d−2)/2) possibilities per reduced square. The bitset census independently implements the combinatorial test; SAMcalc evidence for direct products is in F115-49 and 50. Per-square records in census4.jsonl, census5.jsonl and census6.jsonl list orders then three counts. Aggregate counts and exact frequency tables are in census.txt.

### Why only late thresholds failed

F115-52. Suppose a Latin design passes the unit tests. A failure at k must have a witness using h active blocks with **3≤h≤k−1**. By F115-48 take differences of magnitude one or M−1. Some maximum is needed, and each maximum leads a strong row, so there are at most k−1 maxima. Each maximum also appears in the first k places of k rows, one necessarily weak. Such a row needs a unit starter, that maximum, and a further nonzero tail, giving h≥3.

If h≥k some weak row starts with a nonzero difference. It must start with a unit and then k−1 maxima, so those are all the maxima and all their leading rows exhaust the strong rows. Every unit's leading row must now be weak and contain all maxima directly after the leader through position k. Its first later nonzero is another unit opposing the leader. Dropping the maxima leaves every active leader opposed by the next unit, violating the complete-data cycle criterion. This excludes h≥k. In particular only ranks four through d−1 need further inspection. The k=d threshold is automatic by permutation.

F115-53. More generally after choosing a support and unit/maximum magnitudes, designate d−k+1 rows to be weak. Each requires an empty prefix or a prefix ending in a unit followed by zero or more maxima, with no intervening zeros and some nonzero after k. In the latter case the signed starter must oppose every subsequent prefix maximum and the first nonzero tail element. These are pairwise sign equations. A consistent system gives a witness; inconsistency rules out precisely this choice. For fixed k the support bound reduces the scan to polynomially many support and magnitude choices. For each one simply try its at most 2^(k−2) orientations up to global negation and count weak rows. No enumeration of row subsets is then needed.

F115-54. At k=d−1 an even shorter test works for a unit-compatible design. A failure needs two weak rows. In each, the active blocks constitute a full suffix of length h: the first active digit is a unit, every interior digit a maximum, and the last is nonzero. Since the first positions of these suffixes are distinct symbols at equal rank, each must be the last symbol of the other row (there is no other place for a second unit). Compare suffixes with swapped ends and identical symbol sets. Keep the first coefficient sign and negate all others in each suffix. A witness exists exactly when these sign patterns indexed by symbol agree up to global negation. They give the required digit orientations directly. Giving the endpoints unit magnitude and the interiors maximum magnitude constructs the failure.

F115-55. The alternative scan faces.py combines the induced unit tests, rank-four sign equations and the two-row suffix test. It matches the full census counts separately for each six-block square admitting at least one unit-compatible signing. faces.txt gives 86,895 passing, 1,752 terminal failures and 360 fourth-rank failures. No signing in this set fails both tests.

F115-56. Evidence handling. The console rendering of FOUR_FOLD stopped after 12,000 characters, while FOUR_BAD included a footer after the JSON. The display extracts FOUR_FOLD.show.txt and FOUR_BAD.show.txt are diagnostics. The files FOUR_FOLD.json and FOUR_BAD.json are the complete engine returns copied from the runner's native return store and parsed as JSON. FOUR_BAD retains control_outcome FAILED_AS_DECLARED. Keep the unmodified machine records private when preparing public excerpts because receipt locations can contain workstation paths.

## What matters when the surviving sites are known

F115-57. The worst-case erasure bound can substantially understate precision for a favorable layout. Let the surviving signed cyclic readings of F115-28 be separated by positive forward gaps g_i summing to d, including wrap. Set h=max g_i and H=M^(d−h). The minimum maximum-coordinate distance D for **this** set is at most H, by changing only the final block before the end of a longest gap. In fact

    H(1−M^(−h)) ≤ D ≤ H.

For h=1 we have D=H. For h≥2 equality at the upper end holds precisely when there is a unique longest gap or exactly two nonadjacent longest gaps (cyclic adjacency). At d=6,M=3 two erasures can therefore have very different effects: adjacent erasures give gaps 1,1,1,3 and distance 27; gaps 1,1,2,2 give 80; gaps 1,2,1,2 give 81. The same number of survivors permits integer errors of 13, 39 or 40.

F115-58. Exact three-state calculation and derivation. Group each surviving leader with the blocks up to but excluding the next surviving leader. Let X_i be the ordinary signed difference of that group read as a radix-M integer and Z_i the integer with only the leading block unchanged and all its lower blocks negated. At its own reading the group contributes Z_i times W_i=M^(d−g_i). Subsequent groups contribute the negative of their X values until a wrap, then positive. Use anti-periodic extension to absorb that sign change. Suppose all responses are below H in magnitude. Since the remaining tail has magnitude less than W_i, necessarily Z_i is zero or ±1. Zero forces the whole group zero. For a nonzero group there are exactly two possibilities by the leading-place bound:

* Same orientation: X_i=(2M^(g_i−1)−1)Z_i.
* Opposite orientation: X_i=−Z_i.

Both are realizable, the opposite orientation requiring length at least two. In the same orientation use a leading unit followed by maximum differences of its sign. In the opposite orientation use a single opposite unit at the bottom. Each |X_i|≤(2/M)(M^g_i−1), so any remaining tail is bounded by (2/M)(W_i−1). A shorter active group would then have response greater than W_i/3≥H. Only longest gaps can be active.

Each active Z must have the sign of the next active X after extending anti-periodically, to achieve any cancellation. Hence at least two groups must be active and the number of opposite orientations must be odd. A same-orientation group cannot follow a shorter gap: that preceding inactive reading would see a leading contribution of size at least (2M^(h−1)−2) times its next place, already giving at least H. Conversely a choice satisfying these rules permits consistent signs by walking once around the circle. Every active reading then has strict cancellation, and inactive longest gaps have tails below H. At an inactive shorter gap with weight W the next group of length g is either inactive or opposite, so the tail magnitude is below 2W/M^g. For clarity, when the next group is also inactive and short, skip all intervening inactive groups before applying this estimate: the first active group has length h. If it is same-oriented it must be preceded by a longest gap, so there is an additional divisor of at least M^h before its contribution. If opposite, 2W/M^h≤2H/M<H. In both cases the reading is below H.

An adjacent pair of longest gaps allows an opposite followed by a same orientation. Three longest gaps anywhere allow three opposites. With only two nonadjacent maxima or a unique maximum, the conditions are impossible. This yields the upper equality criterion. For the lower bound, consider the active group just before an opposite. The latter's X has magnitude one. Any subsequent active contribution in the tail has leading sign opposite to that X, by the orientation rule. Thus the cancellation at the predecessor is at most H/M^h, giving the lower bound. Two equal gaps h≥2 attain it. This also explains why counting surviving channels alone misses the precision gain.

F115-59. The exact algorithm in mask.py enumerates zero, opposite and same orientations only at longest gaps, then propagates signs and measures the resulting grouped differences. Its worst trial count is 3^m for m longest gaps, independent of radix. Run `python3 -B mask.py`. mask.txt compares against direct SAMcalc signed products on every nonzero difference up to global sign, taking each surviving mask up to rotation for d=2 through 8 with k=1 and d=2 through 4 with k=2. At eight trits, seven of 35 cyclic mask classes fall below their individual upper bounds.

## Count every explanation, even outside the guaranteed noise radius

F115-60. A more general question arose during recovery. When each instrument reports its own interval and the number of bad readings is unknown, how many original words disagree with exactly j instruments? This is accessible without listing the 3^n words. For the opening (30,999,−34,36) example allow a tolerance of one everywhere. The exact counts from zero through four misses are **0,1,0,6,74**. Only one word misses one band and no word misses exactly two. For the erasure example with tolerance four the counts across the three actual observations are 1,0,20,60. Both nearest words equal (1,0,−1,1). Run `python3 -B ledger.py` to obtain ledger.txt.

F115-61. The key is a one-dimensional coordinate moving around a circle. Take N=3^n, R=N+1 and center each word value between ±(N−1)/2. At trit i read the cyclic order with wrapped digits negated. Denote this value by T_i, its first trit by a_i. Then

    T_(i+1)=3T_i−R a_i,       T_n=−T_0.

Every auxiliary observation in F115-38 reads T_i. A signed reading starting with a block of width w and value v reads 2Hv−T_i where H=N/3^w. The integer T_i belongs to the centered H-wide block at Hv. Inside that block the reading reverses the order of the H integers. Consequently an arbitrary inclusive integer band pulls back to at most **three ordinary intervals**: the two partial end blocks and the complete intermediate blocks joined together. This remains true even if a block contains millions of trits. Omitted observations contribute no tests. The construction works for any finite family of interval tests at any phases via ledger.build, with intervals supplied explicitly.

F115-62. Form a partition at each phase using boundaries at half integers. Include ±N/2, the leading-trit cuts ±N/6, and the boundaries just outside each inclusive test interval. Double all coordinates so boundaries are odd integers. For every cut z at a phase, carry that cut and its negative forward under multiplication by three modulo 2R for **two full turns**, assigning each result to the appropriate phase. Representatives lie between −N and N. Since N²≡1 modulo 2R, further turns add nothing. Each phase has O(n+d) cells for d signed observations.

On a cell the leading trit and every test result are fixed on its integer points. Map the cell by its affine rule to the next phase. Connect it to every target cell covered by the image. All image endpoints in range are cuts by construction, so a target cell intersected in its interior is covered. Follow a path for n steps, requiring its terminal cell to be the reflection of the starting cell. Such paths are in bijection with the original words. Every word supplies a path. Conversely compose the inverse branches along a covering path and precompose with reflection. This contraction maps the closed starting cell into itself. Its unique fixed point has forward relation

    N T_0 − R Σ a_i 3^(n−1−i) = −T_0,

so T_0 is exactly the integer with the indicated trits. No trajectory can then lie on a half-integer boundary. This establishes both existence and unique counting. Each layer has O(n+d) edges since the affine map is increasing separately on just three leading-trit pieces, with disjoint cell interiors on each piece.

F115-63. If cell C misses m tests, weight its outgoing edges by z^m. Sum the weights of the reflected paths. This gives the desired mismatch polynomial. Evaluate at z=3^(n+1) using scale-zero SAMcalc TernaryBall multiplication and addition. Every final coefficient is at most 3^n, so ordinary repeated division into (n+1)-trit slots recovers all counts exactly. Even open path coefficients between fixed cells at a fixed step are at most 3^n: for fixed branch trits and terminal cell, taking inverse images of an interior point fixes the path uniquely. With separate propagation from each starting cell this takes O(n(n+d)²) integer updates on polynomial-size operands. The minimum-cost version keeps a smallest cost and lexicographically earliest trit tuple at each step instead of a generating value. The standard library handles cell construction, graph iteration and tuple comparison; SAMcalc supplies the packed arithmetic. No matrix of size 3^n is formed.

F115-64. One turn of refinement failed. At n=2 the initial cuts in doubled coordinates were −9,−7,−3,3,7,9. The image of −7 under its branch is −1, absent from the next set, leaving only five paths instead of nine. The same implementation raised an assertion on the opening example. The cause is that 3^n is −1 modulo R but **R−1** modulo 2R. At an odd cut the half-unit shift matters. The two-turn correction in F115-62 supersedes ledger_initial.py. This local implementation fault had no engine control_outcome.

## Distances and ambiguous pairs without enumerating differences

F115-66. The reflected graph has a second use. A difference has digits in [−2,2], with multiple expansions allowed. Use the larger integer domain [1−N,N−1], retaining an edge for **each** possible digit x and restricting its starting coordinate by |2·3^(n−1)x−T|≤D_i when the ith channel has threshold D_i. The shift is 3T−(N+1)x. Each allowed edge gets weight 3−|x|, the number of ordered pairs of trits having that difference. The reflected path sum is the count of all ordered pairs within all specified coordinate thresholds. Subtract N diagonal pairs and halve to get distinct unordered pairs. This counts ambiguities for unequal independent observation radii by setting each D_i to twice its radius. Use None at missing positions.

The derivation in F115-62 extends because each label gives a separate affine branch. A reflected path still forces its starting coordinate to be an integer built from the branch labels. Different label sequences at one coordinate now correctly count different digit differences. With doubled boundaries include every representative modulo 2(N+1) in the larger domain, at most two per residue. For mixed transition multipliers whose product is N the same two-turn closure works. Every edge must also respect its own starting interval. The path sum in separation.pairs uses SAMcalc scale-zero multiplication and addition.

F115-67. F115-58's exponential scan can be replaced by a polynomial one. To test a candidate bound D<H use grouped transitions T_next=M^g T−(N+1)X. At a shorter gap only X=Z=0 is allowed. At a longest gap the choices are zero, X=−Z with Z=±1, or X=(2M^(h−1)−1)Z with Z=±1. Clip every branch by |M^(d−g)(X+Z)−T|≤D. The restrictions from F115-58 are necessary, and any accepted labeled path is realizable by the explicit group digits there. Propagate a bit mask of starting cells per cell, separately for paths with and without a nonzero label. A nonzero reflected path decides feasibility. Binary search over D finds the exact mask distance. For p survivors there are O(p) cells per layer from the constant branch count and two turns. Each affine branch has increasing images, so O(p) edges per layer. Direct cut sorting and bit-mask propagation cost O(p² log(p+1)) operations per decision on integers of O(dk+p) bits. The number of decisions is O(dk). This is an exact algorithm at arbitrary gap multiplicity.

F115-68. Run `python3 -B testsep.py`. All ordered gap compositions of totals 2 through 11, at both k=1 and k=2, matched the orientation enumeration. The script also tests prescribed sub-threshold decisions. Twelve seeded per-coordinate bound vectors at each length 1 through 5 gave the same unordered counts as explicit pairs of SAMcalc encodings. Twenty-four equal gaps of size two at radix three gave exact distance 8,247,456,305,787,744,075,379. The final records in testsep.txt include all input gap lists. No enumeration of the 3^48 original words enters the long cases.

## A detector for hidden carries

F115-69. This returns to the arithmetic question that prompted the study. **Add any number of trit words, one signed reading at a time. Every channel sum fits the original width if and only if every original trit column sums to −1, 0 or 1.** This concerns the final raw column sums. Intermediate carries that later cancel are a different question. An individual scalar sum can fit even though some column overflowed.

For example add the words (1,1,−1,0) and (0,−1,0,1). The four signed cyclic sums are 29,7,−33,35, all within ±40. Change the second word to (0,−1,−1,1). The ordinary sum is still only 22 (27−6+1 after combining columns), yet the signed readings become 32,16,−60,34. The third channel detects the hidden overflow. See carries.txt.

F115-70. More generally take **any** signed whole-block design satisfying the cycle criterion F115-17, with d equal blocks of odd radix M≥3, H=M^(d−1), J=(H−1)/(M−1). For a nonzero integer column vector let v be its greatest absolute entry and P its greatest absolute signed reading. Then

    vH−(v−1)J ≤ P ≤ v(H+J).

The upper bound sums absolute weights. For the lower bound take the subset of coordinates of magnitude v. If there is only one, its own reading suffices. Otherwise some leader in the subset sees the next member reinforce its sign by F115-17. The reinforcing digit at weight w dominates all subsequent digits of magnitude ≤v because their total weight is (w−1)/(M−1). Earlier lower digits have magnitude at most v−1. This gives the bound. With v≤(M−1)/2 every reading is at most (M^d−1)/2. At v=(M+1)/2 the lower bound equals (M^d+1)/2 and increases thereafter. Linearity allows signed sums with arbitrary integer coefficients including subtraction, provided the transmitted channel totals themselves are stored exactly. Fewer than d fixed signed block readings cannot suffice for this range check: some block never leads and a lone excess (M+1)/2 there fits every reading. The bound also recovers v exactly within the legal range, because adjacent ranges are disjoint through the first overflow.

F115-71. For trits, apply F115-70 to the difference of two words. They never have opposite nonzero signs at the same position precisely when their maximum reading difference is at most (3^d−1)/2. Seven ordered trit pairs per site are compatible, giving (7^d−3^d)/2 distinct unordered compatible pairs. At the smaller threshold H=3^(d−1) exactly 2d·3^(d−1) distinct unordered pairs remain. Indeed a unit difference on more than one site gives strict reinforcement at some leader and any difference two exceeds H. A single unit difference selects one site, one of two neighboring pairs, and all remaining common digits independently.

F115-72. Run `python3 -B carries.py`. The columns rows check every nonzero vector of magnitude ≤floor(M/2)+2 through d=6 at M=3 and d=4 at M=9, giving exact finite observed minima and maxima by v. The compatibility counts match the reflected path calculation through ten trits. At ten trits the half-range count is 141,208,100. The first rows in testsep.txt labeled first compare H−1 and H for d=4,6,8,10,12, giving zero and the predicted number respectively.

F115-65. Run `python3 -B testledger.py` for testledger.txt. At n=1 through 7 every seeded test compared the entire mismatch polynomial and the earliest nearest word with direct enumeration through anycode.send. The first seven rows give n and test count, totaling 372. The remaining rows give n, largest layer width, elapsed seconds and every mismatch coefficient. In the alternating band study the first nonempty miss count was n/2−1 at n=12,24,48,96. The 96-trit instance accounted for all 6362685441135942358474828762538534230890216321 possible words with a peak layer of 959 cells. The measured 366.892 seconds includes building the graph for the size measurement and again for the polynomial on the run host. This is a single execution with exact integer arithmetic. The first nonempty coefficient for n=96 was 4408747504691422936201057949 at 47 misses. The timing and formula here describe the measured workload.

## A different layout when errors add in quadrature

F115-73. For any Latin design optimal under every erasure count, the kth largest absolute difference is at least M^(d−k). A single unit digit change attains all these inequalities simultaneously. After r erasures the least possible sum of pth powers of surviving absolute differences is therefore Σ_(j=0)^(d−r−1) M^(pj), for p≥1. With all readings present this is optimal among all signed permutation designs since the average single-site cost is fixed. But with a specified number missing we can redistribute the weights. For **four trits and one erasure**, the squared distance can rise from 91 to **99**, retaining the sharp individual-channel separation nine. In Euclidean measurement units the corresponding distances are √91 and √99.

F115-74. Initial search. Set the unsigned rows to (27,1,9,3), (27,1,3,9), (1,27,9,3), (1,27,3,9). The two outer positions trade the largest and smallest weights, leaving the middle powers to the other two. Independent integer screening of all 512 relative signings with first row and first column positive found 336 with minimum squared distance 99 after one erased row. The winning matrix in energy.txt was checked by SAMcalc scale-zero dot products on every nonzero trit difference up to global sign. The recorded frequency table contains 74 designs at 24, 56 at 36, 29 at 12 and 17 at 48. See energy.py.

F115-75. Trial and repair. The first larger design kept the other positions in index order, making some columns cheaper than intended. At six trits paired_initial.py gave squared distance 6885 against the intended 8181 (paired_initial.txt). Rotating those lower positions restored the column balance. The repaired paired.py produced 99,8181,6723,664119 at (m,k)=(2,1),(3,1),(2,2),(4,1) respectively in paired.txt. This is the finite two-copy variant. The general construction below also pairs the signs of the lower positions.

### Grouped reading theorem (F115-76)

Let d=tm with integers t,m≥2 and take d signed readings of d equal balanced blocks, each of odd radix M≥3. Erase t−1 arbitrary readings. Measure distance by the sum of pth powers of surviving absolute differences, p≥1. Write Q=M^p and h=d−t. If Q≥h, the best guaranteed value is

    E = Q^h + t Σ_(j=h−m+1)^(h−1) Q^j.

The same construction attains the sharp maximum-norm distance M^h for every M≥3. This layout targets this particular loss count; F115-28 supplies one layout for all counts at once in maximum norm.

Upper bound. Test changes of one block by a unit. If it occurs among the top t places fewer than t times, erase those occurrences and complete the erasures. The remaining score is at most (h+1)Q^(h−1)<E since Q≥h and t≥2. Otherwise every block has exactly t such positions by slot counting. There are at least m distinct blocks occurring in position t, since that rank has d slots. For each such block erase its other t−1 high occurrences. Its surviving high contribution is Q^h. For any m such blocks, their remaining mh positions have combined weight at most the sum of the largest mh lower slots. These are d copies of each of the next m−1 powers since mh=d(m−1). Averaging gives the upper bound E.

Construction. Group the d input blocks in m groups of t, indexed i=0,…,m−1. Use low-first order a_(i,0),…,a_(i,t−1) inside a group. We describe differences and put

    W=M^h,    U_i=Σ_a M^a a_(i,a),
    V_i=Σ_a M^((t−1−a)(m−1)) a_(i,a).

For each i form floor(t/2) pairs of readings

    W U_i ± Σ_(j≠i) M^((j−i mod m)−1) V_j.

If t is odd add one row with U_i replaced by U'_i=U_i−2a_(i,0) and with the other groups entering positively for j<i and negatively for j>i. Every row uses every power exactly once. A nonzero group's U_i and U'_i are nonzero by positional dominance. Every lower tail has magnitude at most W−1.

Lower bound. The ratio E/W^p is at most two. For m=2 use Q≥t; for m≥3 sum the geometric series and use Q≥2t. If an active group keeps a complementary pair, convexity gives at least 2W^p from that pair. If only one group is active and at least two of its readings remain, the same bound follows because its tails vanish. If only one such reading survives, all other groups' rows remain. A leading magnitude ≥2 suffices. A magnitude one forces |a_(i,0)|≥1. If it is one then all higher group digits must be zero, since a nonzero multiple of M cannot have magnitude two or less. Otherwise it is at least two and the lower terms of V_i are bounded by M^((t−1)(m−1))−1. Either way |V_i|≥M^((t−1)(m−1)). The rows of the other groups therefore supply at least the lower sum in E.

It remains to avoid a complementary pair in every active group when at least two groups are active. This requires floor(t/2) erasures per active group. Hence t is odd, exactly two groups are active, each loses one row from every pair, and both extra rows survive. If in each group one of |U_i|,|U'_i| is at least two, one reading in each has magnitude ≥W. If both are one in one group, that group has only its units digit nonzero with magnitude one. Its contribution to the other group is at most W/M. If the other group has a large leader, two readings there contribute at least W^p[(2−1/M)^p+(1−1/M)^p]≥2W^p by convexity. Finally, if both groups have only a unit difference, their extra rows use opposite relative signs so at least one reinforces its leader. This gives W^p plus at least t other contributions each ≥W^p(1−1/M)^p. Since (1−1/M)^p≥1/(Q−1), this suffices. In every case some surviving magnitude is ≥W. The slot argument or changing a units block in a group and erasing t−1 of its group readings gives matching equality.

F115-77. Run `python3 -B grouped.py` for grouped.txt. The columns are t,m,k with radix 3^k, observed [maximum-norm gap, minimum first, second and third power sums], and the formula list. Every nonzero difference up to overall sign was tested at the eight listed sizes. For t=3,m=3,M=3 the squared result is 728271. For t=5,m=2,M=3 it is 91854. The long ten-trit run visits (5^10−1)/2 representatives. Each reading is evaluated with SAMcalc balanced dot products at scale zero. The script checks the maximum norm and each predicted sum meeting Q≥h.

F115-78. The condition matters. Outside Q≥h the first-power expression fails for this construction. At t=4,m=2,M=3 the observed minimum is 174 versus 189. Differences (2,2,2,−1,−2,−2,−2,1) give (−158,−4,−158,−4,158,4,158,4), losing three of magnitude 158 (grouped_control.txt). At t=5,m=2 the first-power minimum is 506 versus 648. These controls leave open the best design in the excluded range.

## From 959 cells to six states

F115-79. The alternating band calculation in F115-65 has an exact shortcut. For even n=2m≥4 let N=3^n, H=N/3 and R=N+1. At each even index accept [floor(H/4),H]; at each odd index accept [−H/3,H/3]. Use the signed cyclic trit readings. Let F_m(z) count all ternary words by number of missed bands. The six-state formula is

    F_m(z) = Σ_i (A(z)^m)_(i,5−i)
             + m z^(m−1) − (m−1) z^m
             + z^(2m−3) + (m−2) z^(2m−2) − (m−1) z^(2m−1).

Here are the construction and the two corrections, which make the result exact even at small lengths. Set u=T_i/R. The anti-periodic expansion has period two turns. For the next pair of trits p,q and subsequent coordinate v=T_(i+2)/R,

    u = p/3 + q/9 + v/9.

Divide (−1/2,1/2) at −1/3,−1/4,0,1/4,1/3 into six states ordered from negative to positive. Nonzero words avoid these boundaries since R is prime to three and is two modulo four. Each of the nine inverse branches sends each open state into one state: the interior cuts map forward to cuts under multiplication by nine modulo one. The trit endpoints ±1/2 are preserved modulo one as well. For each input state j of v, take any interior representative. Compute output i of u. Add z raised to the sum of these two nominal costs to A_ij:

* The even observation misses unless i=5 or (p=0,q=−1,v<1/4).
* The odd observation misses if q≠0 or |v|>1/3.

These rules appear in sixstate.py, using integer representatives in units of 1/24. Reflection swaps state j with 5−j. An inverse path from j to 5−j determines a unique anti-periodic word by the contracting affine branches. The only possible interior-cut endpoint of an actual periodic coordinate is zero; the zero-word path stays on its initial side of zero, so it contributes no reflected path. All other words occur once.

To verify the rules, a nonzero odd trit forces a miss by leading dominance. When q=0, |T_(i+2)|>H is exactly the odd miss condition. A positive even leader passes when T_i≥H, equivalent to i=5 except at T_i=H. A negative leader cannot pass. With even leader zero the next trit must be −1, since a further-place tail has magnitude at most (H/3−1)/2 below floor(H/4). For this pair the exact test is T_(i+2)≤R−9 floor(H/4)=R/4+15/2. As the coordinate advances by two, T_(i+2)≡1 modulo 9. Since N≡9 modulo 36, precisely one extra value sits in the extension beyond R/4. It is attained at T_i=−floor(H/4).

The zero word adds z^m. The m single-positive-even-site words have T_i=H at their lone unit and move from cost m to m−1. This gives the first correction. For the second, each even position has exactly one exceptional word at T_i=−floor(H/4), whose trits in that frame are 0,−1,+1,−1,+1,…,0. Its two-turn sequence of actual pair costs starting there is

    1, then m−2 copies of 2, then 0, then m−1 copies of 2, then 1.

This follows by substitution in the two band tests. The exceptional coordinate is the unique occurrence in that cycle with initial pair 0,−1. Sliding the observation window of m pairs to include it at each possible position gives cost 2m−3 once and 2m−2 in the other m−1 cases, all one less than their nominal costs. This gives the second correction. The implementation uses the sliding sum itself.

F115-80. The first formula omitted that last endpoint correction. At n=4 it gave [0,2,17,40,22], against [0,3,17,39,22] by direct interval paths. At n=6 the word (0,−1,1,−1,1,0) has T_0=−60, T_2=190. Its even-index reading 60 is precisely the accepted lower endpoint, although 190 exceeds R/4=182.5. The failed script and output are sixstate_initial.py and sixstate_initial.txt. The correction above is included in sixstate.py.

## A native polynomial for the whole mismatch law

F115-81. Six states reduce a second time. Let P_i=1 when i=5 and zero otherwise. Subtract one from each nominal cost, add P_i and subtract P_j on the transition j→i. The resulting cost is the odd miss indicator minus the exceptional even hit indicator (p=0,q=−1,v<1/4) minus P_j. The two subtracted events are disjoint and each forces an odd miss. Thus only costs zero and one remain. In matrix form C(z)=T+zK=z^(−1)D A(z) D^(−1) with D_ii=z^P_i. The transformed nominal polynomial

    B_m(z) = Σ_i z^(1−P_i+P_(5−i)) (C(z)^m)_(i,5−i)

has only nonnegative powers. The total enumerator is

    F_m(z)=z^(m−1)[ B_m(z)+m+(1−m)z
                           +z^(m−2)(1+(m−2)z−(m−1)z²) ].

make_native.py extracts the two coefficient matrices from A(10), since each source has only nine trit pairs. Duck 2.3.5 core 0.11.3 GEN3_PARAMETRIC_CHARPOLY returned FOUR_SIX, complete JSON in FOUR_SIX.json with coefficients ascending in x then z. Its characteristic polynomial is x² times

    x⁴ − (5+7z)x³ + (3+15z+12z²)x²
       + (3−13z−10z²−8z³)x − 3z+10z²+2z⁴.

Cayley–Hamilton gives this quartic recurrence in m for B_m starting at m=2, since multiplying by C² removes the zero-root transient. The exact matrix inputs are six.json and six.submitted.json. This is the sole extra instrument for the coefficient list; the saved list allows offline use.

F115-82. To ask for just one length set z=3^(n+1), n=2m. Form Q(t)=1+q_1 t+…+q_4 t⁴ by reversing the monic quartic in x. Multiply Q by the series starting B_2,B_3,B_4,B_5 and keep its first four coefficients as numerator P. The desired value is coefficient m−2 of P/Q. At every step multiply both by Q(−t). The denominator now has only even powers. Retain numerator terms of the requested parity, halve the exponents after dropping that parity bit and halve the requested index rounding down. This ends at the constant term with denominator one. quartic.py uses SAMcalc balanced_polynomial, BallMatrix and exact direct convolve to carry out these operations. The two endpoint corrections are applied before unpacking. This requires logarithmically many bounded-degree polynomial products, with integer sizes growing to order n² trits. A full spectrum itself has n+1 entries. It is possible to ask for much less.

F115-83. Exactly **m−1 misses** are necessary and sufficient. Nonnegative powers in F115-81 supply the lower bound. Each single positive trit at an even site attains it. Write u_m=(T^m)_(5,0). For m≥3 the number of nearest words is m+u_m, and m=2 adds one further word. At z=0 the characteristic polynomial gives

    u_(m+3)=5u_(m+2)−3u_(m+1)−3u_m    (m≥3),
    u_3=1, u_4=5, u_5=22.

The implementation nearest_count.py uses a five-state form: keep P, negative extreme, positive intermediate, positive small and negative small, merging the two negative nonextreme states. For the zero-cost calculation only the last two signs and the positive threshold are needed. The printed five-by-five matrix has its first and fourth rows equal and its second and third equal. On the resulting three-dimensional image its action in coordinates first, second, fifth is [[3,1,0],[1,0,1],[5,2,2]], with characteristic polynomial x³−5x²+3x+3. Starting from the fifth unit vector, the first coordinate after m−1 steps matches u_m for m=3,4,5, so the recurrences agree throughout. This derivation justifies the small counter independently of the state labels. nearest_count.txt gives the 100,000-trit answer as bit length 101532 and last twelve decimal digits 444133473677, computed in 0.2581 seconds by exact matrix squaring. It asks only for the number of nearest words.

### Typical errors versus nearest words

F115-84. For uniformly random words let J be the number of misses, n=2m≥4. Its exact first two raw moments are

    E J  = 55m/36 − 11m/(4·9^m),
    E J² = (55m/36)² + 1283m/5184 + 3/128
            + (−1112m²+546m+253)/(128·9^m).

Each reading is a permutation. The two acceptance widths are (N+7)/4 and 2N/9+1, giving the mean. For the second moment use the operator (z d/dz)² at z=1 on F_m. Here is a finite recurrence verification valid at all m. The nominal part has recurrence obtained from the quartic by multiplying each characteristic root by z, since its mth term is z^(m−1) B_m. At z=1 the recurrence polynomial factors as (x−9)(x−1)³. Differentiating the annihilating identity once and twice shows that its cube at z=1 annihilates the second derivative sequence: each differentiation introduces only lower derivatives with commuting shift polynomials. The endpoint contributions after differentiation are polynomials of degree at most three in m and are also annihilated. The proposed second-moment expression multiplied by 9^m satisfies the same order-twelve monic recurrence. Thus checking the twelve consecutive integers m=2 through 13 suffices. momentcheck.py forms the raw sums by SAMcalc balanced dot products from the exact full spectra, checking every integer in momentcheck.txt. moments.py and moments.txt retain the earlier discovery calculation through m=23.

F115-85. A normal limit follows as well. The quartic has a simple dominant root λ(1)=9 separated from the other roots at 1. In a complex neighborhood of 1 the corresponding spectral projection is analytic (integrate the rational resolvent around a small fixed circle enclosing just that root). The remaining powers are uniformly exponentially smaller by a second fixed contour inside radius 9. The correction terms grow only polynomially times powers near one. Thus the normalized moment generating function at z=exp(t) has form c(t)[exp(t)λ(exp(t))/9]^m plus an exponentially small term, with analytic c and c(0)=1. Differentiating the logarithm at zero and using F115-84 yields linear coefficient 55/36 and quadratic coefficient (1283/5184)/2 in the logarithm of the bracket. Substituting t=iu/√(1283m/5184) and centering by 55m/36 gives limiting characteristic function exp(−u²/2) for fixed real u. Hence the standardized miss count tends to the standard normal. The nearest-word count and the typical profile are two different readouts of the same six states.

## The shape of the first ambiguity

F115-90. There is a useful complement to irregular bands. Ask how many signed cyclic readings of a single trit word all fit a common symmetric bound. Let n be the word length and H=3^(n−1). Below H only zero survives. At H there are 2n+1 possibilities. Between H and the full range the count has long flat stretches and a sharp change in its growth law.

Extend the trits by a_(i+n)=−a_i. For a nonzero word put a switch at each occupied site whose next occupied trit in this extension has the opposite sign. There are an odd number of switches: one full traversal negates the starting sign. Conversely given a nonempty support and any odd subset of its sites designated as switches, exactly two opposite words realize the pattern. A zero leader never misses a band of radius at least H. At a nonzero leader, the first later nonzero determines the sign of the entire lower tail, so only a switch can cause excess. A lone occupied site switches across the full wrap and has no excess.

F115-91. Let the radius be H+δ for an integer

    0 ≤ δ ≤ floor(3^(n−1−floor(n/3))/2).

The exact number accepted is

    1 + 2n C(δ),

where C counts nonnegative integers at most δ whose ordinary base-three expansion uses only zero and one. Indeed three or more switches imply some switch with next occupied site at distance g≤floor(n/3). Its tail magnitude is at least (3^(n−1−g)+1)/2, above δ. With one switch, choose its position and sign. All later occupied sites before the wrap have the opposite sign. Their tail magnitude is exactly a binary-choice ternary integer of length n−1. The displayed bound on δ keeps the counted expansions within that width. This includes n=1,δ=0.

Compute C in a single scan of δ: at each ordinary digit one add the number of possible lower strings; at a two add twice that number and stop. If no two occurs include the endpoint. contact.py obtains ordinary digits via SAMcalc balanced trits of δ−floor(3^k/2) padded to k places and incremented digitwise. At n=8 the counts for δ=0 through 9 are 17,33,33,49,65,65,65,65,65,81. At n=10^100 and δ=3^20−1 the result is exactly 1+2097152·10^100. Neither H nor a full input word is materialized in that example.

F115-92. At the radii H+floor(3^(n−p)/2), 1≤p≤n, a switch is accepted exactly when the gap to the next occupied site is at least p. A first nonzero at distance g<n makes the excess lie between (3^(n−1−g)+1)/2 and (3^(n−g)−1)/2. This gives the criterion on both sides of the boundary.

Let P_n(a,b) be the sum of nth powers of the p roots, counted with multiplicity, of x^p−a x^(p−1)−b. The full polynomial counting words by number of missed readings at that radius is

    1 + P_n(2+z, 1−z) − P_n(2−z, z−1).

Proof. Assign to each positive gap g the weight w_g=z if g<p and 1 otherwise. On a fixed support, summing over odd switch sets and both orientations gives Π(1+w_g)−Π(1−w_g). To sum a product of gap weights f_g over labeled cyclic supports of size k, take n/k times the coefficient of t^n in (Σ f_g t^g)^k: mark a start, then divide by the k possible marks. Summing over k≥1 gives −n times the coefficient of the logarithm of 1−Σ f_g t^g. Here those two rational functions have denominators 1−t and numerators 1−(2±z)t∓(1−z)t^p. The common denominator cancels in the logarithmic difference. Expanding the numerator logarithms by their roots yields the formula after adding the empty support. No numerical root evaluation is required. Newton sums start with P_0=p and P_j=a^j for 1≤j<p; then P_j=aP_(j−1)+bP_(j−p), with P_1=a+b at p=1.

F115-93. Setting z=0 and expanding the same logarithms gives the exact number of words with no misses,

    1 + 2 Σ_(odd i≤n/p) [n/(n−(p−1)i)] binom(n−(p−1)i,i) 2^(n−pi).

The summation index in this expression arises from the expansion and need not be interpreted as a measured switch count. For fixed p the exponential growth factor is the positive root ρ_p>2 of ρ_p^p−2ρ_p^(p−1)−1=0. The other roots, including those with the opposite constant term, have strictly smaller modulus by the triangle inequality and its equality condition: equality requires the linear and pth terms in 1=2/x±1/x^p to align positively, forcing x positive and the plus sign. Thus at exactly H the exponential rate is zero in log units, but for any fixed relative increase above H the lower growth factor exceeds two by using a sufficiently large fixed p. As the relative increase decreases to zero the upper factor also tends to two by adjacent bounds.

F115-94. If n tends to infinity with n/2^p tending to finite λ, the count divided by 2^n tends to 2 sinh λ. For each fixed i the normalized summand without the outer two is bounded by (n/2^p)^i/i! using n binom(n−(p−1)i−1,i−1)/i. At positive λ, p=O(log n) and the limit term is λ^i/i!. At λ=0 the upper bound suffices. Sum over odd i by dominated convergence.

F115-95. Run `python3 -B contact.py`. Every word through n=9 was measured via SAMcalc signed products. The full polynomial and zero-miss count matched for every p, and direct counts also matched every δ in F115-91's range. In contact.txt the critical rows display n,p and the floor of 10^10 times the count divided by 2^n. With n=2^p, the ratio rises from 2.1114540102 at n=32 to 2.3468294305 at n=8192, approaching 2 sinh 1.

## Between the exact thresholds

F115-96. The crossover has a continuous description in one arithmetic coordinate even though its dependence on δ is a staircase. Let 0≤δ≤floor(H/2) be any integer. Put μ=n C(δ)/2^n, using the same digit count as F115-91. Let A_j count accepted words with exactly j switches at radius H+δ. For any 1≤L≤n, put ε=n/2^L. Then

    Σ_(odd j≥1) | A_j/2^n − 2 μ^j/j! |
       ≤ 2 ε exp(μ+ε) + (2L/n)(2μ)² exp(2μ).

There is also one all-zero word. Thus for μ→λ finite, taking L=min(n,ceil(2 log₂ n)) gives the same 2 sinh λ limit for the normalized total, now without restricting to powers of three. For λ>0 the switch count of a uniformly selected accepted word tends to a Poisson variable of mean parameter λ conditioned to be odd. This identifies the controlling input as the number of admissible one-switch tails.

Proof. Use a uniformly random binary support of length n. For a fixed ordered j-tuple of distinct proposed switch sites, require their occupancy and the radius tests there, with no other switches. Every support meeting the requirements gives exactly two opposite trit words for odd j. Let P be the probability of meeting them, set to zero for tuples with repeated positions. Then A_j/2^n=2n^j E P/j! for a uniformly sampled ordered tuple with replacement.

Take p largest with δ≤floor(3^(n−p)/2). By the digit count, 2^(−p−1)≤C(δ)/2^n≤2^(−p); if p=n the upper bound is equality. Every switch needs an occupied leader followed by at least p−1 zeros. For distinct proposed switches these length-p blocks must be disjoint or the event is impossible. Therefore P≤2^(−pj).

If all selected positions are cyclically separated by at least L, take the L-place window beginning at each one. The next L−1 support digits contribute with the opposite sign to the leader, since no intervening site is itself a switch. All remaining contributions in the direction of excess have absolute sum at most floor(3^(n−L)/2). The truncated ternary prefix, expressed at the original weights, is a multiple of 3^(n−L). At most one prefix can straddle the δ threshold after the omitted digits are restored. Including the occupied leader its probability is at most 2^(−L). Use lower and upper local events by retaining respectively no uncertain prefixes or all uncertain prefixes. A single-switch test has probability C(δ)/2^n, between the same local bounds. By independence of disjoint windows, n^j P differs from μ^j by at most j ε(μ+ε)^(j−1). This argument includes the possible empty tail of a sole occupied site.

The fraction of tuples violating the separation condition is at most j(j−1)L/n by counting pairs, and on those tuples the difference is bounded by (2μ)^j. Multiply the bounds by 2/j!, sum, and enlarge the sums to all positive j to obtain the displayed estimate. The Poisson conclusion follows by normalization. At the exact F115-92 radii, C(δ)=2^(n−p), recovering F115-94.

## Timing the same exact outputs

F115-86. compare_spectrum.py compared all coefficients in a single process using the same SAMcalc 3.0.0 copy, no floating arithmetic in the counts. Each timed call constructs its matrices or recurrence and returns all n+1 coefficients. The separate nearest-count check, JSON hash and file write occur outside the timer. The six-state method powers the dense matrix at z=3^(n+1). Both quartic methods use the saved native coefficients; one uses the same ternary slots, the other the smallest whole-byte power of two above 3^n and byte extraction. The latter also changes the implementation of the endpoint correction. Table entries are individual monotonic-clock seconds on the run host, in execution order across columns, with other run tasks allowed. A dash means no timed trial.

| n | Quartic byte slots | Quartic ternary slots | Six-state ternary | First modal miss count |
|---:|---:|---:|---:|---:|
|96|0.004348|0.004183|0.038732|73|
|256|0.032801|0.037440|0.805928|196|
|512|0.260471|0.315835|8.443679|391|
|1024|2.268029|2.835877|102.755449|782|
|2048|18.719335|28.645163|—|1564|
|4096|153.173954|296.780982|—|3129|

The implementations agreed entry by entry at each common length. compare_spectrum.txt retains timings and hashes. spectrum4096.json holds the last full vector. quartic.txt and spectrum1024.json record a separate sweep. sixstate.txt compares to the general interval graph at 4,6,8,10,12,24,48,96 and extends to 1024. For example the graph measurement in F115-65 took 366.892 seconds at 96 while the specialized calculation returned the same 97 integers in milliseconds. The graph also accepts unstructured bands, a capability outside this specialized recurrence.

## Teaching the calculator a new band schedule

F115-87. Can we avoid deriving six new states by hand for the next question? Fix a finite menu of rational endpoint pairs (α,β). At each trit choose one pair and test a signed cyclic reading against [floor(α·3^n),floor(β·3^n)]. There is a **finite counting machine independent of word length**. A periodic choice of tests therefore has a rational generating function in length and the mismatch variable. This works through all endpoint ties.

Take a common positive denominator q. At a marked site write P for the preceding high-first prefix value of length i, a for the current trit, S for the remaining ordinary suffix of length h. For an endpoint p/q,

    Y=(a·3^h−S)3^i+P,
    qY−p·3^n = qP−r·3^i,     r=qS−(qa−3p)3^h.

The lower test requires this final difference ≥1−q. The upper requires ≤0. Scan from the right storing qS−c3^h clipped to ±2q for all needed integers c. Prepending a trit x just changes the argument to 3c−qx. Clamping c to ±3q is exact after clipping the result since |S|≤(3^h−1)/2. Similarly r may be clipped to ±2q: outside that range qP−r3^i is already beyond the comparison thresholds. From the left store qP−r3^i clipped to ±2q for each needed r. Appending x maps each coordinate to three times itself plus qx, then clips it. Saturated values stay saturated in the same direction. Both scans have finite integer state sets.

Use pairs of scan states as vertices. A trit updates the left component forward and is checked against the right transition in reverse. Start with empty left and end with empty right. Every word has a unique path since both boundary scans are deterministic. Give an edge weight one for a hit and z for a miss. Summing weighted paths gives the complete polynomial. Repeating a fixed schedule raises a single finite matrix to successive powers, so its resolvent yields the asserted rational generating function. compilebands.py merges scan states by identical present comparisons and successive transition refinement. This preserves every edge decision on each word. No claim of smallest state count is needed.

F115-88. The alternating pattern compiled from denominator 36 to 45 states in each scan before merging, then 20 on each side and 1200 labeled edges. The centered floor band with endpoints −1/4,+1/4 compiled to 10 states per side and 300 edges. The two-site schedule (−1/5,1/7),(0,1/3) used 81 states per side and 19683 edges. For each schedule the whole polynomial agreed with independent interval paths through length ten, including odd lengths. Run `python3 -B compilebands.py` for compilebands.txt.

F115-89. Compress the transfer again. Use a candidate evaluation z=3^12. compress.py forms a Hankel system from consecutive exact observations using the staged engine's rational _inverse and _matvec, checks a candidate with LinearRecurrence and unpacks signed radix slots. Unlike recover_decays, this asks for a recurrence without positivity or a prescribed rational root grid. This stage proposes coefficients. certificate.py supplies the all-length argument.

Suppose a period matrix has dimension D, and a proposed recurrence of order k has integer polynomial coefficients c_i(z). For each length let the residual be the actual polynomial less the predicted sum over the preceding k polynomials. This sequence obeys the period matrix's characteristic recurrence of order D by linearity. It is enough to check D consecutive residuals starting from the declared initial offset. If the longest word tested has length L, every absolute residual coefficient is bounded by

    3^L (1 + Σ_i sum of absolute coefficients of c_i).

Choose a power of three strictly larger than that bound. A vanishing residual evaluation at this point forces every coefficient to vanish by consecutive reduction modulo the radix. Thus one evaluation per length, using exact integers only, certifies the entire bivariate identity. The centered calculation gives order seven starting from offset two (first predicted length nine), D=100, L=108, norm factor 64 and 112-trit slots. center.json contains the exact coefficients in ascending mismatch degree and initial values. The evidence differs from merely checking a list of small lengths: the finite dimension fixes how many residuals suffice.

## Rare misses can be counted at enormous word length

F115-97. In the centered floor experiment use exactly [floor(−3^n/4),floor(3^n/4)] at every site. Notice the one-unit asymmetry at the negative end. Let f_(n,j) count words with exactly j misses. For every fixed j≥1, **f_(n,j) is eventually a polynomial in n of degree 2j with leading coefficient 2^(j+1)/(2j)!**. In particular there is just one zero-miss word for n≥3 and there are exactly 2n(n−1) one-miss words for n≥4.

Derivation. Write the all-length generating function as P(t,z)/Q(t,z) using F115-89 and center.json. Q=1−Σ c_i(z)t^i, and P is obtained by convolving Q with the first nine word polynomials, keeping lengths zero through eight. Extract z coefficients P_j,Q_j. Then Q_0=(1−t)^3 and Q_1=−2t²(1−t). Put N_0=1+t+t²−2t³. Define

    N_j = (1−t)^(2j−2) P_j + 2t² N_(j−1)
          − Σ_(i=2 to min(6,j)) Q_i (1−t)^(2i−3) N_(j−i).

Equating coefficients gives Σ_n f_(n,j)t^n=N_j/(1−t)^(2j+1). The first numerator is t+3t²−4t⁴+7t⁵−3t⁶. Thus N_1(1)=4 and N_j(1)=2N_(j−1)(1) for j≥2. Each numerator has degree at most 3j+5, by induction using deg P_j≤8 and deg Q_i≤i+3. The coefficient formula

    f_(n,j)=Σ_(l≤n) [t^l]N_j · binom(n−l+2j,2j)

therefore equals the full polynomial once n≥j+5, since any omitted terms then have upper argument in [0,2j−1]. The leading coefficient follows. For j=1 the shorter numerator gives n≥4 directly. This calculation depends on the number of misses requested, without iterating to length n.

F115-98. If F_n(z)=Σ_j f_(n,j) z^j for these centered bands, then

    F_n(z/n²) → 2 cosh(√(2z)) − 1

locally uniformly in complex z, interpreting the right side by its entire power series. The numerator recurrence after j=8 has fixed finite span and fixed polynomial multipliers; submultiplicativity of the coefficient absolute sum bounds that sum by C^(j+1) for some constant C. For j≤n use binom(n+2j,2j)≤(3n)^(2j)/(2j)!. This gives a summable bound on every compact set after scaling. Sum the limiting coefficients of F115-97.

F115-99. At the other extreme the count missing **every** band is two for odd n≥3 and 2·2^(n/2)−2n for even n≥2. To see this take the top coefficient in the order-seven recurrence: the surviving terms give b_n=4b_(n−2)−5b_(n−4)+2b_(n−6) for n≥9. Its step-two characteristic is (x−1)²(x−2). The initial counts at n=2 through 8 are 0,2,0,2,4,2,16. These give the displayed formulas (n=2 also satisfies the even formula).

F115-100. Run `python3 -B centered.py`. The program uses SAMcalc convolve and balanced_dot_product to build the numerators through j=12 and evaluate the coefficient formula. Direct scan polynomials through n=40 agree for all tested j including the all-miss parity law. At n=10^100 the exact count for twelve misses has 7907 bits and residue 797760695 modulo 1000000007. centered.txt retains every numerator and all thirteen size and residue pairs.

F115-101. The second certificate is complete. Repeat the pair of bands with endpoints floor(3^n times (1/12,1/3)) and floor(3^n times (−1/9,1/9)) at even lengths n. The F115-89 construction again gives order seven in the number of pairs, from offset two. Here D=400, L=816, norm factor 670, radix 3^822. The first prediction is for n=18. The 400 exact residual tests took part in a 375.36 second run including construction. See certificate.py, certificate.txt and alternating.json for every initial polynomial and recurrence multiplier.

## What a single failed reading tells us

F115-102. Start at zero and widen the allowed range [−R,R]. Before any other word fits every band, how many fit all but one? **At first the count grows in equal steps. Then it grows like a Fibonacci sequence in the word length.** The same arithmetic explains both.

For n≥2 set H=3^(n−1), extend the word by a_(i+n)=−a_i, and write the signed reading at i as

    C_i = H a_i − Σ_(t=1 to n−1) 3^(n−1−t) a_(i+t).

For floor(H/2)≤R≤floor(5H/6) the count with exactly one miss is

    2n · (1 + #{2≤l≤n : 2H/3 + (3^(l−2)−1)/2 ≤ R}).

A zero leader passes. Each maximal run of equal nonzero trits ends in a miss, since the missing first cancellation leaves at most (H/3−1)/2 in the remaining places. Even a fully occupied circle has a run end because of the sign reversal. Thus a single miss requires one run. For each length l there are n starts and two signs, including when l=n. A singleton works. In longer runs the penultimate site gets cancellation H/3 followed by the inverted initial l−2 digits in the lowest positions, giving the displayed threshold. Any earlier site sees two equal successors and thus cancellation strictly above H/3. This explains why n=4 gives 8,16,24,32 words at R=13,18,19,22.

F115-103. For 1≤g≤n−1 take R=H−ceil(H/(2·3^g)). An occupied site passes precisely when its next occupied site is at distance ≤g and has the same sign in the extended word. Indeed a first successor at distance d has weight H/3^d with total later weight (H/3^d−1)/2, so the two sides of the cutoff are disjoint. A solitary occupied site misses. For exactly one miss choose that last occupied site and a sign, then step backwards by any composition of any span ≤n−1 with parts 1 through g. There is a unique sign switch on returning, with the solitary case counted by the empty composition. Hence the count is

    2n Σ_(t=0 to n−1) c_t,    c_0=1,    c_t=Σ_(d=1 to min(t,g)) c_(t−d).

For g=1 this gives 2n², for g=2 it gives 2n(Fibonacci_(n+2)−1) with Fibonacci_1=Fibonacci_2=1, and for g=n−1 it gives n·2^n.

F115-104. At the same radii the polynomial for **all** miss counts is

    1 + P_n(2+z,z−1) − P_n(2−z,z−1),

where P_n(a,b) sums nth powers of roots with multiplicity of x^(g+1)−a x^g−b. In the odd switch filter of F115-92 the sum and difference of stay and switch weights are (1+z,1−z) for short distances and (2z,0) for long ones. Summing these against t^d for d≥1 gives A_± with 1−A_±=(1−(2±z)t+(1−z)t^(g+1))/(1−t). Taking n times the coefficient of t^n in log((1−A_−)/(1−A_+)) counts marked cyclic supports with the correct start multiplicity. Add the empty word. For g=1 the statistic is exactly the run count.

F115-105. At R=2H/3 the miss count equals the run count plus one for each run of length ≥2 whose penultimate site sees an opposite next active trit **after** the last trit of that run within its n−1 successors. This is the sign of the tail beyond H/3. In a single run of length two this tail is empty and equality passes. A single longer run sees its own inverted start. With two or more runs every next run is visible.

F115-106. Run `python3 -B phase.py`. For n=2 through 10 this uses every word's SAMcalc dot products to check every integer radius of F115-102, every coefficient for every g in F115-103–104, and the site rule of F115-105. phase.txt lists breakpoints, critical histograms and counts for one miss in increasing g. At n=10 the latter are 200,2860,6520,8640,9600,10000,10160,10220,10240.

## How close to the threshold matters

F115-107. There is an exact calculation even when the radius approaches 2H/3 exponentially closely in relative terms. Let 1≤g≤n−2 and use either

    R_± = 2H/3 + floor(±H/(2·3^(g+1))).

For a fixed choice of side and each e=±1 define h=−e on the plus side and h=1 on the minus side. Put

    E_e = e t + h t^(g+1)
    Q_e = (1−t)² − z(t²+e t) − z(z−1)t E_e.

Then the miss polynomial is 1+n[t^n] log(Q_−1/Q_+1). For the exact center 2H/3 use E_e=e t and add 2n(z−z²).

To derive this, split a nonempty word into runs. Each run contributes a length l≥1 and a distance d≥1 from its last trit to the next start. Its total span is l+d−1. A stay in sign requires d≥2. A switch allows d≥1 and carries the marker e, so summing e=1 and subtracting e=−1 enforces odd switch parity with two initial signs. The last site always misses. The only other possible miss is the penultimate site, since two immediate equal successors give cancellation at least H/3+(H/9+1)/2. After the first successor a visible next run at distance d from the last site contributes leading magnitude H/3^(d+1), later uncertainty less than half that. On the plus side an extra miss requires a switch at d≤g. On the minus side it requires a switch or a stay with d>g. These are exactly the distance series E_e/(1−t). For a solitary length-two run the next start is invisible, d=n−1, correctly classified by both sides. At exact center this run needs the stated correction.

The run series is z(t²+e t)/(1−t)² plus z(z−1)t E_e/(1−t)² for the extra miss in lengths ≥2. Subtracting from one gives Q_e/(1−t)². For k runs mark the first start in n ways and divide by k choices of mark. The logarithm implements this division. To count just j≥1 misses, only k≤j terms contribute. Expand the sparse numerator to power k and replace each t^q by binom(n−q+2k−1,2k−1) if q≤n, zero otherwise. This uses a number of integer operations bounded solely in terms of j. It need never form H.

F115-108. Take g/n→α in (0,1), fixed j≥1, and write x₊=max(x,0). On the plus side the number with j misses divided by n^(2j) tends to

    4/(2j)! Σ_(odd m≤j) binom(j,m) (1−mα)₊^(2j−1).

On the minus side divide by n^(2j−1). For j≥2 the limit is

    2/(2j−2)! Σ_(m=0 to j−1) (−1)^m binom(j−1,m) (1−mα)₊^(2j−2).

At exact center use α=1 in the latter formula. For j=1 the minus and center counts are 2n and 4n respectively.

Indeed k<j runs contribute O(n^(2j−2)), by counting compositions of run lengths and zero gaps with a marked origin. With j runs no penultimate misses are allowed. On the plus side the leading configurations have j long runs and j positive zero gaps. Fixed singleton lengths or vanishing gaps cost a power of n. Choose m odd switched boundaries, subtract g zeros from each switched gap, and count the remaining compositions in 2j parts. The prefactor 2n/j accounts for signs and marking. At mα=1 the remaining span is o(n), giving zero after scaling. On the minus side all switches must follow singleton runs, so the leading configurations have just one singleton, which marks the start uniquely. Its outgoing boundary is the only switch. The other j−1 gaps have at most g−1 zeros each. Inclusion-exclusion in 2j−1 parts with prefactor 2n gives the second sum. At center the caps disappear.

F115-109. The initial plus-side expression used 2/(2j)! and undercounted by a factor of two. In particular n=100,g=25,j=1 gave 15000 against 7500. The coefficient from 2n/j times n^(2j−1)/(2j−1)! is 4/(2j)!, retaining both signs. See critical_initial.py and critical_initial.txt, also retained as critical.txt. No native control_outcome was returned for this local comparison.

F115-110. The exact formula passed all 81 length and band combinations for n=2 through 10, every coefficient, using direct SAMcalc readings. Run `python3 -B critical.py` for these checks and the corrected large-length comparisons, or `python3 -B critical_limit.py` for just the latter. critical_limit.txt records n, side, j, exact bit length, residue modulo 1000000007 and n times relative deviation from the leading expression using g=n/4 on both sides. At n=10^100 the plus count for j=8 has 5270 bits and residue 646387934.

## A counter for every integer radius below first contact

F115-111. For n≥2 and floor(H/2)≤R<H the following finite algorithm counts exactly the words with a single miss in O(n²) transitions on O(n)-bit counts. The menu has no operation for counting signed cyclic suffix inequalities. onemiss.py uses SAMcalc balanced digit conversion, exact dot products and scale-zero additions with Python organizing transitions.

Every switch of active sign forces a miss because its negative leading cancellation dominates all later places. Rotate immediately after the unique miss and choose the global sign so the last digit is 1. All nonzero digits in this orientation equal 1, and every binary word ending in 1 has that final miss. This also covers the solitary 1. Multiply any valid oriented count by 2n. For each earlier occupied site, require cancellation ≥D=H−R. Impose the same test at zero sites after the first 1 as well. This changes nothing because cancellation S_i satisfies S_(i+1)=3S_i−H a_(i+1)−a_i, so a zero successor preserves the lower bound.

Let m=n−1. Round D **upwards** to the smallest integer A with m ordinary ternary digits all in {0,1}. If none exists, only the solitary 1 works. Otherwise remove trailing zeros, keeping the leading zeros, to obtain the pattern q of length L. For every nonempty suffix after the first 1 compare with q extended by zeros.

* A smaller first differing digit fails. Even filling the rest with zeros beyond the suffix gives a binary-trit integer below A and hence below D. Wrapping subtracts a nonnegative amount.
* A larger first differing digit succeeds. After that digit the combined worst effect of the two tails is strictly less than its place weight, even allowing negative wrapped digits.
* A matched proper prefix fails by the first argument, since q ends in 1. A match longer than L is impossible at the end. An exact suffix q passes precisely when the first m−L digits of the oriented word have ternary value ≤A−D. These are exactly the digits subtracted on wrap.

Use a state before the first 1, then remember the longest suffix matching a prefix of q. All shorter ties are its borders. On each digit compare against the required next digit for every tie including the empty one. Reject if any comparison fails, keep the longest surviving equality, and drop strict successes. The supplied failure links implement this in constant lookup time per transition by reusing the next-shorter border's transition. Unreachable rows need no valid border calculation. For an exact q match at the end reject if a proper nonempty border remains. In parallel track the three-way comparison of the first m−L places with the padded A−D. This uses O(n) live counters. For example at n=4,R=22, the strict count is eight and ties supply twenty-four more.

F115-112. Run `python3 -B onemiss.py`. Every radius in the stated interval was compared with direct SAMcalc measurements on every word through n=9. The n=9 check spans 3281 radii, with 2021 requiring the tie term. At R=6196 it contributes 594 to a strict count of 990. onemiss.txt records n, radius count, nonzero tie cases, maximum (ties,R,strict), then timing rows for D=floor(H/11), floor(H/13), 1 in that order. At n=2000 the first two gave identical total residues 205252492 modulo 1000000007 in about 0.04 seconds each. D=1 took 7.35 seconds with the long prefix of zeros. Times include setup within count on this host.

## Choosing how quickly the number of explanations grows

F115-113. Fix j≥1 and let A_(n,j)(β) count the n-trit words missing exactly j of the bands [−floor(βH),floor(βH)]. For **every fixed j**, the following regimes hold.

| β | Growth |
| --- | --- |
| [1/2,2/3) | Θ(n^j) |
| 2/3 | order n^(2j−1), constants in F115-108 |
| (2/3,5/6] | asymptotic to 2^(j+1) n^(2j)/(2j)! |
| (5/6,1) | nth root tends to a continuously tunable rate strictly between 1 and 2 |

Below 2/3, j well-separated singletons give the lower bound. For the upper bound choose G so that 1/(2·3^(G+1))<2/3−β. Each run followed by G or more zeros costs an extra penultimate miss if its length is ≥2. This follows by bounding the tail beyond its last digit. Cluster k≤j runs by cutting at those long zero gaps. With c clusters there are at most c start coordinates, k−c interior run lengths and at most j−k free final lengths. All intervening short gaps and signs have bounded choices. If no long gap occurs, one start and k−1 lengths suffice, since the total length is fixed. This gives O(n^j).

Above 2/3 through 5/6, every run still costs a miss, but now G sufficiently large ensures no extra miss in a run followed by ≥G zeros. Among j runs those with a bounded gap contribute O(n^(2j−1)). The leading count with positive gaps is 2^j(n/j) binom(n−1,2j−1) by marking a start, choosing signs and composing the length. This also explains the constant shared with the asymmetric integer endpoints in F115-97.

F115-114. For 5/6≤β<1 put δ=1−β. Among infinite binary sequences whose every suffix has ternary fractional value at least δ, let w be the lexicographically least. It exists by compactness, starts with zero (0111… qualifies), and every shift is ≥w. The limit of the nth root in F115-113 is the unique λ≥1 satisfying

    Σ_(i≥1 : w_i=0) λ^(−i) = 1.

Positions here start at one. At β=5/6 only position one is zero and take λ=1. For β>5/6 a sequence with an additional sufficiently late zero followed by all ones qualifies. A positive δ rules out all zeros, giving λ<2.

Here is the counting argument. A valid sequence is read in blocks w_1…w_(i−1)1 for any i with w_i=0. At the first strict difference from w such a block ends, and comparison starts afresh. Every suffix beginning inside a completed block strictly exceeds the matching prefix of w by the end of the block, because shifts of w dominate w and the last digit was raised. A finite prefix thus consists of completed blocks and at most one unfinished prefix of w. Let c_t count concatenations of completed blocks of total length t including c_0=1. Then c_t≤λ^t by the recurrence over last blocks. Also c_t^(1/t)→λ. Restrict to finitely many allowed lengths including one. At their own root the normalized recurrence is a convex average, bounded below by the positive minimum over the initial terms. Increase the cutoff to recover λ.

For an upper bound cut after the j misses. Within each piece from the first occupied site to the terminal miss, signs agree, since a switch forces a miss. Read the digits after that first site as binary. Appending all ones gives a valid infinite sequence. Each active predecessor passed, replacing subsequent digits by ones can only increase cancellation, and a zero predecessor after an active one inherits the inequality by shifting. Thus each piece has only polynomially many choices beyond its exponential factor, including starts, signs and unfinished prefixes.

For a lower bound put a 1 then any concatenation of completed blocks of length n−1. Every nonfinal active site passes even on wrap. The first strict improvement over w dominates the tails, since the finite negative tail has magnitude strictly less than half the differing place and the w tail at most half. The final site misses. For j>1 reserve a fixed extra length for j−1 more isolated ones, with enough zeros before each to ensure that the preceding occupied site misses even with maximal subsequent cancellation. The final one still misses by sign reversal. The fixed length cost preserves λ.

F115-115. **Inverse design.** Specify 1<λ<2. Start with r=1, repeatedly emit b_i=floor(λr) and replace r by λr−b_i. Set

    B(λ) = 1/2 + Σ_(i≥1) b_i / 3^i.

Then β=B(λ) has exactly the requested rate. Indeed the expansion sums to one in base λ by telescoping. Each positive shift is lexicographically smaller than b since its starting remainder is <1 and the digit algorithm is increasing in its initial value (equal infinite strings imply equal values). The complemented sequence w=1−b therefore meets all suffix bounds and attains equality at its start. Ternary ordering makes it the least eligible sequence. F115-114 now gives λ.

The rate is nondecreasing in β because the one-miss set increases below H. No nonzero word can have zero misses there. Every intermediate rate occurs, so adjoining the limiting value 2 at β=1 gives continuity. This endpoint denotes a left limit. At the actual radius H the zero-miss set changes.

F115-116. Every plateau has explicit endpoints. When the greedy expansion terminates with its last 1 at position m, form b⁻ by repeating the first m digits with that 1 changed to zero. The entire closed interval from B⁻=1/2+Σ b⁻_i/3^i to B has the given rate. If the expansion never terminates the only radius fraction is B.

To see this, for fixed λ the greedy digits through any finite position are stable under small increases of λ. Before a digit changes, the positive remainder multiplied by the base increases strictly, starting from the initial value one. If a remainder hits zero, it remains small for any fixed number of later steps on approach from above. From below, nonterminating prefixes are also stable. At a terminating digit the emission instead falls to zero and the remainder approaches one from below. Each subsequent block of m digits repeats this left limit by the same argument. The ternary tail is uniformly bounded, so these are the one-sided limits of B. Since B is a strictly increasing right inverse of the continuous monotone rate, the limits exhaust its fibers.

In particular the golden ratio has greedy digits 11000… and left limit 1010…, so **every β from 7/8 to 17/18 gives the golden ratio**. The ternary digits of B−1/2 take only two values. The complement of this closed digit set is a union of intervals on which the rate is constant. Its containing set has measure zero by the 2^k intervals of length 3^(−k)/2. Thus the continuous rate varies on a null set.

F115-117. At β=5/6+3^(−k), k≥3, the greedy expansion has ones exactly at positions 1,k for the root of λ^(k−1)(λ−1)=1. Indeed all intermediate remainders are λ raised to strictly negative powers and the final subtraction leaves zero. Consequently λ−1 is asymptotic to log(k)/k. Substitution of (1±ε)log(k)/k into x(1+x)^(k−1) brackets one for every fixed small ε. By monotonicity this gives the same equivalent at arbitrary approach from above with k=floor(log₃(1/(β−5/6))).

F115-118. The first implementation used strict comparisons even when a partial expansion had already reached a bracket endpoint. At β=5/6 it waited for the second 1, whose distance diverges as λ decreases to one. The run was interrupted after the five inverse designs. staircase_initial.py and staircase.txt (copy staircase_initial.txt) preserve it. No control_outcome was returned locally.

F115-119. Run `python3 -B staircase.py` for the corrected calculation. For rational trial rates strictly inside (1,2) the expansion cannot be eventually periodic, since summing such a geometric tail would give a monic integer polynomial for a nonintegral rational root. Thus endpoint comparisons may stop on equality of either tail bound, and comparisons with rational β terminate. SAMcalc scale-zero products propagate the exact scaled remainder, and balanced_polynomial evaluates 160-digit designs. staircase_corrected.txt gives inverse designs for five rational rates, 48-step dyadic enclosures for ten radius fractions and ten onset cases, and direct finite one-miss comparisons for four radius fractions. For 7/8,9/10,11/12,17/18 the common bracket is [455436079300426,455436079300427]/2^48. At length 1280, dividing by 2n times the lower bracket endpoint to power n gives respectively 0.723607, 0.894427, 1.000000, 1.170820. The same growth rate hides a second dependence on radius.

## Inside a plateau there is another staircase

F115-120. Write b for the greedy expansion of one in base λ, 1<λ<2. For every position d with b_d=1 take the block

    W_d = (1−b_1)…(1−b_(d−1))1.

Let c_t be the number of ordered compositions of t using these lengths, and U_N=Σ_(0≤t≤N)c_t, zero for N<0. At the designed fraction B(λ) **the exact one-miss count is 2n U_(n−1)**. In the orientation of F115-111 every eligible word has the unique form

    0^k 1 P

where P is a concatenation of complete blocks. Indeed w=1−b. After an occupied digit a smaller first differing bit from w cannot pass even with a positive tail of all ones, and an unfinished prefix followed by the nonpositive wrap fails since w is never eventually zero. Such a tail of zeros would give a shift of b consisting of all ones, excluded by the greedy comparison. Every strict reset succeeds by F115-114. This gives the claimed exact formula.

A useful test for finite candidate b ending in 1 is that every nonempty proper suffix is lexicographically smaller than b with zeros appended. For a candidate with at least two ones starting with 1, choose the root Σ b_i λ^(−i)=1. If b has a strictly smaller suffix at first differing position r, its discounted value is at most the prefix sum through r−1 plus λ^(−r) times the maximal suffix value (including b). A maximum greater than one is impossible by this inequality. Equality for a proper suffix would require a subsequent shorter suffix of value one. Choosing a shortest such proper suffix rules this out. Thus every proper remainder is below one, exactly the greedy rule.

F115-121. Now suppose b terminates at m. Fix β anywhere on its plateau [B⁻,B]. Put

    N=n−1−m,    C=1/2 + 3^m(β−B).

The one-miss count divided by 2n is exactly

    U_(n−1) − U_N + rank_N(C).

For N<0 the rank is zero. Otherwise it counts the U_N words 0^k 1 P of length N+1 whose first N digits, read as a ternary fraction, are ≤C. This cuts down the choices only when the final block is W_m. To compute it, count shorter lexicographic branches by their remaining c_t values and descend only the tied branch. The blocks form a prefix code. This is implemented by plateau.rank.

Here are the boundary details. At B⁻ the cancellation target is the periodic ternary fraction repeating W_m. If x is the finite fractional value of W_m, that target is x/(1−3^(−m)). All candidates already have the form in F115-120 by monotonicity. A shorter block beats this target strictly by its last digit, as does any suffix starting strictly inside any block. For the latter, the corresponding shift of w dominates w, and the final bit was raised. The first m−1 places of the periodic target agree with w. Starting at a whole W_m leaves a tie. If the following site after consuming this block has sufficient cancellation, the current one does too, because x+3^(−m)δ≥δ for δ=1−β. The shorter available continuation omits only nonpositive wrapped digits. Thus work backwards from the last block. If that block is W_m the exact test at its preceding site is x−3^(−m) times the wrapped prefix fraction in the sense of x−(3^(−m)·fraction) ≥ δ. Since 3^m(x−δ)=C this gives the rank formula.

F115-122. Let ρ=1/λ and M=Σ_(d:b_d=1) d ρ^d. Then c_t is asymptotic to λ^t/M. Indeed 1/(1−Σ b_d t^d) has a simple pole at ρ and no other pole of that modulus by the triangle equality and b_1=1. Its denominator is analytic inside the unit disk, leaving a strictly larger disk after the pole is removed. Hence U_N is asymptotic to λ^N/((1−ρ)M).

For a terminating b, form a random infinite ternary fraction X with k leading zeros of probability (1−ρ)ρ^k, then a 1, then independent blocks W_d chosen with probabilities ρ^d. Let F(C)=Pr(X≤C). The exact asymptotic on the plateau is

    A_(n,1)(β) / (2n λ^n) → [1−ρ^m + ρ^m F(C)] / ((λ−1)M).

Indeed under uniform counting of the U_N prefixes, fixing k and a list of blocks with total length t leaves c_(N−k−t) possibilities. Dividing by U_N gives the claimed limiting probabilities. The distribution has no atoms since there are at least two possible blocks, the largest probability is <1 and parsing is unique. Finite prefixes therefore suffice to approximate the cumulative probability at any C. Substitute this limit in F115-121. The continuous function F is itself constant off the binary ternary digit set, a null set. For nonterminating b use just 1/((λ−1)M) by F115-120.

F115-123. For b=11 write φ=(1+√5)/2 and ρ=1/φ. Here W_1=1, W_2=01, M=ρ+2ρ². At β=7/8 the cap is negative, at 17/18 it is 1/2. At β=9/10 the cap 1/10 admits precisely k≥2 up to null endpoints, since k=1 already contributes 1/9 while k≥2 gives at most 1/18. At β=11/12 the cap 1/4 selects k≥1. Thus F is respectively 0,1,ρ²,ρ in that order. These values explain all four observed ratios in F115-119.

F115-124. Run `python3 -B plateau.py`. plateau.txt records 294 independent suffix-counter comparisons per terminating pattern for nine patterns, using 21 equally spaced fractions inclusive of the endpoints at n=2 through 12, 23, 57 and 99. The three rational rates 6/5,3/2,9/5 checked the nonterminating formula at lengths 10,30,100,200. The 240-bit expansion suffices since scaled omitted digits cannot cross the next integer (the half-unit term plus a binary ternary tail stays below one). At n=10000 the four golden-ratio counts have 6957 bits and residues 468556612, 854303987, 9931227, 395698602 modulo 1000000007 in increasing radius order.

## The joint law of rare misses and sign switches

F115-125. Fix 5/6<β<1, let λ be the rate, b its greedy digits, ρ=1/λ, δ=1−β, M as in F115-122 and L=1/((λ−1)M). The renewal fraction X of F115-122 is defined also for infinitely many block lengths, with the same probabilities. It satisfies

    Pr(X<δ)=2−λ.

To see this, consider the U_(d−1) strings 0^k 1 P of length d. Exactly c_d of them attain the lower cancellation target 1−B when padded by zeros. Indeed any complete concatenation has every nonempty suffix strictly above the corresponding prefix of w=1−b. Conversely the comparisons after the first 1 already succeed by construction. If the whole string passes, dropping any initial zeros preserves success, so all comparisons pass and every block completes. Also every complete concatenation belongs to the candidate set by removing the leading zeros through the first 1, leaving a complete concatenation. The fraction c_d/U_(d−1) tends to λ−1. The normalized uniform prefix law tends to X by the same cylinder probabilities as in F115-122, with no atom at equality. An infinite concatenation on a plateau is at least the periodic repetition of W_m since every shorter block differs upwards. Thus the limiting probability is unchanged up to the upper target 1−B⁻. More explicitly, any X strictly above 1−B passes at every suffix against w, hence parses indefinitely except possibly for a tail exactly w, a null event. This gives the identity throughout.

F115-126. At a terminating rate use C from F115-121 and F from F115-122. Define the switch and stay weights

    A = 1−ρ^m + ρ^m F(C),       S = 2−λ − ρ^m F(−C).

At a nonterminating rate take A=1 and S=2−λ. For each fixed j≥1 the exact leading law is

    A_(n,j)(β) ~ λ^n n^j L^j [(S+A)^j−(S−A)^j] / j!.

Within the bracket each term 2 binom(j,h) S^(j−h) A^h for odd h counts the corresponding contribution with h switches of active sign. These switches occur only at misses. The law includes the second staircase of F115-122 at j=1. For multiple misses even the part of the plateau where C<0 is visible.

**Derivation.** Mark one of the j misses. Cut immediately after each miss, obtaining positive lengths summing to n. All occupied digits of a piece have the same sign in the extended word. Relative to that sign each piece ends with a 1. After its initial zeros and first 1, greedily read blocks against w. A smaller first difference would force a miss at the preceding block boundary, since even the largest possible continuation cannot make it up. Thus a piece of length d consists of 0^k 1 P and possibly an unfinished prefix of w of length r. There are at most U_(d−1−r) choices for each r. This sum over r is bounded by K λ^d for a constant K independent of d.

Unfinished prefixes give a negligible contribution. The bound for r above any cutoff decays geometrically after division by λ^d. For each fixed r>0 the shifted w tail is strictly larger than w since the greedy digits of one have strictly smaller positive shifts. A continuation after the terminal 1, measured in that piece's sign, has value T<δ because that site missed. The preceding boundary with r digits remaining would need continuation at least

    value(shift^r w) + 3^r(δ−value(w)) > δ.

Truncating T by r places changes it by at most 3^(−(n−1−r))/2, which cannot bridge this fixed gap as n increases. This removes every fixed unfinished length.

A long piece now has U_(d−1) ~ L λ^d candidates. Its initial digits tend to X. Any fixed list of final blocks has limiting probability ρ raised to their total length, independent of the initial digits. To check joint independence, fixing an initial zero count k, a first 1 and prescribed initial and final blocks of combined length t leaves c_(d−1−k−t) choices. Divide by U_(d−1). Pieces before testing the boundaries are independent.

For a switch T tends to −X from the following piece, so the terminal site always misses. For a stay T tends to X and must be <δ. On a plateau a final W_m also requires T≥−C for its preceding site to pass. This follows from x+3^(−m)T≥δ as in F115-121. Shorter blocks pass, including all earlier runs of W_m followed by a shorter block, by strict comparison with the periodic target. A final chain of W_m needs just the same last test in the limit because x+3^(−m)δ≥δ. To justify truncation, first bound the terminal chain length by a fixed cutoff, with omitted probability tending to at most a geometric tail in ρ^m. For each fixed chain the omitted digits change each continuation by o(1), and the limiting comparisons have no atoms at equality. Then increase the cutoff. At a nonterminating rate every block passes strictly. Since −C≤δ, averaging over the final block gives precisely A and S. Each boundary uses the preceding end and the following beginning, so the independence just established multiplies these weights even for one piece.

There are binom(n−1,j−1) ordered length compositions. The proportion with any bounded part goes to zero, with their counts controlled by K^j λ^n. The large-part limit applies to every sequence with minimum part tending to infinity. Choose n locations for the mark, divide by j, choose either initial sign and impose odd switch parity. These factors give the formula.

F115-127. For the complete mismatch polynomial G_n and fixed complex z,

    λ^(−n) G_n(z/n) → exp(L(S+A)z) − exp(L(S−A)z).

Convergence is locally uniform. The piece bound above, marking and at most 2^j sign assignments majorize each normalized coefficient by (2K)^j/j!. The sole zero-miss word vanishes after normalization. For real z>0 give each word weight (z/n)^(number of misses) and normalize. The same argument with marked switch and stay variables gives independent Poisson counts of stays and switches with parameters LSz and LAz, respectively, with the latter conditioned to be odd. At a fixed positive miss count, the scaled positions of the misses have the limit of independent uniform points on a circle viewed without order. Indeed the same leading weight applies to every configuration whose minimum spacing tends to infinity, and bounded spacings have negligible proportion and bounded relative weight.

F115-128. The independent finite comparison uses symmetric.py, a local variant of compilebands.py with the lower comparison changed from ≥1−q to ≥0 so both endpoints round inwards. Run `python3 -B fixedmiss.py`. At β=17/18,7/8,8/9,9/10,11/12,71/81 it propagates exact SAMcalc counts through degree five at lengths 5,8,32,128,512,2048. Every word at 5 and 8 was checked by direct signed readings. Degree one was checked at every reported length by plateau.py. fixedmiss.txt gives the predicted factors, exact integers and n times the relative errors at 80 decimal digits before display conversion. At n=2048 the scaled degree-two errors were approximately −5.683, −1.829, −3.065, −4.756, −5.236, −1.829 in that order. In particular 7/8 and 8/9 have the same leading factor for one miss but different factors for two misses (0.4 and 0.647214). For 71/81, −C=1/9 so F(−C)=ρ² by counting initial zeros.

## From a rate to every coefficient, exactly

F115-129. At either endpoint of a plateau, or at a nonterminating design B, take b to be the corresponding greedy or left-limit digits. More generally assume b starts with 1, every shift is ≤b and b is not eventually all ones. Use β=1/2+Σ b_i/3^i. Put f(t)=Σ b_i t^i. Then

    G_n(z)=1+n[t^n] log( (1−(1−z)f) / (1−(1−z)f−2zt/(1−t)) ).

This uses just the first n−1 bits of b since the nth cancels. For b=1000… it gives the run statistic of F115-104.

For the exact argument take w=1−b, so cancellation must attain its ternary value. A finite tail must beat the corresponding prefix strictly, since there is always a positive remainder. At each miss cut immediately after the site as in F115-126. No unfinished w prefix of length r can precede the final boundary. Indeed the remaining n−1−r digits after the boundary cannot exceed the w prefix of that length because the boundary missed, and this prefix is ≤ the corresponding shifted w segment. This argument works at finite n even for periodic equality.

Thus each segment has form 0^k 1 P. Conversely if it is followed at its end by the designated miss, all its earlier occupied sites pass by strict completion. A sign switch into that piece admits all U_(d−1) choices at length d. A stay requires excluding the c_d complete concatenations because those would pass at the incoming boundary as well. More precisely, a piece failing to complete from its beginning either starts below w at the first difference or equals a prefix of w. For equality continue into the next piece. A chain of these equalities ends no later than the next sign switch, and shifts of w dominate w. If the finite comparison ends before any strict difference, the missing positive remainder still forces a miss. This also shows consistency without presupposing the designated misses. The solitary case counts as a switch. The empty word contribution in the polynomial is the all-zero signal.

The series for switches and stays are therefore t/((1−t)(1−f)) and that same series minus f/(1−f). Apply the marked-start logarithm and odd switch filter of F115-104. This gives the displayed formula.

F115-130. The list of one-miss counts alone recovers the design bits. Divide by 2n to recover U_(n−1), difference to obtain c_d and invert the series to get f=1−1/Σ c_d t^d. Even the classification of the whole length-generating function follows. For these designs Σ_(n≥1) G_n(z)t^n is rational exactly when b is eventually periodic. In that case the logarithmic derivative in F115-129 is rational. Conversely rationality gives rationality of the coefficient of z, hence of the series of n U_(n−1). A slightly stronger argument handles division by n.

If the whole bivariate series were algebraic, then its coefficient of z would be algebraic over rational functions of t. Indeed subtract the known constant term t/(1−t), divide by z, clear a polynomial relation of any common z factor and specialize z=0. To recover f without integration, observe that the coefficient of z² in the logarithm is the product of 2A and S where A=t/((1−t)(1−f)), S=A−f/(1−f). Thus the first two coefficients of G after removing the constant give 2t A′ and 2t(AS)′. The latter coefficient is also algebraic by the same argument after adjoining the first algebraic coefficient. Since S=1+(2−1/t)A, these identities give a quadratic equation for A with algebraic coefficients, the A² coefficient being 1/t². Hence f is algebraic.

An algebraic power series with binary coefficients is rational here by an elementary finite-memory argument. All derivatives lie in the same finite algebraic field extension by implicit differentiation in characteristic zero. A linear dependence over rational functions, cleared of denominators and read coefficientwise, gives a recurrence with polynomial coefficients and a nonzero last polynomial. For each possible fixed-length binary window the recurrence is a polynomial in its position. Every window occurring infinitely often therefore gives the zero polynomial. Beyond the finitely occurring windows the next bit is uniquely determined by the preceding window because two different choices would subtract to the nonzero last polynomial. A finite deterministic sequence of states is eventually periodic. This establishes the stronger conclusion that nonperiodic designs give transcendental bivariate series, including every rational rate strictly between one and two.

F115-131. Run `python3 -B renewal.py`. For lengths 2 through 9 every distinct radius obtained from a length-n binary prefix starting with one and satisfying the finite shift comparisons was checked on all trit words. The numbers of radii were 1,2,4,7,13,22,40,70. renewal.txt also records full spectra by mode and residues through n=256 at rational rates 4/3,3/2,9/5 and weighted totals at z=2 through length 4096. For b=11011 followed by zeros, the 4096 total has 8261 bits and residue 486140636 modulo 1000000007.

## One moving cut gives every symmetric band polynomial

F115-132. The earlier general ledger tracks a graph. For a common radius there is a shortcut valid **at every integer radius**. One orbit generates two scalar polynomials of degree at most n, with entries formed in O(n) exact arithmetic operations for a specified z. A logarithmic derivative gives the entire count. The integer widths depend on z and n.

Set N=3^n, H=N/3, and x equal to the ordinary balanced word value divided by N+1. Under T(x)=3x−a, where a is the nearest integer to 3x, the leading trit moves to the end negated. Consequently T^n(x)=−x. Conversely each of the N finite words supplies exactly one such interior orbit with the given first n digits by solving that linear equation. Branch endpoints are avoided because the digit tail at each step has magnitude strictly less than one half in the next coordinate. The signed reading is 2Ha−(N+1)x. Give the branch weight z for a miss and one otherwise.

Use scaled coordinates y=2x in (−1,1) and ignore interval endpoints when defining step functions. For H//2≤R≤N//2 the central branch passes. On the positive outer branch a miss occurs for x<(2H−R−1/2)/N, since ordinary word values are integers and the cut separates exactly 2H−R−1 from 2H−R on the grid divided by N+1. Reflect for the negative branch. On the image coordinate y the positive branch weight is 1+(z−1)I_a(y) with I_u(y) indicating y<u and a=(2H−2R−1)/H. For 0≤R<H//2 the outer branches always miss. The central branch passes on |y|<a in its image with a=(2R+1)/H by the same half-unit cut.

The transfer operator L sums over inverse branches, multiplying by the weight of each preimage. Reflection commutes with L. Partition into intervals by ±1/3, the two preimage weight cuts and their forward images including reflections. The preimage cuts coincide with one pair of points of the forward chain extended one step backwards. On functions constant on these intervals the operator is a finite weighted matrix. Its reflected trace counts the desired words. Indeed each path from an interval to its reflection specifies an affine branch of slope 3^n mapping a subinterval onto that reflection. Its decreasing inverse after reflection has one fixed point in the closed interval. No such point is on a cut, since cuts eventually reach the endpoints ±1, which cannot be interior reflected periodic points. The outer endpoints themselves map to themselves rather than their reflections. Every interior solution contributes once.

F115-133. In each sector e=±1 use g_u=I_u(y)+e I_u(−y), plus the constant in the even sector. Use the orbit starting at a, ending when the next point is ±1. The original preimage cuts can be dropped because L maps their jumps into this space in one step, so extra quotient directions contribute zero trace. Distinct interior orbit positions are distinct even up to sign because the reduced denominator drops by three each step. These step functions span by their jumps. At ±1/3 use the central branch for the next image. Put v=3u reduced by ±2 if needed. Let (c,p,q,w) be the row below for which

    L I_u = c + γ(p I_a(y)+q I_a(−y)) + w I_v(y),
    L 1 = b + γ g_a   (even sector).

For the outer cut γ=z−1, b=3. For the central cut γ=1−z, b=4z−1.

| Cut | Condition | (c,p,q,w) |
| --- | --- | --- |
| outer | 3u<−1, v≤−a | (0,0,0,1) |
| outer | 3u<−1, v>−a | (1−z,0,1,z) |
| outer | abs(3u)≤1 | (1,0,1,1) |
| outer | 3u>1 | (2, [v≥a], 1, z if v<a else 1) |
| central | 3u<−1 | (0,0,0,z) |
| central | abs(3u)≤1, v≤−a | (z,0,0,z) |
| central | abs(3u)≤1, −a<v<a | (2z−1,0,1,1) |
| central | abs(3u)≤1, v≥a | (2z−1,1,1,z) |
| central | 3u>1 | (3z−1,1,1,z) |

To verify each row sum the full branches to the left of u and the part y<v of the branch containing u. For example the central-cut weight there is z+(1−z)(I_a+I_a(−y)−1). The middle case includes all of the left outer branch z, then z up to −a and one through v, yielding the row shown.

Number orbit steps r from one, let W_r be the product of w **before** step r and put c′=c+w[v=1]. Define

    Q_− = 1 − Σ γ W_r (p−q)t^r,
    Q_+ = (1−bt)(1−Σ γ W_r (p+q)t^r) − 2γt Σ W_r c′ t^r.

These are the determinants of I−tL in the two sectors. Eliminate the shift chain from its last state backwards. The return to the first state at step r has weight γ W_r(p+e q) and in the even sector a return via the constant additionally costs 2 W_r c′ followed by γ. The constant has its own loop b. This gives the two formulas, including the one-step delay of the latter route. Thus

    G_n(z) = n[t^n] log(Q_−/Q_+).

For a=1 in the outer case every nonzero leader misses, so G_n=(1+2z)^n. For a=−1 all pass. This includes n=1. orbit.py handles the outer cut and allorbit.py includes both. The code uses only integers by scaling a,u,v by H. It computes Newton sums with SAMcalc balanced_dot_product. Setting z=3^(n+1) packs every coefficient without carries.

F115-134. Across `python3 -B orbit.py` and `python3 -B allorbit.py` every integer radius from zero to the full range was checked against direct words at every length 1 through 10, all coefficients. The latter main loop tests the added inner range. orbit.txt and allorbit.txt give counts by length, including 19684 outer and 9841 inner at length ten.

## Where the largest reading falls

F115-135. For one value of z, compute the two trace terms as [t^n](−tQ′/Q). Multiply numerator and denominator by Q(−t), keep the required parity of numerator and even powers of denominator, halve the target index and repeat. Truncate to the requested index before each halving. orbitfast.py uses SAMcalc convolve at scale zero. This needs logarithmically many rounds with polynomial lengths shrinking geometrically. At z=0 the initial determinant coefficients are bounded independently of n. After each product round the coefficient bit bound at most doubles plus O(log n) bits for the summed products, so each round fits O(n log n) coefficient bits. This bound concerns the coefficient arrays, excluding the input orbit computations and temporary storage inside integer multiplication.

F115-136. Choose all trits independently and uniformly. Set D=floor(x·3^n/n) at fixed x>0, and let J count readings of magnitude above floor(3^n/2)−D. Then **J tends to Poisson with mean 2x**. In particular the distance from the largest absolute reading to the ceiling, in units 3^n/n, tends to an exponential distribution of rate two. For n=65536 and x=1/2 the exact probability of no such high reading is approximately 0.36782719. The limit is 1/e.

F115-137. There is a computable second term. Put α=x/n, τ=2x. For sufficiently large n let E consist of the two unit-circle intervals (1/3−α,1/3) and (2/3,2/3+α). Define

    V_d = length([0,3^d α] ∩ (E+integers)) / (2α · 3^d α) − 1.
    V = Σ_(d≥1) V_d = −log₃ n + O_x(1).

Then for u in any fixed bounded complex set,

    E[(1+u)^J] = exp(τu) · (1 + (τu)² (V−1/2)/n + O_x,u((log n)²/n²)).

Indeed 3^d α<1/3−α gives V_d=−1, and after counting whole periods the absolute residual is at most 1/(3^d α). This also gives the stated order of V and an explicit tail bound.

**Proof of the expansion.** Each event lies in two extreme cylinders. Its reading has one sign followed by at least k−1 digits of the other sign in the extended word before the reading sign flips are applied, where k=floor(log₃(n/x)). To see this, D≤3^(n−k) and the top and bottom D balanced integers have constant first k digits. Events closer than k−1 positions cyclically are incompatible for k≥3. Otherwise the first k−1 required places at each site are disjoint. Consequently for every j specified sites the joint probability is at most (C_x/n)^j. This gives a uniform exponential-series majorant.

Truncate each event outward to the first l=ceil(4 log₃ n)+2 places by rounding D up to a multiple of 3^(n−l). The same prefix exclusion holds. The probability of any change is O(n·3^(−l)). For the generating function one can use the same error order: for a distinguished changed site the probability is ≤2·3^(−l), and disjoint required prefixes outside its l places cost at most C_x/n each. At most a fixed number of compatible selected neighbors can overlap those places because their separation is ≥k−1. Alternatively, with this l, Cauchy–Schwarz and the exponential-series bound give O(n^(−3/2)), sufficient for the first correction alone. For the sharper stated remainder, sum over the bounded number of exceptional neighbors in O(l^c) ways for a fixed c and over the rest with the exponential majorant. This costs O(n^(−3) l^c)=O(n^(−2)).

For the truncated events, positions separated by at least l in both directions are independent. The pair probability at forward separation d<l differs by O(3^(−l)) from (2α)²(1+V_d). In fact the l-place test is a ternary interval test on an independent infinite digit stream, with interval endpoints displaced by at most 3^(−l). Take the positive event starting at centered coordinate 1/6+s for 0<s<α. After d steps the centered coordinate modulo one is −1/2+3^d s. The second event therefore asks for 3^d s in E modulo one. Reflect for the negative event. An anti-periodic seam causes no change in this two-site calculation, since the fewer than 2l distinct underlying trits can be independently sign flipped and a whole reading's reversal of sign preserves the test.

Expand the generating function by subsets of marked sites. Start with independent events of probability p=τ/n. Correct for a single close pair by its covariance times p for every other site. Sets with two or more close pairs contribute O((l/n)²) altogether, also in the subtracted terms: choose either a triple with two close edges in O(n l²) ways or two disjoint edges in O(n² l²) ways, and apply the uniform joint bound and exponential majorant to other sites. For the sum of pair corrections the same count can mark one of the two edges as distinguished. Changes of p and pair probabilities from truncation are O(n l 3^(−l)) in total. We obtain

    (1+pu)^n + n u² p² (1+pu)^(n−2) Σ_(1≤d<l) V_d + O((l/n)²).

Extend the sum by its geometric bound and expand the independent term. This gives F115-137 and hence F115-136.

F115-138. Run `python3 -B orbitfast.py` and `python3 -B extreme.py`. The first checks 105 evaluations against Newton sums and records 24 exact all-pass counts by their residues and normalized values. At n=65536 each of the four x choices 1/4,1/2,1,2 took under five seconds here including the orbit and both trace computations. At x=1, n times the observed relative difference from exp(−2) was −37.231208 and the second term predicted −37.225946. extreme.txt reports these comparisons using rational interval lengths, with finite sums through four times the balanced-trit length of n. Displayed exponentials and final errors use floating point.

F115-139. For exactly D=3^(n−k), 2≤k≤n, a miss means matching one of two explicit length-k patterns. The orbit a=−1+2·3^(1−k) has only k−1 steps. It stays on the negative outer branch with no feedback until u=−1/3, then takes the central endpoint. Writing z=1+u now with u a generating variable, F115-133 reduces to

    Q_− = 1+u t^(k−1),     Q_+ = 1−3t−u t^(k−1)(1−t).

F115-140. This gives arbitrary-order corrections when k→∞ and n/3^k stays bounded above and away from zero. For any fixed positive integer J₀ and bounded complex u, taking the logarithm continuous from u=0,

    log(G_n(1+u)/3^n)
      = n Σ_(j=1 to J₀) (2u/3^k)^j / j · [v^(j−1)] (1+3v/2)^j (1+v)^(−j(k−1)−1)
        + O(n k^J₀ 3^(−k(J₀+1))) + O(k (2/3)^n).

On |t|=1/2 the perturbation of 1−3t is smaller than its modulus for large k. Thus Q_+ has just one zero inside, Q_− none, and the remaining reciprocal-root powers cost O(k·2^n). Write the leading reciprocal root as 3(1+v). Substitution gives v=(2u/3^k)(1+3v/2)(1+v)^(1−k). To extract log(1+v), substitute this change of variable in the coefficient residue integral and integrate by parts, giving the displayed derivative factor 1/(1+v) and division by j. The series tail is uniform: on |v|=1/k the multiplier of 2u/3^k is bounded by an absolute constant for k≥2. Cauchy's coefficient bound therefore gives a geometric tail after the stated order. At n=3^k and u=−1 the first terms are −2+4(2−k)/n. This is also F115-137 since V_d=−1 up to k−2, V_(k−1)=1/2, then zero.

F115-141. Run `python3 -B rare.py`. All 1488 combinations 2≤k≤n≤32, z in {0,2,−1}, agreed with the general orbit. rare.txt records SAMcalc native_log at scale 220 against each of the first ten truncations for n=3^k, k=3 through 12. At n=531441 the exact integer count took 0.261 seconds for sparse trace extraction alone. Its residue modulo 1000000007 was 224187262, and the log residual after ten terms was about −7.145·10^(−42).

F115-142. For k=6 the same script writes rare.json. The SLC retained the rational logarithm plus exact tenth-order subtraction under FOUR_RARE (GEN5_LOG_EXPRESSION, EXACT_LOG_EXPRESSION). FOUR_RARE_EVAL (GEN5_LOG_EVALUATE, CERTIFIED_LOG_EVALUATION) took that retained reference at 320 bits. The residual is about −2.624958238966096·10^(−17). `python3 -B intersect.py` compares stored rational endpoints, showing the entire SAMcalc interval of width about 1.08·10^(−104) inside the native interval of width about 9.26·10^(−96). See rare.submitted.json, FOUR_RARE.json, rare_eval.json, rare_eval.submitted.json, FOUR_RARE_EVAL.json and intersect.txt. Offline reproduction uses the retained returns. A live replay needs new keys, the new expression result_ref and corresponding dependency.

## Exactly when a finite recurrence exists

F115-143. The earlier algebraicity distinction extends beyond the designed rates. Fix **any real fraction 0≤β≤3/2**. Form G_n for the symmetric radius floor(β·3^(n−1)). The following are equivalent.

1. β is rational.
2. The length series is rational in t,z.
3. For all sufficiently large n there is a linear recurrence Σ p_i(n,z) G_(n+i)(z)=0 with polynomials over the rationals, not all identically zero.

The symmetric compiler of F115-128 gives the first implication with rational endpoints ±β/3. A rational series gives a constant-coefficient recurrence over rational functions of z. For the converse every reading permutes the consecutive integers, so

    G_n(1)=3^n,     G_n′(1)=n(3^n−1−2 floor(β·3^(n−1))).

Remove the highest common factor (z−1) from the putative recurrence before differentiating at one. Thus at least one specialized coefficient remains nonzero. Substitution gives a polynomial-coefficient recurrence for a_n=floor(β·3^(n−1)) forced only by a polynomial and a polynomial times 3^n. Repeated applications of the forward shift minus one and forward shift minus three annihilate the respective forcing terms, preserving a nonzero highest coefficient. The digit sequence a_(n+1)−3a_n also satisfies a polynomial-coefficient recurrence: express sufficiently many shifts of it in the fixed initial window for a using rational functions of n and take a linear dependence. The digits are in {0,1,2}, so the finite-window argument of F115-130 forces eventual periodicity. This gives rational β. Even allowing polynomial dependence on length cannot bypass the criterion. An algebraic length series is included since differentiation in a finite field extension gives such a recurrence.

## A table you can change by hand

F115-144. Open explorer.html locally. Its tables contain every signed readout of every word of lengths 3 to 8. Start with four places and erase row 2, then widen the error allowance to four. The recovered word remains +·−+. Choose **Move a common threshold** to see the one-miss changes. Try ⅚ H, H−1 and H. At length four the one-miss counts at the first two settings are 32 and 64. At H nine words pass every test. explorer.py regenerates the page from explorer.template with SAMcalc dot products. The builder checks each column is a permutation. The Node script explorer_check.js exercises the initial histogram, erasure, empty list and threshold transitions with a mock document. explorer.txt and explorer_check.txt contain those results. Two headless Firefox starts stopped with a segmentation fault before a screenshot, including one software-rendering attempt. The visual layout remains unchecked in a browser. The logs in preview/browser.txt and preview/software.txt carry no native control_outcome.

## Faster exact counting for irregular measurements

F115-145. An alternative to the two-turn grid of F115-62 handles arbitrary integer bands, with a short path for almost rational endpoints. Use the real coordinate x=T_i/(N+1) as in F115-132. A test that changes immediately after integer h can put its cut at (h+1/2)/N. This lies strictly between h/(N+1) and (h+1)/(N+1) for every interior gap. All such cuts hit ±1/2 after at most n applications of the centered tripling map. Use one partition per phase with leading cuts ±1/6. Propagate each endpoint forward to closure, reversing sign only when crossing the last seam. This carries at most one image per original interior cut to each phase. Each layer has O(d+1) states for d signed bands because the leading cuts themselves go directly to an endpoint. As in F115-132 closed paths correspond exactly to words. The reversal is already in the last transition.

F115-146. Often the graph can be made much smaller still. Pick even q≥2. Move each interior cut to its nearest grid point k/q when |(N+1)k/q−h−1/2|≤T for a nonnegative integer T, choosing k by rounding q(h+1/2)/(N+1) upwards at ties. Keep the F115-145 cut otherwise. This map preserves order. Moved cuts are ordered by rounding. For a neighboring unmoved cut, when T≥1 its distance from every grid point exceeds one integer unit, while the F115-145 placement changes its coordinate in integer units by less than 1/2. At T=0 moved cuts lie exactly at their target half-integer. Thus even coinciding cuts may be represented by simply adding their score jumps.

Propagate cuts as before. The q-grid stays on itself under centered tripling and reflection. A phase now needs at most q+O(1+u) cells with u unsnapped cuts over the whole schedule. Every test has a constant integer score on each open cell. Closed paths count exactly the words that avoid all cuts. Indeed a path's inverse after one turn is strictly decreasing and maps its closed interval into itself. Neither endpoint can be its fixed point, as a strictly decreasing self-map cannot fix an endpoint. A fixed point going through a cut at any phase would stay on cuts to the next visit to the starting phase. Thus no such point is counted. Conversely a word avoiding cuts follows a unique closed path by containment.

To restore the exact polynomial, add every word whose starting coordinate is on a grid-aligned cut with its actual score. Then handle every remaining word whose individual comparison changed. For a moved cut after h, only O(T+1) integers t near h need inspection. Each defines one word by

    T_0 ≡ −3^(n−i) t  mod (N+1),     |T_0|≤(N−1)/2.

Deduplicate starting words. Subtract their artificial contributions and add their real contributions exactly once each. The resulting integer polynomial is exact for any q and T under these rules, including coincident cuts and empty tests. cutledger.py uses the whole nearby candidate list. It packs coefficients in bit_length(3^n)-bit slots, uses SAMcalc scale-zero sums and integer shifts for the slot offsets. Each final count is ≤3^n.

F115-147. compact.py keeps only changed comparisons and aligned words. For a schedule of period p dividing n there is a further saving. Advance a candidate by p trits. All common positions have unchanged tests by periodicity. The p that move to the end replace T_i by −T_i. Update both real and artificial scores with just those p comparisons. The complete orbit has at most 2n/p advances. Thus one initial scan and O(n) site updates suffice per candidate orbit when there is a bounded number of tests per site. This periodic improvement is optional.

F115-148. Run `python3 -B cutcheck.py` and `python3 -B compactcheck.py`. Each comparison passed 1488 direct small cases using the F115-65 seeded words and four (q,T) settings, (36,2), (2,0), (4,4), (8,1). Both calculations separately matched **every** retained coefficient at lengths 12,24,48,96 in the alternating workload. At 96 the original F115-65 path used up to 959 cells, with the measurement including two graph builds, and took 366.892 seconds. Here the largest layer had nine cells. The first compressed version checked 1345 candidate words and took 0.140 seconds, the second checked 97 in three orbits and took 0.027 seconds. The much smaller measured times combine fewer states, different slot packing and implementation changes. The specialized quartic still takes about 0.004 seconds at this length. At 768 the two cut methods took 48.21 and 3.00 seconds. These are separate local elapsed measurements. cutcheck.txt and compactcheck.txt give sizes, times, modes and residues of the first nonzero coefficient. No timing ratio is assumed for other schedules.

## Ask the sensor the most informative next question

F115-149. A sensor can answer a question like “Is the reading in this interval?” Suppose the original word is uniform and each binary answer is independently correct with probability 3/4. After receiving one **yes** per site, a word fitting h of the n bands has posterior weight 3^h. This is a specified noise model. Use the following menu, endpoints multiplied by 3^n and rounded down individually.

| Index | Lower | Upper |
| --- | ---: | ---: |
| 0 | 1/12 | 1/3 |
| 1 | −1/9 | 1/9 |
| 2 | −1/4 | 1/4 |
| 3 | −1/2 | 0 |

The example asks at zero-based site i for menu index (number of ones in binary i+1 plus floor(i/7)) modulo four. The forward and reverse scans in F115-87 compile the four tests jointly, so **every possible next question in this menu at every site** can be evaluated with two passes of the weighted graph. The native observation planner operates on admitted finite histories. This composition uses implicit paths through the trit comparison machine.

Let L_i(v) sum the path weights reaching vertex v just before site i and R_(i+1)(w) sum the continuation weights from w. For an edge v→w at i with factor f=3 on a fit and 1 otherwise, its total posterior mass before normalization is L_i(v) f R_(i+1)(w). Each full word gives exactly one path. Sum these masses by the trit label to obtain each digit's marginal or by membership in any of the proposed tests to obtain its yes mass. Divide by the common normalizer Z. A new noiseless binary query maximizes information when its yes mass is closest to Z/2, by symmetry and strict concavity of binary entropy. The same ordering holds with independent symmetric response error below 1/2, because this scales the deviation from half by a common positive factor and subtracts the same conditional entropy.

F115-150. The reverse table also permits exact weighted selection. For a prescribed prefix retain only its forward weights. Tentatively extend it by each trit, taking the SAMcalc dot product with the continuation weights. This partitions its total mass into three consecutive intervals. Descend the interval containing the requested integer rank, starting from zero. This samples the posterior exactly for a uniform integer rank below Z. It also returns the entire rank interval occupied by the selected word. For a fixed menu graph, setup and one selection each use O(n) operations on O(n)-bit integers. The reverse table occupies O(n²) bits. Larger menus change the graph size.

F115-151. Run `python3 -B postcheck.py`. At n=1 through 8 all marginals, proposed test masses, totals and four weighted selections per length agree with explicit signed SAMcalc readings. For n=4 the schedule is (1,1,2,1), Z=575. The third site's menu item 1 gives yes mass 303, tied with the fourth site's same question. The weighted median in ordinary trit order is all zeros and occupies ranks [248,329). At n=512 the best of 2048 prospective true tests is item 3 at zero-based site 347, probability about 0.5001644992. The forward and backward calculation took 1.75 seconds and median selection 0.25 seconds on this run. post512.json stores every exact mass and postcheck.txt the compact output.

F115-152. The posterior entropy in nats is

    log Z − (Σ_i yes_mass(i,scheduled item) / Z) log 3.

This evaluates the entropy of a distribution on 3^512 words using two positive integer log arguments and one rational coefficient. SAMcalc native_log at 96 trits and SLC GEN5_LOG_EVALUATE at 256 bits gave intersecting intervals near 494.50727495674755 nats, or about 713.423193 bits. The native status was CERTIFIED_LOG_EVALUATION under FOUR_POST. The native width was about 5.31·10^(−74), with the SAMcalc width about 4.94·10^(−44). See post_entropy.json, post_entropy.submitted.json, FOUR_POST.json, post512.json and the exact comparison in questions.py. The returned entropy is the conditional distribution's entropy for this observed string of yes answers.

F115-153. Allow one adjustable threshold on just the **first** signed reading. To select in this reading's order, try the first trit in increasing order and all later trits in decreasing order. Select the word containing rank floor(Z/2) and take the nearer of its two cumulative boundaries. This is the best possible threshold on that reading, since its order is a permutation. If the selected word has mass w the distance from probability one half is at most w/(2Z). In the 512-trit example the exact integer comparison in questions.py gives |2·yes_mass−Z|/Z≤2^(−696). Thus the next noiseless answer is within 2^(−697) of half. questions.txt retains the full threshold, numerator and denominator.

F115-154. With adaptive noiseless thresholds on that same reading, an alphabetic code gives recovery with expected question count less than posterior entropy in bits plus two. This uses the midpoint construction for ordered probability intervals. A word of probability p gets the first ceil(log₂(1/p))+1 bits of its cumulative interval midpoint, taking the terminating expansion at ties. Its dyadic cylinder has width ≤p/2 and lies within its probability interval up to shared endpoints. So the code is prefix-free and ordered. Average the length bound. A binary tree needs at least the entropy on average by the prefix inequality.

The tree need never be built. At each binary cut locate the word containing the cutting probability using F115-150 and compare its midpoint with the cut to decide which side gets that word. This supplies one threshold in reading units. Skip empty branches and stop when only one reading remains. Invert the sign changes to recover the original word. `python3 -B questions.py` checked every path through six trits. At length six the worst used 13 questions and the posterior mean was 146618/17087 ≈ 8.581 for entropy 8.343 bits. questions.txt also records the entropy and threshold comparisons for lengths beyond the explicit enumeration.

F115-155. `python3 -B dialogue.py` executes the complete 512-trit dialogue for the ordinary-order weighted median in post512.json. The threshold answers are generated from its first signed reading. The algorithm recovered the exact reading in 699 questions at dyadic depth 700 in 167.33 seconds after setup. dialogue.txt gives the target, progress and final integer. dialogue.jsonl contains every threshold and answer. This is a particular word, not the distributional mean.

## Spending less computation on almost balanced questions

F115-156. The exact midpoint construction repeatedly locates the narrowest possible boundary. Retaining the work between questions gives a different algorithm with a controllable average cost. It applies to **any strictly positive distribution** on n-trit words ordered by a signed permutation, with a way to obtain child masses. Choose an integer K≥2.

Maintain a list of disjoint ordered trit prefixes covering exactly the possible answers. Initially there is just the empty prefix. Let M be the remaining mass. Find the prefix containing M/2. If halfway lies exactly between prefixes, split there. Otherwise expand that prefix to its three children, until its mass is ≤M/K or it is a single word. Then split at the nearer edge of the prefix. Ask the threshold separating the two groups and retain only the chosen list. A split always leaves two nonempty groups because an extreme prefix of mass smaller than M is closer to halfway at its interior edge if it contains halfway. Stop with one word. For the F115-149 model each expansion uses three forward updates and three continuation dot products, retaining their forward vectors with the new prefixes.

Let Q be the number of questions, E the number of prefix expansions and H the entropy in bits. Then

    mean Q ≤ (H+2)/(1−1/K²),       mean E ≤ n K.

For the first bound, a binary question with fractional imbalance x=|mass_left−mass_right|/M wastes at most x² bits relative to a full bit. Indeed the deficiency 1−h₂((1+x)/2) has the series Σ_(j≥1) x^(2j)/((2j)(2j−1) ln 2), with nonnegative coefficients summing to one. The expected deficiencies over the tree sum to mean Q−H by telescoping conditional entropy. Small prefixes cost at most 1/K² per question. When a singleton of mass w determines a split, M times the deficiency is at most M(w/M)²≤w. Charge this to that singleton. After the split it is at an edge of its remaining group. If it ever determines another split, that split isolates it. Thus each singleton is charged at most twice in the whole tree. Divide by the original total and rearrange.

For the second bound any prefix of mass w is expanded at most once in the whole tree, since descendants never rejoin and an unexpanded prefix is never cut. When it is expanded the entire current group has mass M<Kw. Thus the visit probability costs at most K times that prefix's original probability. At each of n nonterminal depths these probabilities sum to one. The bound concerns prefix expansions. A simple list implementation also scans and copies lists. In particular K of order √n gives constant expected excess questions and O(n^(3/2)) expected prefix expansions since H≤n log₂3.

F115-157. Run `python3 -B frontier.py`. The complete trees at each n from 1 through 7 and K=2,4,8,32 met both bounds. At n=7,K=32 the exact weighted totals were 1061881 questions and 2695593 expansions over weight 108237. The expected excess above entropy was about 0.196 bits. For the same 512-trit target as F115-155 the results after posterior setup were

| K | Questions | Expansions | Seconds |
| ---: | ---: | ---: | ---: |
| 4 | 703 | 949 | 0.70 |
| 8 | 699 | 1335 | 0.98 |
| 16 | 698 | 1744 | 1.29 |
| 32 | 699 | 2256 | 1.64 |
| 64 | 699 | 2751 | 2.02 |
| 256 | 699 | 3683 | 2.71 |

The K=32 timer includes writing the transcript. frontier.txt and frontier.jsonl retain the results and that dialogue. The n=512 trials exercise one deterministic target and accurate later comparisons. The two decision methods can ask different questions even at the same total count.

## If the follow-up answers themselves are noisy

F115-159. Keep an ordered distribution with positive mass on each of the 3^n possible words. At every step the chosen threshold answer is independently flipped with probability η, 0<η<1/2. Fix K≥2 and target error 0<δ<1/2. Use the prefix method of F115-156 to find the next threshold, but **retain both sides**. Multiply masses consistent with the received answer by (1−η)/η and leave the other side alone. Each comparison therefore changes only a range of weights. In a tree, update whole subtrees by one common multiplier and propagate that multiplier only when descending again. Unexpanded prefixes retain their original conditional child proportions.

Stop when any word has posterior probability ≥1−δ and return that word. Such a word contains the median, so the same tree descent detects it. With posterior sampling of the target the error probability is at most δ. Denote the initial entropy in bits by H, C=1−h₂(η), c=(1−2η)²/(2 ln 2) and

    D = log₂(1 + (1−η)(1−δ)/(ηδ)).

Then the mean number T of queries and mean number E of prefix expansions obey

    T ≤ (H/C + D/c)/(1−1/K²),      E ≤ nK.

These bounds allow arbitrary initial positive priors and use the actual conditional distribution after each reply. The supplied exact-integer implementation takes η=1/4 and δ=1/100. Each reply visits at most n levels. The expansion bound counts the more expensive creation of three new conditional forward vectors.

F115-160. Here is the information argument. A question of fractional imbalance x has mutual information C−[1−h₂((1+(1−2η)x)/2)]. The nonnegative series in F115-156 bounds the bracket by C x². An exact or small-prefix split thus costs at most C/K² of lost information per question. At a singleton split let p be that singleton's current probability, so x≤p.

For current posterior probabilities p_i introduce

    Φ = −Σ p_i log₂(1−p_i).

If Y is the next answer, write P_i for its law given word i, P_−i for its law excluding i, and P for the mixture. Bayes' rule gives the expected increase of Φ as

    Σ p_i [ KL(P_i || P_−i) − KL(P_i || P) ],

with logarithms base two. Indeed the complement probability after the answer equals (1−p_i)P_−i(Y)/P(Y). Each bracket is nonnegative. More precisely for Bernoulli probabilities a,b the derivative of KL(a || b) in b is (b−a)/(b(1−b) ln 2). Integrating from the mixture back to the other-word law gives a lower bound 2(2p_i−p_i²)|P_i(yes)−P_−i(yes)|²/ln 2. At the singleton the opposite group has mass at least (1−p)/2. Thus its answer probability differs from that of the complement by at least (1−2η)/2. Including its weight, Φ gains at least c p² in expectation.

A single Bayes update raises any odds by at most (1−η)/η. Before stopping they are below (1−δ)/δ. Hence Φ≤D through the terminal step unless the initial distribution already triggers stopping, in which case zero questions suffice. Apply the argument up to a finite time cutoff or stopping, whichever comes first. Summed expected information is at most H by entropy telescoping. Summed expected p² charges at singleton splits are at most D/c by telescoping Φ. Rearranging gives the stated query bound, and increasing the cutoff gives finite expected time and almost sure termination.

Every trit prefix is expanded at most once, and only at posterior mass >1/K. Its posterior mass is a bounded martingale. The probability it ever exceeds 1/K is at most K times its initial probability by stopping at the first crossing with a finite cutoff and taking limits. Sum by depth as in F115-156. This gives E≤nK despite retaining both sides throughout.

F115-161. Conversely every adaptive binary comparison protocol with the same independent noise and average error ≤δ needs at least

    (H − h₂(δ) − δ log₂(3^n−1))/C

questions on average. The residual entropy is at most the entropy of the error indicator plus the probability of error times the log of the number of alternative words. Each actual answer conveys at most C bits, with any steps after stopping conveying zero. For the F115-151 example with η=1/4, δ=1/100 and K=32, this brackets the optimal mean between 3736.86 and 3829.61 questions. The bounds concern the prior average, not every sample path.

F115-162. Run `python3 -B noisy.py`. The script samples a posterior word by exact integer rank, then uses independent pseudorandom flips from a fresh sequence of draws, using seed 115 at each reported length. At 512 trits there were 1073 wrong answers among 4106. The algorithm returned the correct signed reading with posterior probability about 0.99159647. It expanded 6276 prefixes and took 8.99 seconds for the dialogue including logging, after preparing and sampling the posterior. The complete transcript is noisy512.jsonl. noisy.txt also records the actual target, result, smaller examples and timings. No distributional mean is inferred from this one target.

F115-163. `python3 -B noisycheck.py` checks each query's mass and the total mass against separate enumeration of every possible reading for the small cases. The flat update multiplies each matching individual weight by three. In 1570 seeded trials across lengths one to six all comparisons and stopping thresholds agreed. Eight terminal guesses were wrong. For instance at n=1 seed 836, true reading zero, the algorithm stopped after five replies at −1 with mass 729/733. noisycheck.txt retains each mistaken case and the trial counts. The confidence threshold is a posterior probability under the model. The distinction from guaranteed correction of a bounded number of faults matters here. No local control_outcome was returned.

## A guarantee even when wrong replies are chosen strategically

F115-164. Suppose there are N≥2 possible ordered readings, and at most b answers can be false, without independent probabilities. For n signed trits take N=3^n. Let t be the least nonnegative integer with

    N Σ_(j=0 to b) binom(t,j) ≤ 2^t.

This is a lower bound even if any yes-or-no question is allowed. Pad to a common length and fix the target. Each set of false answer positions produces a different transcript by the first difference. Transcripts for different targets must be disjoint.

Threshold comparisons alone bring the candidate count after t questions down to at most

    m_b = 1 + floor((2b+1) binom(2b,b) / 4^b).

With r questions remaining an item already contradicted e≤b times has weight Σ_(j=0 to b−e) binom(r,j). After the next reply its two possible weights sum to its previous weight by Pascal's rule. The difference is binom(r−1,b−e). Choose the threshold splitting **these differences** as evenly as possible. The two possible next totals differ by at most M_r=max_(0≤j≤b) binom(r−1,j). Dividing by 2^(r−1), the next normalized total is at most the old normalized total plus M_r/2^r. At r=0 all surviving weights equal one.

The infinite sum of the increments is (2b+1)binom(2b,b)/4^b. At b=0 it is one. When increasing b−1 to b only r>2b can change the maximum. The sum of binom(r−1,j)/2^r over r>2b is the probability of at most j successes in 2b fair trials by waiting for success j+1. The difference between j=b and j=b−1 gives binom(2b,b)/4^b. Summing by induction gives the formula. In particular m_b=O(√(b+1)).

F115-165. The binomial stage operates directly on compressed intervals. An answer creates a step in the function e(x) counting contradictions for each possible reading x. Retain its constant runs with e≤b. Between the two extreme survivors there are at most 2b question boundaries. Every internal boundary contradicts one of those two extremes, each contradicted at most b times. Thus at most 2b+1 live intervals suffice regardless of N. Accumulate the difference weights by multiplying a run's length by its common value, then use integer rounding inside the run crossing half. lies.py uses a SAMcalc dot product for that total. With a short Pascal table each question takes O(b+1) arithmetic operations on integers including the range width. The code evaluates the binomial coefficients directly.

F115-166. A first way to finish the short list is to give each survivor weight w_i=2^(−e_i) and split total weight at the nearest threshold to half. Let P=Σ_(i<j) w_i w_j. With left and right masses U,V and largest weight M, one has |U−V|≤M. Hence UV≥((U+V)²−M²)/4≥P/2. Cross pairs lose at least half their weight on either answer, so P shrinks by a factor at most 3/4. When P<4^(−b) two survivors are impossible. Starting over with zero contradictions also works. At b=8 this gives 45 extra questions for m_b=4.

F115-167. A sharper intermediate estimate uses any 0<r<1 and w_i=r^e_i. Set W=Σw_i and M=max w_i. Use Φ=W if M≤W/3, otherwise Φ³=(27/4)M(W−M)². A nearest-half split contracts Φ by at least the factor (2+r)/3 in the sense Φ_new≤((2+r)/3)Φ. If M≤W/3 even W contracts by this factor. Otherwise write p=M/W. When the heaviest item agrees, the rest shrink by at least a fraction (1−r)/2, giving a cubed ratio ≤((1+r)/2)²≤((2+r)/3)³. When it disagrees and remains at least a third of the new mass, using that item in the cubic formula bounds the cubed ratio by r, even if another item has become heavier (the cubic decreases above a third). If it falls below a third then p≤1/(1+2r), and the cubed ratio is at most

    (1−(1−r)p)³ / ((27/4)p(1−p)²).

Its logarithmic derivative has sign (1+2r)p−1. Thus the maximum on this remaining range is attained at p=1/3, as required. Two live items force Φ≥r^b. For m=O(√b) take 1−r of order √(log(b)/b) for large b. Expanding the logarithms gives a closing cost of 3b+O(√(b log b)). The next argument removes the square-root loss.

## A median can stay in place while both sides shrink

F115-168. For m≥2 ordered alternatives and at most b wrong replies, the following single rule guarantees identification in at most

    3b + ceil(log_(9/8) m)

threshold questions. Set γ=8/9 and r=γ³. Keep every item, including those already over budget, giving weight r^e for e contradictions. At each step choose the threshold dividing total weight as nearly in half as possible. After each reply test whether just one item remains within budget. The coefficient three is sharp at fixed m≥3 as b grows (F115-169).

**Two-flank argument.** Rescale all weights after each reply by 1/γ. Thus a contradicted item is multiplied by γ², an agreeing one by 1/γ. Let S be the running minimum of this normalized total, initially m. We show that whenever the total exceeds S there is a single median item whose two flanks each have total below S/2. At time t=3b+ceil(log_(9/8) m), any surviving item has normalized weight ≥γ^(3b−t)≥m. Hence at most one survives.

Divide weights by the current S while it stays fixed. When the total is one, a split with both sides at least a=1/(1+γ+γ²) makes the next total at most one, since (1−(1−r)a)/γ=1. Otherwise there is a pivot item with both flanks below a. The nearest-half query isolates the heavier flank from the pivot and the other flank. Denote the two flank masses by X≥Y, the pivot by P and the total by W. Put

    H_X=X²(P+Y),   H_Y=Y²(P+X),   h=a²(1−a).

Initially both expressions are ≤h. Until the total returns to ≤1 we maintain the larger ≤h/r and the smaller ≤h. Indeed H_X≥H_Y. If the isolated flank agrees, H_X stays fixed and H_Y becomes at most r H_Y. If the pivot agrees, H_X becomes r H_X and H_Y becomes at most H_Y/r. This preserves the two bounds even if the order reverses.

It remains to justify that this same pivot is available at the next step. If a flank previously below half the total reaches half after the update, its new fraction u is in [1/2,1/(1+r)] since the greatest relative tilt is 1/r. This interval lies below 2/3 at the upper end. For W>1 that flank's expression W³u²(1−u) is at least 1/8. But h/r=81310473/653972032<1/8. Thus neither flank can cross half. Moreover since W>1 each flank is below 1/2 in the rescaled units: a flank X≥1/2 with X<W/2 would give X²(W−X)>1/8. This establishes the invariant. When the running minimum changes, begin again.

F115-169. On a fresh ordered triple with remaining lie allowances a,b,c the exact worst depth is a+b+c+2. For an upper bound, any comparison separating the live candidates consumes at least one allowance unit, counting elimination as the final unit. After one is removed, two candidates with allowances p,q need exactly p+q+1 more questions at worst. For the lower bound answer consistently with the middle item until one end is eliminated. Each informative threshold then charges just one endpoint. The two survivors still require the two-item bound. This gives the stated formula and the leading lower bound 3b+2 on any larger fresh list by restriction. For four equal allowances b, compare the central gap until one pair is eliminated. After b+1+t replies with t opposing the winning pair, that pair needs 2(b−t)+1 more. Total worst depth is exactly 3b+2 here too.

F115-170. Combining F115-164 with F115-168 gives a general worst-case bound of t+3b+O(log(b+1)) for arbitrary N, with no final stage needed at b=0. One may reset allowances on the short list for this bound. At N=3^512 and b=8, t=875 and m_b=4. F115-169 therefore gives a **guarantee of at most 901 questions**, with the information lower bound 875. The exact optimum for this large case remains open.

F115-171. Run `python3 -B lies.py` and `python3 -B lieaudit.py`. The first script uses the binomial stage and the pair finish F115-166, with full reply trees for n=1 through 5 and b=0 through 3. Large examples choose a reply maximizing the remaining binomial total locally, then survivor count. At 512 trits, b=8, this particular path ended at 875 with exactly eight contradictions and peak 17 stored intervals. lieaudit.py separately splits at every transcript boundary and finds just one admissible integer. See lies.txt, lies512.jsonl and lieaudit.txt. The 901 bound uses the four-candidate finish, a different choice from the generic pair finish in lies.py.

F115-172. `python3 -B endgame.py` checks F115-167 by integer arithmetic on every six-item exponent vector over 0 through 5, both answers and four ratios. It also solves short-list decision trees by minimizing one plus the larger child depth at each threshold. The exact equal-budget depths were 3b+2 for four items through b=16 and 3b+3 for five through b=10. The latter observation motivates the separate question of a full finite-list formula.

F115-173. `python3 -B pivot.py` checks the F115-168 strategy with integer multipliers 729 and 512 and running-minimum scale 648. All branches were traversed on lists of sizes 3,4,5,7,8,12 at b=0 through 3, including infeasible terminal branches. Additional selected paths favoring the smallest second contradiction count used b up to 512. At b=512,m_b=26 the selected path took 1037 questions against a guarantee of 1564. See pivot.txt. All local comparisons here have no native control_outcome.

## Exact minimax depth for an unbounded number of lies

F115-174. Let T(a) be the optimal worst-case number of threshold questions for an ordered list of m≥3 possibilities with nonnegative integer lie allowances a=(a₁,…,a_m). The comparison may be chosen after every reply. **For any fixed list, adding b to every allowance eventually increases the exact cost by three per step.** Moreover the offset can be found by finite computation. For a fresh list the following depths hold for every integer b≥1.

| Number m of alternatives | Exact worst depth |
| --- | --- |
| 3 or 4 | 3b+2 |
| 5 through 7 | 3b+3 |
| 8 through 12 | 3b+4 |
| 13 through 15 | 3b+5 |

With no lies use ceil(log₂ m). The small lists come from a much larger search. For example if b=32 the binomial stage leaves at most seven candidates, so 99 further comparisons always suffice. The table refers to fresh allowances and gives a safe upper bound if some lies are already known to have been spent.

F115-175. First T(a+1)≥T(a)+3, where one is added to **every** coordinate. Induct on the sum of remaining lives Σ(a_i+1). Each useful threshold has two nonempty sides. Compare its two successor lists at a and at a+1, always subtracting one from every contradicted coordinate and removing negatives. With at least three old survivors, the new list contains the old survivors with all allowances increased by one, so induction and restriction apply. With two old survivors the new list includes them with increased allowances and at least one extra at allowance zero. The exact pair and triple formulas give a difference of three. With one old survivor the new list has at least three items including one with positive allowance, so the difference is at least three. Apply the maximum over answers and minimum over thresholds. Asking an uninformative threshold cannot improve a worst-case optimum.

F115-176. Here is a way to find the limit without ever choosing a large test value of b. Keep all m coordinates even when they become negative. For an integer vector x let S(x) sum its three largest coordinates, and define

    F₀(x) = S(x)+2,
    F_(j+1)(x) = max(F₀(x), 1+ min_cut max_side F_j(x−1_side)).

The cut is any internal threshold and 1_side is the indicator of the prefix or suffix charged with a lie. These are lower bounds on the eventual offset. In fact for b+min x_i≥j, the first j steps from x+b lose no candidates. At every stage the exact triple bound applies. By induction T(x+b)≥3b+F_j(x). The F_j increase, and every F_j shifts by 3b under common translation. F115-168 bounds them above by 3 max x_i+ceil(log_(9/8)m), so the integer sequence at each x stabilizes. Call its limit F. Finite choices commute with this limit.

Conversely, use a minimizing cut of F on the full list, charging even already negative entries. The value drops by at least one each time. While at least three entries remain nonnegative it is at least two. If just two survive a reply, the old value before that reply was at least their new allowance sum plus two by including any third live entry in the old triple. One more than their new allowance sum suffices to finish. This strategy has cost at most F on every nonnegative starting vector. It follows that T(x+b)=3b+F(x) for every sufficiently large b. In particular, since the computation below bounds F(0) and F115-175 propagates the one-lie lower bounds, the displayed fresh-list table holds from b=1 onwards.

F115-177. Why a **finite** upper certificate always exists. Each F_j is nondecreasing in each coordinate with individual increments zero or one. This follows inductively since addition of a constant and finite maxima and minima preserve the property. It passes to F. Define the nonnegative integer bonus

    B(x)=F(x)−S(x)−2.

Choose three positions realizing the largest three, mark one of them as the third and translate its value to zero. The two other marked values are nonnegative and the remaining entries nonpositive. In this region the bonus is nonincreasing in each of the m−1 distances from zero. Raising a top value increases S by one and F by at most one. Lowering any other entry preserves S and cannot increase F. Thus B≤B(0).

For each possible integer threshold the set of distance vectors where the bonus falls below that threshold is closed upwards coordinatewise. It has finitely many minimal elements. Indeed every infinite sequence in nonnegative integers has an infinite nondecreasing subsequence, and successively taking one per coordinate gives the same fact in fixed dimension, ruling out an infinite antichain. Take a bound on every coordinate of these minimal vectors across the finitely many thresholds and marked choices. Clipping distances to this bound preserves every threshold decision. Taking the bound at least one also preserves all ties with the third value. This yields a uniform finite representation of B.

F115-178. For computation choose a clipping depth D≥1 and classify a vector by the entries x_i−h clipped to [−D,D], with h the third largest. For each profile and cut, list **all** possible successor profiles y and changes Δ=S(new)−S(old)+1 from either answer. Start all bonuses at zero and replace each by the larger of zero and

    min_cut max_(y,Δ) (bonus(y)+Δ).

A fixed point gives an upper certificate by the same decreasing-value strategy as F115-176. For a sufficiently large D, the true bonus from F115-177 is a supersolution. To see why a common cut exists for all representatives of a profile, take the representative with every saturated entry **exactly** at distance D. For a given cut, any entry beyond saturation can only matter when a saturated entry moves inward. In that case keeping it at the saturated boundary instead of moving inward can only reduce the new bonus by the monotonicity in F115-177. The change in the top-three sum is independent of this choice. Thus the exact-boundary representative is worst for every cut. Starting from zero, the monotone iteration must stabilize on the finite profile space below this supersolution. Its value coincides with F because each upper certificate bounds T(x+b)−3b for all sufficiently large b. Interleaving attempts at depths D=1,2,… with the lower iteration of F115-176 and stopping upon equality is consequently a terminating method for any fixed ordered list.

Here are the explicit transitions. Write H for positions above the third value and Z for those tied, and K for the side kept unchanged. If |H|+|Z∩K|≥3 then h stays put. Decrement the charged positions, retaining either −D at the lower end or one of D−1,D for a charged upper saturation. The cost change Δ is 1−|H outside K|. Otherwise h falls by one. Increase unchanged relative positions by one, clipping above and allowing either −D or −D+1 for unchanged lower saturations. The charged relative values stay put. Here Δ=|(H∪Z)∩K|−2. The two alternatives at saturation account for all greater distances because one step moves by at most one.

F115-179. Independent lower check. lower.py recursively tries every nontrivial threshold with both responses, removing negative allowances and stopping at one survivor. Its only size shortcut is that t remaining bits distinguish at most 2^t candidates. For one lie and m=3 through 15 the minimum depths are

    5,5,6,6,6,7,7,7,7,7,8,8,8.

See lower.txt. forcing.py and forcing.txt give an earlier pruned test where seven questions failed for m=13,14,15. The unpruned threshold recursion avoids relying on the eventual upper calculations. No local control_outcome was returned.

F115-180. A first shortcut attached a bonus depending only on the span of a triple. If two maximal triples require disjoint sets of separating cuts, regrouping their six entries into two triples of larger combined bonus rules out the tie. If that comparison always works, the intervals of cuts separating the maximal triples have a common cut, and the maximum of triple sums plus their bonuses decreases. For five and six items a bonus of one at spans ≥3 sufficed. At seven the tested step family required two, although one suffices with full profiles. At eight, a proposed single step at span four fails for (0,1,2) and (2,3,6). Also the earlier candidate 3b+ceil(log₂ m) fails already at m=8,b=1, where seven questions are necessary instead of six. bonus.py, bonus.txt and lower.txt give the witnesses. No native control_outcome was returned.

F115-181. Depth-one profiles distinguish below, equal, above only. profiles.py identifies reflected states and retained one minimizing cut per state in policy5.json through policy8.json. At seven items 594 profiles suffice with maximum bonus one. At eight, depth one settled at uniform bonus three, one more than needed. At nine and ten it did not settle within 40 passes. finitebonus.py independently enumerates representatives within one beyond saturation. For m=7, D=1 the two calculations agree on all aggregate iteration totals. With D=2 the second calculation used 12735 states up to reflection. See profiles.txt, bonus71.txt and bonus72.txt. Failure to settle within that finite limit leaves the longer iteration open.

F115-182. The larger upper certificates use a supplementary finite integer program because the native menu has no variable-allowance threshold game operation. SAMcalc supplies the signed reading order and earlier exact weight calculations. The certificate uses only comparisons, small integer profile updates and the two cases of F115-178. Build with `g++ -O3 -std=c++17 game.cpp -o game` and run `./game m 2` replacing m by each order 7 through 12. The final pass has zero changes. The full state counts, maximum bonuses and sums of bonuses are

| m | States | Maximum | Sum |
| ---: | ---: | ---: | ---: |
| 7 | 25285 | 1 | 400 |
| 8 | 103745 | 2 | 2749 |
| 9 | 403813 | 2 | 16161 |
| 10 | 1513625 | 2 | 85526 |
| 11 | 5517205 | 2 | 419863 |
| 12 | 19685825 | 2 | 1953569 |
| 13 | 69076021 | 3 | 8755182 |

At m=13 compile game13.cpp instead and run `./game13 13 2`. It generates states as needed, performs monotone updates in place and writes the identical value to reflected profiles. The order-nine comparison converged to the same sum and uniform value. See game2.txt, game11.txt, game12.txt, game13.txt and g13control.txt. The iteration sums are diagnostics. It is the all-state pass with **zero changes** that supplies the certificate. At each tested order the uniform value equals the maximum.

F115-183. Let c_m=F(0). The general bounds give c_m=Θ(log m). More precisely, for φ the golden ratio,

    log_φ m − O(log log m) ≤ c_m ≤ ceil(log_(9/8) m).

The upper bound follows from F115-168. For the lower bound, t=3b+c_m suffices at every b by the supersolution argument. Therefore m binom(t,b)≤2^t. Take p=(3−√5)/4 and b nearest p c_m/(1−3p). Then b/t=p+O(1/t), and the factorial estimate log₂ binom(t,b)=t h₂(p)+O(log t) gives log₂ m≤c_m(1−h₂(p))/(1−3p)+O(log c_m). Substitution gives (1−h₂(p))/(1−3p)=log₂φ. The sharp asymptotic constant remains open.

F115-184. A working threshold decoder is in bounded.py. Use `dialogue=bounded.recover(n,b)`, take `q=next(dialogue)`, and repeatedly send a boolean answer to “Is the first signed reading ≤q?” by `q=dialogue.send(answer)`. The final StopIteration.value is the recovered original word. This code uses the binomial stage, then the exact short-list policy up to seven possibilities or the geometric strategy of F115-168 beyond seven. It resets lie allowances at the switch, so even a shorter first-stage transcript causes no loss of coverage. At most one candidate is needed for a direct return. The ordered candidates come from one signed readout, which is a permutation; the final step undoes its trit signs.

Run `python3 -B bounded.py`. The reader independently checks every depth-one policy transition at raw offsets from −2 to 2, including 50570 oriented comparisons at seven alternatives. It then uses six seeded trit words with deliberately false threshold replies, recovering all six. At n=512 and b=32 the test delivered 32 lies in 1012 questions. At n=32,b=8 it stopped early and seven of the eight scheduled lies were actually delivered. See bounded.txt. The completed-trial counts and worst-case guarantees have different meanings.

F115-185. At fourteen alternatives the same clipping depth two suffices. A second implementation stores three base-six values per byte and uses wide indices to cover the profile space. The final all-state sweep reported 239153465 states, maximum and uniform bonuses three, sum 38271612 and zero changes. This extends the 3b+5 row in F115-174 through fourteen for every b≥1. Build with `g++ -O3 -std=c++17 game14.cpp -o game14`. The command `./game14 9 2` gives the order-nine diagnostic in g14control.txt and `./game14 14 2` gives game14.txt. Budget about 2.04 GB for its packed table at order fourteen. The code asserts that every stored value is at most five. The state counts refer to all oriented profiles; reflected pairs share a calculation. No local comparison returned a control_outcome.

F115-186. At order fifteen the direct three-per-byte scheme would use over ten billion bytes. The implementation in game15.cpp instead discards every address with more than two entries strictly above the third value. Split the base-five address into a group of seven low digits and the remaining high digits. The latter select a row and a count of how many positive digits are still allowed. The low digits index their rank within that class. This requires 827453637 score bytes for 818942149 oriented profiles and a small auxiliary address table. Some allocated slots correspond to fewer than three nonnegative entries and are never visited.

Build with `g++ -O3 -std=c++17 -fopenmp game15.cpp -o game15`. Run `OMP_NUM_THREADS=3 ./game15 9 2` for the small comparison or `OMP_NUM_THREADS=3 ./game15 15 2` for the full search. The code first considers only the successor at the exact saturation boundary. It then switches to **all** successors in F115-178. Only a zero-change sweep of the latter kind supplies an upper certificate. Each reflected pair has one writing thread and reads use atomic bytes. Within-pass timing can change intermediate sums. The order-nine comparison g15control.txt reached a full zero-change sweep with sum 16161, peak and uniform values two, matching g14control.txt. No local control_outcome was returned.

F115-187. For **fifteen ordered alternatives and every b≥1** the exact optimum is **3b+5**. The final two rows of game15.txt give the boundary and all-successor sweeps, both with zero changes, maximum and uniform bonus three, total bonus 168591656 over 818942149 profiles. Thus the upper strategy from F115-178 costs at most 3b+2+3. The independent one-lie value eight in lower.txt and F115-175 give the matching lower bound. The comparison is local and has no control_outcome.

## Where to take the readings next

For a hands-on extension, mark the four positions on a strip of paper and copy the four signed sums from the opening. Cover any one row, then increase the error allowance from one to four and try to force two different words to agree with the same three noisy readings. F115-28 rules that out. At length six, covering two rows introduces a choice. If you can protect four instruments, F115-57 shows exactly why the pattern of protected sites can change the safe error from 13 to 40. The calculation can guide placement before taking any measurements.

Four questions remain particularly useful.

F115-188. How should one arrange the rows when the goal is total absolute error and the power condition of F115-76 fails? The failed designs in F115-78 supply small inputs.

F115-189. How small can a counting machine for a specified repeating band schedule be? F115-89 gives a recurrence certificate against which to test a smaller candidate.

F115-190. How quickly does the added cost of ordered questions grow as the list gets longer? F115-183 gives the logarithmic bounds and F115-174 gives exact short-list targets. The algorithmic challenge is to replace the large tables by a rule that selects a threshold directly.

F115-191. For a single signed reading of 512 trits with at most eight false threshold answers, can one close the 875 to 901 gap of F115-170? The upper bound resets the surviving allowances after the first stage. The transcript retains enough information to continue with their actual values. The worst-case gain from using them is unknown.

For replay from the retained files, use `python3 -B tour.py` first. Use `python3 -B handoffs.py`, `python3 -B index.py` and `python3 -B reconcile.py` in that order to rebuild the exchange map and index and check their references. Reconciliation reads the stored experiments and returns. It performs no new numerical trials.
