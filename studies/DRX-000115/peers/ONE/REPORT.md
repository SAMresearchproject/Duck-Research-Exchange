# Half a click • How much can a sensor reveal after its labels disappear?

On a nine-position dial, move a wave of probability by half a click. Hide the position names. Keep only whether two readings hit the same position and whether they hit the same group of three equally spaced positions. **Every possible match pattern of eight readings has exactly the same probability before and after the move.** With nine readings, 43 of the 175 count patterns change. Of all pairs that match through eight readings, this unit-amplitude half-click shift gives the largest possible absolute change in every ninth-order event, simultaneously.

SAMcalc can read that shift with integer arithmetic. Its matrix products turn visit counts into a phase estimate even if every group and every position inside each group is independently renamed. The difference between keeping and discarding matches across batches can be exponential in the dial size. The central mathematical results are ONE-106–121 and ONE-141–184. The full decision code is included in ONE-120.

[Try the two samples](#sam115one120) · [Why nine readings?](#sam115one106) · [How to choose the levels](#sam115one171) · [Self-calibration](#sam115one182) · [Evidence map](#sam115one185)

**Keywords** self-calibration, harmonic aliasing, threshold parity, sparse hierarchy, anonymous sensors, nested coincidences, sample complexity, cosine phase, Chebyshev polynomials, permutation invariants, polynomial convolution, balanced ternary, integer matrices, cyclic autocorrelation, rotary calibration, error correction, gain and offset

## A two-minute experiment

Open [dial.html](dial.html) offline. At eight draws, switch between **Original** and **Half a click**. Move **Independent draws per batch** to nine and repeat. Pick either saved sample and press **Relabel**. The decision stays fixed. For a calculation without the page, start with these three groups of counts from the first sample.

    3   105   84
    127  38   27
    110   5   77

For a row X,Y,Z form a=2X−Y−Z and b=Z−Y. Replace it by the pair (a³−9ab², |3a²b−3b³|), dividing out the common positive factor. This cubes a+b√(−3) and reflects it into the upper half-plane. The three rays have lost every trace of the arbitrary column names. Sort them by angle. Multiply the extremes, then the conjugate of the middle one. A positive first coordinate selects the original wave and a negative one selects the shifted wave. For these counts the last scalar step is

    (-8236389420)*(-17641)-3*(1404576053)*(-13860)

which gives **203700418041960**. Run `python3 -B raypuck.py` for the two final decisions, or `python3 -B rays.py` for the complete conversion. ONE-120 gives the zero conventions and ONE-121 the independent live product. A sampled decision is subject to statistical error.

| Question | Result | Where to start |
|---|---|---|
| What can exact probabilities recover? | N readings suffice and are sometimes necessary for an N-leaf tree. One missing product controls the last distinction. | ONE-106–111 |
| How small is the first visible change? | On 2,187 ternary leaves the maximal variation at that order is about 7.12 × 10^(−1237). | ONE-112–114, `longrate.py` |
| What if all observations can be matched? | The half-click pair needs order N² samples at amplitude one. The angle rule is smallest minus middle plus largest. | ONE-115–121, `folded.py` |
| What if all names reset between batches? | For r≥N a batch of r draws contributes r^D in the local accuracy law. D counts the largest set of interchangeable leaves. | ONE-141–147, `panels.py` |
| Can one yes/no probability encode a tree? | With probabilities in elevenths, four draws and one fair trit distinguish 416 trees. | ONE-122–128, `ternary_test.py` |
| What should each sensor transmit? | Ordinary angle thresholds need order √M levels. A periodic question can use one bit per bottom group among M. | ONE-129–139, `fastsensor.py` |

## What is worth storing?

Imagine that the sensor only remembers matches. A match at depth p means two visits landed at the same residue modulo 3^p. The finest match tells you whether the visits hit exactly the same site. For a dial with n=3^h sites, independent visits have probabilities (1+ρ cos((2πj+α)/n))/n at site j. Choose between α=0 and α=π with at most one chance in three of error under either wave. Assume the amplitude 0<ρ≤1 is known. Here is the cost when matches persist across the entire sample.

| What survives | Number of visits, multiplied by ρ² | Argument |
|---|---|---|
| Every site name, or every match level | Order n² | ONE-115–118 |
| First half of the match levels and exact site matches | Order n² | ONE-156–161 |
| Just log₂ h + O(1) carefully chosen levels including sites | Order n², with this level count sharp to an additive constant | ONE-163–166 |
| Two well-placed levels including sites | Order n^(7/3)/(log n)^(4/3) | ONE-168–170 |
| Only site matches | Order n³/(log n)² | ONE-148–150 |

For any fixed number L of saved levels including site matches, put D=2^L−1. The best possible order in this table is **n^(2+1/D)/(log n)^(1+1/D)** (ONE-171–173). If the amplitude is unknown but at least ρ₀>0, the same fixed-level and sparse orders hold in the worst case with ρ replaced by ρ₀. For fixed L≥2 the instrument can calibrate itself from L+1 independent batches of the same unknown wave. It needs no matching names between batches (ONE-182–184).

For example at height 100, keep depths **1, 2, 3, 5, 8, 13, 23, 42, 79, 100**. The decoder sorts count-derived angles and alternates signs to undo the folds that erased the labels. The count of retained levels measures how many kinds of match the device records. It is separate from the memory required to record all those matches.

There is also a practical option when only site matches survive. Count how many sites fall below each of thirteen thresholds and keep only whether each number is odd. On 243 sites at amplitude one, a randomized subsample from 3.6 million visits gives worst error below 4.36% (ONE-155). The two-minute example above uses the group information available on the smaller dial.

## A second experiment in one line

A sensor can report a negative response to a positive input. Enter this in Puck.

    1-110/81-2310/81^2

The result, −1553/2187, is the exact response slope on nine sites for a polynomial of noisy counts. Without count noise the slope is one. The sign switches at a calculable noise level (ONE-177). Run `python3 -B aliasmean.py` to compute the response from the polynomial itself with integer convolution and dot products. The reason two calibration points are enough is short. A rotation-invariant polynomial of the counts with degree less than twice the site count has room for only one nonconstant harmonic in its mean. Reflection leaves just the cosine (ONE-176). The clipping analysis and self-calibrating version are in ONE-179–184.

## How a stuck switch led to this question

Even if a sensor forgets the names of every switch position, it can reveal whether one switch changes its behavior depending on the earlier settings. For ternary switches the sharp boundary is six. Two different devices can have exactly the same coincidence probabilities for every pattern involving five or fewer independent readings. Knowing the six-reading probabilities always settles the question, up to renaming branches at each setting (ONE-05–07). This is a statement about probabilities, so many raw readings may be needed to estimate them.

The route began with a stuck switch. The question changed when entropy counted the failures without locating them. Keeping track of *where readings first disagree* recovers each switch’s unordered probabilities. It also leads to a sampling theorem and a way to evaluate a complex-valued statistical test using only real integer polynomial multiplication and rational weights (ONE-15–16). For M equally likely settings, if a fixed fraction below half of all setting pairs is required to differ in some sorted probability by at least ε, the ternary sample rate is Θ(M^(5/6)/ε²) for small ε. See ONE-15 for exact assumptions.

**Small example.** Divide each of (16,9,2), (14,12,1) and (4,6,17) by 27. All three have the same sum of squares. Their products before division are 288,168,408. Replacing three copies of the first row by one of each preserves the mean product while changing its variance. Run `python3 -B tree.py` for the hidden change, or start with the dial below.

A phase selector has switches that add 0, 1 or 2 clicks, then 0, 3 or 6, then 0, 9 or 18 on a 27-click dial. Which switch failed if the zero mark is unknown? Overlay the observed histogram with a copy shifted by 1, 3 and 9 clicks. For nine equally likely readings at 5–7, 14–16 and 23–25, the overlaps relative to zero shift are 2/3, 0 and 1. The middle switch stuck. The other two still work.

## Reader’s route

Seven experiments led to the half-click problem. Each asks which part of the arithmetic survives a different observation.

1. **Only equality is visible.** Start with ONE-05–07 and the one-bit test in ONE-19. Try `python3 -B tree.py`. For sampling and exact significance use ONE-15–18. The surprise at the end of this thread is that neutral count patterns occur exactly when the number of branches has two or more distinct prime factors (ONE-23).
2. **Distances survive.** In ONE-27 two selectors agree on every nested equality pattern, yet respond differently to the same future inputs. Try `python3 -B twins.py`. ONE-24–31 recover every storage forecast from an exact cyclic difference distribution and quantify the cost of estimating it. ONE-32–39 show what changes when an experiment can be replayed.
3. **The selector can be redesigned.** Try `python3 -B demo.py` for a simulated 12-switch calibration and `python3 -B design.py` for minimum repairs. ONE-40–51 compute storage under erasures, explain how rare missing levels dominate the average, and optimize the placement of backup switches.

4. **Only one integer survives.** Try `python3 -B scalar.py` for a one-quotient uniformity test. ONE-52–64 give carry reconstruction, an exact fiber counter, and a worked calculation of a relative entropy near 2.1312 × 10^(−795) nats. The last example uses 64 working trits per rational bound instead of 2,048 for the direct logarithmic sum. ONE-63 gives exact nonuniformity certificates over infinitely many totals.

5. **Read in both directions.** ONE-65–77 turn positional arithmetic into a decoder. A particularly short test is `python3 -B signed.py`. The words 0770 and 3003 yield the same two base-three readings (84,84). Alternating the reverse signs separates them as (84,−42) and (84,78) and works for every word with symbols 0 through 7. At seven positions or more, no sign schedule on opposite ternary readings can handle all words with symbols 0 through 8.

6. **When readings are wrong.** ONE-78–87 use several signed sums in the same direction to repair two arbitrary errors in twelve readings. Try `python3 -B instrument.py`. ONE-88–91 also recover unknown gain and offset. Run `python3 -B bias.py` for a full alphabet including the zero word.

7. **When even good readings have errors.** ONE-92–98 find the limits of twelve readings. For thirteen, try `python3 -B nested.py`. ONE-99–105 restore every message with small adjustments to the four entries before measurement. In particular, adjustment by zero, half or one unit suffices for **all 43,046,721 four-symbol words** over 0…80 when two readings can be arbitrarily wrong and the others have error at most 1/64. A common unknown offset and gain ≥1 are allowed.

| Observation available for n switch slots | Worst-case cost to forecast storage | Result |
|---|---:|---|
| Raw independent outputs | 9^(n+o(n)) samples | ONE-31 |
| Independent pairs, retaining only the cyclic difference | 81^(n+o(n)) pairs | ONE-31 |
| Random anonymous slot replayed in two copies | Impossible in general | ONE-32 |
| Random anonymous slot replayed in three copies | Θ(n²) trials | ONE-34–35 |
| Random named slot replayed in two copies | Θ(n log n) trials | ONE-36 |
| Freely programmed settings, fixed unknown offset | Exactly 2n+1 deterministic queries | ONE-37–38 |

The table concerns independent uniform choices among three integer jumps per slot on known cyclic powers of three. Sampling rows of the table allow error 1/3. The cost is for observation, separate from computation. Use Python 3.12 with its standard library and the supplied SAMcalc 3.0.0 engine. The explicitly marked C++17 searches require g++. The optional offline page check uses Node.js. The point simulations cascade.py, endpoints.py and selfcal.py also require NumPy (tested with 1.26.4). All arithmetic examples are offline except the explicitly identified live SLC checks. The mathematical claims are presented as derivations from this investigation, without historical priority claims.

## ONE-01 | The carry test

For N=3^a let each position j from 0 to a−1 independently select a uniform ternary digit or be fixed. Add any constant offset modulo N. A full set of working switches samples every phase equally, so averaging a periodic sensor error gives its spatial mean at every starting phase. A stuck switch leaves gaps. The unknown offset cancels in C(h)=sum_x p(x)p(x+h). All supported sites have equal mass, so C(h)/C(0) is the fraction that stay supported under the shift.

Adding 3^j fails precisely when the carry reaches the first fixed digit k at or above j. All intervening digits must be twos, an event of probability 3^(j−k). With no such k the carry wraps harmlessly. Hence the overlap vanishes exactly at fixed positions and every working position scores at least 2/3. This statement concerns the population histogram. It does not require the failed positions to be adjacent.

## ONE-02 | Computation

Run `python3 -B probe.py` beside the unchanged SAMcalc 3.0.0 engine (02_samcalc_v3_0.py copied to samcalc_v3_0.py, engine.sha256). The standard library suffices. The script uses exact_walk and circulant_matvec with circular reversal. It checks every mask for a=1 through 5 at offset 5 (62 masks, probe.txt). The initial attempt first.py hit an exactness assertion (first.log). At walk scale k each term of a product can need 2k fractional trits. Representing the exact input at 2k before the default convolution preserves these products. The initial run stopped before creating any native inputs.

## ONE-03 and ONE-04 | What entropy sees

Duck 2.3.5 core 0.11.3 GEN5_ENTROPY at 128 bits returned intervals for log 9 and log 27 respectively (ONE_SHIFT_FAULT and ONE_SHIFT_FULL, FAULT.return and FULL.return). In general the entropy is the number of working switches times log 3. It counts them but cannot locate them. A deliberately unnormalized input ONE_SHIFT_BAD returned control_outcome FAILED_AS_DECLARED (BAD.return).

## ONE-05 | Recover a biased switch with no digit labels

A stronger instrument needs only answers to “do these readings agree modulo 3^j?” It works even if the three branches have been renamed separately at every node. At depth j the parents are residues modulo 3^j. Their children are residues modulo 3^(j+1). A constant shift or multiplication by a unit preserves this whole family of partitions. Suppose the three conditional probabilities form the same **unordered** triple at every positive-mass parent of a given depth. They may change with depth.

Write C(j,r) for the probability that r independent copies agree at depth j. This is the sum of rth powers of parent masses. Splitting parents shows C(j+1,r)/C(j,r) equals the rth power sum of that depth's triple. Call the ratios u and v for r=2 and 3. Newton's identities give

    e = (1-u)/2,     f = (v-u+e)/3,
    P(t) = t³ − t² + e t − f.

Its three roots including multiplicities are precisely the desired probabilities. This recovers bias, dead branches and complete loss of randomness. It cannot distinguish permutations of the children. The result is about exact laws, so an empirical frequency table describes the fitted discrete population.

## ONE-06 | Check the assumption from six-way coincidences

For parent i let m_i denote mass, s_i the sum of rth powers of its child masses and q the observed ratio above. Compute

    D_r = sum_i (s_i − q m_i^r)².

For r=2 and 3, both zero is necessary and sufficient for a common unordered triple. Indeed all nonempty parents must share both power sums, which determine the cubic. Empty parents contribute zero. Repeating down the tree determines whether local permutations turn the law into a product of independent digits. Choose a common ordering at each depth and reorder each node accordingly. This conclusion allows arbitrary local relabeling.

Only the joint **law** of the nested equality patterns of six independent readings is needed. To evaluate the expansion for r use 2r of them. Require all in one parent. The three terms before coefficients require both consecutive r-blocks, just the first block, or neither block to agree internally at child depth (unrequired blocks unrestricted). Their probabilities give sum s_i², sum s_i m_i^r and sum m_i^(2r). The q values use marginal laws. This is an order bound on observable probabilities, not a guarantee from a single batch.

## ONE-07 | Five cannot suffice

Use nine sites, three equally likely parents. Write triples as counts out of 27. Compare three copies of A=(16,9,2) with B=(14,12,1), C=(4,6,17), A. All three have sum 27 and squared sum 341. The cubic sums for B and C differ from A by opposite nonzero amounts (their products are 168 and 408 against 288). Thus the same inferred cubic hides a changing bias.

For any specified nested equality pattern through five readings, condition on the top-level assignment of readings to parents. The probability of a prescribed leaf equality partition inside one parent is symmetric in its three probabilities, homogeneous of degree equal to the group size, by summing over distinct child labels. In elementary symmetric coordinates of weights 1,2,3 the first two are fixed. Through degree five this is affine in the third, and at most one group can have size three or more. Averaging over the equally likely distinct parent assignments therefore uses only the mean product, identical for the two laws. Every such pattern agrees. D_3 separates them at six. For deeper trees append fixed digits. For a single depth the common-triple assumption is automatic.

## ONE-08 | Try the diagnostic

Run `python3 -B tree.py` (tree.txt). In site order the child counts of parent i are at i,i+3,i+6. Integer TernaryBall powers, balanced_sum and balanced_dot_product evaluate the residual after clearing denominators. Fraction expresses exact ratios. Each tuple gives u,v,e,f and the two zero tests. The common and varying cases give u=341/729, v=179/729 at the second depth. Only the latter fails the cubic test. All nine rotations preserve this result. A uniform replacement of one A fails both tests, and one occupied leaf passes both. The independent Python check enumerates symmetrized single-parent monomials summed over parents through degree six. The argument above handles joint patterns.

## ONE-09 | The threshold is twice the number of branches

For any b≥2 and finite full b-ary tree of depth at least two, the precise worst-case order is **2b**. The data are exact laws of nested equality partitions of independent draws. The property is the existence of permutations at individual nodes making the digits independent. For the upper bound use ONE-06 with r=2 through b. The first b power sums determine the unordered b-tuple by Newton's identities, including zeros.

For sharpness take b equally likely parents. Start every parent with the normalized roots of

    F(x) = product_{j=1}^b (x−j),   S = b(b+1)/2.

Divide roots by S. Replace two parents by roots of F(x) ± 2^(−b−1), respectively, again divided by S. At j±1/2 each factor has magnitude at least 1/2, so each perturbation keeps opposite endpoint signs around j. There is exactly one positive root in each open interval by continuity and degree. The sum stays S. After normalization all elementary symmetric functions of order below b stay fixed and the two last coefficients change by opposite amounts.

Each conditional pattern inside a parent is a symmetric polynomial as in ONE-07. Its weighted degree is its sample count. Below 2b the last elementary symmetric function can enter only linearly and only one parent can have enough samples to use it. Averaging over parent assignments leaves the law unchanged. The alternative violates homogeneity. Additional levels can be deterministic. The threshold refers to the size of patterns whose exact probabilities are available, even when probabilities of many patterns are combined.

In `python3 -B radix.py`, packed convolve builds F and balanced_polynomial with find_root encloses every shifted root for b=2 through 12 inside the specified intervals (radix.txt). The existence argument covers arbitrary b.

## ONE-10 | How many individual readings?

With M equally likely parents and b children, suppose draws are independent and each parent has its own fixed conditional vector. The observation gives just the same-parent and same-child partitions, or even full identifiers. For parent i write z_ir for its conditional power sum of order r. Test common unordered vectors against

    max_{2≤r≤b} Var_{i uniform}(z_ir) ≥ δ.

For fixed b and sufficiently small fixed δ>0, the worst-case sample size for error at most 1/3 on either side is **Θ(M^(1−1/(2b)))** as M grows. This applies to testing a single level. No minimum probability for any child is needed.

**Lower bound.** Put k=2b. Under the null use the original normalized roots in ONE-09 independently permuted at every parent. Under the alternative, choose independent fair signs for each parent's perturbation and independently permute its roots. Below k visits to a parent, the likelihood for any string of observed child labels averaged over permutations is symmetric of degree below k. The sign average cancels its linear dependence on the product. Conditional on the parent sequence the two mixture laws thus coincide unless a parent is visited k times. This event has probability at most binomial(n,k)/M^(k−1) by counting subsets of readings. By Newton's identities the bth power sum shifts by ±γ with γ=b·2^(−b−1)/S^b. The alternative variance is γ² times one minus the squared average sign. For δ≤γ²/2 the probability of missing the promised gap is at most 2/M by the second moment of the average sign. Conditioning on the promise changes total variation by at most 2/M. With n a sufficiently small constant times M^(1−1/k) the two laws therefore have total variation strictly below 1/3, incompatible with both errors at most 1/3. This argument even allows the identifiers.

**Upper bound.** Draw a Poisson number with mean n=C M^(1−1/k). The parent counts are independent Poisson(n/M), by factoring their joint mass. The number with at least k readings is binomial with mean tending to C^k/k! and variance at most that mean. Pick a uniform subset of L eligible parents if available. For each r record whether its first r children all agree, then whether those and the next r agree within each block separately. These two indicators have conditional expectations z_ir and z_ir². Their averages over L parents estimate the two population moments. Conditional on enough parents, the selected indices are a uniform sample without replacement. Each average has variance at most 1/(4L) because distinct indicators have covariance equal to minus the finite population variance of their means divided by M−1. With both averages within δ/8 of their expectations the estimated variance errs by at most 3δ/8. Compare the maximum to δ/2. Chebyshev and a union bound give error at most 32(b−1)/(Lδ²) given enough parents. Choose L to make this below 1/9, then C to make the shortage probability below 1/9 by Chebyshev. A fixed budget of ceil(2n) suffices since the Poisson overrun probability is at most 1/n, eventually below 1/9. This is an asymptotic rate. Constants depend on the variance gap.

## ONE-11 | A calculator for the first useful repeat

For three children the lower-bound mixtures agree until some parent receives six readings. The chance **no** parent has reached k is

    n! M^(−n) [x^n] (sum_{j=0}^{k−1} x^j/j!)^M.

The multinomial expansion counts assignments of n labeled readings. Clear denominators with (k−1)! per factor and use SAMcalc packed truncated polynomial_square and convolve. Binary search is valid since adding readings cannot remove a repeat. Run `python3 -B occupancy.py`. For M=3,9,27,81,243 the first n with probability of a sixfold visit at least half is respectively 12,27,60,140,333. At M=243 the no-visit probabilities at 332 and 333 are about 0.50139 and 0.49618 (occupancy.txt). Comparisons are rational, decimals only for display. A first visit of multiplicity six makes separation possible for the mixture likelihood. Reliable testing still depends on the signal gap.

## ONE-12 | The cost of a smaller bias gap

The fixed-gap law extends to a **two-regime minimax theorem**. Keep the observation model and variance gap of ONE-10, write k=2b and γ as there. Uniformly for 0<δ≤min(γ²/4,1/162), as M grows, the required number of draws is within constant factors depending only on b of

    max( M^(1−1/k) δ^(−2/k),  sqrt(M)/δ ).

The crossover is δ=M^(−1/2). The first regime pays for high multiplicities, the second for accurately comparing small differences. This covers equality-only observations for the upper bound and even labeled observations for the lower bound.

### Upper bound with two independent batches

Use two independent Poisson batches each with mean Mλ. In each parent i and batch, count ordered r-tuples of distinct readings all showing the same child. Divide this count by λ^r to get X_i or Y_i. Empty parents receive zeros and M is known. These statistics are computable from the equality partitions. For a Poisson count of mean μ the falling factorial of order r has mean μ^r by shifting the series index. Hence X_i and Y_i have mean z_i=z_ir. Their variances are bounded by

    W = sum_{h=1}^r binomial(r,h)^2 h! λ^(−h).

Indeed pairs of ordered tuples sharing h readings contribute the stated combinatorial factor times λ^(−h) times the child power sum of order 2r−h. Disjoint tuples cancel the squared expectation. Each power sum is at most one.

With P the orthogonal projection subtracting the mean, use T=XᵀPY/M. It has expectation V=Var_i z_i. Write X=z+ε, Y=z+η. The two linear errors and the bilinear error are pairwise uncorrelated by independence and centering. The linear variances are at most WV/M each and the bilinear variance is at most W² sum P_ij²/M² ≤ W²/M. Thus

    Var(T) ≤ (2WV+W²)/M.

Choose λ=C_b max((δ sqrt M)^(−1/b), (δ sqrt M)^(−1)). Then W≤c_b δ sqrt M simultaneously for 2≤r≤b with c_b arbitrarily small by increasing C_b. Under the null V=0 and under a separated coordinate V≥δ. Comparing T to δ/2 gives by Chebyshev null error ≤4c_b² per coordinate and separated error ≤8c_b/sqrt M + 4c_b². Use a union bound for the null and cap the total number of observations at twice its mean as in ONE-10. This yields the claimed order with error below 1/3.

### Lower bound for sparse visits

Assume δ sqrt M≥1. Use one Poisson batch with mean Mλ. Let P_l be the original permuted child string law given l visits and Q_l its symmetric sign perturbation as in ONE-10. Independently at each parent mix in Q with probability θ=2δ/γ², choosing a single permutation and sign for that parent's entire history. The random bth power sums are a constant plus γ times independent variables Z in {−1,0,1} of mean zero and second moment θ. Their empirical variance divided by γ² exceeds or equals θ/2 with probability tending to one uniformly: the average of Z² falls below 3θ/4 with probability at most 16/(Mθ), and the squared average of Z exceeds θ/4 with probability at most 4/M.

For l<k, Q_l=P_l. For larger l every labeled string has P_l probability at least S^(−l). Thus chi-square divergence of Q_l from P_l is at most S^l (sum Q_l²≤1). Mixing reduces divergence by the exact factor θ². For λ≤1 the per-parent divergence after averaging over the observed count is bounded by

    θ² sum_{l≥k} (λ S)^l/l! ≤ θ² λ^k exp(S).

Independence multiplies one plus divergence, so total divergence is at most exp(M θ² λ^k exp(S))−1. At λ=c_b (δ sqrt M)^(−1/b) this can be made arbitrarily small. Total variation is bounded by half the square root of chi-square by Cauchy–Schwarz. Conditioning on the gap costs vanishing total variation.

### Lower bound for dense visits

At every parent use the null vector (2/3,1/3,0,...) and the alternative (2/3±t,1/3∓t,0,...) with independent fair signs fixed per parent, t²=9δ/2. The quadratic sums differ from their alternative mean by ±2t/3, so their population variance across the M parents is 2δ times one minus the squared mean sign, at least δ with probability tending to one.

For two independent signs σ,τ the null expectation of the product of their likelihood ratios for one labeled child is 1+στ(9/2)t² by direct summation. Conditional on l visits raise this to l, then average the Poisson count and signs. One plus divergence for one parent is cosh((9/2)λt²). Over M parents it is at most exp(M((9/2)λt²)²/2), since cosh x≤exp(x²/2) termwise. Set λ=c/(δ sqrt M) for sufficiently small c. This bound applies throughout and dominates the sparse rate for δ sqrt M≤1.

In both lower bounds the Poisson mean tends uniformly to infinity. A successful fixed-budget test using half that mean could discard extra readings and fail on shortages of vanishing probability, contradicting the arbitrarily small total variation between the promised hypotheses. This completes the rate argument.

## ONE-13 | Two-batch arithmetic

Run `python3 -B batches.py`. At λ=3 the two batches have counts by parent [(3,0,0),(1,1,1),(0,1,2)] and [(0,3,0),(1,1,1),(2,0,1)]. SAMcalc forms exact integer dot products before division (batches.txt). T is 56/729 and 8/729 for r=2,3. Reversing parent order only in batch two changes the scores to 8/729 and −4/729. Child identities may change arbitrarily but parent correspondence matters. T can be negative on observed data. The expectation guarantee uses the independent Poisson sampling design.

## ONE-14 | A native check of the hidden change

When the parents all have equal positive counts, put in each row the sums of first through bth powers of that parent's child counts. The first column is constant and positive. Rank one therefore means identical rows, equivalent by Newton's identities to the same unordered child counts. For unequal positive parent totals use conditional probabilities first. For the nine-site populations, `python3 -B ranks.py` builds SAME.json and MIX.json offline. Live GEN3_COMPLEX_RANK at 128 bits returned EXACT_RANK 1 for ONE_TREE_SAME and EXACT_RANK 2 for ONE_TREE_MIX (SAME.return, MIX.return). The third column distinguishes them. This readout assumes access to population rows.

## ONE-15 | Direct calibration in probability points

A different engineering specification has a particularly simple sample law. Sort the b probabilities at each of M equally likely parents. Under the null all sorted rows coincide. Require under the alternative that at least a fixed fraction ρ of all M² ordered pairs of rows differ by at least ε in some sorted coordinate. For fixed b≥2, 0<ρ<1/2 and all sufficiently small positive ε (possibly decreasing with M), the minimax cost at error 1/3 is

    Θ_{b,ρ}( M^(1−1/(2b)) / ε² ).

This is a different gap from ONE-12. Halving a direct probability tolerance costs a factor four in the rate. For three branches the dependence on the number of settings is M^(5/6). As before we need only equality patterns, known M and b, and iid draws.

### ONE-15L | A separation lemma for unordered numbers

For real lists x,y of length b let d be their maximum sorted coordinate difference. With uniform probability measure on [−1,1],

    || sum_j exp(i t x_j) − sum_j exp(i t y_j) ||_2 ≥ c_b min(1,d^b).

Here is a proof including the case of arbitrarily large frequencies. First bound all frequencies by R. A sum of at most 2b exponentials solves the constant-coefficient equation with characteristic roots i x_j and i y_j, counted with multiplicities. Its derivatives through order 2b−1 at zero are bounded by C(b,R) times its L² norm. Indeed the map from the vector of initial derivatives to the solution is the first row of a companion matrix exponential applied to that vector. The minimum norm over the compact coefficient family and unit vectors is positive by continuity and uniqueness of the initial derivatives. This argument also bounds the first derivative and function uniformly on the interval by a constant times the L² norm.

Thus differences of the first b power sums, and by Newton's identities of all coefficients of the monic root polynomials, are bounded by C times the norm η. For small η>0 draw disks of radius r=(2C'η)^(1/b) around the roots x_j. On the boundary of their union the first polynomial has modulus at least r^b and the polynomial difference is at most C'η, using |z|≤R+1. The straight interpolation therefore preserves the count in every component by the argument principle (enlarge r slightly to avoid tangencies). Each component has diameter at most 2br up to the enlargement. Matching within components bounds sorted distance by the same quantity, since sorting minimizes maximum displacement on the line. Zero norm gives identical polynomials. Norms bounded away from zero satisfy the claimed truncated bound directly.

For unbounded lists, suppose a sequence violates every positive constant, with d>0 and norm divided by min(1,d^b) tending to zero. Pass to a subsequence where every pairwise frequency difference converges in the extended real line. Partition the 2b points by bounded difference. After removing one central frequency per group, all groups have bounded frequencies. Different groups become asymptotically orthogonal even relative to their norms: normalize each nonzero group to unit norm after centering. Its function and first derivative are uniformly bounded by the preceding companion argument (pad the equation by zero roots). Integration by parts against the diverging difference of center frequencies gives inner products tending to zero. Thus every group norm is at most twice the total norm eventually. Evaluation at zero then forces equal positive and negative multiplicities in each group. The bounded argument matches each group at distance at most C η^(1/b), since the group size on each side is at most b and η tends to zero. Combining matchings contradicts the assumed ratio. This establishes the lemma.

### Upper bound

Use two Poisson batches as in ONE-12 and let N_ij be batch counts for parent i and child j. Form the complex function

    X_i(t) = sum_j (1 + i_unit t / sqrt(λ))^N_ij,    −1≤t≤1,

where i_unit is the imaginary unit. Include absent children with zero count. Each term has expectation exp(i_unit t sqrt(λ) p_ij) and expected squared modulus exp(t² p_ij)≤exp(1) by the Poisson series. No child label alignment is needed. Use the real L² inner product on complex functions and the centered two-batch covariance of ONE-12 with inner products replacing scalar products. Its mean V is the mean squared norm about the average expected function, equivalently half the average squared pairwise distance. The lemma gives

    V ≥ (ρ/2)c_b² min(1,(λ ε²)^b)

under separation. The variance bound (2WV+W²)/M remains valid with W=b² exp(1): in the bilinear term independence and centering kill unequal index pairs and Cauchy–Schwarz bounds each surviving second moment by W². The linear terms follow the same inner-product inequality. Under the null V=0. Compare against K_b/sqrt M with K_b large. Taking λ=C_{b,ρ} M^(−1/(2b))/ε² makes the alternative mean at least twice the threshold for sufficiently large M and C. Chebyshev gives both errors below 1/9 by enlarging K first. The fixed-budget conversion is unchanged. The estimator uses only finite polynomials, so integrating coefficients against the uniform moments is exact.

### Lower bound

Let a⁰,a⁺,a⁻ denote the three normalized root lists in ONE-09, each centered by subtracting 1/b. Use probabilities 1/b + h a_j at each parent with uniform random permutations. The null uses a⁰ and the alternative chooses a⁺ or a⁻ independently with equal probability. Set h=ε/d₀ where d₀>0 is the sorted distance between a⁺ and a⁻. For small enough ε all probabilities are positive. The fraction of unlike ordered pairs converges in probability to 1/2 by the variance of the mean sign. Hence the promise holds with probability tending to one.

For l visits to one parent use uniform independent labels as reference. The likelihood for a given centered list and permutation is the product over visits of (1+b h a_label). Write L₀,L₁ for the averages over the two priors. Jensen's inequality gives L₀≥exp(−C_b l h²) pointwise: average log(1+b h a_label) over permutations, use zero mean and log(1+x)≥x−2x² for |x|≤1/2. Expand the product by subsets of visits. For every subset of size below k=2b its averaged term agrees under the two priors by the symmetric-polynomial argument of ONE-09 (centering only adds lower degree terms). Distinct subset terms of the difference are orthogonal under uniform labels by averaging a label appearing in only one subset. For subset size s the absolute difference is at most 2(bh)^s since |a_j|≤1. Consequently the conditional chi-square divergence from the null is at most

    4 exp(C_b l h²) sum_{s=k}^l binomial(l,s) (b h)^(2s).

For Poisson l of mean λ, put z=exp(C_b h²). Averaging gives 4 exp(λ(z−1)) times the tail sum of (λ z b² h²)^s/s! from k onward, bounded by C'_b(λ h²)^k when λh²≤1. With λ a small constant times M^(−1/k)/ε², multiplying one plus divergence across M parents leaves total variation arbitrarily small. Conditioning on the promised separation and returning to fixed budgets work as in ONE-12. The exponent is therefore sharp even if full identifiers are given.

## ONE-16 | Integrate the estimator with integer convolution

Run `python3 -B spectrum.py`. Introduce x=i_unit t/sqrt(λ). The polynomial for a row has coefficient at degree k equal to the sum of binomial(N_ij,k). Center each coefficient by multiplying by M and subtracting its total over parents. Conjugation replaces x by −x in the second batch. Multiply the two centered polynomials per parent with signed packed convolve, then sum. Divide by M³ to undo centering and average. Odd powers integrate to zero, while x^(2j) contributes (−1)^j/((2j+1)λ^j). Thus standard-library binomial counts and rational weights plus SAMcalc integer arithmetic compute an exact statistic even when sqrt(λ) is irrational for positive rational λ.

For two parents with counts (2,0) and (1,1) in both batches the row polynomials differ by x². At λ=3 the integrated variance is 1/(4·5·9)=1/180, the exact return. On the three-parent example of ONE-13, matched rows give 304/8505 despite child permutations. Reversing just one batch's parent order gives 37/8505 and a constant first batch gives zero (spectrum.txt). These are realized statistics. Deciding a practical error threshold for a particular device calls for finite constants or calibration.

## ONE-17 | An exact decision rule with no fitted threshold

Take independent batches from the same device with equiprobable parents. Either use fixed sample sizes or Poisson sampling. Under the common unordered law the child count multisets in the second batch are exchangeable across parents, even if physical child labels differ. Choose a common positive rate in advance (the ONE-15 power guarantee uses the actual common Poisson rate). Permute the parent rows of the second batch and count the fraction attaining at least the observed T. Under the null, given the first batch and the multiset of second-batch rows, the matching is uniform over permutations. Ranking including ties therefore gives probability at most α of obtaining a fraction at most α for any 0≤α≤1. For unequal parent frequencies, condition on second-batch parent visit counts and permute only within equal-count strata. Under the same common unordered null and independent draws this still controls false alarms, though singleton strata cannot contribute comparisons.

For the uniform unrestricted permutation test this rule **retains the ONE-15 rate** at any fixed significance 0<α<1/3. For fixed batches let U_i,V_i be the centered functions. A uniform permutation π has mean score zero and

    E_π T_π² = sum_{ij} <U_i,V_j>² / (M²(M−1)).

Indeed the score matrix has zero row and column sums. In expanding the square, each given entry times the sum of entries off its row and column gives its own square. Diagonal choices have probability 1/M and distinct-row distinct-column choices 1/(M(M−1)), giving the formula. By Cauchy–Schwarz and independence of batches the unconditional expected permutation second moment is at most W²/(M−1) with W=b² exp(1), since centering lowers sums of squares. With probability at least 8/9 the conditional second moment is at most 9W²/(M−1). On that event any positive observed T≥3W/sqrt(α(M−1)) has tail fraction ≤α. The ONE-15 upper bound reaches this threshold with failure probability below 1/9 by increasing the constant in λ. Accepting on Poisson budget overrun keeps total type II error below 1/3 eventually and preserves type I control. The test uses no unknown separation-lemma constant to calculate the tail fraction.

## ONE-18 | Six settings a reader can check by hand

Prepare two independent count tables. In each use the three rows (3,0,0), (1,1,1), (0,1,2) twice in that order. These are example observations, not data collected from a device. The aligned statistic at λ=3 is 304/8505. Perfect alignment maximizes the score since squared distances are nonnegative and the two lists coincide. Equality requires identical row polynomials, hence identical child-count multisets by independence of powers of (1+x). Only 2!³ of 6! permutations do that. The exact upper tail is **1/90**. Reversing one list gives **43/90**.

Run `python3 -B permutation.py` (permutation.txt). The script computes the unrestricted version. Subtracting the constant child count from every polynomial and omitting centering changes the summed matching score by a permutation-independent constant and positive rescaling. Four times the two-parent statistic with an all-zero second parent gives each required pairwise kernel. Cache the tail score distribution by remaining multiplicities of second-batch row types. Choosing a type of multiplicity n contributes n copies of the resulting tail distribution. This recurrence counts every labeled permutation once. There may still be many states and scores. For the twelve-parent repeated example 12! permutations collapse to 58 final scores. Among three parents all six observed alignments agree with direct enumeration. A constant second table gives tail one.

## ONE-19 | One yes/no question captures the entire first difference

Choose one random parent, then draw six independent children from it. Assume all parents share their first two elementary symmetric coefficients and their **mean** product equals that of a comparison row with those coefficients. Let V be the variance across parents of the product of the three probabilities. Sort the nonzero child visit counts. Ask:

**Did the counts come out 6, 4+1+1, 3+3 or 2+2+2?**

The yes probability increases by exactly **243 V** relative to the comparison row. This equals the total variation distance of the entire six-reading equality law. No other event improves that absolute probability difference. This statement concerns grouping by one randomly selected parent. Sampling without replacement from a finite table would change the law.

| Counts | Probability change divided by V when V>0 |
|---|---:|
| 6 | 3 |
| 5+1 | −18 |
| 4+2 | −45 |
| 4+1+1 | 90 |
| 3+3 | 60 |
| 3+2+1 | −180 |
| 2+2+2 | 90 |

Within a count pattern the equality partitions are equiprobable by exchangeability of draws. Thus summing positive changes gives total variation even before sorting. In ONE-07 the change is 3200/531441 for the uniform mixture of A,B,C against A. The fair mixture of B,C alone gives 1600/177147. Run `python3 -B patterns.py` to enumerate each of the 729 ordered strings per row using balanced_product on integer weights and check the table (patterns.txt).

## ONE-20 | Formula for every branching number

Fix b≥2 and a random row whose first b−1 elementary symmetric functions are constant. Compare to a fixed row sharing them with last coefficient equal to the mean e_b. Let V=Var(e_b). For positive count parts λ₁,…,λ_l summing to 2b with l≤b, label the parts even when sizes repeat. Let H sum (u−1)!(l−u−1)! over **unordered** splits into two groups of weight b, where u is one group's size. The change in probability of the sorted count pattern is

    V · [(2b)! / (product λ_i! product_s multiplicity(s)!)]
      · (−1)^(l−1) b [(l−1)! − b H].

To see this, first fix the partition of the 2b observation positions into l specified equality blocks. Sum the product of corresponding powers of distinct child probabilities. Inclusion-exclusion on identifications gives a sum over partitions of the l blocks, with factor (−1)^(h−1)(h−1)! times the power sum of the merged weight for every group of h blocks. Indeed this counts signed permutations by cycle supports. Any repeated label cancels by summing permutation signs in its nontrivial stabilizer. The bracketed factorial ratio counts possible observation partitions of the given sizes.

Only the coefficient of e_b² survives the expectation difference. To extract it set all lower elementary variables formally to zero in this homogeneous polynomial. The roots then obey x^b=(−1)^(b−1)e_b. Power sums vanish for positive weights below 2b except b and are b(−1)^(b−1)e_b at b and b e_b² at 2b. Only one merged group or two balanced groups contribute, giving the formula. This derives the ternary table and an optimal binary event for every b by taking the positive terms.

## ONE-21 | When a pattern says nothing at the first distinguishing order

A pattern is neutral for V>0 exactly when (l−1)!=b H. No such pattern exists for prime powers b=p^a. For l=1 the claim is immediate. Otherwise dividing by (l−1)! requires

    1 = sum_splits b / [(l−1) binomial(l−2,u−1)].

Put n=l−1<b. The denominator is n!/((u−1)!(n−u)!). Its p-adic valuation is at most floor(log_p n): in the factorial valuation formula each floor difference is zero or one since the two subtracted arguments sum to n−1. Hence each term on the right has numerator divisible by p after cancellation. Their sum cannot equal one.

In contrast, every b=4k+2 with k≥1 admits a neutral example. Use one part b−1, k parts 1, and k+1 further parts ≥2 totaling b+1−k (possible since 3k+3≥2k+2). There are l=2k+2 parts and exactly k unordered splits, each pairing b−1 with a single 1. Hence bH/(l−1)!=bk/((2k+1)2k)=1. The example (5,4,2,1) at b=6 is the first possible arity. ONE-23 completes the classification.

## ONE-22 | Finite pattern census

Run `python3 -B weights.py` for a Python combinatorial check of the coefficient formula (weights.txt). It enumerates integer partitions of 2b into at most b parts and counts balanced splits with one specified part on the left. For b=2 through 10 the neutral counts are 0,0,0,0,6,0,0,0,48. Signed probability coefficients sum to zero at each arity. The 729-string calculation in ONE-19 checks the formula independently at b=3.

## ONE-23 | Complete classification of neutral patterns

**At the first distinguishing order 2b in ONE-20, some sorted count pattern has zero change for V>0 if and only if b has at least two distinct prime divisors.** Neutrality here means identical probabilities between the specified laws. The prime-power direction is ONE-21.

Otherwise write b=uv with u,v>1 coprime. By the Chinese remainder theorem choose n equal to 0 modulo u and 1 modulo v in [0,b−1]. It is neither 0 nor 1. Replacing it by b+1−n if necessary gives 2≤n≤(b+1)/2 and

    k=n(n−1)/b is an integer, 1≤k<n.

Take a part b−1, k singleton parts and n−k additional parts ≥2 summing to b+1−k. They fit since b+1−k≥2(n−k). There are n+1≤b parts. The group containing b−1 must pair it with one singleton, giving precisely k unordered balanced splits, each of weight (n−2)!. Consequently bH=bk(n−2)!=n!, exactly neutral. This generalizes the first family in ONE-21. The classification concerns the coefficient and is realized with positive variance by ONE-09.

For b=12 take n=4, k=1. Counts 11,8,2,2,1 give a single split 11+1 versus 8+2+2. Its weight is 2 and 12·2=4!. The Python combinatorial check `python3 -B neutral.py` (neutral.txt) compares existence via the n condition to existence of a coprime nontrivial split for 2≤b≤1000, finding 806 arities. It explicitly enumerates balanced splits for every constructed example through b=25.

## ONE-24 | Read tomorrow's storage cost from today's differences

The observation model matters. Imagine a running device where injecting probe jumps is impractical. Given just the **exact distribution of the cyclic difference of two independent outputs** of an equiprobable triple walk, one can predict the value returned by SAMcalc 3.0.0 walk_scale after **every** future sequence of independent triples. A fixed shift and even reversal of the dial disappear in the difference law. This builds on THREE-01 and THREE-05 from this run. The following gives the reconstruction and the storage rule so it can be used independently.

For level j write q=3^j and m=3q. A jump triple first splits at h if its residues first become nonconstant modulo 3^(h+1), into r=2 or 3 classes. A level j is covered if some triple first splits there into three classes. Let A count splits through j, D sum their weights (r−1)3^h and S=2qA−D. Only uncovered levels need S.

Fold the measured difference law modulo m, giving coefficients of C(x). At a primitive mth root ζ,

    C(ζ) = product_rows |(ζ^u+ζ^v+ζ^w)/3|².

An active row vanishes precisely for coverage of j: three unit vectors sum to zero exactly at mutual angles 120°. For the remaining calculation use the valuation at π=ζ−1 in units v(π)=1. Here v(3)=2q. In detail the minimal polynomial Φ(x)=1+x^q+x^(2q) becomes Eisenstein after x=1+T, since modulo 3 it is T^(2q) and the constant is 3. The standard extension of the 3-adic valuation gives v(π)=1 with the stated normalization: π reduces to zero and all intermediate terms of the shifted equation have valuation strictly above that of 3. Consequently a rational linear combination of π^i, 0≤i<2q, has the minimum term valuation, since nonzero term valuations have distinct residues modulo 2q.

For a split at h≤j, factor out a monomial so the row numerator is a sum of three powers of ζ^(3^h). Modulo 3 the first nonzero degree around 1 in the variable x^(3^h) is one for a double split (the sum of the three exponents is nonzero mod 3) and two for a triple split (residues 0,1,2). Since (1+T)^(3^h)=1+T^(3^h) modulo 3, the first degree is (r−1)3^h in T. For uncovered j it is below 2q and gives the valuation. An inactive row has normalized modulus one. Conjugation preserves valuation. Therefore

    covered iff C(ζ)=0,     otherwise v(C(ζ)) = −2S.

No complex arithmetic is needed. Reduce C modulo Φ by subtracting the last q coefficients from both preceding blocks. Expand this remainder at 1 as sum a_i (x−1)^i. Read −2S as min_i(2q v₃(a_i)+i). If the remainder vanishes, report coverage. This also shows how a native multiplication result can carry a future storage forecast that is invisible to an entropy reading.

### Predicting arbitrary continuations

Union the coverage sets and add the S values on remaining uncovered levels, counting future rows directly. The code of walk_scale (02_samcalc_v3_0.py lines 3601–3623) strips covered levels from the top. If all are covered return a. To handle its small-D exception use the following recurrence from THREE-05.

Process uncovered levels from low to high. At the lowest j, the flag D<q is equivalent to S=2qj−(q−1). Indeed mandatory lower triple splits contribute j rows and weight q−1, and every extra active row increases S and makes D≥q. For successive uncovered levels i<j let p=3^i and f indicate D_i<p. Set

    L=ceil((S_i+(1−f)p)/(2p)),  d=2pL−S_i.

Then A_i=L+z and D_i=d+2pz with z≥0. If f=1 then z=0 and d<p. Otherwise p≤d<3p. Mandatory intervening triples contribute j−i−1 rows and weight q−3p. Hence D_j<q iff

    S_j = 2q(L+j−i−1) − (d+q−3p).

A positive z raises S by 2(q−p)z and takes D_j to at least q. Every extra split above i through j raises S and adds weight at least 3p. This establishes the induction. At the highest uncovered j return

    a−1−j + ceil((S+q)/(2q)) − [D<q].

Substituting S gives exactly the stripped engine formula A−max(0,floor((D−q)/(2q))) plus the upper levels. The passive calculation uses a full population law. Sampling a noisy histogram does not supply exact divisibilities.

## ONE-25 | Sharp lower bound on measurable collision energy

Let C_j be the probability two independent readings agree modulo q. Then G=C_{j+1}−C_j/3 equals 1/(3q) times the sum of C(ζ) over all primitive roots by summing roots of unity. It is zero on covered levels. Otherwise their product is a positive rational with denominator a power of 3, being a polynomial norm with only powers of 3 in the inputs. Its ordinary 3-adic valuation is −2S by the preceding calculation (2q factors, normalization 2q). Thus the product is at least 3^(−2S), and arithmetic-geometric mean gives

    G ≥ (2/3) 3^(−S/q).

At j=1 the three rows (0,t,2t) for t=1,2,4 attain equality, S=12 and G=2/243. The product is flat because the t's represent all units modulo 9 up to sign. Each numerator is (1−ζ^(3t))/(1−ζ^t) with norm 3³/3 by Φ(1)=3 for orders 3 and 9 and multiplicity three at order 3. Thus the norm has no additional factors. Three repetitions of (0,1,2) have the same storage profile but G=20/243. Their unequal energies show information retained beyond storage.

## ONE-26 | Fast exact extraction

Run `python3 -B passive.py` (passive.txt). The user-facing input to profile is a list of exact integer balls divided by 3^k and the exponent k. The demo obtains these from exact_walk and circulant_matvec. After compact_scale and removing any further common threes, translation by one need only be performed modulo three to locate the first nonzero coefficient. Pad with zeros to length 3q. At each ternary digit transform each triple (x,y,z) to (x+y+z,y+2z,z) modulo 3. Expanding (1+T)^i by ternary digits modulo 3 justifies this tensor product. If the common denominator after reduction is 3^s, possibly with signed s, and first surviving degree is t, return S=(2qs−t)/2. The translation stages across all levels cost O(N log N) small modular operations with O(N) working slots for N=3^a, separate from handling the input integers and creating the histogram. For seed 115, 80 walks at each depth 1 through 6 matched direct split tallies, and all energy inequalities passed (480 walks).

## ONE-27 | Twins invisible at every coincidence order

On nine sites compare histories U=[(0,0,2),(0,1,5)] and V=[(0,0,3),(0,1,2)]. Their output counts out of nine are

    U  2 2 1 1 0 2 0 1 0
    V  2 2 2 1 1 1 0 0 0.

At each parent modulo three the three counts are a permutation of 2,1,0. Thus **all** nested equality laws agree, by a fixed tree relabeling. Nevertheless the autocorrelation at lag one is 7/81 versus 12/81. At the top S=9 versus 7. Both initially use two fractional trits. Every single appended row gives the same scale for the two histories: a complete top split gives two and all other rows give three for an active row or two for an inactive one, since D starts at 3 or 5 and the largest noncovering addition is 3. Appending (0,0,3) then (0,1,2) gives **four versus three** as D reaches 8 versus 10, crossing the threshold 9 only in V. This is a minimal probe length for this pair.

The search `python3 -B collide.py` (collide.txt) uses circular gap representatives up to translation and reflection of individual triples. It found equal energy profiles with unequal S at depths two and three with two rows. On 27 sites [(0,0,2),(0,5,13)] and V give G=(0,2/27,10/81), S=(covered,9,33) and (covered,7,31). Run `python3 -B twins.py` (twins.txt) for the nine-site engine transcript including the initially unsuccessful single probes.

## ONE-28 | End-to-end continuation check

Run `python3 -B forecast.py` (forecast.txt). The hidden history is used to generate its difference law and independently to call walk_scale for comparison. The predictor itself receives only the extracted S list with None for coverage plus the future rows. Across 50 histories per depth and 30 continuations per history at depths 1 through 6, all 9,000 answers matched. Seed 11524. The predictor implements the flag recurrence in ONE-24.

## ONE-29 | Linear modular work by keeping one block

The full ternary transform in ONE-26 computes far more than its first nonzero term. For a nonzero polynomial modulo three of length 3q write it X(x)+x^q Y(x)+x^(2q) Z(x) with each block length q. Substitute x=1+T. As q is a power of three the three consecutive blocks of the translated polynomial are the translations of

    X+Y+Z,    Y+2Z,    Z.

Translation preserves nonzeroness and degrees are below q. Select the first nonzero block **before** translation, add its offset 0,q or 2q and recurse on this block only. The scanned lengths form a geometric series. Across all folded levels this takes O(N) operations modulo three, after extracting the common powers of three. Integer folding, storage of large inputs and common-power removal are separate costs. No full transform is needed.

Run `python3 -B linear.py` (linear.txt). Independent Python extraction matches direct binomial translation on all 26 nonzero coefficient vectors of length three and all 19,682 of length nine over F₃. It matches direct split tallies for 350 additional SAMcalc walks through 2,187 sites with seed 24115. This specialized first-degree operation has no named SAMcalc or native menu entry. It consumes the integer differences from SAMcalc and supplies the same forecast inputs.

## ONE-30 | A hidden trit in three sites

How much does it cost to learn an exact passive forecast from random observations? The following pair shows the distinction between exact arithmetic and measurement.

For q=3^j≥3 and m=3q use q centered triples (−t,0,t), one for each unit t modulo m up to sign. Append an inert triple in device U and (0,q,2q) in V. Only three of the m output probabilities change:

    site                    0       q       2q
    U−V in units 3^(−q)    −2       1        1
    difference law U−V
         in units 3^(−2q)   6      −3       −3.

Here difference law means independent copies from the same device. The initial walk_scale answers are q and q−1. Indeed at top D=2q,A=q before the final step. In V the top is stripped. For q≥9 the next level has floor((2q−q/3)/(2q/3))=2 and cost q−2 before paying for the strip. At q=3 both levels are covered.

For the table evaluate at primitive mth roots. The unnormalized product has the same real value at each since units permute the rows up to sign. Its square equals the product over all units of ζ^(−t)(1−ζ^(3t))/(1−ζ^t), equal to 3³/3=9 by the cyclotomic products at one. Exactly q/3 of the positive representatives up to m/2 are above q and give negative factors, so the product is −3. The final triple in V kills just these frequencies. The sum of primitive characters at x is 3q times the indicator of 3q dividing x minus q times the indicator of q dividing x. Fourier inversion gives the first line. Squaring the Fourier magnitudes gives the second.

Run `python3 -B rare.py` (rare.txt). At q=3,9,27,81,243 the exact outputs match the three-site differences. For q=9 the raw total variation is 2/19683. For isolated differences it is 2/129140163. The displayed scaled chi-square is χ²(U||V) times 9^k/(18q t²) with (k,t)=(q,1) or (2q,3), respectively. Exact fractions are used before display.

## ONE-31 | Sharp exponential rates for passive learning

Suppose a known upper bound n on the number of independent equiprobable jump triples and a known cyclic power-of-three size, arbitrary across instances. The task is to recover the whole continuation forecast with error at most 1/3 from iid observations. Either observe raw outputs, or only one cyclic difference per fresh independent pair, discarding both endpoints. The worst-case sample costs as n grows are respectively

    9^(n+o(n))     and     81^(n+o(n)).

The same exponential rates hold even for the task of returning the current scale alone. This is statistical cost without runtime restrictions. Differences formed from retained raw data need not be independent and are outside the second model.

**Upper bound.** Every raw probability lies on a grid of mesh 3^(−n) and each difference probability on 3^(−2n). For K observations the expected squared Euclidean error of the empirical probability vector is (1−sum p_i²)/K≤1/K. With K at least 12 times the inverse squared mesh, Markov gives probability at most 1/3 that any entry errs by half a mesh or more. Round to the nearest grid, form exact differences if necessary and apply ONE-24. This argument is independent of the number of sites.

**Lower bound.** Take q a power of three between sqrt(n)/3 and sqrt(n), and repeat the q-row block of ONE-30 R=floor((n−1)/q) times before the last distinguishing step. Pad with inert rows to length n. The primitive Fourier magnitudes in U are d=3^(−(q−1)R)=3^(−n+O(sqrt n)). In V they vanish. Lower-order nonconstant frequencies coincide. At order 3 they vanish and at order 3s≥9 dividing 3q they have magnitude 3^(−(s−1)Rq/s), by reducing the unit representatives to q/s copies of the corresponding smaller block. Hence all probabilities of V are at least 1/(2m) eventually, by Fourier inversion since m times the maximum nonconstant magnitude tends to zero. This holds also for its difference law.

Current scales differ: for large q, U costs Rq−floor(R−1/2)=Rq−R+1, while V costs 1+Rq−floor(3R−1/2)=Rq−3R+2. Parseval gives squared Euclidean separation (2/3)d² for raw and (2/3)d⁴ for differences. Dividing by V probabilities bounds single-observation chi-square by 2m times these quantities. Since one plus chi-square multiplies for independent samples, fewer than a small constant times 1/(m d²) or 1/(m d⁴) observations respectively keep total variation below 1/3. This yields the rates. The asymptotics concern worst-case triple lists. They do not require exponentially many samples for every selector.

## ONE-32 | A way around the sampling barrier

Suppose the device can replay one switch. Choose one of n known slots uniformly and independently per trial, hiding its index. Run synchronized copies sharing every jump except that one slot, where each copy independently chooses one of the three entries uniformly. Report only cyclic outputs relative to the first copy. A common unknown offset cancels. The observation protocol is different from passive sampling.

**Two copies cannot suffice.** On three sites take two (0,1,2) rows and an inert row versus three (0,0,1) rows. The pair differences both have counts (15,6,6) out of 27. Their current scales are 1 and 2. Extra inert rows on both sides preserve equality. Even unlimited anonymous pair trials cannot separate them.

**Three copies suffice.** The two relative values x,y identify a translated row whenever 0,x,y are distinct. Only a three-distinct row can produce this observation. Its translation class has known response table from the 27 ordered selections. The multiplicity of that class is the ratio of the observed count in units 1/(27n) to the single-row count for any such identifying outcome. Subtract that many copies of the entire table, including repeated-value observations. Remaining nonconstant rows have two distinct values. The first two copies differ on exactly 12 of their 27 outcomes, and the first differing ternary digit identifies h. Dividing these counts by 12 gives the remaining double splits. Thus all first-split counts and every forecast are determined. See `python3 -B replay.py` (replay.txt), including 600 matching forecasts and direct split profiles across 3 through 729 sites.

## ONE-33 | What went wrong before subtraction

In the first attempt (leak.py, leak.txt), grouping observed triples by first split alone passed 100 three-site cases then failed on nine sites. For (0,1,3) the entries 0,3 coincide modulo three. Six ordered trials use both of them and omit 1. These falsely place the split one level too high.

### ONE-33B | Constant weights still overcount

A second trial (rawweights.py, rawweights.txt) canceled the leakage but assigned constant weight two to every three-distinct observation. It returned 24 instead of 18 for the true double split of (0,1,3), and both 18 double and 12 triple for (0,1,2). The arity of the first split must enter the weight.

## ONE-34 | Two counters per level

No table of all relative pairs is required. For each trial start with zero vector W indexed by (level,arity). Use only the equality partitions of the three copies modulo successive powers of three.

- All identical: zero.
- Exactly two distinct final values: add one to (h,2) where they first differ.
- Three distinct final values first separating three ways at h: add three to (h,3) and subtract three from (h,2).
- Three distinct final values first separating two ways at h: add one to (h,2) and subtract one from (l,2) where the remaining tied pair separates later.

For a two-value row, 18 of 27 trials see both. For a three-value row each unordered pair alone appears six times and all three appear six times. A three-way first split therefore gives 18 ordinary double counts canceled by −18 and 18 triple counts. For a two-way first split the two early pairs give 12, the late pair 6, and the all-distinct trials add 6 early and subtract 6 late. Thus each active row contributes 18 to its true counter alone per 27 trials. This holds under arbitrary permutations preserving the nested partitions of the **outputs**, since a common translation also preserves them. Run `python3 -B counters.py` (counters.txt). Exhaustion of all anchored ordered triples (0,x,y) for sizes 3,9,27,81 covers 7,380 representatives including repeated entries.

## ONE-35 | Sharp anonymous replay cost

For T independent trials estimate the vector of row counts by (3n/2) times the mean W. It is unbiased. The largest conditional second moment E||W||² is (18+6·18)/27=14/3 at a three-way split. The expected squared Euclidean error is at most 21n²/(2T). Hence T≥126n² makes the probability of any entry differing by at least 1/2 at most 1/3. Round to recover counts and use ONE-24. The bound has no site-count multiplier.

Conversely take n slots on three sites with k double rows (0,0,1) and the rest inert. For k≥1 the current scale is floor(k/2)+1. Compare an odd k near n/2 with k+1. Even revealing the selected row's type each time gives iid Bernoulli probabilities k/n versus (k+1)/n. Relative readings are generated from that type. Their single-trial chi-square divergence is O(1/n²). Thus Ω(n²) trials are necessary at error 1/3, even with any number of synchronized copies per anonymous trial. Together the sharp order is Θ(n²), versus the passive exponential rates.

## ONE-36 | If the slot name survives

Suppose each trial reveals the chosen uniform slot and one relative difference of two synchronized copies. For each slot retain the lowest first-difference position seen. This eventually finds h, but double and triple arity must also be distinguished. At the true h, the probability that a pair differs modulo 3^(h+1) is 4/9 for a double and 2/3 for a triple. It is zero at lower levels. Use the first observed level and compare its empirical fraction with 5/9. A slot with no observed differences is called inert. With L samples of a slot, failure is bounded by 2 exp(−2L/81) via Hoeffding on the true-level proportion: within 1/9 of its mean the level is observed and arity correct. Inert slots are always correct. For T uniform independent selections, averaging over the binomial L and summing over slots bounds total failure by 2n exp(−(1−exp(−2/81))T/n). Thus O(n log n) trials suffice without knowing the number of levels in advance for the bound.

For necessity give each slot independently a fair choice between inert and (0,0,1) on three sites. Even if the type of every visited slot is revealed, the unvisited count U at T=floor(n log(n)/2) has expectation n(1−1/n)^T growing like sqrt n and variance at most its mean by nonpositive pair covariances. Thus U diverges in probability. Conditional on visited slots, the total active count is a fixed number plus Binomial(U,1/2). Each scale has at most two preimages in the count, so the best conditional success is at most twice the largest binomial mass, tending to zero by the central binomial estimate. The sharp order is Θ(n log n). This bound also applies to any number of copies when the chosen slot is named but still uniformly random.

## ONE-37 | If every switch can be set

A programmed query selects one entry of each row and reports the sum modulo 3^a plus a fixed unknown offset. The minimum worst-case number of deterministic queries for exact current scale, or for all future scales, is **2n+1** for n,a≥1. Read the all-zero setting once, then change each slot in turn to its other two settings. Subtract the baseline to obtain all rows up to translation. Translations preserve every scale. Run `python3 -B program.py` (program.txt) for 200 reconstructions through 81 levels, without building any site table.

For necessity restrict all values to the order-three subgroup. Relative to the zero choice in each row the unknowns are two ternary entries per row plus a ternary offset. Follow the all-zero-answer path of any adaptive algorithm. Each query is a homogeneous equation over F₃, so at most 2n queries leave a nonzero solution. With at least one query the offset alone cannot be this solution. Some row is active and the sum distribution has at least two support points, since one can vary that row while fixing the others. The current scale is positive, whereas the all-zero device costs zero. With no query the same ambiguity is immediate.

## ONE-38 | Randomized programming still takes linear work

For bounded error 1/3 even a randomized adaptive program needs Ω(n) scalar queries. On three sites take independent uniform x_j in F₃ and rows (0,0,x_j). For k nonzero entries the scale is floor(k/2)+1 when k>0. Its parity predicts

    g(x)= (−1)^floor(k/2) = Re((1−i)i^k)

exactly after handling the zero scale separately. Under uniform inputs each Fourier coefficient of i^k factors into n coefficients of the one-coordinate function (1,i,i), of magnitudes sqrt(5)/3 or sqrt(2)/3. Every coefficient of g therefore has magnitude at most sqrt(2)(sqrt(5)/3)^n. Each leaf of a deterministic depth-d program is an affine subspace or empty because fixing the transcript fixes the linear queries. An affine subspace indicator has Fourier coefficient absolute sum one by averaging its annihilator characters. The absolute correlation with g of a ±1 decision on at most 3^d leaves is consequently at most 3^d sqrt(2)(sqrt(5)/3)^n. Averaging over random seeds preserves the bound. Success ≥2/3 requires correlation ≥1/3, so d≥n log₃(3/sqrt(5))−log₃(3 sqrt(2)). ONE-37 supplies the upper bound. This argument concerns query count with one modular output per setting.

## ONE-39 | A reproducible calibration

Run `python3 -B demo.py`. This offline simulation uses 12 switches on 6,561 sites and 18,144 anonymous synchronized trials, seed 11539. Since the other eleven jumps cancel, sampling only the selected jump gives exactly the relative readings. The frequency table in sensor.json has 129 distinct relative pairs. The decoder takes only that table, n and m. Using the ONE-34 counters it recovered the split counts of all eleven active rows, leaving one inert. For example the estimate at level 7 for double splits is −0.0169 before rounding to zero. Signed noise can go below zero.

Construct a substitute list with (0,3^h,3^h) for every double split and (0,3^h,2·3^h) for every triple split. The original and substitute give the same scale **11**. Adding nine copies of (0,0,1) gives **20**, while adding a single complete triple at each of levels 2,5,6 brings the scale down to **8** and makes the distribution uniform. See demo.txt. This example illustrates how adding randomness can reduce the exact storage needed. The script checks one realized calibration, and ONE-35 supplies its probability guarantee.

## ONE-40 | Design the smallest repair under erasures

Suppose we can install additional independent uniform triple switches. Any r switches, original or new, may fail by disappearing or sticking at a fixed setting. A stuck switch only translates the output. Find the fewest additions ensuring final scale ≤K under every set of at most r failures, including no failures. Here is an exact design algorithm. It needs only first-split counts, available from synchronized replay.

Call a triple splitting three ways first at j a cover of j. With all installed rows present let s be the highest level with no cover, or −1 for full coverage. After erasures, the highest uncovered level can be any j≥max(s,0) with at most r covers, by deleting exactly the covers of j. There is also the no-erasure fully covered case costing a when s=−1. For exposed level j, the **largest** possible cost is

    E_j = a−1−j + walk_scale(3^(j+1), all rows except covers of j).

Higher splits are inactive on this modulus. The top is uncovered, so adding a remaining active row increments A by one and D by at most q. The subtracted clipped floor in ONE-24 increases by at most one. Therefore further deletions can never raise the exposed cost, and the bound is attained.

Enumerate s from −1 through a−1, rejecting −1 if K<a and rejecting any s≥0 already covered by an original row. Extra double splits and additions below s can only raise exposed costs and are unnecessary. For s≥0 first check E_s≤K. Proceed **upward** from s+1. At j compute E_j with original rows and the lower additions already made. If E_j≤K require at least one cover there. If E_j>K require at least r+1. Supply just the deficit. The resulting additions are componentwise minimal for this s by induction: every competing design has at least as many lower additions, cannot decrease E_j, and must therefore meet the same minimum. Take the cheapest feasible s, or report impossibility. The same induction allows nonnegative costs per level. If only new switches may fail, an original cover is permanent. For a budget B in this variant, one can simply compare covering the first t highest originally uncovered levels with r+1 copies each for 0≤t≤floor(B/(r+1)), stopping when all are covered. Indeed the first level with at most r additions can always be exposed, and any additions there or below cannot improve that exposed cost.

## ONE-41 | Design checks

Run `python3 -B design.py` (design.txt). On 27 sites take six copies of (0,0,1) and one (0,9,18). To survive one arbitrary failure with K=6 the smallest repair adds two (0,3,6) and one (0,9,18). K=5 requires five additions and achieves K=3. K=2 is impossible. The script compares the algorithm to direct minimization over every multiset of split types within the tested budget and every erasure subset. At a=2 it tests original sizes 0–4 and budgets through 3, at a=3 sizes 0–3 and budgets through 2. Erasure allowances 0–2 and caps from zero through original size plus depth give 1,302 and 1,656 comparisons respectively. Returned plans are also checked for feasibility by enumeration. No physically measured failure distribution is assumed.

## ONE-42 | Two sweeps replace the repair search

There is a dominant stop in ONE-40. Choose the **highest** originally uncovered j with original E_j≤K. If none exists, full coverage is the only possible design, feasible exactly when K≥a. To see dominance, any smaller feasible stop must cover this j. Delete all additions through j from such a design. Now the worst exposure at j meets the cap by construction. Higher exposed costs only decrease and no lower level can be exposed. Conversely a higher originally uncovered stop with original E_j>K cannot become feasible by adding lower rows. This establishes the rule even with nonnegative level costs.

One upward pass computes the highest eligible stop. A second takes the forced deficits upward. At each level add the double rows to A,D before inspecting E_j and the triple rows afterward. Thus the compressed computation needs O(a) integer operations excluding operand bit costs and materializing individual switches. Run `python3 -B direct.py` (direct.txt). It agreed on feasibility and optimum count with ONE-40 in 400 seeded instances (depths 1,3,9,16,32). For counts (10^100,0),(0,0),(0,1), cap three and 10^100 allowed failures the answer in level order is 10^100+1,10^100+1,10^100.

## ONE-43 | Exact storage probabilities when switches fail independently

Now give each active row an independent rational retention probability. For each level separately form the generating polynomial for the number of surviving double rows and the one for surviving triple rows. A row retained with probability u/v supplies integer coefficients [v−u,u] before dividing by v. SAMcalc convolve multiplies these factors. Keep all calculations in integer weights until the final division.

Before level j the needed state is only (A,d), the lower active count and floor(D/3^j). Add the current surviving doubles x, yielding (A+x,d+x). If no triple survives here and every higher level has at least one surviving triple, the scale is

    a−1−j + A+x − max(0,floor((d+x−1)/2)).

Accumulate its weight using the zero coefficient of the current triple polynomial and the precomputed suffix weight of covered higher levels including arbitrary higher doubles. Separately, to continue the sweep regardless of exposure, include y surviving triples with their weights and pass

    (A+x+y, floor((d+x+2y)/3)).

Discarding the lower fractional remainder is exact because taking an integer quotient after flooring gives the same result. The all-covered case contributes scale a. Each survival set is counted once by its highest hole or full coverage. With n rows, A≤n and d≤2n, giving polynomial state size. The returned probability concerns storage for the surviving device, conditional on which switches are retained, with the jump choices averaged inside that device.

## ONE-44 | Reliability examples

Run `python3 -B reliability.py` (reliability.txt). On 120 seeded cases with up to eleven rows, the distribution matched direct subset enumeration and walk_scale. With six double rows at level zero and r+1 complete rows at both higher levels of a 27-site device, all retained independently with probability 9/10, the probability of exceeding six trits is 0.09565938, 0.0133923132 and 0.001477937421 for r=0,1,2. The largest possible scale with positive probability nevertheless rises from 7 to 8 to 9. More redundancy can make rare losses more expensive.

A second case has two doubles at retention 2/3 and three triples at retention 3/4 per level for 81 levels. The sweep peaks at 1,600 states after folding, with 405 rows on 3^81 sites. Predicted mean fractional scale is approximately 170.52951732, with positive mass from the minimum zero to the maximum 400. The log includes the exact mass at 81. No site table or enumeration of 2^405 outcomes is used in this case.

## ONE-45 | A likely uniform device with unbounded mean overhead

Put b complete triples at each of a levels, all retained independently with fixed probability 0<p<1. Let f=(1−p)^b denote the probability of a hole at a level and K the final fractional scale. Uniformity is equivalent to no holes by ONE-24. Its probability is (1−f)^a. Suppose a and b grow and af tends to zero. For **every fixed real r>0**,

    E |K/a−1|^r  ~  (p b)^r a f / (r+1).

Thus af→0 suffices for uniformity with probability tending to one. For vanishing mean absolute overhead one needs abf→0 in this regime. Choosing b=ceil((log a + (log log a)/2)/(−log(1−p))) makes uniformity approach certainty while E[K/a] diverges. The ceiling changes the asymptotic size by a bounded factor.

For the derivation let J be the highest missing level. Its probability at j is f(1−f)^(a−1−j), uniformly asymptotic to f. Given J=j, the surviving lower count A is Binomial(bj,p). The stripped formula gives

    K−a = A−j−1−R,   0≤R≤floor(b/2),

since D≤b(3^j−1). Uniformly over j, (K−a)/(ab) differs from pj/a by a quantity tending to zero in mean square: use Var(A)≤ab, (j+1)/(ab)≤1/b and the bound on R. The variables are uniformly bounded, so the same comparison of absolute rth moments follows by uniform continuity. Summing the conditional moments and using the Riemann sum for x^r on [0,1] yields the formula. With no hole the deviation is zero. The negative part of K/a−1 is at most one on the rare event, giving the stated signed-mean conclusion as well.

## ONE-46 | Finite costs without asymptotic rounding

Let H=1−(1−f)^a and set J=0 when there is no hole. Then E J=a−H/f by summing tail probabilities. The exact conditional identity above bounds E[K/a]−1 between

    ((pb−1)E J − (1+floor(b/2))H)/a
    and ((pb−1)E J − H)/a.

Run `python3 -B holes.py` (holes.txt). The calculation uses SAMcalc integer powers and rational ratios before decimal display. At a=65536, p=1/2, b=20 the chance of any hole is about 0.060587, yet expected relative excess is between 0.27546 and 0.27548. At b=24 the chance is about 0.003899 and mean excess is between 0.02145 and 0.02146. Columns give a,b,H,lower,upper and the r=1 asymptotic expression for comparison.

## ONE-47 | Exact mean with a single carry distribution

For b_j complete switches at each level j and common retention p, retaining the joint (A,d) law is unnecessary if only the mean is wanted. Let U be the mean scale of the preceding levels, m their installed count and d the incoming carry of ONE-43. At a new level with b switches the updated mean is exactly

    (1−f)(U+1) + f (pm − E[max(0,floor((d−1)/2))]),     f=(1−p)^b.

Coverage pays one plus the lower scale by the stripping rule. When absent, the cost is the surviving lower count minus the indicated carry saving, so linearity suffices even though count and carry correlate. Update d by convolving its law with the distribution of twice a Binomial(b,p) variable then grouping consecutive triples. If every b≤L, the carry stays ≤L by induction. Thus only O(L) slots are needed for this distribution. Integer sizes can grow with m.

For p=1/2, `python3 -B taper.py` uses signed-capable packed convolve on integer weights, keeping the denominator 2^m implicit. Three cases including missing banks match the full distribution method (taper.txt).

## ONE-48 | Where to put spare switches

Equal budgets can serve different objectives. Take depth a, fixed retention p, failure probability r=1−p, c=−log r and integer banks b_j of complete switches only. Let the total budget be at most aB, with

    B = log(a log a)/c + O(1),   a→∞.

Require probability of uniform output at least a fixed η in (0,1). Among such designs the minimum expected fractional excess E[K/a]−1 is

    (p/c) · a log(a) · r^L · (1+z²/r)/2  + o(1),
    L = ceil(B+r/(1−r)),       z = (L−B)(1−r).

The integer rounding is significant. Take x=j/a. A leading-order optimal layout uses L switches on z<x≤1, L−1 on rz<x≤z, then L−2 on r²z<x≤rz, and so forth. For a finite construction truncate x below 1/log a to that value and adjust the mean budget slightly downward as described below. Higher levels deserve more protection because losing one exposes more of the lower banks.

### Derivation

Write f_j=r^(b_j), S_j=sum_{i<j} b_i and H_j the event that j is the highest hole. Uniformity gives product(1−f_i)≥η, hence sum f_i≤C=−log η. Jensen yields S_j≥j log(j/C)/c for j>0. Given H_j, the expected lower active count is pS_j and the expected saving R in ONE-45 is at most p sum_{i<j} b_i 3^(i−j) ≤ pS_j/3. Thus the conditional excess in trits is at least 2pS_j/3−j−1. Since an equal allocation with bounded rounding has bounded expected relative excess by the same highest-hole sum, restrict minimization to bounded-excess sequences.

Let m=ceil(a/sqrt(log a)). For j≥m the preceding bound is at least a positive constant times j log a. As Pr(H_j)≥η f_j and the entire negative contribution is at worst −a, we have sum_{j≥m} j f_j=O(a/log a), hence sum_{j≥m} f_j=o(1). Thus Pr(H_j)=(1+o(1))f_j there uniformly. Sharpen the lower count estimate by retaining only rows below j−floor(sqrt j). Each pays at least 1−3^(−floor(sqrt j)) in expected active-minus-saving units before multiplication by p, since the clipped saving never exceeds D/(2·3^j). Applying Jensen to that prefix shows conditional expected excess at least (p/c−o(1)) j log a uniformly on this range. For j<m the negative contribution to expected relative excess is at most (m+1)/a since A−R≥0. Therefore it remains to minimize the lower bound

    (p/c−o(1)) log(a) sum_{j≥m} (j/a) r^(b_j) − o(1).

The omitted prefix cannot release a significant budget: S_m≥m log(m/C)/c=mB−o(a). So the high range has mean budget at most B+o(1).

For x∈(0,1] the stated staircase b*(x) minimizes x r^b + λ b over integers b, with λ=(1−r) z r^(L−1), by comparing successive increments. Here r≤z<1, with either endpoint convention at ties. Its integral mean is L−sum_{k≥0} z r^k=B. Integration of x r^b over the bands gives r^L(1+z²/r)/2. To apply this supporting inequality on the discrete high range, subtract L from every b and divide the objective by r^L. The normalized multiplier is bounded. The staircase offset has magnitude O(1+|log x|), so omitting [0,m/a] contributes o(1) to its normalized mean. The normalized weighted term is bounded and the O(log log a) bands above m/a have total Riemann-sum error o(1). The actual mean budget bound then gives the claimed lower bound, as a log(a) r^L stays bounded.

For attainment use the staircase with B replaced by B−1/sqrt(log a), clamping x below 1/log a. Clamping changes its mean by O(1/log a) by the geometric band lengths, and grid rounding adds O(log log a/a), so it fits. The formula for the integral is continuous across jumps in L (z=r and z=1 give matching values after the factor r), hence the change after normalization is o(1). The clamped layout has sum f_j=O(log log a/log a)=o(1) by summing the bands, so it eventually meets any fixed η<1. Conditional expected excess is at most pLj up to replacing L by the new top height, and that height is asymptotic to log a/c. The weighted Riemann sum now gives the matching upper bound.

## ONE-49 | Finite allocation tradeoff

The executable finite variant in taper.py uses p=1/2 and assigns aB switches one at a time to the largest current value of max(j,floor(a/B),1)·2^(−b_j). Each addition halves this value. The greedy choice is exact for the sum of these weighted failure probabilities because marginal improvements in each bank decrease. This implements a clamped approximation to ONE-48. Finite expected cost itself is evaluated exactly by ONE-47. Equal banks maximize uniformity probability at fixed divisible budget since log(1−r^b) is concave for b>0.

| Depth | Mean bank size | Mean excess equal | Mean excess weighted | Uniform probability equal | Uniform probability weighted |
|---:|---:|---:|---:|---:|---:|
|16|6|0.1980|0.1128|0.7773|0.7102|
|64|9|0.2028|0.1361|0.8824|0.8442|
|256|11|0.2677|0.1884|0.8825|0.8436|
|1024|13|0.3292|0.2374|0.8825|0.8440|

These are rounded displays from taper.txt. The weighted layout spends the same number of switches and buys lower mean excess at the cost of a lower probability of perfect uniformity. ONE-50–51 give a finite optimization method for the exact mean under a probability floor.

## ONE-50 | A finite sorting theorem

For a fixed multiset of complete-switch bank sizes, place the smallest bank at the lowest level and sort upward. Under **any exchangeable survival law** for the individual switches this minimizes the probability of exceeding every scale cap simultaneously among permutations. It preserves the probability of uniformity. In particular independent equal retention and a uniformly selected fixed number of survivors both qualify.

First compare surviving counts u>v at consecutive levels h,h+1. Moving u above v never raises the scale. If a higher hole exists, the exposed active count stays constant and D increases. If no higher hole exists and v>0 both levels strip. For v=0 let A be the lower active count and d=floor(D_lower/3^h). Ignoring identical higher strips, the old and new costs are

    A+u−max(0,floor((d+2u−3)/6)),
    A+1−max(0,floor((d−1)/2)).

The former is at least the latter. At u=1 compare the two clipped floors directly and increasing u cannot lower the first expression. This handles every surviving count configuration.

For installed sizes X>Y condition on survival outside the two banks and the unordered pair of survivor counts u>v. Under exchangeability the relative weights of the assignments are binomial(X,u)binomial(Y,v) and binomial(X,v)binomial(Y,u). The first is at least the second by the increasing ratio binomial(X,t)/binomial(Y,t) on their common support, with impossible assignments assigned zero. Moving X higher thus puts more probability on the lower-cost outcome. Repeated adjacent swaps give the assertion.

## ONE-51 | Finite optimal layouts

To impose a positive uniformity floor with fixed total size it now suffices to enumerate nondecreasing positive integer partitions of the budget into a parts. Run `python3 -B sortedbanks.py` (sortedbanks.txt). At equal independent retention 1/2 it computes the exact mean and uniformity frontier using ONE-47. It also checks 7,680 adjacent inversions using walk_scale for all six-level surviving counts from zero to three.

For 24 switches in six levels there are 199 sorted layouts. With uniformity required at least 1/2, the minimum mean is 11996479/2097152 at (2,3,3,4,5,7), uniform probability 8681085/16777216. For 32 switches in eight levels, 919 sorted layouts give minimum 35358050037/4294967296 at (3,3,3,3,4,5,5,6) with probability 2180456145/4294967296. Each table lists successive improvements in uniformity when sorted by exact mean, so other floors can be read directly.

## ONE-52 | A single scalar instead of a histogram

This returns to the original question about what survives a carry. On nine sites take two independent uniform jumps, the first from (0,4,8), the second from (0,3,6). Evaluate at 3. In Puck the following are scalar expressions.

```
(1+3^4+3^8)*(1+3^3+3^6)/9841
(1+3^4+3^7)*(1+3^3+3^6)/9841
```

The first quotient is exactly 511, the second 174 with remainder 5299 before division. The first selector is uniform, the second misses three sites. For a no-wrap example (0,1,2),(0,3,6) give 13·757=9841 while (0,0,1),(0,3,6) give 5·757=3785. The guide supports these Puck inputs.

```
trits 9841
trits 3785
```

SAMcalc format_trits returns `+++++++++` and `+--+--+--`. These are engine observations from scalar.txt. Puck itself was not run.

For m=3^a, n≥a switches and c=3^(n−a), choose any integer B>c. Compute P as the product of the row sums B^u+B^v+B^w, with exponents taken modulo m. Put R=(B^m−1)/(B−1). Uniformity is equivalent to

    P ≡ cR  modulo B^m−1.

At n=a and B=3 this reduces to divisibility by R because P is odd and R is odd. At B=2 it is simply divisibility by 2^m−1. These are exact integer tests. If using displayed decimals, check the candidate quotient by subtracting its exact multiple.

To derive the criterion, group the expanded product by exponent modulo m, giving nonnegative integer site counts of known total 3^n. Whenever one count reaches B, replace B units there by one unit at its successor with wraparound. Each carry preserves the residue while reducing total mass by B−1. It terminates at a nonzero digit vector in [0,B−1]^m. That vector is unique because it represents an integer between 1 and B^m−1 inclusive. The target vector of c's is already reduced and uses the entire known mass, so matching it permits **no carries**. In particular the input coefficients may be arbitrarily far above the base. Only the target must fit. The same reasoning tests any specified fitting histogram and detects whether any site reached B from the mass deficit alone.

Run `python3 -B scalar.py`. balanced_product, balanced_sum, format_trits and exact_walk compare the criterion with direct counts on every multiset of translated triples with first entry zero and remaining entries ordered, at (m,n)=(3,2),(9,2),(9,3). The 21, 1,035 and 16,215 cases respectively use bases 2,3,c+1. The scalar may be large. This is an exact representation, with no claimed speed advantage.

## ONE-53 | Exactly when a carry can be undone

Take any positive total T and m≥3 bins with nonnegative integer counts. From their residue modulo B^m−1 at integer base B≥2 form the unique positive representative's m digits y as above. Write k=(T−sum y)/(B−1). A compatible count vector exists iff k is a nonnegative integer. A compatible vector is unique precisely in these cases:

- k=0.
- k=1 and y has only one occupied site.
- k=2 and y consists of a single unit.

Indeed the inverse of a carry moves one unit to B copies at its predecessor. Such a move is always possible on a positive vector, and every compatible vector is obtainable by exactly k inverse moves, reversing its reduction. As soon as at least two sites are occupied there are distinct choices for a final inverse move. One can also maintain at least two occupied sites indefinitely: choose a site of multiplicity ≥2 if present. Otherwise, if exactly two singletons are present choose one whose predecessor is unoccupied, possible on a cycle of length ≥3. With three or more singletons any move suffices. Starting from one site with multiple units the first move is forced and creates two sites. Starting from a single unit the first two moves are forced and then create two sites. This gives both directions.

Consequently B=c+1 is the smallest universal base for identifying uniform positive count c against arbitrary equal-mass histograms. For B≤c the uniform vector allows a carry at one site followed by an inverse carry from a different site than its destination, giving a different vector with the same mass and residue. Competitors in this minimality statement need not come from triple walks. Run `python3 -B fibers.py` for the independent enumeration (fibers.txt) of all positive totals through 13, 3–6 sites and bases 2–4. The last two columns count singleton and multiple fibers.

## ONE-54 | Test a partial reconstruction without enumerating completions

Given total T and cyclic base-B residue C, prescribe any consecutive block of bins and ask if some nonnegative histogram realizes them. Rotate the unknown complement to positions 0,…,r−1 with r≥1, multiplying the residue by the corresponding power of B modulo M=B^m−1. Subtract the fixed part's mass and value, giving remaining total L and residue U. Reject L<0. Set

    S=L+((U−L) mod M),   H=B^(r−1).

A completion exists exactly when S≡L mod (B−1) and floor(S/H)+digitSum_B(S mod H)≤L. Indeed use unit denominations 1,B,…,H. The minimal number for an exact sum is obtained by carrying all but the highest position. Inverse carries allow every count from this minimum through S in steps of B−1, and S is the smallest candidate at least L. Increasing S by M increases the minimum: the top quotient rises by at least B^(m−r+1)−1, and the lower digits lose at most one in sum when subtracting one modulo H. Thus later candidates cannot rescue a failure.

Use batched inverse moves from the top to construct one completion. To maximize the highest free bin, test a proposed lower bound t by subtracting t units of mass and tH of value, leaving that bin free. Binary search then fix that maximum and continue. This constructs the lexicographically largest solution high-first. In partial.txt, `python3 -B partial.py` checks 891, 5,728 and 6,175 proposed-block cases including repeated empty proposals at (m,B)=(3,2),(4,3),(5,2), respectively, across totals 1–8 and every realized residue. It compares the lexicographic solution with enumeration and demonstrates a 12-site completion at T=10^100 with code generated by balanced_polynomial.

## ONE-55 | Count every compatible histogram with cyclic convolution

Set R=(B^m−1)/(B−1) and w_j=(B^j−1)/(B−1). Given T an admissible cyclic code is equivalently the normalized residue D=(C−T)/(B−1) modulo R. It equals sum w_j x_j for counts x_j modulo R. The task now counts **histograms**, each once, irrespective of the number of samples that realize a histogram.

In `python3 -B ambiguity.py` represent each count in binary. At bit h group subsets of the allowed bins by size s and residue of the sum of weights. A chosen subset marks which counts have that bit. Shift the kernel indices by multiplication by 2^h modulo R, adding multiplicities on collision. For incoming carry c require c+s congruent to bit h of T mod 2. Convolve the running residue counts with the kernel via circulant_matvec and accumulate into carry floor((c+s)/2). Start with unit weight at zero and finish at zero carry. This counts every solution once because the subset sequence is its unique binary expansion. There are O(m) carries and O(m² log(T+2)) cyclic products of length R, excluding kernel preparation. R itself grows exponentially with m. The method is useful for modest m and extremely large T.

The saved ambiguity.txt compares exact counts with direct enumeration through T=12 for (m,B)=(3,3),(5,2) and the restricted support {0,2,3} at (4,3). On five binary sites it computes all 31 fiber sizes even at T=10^100. Their range has width four. Each total across residues equals the stars-and-bars count.

## ONE-56 | The number of bins controls the discrepancy

Take full support and fixed m≥2,B≥2. Write F_T(d) for the count in ONE-55 and N=binomial(T+m−1,m−1). Let p be the least prime divisor of m. Every F_T(d)−N/R is a quasipolynomial in T of period dividing R and degree at most m/p−1. Its vector over d attains this degree on at least one congruence class. When m is prime the discrepancy simply repeats after R, regardless of how large the histogram becomes.

For a nontrivial character χ of order e dividing R, the transform of F_T has generating function

    product_{j=0}^{m−1} (1−χ(w_j) z)^(−1).

Since B is a unit modulo e, w_j and w_i coincide modulo e exactly when e divides w_|j−i|. The least positive such gap g divides m: w_{u+v}=w_u+B^u w_v gives periodicity and division with remainder. Thus there are g distinct roots of unity each occurring m/g times, with g≥p. Partial fractions give the degree and period by extracting coefficients of (1−αz)^(−s). Choose a character of order w_p, which has g=p as smaller positive weights are too small. Its pole multiplicity m/p forces that degree on some class. Fourier inversion removes just the trivial character's contribution N/R.

For prime m, the discrepancy at T≡0 mod R is that at zero (one extra histogram at residue zero relative to the others). At T≡−1,…,−(m−1) mod R it vanishes exactly in the sense that **every** fiber is equal at those totals. Indeed for distinct α_j=χ(w_j), the partial fraction coefficient at T is sum α_j^(T+m−1)/product_{i≠j}(α_j−α_i). The indicated exponents reduce modulo R to 0 through m−2, so this sum vanishes by taking the leading coefficient in polynomial interpolation. If R itself is prime, there are no other equal-size classes, since R must divide N and R>m−1.

## ONE-57 | What the discrepancy means for information

For a uniform prior over all N histograms the relative entropy of the normalized residue from the uniform law on R values is the information shortfall from log R nats. Write Δ_d=F_T(d)−N/R. For fixed m,B it equals

    R/(2N²) sum_d Δ_d² · (1+o(1)),

with zero interpreted exactly. In fact put x_d=RΔ_d/N and ρ=max |x_d|. The second derivative of (1+x)log(1+x) is 1/(1+x). The linear terms sum to zero, so for ρ<1 divide the displayed quadratic term by 1+ρ and 1−ρ for rigorous lower and upper bounds. By ONE-56 the deficit is O(T^(−2(m−m/p))) and attains that order along some subsequence.

For ternary depths m=3^a≥9 the order holds **for every sufficiently large T**. Consider the character of order w_3=B²+B+1 taking 1 to exp(2πi/w_3). Its three distinct values have arguments corresponding to 0,1,B+1. Let s=m/3≥3. In partial fractions the coefficient of T^(s−1) is a sum of three phase terms with magnitudes proportional to inverse sth powers of the products of the two incident chord lengths. Equivalently multiply by the common product of all three lengths to the power s: the magnitudes become the sth powers of the opposite chords. With θ=π/w_3 they are proportional to sin(θ)^s, sin(Bθ)^s and sin((B+1)θ)^s. The last dominates the sum of the other two since

    sin²((B+1)θ)−sin²(Bθ)−sin²θ = 2 sin(Bθ) sin θ cos((B+1)θ) > 0

and s≥2. No phase can cancel this leading term. The inverse transform therefore retains a discrepancy of order T^(s−1) on every residue class of T.

## ONE-58 | Finite discrepancy check

The independent Python geometric-series recurrence in `python3 -B periods.py` counts solutions by adding one bin at a time (periods.txt). It checks totals zero through 2R in 16 (m,B) cases. In the first period for each sampled prime m, only the m−1 indicated totals had equal fibers. No sampled composite case had equal fibers in that period. For m=9,B=2 the ranges at T=0,511,1022 were 1,777,3087 respectively. Necessity of the prime-m residue list when R is composite is left open in this argument.

## ONE-59 | Measure a difference near 10^(−795)

Five sites, radix two, total 10^100. R=31 and T≡5 mod 31. The tiny T=5 calculation gives fiber sizes 1,3,4,5 with multiplicities 1,5,15,10. By ONE-56 their deviations from the mean repeat exactly at the huge total. Equivalently, subtract the smallest fiber: the offsets are 0,2,3,4. They sum with multiplicities to 95 and have squared sum 315. Thus if N=(T+1)(T+2)(T+3)(T+4)/24, the quadratic term is (31·315−95²)/(2N²)=370/N² and ρ=95/N. The true information shortfall lies between **370/[N(N+95)] and 370/[N(N−95)]**. This replaces near-canceling logarithms with two scalar divisions.

In `python3 -B info.py` group residues with identical fiber sizes. This preserves relative entropy because the likelihood ratio is constant within each group. info.txt and LEVEL.json, EDGE.json, HUGE.json give the grouped operands. Live GEN5_RELATIVE_ENTROPY returned CERTIFIED_RELATIVE_ENTROPY in nats:

| Key | T | Bits | Display of result | Evidence |
|---|---:|---:|---|---|
| ONE_CODE_LEVEL | 27 | 128 | exact 0 | LEVEL.return |
| ONE_CODE_EDGE | 31 | 128 | 5.47030850664747661 × 10^(−9) | EDGE.return |
| ONE_CODE_HUGE | 10^100 | 4096 | 2.13120000000000000 × 10^(−795) | HUGE.return |

The last rational interval has width approximately 2.53 × 10^(−1233). These are finite results of the live instrument with the prior specified above.

## ONE-60 | Same question, different trit budgets

Run `python3 -B tiny.py` with the saved inputs and returns. Python 3.12.3, SAMcalc 3.0.0, 25 requested digits, max_scale=4096. Times in tiny.txt are single elapsed measurements including expression construction, evaluation and endpoint extraction after grouping and exact rational preprocessing. They exclude the counting step and the SLC. Reported trits are the successful adaptive scales, with internal guards additional.

| T=10^100 method | Scale | Relative width | Seconds |
|---|---:|---:|---:|
| sum p log(p/q) | 2048 | 6.73 × 10^(−183) | 0.06821 |
| sum p log1p(p/q−1) with exact small ratios | 1024 | 2.02 × 10^(−91) | 0.06225 |
| quadratic bounds | 64 each | 1.25 × 10^(−30) | 0.00042 |

All overlap the native interval. The transformed bounds also contain the complete native interval. At T=31 the same quadratic shortcut has relative width about 0.00115, insufficient for 25 digits. Direct logs used 128 trits and log1p 64. Thus the gain depends on the size of the deviation. In `python3 -B puckcheck.py` the full unreduced expressions for the huge bounds also use 64 trits each, with combined relative width below 10^(−25). See puckcheck.txt. The numerical display alone is too coarse to distinguish these two bounds.

## ONE-61 | Evidence handling

The initial operand script imported Fraction's short name from a module that did not export it (missing.py, missing.log). No native inputs existed on that attempt. info.py uses the standard library import.

### ONE-61A | Parsing the short return

The first evidence reader treated a native display with trailing bookkeeping text as a single JSON document (parse_old.py, parse_old.log). Parsing just the first object resolved short views.

### ONE-61B | Recovering the complete long return

The large result clipped at character 12000 in both display modes (HUGE.short, HUGE.fullview, parse_short.py, parse_short.log, parse_full.log). The full machine return was copied from the runner's documented return file into HUGE.return. tiny.py consumes that complete object. The archived views retain their original metadata and are distinct from public-facing prose.

## ONE-62 | Two complete converses for prime bin counts

If m is prime and R is a prime power, the uniform totals of ONE-56 are the complete list. Every prime divisor l of R is at least m: B either equals 1 modulo l, giving l=m, or has order m modulo l. Therefore among T+1,…,T+m−1 at most one factor is divisible by l, and (m−1)! is coprime to l. Equal fibers require R dividing N, so that single factor must be divisible by R.

For m=3 this converse holds at **every** radix B. At the primitive character the three distinct values z_j are 1, exp(2πi/R), exp(2πi(B+1)/R). If the transformed count vanishes, the interpolation formula of ONE-56 says the three values z_j^(T+2) agree with an affine complex function A+Dz_j. They all lie on the unit circle. If A and D are both nonzero the image circle is distinct from the unit circle and cannot intersect it in three points, while the images are distinct. If D=0 all powers coincide, forcing T+2 divisible by R. If A=0 the ratios to z_j coincide, forcing T+1 divisible by R. Both suffice. In particular the remaining question in ONE-58 concerning the converse narrows to other prime m with R having several distinct prime divisors.

## ONE-63 | A finite calculation that decides infinitely many totals

At radix 3, for each m=3s with

    s in {2,3,4,5,6,9,12,15,18,27,40,81,243},

there is **no** total T≥0 giving equal fibers. This includes all ternary-power site counts from 9 through 729. Here is a reproducible certificate that avoids enumerating very large totals.

Project the normalized residues onto modulus 13=w_3, a divisor of R. The weights reduce to 0,1,4 repeated s times. Full uniformity requires projected uniformity. At each nontrivial character the three poles are distinct, each of multiplicity s. Hence, for T=13u+r with 0≤r<13, the twelve differences from the residue-zero count are polynomials in u of degree ≤s−1. Extend their partial fraction formulas to negative T. They vanish at T=−1,…,−(3s−1). To verify this, the transformed generating function has numerator 1 and denominator degree 3s with nonzero last coefficient. Its coefficients satisfy the homogeneous denominator recurrence for positive indices if negative entries are set to zero. The polynomial-times-character extension satisfies that recurrence at every index. Solving backward from index 3s−1 down to 1 forces precisely the stated negative zeros. Inverse Fourier transform cancels the trivial character in the differences.

Put h=floor((3s−1+r)/13). Each difference therefore contains the factor binomial(u+h,h). Divide it out. This factor is positive for nonnegative integer u. The remaining polynomial has degree ≤s−1−h and is recovered from the first s−h nonnegative values. For a prime l>s, the divisions at those initial points have denominators invertible mod l. The finite difference interpolation denominators also divide a factorial of an integer below l. Thus the quotient at every integer u reduces consistently modulo l and depends only on u mod l, even at arguments where the removed factor itself is zero mod l. If the twelve quotients have no simultaneous zero among these l arguments, no nonnegative integer u can work. This is an exact implication for all totals, with the finite list of s stated above.

Run `python3 -B certify.py` (certify.txt) for the independent integer certificate. signs.py generates the initial counts by multiplying the geometric series one bin at a time. For each listed s the output gives a single l working for every r. In particular s=3,9,27,81,243 use l=5,13,41,127,367 respectively. A general result for every s≥2 remains open here.

## ONE-64 | Why a sign test was insufficient

The earlier `python3 -B signs.py` (signs.txt) searched for two residues with strictly positive initial difference and nonnegative higher forward differences on each progression. Such a pair certifies a strict inequality at every nonnegative u by Newton interpolation. This found a witness on all thirteen progressions at s=2,3, missed r=0 at s=4 and found no progression at s=6 and several larger cases. The limitation was the fixed sign requirement. ONE-63 instead tests the simultaneous zeros of all differences.

## ONE-65 | Read the same histogram in opposite directions

Use two cyclic base-B readings instead of one, keeping the known total. The readings are the residues of the polynomial with histogram coefficients in forward and reverse order modulo B^m−1. For odd m≥3 with gcd(m,B−1)=1 these two numbers recover **every** histogram of total at most B²+B, for any B≥2. At total B²+B+1 some histograms collide. For B=3 the threshold is twelve. The earlier single reading only guarantees arbitrary total below three by no overflow, with the special cases of ONE-53.

Let S shift a cyclic vector to the right. Put

    L=(B I−S)(B I−S⁻¹)=(B²+1)I−B(S+S⁻¹).

It is invertible with nonnegative inverse by the two geometric-series inverses. For an integer vector x, ξ=(B I−S)⁻¹x and η=(B I−S⁻¹)⁻¹x have denominators dividing M=B^m−1. In fact Mξ_{m−1} is the forward reading before reduction, Mη_0 the reverse. The recurrences propagate the fractional parts around the cycle. Thus equality of both readings for two histograms with difference v means ξ(v),η(v) are integral. Set z=L⁻¹v. Both Bz_i−z_{i+1} and Bz_i−z_{i−1} are then integral. Fractional parts repeat after two positions, so odd length forces one common fraction, killed by B−1. Equal total implies sum z=0, so m also kills this fraction. Coprimality makes z integral. Conversely Lz for integral z of sum zero always preserves both readings and total.

Put d=(B−1)². For nonzero integral z of sum zero let A be the sum of its positive entries. The sum of v over positive z sites is dA plus B times the sum of drops across their boundary edges, hence at least dA+2B. When A≥2 and B≥3 this is at least B²+B+1. For B=2 and A≥3 it is at least seven. At B=2,A=2, equality at six would require a single contiguous positive run with both boundary drops one and no positive v outside, and the same for the negative run. Each run must consist of two units. The two separating zero gaps must each have length one, since a longer gap produces a nonzero v of the wrong sign on a zero site. That would require even m=6. Finally A=1 gives z=e_i−e_j. For adjacent i,j the positive site alone contributes B²+B+1. Otherwise at least one negative-site neighbor is unshared with the positive site on an odd cycle, giving at least B²+1+B positive mass. At distance two (including the three-cycle) taking positive and negative parts attains this minimum.

## ONE-66 | A sharp per-site bound at any total

For the same odd coprime model with m≥7, counts up to **B²−B per site** are recoverable even at large total. A collision with maximum B²−B+1 exists. Indeed at a boundary of the maximum positive plateau of z, the corresponding entry of Lz is at least d+B. Take two adjacent +1 entries and two adjacent −1 entries separated by nonempty zero gaps in z. Then both extrema have magnitude d+B, giving the claimed collision. For nine ternary bins the colliding histograms are

    (7,7,0,0,0,3,0,0,0)    and    (0,0,0,7,7,0,0,0,3).

Both have total 17 and both readings (757,2271). Thus two opposite base-three readings can distinguish counts up to six everywhere while neither has a reserved guard digit.

## ONE-67 | Decode by repairing negative entries

To compute the fractional part f of L⁻¹x, obtain ξ,η modulo one as in ONE-65. Since (B²−1)f_0 equals Bξ_0+η_1 modulo one, try B²−1 initial candidates and propagate f_{i+1}=B f_i−ξ_i modulo one. Check both recurrences cyclically and sum f=T/d modulo one. The difference of two solutions obeys the common-fraction argument of ONE-65, hence at most one survives and genuine data supply it.

Start with the integer vector c=Lf. At a negative entry i add Le_i: increase it by B²+1 and subtract B from each neighbor. This always terminates for genuine observations. In fact every solution is c+Lw with w an initially nonnegative integer vector because L⁻¹x≥0. A negative c_i forces w_i≥1, so every update consumes one unit of w in every solution. Thus at most T/d updates occur. When c is nonnegative, under the bound in ONE-66 any remaining w must be constant: a nonconstant maximum plateau of w would force an entry at least d+B. Add the constant (T−sum c)/m to each bin. At fixed B this takes O(m) arithmetic operations on the bounded-height domain with a queue, including the fractional recurrences. This count excludes growth of integer bit lengths. For a small total instead enumerate nonnegative w with sum (T−sum c)/d and keep nonnegative completions. ONE-65 guarantees uniqueness in its domain.

## ONE-68 | Exact checks

Run `python3 -B opposite.py` (opposite.txt). SAMcalc balanced_polynomial supplies both readings. Python implements the recovery. The total-bound tests exhaust all totals from zero through B²+B for (B,m)=(3,3),(3,5),(4,5),(2,7), respectively 455, 6188, 53130, 1716 histograms. Height checks exhaust 16,807 vectors at (3,5) and 2,187 at (2,7). The nine-site collision for total 13 gives readings (91,7293) and the height-seven example gives (757,2271).

## ONE-69 | First collision height for all radices and lengths

Let H be the smallest possible maximum bin value across two distinct nonnegative histograms sharing their total and both opposite residues. For m≥3 and B≥2 the following table completes ONE-66. Write d=(B−1)² and g=gcd(m,B−1).

| Condition | H |
|---|---:|
| Even m and B≥3 | B+1 |
| Even m and B=2 | 3 at m=4,8 and 2 otherwise |
| Odd m, g=1, m=3 | B²+B+1 |
| Odd m, g=1, m=5 | B²+1 |
| Odd m, g=1, m≥7 | d+B |
| Odd m, g>1 | d(g+1)/(2g)+B for m≥5, with another B at m=3 |

In each case H is the minimum infinity norm of v=Lz over nonzero zero-sum vectors z with both Bz_i−z_{i±1} integral. Such a v is integral, and its positive and negative parts always supply witnesses.

For even m and B≥3 suppose |v_i|≤B. The two integral first-order vectors ξ,η of ONE-65 have magnitudes ≤B/(B−1), hence at most one. Since B(ξ_i−η_i)=ξ_{i−1}−η_{i+1}, they coincide and are two-periodic. Having zero sum, a nonzero choice alternates ±1 and would give height B+1. Conversely alternating ±(B+1) for v always works.

For odd m, z has a common fractional part killed by g. At a boundary of either extreme plateau the magnitude of v is at least d times the magnitude of the extreme plus B, since the drop is a positive integer. When g>1 the larger magnitude is at least (g+1)/(2g), since both signs occur and g is odd. Attain this by taking a contiguous fraction (g−1)/(2g) of the cycle with value (g+1)/(2g) and the remainder with value −(g−1)/(2g). Both runs have length at least two when m≥5. At m=3, Lz=(B²+B+1)z on the zero-sum subspace, giving the additional B at g=3 and also the g=1 formula.

For m=5 and integral z a pair of opposite isolated units distance two attains B²+1. For B≥3 a magnitude of at least two costs ≥2d+B≥d+2B. Otherwise with entries in {0,±1}, either a sign has a singleton run, or two runs of length two touch. Both force at least d+2B. For B=2, to stay below five a magnitude two must have both neighbors of the same sign and at least one neighbor equally high. Its plateau then needs at least four sites of the same sign, incompatible with zero sum and maximum magnitude two. Larger magnitudes already cost at least five.

### Binary even exception

When B=2 and m is even, fractional parts either vanish or alternate 1/3,2/3. Integral z costs at least three at a plateau boundary. For a fractional z of height |Lz|≤2 the largest magnitude cannot reach 4/3. Indeed at a maximum absolute entry of magnitude 4/3 the two adjacent entries in its sign direction are at most 2/3. At magnitude 5/3 they are at most 4/3. Larger extrema exceed two even without the drops. Thus only magnitudes 1/3,2/3 remain. At a 2/3 site both neighbors must be same-sign 1/3, by direct substitution in 5z_i−2(z_{i−1}+z_{i+1}). At a 1/3 site two opposite-sign neighbors would both be −1/3 after orienting the central sign positive, giving height three. Hence the signs run in alternating blocks of odd lengths ≥3 with magnitudes 1/3,2/3,…,1/3. Conversely these blocks satisfy the height bound, attaining two.

There are equally many runs of each sign. A run of length 2k+1 contributes absolute sum k+1/3. Thus zero sum requires equal total lengths for the two signs. If m/2 is odd and ≥3 use one run each. If m/2 is even and ≥6 use two per sign of lengths 3 and m/2−3. Only m=4 and 8 are excluded. Alternating ±3 for v attains three there.

## ONE-70 | The missing eight-site case

The first independent enumeration (guess.py, guess.txt) predicted height two for every even binary length beyond four. Eight sites returned no collision through two. The run-length argument in ONE-69 explains the exception. The corrected check `python3 -B limits.py` (limits.txt) reports 3,2,3,2,2 at binary lengths 4,6,8,10,12. The initial census also includes height 14 for (B,m)=(4,3) and 21 for (6,5), where ignoring the common fraction in z would overestimate the recoverable height. The initial script exhausts large dictionaries and is unnecessary for the short demonstration.

## ONE-71 | A decoder with only B² starting states

For a known positive total take the canonical positive-representative base-B digits of each residue and align them by site, calling them y_i and z_i. For site counts through B(B−1), forward and backward cyclic carries U_i,V_i obey

    x_i=y_i+B U_i−U_{i−1}=z_i+B V_i−V_{i+1}.

These are the numbers of individual carries at each site in ONE-52 applied in each direction. They are nonnegative. At the maximum forward carry, U_i≤B, and equality requires the preceding carry also B, input B(B−1) and output digit zero. Iteration would make the entire positive representative zero, impossible. The same holds in reverse. Thus both carry alphabets are 0,…,B−1.

Given U_{i−1},V_i, the equation fixes V_{i+1} as (z_i−y_i+U_{i−1}) mod B. Now compute x_i and U_i. Reject range violations, require the initial state back at the end, and check total. This accepts exactly the compatible inputs by multiplying through the positional powers and summing. Each distinct histogram has unique carries by invertibility of the first-order equations. Try B² starting states in O(m B²) small-digit steps. A known zero site forces U_i=V_i=0 and U_{i−1}=y_i, supplying a single starting state. The zero sentinel even removes the need for a total when using positive representatives. The only possible ambiguity is an empty histogram versus a positive one with both residues zero. In that case both positive digit lists are constant B−1. Starting at the zero sentinel with U_prev=B−1 and V=0 makes the next state (0,B−1) and the next reconstructed count B²−1, above the height cap. Thus the empty histogram is identifiable. The forced alternating pattern is illustrated in sentinel.py and sentinel.txt outside the height cap.

Run `python3 -B digits.py` (digits.txt). Candidate sets matched exhaustive grouping for six (m,B) cases including nonunique even lengths. The nine through 729 site ternary tests recovered 100 random vectors of digits 0…6, seed 11571.

## ONE-72 | Two ordinary integers, no total

A simpler instrument avoids cyclic residues. Take an m-symbol word x in 0,…,H and bases 2≤A≤B. Observe the ordinary integers

    F=sum_i x_i A^i,     G=sum_i x_i B^(m−1−i).

The sharp height for universal recovery at m≥4 is **H=A(B−1)**. Indeed x₀ is fixed modulo A by F and lies in an interval of width strictly below H/(B−1)=A from the tail bound on G. Subtract its contributions and repeat. At height A(B−1)+1 the coefficient vector of (t−A)(Bt−1)(1+t) vanishes in both readings: the four coefficients are A, A−AB−1, B−AB−1, B. Taking positive and negative parts gives a collision. At A=B=3 the words 0770 and 3003 both give (84,84).

## ONE-73 | Eight symbols from ternary columns

Change just the reverse signs, giving G=sum_i (−1)^i x_i B^(m−1−i). Now **H=AB−2** works, sharp from m=3. At A=B=3 this is an alphabet of eight values including zero. It can carry three bits per position. Ordinary 0770 and 3003 now separate as (84,−42) and (84,78). The eight-symbol example 74065213 gives (8362,12024).

For two possible prefixes matching F modulo A² and fitting G with the remaining signed tail interval, the first-symbol difference is a multiple of A of magnitude strictly less than H/(B−1)<A+1. A nonzero difference can be oriented to A. Then the second difference must equal −1 modulo A. It is within strictly less than H/(B−1) of AB, because dividing the signed tail difference by B^(m−2) gives that bound. It must therefore exceed AB−A−1 and be at least AB−1, impossible. This fixes the first symbol from at most two positions of lookahead. Subtract it, divide F by A, negate the remaining G and repeat. The one-symbol case is immediate. The signed difference (−A,−(AB−1),B) gives zero in both readings at the next height.

## ONE-74 | No better sign schedule at equal bases for length seven or more

Allow arbitrary fixed signs on either reading but retain opposite base-B positions. For comparing two words absorb the forward signs into the differences, which range symmetrically from −H to H. The products of the two sign schedules are the only signs left. Set L=B²−B+1 and J=B²−1. Every occurrence of a row of this table, or its sign complement, gives a collision at H=J. The listed differences have vanishing ordinary forward reading and vanishing signed reverse reading by substitution.

| Sign pattern | Difference vector |
|---|---|
| +-+ | −B,−J,B |
| ++++ | −B,L,L,−B |
| +---+ | −B,−J,0,−J,B |
| +++--+ | −B,L,L,0,J,−B |
| ++--++ | −B,L,−J,J,L,−B |
| +--+++ | −B,−J,0,L,L,−B |

The only length-six avoiders up to complement are +++--- and +--++-. Neither can extend on the right. This finite check follows by appending either sign from length two and dropping the listed suffixes. Counts including complements at lengths 3–7 are 6,8,8,4,0. Padding a collision with zeros preserves it. Thus the alternating design of ONE-73 attains the largest possible common alphabet for this sign-schedule problem.

## ONE-75 | Decoder checks and an interval correction

Run `python3 -B signed.py` (signed.txt). It checks all words through the stated heights in the equal and alternating sign examples at (A,B,m)=(2,2,6),(2,5,4),(3,3,4),(3,4,4), and verifies the six polynomial identities numerically at bases 2–14.

### ONE-75A | Why the signed interval matters

An initial two-sided absolute bound (wide.py, wide.log) doubled the available tail width and retained competing first symbols. The fix uses the exact interval: for l remaining positions starting positive, its width is H(B^l−1)/(B−1) and the sum of endpoints is H(B^l−(−1)^l)/(B+1). The first carry-state search signscan.py (signscan.txt) enumerated surviving sign prefixes and obstructions.py (obstructions.txt) extracted minimal forbidden examples. The unequal-base scans are exploratory. The universal optimality statement of ONE-74 uses equal bases.

## ONE-76 | Arbitrary sign schedules at unequal bases

For **every fixed pair 2≤A≤B**, and sufficiently large length, alternating reverse signs give the maximum possible alphabet size AB−1 among all fixed sign schedules on the two opposite-place readings. Even supplying the total cannot raise this eventual optimum.

Let D=AB. Suppose x_i are iid uniform on {0,…,D−1} and the readings are F=sum ε_i A^i x_i, G=sum σ_i B^(m−1−i)x_i with arbitrary fixed signs. Reduce F,G modulo A^m,B^m. If the original readings were injective, each residue pair would have probability at most C/D^m, with C=ceil((D−1)/(A−1))ceil((D−1)/(B−1)). Indeed each reading ranges over an interval of length (D−1)(A^m−1)/(A−1) or its B counterpart. By finite Parseval the sum of squared characteristic magnitudes on that grid is at most C.

Write h_A,h_B for the largest exponents with A^h_A,B^h_B respectively dividing D and k=h_A+h_B. For each window starting at j of length k use the character with phase in turns

    F/A^(j+k) + G/B^(m−j).

These m−k+1 characters are distinct. Within the window each symbol has phase coefficient ±1/A^r ±1/B^s with r+s=k+1, r,s positive. After multiplication by D **exactly one** term is integral, so their sum is nonintegral. Outside the window only one fractional term survives, with exponent greater than k. It too stays nonintegral after multiplication by D. Independence makes the characteristic magnitude a product of

    f(t)=|sin(πDt)|/(D |sin(πt)|).

All factors are positive. Take the minimum over the two relative signs at each interior position. The two exterior tails are bounded below by the infinite products of f(A^(−r)) and f(B^(−r)) for r>k. These are positive since 1−f(t)=O_D(t²) near zero. Thus a constant c>0 independent of m,j and the signs bounds each character magnitude below, contradicting Parseval once (m−k+1)c²>C. This completes ONE-75's open existence question.

Moreover split a long word into disjoint blocks of a fixed length where the argument forces collisions for every sign choice. Each block has two different choices producing the same pair of readings and the choices compose by positional shifts. With t blocks a fiber contains at least 2^t words. Since there are only m(D−1)+1 possible totals, even the largest ambiguity remaining after supplying the total grows at least exponentially up to that linear divisor.

## ONE-77 | Exact finite cutoffs and computable Fourier bounds

Run `python3 -B profiles.py` (profiles.txt). Each row gives A, then the first length at which all sign schedules fail for B=A through 2A+10 in order. The result is seven for equal bases tested and eight at (2,3). The search carries signed digit differences in [−D+1,D−1]. At each column, forward carry u and reverse carry v become t,z if x=σ(Bv−z) and x+u=At. Boundary carries vanish. Every compatible solution is found because a carry in radix b has magnitude strictly below (D−1)/(b−1) by the geometric sum from the zero end. Track a nonzero flag to exclude identical words. An unsuccessful sign prefix remains unsuccessful on extension by padding. These two facts justify the cutoff search. No exploration cap was reached in profiles.txt.

Run `python3 -B fourier.py` for explicit sufficient upper bounds (fourier.txt). SAMcalc native_pi and native_sin at 180 fractional trits evaluate the finite factors. For each exterior sequence omit factors starting with b^i≥10D using the rigorous lower bound 1−2D² b^(−2i)/(1−b^(−2)) for the entire remaining product. This follows from sin u≥u−u³/6 on the small positive range, sin u≤u and π²/6<2. The printed columns are A,B,k, a decimal display of the lower bound and k+floor(C/c²) using the exact rational bound. At (2,3) this gives 511,267 versus the finite search's eight. The Fourier method supplies a universal existence argument while the carry method is useful for sharp small cutoffs.

## ONE-78 | Point the two readers the same way

For an ordinary word polynomial P, let the two readings be P(B) and P(−B). The half-sum and the difference divided by 2B are simply the words on the even and odd positions in base B². This achieves the full B²-symbol alphabet. Among same-order sign schedules it is necessary and sufficient that the **relative** signs alternate. Absorb the forward signs into the difference vector. A repeat gives a collision from adjacent differences B,−1. With alternation the two subwords have signed differences of magnitude strictly below B², so least-place reduction forces every difference to vanish. At length at least three, a repeat at distance two also rules out B²+1 symbols.

More generally d same-order channels with sign columns c_i∈{−1,1}^d report a vector sum of c_i B^i x_i. Repeating any invertible frame of d columns separates the positions into d independent words in base B^d by inverting the frame. This achieves alphabet size B^d. Such a frame exists: start with an all-positive column and use columns with just one sign flipped in each of the other d−1 coordinates. No larger fixed alphabet works for arbitrarily long words. With alphabet size K each channel has at most 1+(K−1)(B^m−1)/(B−1) possible readings, so for K>B^d the d-fold product eventually falls below K^m.

## ONE-79 | When periodic placement is unnecessary

Normalize each column to first entry +1. This is harmless for collisions, because negating an individual column amounts to complementing that input symbol and adding a known constant to the readings. Assume length m≥d. For a square sign matrix put h=det/2^(d−1), always integral by row subtraction. For each of the following domains a schedule carries every word on 0,…,B^d−1 **if and only if** it satisfies the indicated rules.

- d=2,3 at any integer radix B≥2: every consecutive d columns are independent.
- d=4, B≥2: the same independence. At even B, once |h|=2 occurs, every subsequent column must repeat the one four slots earlier.
- d=5, odd B≥3: the same independence. When 3 divides B, once |h|=3 occurs, every subsequent column must repeat the one five slots earlier.

**Sufficiency.** For the first unread d columns take their determinant with the first column replaced by the remaining reading vector and divide by 2^(d−1). Multilinearity gives h times the first symbol modulo B^d, since later-column determinants are also divisible by 2^(d−1). When h is coprime to B invert it modulo B^d. Remove this symbol, divide by B and iterate. The final independent suffix is solved directly. At an exceptional window the forced periodic suffix uses ONE-78 instead. This argument works in every dimension for schedules whose nonunit windows start a periodic suffix.

**Necessity.** In a dependent window of rank r<d select r independent columns and one dependent column, and r rows witnessing independence. Cramer's rule produces a nonzero integer relation whose coefficients are r-row signed minors divided by 2^(r−1). Their absolute values for r=1,2,3,4 are bounded respectively by 1,1,1,2 (subtract a row and use the small binary determinants or the enumeration below). The relation holds on all rows by independence. Multiply coefficient i in the window by B^(d−1−i), with zero-based positions. Under the indicated hypotheses these are within the allowed difference range and yield a collision.

For an exceptional window of full rank, a repeated column other than the outgoing one makes the next window dependent. A new column has coordinates a_i/h where a_i are the normalized replacement minors. For d=4, |h|=2, all |a_i|=1. For d=5, |h|=3, each |a_i|≤2. Therefore the differences

    (−a_0 B^d/h, −a_1 B^(d−1)/h, …, −a_(d−1) B/h, 1)

are integral when |h| divides B, strictly below B^d in magnitude, and annul every channel. This forces the repetition and iteration gives the entire suffix.

## ONE-80 | Full rank, zero separation

The exact finite determinant enumeration is in `python3 -B frames.py` (frames.txt). It loops through combinations of d distinct first-positive sign columns among 2^(d−1), then tests each unused column as a replacement at each position of every nonminimal nonsingular basis. At d=4 the counts for |h|=0,1,2 are 12,56,2. At d=5 the counts for 0,1,2,3 are 1360,2672,320,16. For determinant class three the sorted absolute replacement profiles are (1,1,1,2,2) in 160 cases and (1,1,1,1,1) in 16.

At B=3, d=5 the following six columns, written one per row for display, have both five-column windows of exact rank five:

    + − − − −
    + − − + +
    + − + − +
    + + − − +
    + + + + −
    + − − − +

Yet the difference word (−81,−27,−9,−3,1,1) gives five zeros. Its positive and negative parts are distinct valid inputs. The first normalized determinant has magnitude three and the next one. For d=4,B=2 the analogous example has difference (−8,−4,−2,1,1). Run `python3 -B channels.py` (channels.txt). The encoder uses balanced_polynomial. The Cramer decoder also recovered 72 seeded length-40 words across six parameter pairs. The rank inputs come from `python3 -B verifyframe.py`. Live GEN3_COMPLEX_RANK at 128 bits returned rank five for both ONE_FRAME_RANK and ONE_FRAME_AFTER (RANK.return and AFTER.return).

## ONE-81 | Count all channel schedules by small matrices

Count ordered schedules after fixing every column's first sign positive. Other sign conventions multiply the number by 2^m. Keep an ordered list of the last d−1 independent columns. Append any normalized sign column making the d-window independent. In the exceptional cases of ONE-79 jump to a single state with one continuation forever when a nonunit window first appears. This counts schedules because from that point each further symbol is forced, even though different histories may force different symbols.

Two histories related by a signed permutation of the rows and individual column sign changes have identical continuation counts. Normalize the oldest column by row signs, record the remaining d−2 bits per row, then take the multiset of row words modulo simultaneous XOR by a common word. This is exactly the equivalence: row permutation changes only order, and flipping later columns XORs the same pattern in every row. The lexicographically least multiset contains zero, so trying XOR by each existing row suffices. These actions biject normalized candidate columns after renormalizing their signs. Therefore any representative gives the same counts into each class. Discard states with no extension. Further merge by iteratively splitting classes according to their vectors of transition totals to existing classes until stable. The resulting row-sum identities give exact counts by induction.

For initial multiplicity row v counting admissible length d−1 prefixes and transfer M, length m≥d gives v M^(m−d+1) 1. Run `python3 -B schedule.py` (schedule.json, schedule.txt) to generate the matrices and 30 successive counts with BallMatrix.matmul. At d=3 the answer is 24·2^(m−3). The table uses representative radices for each class.

| d, B | Symmetry states | Final states | At m=d | At m=d+1 |
|---|---:|---:|---:|---:|
|4, even|5|4|1392|5616|
|4, odd|4|3|1392|5808|
|5, odd multiple of three|37|11|360960|3189120|
|5, odd coprime to three|36|10|360960|3210240|

## ONE-82 | Exact recurrences and growth

Run `python3 -B char.py` for the four input matrices. The live GEN3_PARAMETRIC_CHARPOLY calls used zero perturbation and no discriminant. Keys ONE115_SCHEDULE_42, ONE115_SCHEDULE_43, ONE115_SCHEDULE_53, ONE115_SCHEDULE_55 correspond respectively to M42.return, M43.return, M53.return and M55.return. The suffixes are (channel count, representative radix). Coefficients are ascending. By Cayley–Hamilton they give linear recurrences, replayed by SAMcalc LinearRecurrence in `python3 -B growth.py` (growth.txt). Each matches all 30 stored counts. The four-channel even-radix polynomial is x⁴−3x³−2x²−12x+16. Substitution and the four initial values give exactly

    1408 · 4^(m−4) − 16,    m≥4.

The odd-radix four-channel polynomial is x³−3x²−2x−12. For fixed d the effect of radix divisibility remains visible at large m. The following intervals bound lower and upper limiting mth roots of the normalized counts:

| d, representative B | Lower | Upper |
|---|---:|---:|
|4,2|4|4|
|4,3|4.169800634755|4.169800634756|
|5,3|8.814157246663|8.814157246664|
|5,5|8.896976167479|8.896976167480|

For each matrix remove the forced-continuation state if present, leaving N. Take u=N^64 1. The minimum and maximum component ratios of Nu to u bound all future iterates by induction using entrywise nonnegativity. All u entries are positive. Counting paths that eventually enter the forced state adds at most a constant times the geometric sum of earlier active path counts. The displayed bounds are outward-rounded from rational ratios. Thus the difference in allowed schedules is exponential even though the maximum alphabet is unchanged.

## ONE-83 | How many signed readings may disappear?

Use N≥d aligned radix-B channels, fixed signs, alphabet 0 through B^d−1 and length m≥d. Distinct channels may repeat the same settings. For a design let L be the largest number of equal reports on two distinct inputs. The minimum possible L is

    max(d−1, ceil(N/2) + [d≥3 and N≡2 mod 4]),

with **one added** at d=5 and N=7,8,9. This covers d=2,3,4 for B≥2 and d=5 for B≥3. In particular it covers all four dimensions at ternary radix. The minimum Hamming distance of the reports is N−L. An optimal design uniquely corrects any s erased and e arbitrarily incorrect channels exactly when s+2e<N−L, by the usual disjoint error balls argument. For necessity erase differing positions and split remaining differences between two inputs. Correct channels are assumed exact.

**Reduction to hyperplanes.** In any d consecutive columns, any subset of rows in a proper linear hyperplane gives a rank-deficient restriction. The minor construction in ONE-79 produces a supported difference annihilating that subset, using only B≥3 for d=5. Hence L is at least the largest hyperplane occupancy of that window. Conversely repeat any N-by-d window periodically. Equal readings on a subset mean that the differences of the d interleaved base-B^d words give a vector annihilated by its rows. These differences are not all zero, so the agreeing rows lie on a proper hyperplane. Thus minimizing worst hyperplane occupancy is exact, including against nonperiodic competitors.

**Lower bounds.** Any d−1 rows share a hyperplane. For two columns every row has equal or opposite signs there. One of those two hyperplanes contains at least half. For even N equality would force every column pair orthogonal. With three columns normalize the first positive by row signs. The four sign pairs on columns two and three must then occur equally often by orthogonality, forcing 4 to divide N.

**Constructions and exceptional lower bounds.** Normalize each row to first sign positive. Run `python3 -B robust.py` (robust.txt). A maximal zero set is captured by choosing d−1 independent vertices from the normalized cube and including all vertices with zero augmented determinant. Any smaller span can be extended to such a hyperplane since the cube spans. The distinct sets at d=5 number 80 of size four, 40 of size six and 20 of size eight. For each N tested the algorithm fixes a first row by column flips, then appends nondecreasing vertex indices with repetitions, pruning exactly when a hyperplane exceeds the proposed limit. Failure exhausts all multisets. At d=5,N=7,8,9 the respective lower candidates 4,4,5 fail and 5,5,6 succeed.

For d=2 use alternating row types. For d=3 the four vertices work as a block, any two determining a maximal zero set, so balance their multiplicities. For d=4 the census covers 4 through 12. Add blocks of all eight vertices contributing at most four agreements to cover larger N. For d=5 the census covers 5 through 11. For N divisible by four and at least twelve use concatenations of the blocks of lengths 12,16,20 given below. Every multiple follows by adding 12 to one of those three. For N one less delete one row, for N one or two more append arbitrary rows. These operations attain the stated bound. This establishes every length.

## ONE-84 | Compact five-column blocks

Use each normalized row x∈{±1}^5 with multiplicity

    (N + c (sum x_i) product x_i)/16,

where (N,c)=(12,4),(16,0),(20,−4). These nonnegative integers give at most N/2 agreements by the exhaustive hyperplane totals in robust.txt and the cube census. For example, a twelve-channel ternary design carries 243 symbols per input position and tolerates five erasures or two arbitrary wrong readings. Repeating this five-column frame works for arbitrarily long words.

## ONE-85 | Half the readings in arbitrary dimension

For every d≥2, a periodic aligned design with N=O(d²) channels can tolerate **any N/2−1 erasures** at alphabet B^d for any integer B≥2. Half is the universal barrier by the two-column argument. This is an existence bound, with explicit smaller designs above.

Take q the smallest power of two ≥d. Use the first d columns of the q by q Walsh matrix, whose entries are the signs of binary dot products. Distinct columns are orthogonal by pairing complementary values of a nonzero linear functional. Stack K=Cd blocks with independent uniform sign flips on their d columns, N=Kq. Every block separately has full rank and orthogonal columns. A one-coordinate normal has no zero rows. Two coordinates give at most half by orthogonality.

For a fixed normal with s≥3 nonzero coordinates, a random row in each block has probability at most p_s=binomial(s,floor(s/2))/2^s of lying on its hyperplane. Indeed change signs so the coefficients are positive. Subsets giving the same sum form an antichain, and a random maximal chain meets it at most once. Thus p_s≤3/8 and p_s=O(1/sqrt s). Rows within a block need not be independent. Let X denote the fraction of its rows on the hyperplane, with mean ≤p_s.

If too many rows are annihilated, choose a violating normal with smallest support s. The restrictions of its zero rows to that support have rank s−1: a larger nullspace permits eliminating a coordinate. Thus the normal up to scale is specified by the support and s−1 row indices. Condition on the at most s−1 blocks containing those indices. For a choice yielding the specified rank and full support the other blocks remain independent. If C≥10 and more than half of all rows are zero, their remaining average exceeds 4/9. By convexity E exp(tX)≤1+p_s(exp(t)−1), t>0. The Chernoff bound is exp(−(K−s+1)D(4/9 || p_s)) using binary relative entropy. This divergence is bounded below by c log s for some absolute c>0, since it is positive throughout and grows like (2/9)log s.

There are at most d^s N^(s−1) possible indices and supports. Their log count is at most s(log(2C)+3 log d). Since s/log s increases for s≥3, s log d≤d log s for 3≤s≤d. A sufficiently large absolute C makes the summed failure bound below one. Some assignment therefore works. The argument supplies no minimal channel count in arbitrary dimension.

## ONE-86 | Two bad instruments, at most five solves

Use the twelve rows in ONE-84 with five ternary channels' worth of information. Each word symbol is an integer from 0 through 242. Split positions modulo five, encode each subsequence in base 243 low-first, then take the twelve signed sums. Number the rows from zero as in instrument.py. These five panels each give an invertible five-by-five system:

    (5,8,0,2,10)    (4,9,3,11,1)    (6,5,4,10,0)
    (6,7,2,9,3)     (6,7,1,8,11).

Every pair of rows misses at least one panel. Solve each in order with BallMatrix.solve_verified. For exact integer readings the rational candidate has zero residual error bound. Require integer components within their position-length ranges, re-encode the candidate on all twelve rows and accept it if at most two readings differ. At least one panel is clean when at most two readings are wrong. By distance six, all accepted answers are identical.

Five is the minimum number of **preselected five-row panels guaranteeing a clean solve**. If four suffice, their complements are four blocks of size seven covering all pairs. Each index occurs in at least two blocks, since it needs eleven partners and each block gives six. There are 28 incidences, so at least eight of the twelve indices occur exactly twice. Their two-element membership sets pairwise intersect. Either they share one block, impossible since eight exceed seven, or they are all drawn from a triangle of three blocks. Indeed two distinct intersecting pairs without a common element across the family force the third edge, then only those three edges can occur. The fourth block would have room for at most four indices, also impossible.

## ONE-87 | A reproducible report correction

Run `python3 -B instrument.py` (instrument.txt). For the word

    17 36 55 74 93 112 131 150 169 188 207 226 2 21 40

the program tries all 66 choices of erroneous pair i<j, adding 10^100 to i and subtracting one from j. Every case returns the original word and both fault locations. The numbers of cases first accepted at panels one through five are 21,20,8,10,7. The numerical size of the errors affects integer arithmetic cost. It does not change the distance guarantee. A sharp control compares the zero word with one starting 1,1 followed by zeros. Six readings differ. Replacing three of those six produces a transcript equally close to both, and the decoder reports no word within two errors.

For a separate check `python3 -B measure.py` creates panel.json from clean observations of the first panel. Live GEN3_COMPLEX_SOLVE at 256 bits (ONE_RECOVER, panel.return) returned real singleton intervals at 12250376, 13376943, 154603, 1281170, 2407737, zero imaginary parts and zero residual upper bound. Unpacking three base-243 symbols from each recovers the same word.

## ONE-88 | Can the data calibrate the instrument?

Suppose the same unknown positive gain multiplies every reading, and the same unknown offset is then added. Can we recover both calibration constants and still correct two arbitrarily wrong readings? Use the first column of the twelve-row frame from ONE-86 for the offset. Pack a word of length 4k over symbols 0 through 80 by taking every fourth symbol in base 81, least significant first. Call the four resulting integers X, each between 0 and R = Q−1 with Q = 81^k. The twelve exact outputs before faults are

    a + g (s₁X₁ + s₂X₂ + s₃X₃ + s₄X₄),

where s lists the last four entries of the corresponding frame row, a is arbitrary and g positive. By ONE-83–86 distinct vectors (a,gX) agree on at most six rows. Use the same five panels and verify at least ten matches. A clean solve recovers a and gX.

Select all nonzero X with gcd one. The direction of gX determines X uniquely because clearing denominators in any rational proportionality between primitive vectors gives equal scaling integers by taking gcds. For rational inputs, multiply gX by a common denominator D and divide the gcd of the resulting integers by D to recover g. For exact real inputs one could first divide by a nonzero component and use the rational ratios. Conversely two words on one positive ray are indistinguishable for some gains, even with no faults. The zero word leaves the gain undetermined. Thus this selection is largest possible for simultaneous recovery in the stated model. If only the word matters one can add zero.

Run `python3 -B calibrate.py` (calibrate.txt). With X = (17,36,55,74), a = −23/13 and g = 41/97, two outputs actually equal a. This causes no difficulty. At k = 1,3,100 every pair i<j with faults +10^100/7 and −1/10^100 returned the word, both constants and the fault locations. The five panel counts are again 21,20,8,10,7 at each length. Control X = (1,3,7,0) at gain two gives precisely the readings of 2X at gain one, both offsets zero.

## ONE-89 | The alphabet price of an unknown gain

By divisor inclusion-exclusion the exact number of retained words is

    M = Σ_{t=1}^R μ(t) ((⌊R/t⌋+1)^4 − 1) = Q^4 / ζ(4) + O(Q³).

The subtraction removes zero at every t. For each remaining vector the sum over common divisors is one for gcd one and zero otherwise by expanding (1−1) for each distinct prime. Replacing the fourth power by (R/t)^4 costs O((R/t)^3) per t. The omitted tail costs O(R) by integration. The absolutely convergent series Σ μ(t)/t^4 times Σ 1/t^4 equals one by the same divisor identity. The SAMcalc sieve in calibrate.py gives 39,625,617 words for k=1 and 73,699,238,961,900,707,118,209 for k=3, about 92.394% at k=3. Direct enumeration checks R = 1,2,3,7,12.

## ONE-90 | Two fixed shifts restore every word

Add 1/Q to the first packed integer and 1 to the second **before** applying signs and gain. No additional reading is needed. Even the all-zero message can now calibrate both constants. The tradeoff is fractional resolution. For a clean panel write v for the four scaled entries and reduce

    Q v₁/v₂ = (Q X₁+1)/(X₂+1) = m/n.

The cancelled factor h divides X₂+1 ≤ Q and is coprime to Q. Hence 1 ≤ h < Q and mh ≡ 1 mod Q. This determines h by a single modular inverse, then g = v₂/(nh). Divide v by g and remove the shifts. Verify the box and the ten matches. This works for every integer Q≥2, independently of how the payload was packed. Within the shift family (1/q,1,0,0), positive integer q, Q is the smallest working denominator. For q<Q the zero word at gain q+1 matches (1,q,0,0) at unit gain.

## ONE-91 | Exact arithmetic in the calibration test

Run `python3 -B bias.py` (bias.txt). All first pairs at every Q from 2 through 81 recovered, and the q=Q−1 collisions occurred throughout. Four words at each k=1,100, including zero and the all-maximum word, recovered for all 66 fault pairs with ONE-88 constants and faults.

### ONE-91A | The gain became a float

An initial local check (floatbias.py, floatbias.log) divided two ordinary integers with Python slash and then requested a denominator from a float. Constructing the gain as a Fraction fixes that test path. SAMcalc provides verified panel solves and positional polynomial evaluation. Integer gcd, modular inverse and rational postprocessing implement the additional recovery steps. These are synthetic exact measurements.

## ONE-92 | When good readings are slightly wrong too

A more realistic mathematical model gives each good reading an unknown additive error of magnitude at most e>0. Two readings can still be arbitrarily bad. First set aside integer packing and estimate the four real entries themselves, with an unknown common additive offset. In the gain model these entries are gX. The loss is the largest absolute error among the four estimated entries. The offset is a nuisance parameter. All choices of twelve fixed ±1 rows on four entries are allowed.

**The best possible worst error is 3e/2 at twelve readings. At thirteen it is e.** The original frame has error 2e. To improve it at twelve, replace one of the duplicate ++++ rows by −−−−. Exact minimum Hamming distance drops from six to five, still enough to correct two faults. Thus maximizing the number of exact disagreements alone can miss the most accurate design. See ONE-93–95 below.

Here is the exact minimax rule behind the calculation. Let C be the frame including the leading ones column. For N readings and f faults let K be the supremum of the maximum magnitude of the last four entries of v over

    |(Cv)ᵢ| ≤ 1 on at least N−2f rows.

Then the optimal worst error is eK. Indeed, take the vector of midpoints of the coordinate ranges of all explanations fitting at least N−f readings to tolerance e. Any two explanations agree to within 2e on N−2f common rows, so their coordinate differences are bounded by 2eK. The midpoint estimator can use different extremal explanations in each coordinate. It need not itself be feasible. Conversely take explanations 0 and 2ev. On the common rows report their midpoint, and split the remaining at most 2f rows into two groups of size at most f, each reporting one explanation exactly. At least one estimation error is ≥e times the largest lane magnitude of v. Translating both explanations together accommodates nonnegative unbounded lanes. This reasoning allows arbitrary deterministic decoding, with no unbiasedness assumption.

## ONE-93 | Exact upper certificates and a design change

For every subset of N−2f rows, full column rank makes the residual polytope bounded. Its linear extrema occur where five independent constraints are tight. To see this directly, a maximizing point with fewer independent tight rows can be moved in their common kernel, keeping the objective constant by maximality, until a new independent row is tight. Enumerate all invertible row quintuples and right sides ±1 up to global sign, then count all rows meeting the bound. This simultaneously checks every relevant subset. Rank follows here from the maximal hyperplane occupancies in ONE-83 and improved.py.

Run `python3 -B stability.py` (stability.txt) then `python3 -B improved.py` (improved.txt). SAMcalc solve_verified supplies the five inverse columns with zero error bound, combined using rational arithmetic. For the original frame there are 536 distinct candidate vertices up to sign before filtering. With eight common rows, (2,2,−1,−1,−1) attains K=2. For the revised frame (1,3/2,−1/2,−1/2,−1/2) attains K=3/2. Its twelve products in lexicographic sign order restricted to indices 0,1,2,3,4,5,6,8,9,10,12,15 are

    1 0 0 −1 0 −1 −1 4 3 3 3 1.

At nine or more common rows both designs give K=1. For the revised design at eight rows, including offset in the loss would give K=2.

## ONE-94 | Why twelve cannot do better

For each target lane j, consider predictors P for its sign rⱼ formed from the other four columns (including the constant). Use any single column or twice a selected column plus a signed sum of the three remaining columns. Allow overall negation. If sign(P) matches rⱼ on eight rows, then the vector corresponding to (3rⱼ−P)/2 has lane magnitude at least 3/2 and residual ≤1 there, since |P| is 1,3 or 5. A design avoiding this must have every absolute sum of rⱼ sign(P) at most two.

The finite certificate `python3 -B depth.py` (depth.txt) traverses sorted multisets of twelve out of sixteen row types. Flipping whole lane columns preserves the predictor family and puts one selected row at index zero. For each predictor it keeps a running signed sum. A prefix exceeding two plus the number of remaining slots in absolute value cannot finish successfully. Every unpruned prefix tries every weakly larger next row, including repeats. No multiset survives. This is integer enumeration outside SAM. The script also checks sizes 10 to 16 with bound N−10, the bound that precludes N−4 matches. It finds survivors starting at 13. Passing these necessary tests alone does not certify stability.

At thirteen use any thirteen distinct vertices. Each lane originally has eight disjoint pairs differing only on that lane in the full cube. Deleting three vertices and then any four rows still leaves a pair. Subtract the two bounded residuals to get |2vⱼ|≤2. A unit lane always gives K≥1. Equivalently take the median of half-differences on at least five disjoint pairs for each lane. At most two pairs are contaminated. Fewer than twelve measurements cannot improve on twelve since one can ignore extra readings.

## ONE-95 | How the revised design was found

A stronger lower bound of two would follow if some signed majority of three other columns or a single column predicted a target on eight rows, using 2rⱼ−P. The search in majority.py (majority.txt) found a survivor. best.py (best.txt) tried the larger family of small odd-sum residual vectors with entries in [−2,2] and maximum lane magnitude two. Its first surviving design from the majority screen still had an eight-row witness. The second reached just seven and prompted the exact vertex calculation of ONE-93. This failed lower-bound route identified the optimal replacement row.

## ONE-96 | Two resolution scales for the unshifted instrument

Suppose now that the four lanes are integers in [0,R], R≥2, without the shifts of ONE-90. The common gain is unknown and at least one, the offset arbitrary, and at most two rows can be entirely false. Every remaining reading has error at most e>0. We want just the message, allowing arbitrary decoding. Exclude zero, which has no direction. Write M for the primitive count from ONE-89 and A for the maximum number of distinguishable messages. One can choose **any representative** on each ray within the box. For either twelve-row frame of ONE-93,

    A = Θ(min{R⁴, (1+R/e)³}).
    0 ≤ M−A ≤ C e³ R⁵.
    M−A = Θ(e³ R⁵) for 3/R ≤ e ≤ c R^(−1/3)

for absolute constants C and sufficiently small fixed c>0, for large R. The last lower bound holds even with every possible sign setting and no arbitrary faults. Thus a first pair can become confused at error of order 1/R, while almost the entire primitive alphabet survives e=o(R^(−1/3)). The latter scale controls loss of a positive fraction. Normalizing by the minimum gain replaces e by e divided by that minimum. Without a positive lower bound any two messages can be brought arbitrarily close.

**Upper capacity.** At most M rays can be used. By choosing gain R/max(X) the instrument can put every candidate on one of four outer faces. Cover each face by cubes of side e/2. Two points in one cube give sign readings differing by at most 2e, hence share a midpoint transcript. This gives the other upper bound, uniform over sign schedules.

**Counting conflicts.** Start with all M primitive messages. Join two if one noisy transcript could fit both. By ONE-92 any edge has, after dividing by the smaller gain and ordering the pair,

    |xᵢ−t yᵢ| ≤ δ = 2Ke,   t ≥ 1.

For δ<1 choose a largest coordinate q of y and let p be the corresponding coordinate of x. Then p≥q≥1. Each other coordinate gives an integer uᵢ=q xᵢ−p yᵢ of magnitude at most 2δq, a multiple of d=gcd(p,q). At least one is nonzero. Thus d≤2δq, giving O((δq/d)³) triples. For each uᵢ the admissible yᵢ in [0,q] are a single residue class modulo q/d with at most d+1 choices, each fixing xᵢ. Summing over p,q and the four anchor positions bounds the edge count by O(e³R⁵). For δ≥1 the loss itself is at most M=O(R⁴), enough directly. For δ<1 deleting one endpoint per edge gives the stated loss upper bound, with no loss at all when 4KeR<1.

**Large errors.** For the capacity lower bound over all e, restrict to primitive messages with first component p>R/2 and all others below R/2. There are Θ(R⁴) by the divisor sum of ONE-89 applied to these intervals, with leading coefficient 1/(16ζ(4)). For the same argument use first coordinates p,q in either order. The bound on u is now 2δR and yᵢ≤R/2<q. The resulting graph still has O(e³R⁵) edges. In a random ordering keep every vertex preceding all its neighbors. These form an independent set of expected size Σ 1/(1+degree) ≥ V²/(V+2E) for V vertices and E edges by Cauchy–Schwarz. Together with the single-message bound this gives the claimed order. This is an existence and selection argument. It does not assume efficient nearest-message search.

## ONE-97 | How to force losses without counting the same message twice

Here is the matching lower bound on M−A. Use coprime integers 3R/4<p≤R and R/2<q≤3R/4. Put L=⌊eR/3⌋. Take primitive triples u in [1,L]³ with no nonzero perpendicular integer vector of maximum magnitude ≤H=⌊2L²/R⌋. For each triple use three least nonnegative residues and form the messages

    x=(p,X),   Xᵢ = q⁻¹ uᵢ mod p,
    y=(q,Y),   Yᵢ = (qXᵢ−uᵢ)/p.

Here L<q, so Xᵢ≥1 and 0≤Yᵢ<q. Both messages are primitive because any common divisor divides every uᵢ. Neither ray has a second representative in the box, since its first entry exceeds R/2. Gains 1 and p/q give first-coordinate agreement and differences uᵢ/q elsewhere. Every signed reading differs by at most 3L/q≤2e.

**Disjointness.** A repeated x forces the same p. Two triples u,u′ giving it are scalar multiples of X modulo p. Hence every entry of their cross product is divisible by p, and dividing by p gives a perpendicular integer vector of maximum magnitude at most L²/p≤H (using integrality). It must vanish. Primitive positive triples on one ray coincide. Now (q−q′)X vanishes modulo p, so primitivity of x implies p divides q−q′, forcing q=q′. For repeated y use u≡−pY mod q, and the interval for p has length less than q. The two sides have disjoint first-coordinate ranges. Every pair therefore removes a distinct choice from the maximal alphabet.

**Abundance.** There are Θ(R²) coprime p,q by summing μ(d) times the two counts of multiples of d. The main term is R²/(16ζ(2)), with O(R log R) error by expanding the two counts. A positive constant fraction of triples are primitive since Σ_{d≥2} d^(−3)<1 by integral comparison. A primitive perpendicular vector with maximum magnitude h excludes O(L²/h) triples when h≤L. Indeed, fixing the other two coordinates modulo h gives exactly h successful residue pairs by surjectivity modulo h, and each pair lifts at most ⌈L/h⌉² ways, fixing the last coordinate uniquely. There are O(h²) vectors on that shell. Summing gives O(L²H²)=O(L⁶/R²), a small fraction of L³ for L≤cR^(2/3) with sufficiently small c. Thus Ω(R²L³) disjoint pairs exist. Since L≥eR/6 in the stated range, this completes the loss estimate. Monotonicity extends positive fractional loss to larger errors.

## ONE-98 | Counting ten quintillion forced ambiguities

Run `python3 -B near.py` (near.txt). SAMcalc sieve_mobius_omega supplies the divisor weights. The program constructs every pair and checks uniqueness, primitive entries, range and full readings for (R,L)=(16,1),(32,3),(48,5),(64,6), obtaining 9, 1050, 3204 and 12852 disjoint pairs. At R=48 the first example is (37,3,6,12) against (25,2,4,8), with gains 1 and 37/25 and half-distance 7/50. Larger counts use the product formula, without generating transcripts. At R=1,000,000 and e=0.0021, H=0 so there are 37,995,368,180 coprime anchor pairs times 285,383,731 primitive triples, giving **10,843,259,931,927,079,580** disjoint ambiguities. These are forced exclusions for unshifted coding. Other close pairs can exist.

## ONE-99 | Restore *every* message at the optimal noise scale

One fixed fractional shift restored the exact alphabet in ONE-90. Now allow the encoder to add between zero and one unit to each packed integer, depending on the word. Every message including zero can survive noise of order **Q^(−1/3)**, even with unbounded unknown gain g≥1, arbitrary shared offset and two entirely false readings. This meets the best possible order under this amplitude budget. With thirteen rows the decoder needs four medians, one common rounding scale and three small residues. It never searches over messages.

Let X have four integer entries in [0,Q−1], Q≥2. Take m to be the smallest power of three with m³≥Q. Choose the first largest coordinate a, call its value p, set P=p+1, and replace that coordinate by P. Express p with three little-endian base-m digits d, assigning them in order to the remaining coordinates. Take S to be the smallest power of two at least P. For each of those coordinates select

    Yⱼ = P Nⱼ/(mS),     Nⱼ ≡ S dⱼ mod m,     Xⱼ ≤ Yⱼ < Xⱼ+1.

Take the least feasible numerator. It exists because the step between choices is P/S≤1. Set Yₐ=P. Every other coordinate is strictly smaller, with gap at least P/(mS)>1/(2m). The anchor thus locates itself. The key is that if S doubles, doubling every numerator keeps both the slope and its residue rule. This survives arbitrarily many doublings.

Measure signed sums of Y as in ONE-88 with any thirteen distinct settings, and form the four median estimates z of gY from ONE-94. Suppose good readings have error ≤e=1/(9m). Then |zⱼ−gYⱼ|≤e. The largest estimate T is at the true anchor by the gap. Use the least power of two S′ at least min(Q,⌊T+e⌋). This is ≥S because g≥1. Now round mS′ zⱼ/T to nearest integer. Indeed,

    |zⱼ/T − Yⱼ/P| ≤ 2e/T,
    2emS′/T < 4em(T+e)/T ≤ 4em/(1−e) < 1/2.

The exact numerator at scale S′ is therefore recovered. Multiply the three non-anchor numerators by the inverse of S′ modulo m and read the residues as digits of p. The inverse exists because the grid doubles and the radix is odd. With P known, floor the three reconstructed Y values to get the remaining entries. Only data recovery is asserted in noise. The grid construction also works with any odd m satisfying m³≥Q.

For optimality, all adjusted coordinates belong to [0,Q]. Scale every nonzero message to the outer face of radius Q by a permitted gain, as in ONE-96. At most O((1+Q/e)³) mutually distinguishable messages fit there, plus at most one zero. Hence Q⁴ messages require e=O(Q^(−1/3)). The bound even allows all sign settings.

## ONE-100 | A worked robust word and the price of rounding early

Run `python3 -B nested.py` (nested.txt). At Q=81, m=9 the word (17,36,55,74) becomes (6625/384,3475/96,3525/64,75). SAMcalc BallMatrix multiplies the thirteen sign rows by the integer numerators over the common denominator mS. Noise and gain are simulated with exact fractions. The test uses a=−23/13 and g=108Q/97, good errors ±1/(9m), and adds opposite errors of size 10^100 on each of 78 pairs. Four words each at k=1,3,100 with Q=81^k all recovered. Separate corner tests perturb all four estimates directly by ±e in every combination for every word at Q=2,3,4,5,8.

An early version (rounded.py, rounded.txt) rounded Y to multiples of 1/(9m) **before** applying gain. At g=108/97 and half-sized measurement errors the same word and pair families passed. But amplification.py (amplification.txt) found a noiseless failure at Q=g=81. Input (0,0,0,6) has ideal Y=(7/24,0,0,7). After rounding and gain the estimated lanes are (24,0,0,567), which the nested decoder maps to (0,0,0,2). Pre-gain rounding moves the slopes off the nested grids. Using exact Y restores the guarantee. The denominator mS can reach order Q^(4/3).

## ONE-101 | Finite input resolution with unbounded gain

The failure in ONE-100 can be avoided even on a grid with only O(Q^(1/3)) subdivisions per unit. This second construction trades the direct formula for a table. Keep the same anchor P and set D=4m. For each P from 1 to Q, and every other-coordinate triple x in {0,…,P−1}³, choose one numerator triple v from

    vᵢ ∈ D xᵢ + {m,…,2m−1}.

Transmit v/D on the non-anchor lanes. These adjustments are between 1/4 and 1/2 and the anchor gap exceeds 1/2. Require for all previously chosen u at q<P,

    maxᵢ |vᵢ−P uᵢ/q| ≥ 1/2.

For each q at most one candidate triple is forbidden. In fact the candidate interval scaled by q/P and expanded by q/(2P) on both sides has length at most m. Earlier occupied cells are separated by more than 3m in numerator units along any differing coordinate. The only possible cell index in each coordinate is floor(q(Dxᵢ+m)/(PD)), since reaching the next cell’s first allowed numerator would require a move of at least m and reaching the previous one would take more than 2m. Once u is fixed at most one integer triple lies strictly within half a unit of Pu/q. As m³≥Q>P−1 a choice always exists. Distinct cells at the same P already have the required separation. The construction uses a common three-coordinate table for all anchor positions.

Decode after the medians with e=1/(10D). Again T, the largest estimate, locates the anchor. For each P≤min(Q,⌊T+e⌋), round DPzⱼ/T on non-anchor lanes to obtain v. Check table membership, first-maximum convention and

    |D zⱼ−T vⱼ/P| ≤ 1/5.

This residual is ≤2De for the true word, and rounding is correct since (1/5)P/T≤1/(5(1−e))<1/2. Two accepted words at P≥q would satisfy ||v−Pu/q||∞ ≤ (2/5)P/T<1/2, impossible. This costs O(Q) lookups per decode after storing Σ P³ entries. Building the table by checking each earlier q and scanning candidates to the first unblocked one takes O(Q⁵) elementary steps with a direct blocked-set table using time stamps.

**A resolution constraint.** If adjustments lie in [0,1] on a 1/D grid, consider axis messages (p,0,0,0) with Q/2≤p<Q. Restrict p to the first ⌊eQ/8⌋ consecutive values there. Two identical triples on the three small coordinates could be made indistinguishable by scaling the smaller first coordinate to the larger. The gain change is at most 2(⌊eQ/8⌋+1)/Q and each sum on the other three lanes changes by at most three times that amount, below 2e for eQ large. Thus (D+1)³≥⌊eQ/8⌋. At e of order Q^(−1/3) the necessary grid order is at least Q^(2/9). The construction above uses order Q^(1/3).

## ONE-102 | Residual check versus a fixed rounding window

Run `python3 -B lattice.py` (lattice.txt). The table for Q=20 has 44,100 cells and D=12. Just one cell passed over three blocked candidates before assigning the fourth. All words at Q=3,8 recovered under alternating ±1/(10D) lane errors. At Q=3,8,12,20, word (0,0,0,Q−1) with gain Q, offset −23/13, alternating measurement errors of that size and two opposite 10^100 faults recovered for all 78 fault pairs. Measurements use SAMcalc integer matrix products.



### ONE-102A | Fixed windows admit competing slopes

An earlier acceptance rule used |DPzⱼ/T−vⱼ|<1/4 for each trial P (broadmatch.py, broadmatch.log). At Q=8 the uniqueness assertion failed. Such a window allows overly large slope errors for small trial P when T is large. The common residual test above uses the measured T throughout.

## ONE-103 | Sharp hardware resolution for the full noisy alphabet

How fine must the input grid be to handle the optimal noise order? Under ONE-99, with each adjusted entry in [Xᵢ,Xᵢ+1] and a multiple of 1/D, the answer is

    D = Θ(Q^(2/9))  for tolerance c Q^(−1/3),

where c is a sufficiently small absolute positive constant. Necessity is the axis argument of ONE-101. Here is a matching existence construction. The explicit table in ONE-101 still has the advantage of a simple greedy build. The following argument explains how to reduce resolution further by choosing many entries together.

Take D a multiple of four asymptotic to A Q^(2/9), e=c Q^(−1/3), s=5eD, with A a large fixed constant and c small. Use the anchor P and the same cell candidates as ONE-101 with m=D/4, giving B=m³ choices per cell. All estimates below are for large Q, so s<1/4. Two candidates v,u in cells at P,q conflict when

    ||(q/P)v − u||∞ ≤ s min(1,q/P).

This relation is symmetric after rescaling. Indeed if both fit the same estimates and pass |Dzⱼ−Tvⱼ/P|≤2De with T≥max(P,q)−e, then the left side is at most 4De q/T, within this threshold. The anchor is read correctly by the gap. Different cells at the same P cannot conflict. When q<P and u has already been chosen for each cell at q, a fixed cell at P loses at most one candidate to that entire layer by the interval argument of ONE-101 with s<1/2.

We need the following elementary estimate. Fix P and any product of three intervals of m consecutive integers. For v uniformly distributed in this box, its expected number of possible conflicts over all integer triples u and all q=1,…,Q is at most

    C (Q s³ + Q/P + Q s/m).

Here and below C denotes an absolute constant, allowed to change. It suffices to count q for which each coordinate of (q/P)v is within s of an integer. At most one u then works. Put α=q/P modulo one. Let α be within 1/(bm) of a reduced a/b with 1≤b≤m. Such a fraction exists by putting the m+1 fractional parts of 0,α,…,mα into m equal bins and subtracting two in the same bin. Use circle distance t to a/b.

On any interval of m consecutive integers, a hit requires the residue modulo b to belong to O(1+bs) classes. Indeed the drift from the rational progression varies by at most 1/b over the interval, with its initial offset unrestricted. Each class has at most 2m/b entries. If b≥1/s this gives hit fraction O(s). Otherwise within each class the drift moves monotonically in steps bt over total length at most 1/b, meeting at most a constant number of integer neighborhoods. The hit fraction is then bounded by

    C (1/m + b⁻¹ min(1,s/(mt))),

with the minimum interpreted as one at t=0. Cube the bounds for independent coordinates. Since 1/m=O(s) for large Q, all terms O(s³) sum to O(Qs³). For each b<1/s there are at most b reduced circle centers. In one period q=1,…,P, for each center the sum of min(1,s/(mt))³ is O(1+Ps/m). This follows by counting grid points within s/m and then in successive doubled distance bands, whose contributions decay geometrically. Summing b/b³ and covering Q by at most 2Q/P periods gives the estimate.

Now choose greedily the first ⌊B/8⌋ layers. Each later cell loses at most B/8 options to these. For P>B/8 the expected number of conflict neighbors per candidate, **before pruning**, is at most

    C (125c³ D³ + 8Q/B + 20c Q^(2/3)).

Because B is asymptotic to A³ Q^(2/3)/64, this is ≤B/1000 for sufficiently small c and large A, then sufficiently large Q. Remove candidates with more than B/50 neighbors in other cells. At most B/20 candidates per cell are lost by averaging. Keep exactly L=⌊B/2⌋ of those remaining per cell.

Finally choose one uniformly from each remaining cell independently. Each individual conflict edge is selected with probability p₀=1/L². Its event depends only on the two endpoint cells and shares a cell with at most d=2L B/50 other events (round up). For large B, 4dp₀≤1. For completeness, conditioning on avoidance of any set of other edges raises the probability of one event to at most 2p₀. Induct on the size of the conditioning set. First condition on the nonneighbors, which do not affect that event. If neighbors are present, the conditional probability of avoiding them is at least 1−2dp₀≥1/2 by induction and a union bound. Dividing gives the claim, and the same bounds give positive probability of every avoidance prefix. Thus a conflict-free choice exists. The ONE-101 decoder works with residual limit 2De and P≤T+e, since 2De P/T<1/2. This establishes the resolution order without a claim about efficient table construction.

## ONE-104 | One half-unit suffices for all 43,046,721 four-symbol messages

A concrete finite result sharpens the asymptotic story. With Q=81, thirteen distinct sign rows, two arbitrary faults, g≥1, arbitrary common offset and tolerance 1/64 on all other readings, the smallest positive integer grid denominator D under the adjustment budget [0,1] is **two**. This assumes the full four-symbol alphabet and asks only for message recovery. At D=1 even using all integer vectors in [0,81]⁴ gives at most 41,707,858 directions including zero by ONE-89, less than 81⁴.

For sufficiency keep the anchor P. Use non-anchor numerators v=2x+d with each d in {1,0,2}, excluding any numerator ≥2P. Thus Y=v/2 on these lanes and the anchor gap is at least 1/2. Traverse P=1,…,81 and x in lexicographic order on [0,P−1]³. Try d lexicographically in the indicated order, skipping previously used v at that P. For every q<P forbid any earlier u satisfying

    (64P−1) ||qv−Pu||∞ ≤ 8Pq.

This guarantees unique decoding. Indeed if z are the four median estimates, T=max z locates the anchor as before, and a true candidate satisfies P≤T+1/64 and |2zⱼ−Tvⱼ/P|≤1/16 on all remaining coordinates. Two candidates at P≥q would meet the forbidden inequality by subtraction using T≥P−1/64. For each P round 2Pzⱼ/T to recover v, since P/(16T)<1/2. Each numerator allows at most two possible original symbols, so at most eight table entries need checking per P. Use only actual table choices, the residual check, and the first-maximum rule for the recovered word.

Run `python3 -B half.py` (half.txt, needs a C++17 g++ compiler). The menu has no operation constructing this discrete table. emit.cpp records one byte per cell, the ordinal of d from zero. All 11,029,041 cells filled within 14 trials each. The SHA-256 of the regenerated temporary bytes is `57510a847a50f597c54e6652dd2c8561657d63d6d1dbc0d3671f4744256decb3`. The generator inspects earlier smaller layers from a larger candidate. Separately verify.cpp reconstructs occupied sets from the bytes, checks uniqueness, ranges and exact length, and scans in reverse dependency order. For every smaller entry u it tests all larger P by rounding Pu/q. Only this nearest integer triple can be forbidden since 8P/(64P−1)<1/2. All 174,294,936 such lookups passed. The table covers tied maxima because its cells include every non-anchor triple below P whether or not used in a particular anchor position.

SAMcalc evaluates the integer signed sums. Five example words at gains 1 and 10^55/97 and offset −23/13, all 78 choices of opposite faults of size 10^100, and alternating good errors of size 1/64 recovered. The difficult word (0,37,0,73) is adjusted to (1/2,38,1,74), using the full one-unit allowance twice. The first thirteen sign vertices in lexicographic order with − before + are the simulated settings.

## ONE-105 | Where the finite search got stuck

These are failures of individual greedy traversals. In layer.cpp, with Q=81 and e=1/81, allowing only digits 0,…,D−1 for the fractional correction d/D, D=1 failed at layer 2, D=2 at 74 ascending and 77 descending. D=3 passed both ways. The seven cyclic reorderings at D=2 in rotated.cpp all stopped between layers 69 and 78.

### ONE-105A | The added whole-unit choice

Letting adjacent cells compete for whole-unit shifts resolved this in extra.cpp, including e=1/64. The same traversal stopped at layers 75,59,35 for e=1/54,1/42,1/32. Exact optimal tolerance remains open here.

For the retained exploratory outputs layer.txt, rotated.txt and extra.txt, compile each source via `g++ -O3 -std=c++17 -o layer layer.cpp` with corresponding basename. Run the following in Bash. A blocked traverser's exit status is one.

    for D in 1 2 3; do for mode in 0 1; do ./layer 81 "$D" 81 "$mode"; done; done
    for m in {1..7}; do ./rotated 81 2 81 "$m"; done
    for E in 81 64 54 42 32; do ./extra 81 "$E"; done

<a id="sam115one106"></a>

## ONE-106 | Return to the unlabeled dial. How many copies reveal *everything*?

The six-copy question at the beginning detects a change in behavior. Suppose instead we want the **entire probability tree**, allowing arbitrary dependence, from exact probabilities of nested coincidences. The sharp answer is the number of leaves. For example, on a nine-click dial put a cosine wave of probability around the rim, and compare it with the same wave moved by **half a click**. Every nested coincidence test using eight or fewer independent readings has exactly the same probability. Nine suffice to tell the two apart and to recover any such tree.

Formally, take a finite regular rooted tree, with branching numbers b₁,…,bₕ≥2 by level, N=∏ bᵢ. Label leaves j=0,…,N−1, grouped at depth l by residue modulo b₁⋯bₗ. A measurement on r independent readings records the nested partitions of the r labeled positions by those residues. All names of branches are lost. We know the branching numbers, so zero branches can be filled back in. Two sources are regarded as identical precisely up to independent sibling permutations. All statements concern the exact pattern probabilities, with no sample-size claim for empirical reconstruction.

Here is the reconstruction argument, allowing arbitrary nonnegative leaf weights on each subtree, even when they sum to less than one. A pattern weight sums the corresponding monomials over all assignments realizing the pattern. It is homogeneous of degree r. A product of pattern weights is a sum of pattern weights on the disjoint union of reading positions by summing over their unspecified cross-relations. To obtain the sum over children of a product of positive total degree, require all involved positions to fall in one common child, then impose the individual lower patterns. Thus **all the polynomial calculations below can be read as linear combinations of actual coincidence probabilities of the indicated order**. At the root one may marginalize unused positions.

At a leaf take its weight as the feature. At a node with b children of n leaves each, suppose the child feature vector Z separates all child trees and its entries have degrees ≤n. For each child i write Zᵢ for its vector. Use as new features all coefficients in the formal variables t of

    Σᵢ (t·Zᵢ)^k,       1≤k≤b.

They cost at most bn copies and each coefficient is homogeneous with degree given by its chosen feature factors. The powers determine the multiset of projected values by Newton's identities. Equivalently they determine the polynomial ∏ᵢ(z−t·Zᵢ), whose monic linear factors determine all the vectors jointly, including multiplicities. This reconstructs the unordered children recursively. For a numerical interpretation choose a projection distinguishing all distinct vectors among two proposed lists. Such a projection exists since finitely many proper hyperplanes cannot cover real space. This also explains why separate lists of marginal features would be insufficient to justify the argument.

## ONE-107 | The last missing number is the product of the leaf probabilities

There is exactly one top-degree feature in this recursion. Inductively choose the child product Fᵢ as the sole degree-n feature, beginning with a single leaf. Only Σ Fᵢ^b reaches degree bn. Replace it by ∏ Fᵢ via Newton's identities, retaining the lower sums. Thus below order N the only feature that can be missing is the full leaf product F. The single event **every leaf seen once** has probability N! F and can finish reconstruction.

In fact every pattern weight is a polynomial in these features respecting degrees. For a pattern, first partition its positions into the l nonempty child blocks. Their lower-pattern polynomials must be summed over distinct child assignments. Use inclusion-exclusion on equal assignments as in ONE-20. Each resulting term is a product of child sums of monomials. Even child sums of more than b factors are obtained by extracting coefficients of Σ(t·Zᵢ)^k, since the recurrence with characteristic polynomial ∏(z−t·Zᵢ) gives all k>b from the first b. All operations preserve weighted degree. Consequently if two trees match below N, then for each N-pattern π

    ΔPr(π) = c(π) ΔF,

with a universal coefficient independent of either tree. The conclusion keeps **the full labeled-position pattern**, including any branching detail visible to the observer.

## ONE-108 | A half-click invisible through N−1

Take 0<ρ≤1 and

    xⱼ(θ) = (1 + ρ cos(θ + 2πj/N))/N.

These are valid weights. Any pattern probability on r copies is a trigonometric polynomial of frequencies at most r. Advancing θ by a whole click is a cyclic shift of labels, preserving every nested equality. Therefore only multiples of N occur. All probabilities below N are independent of θ. At N the product F has highest Laurent coefficient (ρ/(2N))^N times the product of all Nth roots of unity, hence (−1)^(N−1)(ρ/(2N))^N. Only frequencies 0,±N occur. Taking θ=0 and θ=π/N changes F by magnitude 4(ρ/(2N))^N. This supplies a sharp witness even with strictly positive probabilities by taking ρ<1. These are real-valued weights. Exact rational witnesses need separate consideration.

One can extract c(π) without fitting any distributions. Put the unnormalized complex weights ωʲ on the leaves, ω a primitive Nth root. Every positive-degree feature below N vanishes by cyclic invariance and homogeneity. Since their full product is (−1)^(N−1), the coefficient is (−1)^(N−1) times the formal pattern weight at this input. This is a polynomial evaluation, with no probabilistic interpretation assigned to complex weights.

## ONE-109 | The cosine is extremal among all indistinguishable pairs

For matching pattern laws below N,

    |ΔF| ≤ 4/(2N)^N.

By ONE-107 the half-click example at ρ=1 therefore maximizes the absolute change in **every** N-copy event simultaneously, and also total variation. Here is a direct derivation of the bound. It needs only agreement of ordinary leaf power sums through N−1, which follow by requiring all positions to match at the finest level.

Write P(z)=∏(z+xⱼ), Q(z)=∏(z+yⱼ) for the two weight vectors. By Newton's identities their difference is constant. Order them so P−Q=δ>0, the case of equality being settled. Set W=(P+Q)/2, c=(δ/4)^(1/N), μ=1/N. All zeros of W−s for −δ/2≤s≤δ/2 are real and nonpositive. Indeed the two endpoints have all such zeros. The critical points of W interlace both root lists by Rolle's theorem with multiplicities. At each successive critical point both endpoint polynomials obey the same alternating weak sign condition. Interior levels give strict signs there, hence one root in each monotonicity interval. Positivity for z>0 excludes positive roots.

On the complex plane cut along the nonpositive real axis define

    H(z) = exp{ (1/(Nπ)) ∫₀^π log(W(z)−(δ/2)cos t) dt },

where each logarithm means the sum of the N principal logs of the monic linear factors. In the upper half-plane the argument of H is between 0 and π, since it averages the arguments of factors z plus nonnegative real numbers. At infinity H=z+μ+O(1/z), using the common coefficient of z^(N−1). Also

    H^N + c^(2N) H^(−N) = W,       |H| ≥ c.

For real z>0 set w=W(z)>δ/2 and r=(w+√(w²−δ²/4))/2. Factor w−(δ/2)cos t as r |1−δ exp(it)/(4r)|². The logarithmic series of the second factor has zero mean on [0,π], so H^N=r. The equation extends analytically. Equality |H|=c would imply W is in the real level interval just analyzed, impossible off the cut. This gives the stated inequality by continuity.

Now G=H+c²/H has nonnegative imaginary part in the upper half-plane and G=z+μ+O(1/z). For x>0,

    2c ≤ G(x) ≤ x+μ.

The left side follows from positivity. For the right side apply Cauchy's formula to G(z)−z−μ around the cut. The upper and lower values are conjugate, giving

    G(x)−x−μ = (1/π) ∫_{−∞}^0 Im G(t+i0)/(t−x) dt ≤ 0.

For detail, off the finite set of endpoint zeros the boundary branches are analytic locally by the quadratic equation for H^N. Near those zeros they are bounded by the same equation and |H|≥c, so small indentations contribute zero in the limit. The expansion at infinity follows also by taking the root near z there and gives analytic continuation across the far negative axis with real values. Thus only a bounded part of the cut contributes. Let x decrease to zero to obtain 2c≤μ, as required.

Equality forces the nonnegative boundary imaginary part to vanish on all open pieces of the cut, since any positive interval would leave a strict deficit as x decreases to zero. Then G=z+μ. Define T₀=1, T₁(t)=t, Tₖ₊₁(t)=2t Tₖ(t)−Tₖ₋₁(t). The equation for W gives W=2c^N T_N((z+μ)/(2c)). Hence the two leaf multisets at equality are uniquely determined up to interchange. Their grouping is addressed next.

## ONE-110 | Which branch arrangements can hide this long?

Suppose two trees match through N−1 and differ at N. At the root, write the features of each child as (Zᵢ,Fᵢ) with Fᵢ its leaf product and Zᵢ all its lower features. Then **every Zᵢ across both trees is identical**. To see it, project Z generically to a scalar u separating its finitely many values. The sums of uᵢ^j through j=b are available since b(n−1)<bn. Hence the two lists of Z agree with multiplicities. If there were L≥2 distinct groups, the largest group size would be at most b−L+1. For k=1,…,b−L+1 the sums

    Σ uᵢ^j Fᵢ^k,       0≤j<L,

are available since j(n−1)+kn ≤ bn−(L−1). Inverting the L distinct projection powers separates the sums of Fᵢ^k within each group. This determines every group by Newton's identities, contradicting the difference. If n=1 the lower list is empty and the claim is immediate.

There are at least two different child products. The same reasoning applies inside any two child subtrees with different products, since they match below their own size. Children with the same features agree up to sibling permutations. Thus at **every height**, all proper subtrees of a given size have common features below that size. In particular their monic leaf polynomials ∏(z+xⱼ) are identical except for the constant term.

For a constructive grouping rule write the polynomial of any node of size bn as ∏ᵢ(B(z)+Fᵢ), where B is the common monic degree-n child polynomial with zero constant. Its coefficients down to degree one are forced by the highest n−1 nonleading coefficients of the node polynomial. Indeed these come only from B^b and each next unknown enters with multiplier b. The remaining polynomial in B gives the multiset of Fᵢ by factorization. Repeat down to the leaves. Thus for a pair matching through N−1 but differing at N, each individual tree is forced by its own ordinary leaf multiset. In particular the extremal pair of ONE-109 is unique up to tree symmetries and interchange. Conversely if the lower child features are common and the two lists of child products have matching power sums through b−1, every feature below bn agrees by expanding the mixed powers. This gives a recursive recipe for hiding a distinction until the last order.

## ONE-111 | Exactly which last-order observations carry the signal?

A local rule computes the coefficient in ONE-108. At a node with b children of n leaves, suppose the sample size in the node is a multiple of bn. Each nonempty child block must have size divisible by n or the weight vanishes by cyclic invariance in that subtree. When all sizes are n t₁,…,n t_l, each child contributes its own root-of-unity pattern weight. The local multiplier is

    S_b(t) = Σ_{distinct j₁,…,j_l in 0,…,b−1} exp(2πi Σ jᵢ tᵢ / b).

Indeed the leaves in child j are j+b k in local numbering, so each block leaves the indicated phase. Repeat at every node. By inclusion-exclusion, S_b is the sum over partitions of the l blocks into groups whose t totals are divisible by b. A group of size u contributes b(−1)^(u−1)(u−1)!. This is exact integer arithmetic.

For b a prime power p^a, S_b is nonzero whenever the total is divisible by b. The one-group term has magnitude b(l−1)!. Every other allowable partition can be reached by successive binary splits, keeping group totals divisible by b. A split of u into v and u−v multiplies the magnitude by b(v−1)!(u−v−1)!/(u−1)!. The denominator after cancellation costs at most ⌊log_p(u−1)⌋<a powers of p by the factorial floor-sum argument of ONE-21. Thus every extra partition has strictly higher valuation than the one-group term. For trees of prime-power branching at every level, **each visited subtree receiving a multiple of its leaf count is necessary and sufficient** for a nonzero last-order coefficient. For other branch sizes additional cancellations can occur, as in ONE-23.

On a ternary tree, pad with empty child blocks. If the three t residues modulo three are all equal the six labeled assignments have phase one. If all distinct their sum is −3. These exhaust the possibilities when the sum is divisible by three. Divide by the factorial of the number of empty children to obtain S₃. Thus for the odd leaf count 3^h the sign of a surviving pattern is positive exactly when an even number of visited internal nodes have three distinct residues. This parity test with the divisibility filter captures the full total variation difference.

## ONE-112 | Nine leaves in full

Run `python3 -B coincide.py` (coincide.txt, shapes.json). For each sorted nested count pattern the script counts ordered observations by the sum of their leaf indices modulo nine. At order nine write those counts a₀,…,a₈. Multiplication of leaf indices by any unit permutes the assignments, so the six unit entries are equal and cancel at a primitive ninth root. Similarly a₃=a₆. Thus c=a₀−a₃ for the whole class. Grouping does not hide any sign cancellation since all position patterns within a class have equal probabilities by exchangeability.

There are 1,3,6,12,21,40,65,110 classes through orders one to eight. Of 175 classes at nine, 22 coefficients are positive, 21 negative and 132 zero. Their absolute sum is 12,041,622, giving exact maximal total variation **2753/22674816**. SAMcalc native_pi and native_cos at 96 trits also enclose both cosine waves. The script intersects their leaf intervals with nonnegativity and combines integer endpoints over common denominators. Every class difference enclosed its predicted value, with width less than 1/18^9.

## ONE-113 | All orders from three polynomial products and one mixed product

For ternary height h let n=3^h and let A_h(k) be the sum of absolute root-of-unity pattern weights on kn labeled positions, with A_h(0)=1. Define

    B_h(x)=Σ_{k≥0} A_h(k) x^k/(kn)!.

For a single leaf B₀(x)=exp(x). Split B_h into B₀*,B₁*,B₂* by exponent residue modulo three, retaining the original powers. Then

    B_{h+1}(x³) = (B₀*)³ + (B₁*)³ + (B₂*)³ + 3 B₀* B₁* B₂*.

Ordering the child blocks contributes all six assignments when the children are occupied, or the corresponding number after division by the empty-child factorial. The absolute multiplier relative to that count is one for equal residues and one half for distinct residues, by ONE-111. Multinomial interleavings of positions are handled exactly by factorial denominators. This gives the formula including empty children. At height one A₁(k)=2·3^(3k−1) for k>0. Among the 3^(3k) assignments one third have equal count residues because the difference of the first two counts is uniform modulo three, and the total is divisible by three. The remaining two thirds have multiplier one half.

Let K_n=A_h(1). The largest possible variation at first distinction is

    V_n = 2 K_n/(2n)^n.

Run `python3 -B hierarchy.py` (hierarchy.txt) or `python3 -B longrate.py` (longrate.txt, Python 3.11+). A common denominator N! for the final requested order N clears every polynomial. SAMcalc convolve multiplies the residue subsequences at scale zero. After each triple product divide exactly by (N!)² to restore the common denominator. The denominator is an implementation cost, with no loss of coefficient digits. The 6,727-digit integer K_2187 is retained in full.

| n | Maximum V_n for sources indistinguishable below n |
|---:|---:|
| 3 | 1/6 |
| 9 | 2753/22674816 |
| 27 | 1.3390617111 × 10^(−14) |
| 81 | 6.0783334505 × 10^(−45) |
| 2187 | 7.1185806537 × 10^(−1237) |

## ONE-114 | A limiting constant for the vanishing signal

Set λ_n=(K_n/n!)^(1/n). The cube of the k=1 term implies λ_{3n}≥λ_n. For any R>0, the recurrence with nonnegative coefficients gives B_{h+1}(R³)≤B_h(R)³. Iteration bounds all later λ by B_h(R)^(1/n). Choose R=(2/e)^n where e is Euler's number. The absolute pattern sum is bounded by the total n^(kn) assignments. Thus using (kn)!≥(kn/e)^(kn), the tail k≥2 at this R is bounded by Σ (2/k)^(kn) <2 for n≥3, by taking k=2 separately and bounding k≥3 by the geometric series with base (2/3)^n. Including the constant term gives

    λ_n ≤ λ = lim λ_n ≤ (λ_n^n + 3/R)^(1/n)
                       ≤ λ_n + 3/(n R λ_n^(n−1)).

Since λ₃=3^(1/3)>e/2, the last correction tends to zero exponentially, even after multiplication by n. Consequently

    V_n ∼ 2 √(2πn) [λ/(2e)]^n

by Stirling's formula. SAMcalc native_log and native_exp enclose the displayed bound at n=2187 with 290 working trits. The certified base λ/(2e) lies between the following integer and its successor, both divided by 10^70 (longrate.txt).

    2714507543196104594485975055500032240556497385215706678309950686747546

The distinction between exact reconstruction and finite observations is substantial. For instance, m independent repetitions retaining only the within-batch pattern of n positions have variation distance at most mV_n by telescoping. This bound concerns separate batches. Keeping coincidences across batches gives a different experiment.

## ONE-115 | Keep coincidences across batches and the cost drops to quadratic

An instrument that discards cross-batch relationships needs exponentially many independent n-reading patterns to detect the extremal half-click pair. If the **same unlabeled partition tree** survives across readings, then Θ(n²) individual samples suffice and are necessary. More generally for the two waves in ONE-108 on n=3^h leaves with common amplitude 0<ρ≤1, the cost for error at most 1/3 is Θ(n²/ρ²), uniformly in ρ. This concerns the specified pair. It is separate from recovering arbitrary distributions given exact pattern probabilities.

For the lower bound even reveal the true labels. The square root of 1+ρ cos t is Lipschitz with constant at most ρ/√2 by differentiation and sin² t≤2(1+ρ cos t), extending by continuity. Thus the sum of squared square-root differences of the two probability vectors is at most π²ρ²/(2n²). For independent samples this distance squared grows at most linearly by multiplying affinities, and variation is bounded by the square-root distance by Cauchy–Schwarz. Constant discrimination therefore requires the stated order.

The upper bound uses an orientation estimate for **each retained branch**. Put L=h−1, M=3^L=n/3. Every bottom parent has mass 1/M. The three leaf probabilities conditional on its name have the form

    (1+ρ cos(ψ+2πk/3))/3,    k=0,1,2.

The names may be arbitrary. Write f(t)=arccos(cos t) in [0,π]. Give a node at depth l with residue j the angle

    φ = f((n/3^l)(θ+2πj/n)).

At the bottom φ=f(3ψ). At the root φ is 0 or π. At an internal node with angle φ the three child angles are

    φ/3,  (2π−φ)/3,  (2π+φ)/3.

These are the three inverse branches of u↦f(3u), one in each consecutive third of [0,π]. Knowing a child's third makes the parent angle an affine function of the child angle with slope ±3. At depth r below this node there is one angle per equal interval of length π/3^r counting shared endpoints with multiplicities. These facts follow by iterating the three branches. They hold under every unknown permutation.

### Why discard some angles?

Near either endpoint, the child angles can be arbitrarily close to third boundaries. A wrong choice of branch can bias an average. We use an independent batch at each depth to certify which branches can be averaged on subsequent batches. Let δ_l=π/(100(l+1)²). At depth l seek pilot errors ≤δ_l/20 **simultaneously**. Retain a node if its pilot lies in [δ_l,π−δ_l]. Thus a retained angle is at distance at least 19δ_l/20 from the endpoints, and a discarded angle is within 2δ_l of them on the pilot success event. Retain or discard the node itself independently of the question of whether its descendants are eligible.

At each retained nonbottom node assign each retained child to the third containing its pilot. This must be correct, since the true child is at least 19δ_l/60 from a third boundary and its pilot error is at most δ_{l+1}/20. Record all affine maps along paths consisting entirely of retained nodes. There is always a retained child, since the middle angle belongs to [π/3,2π/3]. In fact every retained node keeps a fixed positive fraction of its bottom descendants. At distance one at most one of three children can be discarded, by the explicit angle list. At distance r≥2 at most a fraction 4δ_{l+r}/π+2/3^r lies within the two excluded endpoint intervals. A union bound along paths loses at most

    1/3 + Σ_{r≥2} 2/3^r + (4/π) Σ_{j≥1} δ_j < 3/4.

So at least one quarter survive even after all exclusions.

### How to obtain the pilots without already knowing the angles

Work upwards from depth L. The bottom pilot uses the sample mean of the three unit complex numbers exp(−2πik/3) assigned to the three observed child names. Its expectation in the true order is ρ exp(iψ)/2. Any permutation rotates or conjugates this triangle. Fold three times the sample argument using f, assigning any fixed result if the sample mean is zero. This estimates φ without knowing names. Empty child slots can be given unused names. For a higher node, take any retained child selected using the earlier batches. On a **fresh** batch estimate that child's angle by taking every retained bottom descendant, computing its bottom angle anew, transporting it along the stored affine maps to the child, and averaging with equal weights. Transport without clipping intermediate values. Apply f to three times this average to obtain the node pilot. The last fold is 3-Lipschitz as a function of that average, and requires no knowledge of the node's own orientation. The root needs only this final pilot, even though its true angle is an endpoint.

### Error and total cost

Give each bottom parent s_l fresh readings for the batch at depth l, where

    s_l = ⌈C ρ^(−2) (l+1)^8 3^(L−l)⌉.

Here C is a sufficiently large absolute constant. The following bounds explain the choice, with absolute constants implicit. A single fresh bottom angular error has tail at most C₁ exp(−c₁ s_l ρ² t²) for magnitude above t in [0,π]. Indeed real and imaginary coordinate averages obey bounded-variable concentration and an error of size t requires complex displacement at least a constant times ρt by the geometry of the circle. This argument also covers the zero sample mean. At a retained bottom node the **signed mean error** is O(1/(s_lρ²)). To see it, normalize by the true complex mean, writing the result as 1+Z. Then E Z=0, E|Z|²=O(1/(s_lρ²)), E|Z|⁴=O(1/(s_lρ²)²) by integrating the tails. For |Z| smaller than a constant times δ_L the fold stays on the same linear piece and the error is ±3 Im Z + O(|Z|²) by the log series. On the complement the error and linear term are bounded by a constant times |Z|. The excess contribution is therefore O(1/((s_lρ²)² δ_L³)), absorbed since (l+1)^8 3^(L−l) dominates (L+1)^6 uniformly up to a constant.

Condition on successful lower pilots and their stored choices. For l<L a selected child has B=3^(L−l−1) bottom descendants. At least B/4 fresh estimates are averaged, with affine slopes of magnitude B. Their aggregate bias is O(B/(s_lρ²)). Independent centered errors with the displayed Gaussian tail have moment generating functions bounded by exp(C₂ t²/(s_lρ²)). For example symmetrize by an independent copy using Jensen, integrate the tail for even moments bounded by C₃^k k!/(s_lρ²)^k, then sum the even exponential series using (2k)!≥(k!)². Multiplying these bounds shows the transported average deviates from its mean by more than u with probability at most 2 exp(−c₂ s_lρ² u²/B). The bias is below δ_l/120 for sufficiently large C. Using u=δ_l/120 and the last fold gives pilot error ≤δ_l/20. For l=L use the single-angle tail directly. The sum over all depths and nodes of C₄ 3^l exp(−c₄ C(l+1)^4) can be made below 1/6.

Finally obtain these stratified samples from ordinary independent readings. Each depth batch of ⌈2M s_l⌉ raw observations supplies at least s_l per bottom parent except with probability ≤M exp(−s_l/4) by binomial concentration. Their sum over depths is below 1/6 for large C since the minimum s_l dominates a sufficiently large multiple of (L+1)^6. Conditional on the sequence of parent assignments the child draws remain independent. Arbitrary names can be fixed by randomly permuting each node's slots, including empty slots, independently of the raw ordering. Equivalently analyze with fixed hidden names, since all use of child labels is permutation invariant or can use independent tie breaking. Batch totals sum to O(M²/ρ²) because Σ(l+1)^8/3^l converges. Thresholding the root pilot at π/2 gives the claimed test. The constants here are for an order bound. The next example uses smaller exploratory budgets.

## ONE-116 | A single table can do better in practice

The proof in ONE-115 uses fresh samples at several levels. Here is a simpler calculator rule, with its own rate argument in ONE-117–119. Give each bottom parent s independent samples. Turn its three counts into an angle by folding three times the argument of their triangular mean. For every successive group of three estimates **sort them** as a≤b≤c and pass up

    a − b + c.

This stays between a and c. On population values it is exactly the inverse of the three-branch formula of ONE-115. No names, stored orientations or fresh batches are needed. The result at the root is an estimate of f(nθ).

For a finite comparison run `python3 -B pilot.py`, `python3 -B largepilot.py` and `python3 -B folded.py` (Python 3.12, same-name txt files). The setup is stratified, with independent fresh counts per bottom parent, ρ=1 and two equally represented angles. It simulates anonymous trees by recursive random sibling permutations. SAMcalc native_cos and native_pi at 72 trits generate the probabilities. Python random.binomialvariate uses floating midpoints and conditional binomials to sample three counts, and math.atan2 supplies a point argument for the triangular mean. These are simulations. Both procedures classified both population rows through 6,561 leaves under these relabelings.



### ONE-116A | Finite pilot failures and sorted decisions

The pilot experiment uses s_l=⌈C M(2/3)^l⌉ and δ_l=0.38·0.80^l, exploratory choices separate from the proof constants. At n=2187 and C=64 it gave 48 right, 51 wrong and one missing branch in 100 tests. At C=1024 it gave 96 right and at C=16384 and 262144 it gave all 100 right. A missing branch means no eligible child was available at some node. All such outcomes are retained. The sorted estimator uses s=CM once. Correct counts out of 200 at C=64 were 196,198,199,197,198 for n=27,81,243,729,2187, respectively. At the last size this used 34,012,224 stratified observations per trial. With C=1 only 105 of 200 were correct at that size. The full four-budget grid is in folded.txt. These operating points use different budgets, with no claim of optimized constants.

## ONE-117 | Why the sorting rule avoids accumulating a systematic error

Let U=ρ√s. For the uniform-in-ρ result, regularize the bottom angle only near a zero complex mean. Write z for the empirical triangular mean and use

    Y(z)=π/2 + min(1,√s |z|) [f(3 arg z)−π/2],     Y(0)=π/2.

The unregularized rule used in ONE-116 also works for ρ=1 with an invariant tie convention at zero. The key estimate is that for every real 1-Lipschitz function H on [0,π], and bottom true angle t,

    |d E H(Y)/dt| ≤ 1 + O(1/U),     U≥8.

The leading **one** matters. A loose constant at each level could change the power of n. The proof below uses a flux calculation.

Choose the canonical child order and put ψ=t/3, w_j=exp(−2πij/3), p_j=(1+ρ cos(ψ+2πj/3))/3. The mean μ=Σp_j w_j=ρ exp(iψ)/2. Rotations and conjugation give the same folded estimate. Differentiate the finite product law one draw at a time, holding the other s−1 draws fixed. Write Z_j for their sum plus w_j divided as a whole by s. Transfer the probability derivatives from indices k with p′_k<0 to j with p′_j>0, using arbitrary nonnegative flows d_{kj} with these prescribed totals. Then

    (E H(Y))′ = s Σ d_{kj} E[H(Y(Z_j))−H(Y(Z_k))].

The total flow is O(ρ). Along a replacement segment where all |Z_j−μ|≤ρ/4, the radial cutoff is inactive. The change in H is at most three times the absolute angle change. Replacing the derivative of argument by its value at μ bounds this by

    (3/s)|Im((w_j−w_k)/μ)| + O(max_i |Z_i−μ|/(sρ²)).

Indeed integrate Im(dz/z) along the segment and bound |1/z−1/μ|. The expected maximum displacement is O(1/√s) by the second moment, so the accumulated error is O(1/U).

Crucially p′_j=−ρ sin(ψ+2πj/3)/9 has the sign of Im(w_j/μ). Every transfer moves in the same tangential direction. Thus the leading sum of absolute changes is exactly

    3 Σ d_{kj} Im((w_j−w_k)/μ) = 3 Im(μ′/μ) = 1.

The bad segment event has probability O(1/U²) by the second moment. The regularized function is globally O(√s)-Lipschitz on the complex plane. Separate the radial change and the angle change, using the smaller radius times the circular angle distance ≤π times the chord distance. Hence one replacement costs O(1/√s), giving another O(1/U) after multiplication by s times the flow. For ρ=1 without regularization use the bounded output and the fourth moment O(s^(−2)) for the bad event, sufficient on its own. This establishes the estimate including one-sided endpoint derivatives.

## ONE-118 | Endpoint bias controls the entire circle

Write G_r(t) for the mean estimate at a node r levels above the bottom, conditional on true angle t, and V_r for the supremum of its variance. Sorted a−b+c is 1-Lipschitz in **each input separately**: holding two fixed gives a continuous broken line of slopes ±1. Consequently the bound of ONE-117 for arbitrary Lipschitz tests persists at every height with the **same** constant. Change the three independent child laws one at a time. Their parameter changes have magnitudes |Δt|/3 each and the three bounds add. No factor (1+O(1/U)) is multiplied in this step.

The bottom mean squared error is O(1/U²) by displacement and the tail bound of ONE-115. Applying independent replacement variance bounds to the 3^r bottom estimates gives V_r≤3^r V₀. To see this, condition successively on the independent inputs and sum the squared martingale differences. Each is bounded in expectation by half the expected squared output change on replacing its input independently, at most the input variance by the individual Lipschitz bound.

At angle zero the children have angles 0,A,A with A=2π/3. For any estimates x,y,z in that order, the sorted output is at most x+|y−z|, by checking the three possible positions of x. Thus

    G_{r+1}(0) ≤ G_r(0) + √(2V_r).

At angle π the two equal angles are π/3. Reflecting the numbers about π/2 gives the analogous inequality for π−G_{r+1}(π), without assuming any reflection symmetry in the noise. Summing the geometric standard deviations bounds both endpoint biases by O(3^(r/2)/U). The Lipschitz estimate for the mean now sandwiches G_r(t) between G_r(π)−(1+O(1/U))(π−t) and G_r(0)+(1+O(1/U))t. Hence the same bias order holds for **every** t.

## ONE-119 | Optimal estimation of the continuous folded phase

The sorted estimator therefore has mean squared error O(M/(sρ²)) uniformly for angle f(nθ), capped by π². This extends from equal per-parent sample sizes to m raw independent readings by using s=⌊m/(2M)⌋ observations from each parent when available. If m is at least a constant times n²/ρ², the missing-parent probability M exp(−m/(8M)) is O(n²/(mρ²)) and flooring costs a constant factor. Below that range a constant estimator suffices for an order bound.

Conversely use two angles θ=0 and θ=t/n with t a small constant times min(1,n/(ρ√m)). The square-root bound of ONE-115 keeps their m-sample variation below 1/2 even with true labels. Thresholding any estimate at t/2 turns an error in distinguishing them into a squared loss at least t²/4. Thus the minimax squared error for the folded phase is

    Θ(min(1, n²/(mρ²))).

This is for the cosine family, with n=3^h, m≥1 and common amplitude 0<ρ≤1. The regularized estimator needs no input amplitude. Its bottom histogram tree and the independent selection of observations use only the nested equivalence relations. The result reconciles the tiny first visible probability with the much lower cost when identities persist across all observations.

<a id="sam115one120"></a>

## ONE-120 | The whole phase test becomes the sign of an integer

The sorted rule needs no floating angles to decide the half-click question at amplitude one. For bottom counts X,Y,Z take the pair

    (a,b)=(2X−Y−Z, Z−Y),    meaning a+b√(−3).

Cube it and take the absolute value of the second coordinate. Its angle in [0,π] is precisely the bottom folded angle. Send a zero vector to (1,0) by convention. Sort each group of three rays in this upper half-plane by determinant sign, putting positive real before negative real when the determinant vanishes on the axis. Multiply the two extreme rays and the conjugate of the middle ray. Its argument is a−b+c in angle notation and already lies in [0,π]. Continue to the root. A negative first coordinate selects the shifted wave. A zero first coordinate gives a threshold tie, here assigned to the unshifted wave.

Multiplication uses the integer matrix with rows (a,−3b),(b,a). SAMcalc balanced_matrix_product and balanced_dot_product at scale zero handle products and determinant comparisons. Dividing each resulting pair by its positive gcd controls size without changing the decision. This is a composition over a quadratic integer ring represented by ordinary matrices. No operation is added to the engine.

Run `python3 -B rays.py` (rays.txt, simulation part needs Python 3.12). All permutations of each of 125 bottom triples on {0,…,4} gave the same reduced pair. One randomly relabeled trial per hypothesis and size, at s=64M and sizes 9 through 6561 in powers of three, agreed with the floating folded rule to within 10^(−8) radians and gave the correct decision in all fourteen cases. At 6561 leaves the larger output coordinate used 69,279 bits for the first wave and 68,809 bits for the second.

### Standalone Python example

For a copy of the report without the companion scripts, save the supplied SAMcalc 3.0 module as `samcalc_v3_0.py` in the working directory. The following is the decision part of rays.py with the small definitions from tree.py included. The input rows come from nine0.json and nine1.json. Group rows by shared parent in consecutive triples at each higher level. Use a nonempty power of three rows.

```python
"""Integer-only half-click decision, no trig, no division for angles."""
import samcalc_v3_0 as sc
B=lambda n:sc.TernaryBall.from_int(n,0)
def integer(x):
    assert x.lo==x.hi and x.scale==0
    return x.lo
from functools import cmp_to_key
from math import gcd
def mul(*pairs):
    M=sc.balanced_matrix_product([sc.BallMatrix.from_fractions([[a,-3*b],[b,a]],0) for a,b in pairs])
    a,b=[integer(r[0]) for r in M.rows]
    g=gcd(a,b)
    return a//g,b//g
def bottom(r):
    x,y,z=r
    v=(2*x-y-z,z-y)
    if v==(0,0):return 1,0
    a,b=mul(v,v,v)
    return a,abs(b)
def compare(v,w):
    a,b=v
    c,d=w
    s=integer(sc.balanced_dot_product([B(b),B(-a)],[B(c),B(d)],scale=0))
    if s:return s
    if b==d==0:return c-a
    return 0
def merge(r):
    u,(a,b),v=sorted(r,key=cmp_to_key(compare))
    A,C=mul(u,(a,-b),v)
    assert C>=0
    return A,C
def infer(rows,trace=False):
    v=list(map(bottom,rows))
    if trace:print('rays',v)
    while len(v)>1:
        if len(v)%3:raise ValueError('expected power of three')
        v=[merge(v[j:j+3]) for j in range(0,len(v),3)]
        if trace:print('rays',v)
    a,b=v[0]
    return int(a<0),a,b

print(infer([(3,105,84),(127,38,27),(110,5,77)]))
print(infer([(127,13,52),(14,57,121),(96,96,0)]))
```

The retained outputs in rays.txt give the decision followed by the two reduced coordinates.

    (0, 6837649560, 3000175597)
    (1, -1101455650, 130584069)

## ONE-121 | Two nine-leaf decisions to reproduce by hand

The sampled rows in nine0.json are (3,105,84),(127,38,27),(110,5,77). They give bottom rays (−25010,9639),(272727,48950),(−17641,13860). The other rows in nine1.json are (127,13,52),(14,57,121),(96,96,0), giving (6426,6175),(89775,147232),(−1,0). Combine the extremes first and reduce. The two resulting real-coordinate decisions are ordinary Puck arithmetic.

    (-8236389420)*(-17641)-3*(1404576053)*(-13860)
    (-6426)*(89775)-3*(-6175)*(-147232)

Expected signs are positive and negative respectively. The first result is 203700418041960 and the second −3304366950. Run `python3 -B raypuck.py` (raypuck.txt) for the local SAMcalc evaluator with the same expressions. Run `python3 -B raylive.py` (raylive.txt) for the operands of a separate block-diagonal product. Live GEN3_COMPLEX_PRODUCT at 128 bits, key ONE_RAY_SIGN (ray.return), returned these exact real entries together with second coordinates 89378231210227 and 391752207. Dividing the pairs by 29791 and 3 gives the two reduced outputs of rays.py. The live check starts after the extreme pairs have been combined.

## ONE-122 | Exact rational nine-leaf witnesses reduce to integer circles

For rational weights, a pair hiding until nine would have equal parent masses by ONE-110, hence each mass is 1/3. Center each row around 1/9 and clear a common denominator. Each triple has sum zero, hence up to permutation and reflection is (a,b,−a−b) for 0≤a≤b. Its square sum is 2H with H=a²+ab+b², common across all six rows by ONE-110. Up to a common affine change with nonzero slope, the child product is the signed integer ±ab(a+b). Two distinct unordered triples of such products must have the same sum and sum of squares. Conversely any such pair at one H yields rational trees hiding until nine by adding 1/9 to sufficiently small common rational multiples of the centered rows and applying ONE-110. Equality of the third elementary coefficient as well would make the two product lists identical. This gives an exact equivalence.

The first search circles.py (circles.txt) looked for a reflection match by finding two positive magnitudes summing to a third through H=100000. It found none. The more general rational.cpp search (rational.txt) visits all 0≤a≤b with 1≤H≤100,000,000 and signs, and compares all triples with repetition in buckets with at least three product values. Two values cannot hide the multiplicity at a fixed sum. Sorted pairs of exact sums and squared sums had no duplicates among 668,976,772 tested triples across the search. The largest bucket contained 64 distinct products. Reproduce by `g++ -std=c++17 -O3 rational.cpp -o rational` and `./rational 100000000`. This independent combinatorial search uses 128-bit squared sums. The unbounded rational existence question remains open here.

## ONE-123 | A single randomized event can encode an entire finite tree

Assume each leaf mass is an integer divided by a known D. We can ask a **single yes/no question** on N readings and recover the complete anonymous tree from its exact yes probability. This compresses the list of statistics at a cost in precision. It does not claim one observed bit identifies a tree.

Begin each leaf with its numerator code C and upper bound M=D. At a parent with b children of common bound M use

    K=(M+1)^b,    C_new=∏ᵢ(K+Cᵢ),    M_new=(K+M)^b.

Every elementary symmetric coefficient of the Cᵢ is below K because their sum including the constant one is at most K and there are other terms when equality holds. In base K the digits of C_new thus give all coefficients of the polynomial ∏(z+Cᵢ). Recovering its roots gives all child codes unordered, including repetitions. Recurse.

To see the event interpretation, assign one independent draw to each leaf slot in a nominal tree. At the leaf the test asks whether the draw matches the slot name. At each parent for each child independently accept that child automatically with probability K/(K+M), otherwise use its test. Require all children to accept. Conditional on a fixed naming, the tests use disjoint draws and independent randomization, giving probability C_new/M_new inductively. Only the unlabeled pattern need be observed. Assign uniform random names without replacement at every node, including vacant slots, then apply the test. Conditional on any original labeled sample tuple this has the distribution of an independent uniform tree relabeling. The code is invariant under every such relabeling. Thus averaging preserves exactly the same probability.

**Precision and decoding.** At fixed branching b the bit length of the final bound is O(N² log(D+1)) by iterating log M_new ≤ b² log M + O_b(1). Absolute error below 1/(2M_root) suffices by rounding. For b=3, D=11, N=9 the bound uses 291 bits. Two demonstration probabilities both exceed one minus 2·10^(−21). This motivates the smaller finite tests below.

Run `python3 -B scalar_tree.py` (scalar_tree.txt). SAMcalc balanced_product constructs codes. For integer root recovery without a supplied grid, evaluate all derivatives of ∏(t−Cᵢ) at an integer u by balanced_polynomial. Their sign variations after omitting zeros count roots greater than u by Descartes' rule: after removing zero roots of the translated polynomial, variations for positive and negative arguments sum to at most the remaining degree, and all roots are real. Bisect the integer interval with counts, retaining multiplicity. This decoded ((0,0,3),(0,1,2),(0,1,4)) and ((0,0,0),(0,0,0),(0,1,10)).

### ONE-123A | The lowest digit is the product

An initial implementation read the lowest digit as the first elementary coefficient and failed the next-level leading-digit assertion (reversed_tree.py, reversed_tree.log). The lowest digit is the product.

## ONE-124 | Use a decay solver to recover branching structure

The same code gives a second route on a supplied finite grid. Shift child codes by one and divide by M+1 so every candidate lies in (0,1]. The power sums over children are now an exponential mixture indexed by the **power**, with multiplicities as positive weights. No physical time series is needed. From the elementary coefficients compute the shifted elementary coefficients by expanding ∏((z+1)+Cᵢ). Newton's identities supply the first b integer power sums starting at order zero. SAMcalc LinearRecurrence extends these to 2b terms before normalization by (M+1)^j. This synthesizes algebraic consequences of the original N-copy test. SAMcalc recover_decays tries increasing distinct counts against the grid of all possible children, verifying every synthesized term. Two mixtures of at most b points agreeing through 2b−1 have identical weights on their union by the Vandermonde determinant.

In scalar_tree.py the second input returns code 5159780352 twice and 5192643456 once, correctly recognizing two empty parents. The first input gives three distinct codes. The two routes agree. This is a useful way to exploit the built-in positive decay solver even when the hidden objects are repeated probability distributions.

## ONE-125 | Four readings suffice on the elevenths grid

Take exactly two levels of three branches, leaf probabilities nonnegative integer multiples of 1/11. Sort each triple and then the three triples. There are 416 sources. Sort each observed nested count shape in the same way including zeros. A shape at r draws has probability numerator over 11^r computed as follows. Sum over distinct permutations of its three rows, then independently over distinct permutations within each row, the product of the source entries raised to the assigned counts. Multiply by r! divided by the product of count factorials. This sums disjoint ordered strings exactly.

Run `python3 -B smallorder.py` (smallorder.txt, minimal.json). The 3,6,12 shapes at r=2,3,4 respectively give 241,415,416 distinct probability vectors. The only unresolved pair at three is

    ((0,0,2),(0,1,3),(0,1,4))   and   ((0,0,4),(0,1,1),(0,2,3)).

Thus the full law first suffices at four, even when the original draw order is available since all positional patterns of the same shape have equal probability.

## ONE-126 | One deterministic yes/no question based on sorted counts

For the same 416 sources and the **exact probability of a single deterministic event of the shape**, the sharp order is six. A first search on nine readings (onebit.py, onebit.txt, onebit.json) already found a working subset on its first try. Among 1000 fixed-seed trials the largest minimum numerator gap was 22278 over 11^9 with 82 accepted shapes. It uses the order of shapes.json from ONE-112.

To lower the cost, bitorder.py writes the integer matrices for r=4,5,6 in lexicographic shape order (mask4.txt, mask5.txt, mask6.txt). bitorder.cpp enumerates every four- and five-draw subset up to complement by toggling one column in Gray order. No injective sum in 2048 and 1,048,576 trials respectively. At six, 29,422 of 100,000 pseudorandom masks worked. The retained mask 8932963120080031815, using low bit j for zero-based shape j, gives minimum numerator gap 52 over 11^6. positions.py and test6.json check it by a SAMcalc matrix product, with numerator 1109443 for the first input of ONE-123. The search optimizes only among the tried six-draw masks.

## ONE-127 | Order can save a reading

If the binary test also knows **which positions** match, a deterministic question needs only five draws. For shape j let mⱼ count its positional nested partitions, obtained by enumerating the 9^r possible strings and deduplicating the two ordered equality matrices within each shape (positions.py). They are equiprobable. Any deterministic positional rule therefore amounts to choosing an integer hⱼ between zero and mⱼ, accepting that many of the partitions. For reproducibility use the first hⱼ in lexicographic order of the flattened parent matrix followed by the leaf matrix.

At four draws the multiplicities are (1,4,3,6,4,12,4,3,6,3,6,6). With h₀ fixed to zero by complementation, order4.cpp traverses all 249,704,000 possibilities by reflected mixed-radix enumeration, updating counts by one column divided by its multiplicity. No sum separated the 416 sources (order4.txt). At five draws pick5.py found a working choice, checked by SAMcalc. The vector in pick5.txt and test5.json has minimum numerator gap two over 11^5. The example numerator is 95585.

## ONE-128 | A trit buys the last reading

Return to four observations. A single fair trit is sufficient for an identifying yes/no event when only the sorted counts survive. A fair coin is insufficient. The rule can be stated without a table. Ignore zero counts.

| Shape of the four observations | Probability of yes |
|---|---:|
| All on one leaf | 1/3 |
| Same parent, two leaves with counts 3 and 1 | 1 |
| Same parent, two leaves with counts 2 and 2 | 2/3 |
| Parent counts 3 and 1, larger group split 2 and 1 | 2/3 |
| Parent counts 3 and 1, larger group split 1,1,1 | 1/3 |
| Anything else | 0 |

For the source ((0,0,3),(0,1,2),(0,1,4)) divided by 11 the probability is 5563/43923. Each of 416 sources has a different numerator, minimum spacing two.

### ONE-128A | A deterministic ternary output

With four draws a trit can also be the **output** without any randomization. Return the shape label in the vector (2,2,1,1,0,2,0,1,0,2,0,2) using the lexicographic shape ordering in ternary_test.txt. The first two independent output probability coordinates identify the source.



### ONE-128B | A coin works if draw positions survive

If positions survive, a fair coin now suffices for binary output. In each shape accept the first hⱼ pairs of positional partition and coin face in lexicographic order. Use h=(1,6,6,12,1,20,8,0,5,5,1,0). The same source gives 7227/29282, and the minimum numerator gap is two.

**Evidence.** fourways.py (fourways.txt, fourways.json) found the ternary-output vector but no positional coin in 100,000 random choices. coin.cpp (coin.txt) found one on iteration 1,366,198 of a separate sequence. dice.cpp (dice.txt) checked every one of the 531441 sorted-shape coin rules and found no success, then found the displayed trit rule after 6098 steps of its traversal. This exhausts probabilities 0,1/2,1 for a single independent fair coin, without restricting how the face is interpreted. ternary_test.py constructs both binary vectors by a SAMcalc BallMatrix multiplication and retains the complete lookup tables in ternary_test.json. The claims are about exact probabilities, not a four-observation estimate of those probabilities.

### Reproduction for ONE-125–128

Run `python3 -B coincide.py` before the following. The finite subset enumerations use C++17 because neither menu provides these combinatorial traversals. The interpreter and compiled stages are separate. All arrays are regenerated locally.

    python3 -B onebit.py
    python3 -B smallorder.py
    python3 -B bitorder.py
    for f in bitorder order4 coin dice; do g++ -O3 -std=c++17 "$f.cpp" -o "$f"; done
    for r in 4 5 6; do ./bitorder < "mask$r.txt"; done
    for f in order4 coin dice; do ./"$f" < mask4.txt; done
    python3 -B positions.py
    python3 -B pick5.py
    python3 -B fourways.py
    python3 -B ternary_test.py

## ONE-129 | How many levels must a bottom sensor transmit?

Take amplitude one and balanced sampling of s=C M independent draws per bottom parent, M=n/3, C sufficiently large. Round each bottom folded angle **independently** to the two neighboring multiples of π/K with probabilities preserving its mean. The decoder now sorts integer triples, passes up smallest minus middle plus largest and tests against K/2. Taking K a sufficiently large constant times √M suffices for error below 1/3 on the two waves.

Indeed the rounding kernel takes any 1-Lipschitz test function on the angle grid to its piecewise linear interpolation, still 1-Lipschitz. It preserves the bottom mean and adds at most (π/K)² to its variance. The proof of ONE-117–118 thus gives root mean squared error O(M/s+M/K²). The number of bits describing an angle is only about half the logarithm of M in base two. The real-coordinate sign in ONE-120 is a complementary route when an exact decision on given histograms is wanted.

## ONE-130 | Extract phase trits by integer cubing

Here is a fully discrete version using K=3^p. Compute a fine bottom angle on a grid of denominator H=K², then send its numerator plus a uniform integer in 0,…,K−1 divided by K with remainder discarded. The sent integer lies in [0,K]. Its conditional mean divided by K is the fine fraction. The finite approximation couples to ideal unbiased rounding with expected absolute error at most the fine angle error, by using the same uniform dither. The combining function is 1-Lipschitz separately, so total expected error from a bottom approximation of order 1/H is O(M/K²), sufficient by Markov's inequality with a large enough constant.

In units of π, a ray (a,b), b≥0, has angle x in the first third if a≥b, last if a≤−b, middle otherwise, using either adjacent convention at a tie. Cubing and reflecting into the upper half-plane gives x′=f(3πx)/π. The three formulas for x are x′/3, (2−x′)/3 and (2+x′)/3. Compose 2p such inverse steps and round the final residual angle to zero or one by real sign. Even exact cubing can grow costly. After each cube divide both coordinates by the larger absolute coordinate and round after multiplying by H. This scaled ray has length at least H in the complex embedding and the displacement is at most one. The angular change divided by π is at most arcsin(1/H)/π≤1/(2H). Each such change is contracted by the inverse steps, with weights 1/3,1/9,…, regardless of subsequent sector choices. The total error including the final half-step is at most 3/(4H). Each later cube therefore needs only O(log K) bits per coordinate, after processing the original counts.

Run `python3 -B quant.py` (quant.txt, Python 3.12). For 220 sorted count triples from 0 through 9 at each fine depth 2,4,6,8, observed maximum deviations from point angles in fine grid units were 0.5120,0.5079,0.5,0.5 rounded. In one simulated trial for each hypothesis at n=9,27,81,243,729 the bounded-integer implementation decided all ten correctly with p=⌈log₃(M)/2⌉+1. For n=729 the two integer outputs were 30 and 64 against a threshold of 81/2.

## ONE-131 | The square-root price is sharp for ordinary thresholds

Suppose each bottom parent reports a cell of **one common interval partition** of its estimated angle with at most K thresholds. The partition may be drawn independently of the data and revealed, and common randomized monotone calibration can be implemented by threshold randomization. The following lower bound also allows independent threshold sets with the same distribution at every parent. Use amplitude one, s=CM at fixed C>0, and any local angle proxy based on those draws with uniform tail ≤A exp(−c s u²) for error exceeding u. The proxy can use independent local randomness. With K=o(√M) the two waves have vanishing total variation in these reports, even revealing parent identities. In particular fixed success bounded above chance requires K=Ω(√M). The proxy is formed before threshold randomization, with the same tail bound conditional on thresholds. ONE-129's independently randomized rounding meets the upper order under these assumptions.

Here are details of the information bound. Vary the root angle α from 0 to π. The M true bottom angles t are f((α+2πj)/M), one per interval of length π/M. Each changes with speed 1/M off the endpoints. Use local canonical order or the fixed actual order along these paths. The sum of squared derivatives of category probabilities divided by probabilities (Fisher information in t) is bounded by an absolute constant, using sin² u/(1+cos u)≤2, hence ≤C₁s for s draws. Passing to reports cannot increase it, since the new log derivative is the conditional expectation of the original score. Zero probabilities at endpoints are handled by limits.

In the interior [η,π−η] each categorical probability is bounded away from zero for fixed η>0. The score W for s draws has mean zero and fourth moment O_η(s²) by independence. At distance d from the nearest threshold, a report differs from the noiseless interval only on an event of probability r≤A exp(−csd²). The information carried by all exceptional outputs is bounded by E[W² 1_exception]≤O_η(s)√r by Cauchy–Schwarz. For r≤1/2 the ordinary output contributes at most this much again by the zero total score and Cauchy–Schwarz. For r>1/2 use the original bound. Thus interior information is O_η(s exp(−c′sd²)).

For each threshold the Gaussian envelope sums over the angular grid to O(1+M/√s) by interval counting. The two endpoint strips contain O(ηM+1) nodes. Add information for independent sensors, multiply by 1/M² for the parameter change and average over any revealed threshold design. The result is bounded uniformly by

    O_C(η+1/M) + O_{C,η}(K/√M).

This argument uses equal marginal threshold laws to sum over the whole grid, or simply one fixed common partition. If the random design is shared, condition on it first. The Euclidean length of the square-root probability path is the integral of half the square root of its information, bounding endpoint variation. Let M grow then η decrease. This gives the claim. It is a bound for ordered intervals on a local angle, leaving room for a different kind of sensor.

## ONE-132 | One bit per bottom parent by asking a periodic question

The threshold lower bound is specific to interval readouts of local angles. **A single randomized bit per bottom parent is enough** at the same order of total samples, if the question can alternate across the circle. Here is a construction for amplitude one. The sensors are local, their transmissions are simultaneous and independent, and the receiver knows the unlabeled grouping of the bottom parents. No bottom sensor knows where it is in that tree.

Choose k a power of three and r=3k. Within one sensor assign arbitrary local names j=0,1,2 and draw a common direction t uniformly on the circle, independently at each sensor. On each of s observations of local child j, mark a success with probability

    (1+cos(t+2πj/3))/2.

Conditional on t, the number L of successes is binomial with parameter p(ψ−t) where p(u)=(4+2cos u)/8. This follows by multiplying the two cosine factors and summing over j. Send a sign with conditional mean h_L cos(rt), where h_l∈[−1,1] is a precomputed table. A sign with mean v takes value +1 with probability (1+v)/2. Averaging over t and using evenness gives exactly

    E sign = λ cos(rψ),
    λ = Σ h_l W_l / 8^s,
    W_l = binomial(s,l) [z^(s+r)] (z²+4z+1)^l (−z²+4z−1)^(s−l).

The coefficient is the cosine Fourier integral of the binomial mass, since z=exp(iu). The integral can equivalently use a uniform finite direction grid of size greater than s+r by geometric summation. Rotations of the three child names change ψ by multiples of 2π/3 and reflections negate it. Both leave the transmitted law invariant since r is divisible by three.

Choose h_l=sign(W_l), taking zero at ties, to maximize λ in this rule. It remains bounded below by a positive constant for s≥C r². For a quick bound consider the competing table

    h_l = cos(r arccos(clip(4l/s−2,−1,1))).

On angles u bounded away from 0 and π modulo 2π, the distance of the estimated angle from f(u) is bounded by a constant times |l/s−p(u)|, using the bounded slope near the true point and the trivial bound π farther away. Thus the expected error in the cosine is O(r/√s) there. The excluded arcs may be taken a small fixed fraction, and the target cosine squared integrates to 1/2. For a sufficiently large C this gives λ≥1/4, hence also for the optimal table. ONE-135 below gives the exact asymptotic response.

The k bottom parents under one ancestor k-fold higher in leaf count all satisfy cos(rψ)=cos φ, where φ is that ancestor's angle in ONE-115. Indeed each jump up a level triples the folded angle. Thus we have obtained **k independent signs with common mean λ cos φ at each of M/k nodes**. This is the mechanism that replaces local resolution by a deliberately repeated signal.

## ONE-133 | Assembling the one-bit tree

Write M′=M/k=3^J. Choose k the smallest power of three with k²≥A M for a sufficiently large constant A. For large M it divides M, is O(√M), and supplies at least A M′ signs per new bottom node. Apply the upward pilot construction of ONE-115 on this shorter tree. Here are the changes needed for the new local law.

Split the k signs into independent batches of sizes s_l=⌈C(l+1)^8 3^(J−l)⌉, l=0,…,J. Their sum is ≤A M′ for suitable A. Use the bottom estimate arccos(clip(mean sign/λ,−1,1)). At all angles its error exceeds u with probability ≤2 exp(−c s_l u⁴), since two cosines separated in angle by u differ by at least 1−cos u≥2u²/π². For the first bottom pilot use a **fixed** δ_J=π/100. At the other depths retain δ_l as in ONE-115. The bottom simultaneous failure probability is at most 2M′ exp(−c′ C(J+1)^8). The discarded fraction bound remains below 3/4, since at most 4/100 is added. At a retained bottom angle bounded away from both endpoints, the inverse map has bounded first and second derivatives on a fixed neighborhood. Taylor expansion of the sample mean gives bias O(1/s_l) and the same sub-Gaussian tails as in ONE-115, bounding excursions outside that neighborhood by the exponential tail. Consequently the fresh-batch averaging proof applies above those bottom nodes, with total error below 1/3 for suitable constants. This part uses the exact known λ from the table.

Each original sensor uses s=⌈C₀(3k)²⌉ draws, thus O(M²) in total. Ordinary sampling can supply the counts by the same binomial bound as ONE-115. If each sensor is limited to O(M) draws and only its own data, even revealing the labels for the lower bound shows Ω(M) contributing sensors are necessary. Each local probability law changes by squared square-root distance O(1/M²) per draw and summing over o(M) such sensors still gives o(1) total squared distance. This last assertion assumes a fixed subset of contributing sensors, with no data-dependent signaling by silence.

## ONE-134 | Compile the best periodic question with one polynomial convolution

Let f_i be the coefficient of z^r in (4+z+z⁻¹)^i. It is zero below r and f_r=1. Integrating twice by parts against cos(ru), using g=4+2cos u, g″=4−g and (g′)²=−g²+8g−12, yields for i>r

    (i²−r²) f_i = 4i(2i−1) f_{i−1} − 12i(i−1) f_{i−2}.

Expanding the failure factor gives

    W_l = Σ_{i≥l} (−1)^(i−l) binomial(i,l) binomial(s,i) 8^(s−i) f_i.

Take the reversed sequence with entries f_i 8^(s−i) s!/(s−i)! and convolve with (−1)^j s!/j!. Entry s−l divided by s! l! gives W_l. Thus one SAMcalc convolve compiles all s+1 choices at once. This counts polynomial calls, with large factorial coefficients included in the work.

### ONE-134A | An extra factorial

An initial extra s! in the divisor failed the exact-divisibility assertion (squarefactor.py, squarefactor.log).

Run `python3 -B harmonic.py` (harmonic.txt). Independent balanced products of the two displayed quadratic polynomials matched every coefficient for s=3,…,12 and 1≤r≤s. For k=3 and s=81 the positive runs start at 14,27,41,55,68 and λ≈0.04018869113. The exact ratio is retained. At k=9 and s=729, λ≈0.03332148034. These finite results concern the local sensor response. The one-bit tree construction is an order argument.

## ONE-135 | The response curve of the one-bit sensor

When r→∞ and s/r²→c in (0,∞), the exact optimum in ONE-132 tends to

    (2/π) exp(−1/(2c)) erfc(√(3/(2c))).

Here erfc(x)=(2/√π)∫_x^∞ exp(−t²) dt. For example at c=1 the limit is between 0.032150878735 and 0.032150878738. At c=3 it is between 0.170994508606 and 0.170994508607. Run `python3 -B response.py` (response.txt) for SAMcalc integrate with 1024 Simpson panels, 96 trits and bound 16a⁴+48a³+12a² on the fourth derivative of exp(−ax²) on [0,1], a=3/(2c), after changing variables in the complementary integral.

**Derivation.** With u uniform on [0,π], p=p(u) has density w(p)=2/(π sin u) on (1/4,3/4). Write u(p)=arccos(4p−2). Let q=l/s stay in a compact interior subinterval. The weight W_l/8^s equals the integral of binomial probability times w(p) cos(r u(p)). Uniformly there,

    W_l/8^s = [w(q)/s] cos(r u(q))
              · exp(−r² q(1−q) u′(q)²/(2s)) + o(1/s).

For clarity, put p=q+x/√s. The binomial kernel has integral 1/(s+1) on [0,1] by elementary integration. Relative to its maximum at q its log is s[q log(p/q)+(1−q)log((1−p)/(1−q))]. The second derivative in p divided by s is ≤−1, giving domination by exp(−x²/2). On bounded x, Taylor expansion gives −x²/(2q(1−q))+O(|x|³/√s), uniformly on the compact set. Thus after normalization the scaled density converges to the centered Gaussian with variance q(1−q). Outside a fixed interior neighborhood the exponential bound absorbs even the integrable singularities of w. The oscillatory phase advances by r x u′(q)/√s+o(1) on bounded x. The Gaussian cosine integral gives the stated formula. Discarded boundary and exterior l/s values have arbitrarily small total absolute weight as the compact interval expands, by conditioning on p and using binomial concentration.

Upon summing absolute values the mesh error on a compact interval is O((1+r)/s) by bounded derivatives. In the integral over u the rapidly oscillating |cos(ru)| averages to 2/π by partition into periods. Since q(1−q)u′(q)²=1+3/sin²u, the remaining normalized integral is ∫₀^π exp(−a/sin²u) du/π. Its derivative in a is −exp(−a)/√(πa) by substituting cot u, and its value at zero is one. This is erfc(√a).

## ONE-136 | The alternating rule has exactly r sign changes

For 1≤r≤s, delete zeros from the ordered list W₀,…,W_s. It has precisely r sign changes, ending positive. Indeed its sum against any polynomial of degree less than r in l vanishes, since binomial moments are polynomials in p of no greater degree and cos(ru) is orthogonal to lower harmonics. Fewer changes would allow a polynomial with a zero between each successive sign run and hence a strictly positive inner product. The last coefficient is positive by expansion of (4+z+z⁻¹)^s.

For the reverse bound consider the continuous function

    F(t)=∫₀^π (1−p(u))^s [p(u)/(1−p(u))]^t cos(ru) du.

Its integer values have the signs in question. More than r changes give r+1 distinct real zeros t_i. A nontrivial linear combination of the r+1 powers x^(t_i) can be made to vanish at the r positive odds x corresponding to the zeros of cos(ru), by solving r homogeneous equations. It has no other positive zeros and all are simple. Divide by the lowest power and apply Rolle's theorem to the derivative recursively to bound total positive multiplicity by r. The combination can therefore match the sign of cos(ru) on the whole interval. Integrating contradicts F(t_i)=0.

For any table h_l in [−1,1], its binomial average H(p) has total variation at most Σ |h_{l+1}−h_l| on [0,1], by differentiating the Bernstein polynomial and integrating each basis term. Integration by parts against cos(ru) bounds |λ| by that sum divided by πr. Thus an alternating sign table with o(r) transitions cannot keep constant response. Also the score bound |dH(p(u))/du|≤√s |p′(u)|/√(p(1−p))≤√s/2 gives |λ|≤√s/(2r). The quadratic draw scale is necessary for constant response in this sensor architecture.

## ONE-137 | A one-direction grid error and its control

Run `python3 -B angular_check.py` (angular_check.txt). SAMcalc native_pi, native_cos and balanced_sum at 160 trits sum the conditional binomial response on a direction grid. For (s,r)=(9,3),(27,9),(81,9) with s+r+1 equally spaced directions, intervals overlapped λ cos(rψ) at ψ=0,π/7,π/9. At exactly s+r directions and ψ=0 every test gave disjoint intervals. The top harmonic aliases to a constant. In the last two cases even the printed 16-decimal enclosures look identical, but the internal endpoints separate.

### ONE-137A | Outward formatting

The first run (angular_format.py, angular_format.log) requested a scientific formatter absent on TernaryBall. The corrected code uses outward integer endpoint rounding.

## ONE-138 | Generate the table with four recent weights

The convolution in ONE-134 clears large denominators. A second SAMcalc composition streams the coefficients with a fixed number of previous integers. Define

    F_j(z) = average over u of [A+B cos u]^j cos(ru),
    A=4(1+z),    B=2(z−1),    q=z−1,    D=A²−B²=12+40z+12z².

Then F=F_s=Σ W_l z^l. The same integration by parts gives (s²−r²)F=A s(2s−1)F_{s−1}−D s(s−1)F_{s−2}. Since q(A′+B′ cos u)=A+B cos u−8, differentiation eliminates the two lower powers. The result is

    C₂ F″ + C₁ F′ + C₀ F = 0,
    C₂=D q²,
    C₁=q [8(2s−1) A−2(s−1)D],
    C₀=64(s²−r²)−8s(2s−1)A+s(s−1)D.

Start with W₀=(−1)^r f_s and W₁=(−1)^r s(8f_{s−1}−f_s) from ONE-134. Equate the coefficient of z^j, solving for W_{j+2} by dividing by 12(j+1)(j+2). Only W_{j−2} through W_{j+1} are needed. This takes O(s) arithmetic operations and O(s) working bits if emitted weights are consumed immediately. Their magnitudes are bounded by 8^s, with polynomial factors during the update. The integer operations themselves grow with s. The recurrence coefficients vary, so the fixed-coefficient LinearRecurrence interface cannot express this update directly.

Run `python3 -B fastsensor.py` (fastsensor.txt). SAMcalc convolve builds the small operator polynomials and balanced_dot_product updates each integer coefficient. Every weight matched the factorial convolution for 1≤r≤s≤24. For r=3,9,27,81,243 with s=r² the measured optimal responses decrease from 0.07811844 to 0.03216778, approaching ONE-135's c=1 limit. The final 59,050-entry stream had exactly 243 sign changes.

## ONE-139 | Where the compiler saves work

Run `python3 -B timing_sensor.py` (timing_sensor.txt) for three wall-clock trials of each method per case, excluding imports and printing, including materialization of both exact tables. These timings describe the run machine. The complete integer vectors agreed at every size.

| s | r | Largest weight bits | Factorial convolution median seconds | Recurrence median seconds |
|---:|---:|---:|---:|---:|
| 27 | 9 | 69 | 0.000162 | 0.000366 |
| 81 | 9 | 235 | 0.001087 | 0.001026 |
| 243 | 9 | 721 | 0.049035 | 0.003124 |
| 729 | 27 | 2175 | 2.012945 | 0.010394 |
| 1458 | 27 | 4363 | 21.320512 | 0.025095 |

At 1458 observations the ratio of medians was about 850. The recurrence avoids factorial-scaled packed digits, paying for a sequence of variable-coefficient dot products with exact small-divisor updates. Keeping the whole returned list costs more space than streaming its signs. No precision tuning is needed for either path because these are exact integers.

## ONE-140 | A portable dial

Open dial.html offline in a browser supporting JavaScript BigInt. Shift the wave, switch from eight to nine readings, select any ninth-order shape, relabel either saved sample and try a four-draw decoder. The page contains its own data. The plotted wave uses floating trigonometry. The ray decision uses exact integers. The four-draw answer is recomputed by summing all 9⁴ ordered observations. Its lookup uses the SAMcalc outputs from ONE-128.

Rebuild with `python3 -B build_dial.py` from the retained inputs and run `node check_dial.js` (Node 22.24.0 here). All 416 numerators, the absolute sum over 175 shapes and 2592 sample relabelings passed.

### ONE-140A | Mock field type

The first mock input object stored numbers directly, unlike a browser value property, and its string comparison failed (old_mock.js, old_mock.log). With string conversion the test of event handlers passed (check_dial.txt).

### ONE-140B | Layout inspection unavailable

A headless Firefox run produced no image and exited with a segmentation fault on explicit retry. The visual layout has not been inspected here.

## ONE-141 | The number of interchangeable leaves controls local precision

How much does a name reset cost? Return to any fixed finite regular tree of ONE-106 with N≥2 leaves. Write G for all sibling permutations, including those inside descendant subtrees. Compare two probability trees by

    d(x,y)=min_{g∈G} ||x−g y||∞.

At a fixed reference x, let D be the largest number of leaves interchangeable under symmetries that preserve **all** of x. Compute this by grouping isomorphic weighted child trees at each node. For each child type multiply its multiplicity by its own largest orbit size, then take the maximum. A single leaf has orbit size one. Thus a uniform nine-leaf tree has D=9. A tree with nine distinct masses has D=1. In contrast, merely counting the number of equal masses ignores which subtrees can actually be exchanged.

For two unknown trees y,z sufficiently close to x, let δ be the variation distance of their N-reading pattern laws. Then

    d(y,z) ≤ C_x δ^(1/D).

The power is best possible in every fixed neighborhood of x. We first give two ingredients, then the sharpness construction and the corresponding sampling law.

**Colored trees.** Permit an arbitrary fixed coloring of the leaves, restricting G to preserve those colors. For a bounded real vector at the leaves consider all invariant polynomials of degree at most the largest color-preserving orbit size D. It suffices to use the finitely many orbit-averaged monomials of those degrees. If their differences are at most η for two vectors, the vectors match under the colored group to within O(η^(1/D)), with a constant depending on the fixed bound and tree.

Indeed group children by isomorphic colored type and treat types separately. For a type with b children and child orbit maximum d₀, take the complete invariant feature vector of each child through degree d₀. Project these vectors onto a common unit direction and sum kth powers for k≤b. These invariant polynomial differences are O(η) uniformly over the directions since b d₀≤D and the coefficients are bounded. Newton's identities and the disk argument of ONE-15L match the projected lists within O(η^(1/b)). One direction can be chosen to preserve every cross-list vector distance to a fixed factor: avoid the union of b² thin equatorial bands about perpendicular directions to the nonzero differences. Their total spherical measure is below one for sufficiently thin bands. Dimension one is direct. For this direction the matching therefore bounds all matched vector differences as well. Induct inside each child to get O(η^(1/(b d₀))). Combining the types gives the stated result. At a leaf use its coordinate directly. This argument applies to real centered deviations as well as probabilities.

**Localizing at x.** Let H be the subgroup fixing x. Label leaves by their values in x, so the colored-tree assertion applies to H. For any H-invariant polynomial P in a displacement u, a G-invariant polynomial near x can encode its values. The following precise localization also handles arbitrarily small differences between nearby y and z.

Choose a linear functional L separating the distinct points of Gx. On a sufficiently small fixed closed ball about x, the values of L(gu) for g∈H remain in an interval separated from the other orbit images. For a variable source u form the two polynomials in t

    A_u(t) = ∏_{g∈G} (t−L(gu)),
    B_u(t) = Σ_{g∈G} P(gu−x) ∏_{h≠g} (t−L(hu)).

Their coefficients are G-invariant polynomials in u. By ONE-107 all such polynomials are generated by pattern weights of degrees ≤N: each orbit-averaged monomial is proportional to the pattern of its multiset of leaf positions, since every isomorphism of occupied subtrees extends to a tree relabeling. Hence coefficient differences for y,z are O_x(δ) on a bounded set. Integrate B_u/A_u around a fixed small circle enclosing just the first interval and divide by 2πi. This yields |H|P(u−x) by partial fractions even with repeated values. On the circle the denominators are uniformly away from zero. Thus the local invariant differences are O_x(δ). Apply the colored estimate to y−x,z−x. For orbit neighborhoods first align representatives with x. All constants here concern a fixed tree.

## ONE-142 | Attaining the local power and a distinction about testing

In any neighborhood take a strictly positive center x′=(1−γ)x+γ·uniform for small γ>0. This retains exactly H. On a maximum H-orbit of D≥2 leaves, there is an H element acting as a single D-cycle on that orbit. At a group of b equal child trees, rotate those copies, composing on the wrap with the cycle already constructed in one child. This cycles its b copies in one orbit. Use this order to add a wave of amplitude ε with angles 0 versus π/D as in ONE-108, leaving other coordinates fixed. The perturbation is ε cos(θ+2πj/D), with no constant component. All monomials averaged over H of degree below D agree for the two perturbations by the shift argument. Thus every N-reading pattern difference is O(ε^D). Distinct leaf multisets on the orbit force distance at least cε, since one wave attains one and the other has strictly smaller maximum. For small ε any optimizing match stays in H by separation of the finite orbit Gx′. For D=1 just perturb two entries oppositely. This gives sharpness of ONE-141.

The two-unknown bound differs from comparing one nearby tree y to the fixed reference x itself. In that case d(x,y)≤C_x√δ always. Indeed use the localization with P(u)=||u||₂². The square-root power is sharp if some **positive** leaf belongs to a nonsingleton orbit under H. Perturb two such leaves by opposite amounts. Invariance cancels the linear term. Otherwise the bound is linear because each positive coordinate is fixed by H and the sum over all zero coordinates is invariant and nonnegative for y. A point mass is an example where many zero leaves are interchangeable yet comparison to that reference is well conditioned.

## ONE-143 | The sharp cost of forgetting names between panels

Suppose m independent panels each retain all nested coincidences within r independent draws. All names reset between panels. For fixed tree, r≥N, and an unknown source in a sufficiently small fixed neighborhood of x, the minimax accuracy in d at failure probability 1/3 is

    Θ_x( r^(−1/2) m^(−1/(2D)) ).

Here the neighborhood is fixed before varying r,m. Globally the formula holds with D=N. For example at a uniform nine-leaf tree, doubling the draw count in each panel improves the rate by a factor √2. At fixed panel length the corresponding factor requires 512 times as many panels. At a tree with no interchangeable leaves the two ways of allocating observations have the same order. These are fixed-N order statements, with constants allowed to depend on the tree and neighborhood.

**Lower bound.** Use the two perturbations of ONE-142. Reveal even a randomly H-relabelled list of leaf names for each panel, retaining one permutation through that panel. Its coincidence pattern has the desired law. Work relative to r product draws from x′. For a perturbation εv, the likelihood on a list of letters J_i is the H-average of

    ∏ᵢ (1+ε (g v)_{J_i}/x′_{J_i}).

Expand in subsets of positions. Terms on different subsets are orthogonal under the center, by the zero mean in each included position. The two likelihoods agree in all subsets of size below D. Their squared L² difference is at most 4 Σ_{k≥D} binomial(r,k)(C_x ε²)^k = O_x((rε²)^D) for rε² bounded. For D≥2 each perturbation has zero H-average at every coordinate. By geometric averaging the likelihood ratios are at least exp(−C_x rε²) pointwise, using log(1+t)≥t−C t² for small t. Thus the squared square-root distance of the two panel laws is also O_x((rε²)^D). For D=1 compare the center directly with a perturbation, using the center density one. Tensorization over m panels and ε a sufficiently small multiple of the claimed rate keep variation below 1/3, preventing simultaneous accuracy within half the pair separation.

**Observable feature.** On the cube [−1,1]^N with uniform probability measure, choose any representative naming of the observed panel J and compute

    X(t)=average_{g∈G} ∏_{i=1}^r (1+i_unit t_{g J_i}/√r),
    E_y X(t)=F_{r,y}(t)=average_{g∈G} (1+i_unit t·g y/√r)^r.

An arbitrary representative suffices because of the group average. All X have L² norm ≤√e. The average over m panels estimates F to O(m^(−1/2)) in that norm with high constant probability by the second moment. These are finite polynomial features, with inner products integrated by monomial moments as in ONE-16. The calculation can be costly. Its role here is to establish the observation rate.

**Uniform separation.** On the closed neighborhood from ONE-141, and globally with D=N, we claim for all r≥N

    ||F_{r,y}−F_{r,z}||₂ ≥ c min(1,(√r d(y,z))^D).

For each bounded r range this follows from norm equivalence on polynomials of bounded degree, since all averaged monomials through N are coefficients up to known nonzero factors. For unbounded r see ONE-144. Given separation, minimize the L² discrepancy over the compact neighborhood. The generating source is feasible, so the fitted feature is within twice the estimation error. This yields the rate for sufficiently large m. For a bounded number of panels the empirical frequencies of one arbitrarily named panel already give O(r^(−1/2)) accuracy up to relabeling by ordinary count variance. This completes the upper argument.

## ONE-144 | Why long panels keep the square-root improvement

Here are details of uniform separation, in particular when several distinct subtrees approach a symmetry simultaneously. Suppose it failed along r tending to infinity with d>0. Pass to a subsequence on which all pairwise differences of the individual scaled coordinates of √r y and √r z have limits in the extended real line. Group the frequency vectors √r g y and √r g z by bounded vector difference. Within one group write them as √r a + v_i, taking a to be a representative unscaled probability vector and v_i bounded. Take a convergent subsequence of each a. Use signs σ_i=+1 for y and −1 for z, suppressing the fixed group divisor |G|.

**A bounded cluster cannot lose its moments.** With L=2|G|, put P_j(t)=Σ σ_i(t·v_i)^j, including j=0. Let B be the maximum absolute coefficient through j=L−1. When B=0 the cluster cancels exactly, by the power recurrence for the at most L numbers t·v_i. Otherwise remove the central oscillation exp(i_unit √r a·t) from its feature and divide by B. The result is

    exp(−i_unit √r a·t) U^r
        Σ_{j=0}^r binomial(r,j) (i_unit/(rU))^j P_j(t)/B,
    U=1+i_unit a·t/√r.

On every fixed bounded complex polydisk, |P_j/B|≤C^(j+1) uniformly by the same recurrence with bounded elementary coefficients, starting with the normalized polynomials through L−1. The prefactor converges on compact sets to exp((a_lim·t)²/2). Along a subsequence the normalized polynomials at each fixed degree converge coefficientwise, and at least one below L retains a coefficient of magnitude one. Factorial domination gives convergence with first derivatives on the real cube. The limiting function is nonzero since the series has a nonzero homogeneous term and the prefactor never vanishes. Therefore B is bounded by a constant times the original cluster norm along this subsequence. Centered clusters normalized by their own L² norms have uniformly bounded first derivatives and values.

Different clusters are asymptotically orthogonal even after normalization. Integrate their product with one conjugated by parts in a coordinate where their centers diverge. The preceding bounds make the normalized inner product tend to zero. Consequently every cluster norm is bounded by a constant times the total discrepancy η, which tends to zero under the supposed failure. The integer zeroth moments then force equal multiplicities in each cluster.

**Which symmetry acts in one cluster?** Take the cluster containing √r y. Its positive permutations form the subgroup H preserving the coloring by bounded-difference classes of individual entries of √r y. Choose a negative representative √r g₀ z there. The other negative permutations in the cluster are exactly H g₀. Center by the H-average of √r y, still within bounded distance and now invariant under H. The moment argument applies unchanged to that center, so the two bounded residual vectors have H-averaged monomials differing by O(η) through degree L−1. For the local result align y near x at the outset. Every permutation outside the stabilizer of x moves all such y by a fixed positive distance if the neighborhood is sufficiently small. Hence H is contained in that stabilizer and its largest orbit size is ≤D. For the global result it is always ≤N. The colored estimate of ONE-141 matches the residuals to O(η^(1/D)), since L−1 covers the needed degree. The center is fixed under this matching, so √r d(y,z)≤Cη^(1/D), contradicting the assumed failure. This finishes the uniform bound.

## ONE-145 | Unequal panels add their Dth powers

Now let panel sizes r_i≥N be arbitrary known positive integers. The sharp local accuracy of ONE-143 becomes

    Θ_x( (Σ r_i^D)^(−1/(2D)) ).

Globally put D=N. In that global result discard every panel shorter than N from the sum, **even if there are arbitrarily many short panels**. If no panel reaches N, the global accuracy stays of constant order. With a fixed budget and maximum panel length, the displayed sum favors filling panels to the cap first when D>1. The benefit comes from retaining identities across observations in the same panel.

The lower proof of ONE-143 applies term by term, since at that perturbation scale every r_i ε² is bounded. At the uniform center the two waves match exactly on all panels shorter than N by ONE-108, accounting for the global extension. The upper proof can ignore those panels. For unequal lengths a naive sum of individual estimation errors could lose a factor depending on how many lengths occur. Here is an argument avoiding it.

Write R=max r_i, and retain only candidate trees within A/√R of the empirical tree from a largest panel in matching distance. With probability at least 11/12 the true source y is retained, by a fixed sufficiently large A and count variances. Intersect with the specified compact parameter set. Minimize Σ ||X_i−F_{r_i,z}||² over retained z (use any fallback on an empty set). Norms refer to the cube of ONE-143. For the proof align all candidates to y, so they lie in the deterministic ball of radius 2A/√R about y on that event. There is no independence assumption between the empirical center and the fit.

### A fixed-dimensional comparison in the empirical neighborhood

Let d_*²(z,w)=Σ ||F_{r_i,z}−F_{r_i,w}||². Inside this deterministic ball d_* is comparable, with uniform constants, to a Euclidean seminorm of differences of a single vector of raw monomials in z of degree ≤L=2|G|. The seminorm can depend on y and all panel lengths. It is the dimension that stays bounded independently of them.

To see this, take one length r. For r≤L use the actual coefficient norm induced by integration, since the feature is polynomial of degree ≤L. For r>L cluster the centers √r g y by connected components under links of length ≤4A+2 in maximum norm. Each component has bounded diameter depending only on A and the group. The two perturbed lists √r g z and √r g w stay within 2A of their respective centers. Across different components all such points are separated by at least two. In each component subtract a common center and collect differences of sums of multivariate monomials through degree L−1 over its two lists. These coordinates are linear functions of the raw monomial vector differences. Their Euclidean norm over all components is comparable to the single feature distance.

Here are details of uniformity. If comparison failed take a subsequence, keeping the component memberships fixed, on which all center differences converge or escape to infinity. Combine components at bounded distance into groups. For unbounded r the argument of ONE-144 gives two-sided comparison of the feature distance with the normalized-cluster moment sizes in these larger groups, using the convergent nonzero functions and asymptotic orthogonality there. For bounded r>L there is just one bounded group, and the Taylor coefficients of the feature give every moment through L−1, with the upper comparison by the same finite recurrence. Translating the smaller components to the larger common center and summing gives one comparison immediately.

Conversely, within a bounded group the smaller components have disjoint finite limit supports separated by at least two. Choose a linear projection separating distinct limit points, then contours enclosing only the projections belonging to one component. For any monomial P of degree ≤L−1 in the bounded coordinates, the rational function

    Σ_j σ_j P(v_j) / (t−projection(v_j))

has a common denominator of degree at most L, uniformly bounded away from zero on these contours. Its numerator coefficients are bounded by a constant times the larger-group moment size. Indeed expand at infinity and multiply by the denominator. Only signed moments through degree 2L−2 can be needed. The bounded power recurrence in ONE-144 controls them from degrees below L, including mixed moments by coefficient extraction. Integrating recovers the smaller component moment, with bounded translation back to its own center. This gives the reverse comparison, ruling out either kind of failure. Summing the squared comparison forms proves the assertion for d_*.

### Why the fit has bounded total discrepancy

Let Z(z)=Σ Re⟨X_i−F_{r_i,y},F_{r_i,z}−F_{r_i,y}⟩. Each increment is a sum of independent centered terms bounded in magnitude by 2√e times the corresponding feature distances. Hoeffding's bound gives a sub-Gaussian tail at scale d_*. By the preceding finite-dimensional comparison, each radius-T ball about y inside the deterministic neighborhood has covers at radii 2^(−j)T of sizes ≤(C 2^j)^p for fixed p, by volume packing on the seminorm quotient. Use y at scale zero and join nearest approximants on successive covers. At level j≥1, all consecutive pairs used have distance ≤3·2^(−j)T. A union bound over the product of the two cover sizes bounds all their absolute increments by

    C′ T 2^(−j)(√j + u)

except with probability ≤C″ exp(−u²), summed over the levels, by enlarging C′. Continuity in the feature norm allows the telescoping limit. Hence sup |Z| on that ball is at most C‴T(1+u) with the same exception.

Any fit beating the true source must have d_*²(z,y)≤2 Z(z). Apply the last bound on successive shells T/2<d_*≤T for T=T₀,2T₀,4T₀,…, taking u a small constant times T. With T₀ sufficiently large the total exception probability is below 1/12 and no such shell contains the fit. Thus d_* is bounded by a constant. In the deterministic neighborhood √r_i d≤2A, so ONE-143 gives d_*²≥c_A d^(2D) Σ r_i^D. This yields the claimed accuracy, with room in the failure probability budget.

## ONE-146 | A rational four-leaf symmetry inside nine leaves

One can see the power D=4 without using transcendental probabilities. Let x have numerator rows (3,3,1), (3,3,1), (9,5,2) over 30. Only the first two children of each of the two repeated rows participate in the size-four orbit. For denominator parameter T consider perturbations by v/T or w/T with rows

    v = (5,−5,0), (0,0,0), (0,0,0)
    w = (3,−3,0), (4,−4,0), (0,0,0).

In the orbit order 0,3,1,4 with zero-based flattened indices these are two phases of a cosine of amplitude five. The cycle is an allowed branch permutation. Nested laws agree through order three and the fourth-order variation is exactly 9216/T⁴. In the twelve-shape order of ternary_test.txt the probability differences times T⁴ are

    576, −2304, 1728, 0, 0, 0, 0, −3456, 6912, −3456, 0, 0.

This follows by the shape count of ONE-125. Lower terms vanish by the cyclic argument. The integer vector can therefore be read from the pure fourth-degree terms alone.

A second measurement retains the H-randomized labels of ONE-143. For two perturbation vectors a,b the inner product of their likelihoods relative to the center in one r-panel is

    I(a,b) = average_{g∈H} (1+10 a·g b/T²)^r.

Expand the product expectation at one draw using x=1/10 on the perturbed leaves and use independence. In I(v,v)+I(w,w)−2I(v,w) the first nonzero term is 26542080000 binomial(r,4)/T⁸, followed only by even powers of 1/T². The absence of odd terms follows by within-pair flips. Run `python3 -B panels.py` (panels.txt). SAMcalc balanced_dot_product and balanced_sum evaluate the orbit moments and integer powers. The shape and moment calculations cover T=243,729,2187 and the likelihood distance covers r=4,9,27,81,243. At T=729 live GEN5_RELATIVE_ENTROPY at 256 bits on the actual fourth-order pattern laws gives approximately 8.446232541066084 × 10^(−15) nats (ONE_ORBIT_ALIGNED, aligned.return).

## ONE-147 | An incorrect orbit order reveals a lower-order effect

The first attempt crosspanels.py (crosspanels.txt) put the opposite entries of each wave in different parent rows. The implied cycle does not preserve the parent groups. Already the two-draw variation is 48/T², since the row perturbations are ±5 versus ±1 and the total leaf square sums still agree. The second moment difference coefficient of the randomized-label likelihood calculation is 86400. Its printed fourth-term ratios in this first file do not represent leading-term ratios. A submitted fourth-order comparison at T=729 (ONE_ORBIT_FOUR, orbit.return) returned about 2.538301865011665 × 10^(−7) nats. The operation completed on those operands. Its purpose field anticipated first detection at four, which the two-draw calculation corrects. The aligned test used a separate key. No control_outcome was returned for either comparison.

## ONE-148 | What happens if even the groups disappear?

Keep equality of individual positions across all observations, and remove all information about which positions share a parent. A new sharp rate emerges. For n sites, the two cosine waves of ONE-108 at angles 0 and π/n and known amplitude 0<ρ≤1 now require

    Θ( n³ / (ρ² log² n) )

independent observations for error ≤1/3 as n grows. This holds for **all** integer n≥2 asymptotically, with or without a ternary factorization. On ternary trees, retaining nested matches reduces the rate to Θ(n²/ρ²). Knowing every actual site name cannot improve that latter order. Thus a specific intermediate level of information, which group a pair shares, has measurable value even when absolute labels never come back.

Given draws from an anonymous distribution, their equality relation is equivalent for inference to the unordered count histogram, including zeros up to n. Conditional on counts, chronological arrangements are exchangeable. First take a Poisson number of draws with mean nλ, so the site counts are independent Poisson variables of means λ w_j, with

    w_j=1+ρ cos((2πj+α)/n),       α=0 or π,       σ=n/(ρ√λ).

For an upper bound one can generate the random total and subsample from twice its mean, failing only on the upper tail. For a lower bound one can thin a Poisson experiment of twice a fixed budget to that many observations except on the lower tail. Both exceptional probabilities vanish at the orders used. Here and below logarithms in rates are natural.

## ONE-149 | Parity of threshold crossings achieves the upper bound

Put the site angles into [0,π] by reflection. At the first phase these are the **even** multiples of π/n, and at the second phase the **odd** multiples. Each interior angle appears twice. The endpoint zero belongs to the even phase. The endpoint π belongs to the phase of the same parity as n. Count the number of sites whose observed counts fall below a common threshold and return the sign (−1) to that count. The expectation is the product of the expected individual signs. All interior signs enter as **squares**. The lower endpoint in weight, at angle π, enters exactly once for just one hypothesis. It reverses the answer. This is how a parity bit can keep a phase distinction even when many individual counts cross the threshold.

Use cuts at angles t=(j+1/2)π/n within [π/3,2π/3], with count threshold a the nearest integer to λ(1+ρ cos t). Take σ=c log n for a small fixed c>0. The following estimates are uniform over those cuts. For a site at u with grid distance d=n|u−t|/π, a positive half-integer, its mean differs from the unrounded threshold by an amount between constant multiples of λρ d/n. This follows by compactness of the cosine secant slope in the stated range. Since λρ/n grows without bound, rounding costs only a vanishing fraction of that difference.

For d≥Aσ with A large, the probability of a wrong sign is ≤exp(−c₁ d²/σ²). Indeed the Poisson exponential tail bound at a is at most exp(−(√a−√mean)²), by the log moment generating function and log v≤v−1. Both numbers are O(λ). For d≤Aσ both means are comparable to λ. Here the expected sign has the correct direction and magnitude at least c₂ min(1,d/σ). To see this, at mean a the sign expectation is O(a^(−1/2)) by the central normal approximation with that error. This estimate follows, for example, by applying the ordinary Berry–Esseen inequality to a independent Poisson(1) counts and bounding the continuity correction. Its derivative with respect to the mean v is twice Pr(Poisson(v)=a−1) by differentiating the lower tail. On |v−a|≤C_A √a this is bounded below by c_A/√a from the factorial formula and Stirling's bounds. The smallest d/σ is of order 1/log n, much larger than the centering error. The endpoint weights therefore give the stated opposite signs, and neither product vanishes.

The product magnitude is at least exp(−C₃ σ). Indeed the near factors contribute negative log at most O(σ) by summing log(σ/d) up to σ with bounded multiplicities, then constant costs through Aσ. The remaining factors contribute O(σ) by the Gaussian tail sum. Choose c small enough to make this lower bound at least n^(−1/8).

Finally use cuts spaced at least three times W=⌈σ log n⌉ grid steps apart. For analysis replace the signs outside distance W from each cut by their deterministic population signs. With probability 1−o(1) no replacement changes any answer, by a union bound over at most n² sign comparisons. The modified parities are independent since their random site sets are disjoint, and their mean magnitudes are still at least half n^(−1/8). There are order n/W such cuts. Majority after the known sign convention has error tending to zero by the variance bound. The actual decoder just counts entries below thresholds in the **same unordered histogram**. It does not need to know which sites are near a cut. This gives the upper bound of ONE-148.

## ONE-150 | Why no anonymous count statistic improves the order

Vary α continuously from 0 to π. For 0<α<π the n weights are distinct. Sort them increasingly as w₁,…,w_n. The monic polynomial with these roots is a fixed multiple of T_n((z−1)/ρ)−cos α, with T_n as in ONE-109. Thus the velocity vector w′ is proportional to the barycentric vector

    b_j = 1 / ∏_{k≠j}(w_j−w_k).

For any q≤n this velocity is a sum of vectors supported on q consecutive sorted weights, each proportional to the corresponding local barycentric vector. Moreover the sum of the absolute contributions at each site equals |w′_j|. For a block [a,b] the barycentric vector extended by zero equals the vector on [a+1,b] minus that on [a,b−1], divided by w_b−w_a. The alternating signs match pointwise after that subtraction. Recurse down to size q. This argument matters near the endpoints where individual unscaled barycentric coefficients can be large.

The observed law is the convolution, under multiset union, of n Poisson count laws, each giving one count including possibly zero. Use the sum of absolute coefficients as norm for signed or complex laws. Convolution with the unchanged outside probabilities cannot increase this norm. Consider one q-block and one local velocity vector v. Write a=√(maximum weight in the block). The reflected angles have consecutive gaps ≤2π/n, and |sin u|≤√(2(1+ρ cos u)) for 0<ρ≤1. Thus

    diameter of the weights ≤ C q ρ a/n,       |w′_j| ≤ C ρ √w_j/n.

Let R=a/√λ. In the complex disk of radius R about a² the single-count law at variable weight z has norm

    Σ_{k≥0} |exp(−λz)(λz)^k/k!| = exp(λ(|z|−Re z)) ≤ exp(4).

Indeed when a≥2/√λ the real part is at least a²/2 and the imaginary part at most R, and otherwise |z|−Re z≤2R. The q-fold law is symmetric in its q weights and has norm ≤exp(4q) on the corresponding polydisk.

Expand about the common weight a², in variables (w_j−a²)/R. Each Taylor coefficient has norm at most exp(4q) by Cauchy's integral formula and absolute summation. Every homogeneous term of degree **below q** has zero directional derivative along v at the actual block. It is a symmetric polynomial of degree below q. All elementary symmetric coefficients below q are stationary in this direction since varying only the constant term of the monic root polynomial gives precisely the barycentric velocities up to a common factor. This applies coefficientwise to the count law.

Put h=C q/σ, an upper bound on each scaled displacement. For h≤1/4, the remaining directional derivative norm is at most

    (Σ |v_j| / R) exp(4q) Σ_{l≥q} l binomial(l+q−1,q−1) h^(l−1)
       ≤ (Σ |v_j| / R) C₄^q h^(q−1).

The last estimate uses binomial(l+q−1,q−1)≤2^(l+q) and a geometric tail. Sum over the blocks in the velocity decomposition. For each participating site 1/R≤√λ/√w_j, and absolute contributions add without cancellation. Thus the derivative norm of the entire anonymous law is at most

    (C n/σ) C₄^q (C q/σ)^(q−1).

Choose q=⌈log n⌉ and σ a sufficiently large fixed multiple of log n. This tends to zero. Integration over α, extending by continuity at endpoints, gives vanishing variation. With the Poisson conversion above this completes the matching lower bound. The proof uses the local symmetry of the missing labels, which is why it does not constrain the earlier nested detector.

## ONE-151 | The parity calculation on the calculator

Run `python3 -B parity.py` (parity.txt). For odd n use the central cut a=round(λ), with λ=n²/σ² and amplitude one. For a Poisson mean μ the probability below a is evaluated as a ratio. Give the floor of the lower mean endpoint weight one, then step to adjacent masses by the exact ratios j/μ downwards and μ/(j+1) upwards. Each omitted tail is bounded by its first possible term divided by one minus the largest remaining ratio. Very distant means instead use the square-root exponential bound when its exponent is at least 60. SAMcalc native_cos, native_exp, TernaryBall at 104 trits and balanced_product give enclosures for both expectations.

| n=729 | Original expected sign | Shifted expected sign |
|---:|---:|---:|
| σ=1 | 0.78077019 | −0.78132095 |
| σ=2 | 0.31129685 | −0.30975497 |
| σ=4 | 0.04863569 | −0.04779672 |
| σ=8 | 0.00117232 | −0.00115213 |

Endpoint integers in parity.txt are in units of 10^(−16), for all sixteen combinations of n=27,81,243,729 and σ=1,2,4,8. These are expected signs at one threshold. The upper-rate detector uses many thresholds.

## ONE-152 | The surviving phase after every group is erased

Parity also measures a continuous phase. Write u_j=(2πj+α)/n and use the count cut a nearest λ(1+ρ cos t). For fixed ρ>0 up to one, t in a compact subinterval of (0,π), and σ comparable to log n, the expected sign is

    2 (−1)^(n−1) [cos α − cos(nt) + o(1)] exp(−γ(t,ρ) σ),
    γ(t,ρ) = 2 √(2(1+ρ cos t)) I / (π sin t),
    I = ∫₀^∞ −log erf(v) dv.

The error inside brackets is uniform in α and the specified t. At half-grid cuts the cos(nt) term vanishes. Thus after division by the known attenuation, the same statistic estimates cos α. The factor two is important even at moderate σ.

**Derivation.** Let h(x)=1−2 Pr(Poisson(λ(1+ρx))<a). It has a unique zero c near cos t since its derivative is positive in the interior. The central estimate and derivative in ONE-149 show c=cos t+O(1/(λρ)). Write t′=arccos c and β=ρ√λ/√(2(1+ρc)). We first replace h(x) by erf(β(x−c)) with a multiplicative error whose product over sites tends to one. Where |β(x−c)|≤log n, differentiate. The exact derivative is 2λρ times the mass at a−1. Relative to its Gaussian approximation, Stirling's formula and Taylor expansion of the log mass about the mean at c give error O((1+log³ n)/√λ), since the center differs from a by O(1). The approximating derivative is 2β exp(−β²(x−c)²)/√π. Integrate from the common zero, obtaining the same relative accuracy, with the continuous ratio at the zero. Only O(σ log n) sites lie in this window. Elsewhere both factors have the same sign and differ from it by O(exp(−c₀ log² n)) by exponential tails. This justifies the product replacement including arbitrarily near a zero.

Now factor each error function into x−c and its strictly positive quotient. The first product is exactly

    ∏_j(cos u_j−c)=2^(1−n)(−1)^(n−1)(cos α−cos(nt′))

by the Chebyshev polynomial identity including repeated roots. For the log of the positive quotient the sum over the angular grid differs from n times its circular mean by O(β/n)=o(1). Here are details of the quadrature error. The function L(v)=log(erf(v)/v) is smooth at zero, with first and second derivatives O(1/(1+|v|)) and O(1/(1+v²)) by Gaussian decay. The log quotient is log β+L(β(cos u−c)). Its angular second derivative has integrated absolute value O(β), by changing variable near the two simple zeros and bounding away from them. Integrating the linear interpolation error on each grid interval bounds the sum error by a constant times that integral divided by n, uniformly under shifts.

The mean of log|cos u−c| is −log 2 by factoring into two unit-circle distances and the factor 1/2. Each log distance has mean zero by the logarithmic series at radii below one followed by the integrable log limit. For log|erf(β(cos u−c))|, change variables at the two zeros. Its mean is −2I/(π β sin t′)+O(β^(−2)), since the log singularity is integrable and the tails Gaussian. Multiplication by n still gives vanishing remainder. The n log 2 term from the quotient cancels the power of two except for the leading factor two. Finally n|t−t′|=o(1) and replacing t′ by t in γ costs o(1) in the exponent. This yields the formula.

## ONE-153 | Where to put the thresholds

For 0<ρ<1, minimizing (1+ρ cos t)/sin²t gives cos t=−ρ/(1+√(1−ρ²)). The minimum is (1+√(1−ρ²))/2. For ρ=1 the infimum 1/2 is approached toward π. Use a fixed small interior interval near the minimizing angle or near that endpoint. At σ=c log n, if 2cγ<1 throughout the interval, averaging the separated half-grid cuts of ONE-149 estimates cos α consistently after normalization. Indeed each normalized variance is O(n^(2c max γ)), with order n/log² n independent terms after the same far-site replacement. This consistency applies to arbitrary folded phase, as well as to the two-way question. In particular the sufficient leading coefficient for sample count n³/(ρ² log² n) can be any constant strictly above

    4 [inf_t γ(t,ρ)]².

For a fixed sample budget allow a small multiplicative slack for the Poisson total, which concentrates about its mean. This is an upper constant for the parity design. The general lower bound establishes the order. Sharp leading constants for all anonymous estimators remain open here.

## ONE-154 | One integral and two precision budgets

At amplitude one, I is about 1.03441557, γ at the central cut about 0.93130122, and its infimum about 0.65852941. The preceding sufficient leading coefficient has infimum between 1.7346439040 and 1.7346439211.

To enclose I, take L=5 and F(t)=∫₀¹ exp(−t²u²) du. Then

    I = L [1−log(2L/√π)] − ∫₀^L log F(t) dt + remainder.

The remainder lies between zero and exp(−L²)/L² by the Gaussian tail bound erfc(t)≤exp(−t²)/(t√π) and −log(1−v)≤2v for v≤1/2. Expand F through j=109 with terms (−t²)^j/(j!(2j+1)). Taylor's integral remainder lies between zero and 25^110/(110!·221). For Simpson's rule a fourth derivative bound of 41212 suffices. As a function of z=t², log F has second through fourth derivatives equal up to sign to the variance, third central moment and fourth central moment minus three times squared variance of u² under density proportional to exp(−zu²). These follow by differentiation and are bounded by 1,1,4. The chain rule gives 12+48L²+64L⁴.

Both attenuation.py (384 trits) and normalized.py (64 trits) use balanced_polynomial, native_log and integrate with 4096 panels and return the same printed outward endpoints in units of 10^(−10) (attenuation.txt, normalized.txt).

### ONE-154A | Precision lost before multiplication

The initial 64-trit unscaled attempt shallow.py failed at a nonpositive log enclosure (shallow.log). Rounding small coefficients before multiplying by powers up to 25^109 was costly. Moving powers of 25 into the coefficients and evaluating at (t/5)² bounded every argument power by one.

## ONE-155 | Thirteen parity bits on 243 sites

For the amplitude-one half-click pair on 243 sites, **3,600,000 independent anonymous draws suffice for error below 4.36%** under either hypothesis. Here is an explicit rule. Independently generate a Poisson total with mean 3,587,226.75. If this exceeds the budget return any answer, otherwise retain that many draws from the start. Include all 243 sites when counting, assigning zero counts to unseen sites. For each threshold in the list

    16096 14190 12293 10437 8653 6972 5420 4025 2808 1791 991 420 89

vote original if an even number of site counts are strictly below it, shifted if odd. Take the majority. The total budget has a Poisson overflow probability at most exp(−22.66)<2·10^(−10) by the same exponential bound in relative-entropy form, using (b−m)²/(2b) as a lower bound on b log(b/m)−b+m for b≥m.

Run `python3 -B finiteparity.py` (finiteparity.txt). For the ideal Poisson experiment counts are independent and σ=2. Thresholds correspond to j=114,124,…,234 at angles (j+1/2)π/243. For analysis only, retain the random signs in each vote for reflected grid indices j−4,…,j+5, replacing other signs by the population side of the cut. The retained sets are disjoint. The sum of the probabilities of all mismatched replacements is below 10^(−12) for either wave by the same SAMcalc tail enclosures used in ONE-151. For each modified vote the product of independent expected signs, adjusted for the true hypothesis, gives bias b. Convolve the thirteen two-term polynomials with coefficients (1+b)/2 and (1−b)/2. Their coefficients from degree seven onward sum to the modified majority error. At 104 trits SAMcalc encloses it between 0.040067826933 and 0.040067826934 for the original and between 0.043505273376 and 0.043505273377 for the shifted wave. Adding both exceptional probabilities yields the stated guarantee. Independence was used only for the modified votes. The physical test takes the same histogram for all thirteen votes.

## ONE-156 | Keep group names but lose the names inside each group

How much grouping is enough? Split n=bg sites into the g residue classes modulo g, each containing b possible sites. Retain the group names but only equality within each group. Use the same half-click pair as ONE-148. For b≥2 the groups have equal known mass, and the site counts within group j of the Poisson experiment have means

    λ [1+ρ cos((2πl+φ_j)/b)],    φ_j=(2πj+α)/g,    l=0,…,b−1.

Write R=b/g. Uniformly for 0<ρ≤1, the sharp order of the required total samples is

    Θ( n²/ρ² · [1 + R/(1+log⁺ R)²] ),     log⁺ R=max(0,log R).

For b=1 all positions are known and the answer is Θ(n²/ρ²) directly by ONE-115's lower argument and projection onto the known sine and cosine directions. For b at most a constant times √n, retaining just these group names therefore gives the fully labeled order. One group gives ONE-148. In the proof write σ=b/(ρ√λ), now in **local group** units.

### Lower bound by local scores

The labeled lower bound covers bounded R. For large R consider σ a sufficiently large constant times log R. We show that the total information in α tends to zero as R grows. The derivative of each group law with respect to its local angle is decomposed into q-site vectors as in ONE-150, q=⌈log R⌉. In one group sort its weights w. Each local derivative can be represented by a mean-zero score function of the **labeled** Poisson variables on its block, provided that we test only functions invariant under permutations in the group. That is enough because the score of the observed law is the conditional expectation of any such representation. We construct one with small second moment.

Call a block regular when its minimum weight is at least a²/2, where a² is its maximum, and a≥2/√λ. On the remaining blocks every weight is O((ρ q/b)²+1/λ) by the diameter bound of ONE-150. The number of distinct sites involved in such blocks is O(q+σ). Indeed 1+ρ cos u is bounded below by a constant times the squared distance to π on the circle, and the group angles have bounded multiplicity per grid interval. All these irregular contributions can use their actual labeled scores. The sum of absolute velocities at a site is bounded by the original magnitude. Since the variance of the Poisson score for a change v in w is λ v²/w, adding independent site scores gives total variance O((q+σ)/σ²). Work at generic angles with positive distinct weights and extend by limits as before.

On a regular block symmetrize the **alternative** q-site law before taking its likelihood relative to the **true labeled** block law, and differentiate in the local direction. This represents the correct derivative on all symmetric tests. It is centered and still has the cancellations of symmetric polynomials. Its analytic norm bound is now in L² of the true law. For an individual alternative complex weight z and true weight w, the L² norm of the likelihood is

    exp( λ |z−w|²/(2w) ),

by the Poisson series. In the radius a/√λ polydisk of ONE-150 this is bounded by an absolute constant as q/σ is small. Averaging over permutations preserves the product bound C^q. The identical Cauchy and low-degree cancellation argument bounds the L² norm of the derivative by

    (C q/σ) C₁^q (C₂ q/σ)^(q−1).

There is one combined vector per consecutive block. Color blocks by start index modulo q. Within each color these score functions are independent and centered. Summing variances within colors and using Cauchy–Schwarz across colors costs a factor q instead of the number of blocks. For the complete observed law, independent groups add information and the derivative in α contributes 1/g². Thus total information is at most

    C (q+σ)/(g σ²) + C R q (C q/σ)² C₁^(2q) (C₂ q/σ)^(2q−2).

The first term vanishes and the second does too for sufficiently large constant in σ. Integrating the square-root path as in ONE-131 yields the lower bound. For a globally unknown ordering of the groups this same lower bound remains valid.

## ONE-157 | A cut that has zero mean at a chosen wave

For the matching upper bound use a randomized comparison. For each tested cut independently generate a Poisson variable of the target mean for **each site**, using independent fair tie signs. Compare the actual count against this synthetic count and multiply the resulting signs within the group. It suffices to assign the synthetic variables in arbitrary order to the observed anonymous counts. The mean comparison sign is exactly zero at the target, and otherwise has the sign of the difference of means.

Here are two useful estimates. For target and actual means near λ, the expected sign magnitude is at least c min(1,|difference|/√λ). Differentiate with respect to the actual mean. The derivative is the sum of the probabilities of equality and of being one below the target variable, by shifting the Poisson series. When means differ by O(√λ), summing over a central interval of order √λ points gives a lower bound c/√λ by the factorial formula. Integrate and use monotonicity farther out. The probability of a wrong comparison at arbitrary nonnegative means u,v is at most exp(−(√u−√v)²) by applying exponential Markov to their difference. In particular at a cut away from the angular endpoints, errors at local grid distance d have probability ≤exp(−c d²/σ²).

**Many groups.** For g≥24 select a positive fraction of group indices whose φ_j at α=0 is in [π/3,2π/3]. In each take one cut at each of a constant fraction of the b unshifted reflected site angles bounded away from the endpoints, using those exact means. There are order b such angles, separated by at least c/b, from the explicit two interleaved progressions. This remains true for b=2 by choosing a sufficiently wide fixed interior interval. Under the original hypothesis every such parity has mean zero. Under the shift its targeted site has moved by π/(bg), so the expected sign magnitude at that site is at least c min(1,1/(gσ)). Every other site remains separated from that cut by at least a constant times its rank distance divided by b. By the product estimate of ONE-149 the whole parity therefore has known sign and magnitude at least

    c min(1,1/(gσ)) exp(−Cσ).

As σ tends to zero the product over the other sites tends to one uniformly by the comparison tail. Multiply by the known sign before summing. The total variance under either hypothesis is O(bg(1+σ)²). Indeed two cuts d ranks apart can have their parities replaced by independent versions retaining only sites within a third of the separation. Each mismatch probability is at most min(1,C(1+σ)exp(−c d²/σ²)). Summing the exponential bound directly gives the stated variance order.

For R large take σ a sufficiently small positive multiple of log R. The ratio of squared signal to variance grows at least as c R exp(−2Cσ)/(σ²(1+σ)²). For bounded R take σ a sufficiently small constant times √R. In the nonsaturated case the same ratio is arbitrarily large by reducing that constant. In the saturated case the lower bound is a positive multiple of bg, which tends to infinity. Compare to half the shifted mean and apply the variance bound.

**Bounded g.** When g<24 and b grows, use group zero only and put the cuts on the shifted angles instead. At g≥2 these angles are strictly between the unshifted ones, at least a constant times 1/b away. For g=1 they are the odd rather than the even grid. In both cases choose distinct interior angles, order b of them. Under the shifted hypothesis the product mean is zero even if more than one factor vanishes. Under the original hypothesis its magnitude is ≥exp(−C(1+σ)). The same variance estimate and a small constant times log R for σ suffice. This establishes the upper rate, including the ordinary sampling conversion.

## ONE-158 | Half the hierarchy is enough

A dial with n=3^h sites need retain only the **first half of its nested equality levels**, plus the finest equality test. This still permits the half-click decision at the fully labeled order Θ(n²/ρ²). The group names themselves can be lost. Here is the more precise transition.

Let g=3^J, n=gb, and keep the nested partitions through depth J and the final site partition. Within each of the g bottom groups all b sites are anonymous, with no finer intermediate groupings. The rate is **exactly the order of ONE-156**, even with no names. Thus a bounded number of levels either side of h/2 has the quadratic order. Dropping an unbounded number below h/2 loses it. For comparison, simply naming the groups could only help, so ONE-156 supplies the lower bound.

The construction deliberately forgets some available measurements when useful. If R=b/g is below a large fixed constant R₀, merge sibling groups until R is in [R₀,9R₀). Each merge triples b, divides g by three and preserves the required residue geometry. For large n this is possible. Paying a fixed constant for this step suffices when the requested rate is quadratic. Bounded small n can use the fixed-size case of ONE-149 or repeated observations of the known distinct anonymous count laws. The theorem is asymptotic. Hence work with R≥R₀ throughout. Take σ=c log R with small fixed c>0, then choose R₀ sufficiently large. Poissonize as before, with λ=b²/(ρ²σ²). The g bottom group angles are f((α+2πj)/g), exactly the final layer of the nested pilot problem of ONE-115.

Two facts are needed. A suitably normalized count parity measures the cosine of a group angle with a smooth calibration. Disjoint windows of cuts can supply effectively independent batches to the orientation algorithm. We give the details since small systematic errors could otherwise grow at every merge.

## ONE-159 | Calibration with controlled derivatives

In one group let t=(j+1/2)π/b in [π/3,2π/3], a nearest λ(1+ρ cos t), and P_t the parity sign below a. Write H_t(φ)=E P_t at group angle φ∈[0,π]. Uniformly over these cuts,

    |H_t(0)| ≥ exp(−Cσ),
    H_t(φ)/H_t(0) = cos φ + O(1/σ + σ²/b)

in value and first derivative, with bounded second derivative. Here σ≥1 and σ≤log b, with b large. The magnitude follows from the near and far factor bounds of ONE-149 with n replaced by b. For the shape we use the exact zero of the sign factor, which avoids dividing by a small cosine near π/2.

Put h(x)=1−2 Pr(Poisson(λ(1+ρx))<a), let c₀=cos t′ be its zero and set β=ρ√λ=b/σ. As in ONE-152, |t′−t|=O(1/(λρ)), uniformly since the cut is interior. Write

    L(u)=log[h(cos u)/(cos u−c₀)],

continuing across the zeros. The useful bound is

    |L″(u)| ≤ C β² / (1+β²(cos u−c₀)²) + C β.

For detail, h′(x)=2λρ Pr(Poisson(λ(1+ρx))=a−1). With v=β(x−c₀), in |v|≤1 its first derivative in v is bounded above and away from zero and the next two derivatives are bounded. This follows from Stirling and differentiating the mass, with mean a+O(√a). The quotient h(c₀+v/β)/v is an integral of that first derivative on the unit segment, so taking its log gives bounded first and second derivatives there. Outside this range |h| is bounded below. Its first two v derivatives decay at least as C(1+|v|) exp(−c₁v²). Indeed at means ≥a/2 use the factorial formula for the mass and the factor √λ((a−1)/mean−1) for its derivative. At means below a/2 use the difference of consecutive masses for the derivative instead, both exponentially small in λ, including at zero. The log of the linear denominator contributes O(1/|v|) and O(1/v²). The chain rule gives the bound. In particular ∫ |L″|=O(β) over a period.

Now G(φ)=Σ_l L((2πl+φ)/b) has |G′|=O(β/b) since its derivative is the uniform grid average of L′ of integral zero, with error bounded by total variation divided by b. Also |G″|=O(β/b) by summing the displayed pointwise bound on the mesh and dividing by b², using β≤b. Specifically the peak terms sum to O(β²(1+b/β)) by grouping grid points in intervals of width 1/β about the two zeros. The exact factorization gives

    H_t(φ)/H_t(0) = exp(G(φ)−G(0)) (cos φ−cos(bt′))/(1−cos(bt′)).

Since |cos(bt′)|=O(σ²/b), the calibration estimates follow. These calculations require the known model only. They do not assign labels to individual observed sites.

## ONE-160 | Obtain independent pilots from a single anonymous histogram

Allocate disjoint subintervals within [π/3,2π/3] for l=0,…,J, of lengths proportional to (l+1)^(−2), each with an unused gap of comparable length after it. This fits by summability, and J≤log₃ b. In layer l average the normalized signs P_t/H_t(0) for all half-grid cuts of that subinterval. The count B_l is comparable to b/(l+1)². Write Y_l for this average and h_l(φ) for its exact model expectation.

For the proof only, localize each sign to the true site angles within W=⌈log² b⌉ grid steps of its cut, replacing farther signs by their population sides. The true reflected site angles occupy one position in every interval of length π/b aligned at zero, with endpoint ties counted. Far-side error is at most exp(−c₁ W²/σ²) per comparison. Even summed over all sites, groups and cuts this is smaller than every inverse power of b for large b. The localized batches are independent across layers because W is smaller than the unused gaps in mesh units. The means differ from h_l by a superpolynomially small amount even after normalization. These replacements are not instructions for the observer.

Two bounds for localized Y_l are useful, with expectations taken at any fixed φ. First the pairwise covariance argument of ONE-157 yields variance ≤C exp(Cσ)(1+σ)²/B_l. For two cuts d mesh steps apart, replacement outside neighborhoods of radius d/3 uses disjoint site sets and costs at most C(1+σ) exp(−c₂d²/σ²) in probability. This works for the localized signs also by intersecting those neighborhoods with the localization windows. Second, split the cuts by index modulo 2W+2. Within a class the centered terms are independent and bounded by 2 exp(Cσ). Expanding the fourth moment within each class and using the triangle inequality for fourth roots bounds the fourth central moment of the average by C exp(Cσ) W²/B_l². All constants in these exponential bounds are independent of the choice of small c in σ=c log R.

Consequently, taking c sufficiently small, the variance and fourth central moment are bounded respectively by

    v_l = C(l+1)² /(g√R),
    w_l = C(l+1)⁴ (1+log b)⁴ /(g² R).

Calibration is fixed by the model. Choose a small fixed τ>0 much less than δ_J/20 where the final-layer exclusion angle is now δ_J=π/100 as in ONE-133. On [τ,π−τ], h_l has strictly negative derivative bounded away from zero and bounded second derivative by ONE-159, for sufficiently large R₀. Invert there, clipping to that interval. For the initial bottom pilot this gives error below δ_J/20 whenever |Y_J−h_J(φ)| is below a small fixed constant. This holds even for endpoint φ since h_J is uniformly close to cosine, which is strictly decreasing. The simultaneous failure probability is O(g w_J). At retained bottom nodes the true angle is separated from clipping boundaries by a constant. Taylor expansion there and the variance bound outside a fixed neighborhood give absolute bias O(v_l) on fresh batches. The Lipschitz clipped inverse gives variance O(v_l) and fourth central moment O(w_l).

## ONE-161 | Completing the half-hierarchy construction

Apply the pilot selection and affine transport of ONE-115 to the calibrated groups, with δ_l=π/(100(l+1)²) for l<J. The root for J=0 just uses the endpoint pilot. Otherwise the retained descendant fraction stays above 1/4 by the same counting argument, since the sum of exclusion angles increases by at most π/100. Given previous successful pilots, at depth l<J a chosen child has B=g/3^(l+1) possible bottom descendants, at least B/4 retained. Affine slopes have magnitude B. Thus its fresh average has bias O(B v_l) and fourth central moment O(B w_l+B² v_l²), by expanding the fourth moment of independent centered variables. The bias is uniformly below δ_l/120 by taking R₀ large. After the final Lipschitz fold the probability of any pilot failure is bounded by a constant times

    g w_J + Σ_{l<J} 3^l (l+1)^8 (B w_l + B² v_l²).

The first term and the w_l terms are O((1+log b)^17/b) since gR=b. The v_l² terms are O(1/R) by summing a polynomial times 3^(−l). This leaves arbitrarily small fixed error by choosing R₀ large and then n large. The negligible localization failures add o(1). The proof can be conditioned on any fixed naming of the hierarchy. Independent tie breaking can be used for equally eligible children. The algorithm itself requires only the nested group relations and the multiset of counts in each group.

Finally the Poisson total has mean nλ=n²R/(ρ²σ²), giving the order of ONE-158. As with ONE-115 this is a statistical construction. The constants can be large. Its most practical consequence is the **choice of what to store**. For ternary height h, retaining the first ⌊h/2⌋ levels and the final site equality achieves the same sample order as preserving every name. If instead one keeps only the first J≤h/2 and the final site equality, the multiplicative cost in rate is of order 1+3^(h−2J)/(1+h−2J)².

## ONE-162 | Practical experiment with alternate ranks

For a bottom group of b anonymous sites with angle φ, sort its b true reflected site angles. In zero-based order they are

    u_j = (j+1/2)π/b + (−1)^j (φ−π/2)/b.

Each gives the same answer π/2+(−1)^j(bu_j−(j+1/2)π)=φ. This follows by listing the solutions of f(bu)=φ in [0,π]. Estimate individual angles from counts by arccos of the clipped relative count minus one at amplitude one. Rank the angles, average the indicated answers, clip to [0,π], then combine higher triples by the sorted rule of ONE-116. A variant drops the first and last ⌊b/4⌋ ranks in each bottom group. These are simple experimental rules, separate from the parity-pilot guarantee.

Run `python3 -B halflevels.py` (halflevels.txt). Python 3.12 binomial sampling from successive conditional probabilities simulates a fixed multinomial budget C n² using SAMcalc 72-trit cosine inputs converted to point probabilities. The seed is 115162. The detector uses only group counts and the nested partitions, with 100 trials of each wave. Let G=3^⌊h/2⌋. Each line in the output gives pairs of correct counts for full versus trimmed ranks at G/3,G,3G groups on identical data. At n=6561,C=16 these pairs were (200,200),(195,199),(159,200) out of 200. At C=4 the G-group rule gave (142,156), and at C=64 it gave (200,200). Retaining more information and then changing the rule need not improve the particular estimator.

## ONE-163 | Keep ten levels out of a hundred

The first half is sufficient when the recorded levels must be consecutive. If we can choose **which** depths to record, the minimum to maintain quadratic-order samples on a ternary dial is

    log₂ log n + O(1)   levels, including final site equality.

More precisely take n=3^h, the half-click pair at known amplitude 0<ρ≤1, and fixed choices of nested equality levels, always including depth h. A sequence of schedules with error ≤1/3 and sample budget ≤C n²/ρ² must use at least log₂ h−O_C(1) levels. A schedule using at most log₂ h+O(1) levels achieves this order for an absolute budget constant. At height 100 one such schedule keeps depths

    1, 2, 3, 5, 8, 13, 23, 42, 79, 100.

The rule uses the estimator of ONE-162 recursively with a different trimming fraction. The next two sections give the necessity and sufficiency arguments. This result optimizes the number of retained partition depths. It does not count the bits needed to store one partition of many observations.

## ONE-164 | Each omitted run of depths has its own cost

At any recorded split let P be the number of parent groups above it, d the number of anonymous children per parent and B the number of actual leaves below each child. Thus n=P d B. For d large we need at least a constant times

    n B d² / (ρ² log² d)   observations.

The earlier labeled lower bound always applies. To see the extra obstruction, give away the parent names and reveal inside each child the entire ordered Poisson count vector **after an independent random cyclic shift and reflection**. This still allows every requested equality partition because those maps preserve the residue tree inside the child. Preserve only the multiset of these vectors within each parent. Work in the Poisson model of ONE-148.

An individual child has local angle ψ, and internal mean vector with entries λ(1+ρ cos((2πj+ψ)/B)), up to the random shifts and reflection. Its symmetrized law K depends only on x=cos ψ. As a function of complex x it is entire. Indeed in ψ it is entire, even and 2π-periodic, so the local inverses of cosine give the same value, including removable branches at ±1 by evenness about the endpoints. These analytic assertions hold in the absolute sum norm by locally uniform Poisson-series domination.

Let u=√(B/λ)/ρ. At the proposed lower-bound budget u equals a sufficiently large constant times log d divided by d, hence u≤1 eventually. For |Im ψ|≤u the absolute sum norm of K is ≤exp(C). To check this use

    |1+ρ cos(v+it)|−Re(1+ρ cos(v+it)) ≤ C ρ² t²    for |t|≤1.

For ρ≤1/2 the real part is bounded below by 1−cosh(1)/2 and the imaginary part is O(ρ|t|). For ρ≥1/2 use convexity and the identity at ρ=1, where the left side is (cosh t−1)(1−cos v). The entrywise complex Poisson bounds multiply to at most exp(C λρ²u²/B). Averaging cannot increase the bound.

In the x-plane the image of this strip contains a disk about cos v of radius c u(|sin v|+u) for a small absolute c. Indeed the image is the filled ellipse with semiaxes cosh u and sinh u, by the real and imaginary parts of cosine and the nested ellipses for smaller heights. At cos v the slack in its normalized squared-radius inequality is comparable to sin² v+u². A perturbation within the stated radius increases the squared radius by at most C(c+c²)(sin²v+u²).

Now each parent has x-values cos((2πj+φ)/d), where φ is its local angle before folding. Apply ONE-150 to these x-values rather than to weights. A block of q=⌈log d⌉ consecutive sorted entries spans angular distance O(q/d). In a disk centered at its first point cos v as above, the scaled block diameter is at most Cq/(du) since q/d≤u. The absolute velocity of each x-value with respect to φ divided by the disk radius is at most C/(du). The same Cauchy expansion and barycentric sign agreement bound the group derivative norm by

    (C/u) C₁^q (C₂ q/(du))^(q−1).

This tends to zero for the stated sufficiently large constant in u. Across the P independent parent groups the total variation derivative is at most the sum of their derivative norms multiplied by 1/P since φ changes with speed 1/P in the root parameter. Thus the bound is uniform in the number of parents, even if d grows slowly. This yields the asserted necessary budget.

For quadratic-order cost, d≤C′P log²(2d) must hold at every gap, including bounded d after adjusting the constant. Hence d≤C″P log²(2P), first using log²(2d)=O(√d) to see log(2d)=O(log(2P)). Put p=log₃ P. Each new retained depth is therefore at most 2p+C₁ log(2+p). Starting at zero this recursion gives p_j=O(2^j): a crude exponential bound first gives log(2+p_j)=O(j+1), then divide by 2^j and sum. Reaching h requires at least log₂ h−O(1) levels.

## ONE-165 | How to attain the sparse-level bound

Start at p=0. At each step set

    q=max(1,p+1−⌊log₃((p+1)²)⌋),      p←min(h,p+q).

Retain the new depth. This has log₂ h+O(1) steps. Before the last truncation, p grows at least geometrically once large, and p_next/(2p)=1+O(log p/p) with summable errors, so p_j is comparable to 2^j. For the jth split starting at P=3^p, the arity d=3^q (reduced on the last step) satisfies

    d ≤ C P/(p+1)².

At depth index j≥1 use angular safety margin δ_j=π/(100 j²), except at the final index L use δ_L=π/100. A node is called interior when its true folded angle is between δ_j and π−δ_j. This classification is used only in the proof. At each split retain just the sorted child indices i whose entire interval [iπ/d,(i+1)π/d] lies in [3δ_j,π−3δ_j]. Estimate by the clipped average of the affine child answers of ONE-162 over those indices. The retained fraction is bounded below at each split by 1/3, and the fraction lost is at most 6δ_j/π+2/d. Since the margins and the reciprocals of the growing arities have bounded sums (allowing one final truncated arity), the product of the retained fractions has an absolute positive lower bound.

Use independent Poisson counts of means λ(1+ρ cos u) with λ=A n/ρ². Estimate every leaf angle by arccos of (count/λ−1)/ρ clipped inside the inverse. For interior leaves the estimates have bias O(1/(An)) and centered sub-Gaussian tails at scale 1/√(An), by the fixed margin, Taylor expansion and Poisson concentration. For all leaves, including endpoints, a fixed tolerance δ_L/2 fails with probability exponentially small in An from the cosine difference bound used in ONE-133.

For analysis, at every interior node define a hypothetical linear estimate by using the **true** ranks at that node and below, applying the selected affine maps to the leaf estimates without intermediate clipping. Every selected child is interior. At a depth with P nodes this transports at least c n/P independent leaf estimates with slopes of magnitude n/P and equal averaging weights. The bias is O(1/(AP)) and the centered sub-Gaussian scale O(1/√(AP)), by the same moment argument as in ONE-118 or by direct multiplication of centered moment bounds. Hence with probability above 11/12 all interior nodes simultaneously have hypothetical error at most

    e(P)=C₀ √(log(2P)/(AP)).

Choose C₀ large enough for the union bound over P nodes at each increasing power of three, then A large enough also to cover the leaf endpoint exception. At the split P→Pd,

    d e(Pd) ≤ C₁ / √(A(p+1)).

Since p grows geometrically with j except possibly at the final truncation of the destination, choose A so this is less than both one tenth of the parent margin and half the child margin at every split. Use a fixed margin π/100 at the root for this bound.

Here is why these hypothetical estimates suffice. Induct upward maintaining error ≤δ_j/2 at **all** depth-j nodes and exact agreement with the hypothetical estimate at interior nodes. True ranks in the selected central range have angles ≥3δ_j away from the endpoints. No noninterior child can enter that range of sorted estimates because its error is ≤δ_j/2 and the selected children have smaller errors. More precisely, all noninterior children below the selected range stay below every selected estimate and all noninterior children above it stay above. After excluding these children, sorting the remaining estimates changes their sorted coordinates from the true sorted list by at most e(Pd). The selected ranks therefore have this accuracy even with ties. The parent estimate has error at most d e(Pd) by the affine formula, sufficient for every parent. At an interior parent the true angular gap between adjacent child ranks is at least twice its margin divided by d. Thus all selected child identities are correct, so the untrimmed-in-value average agrees with the hypothetical one and needs no clipping. This closes the induction. At the root the two hypotheses separate at π/2. Ordinary sampling follows by Poisson subsampling with slack. This completes ONE-163.

## ONE-166 | Sparse dial experiment

Run `python3 -B sparse_levels.py` with Python 3.12. This uses the SAMcalc 3.0 inputs and fixed multinomial sampling of ONE-162 with seed 115163. The schedule and rank masks are integer calculations. The rule with endpoint trimming uses ONE-165 and the comparison keeps all ranks. Both use the same simulated counts, with 30 trials per hypothesis at ρ=1. The entries are correct decisions out of 60, full then trimmed, from `sparse_levels.txt`.

| Sites | C=4 | C=64 | C=1024 |
|---:|---:|---:|---:|
|81|43, 30|60, 52|60, 60|
|729|33, 35|60, 52|60, 60|
|6561|33, 34|60, 40|60, 60|
|19683|31, 27|53, 46|60, 60|

Here the fixed budget is C n². The trimmed rule also recovered both population inputs at every size. Trimming simplifies the proof and sometimes loses substantial finite-sample accuracy. With arity three it discards two out of three ranks. At height one million the schedule alone has 23 entries. Only the depths were generated at that height.

## ONE-167 | If the instrument can save exactly L levels

Keep L fixed, 1≤L≤h, with the assumptions of ONE-163. For a chosen schedule put W=max B d² over its splits in ONE-164. The sample requirement m at worst error 1/3 satisfies, for large n,

    c n W/(ρ² log² n) ≤ m ≤ C_L n W log n/ρ².

Indeed the lower bound follows at the maximizing split from ONE-164, or from the labeled lower bound when d stays bounded since B d²=n d/P. For the upper bound take λ=A_L W log n/ρ² and repeat ONE-165 with every margin π/100. Retained fractions multiply to at least 3^(−L). Each hypothetical child estimate uses at least 3^(−L) B independent interior leaf estimates with slope magnitude B before averaging. Its bias is O(B/(λρ²)) and its centered sub-Gaussian scale is O_L(√(B/(λρ²))). Simultaneously over at most Ln children, its error times the local d is bounded with probability above 11/12 by

    C_L d √(B log n/(λρ²)) ≤ C_L / √A_L.

Take A_L large. The endpoint bound, sorting induction and Poisson conversion go through unchanged.

The exact minimum of **W** is n times 3 raised to the power

    t = ⌈h/(2^L−1)⌉.

Indeed for consecutive saved depths p and p′ (starting at zero), B d²=n 3^(p′−2p). If every exponent p′−2p is at most t, iterating p′≤2p+t gives h≤(2^L−1)t. Conversely take p′=min(h,2p+t) until h is reached. Subdivide any gaps as necessary to reach exactly L splits. Inserting a depth strictly inside a gap decreases the two affected exponents relative to the old one. This solves the integer design problem.

Thus the **optimal sample exponent**, after factoring out ρ^(−2), is 2+1/(2^L−1). For two levels, save a partition into roughly n^(1/3) groups and site equality, giving exponent 7/3. For three, the exponent is 15/7. At this step the logarithmic factors for L≥2 were unresolved. ONE-171 settles them. ONE-148 gives the sharper logarithmic correction for L=1. ONE-163 separately controls constants when L grows.

## ONE-168 | Two levels, including the logarithm

There is a sharper design than rounding h/3 for the first saved depth. With the hypotheses of ONE-167 and **L=2**, the optimum number of visits is

    Θ(n^(7/3) / (ρ² (log n)^(4/3))).

The right number of anonymous groups is of order n^(1/3) (log n)^(2/3). Each contains b=n/g sites. Round the number of groups g to a power of three within a fixed factor. The logarithm in the placement buys a logarithm in the cost. This sharpens ONE-167 for two levels. The next two sections explain both directions.

## ONE-169 | Why two losses of names interact

Write t=λρ², so the Poisson budget is nt/ρ². Put σ=b/√t. In a group with angle φ the b reflected angles in increasing order are the u_j of ONE-162. The following analytic bound incorporates the loss of site labels **inside** the group. Let K(φ) be the law of its anonymous counts. For a sufficiently large constant σ₀ and σ₀≤σ≤C log b, the absolute sum norm satisfies

    ‖K(φ+iy)‖₁ ≤ C₁   when |y|≤σ²/√b,

uniformly in real φ for large b. The ordered count bound in ONE-164 only gave width σ/√b.

To see the improvement, reduce φ by periodicity and reflection to [0,π]. The real formulas for the sorted angles then extend affinely to φ+iy. Their cosines are the original weights' cosine coordinates up to a fixed permutation, by analytic continuation. Pair ranks (0,1),(2,3),… . Leave any final singleton and all pairs within 10σ/b of π unpaired. Each of the O(1+σ) single counts has norm ≤exp(C y²/σ²) by ONE-164.

In a retained pair the midpoint a is fixed, and the angles are a±s/b with real |s|≤π. Under imaginary continuation s changes by ±iy. Keep only the unordered pair. Use its **true real** unordered law as reference, and let F(z) be the density of the unordered pair at a±z/b. On |z|≤σ this analytic density has bounded L² norm. Indeed compare the ordered variables first, then condition on the unordered observation, a contraction in L² under the reference. For either true weight w=1+ρ cos(a±s/b), the perturbed weight differs by at most

    C ρ (σ/b)(|sin(a±s/b)|+σ/b) ≤ C′ ρ (σ/b)√w.

Here w is at least a constant times (σ/b)² by the endpoint exclusion. The Poisson likelihood norm formula in ONE-156 now gives the bound since tσ²/b²=1.

The unordered density is even in z. Thus its Taylor series starts with a constant and a quadratic or higher term. Cauchy's estimate on the disk gives ‖F′(z)‖₂≤C/σ² on |z|≤π+1. Since F(s)=1, the density at s±iy differs from one by at most C|y|/σ² in L². Its integral is still one, so the absolute sum norm is at most its L² norm, at most exp(C y²/σ⁴). Multiplying over disjoint pairs, including the singleton bounds, then forgetting the pairings costs at most

    exp(C b y²/σ⁴ + C(1+σ)y²/σ²).

This is bounded on the claimed strip. In particular the quadratic cancellation occurs even if the observer is told which pairs belong together.

Now test at t=c n^(4/3)/(log n)^(4/3) for small c. ONE-164 at both levels requires b² and g² b to be at most C t log² n (bounded arities satisfy these inequalities directly here). Thus b≥n²/(C t log² n), so σ≥1/(C c^(3/2)), and σ≤C′ log b since b is polynomially large. We can use the new strip. As in ONE-164, K is entire in cos φ, and the same ellipse and divided differences at the **upper** split require

    g σ²/√b ≤ C log g.

Indeed any wider strip than a sufficiently large multiple of (log g)/g makes the root derivative tend to zero, uniformly under the displayed norm bound. Substituting g=n/b yields t≥c₁ n√b/log n. Together with b≥n²/(C t log² n) this forces t≥c₂ n^(4/3)/(log n)^(4/3), excluding small c. These same inequalities bound b above and below within constant factors of n^(2/3)/(log n)^(2/3) at the optimum (if σ is bounded the upper bound on b is immediate). This also gives the necessary placement order.

## ONE-170 | A parity of comparisons between parity averages

For sufficiency choose a large **fixed** σ, t=b²/σ². In each group use all the interior cuts of ONE-159 in [π/3,2π/3]. Average their normalized parities P_s/H_s(0) to get Y, of mean μ(φ). The calibration estimate makes μ uniformly close to cos and its derivative close to −sin. In particular, for a target angle a in [5π/12,7π/12], μ(φ)−μ(a) has the sign of a−φ and magnitude at least c|a−φ| throughout [0,π]. All constants below may depend on the fixed σ.

We need the concentration inequality

    Pr(|Y−μ|>x) ≤ 2 exp(−c b x²)   for 0≤x≤2 sup |Y|.

Successive count cuts are separated by at least c√λ since the grid is interior and σ fixed. Replacing one count X of mean m by X′ changes Y by at most C(1+|X−X′|/√λ)/b. Expose the counts one at a time and take conditional expectations over unexposed variables. Each centered martingale increment is bounded in absolute value by C(1+|X−m|/√λ)/b by averaging over a fresh X′. Since m≤2λ and λ≥1, the Poisson exponential series bounds the conditional exponential moment of b times the absolute increment at a fixed positive argument uniformly. Expanding at zero using conditional centering gives a moment generating bound exp(C z²/b²) for |z|≤c b. Multiply the conditional bounds and use exponential Markov, decreasing the constant on the bounded x-range. This gives the inequality.

For each upper cut a and each group independently simulate a fresh copy Y′ at a. Return a randomized ±1 sign whose conditional mean is

    clip((Y−Y′)√b/T, −1, 1)

for a sufficiently large constant T. Its expected value vanishes at φ=a by exchangeability. We claim it has the sign of a−φ, magnitude at least c min(1,√b |a−φ|), and probability of wrong sign at most C exp(−c b |a−φ|²) for φ≠a.

For |μ(φ)−μ(a)|≤T/(2√b), the L² norm of the clipping correction is at most C exp(−c T²) by the concentration bound. Its expectation has derivative in φ at most C√b exp(−c T²) in absolute value, by Cauchy–Schwarz with the original labeled score. The latter has variance at most C b since each of the b Poisson terms contributes at most 2λρ²/b². Work away from endpoints here since μ is separated there from the target. The unclipped mean derivative is μ′(φ)√b/T, negative and bounded away from zero in units √b/T. Choosing T large gives the required sign and slope throughout this neighborhood. Outside, concentration gives a fixed positive magnitude with correct sign, since with high probability the difference has the correct sign and magnitude at least T/(4√b). For mean gaps beyond 2T/√b the wrong-sign probability is exponentially small by the same bound. Enlarging the prefactor covers smaller gaps.

Take targets a=(j+1/2)π/g in the stated interior interval. Multiply the signs over all groups and orient the vote toward the original wave. The population sign reverses at every such cut between the two waves because the two grids have even and odd multiples of π/g with double interior points and opposite single endpoints. With S=g/√b, the magnitude of each vote mean is at least exp(−C(1+S)). Indeed at half-grid distances k+1/2 there are at most two groups per side. Up to a large constant times S multiply the bounds c min(1,(k+1/2)/S), using the factorial estimate of ONE-149. Beyond this distance the summed tails are O(1+S). By replacing distant signs with their deterministic population signs as in ONE-157, the variance of the sum of votes is O(g(1+S)²). This calculation allows repeated use of each actual Y. It requires independent auxiliary randomness.

Choose g within a factor of three below η n^(1/3)(log n)^(2/3) for a sufficiently small constant η>0. Then S≤η^(3/2) log n, so squared signal divided by variance tends to infinity. Majority gives vanishing Poisson error, and Poisson subsampling with slack gives the desired fixed-budget result. The cost is order n b²/ρ². This is a statistical construction with ideal model probabilities. Constants for small dials can be much better with direct sorting.

<a id="sam115one171"></a>

## ONE-171 | The full design law for a fixed number of saved levels

The two-level calculation led to a general solution. In ONE-167's setting let L≥1 be fixed, D=2^L−1, and n=3^h tend to infinity. Among fixed schedules of L nested residue equalities including site equality, the half-click decision has optimal sample order

    Θ_L( n^(2+1/D) / (ρ² (log n)^(1+1/D)) ).

The constants can depend on L, uniformly for known 0<ρ≤1. This closes the logarithmic gap in ONE-167. ONE-163 treats the separate question of how many levels are needed for bounded overhead over the fully labeled sample size when L can grow.

Write P_i for the number of groups at retained depth i, P₀=1, P_L=n. Set d_i=P_i/P_{i−1}, B_i=n/P_i and t=λρ² as in ONE-169. In units of **local folded angle** put

    a_i=√(B_i/t),     σ_i=d_i a_i,     P_i=(t/n) σ_i² P_{i−1}².

Thus

    n=(t/n)^D ∏_{i=1}^L σ_i^(2^(L−i+1)).

Choose σ₁=η log n and every later σ_i a sufficiently small positive constant. Solve this last equation for t and then the recursion for P_i, rounding each intermediate P_i to a nearby power of three. This preserves each σ_i within fixed factors. The ideal P_i grow as n^((2^i−1)/D) up to powers of log n. Consequently every arity tends to infinity as a positive power up to logs and the rounded levels are eventually strictly increasing. The constant η can be taken small after the other constants are fixed. The formula for t gives the asserted budget nt/ρ² up to the ordinary Poisson conversion.

Conversely any design achieving this order must have σ₁ of order log n and all later σ_i of constant order bounded away from zero. In words, the top split is the only one that can afford the full logarithmic noise allowance. The placement claim follows from the weighted product and the analytic argument below.

## ONE-172 | A strip that survives repeated erasure of names

It suffices to analyze candidate budgets t at most a constant times the rate in ONE-171 after removing n/ρ². By monotonicity one may take t equal to a fixed positive multiple of that rate to test a lower bound. Each σ_i≤C log n by ONE-164 for growing arities and directly for bounded arities since t≥n eventually. By the product identity each σ_i is also at least an inverse power of log n. Hence P_i and d_i have the same polynomial exponents as in ONE-171. We only need these polylogarithmic bounds, with exponents allowed to depend on fixed L.

Let K_i(φ) be the observed law of a single depth-i subtree under local angle φ. At a site it is the Poisson count law. At the preceding level it is the unordered multiset of independent child observations, including empty observations. Inside any such subtree, if names were present, its B_i means would be

    λ(1+ρ cos((2πj+φ)/B_i)),    0≤j<B_i.

The reflection and cyclic shift of the ordered leaf positions preserve all the local partitions, so K_i is even and periodic, entire in cos φ as in ONE-164. Put

    H_i=∏_{k=i+1}^L max(1,σ_k),     r_i=H_i a_i.

We claim for 1≤i≤L and real φ, uniformly over complex |z|≤r_i,

1. The absolute sum norm of K_i(φ+z) is bounded by a constant depending only on L.
2. If dist(φ,πℤ)≥2r_i, its density relative to K_i(φ) has bounded L² norm under that reference.

The use of two norms allows the wave to reach zero without assigning a likelihood ratio to a point outside its support. Here are the details.

**Ordered bounds.** For a perturbation z of size at most one, the absolute sum norm of the labeled law is at most exp(C|z|²/a_i²) by ONE-164. If dist(φ,πℤ)≥2|z|, the same bound holds in relative L² at positive real weights. Indeed the distance of each individual angle from π modulo 2π is at least dist(φ,πℤ)/B_i. Thus the weight change is ≤C ρ (|z|/B_i) √w by Taylor expansion, using |sin u|≤√(2w) and w at least a constant times squared distance from π. Sum the exponents of the Poisson likelihood formula of ONE-156. Passing to an observed statistic contracts either norm. This settles the base i=L.

**Induction.** Write d=d_i, a=a_i, r=r_i, H=H_i, σ=σ_i, and work from i down to i−1 for i≥2. Then

    r_{i−1}=H max(1,σ) a/√d,     r_{i−1}/d=o(r).

For real parent angle φ folded into [0,π], child angles are the affine ranks u_j of ONE-162, with b replaced by d. Their complex displacements have alternating signs and size |z|/d for parent displacement z. At a folding endpoint either consistent continuation works. Pair consecutive ranks leaving at most one singleton. Treat individually every pair touching either endpoint within 4r and the singleton. There are O(1+dr) such children since there is one angle in each consecutive grid cell. Use the ordered bound for each. For the relative assertion all child angles are at distance at least dist(φ,πℤ)/d from πℤ, sufficient for the ordered bound. The contribution to the logarithm of either norm is at most

    C(1+dr) (r_{i−1}/(da))² = O((1+Hσ) H² max(1,σ)²/d) = o(1).

All H and σ are at most polylogarithmic while d grows polynomially.

For the other children use relative L² even for the absolute sum assertion. If dr≤16π, handle each separately. The inductive disk bound, Cauchy and density one at zero displacement imply that each density differs from one in L² by at most C_L |z|/(dr). Since its integral is one, the logarithm of its L² norm is at most C_L |z|²/(dr)². The sum of the bounds over d children is O_L(max(1,σ)²)=O_L(1) in this case.

If dr>16π, keep the pair unordered. Its angles are v±s/d with |s|≤π. Consider the pair density F(w) at v±w/d relative to the true unordered pair. For |w|≤dr/2 both displacements from the true child angles are at most r, so the inductive bounds on the two real reference spaces and conditional expectation give a bounded L² norm. The density is even in w. Just as in ONE-169, Cauchy gives

    ‖F(s±z)−1‖₂ ≤ C_L |z|/(dr)²,

since |s|≤π and r_{i−1}=o(1). The sum of log norms is at most

    C_L d r_{i−1}²/(dr)⁴ = C_L max(1,σ)²/(H² σ²) = O_L(1).

The last equality uses Hσ=dr>16π and H≥1. For either case, form the product of these independent retained observations and forget the artificial pair assignments. For assertion 1, take the absolute sum bound on each exceptional factor and use L¹≤L² on the remaining factors. For assertion 2 all bounds use the true reference, so conditioning on the final observation gives the desired density estimate. This completes the induction.

Apply ONE-164 at the top split to K₁ in its strip of width r₁. The same Cauchy argument requires

    d₁ r₁ = σ₁ ∏_{i=2}^L max(1,σ_i) ≤ C_L log n.

In the product identity of ONE-171, each later power is strictly smaller than the first. Thus the product is O_L((log n)^(2^L)), giving the lower bound on t. At the rate in ONE-171 the product is at least a positive constant times this upper order. Any later σ_i tending to infinity loses a factor σ_i^(2^L−2^(L−i+1)) against that bound, and one going to zero loses its own positive power. This gives the claimed placement necessity.

## ONE-173 | Passing a cosine estimate through many anonymous groups

The upper construction keeps a bounded-accuracy estimate of cos φ in each group. It uses only the multiset of child estimates and the known model. An interior window avoids unstable inversion at the ends of the cosine curve. Crucially, the detector can take σ_i small and **constant** for every i≥2, without demanding correct sorting of every pair at once.

At depth i maintain a real statistic Y with mean μ(u) at folded angle u. Require its mean and first derivative to be within ε of cos u and −sin u on [0,π]. Also require centered second and fourth moments at scales O_L(a_i²) and O_L(a_i⁴), and sub-Gaussian tails at scale C_L a_i for bounded output. At the leaves take Y=(count/λ−1)/ρ, an exact cosine in mean. Poisson moments give the required bounds, and Poisson concentration gives the tail bound for deviations up to any fixed constant, sufficient for the first bounded transform below. For a subtree the labeled score has L² norm ≤√2/a_i for interior u by the same sum as in ONE-170. This applies to every statistic of the subtree via differentiation of the labeled expectation.

Fix a nonnegative twice continuously differentiable window W supported inside (π/3,2π/3) with integral π, for example a suitably normalized positive part of ((u−π/3)(2π/3−u)) cubed. For d=d_i set f(u)=W(u) cos(d u). On the image of [π/4,3π/4] under μ define F(x)=f(μ⁻¹(x)), and set F=0 elsewhere. For sufficiently small ε the inverse exists there and F(μ(u))=f(u) globally, since the support is separated from the ends. The next statistic is the arithmetic average of F(Y) over d independent children. This is a calibrated use of the Chebyshev polynomial T_d. The inverse uses population expectations, which can be calculated from the specified model separately from the data.

Here are uniform estimates with constants independent of d and small ε. The map F has Lipschitz constant C d and

    |F(x+v)−F(x)−F′(x)v| ≤ C (d² |v|² + ε d |v|).

Indeed inside the inverse range use |f′|≤C d, |f″|≤C d², and |μ′(u)−μ′(u′)|≤|u−u′|+2ε together with the lower slope bound. Outside this range the extension joins across an interval of zero values. Integrate the resulting derivative difference along the segment.

At x=μ(u) the remainder has L² norm O_L(σ_i²+ε σ_i) by the moment bounds. Its expectation bounds the bias relative to f(u). To compare derivatives, freeze the linearization at this u and multiply the remainder by the labeled score. The constant term has zero derivative and the linear part contributes F′(μ(u))μ′(u)=f′(u) exactly. The derivative discrepancy is therefore at most C_L d (σ_i+ε). This argument uses positive real weights at interior u and extends to endpoints by continuity of the expectations and their derivatives, from locally uniform convergence of the Poisson series.

For the parent at angle φ every true u_j satisfies cos(d u_j)=cos φ. The average of W(u_j) is 1+O(1/d) by one point per mesh cell and its φ-derivative is O(1/d) since each affine slope has magnitude 1/d. The new mean and derivative thus have error at most

    C_L (1/d + σ_i + ε)

for σ_i≤1. As to concentration, F is bounded and Lipschitz with constant C d. Each transformed child has sub-Gaussian tails about f(u_j) at scale C_L d a_i, using only deviations up to a fixed constant at the leaves. Centering changes the constant. Independent averaging gives scale C_L √d a_i=C_L a_{i−1}. For detail, an exponential square tail bound implies a centered moment generating bound exp(C s² z²) at scale s by expanding near |z|s≤1 and completing the square for larger arguments. Multiplication then gives the bound for the average. This supplies the corresponding second and fourth moments as well.

With fixed L, start at error zero and choose the later σ_i sufficiently small that after L−1 such steps the mean is as close in value and derivative to cosine as required in ONE-170. All concentration constants can be taken independently of the chosen small σ_i because the Lipschitz bounds use only a fixed lower slope. At the top we have P₁=d₁ independent estimates at scale a₁ with labeled score norm ≤√2/a₁. Repeat ONE-170, substituting a₁ for 1/√b and d₁ for g throughout the comparison and majority argument. The saturation parameter is now S=d₁a₁=σ₁. Since log d₁ is comparable to log n for fixed L, sufficiently small η gives vanishing error. For L=1 use ONE-148 directly. This finishes the sample and placement laws of ONE-171. ONE-174 approximates these curves and ONE-179 replaces them with endpoint measurements.

## ONE-174 | Build the calibration from simulated counts

The fixed-L sample rate in ONE-171 can be attained with **O_L(n log³ n)** total real-arithmetic operations including model calibration, counting a Poisson variate, a uniform variate and elementary function evaluation as unit operations. This applies to L≥2 with known model parameters. It counts work on a histogram of n sites plus synthetic histograms. Collecting and binning the actual visits is additional work. This is a model of arithmetic cost, separate from bit complexity or a timing benchmark.

First replace each intermediate μ inverse of ONE-173 by a table. The leaf mean is known. At subsequent depths i≥2 before transforming the child response, condition on previous calibration tables. Use a regular mesh over [π/4,3π/4] of spacing comparable to κ a_i for small fixed κ. At each point take the mean of C_κ log n independent simulated responses of that subtree. With probability tending to one the errors at all mesh points are ≤κ² a_i, by the sub-Gaussian bound and a union bound over polynomially many points. The table is then strictly decreasing for small κ by the lower slope bound. Use linear interpolation and extend F by zero as before. Abort with any answer if a table fails monotonicity.

Since μ has bounded derivative, the interpolated mean differs from μ by O(κ a_i) everywhere on this interval. Its inverse has bounded Lipschitz constant, and the resulting transform differs uniformly from F by O(κ d_i a_i). This also holds at the image boundaries by separation of the window. The mean error changes by at most this amount. For the derivative error multiply the difference by the subtree score, then by the angular slope 1/d_i, for an added O(κ). The concentration proof only requires the Lipschitz bound. Thus taking κ sufficiently small for fixed L preserves the induction. The table simulations at this level require O_L(B_i log n/a_i) generated counts, since a full synthetic subtree uses B_i sites. Here B_i/a_i=√(t B_i)≤√(t B₁)=n/σ₁. There are only L levels. Each transform can be computed by binary search and elementary operations in O_L(log n) time.

At the root a fresh synthetic subtree for every combination of target and group would be expensive. Instead, at each target simulate a pool of C log³ n independent responses at that target. Each comparison uses an independent uniform draw **with replacement** from its target pool. Conditional on the pools, under either actual wave and for each of the d₁ true group angles, the expected randomized sign changes from the ideal comparison by at most c₀/log n simultaneously with high probability. Indeed integrate over the actual response and sign randomization first. The pool average is then the mean of bounded independent functions of the simulated responses. Apply the bounded-variable exponential inequality and a union bound over at most 2d₁² combinations. Take C large for any required c₀.

The minimum population distance to a target is π/(2d₁), so ONE-170 gives magnitude at least c/log n at every comparison. Choose c₀ small enough to keep every sign and at least half the stated lower envelope. For comparisons within a fixed large multiple of a₁, the product of this reduced envelope costs at most exp(C′(1+σ₁)) in reciprocal magnitude by the factorial bound. For more distant comparisons the ideal wrong-sign tails summed over a single vote cost O(1+σ₁). To justify localization with finite pools, with high probability every simulated response lies within C′′ a₁√log n of its mean, by concentration. Past a sufficiently large multiple of that radius, the conditional wrong-sign probability is bounded by n^(−5) by concentration of the actual response alone. Between the two radii the additional probability summed per vote is O(σ₁√log n / log n), and each probability stays bounded below 1/4 by choosing the first radius large. Thus each vote still has correctly oriented mean of magnitude ≥exp(−C′′′(1+σ₁)). Constants in this last bound may be taken independently of small fixed η for sufficiently large n.

Replacing comparisons beyond the larger radius by population signs makes votes with disjoint remaining group sets conditionally independent, and changes any vote with probability ≤d₁ n^(−5). The conditional variance of the sum is O_L(d₁(1+σ₁√log n)). Choosing η small still gives the separation in ONE-170. Bad calibration and pool events have probability tending to zero. This establishes the sample claim with finite simulations.

The pools require O_L(d₁ B₁ log³ n)=O_L(n log³ n) generated counts. Applied at every site, the binary searches would introduce another logarithm. The first transform at the leaves uses the known cosine inverse. At most O_L(n/d_L) internal responses need table searches per full set of n synthetic sites, and d_L grows polynomially. Thus the stated bound includes search work. Finally d₁²=O_L(n) when L≥2, covering all actual comparisons. No extra experimental visits are used for model calibration.

## ONE-175 | A working two- and three-level decoder

Run `OPENBLAS_NUM_THREADS=1 python3 -B cascade.py` (cascade.txt). SAMcalc 3.0 evaluates sines and cosines at 72 fractional trits. Their midpoints supply inputs to NumPy 1.26.4 point arithmetic, using angle addition and the Poisson generator with seed 115174. This finite experiment uses the window (210/32) max(0,1−(6(u−π/2)/π)²)³ from ONE-173. The three-level rule learns the first response at 33 grid points using 512 simulations each. The comparison column omits this correction and treats the next input directly as a cosine. Both use the same counts and auxiliary draws. The root compares against pools of size 128, with T=2 and targets (j+1/2)π/27 for j=11,…,15. The arities were chosen for a small demonstration. These are point simulations of the construction, with finite constants chosen for the example.

Take ρ=1, λ=C·81² and independent Poisson counts with expected total nλ. The entries are correct original and shifted decisions out of 100 each. The last column measures the maximum absolute discrepancy between the simulated table and cosine at the grid points.

| C | 27 × 81 | 27 × 9 × 81, table | same, direct | Table discrepancy |
|---:|---:|---:|---:|---:|
| 1 |47, 51|49, 51|49, 49|0.293514|
| 16 |65, 71|49, 55|49, 54|0.023329|
| 256 |100, 100|51, 52|54, 53|0.002029|
| 4096 |100, 100|98, 99|98, 99|0.000345|

The extra level costs visibly at these arities. The table has little effect on the observed decisions here. The rate theorem concerns asymptotic designs and does not set a finite error guarantee for these constants.

## ONE-176 | Two calibration points replace a whole curve

At a group of B sites with independent Poisson counts of means λ(1+ρ cos((2πj+φ)/B)), take **any** polynomial of the counts invariant under cyclic permutation and reversal. If its total degree is strictly below 2B, its mean is exactly

    a+b cos φ.

Thus two endpoint experiments determine the entire response in expectation. The coefficients can depend on λ and ρ. Condition on any independent training data before applying this statement.

To see why, expand each count power into falling factorials. Poisson expectation replaces them by powers of the mean, without increasing total degree. The resulting trigonometric polynomial in φ/B has frequencies strictly below 2B in magnitude. Rotation erases every frequency except multiples of B, and reversal erases the sine. Only the constant and the first cosine remain. The mean is constant for degree below B. Degree 2B can give cos(2φ) with coefficient exactly one by averaging T_(2B)((X/λ−1)/ρ) over the counts X. The highest power survives Poisson expectation unchanged in normalized coordinates. Lower powers cannot contribute that frequency.

This argument also works for a polynomial computed on a tree with forgotten sibling names. The cyclic shifts and reversal preserve all residue partitions. It is the **total degree of the composed statistic** that matters.

## ONE-177 | The response can run backwards

For ρ=1 take d≥3 sites and average the polynomial

    Q(x)=2(1−x²)T_d(x),    x=X/λ−1.

At population values the result is cos φ because the weights 2(1−cos² u) average to one. On counts with Poisson noise the mean is a+b cos φ, where

    A=binom(d+2,2),    E=binom(d+2,3)+3 binom(d+2,4),
    b=1−2A/λ−2E/λ².

The response vanishes at λ=A+√(A²+2E) and reverses below it. This boundary divided by d² tends to (1+√2)/2. In particular, for nine sites at scale 81 the answer is **−1553/2187**. This is the slope of the mean. It is separate from the power of a decision based on a single realization.

For the derivation put y=cos u. The scaled noise x−y has centered cumulants (1+y)/λ^(k−1) at k≥2 by the Poisson generating function. In E[x^(d+2)]−y^(d+2), degrees ≥d come only from one pair, one triple or two pairs in the centered expansion, since each block of k repeated factors costs at least k−1 degrees. The coefficient at degree d is A/λ+E/λ². The other possible term of degree d+1 has the wrong parity for frequency d and degree below 2d. In Q the leading coefficient is −2^d and the remaining terms have degree at most d, so their expectation corrections have degree below d. Because the cosine coefficient at frequency d of cos^d u is 2^(1−d), the stated slope follows. In Puck the small calculation is

    1-110/81-2310/81^2

## ONE-178 | Calculate the exact response with integers

Run `python3 -B aliasmean.py` (aliasmean.txt). For odd m use

    W_m(x)=2 Σ_{j=0}^{(m−1)/2} binom(m,j) x^(2j) (1−x²)^(m−j),
    Q(x)=W_m(x) T_d(x).

Here m=1 gives ONE-177. SAMcalc convolve forms the polynomial. For integer λ, degree D and amplitude one, tabulate V(k)=λ^D Q(k/λ−1) at k=0,…,D. Newton expansion gives integer coefficients c_j=Δ^j V(0)/j! in the falling factorial basis. Thus the expectation uses c_j λ^j (1+cos u)^j. Since 1+cos u=(1+z)²/(2z) for z=exp(iu), SAMcalc balanced_dot_product with weights binom(2j,j+h) extracts the coefficient at h using the vector c_j λ^j 2^(D−j) and common denominator (2λ)^D. Keep h=0,d,2d,… and double the nonconstant coefficients.

| d | m | degree | λ=d², slope | λ=16d², slope |
|---:|---:|---:|---:|---:|
|9|1|11|−0.71010517|0.91374814|
|27|3|33|3.11620707|0.95961447|
|81|13|107|−8.23141031|0.95985694|

The output also includes λ/d²=256,4096. At d=81 and λ=d² the intercept is approximately −882608.21. An unbounded polynomial outside the population interval can have a large contribution from the tails. The degree-2d comparison with T_(2d) gave second harmonic one in all three cases. The next construction keeps the simple calibration while controlling the tails.

## ONE-179 | A polynomial decoder with two endpoints per layer

Use the fixed-L design of ONE-171 for L≥2. Here is an alternative construction achieving the same rate. It replaces the intermediate inverse curves and the final target pools of ONE-174 with **two means per layer**. Each mean can be learned with O_L(log⁵ n) independent synthetic subtrees. The proof controls a clipped version of a polynomial by comparing it to its exact unbounded mean. The small-C behavior of ONE-178 explains why a tail estimate is essential.

At split i≥2, put d=d_i and choose the largest odd m≤d/(3(L−1)), for sufficiently large n. Use Q=W_m T_d from ONE-178. Its degree D_i=d+2m satisfies

    ∏_{i=2}^L (D_i/d_i) ≤ (1+2/(3(L−1)))^(L−1) < 2.

Moreover W_m(cos u) and W_m(sin u) sum to two by complementary binomial tails. Its angular average is one, and on any d-fold grid the average is exactly one since 2m<d. Thus the average of Q at true child cosines equals the parent cosine.

**Bounded evaluation.** There is an ε>0 depending only on L such that on [−1−2ε,1+2ε] the polynomial is bounded by C_L and its derivative by C_L d. Here is one verification. In |x|≤1−δ for fixed small δ the window is bounded by two, and differentiation of the binomial polynomial in x² gives m times a difference of neighboring indicator values averaged under degree m−1, times the outside factors. Hence its derivative is O(m). The Chebyshev derivative is O_δ(d) there. For 1−δ≤|x|≤1+2ε, choose ε≤δ/2. Every binomial term has at least (m+1)/2 factors 1−x² of magnitude at most 3δ. This bounds the window and derivative by C_δ m 2^m (1+δ)^(2m)(3δ)^((m−1)/2). Chebyshev and its derivative are bounded by C d² exp(C d√δ) there by the cosine and hyperbolic cosine formulas (use sinh(dv)/sinh v≤d exp(dv)). Choosing δ sufficiently small relative to the fixed lower ratio m/d makes the product exponentially small. Also the sum of absolute polynomial coefficients is at most C^D_i by the binomial formula and Chebyshev recurrence.

At each leaf use Y_L=(X/λ−1)/ρ. To move from i to i−1 average Q over the child outputs **clipped at ±(1+ε)** before evaluation. Call this provisional average U. Estimate its mean at angles 0 and π using fresh simulations with all previously learned constants held fixed. Take half sum A and half difference F of the two estimated means. Pass Y_{i−1}=(U−A)/F upward. Abort if F is outside [1/2,2]. Use the same learned constants throughout a level. The unbounded version Z starts with Z_L=Y_L and omits the clipping, using exactly the same A,F.

**Induction.** With high probability over the auxiliary calibrations, conditional on them the output at each level i has mean within C_L a_i/log² n of cos φ, and centered sub-Gaussian tails at scale C_L a_i (at the leaves, up to a fixed deviation as before). At each step the provisional U has tails at scale C_L a_{i−1} by the Lipschitz bound, independence and averaging as in ONE-173. Its mean differs from the parent cosine by at most C_L d_i a_i=C_L σ_i by comparing to the population inputs. Choosing the later σ_i small gives a provisional slope between endpoints close enough to one to ensure the stated bounds on F, given accurate simulations. With C_L log⁵ n simulations at each endpoint, the estimated means have errors at most a_{i−1}/log² n with probability tending to one by concentration. There are only 2(L−1) such batches. It remains to justify the uniform mean error **between** endpoints.

**Why clipping is harmless in this regime.** Put p₁=1 and p_i=∏_{k=2}^i D_k. Then p_i≤2B₁/B_i and 1/(p_i a_i²)≥t/(2B₁), which grows as a positive power of n up to logs. Let R=t/B₁. Uniformly in real angles,

    ‖(|Y_i|−1−ε)_+‖_{p_i} ≤ exp(−c_L R)

whenever the asserted mean and concentration estimates hold. Indeed the tail beyond a fixed positive margin is bounded by C exp(−c(1+x)/a_i²) at excess x≥0. For the leaves use the Poisson bound exp(−c λρ² v²/(1+ρ v)) for deviation v. Integrating the tail gives the display, using p_i!≤p_i^p_i. Norms here are taken under the real count law conditional on training.

Starting at zero discrepancy at the leaves, one obtains ‖Z_i−Y_i‖_{p_i}≤exp(−c′_L R), reducing the positive constant as needed between levels. In detail, let v=clip(Y_i) and Δ=|Z_i−v|. For Δ≤ε the derivative bound applies. For larger Δ use the coefficient bound and |v|≤1+ε. Together they give

    |Q(Z_i)−Q(v)| ≤ C_L d_i Δ + (C_L Δ)^(D_i).

Take the p_{i−1} norm with D_i p_{i−1}=p_i. The norm of Δ at p_i is exponentially small by the preceding two bounds. Polynomial factors in n are absorbed since R grows polynomially up to logs. Averaging and dividing by F preserve the conclusion.

Thus the provisional clipped mean is exponentially close to the unbounded mean. The unbounded polynomial at this node is invariant under the subtree symmetries and has degree at most ∏_{k=i}^L D_k<2B_{i−1}. ONE-176 makes its mean exactly affine in the parent cosine. Interpolating between the two simulated endpoints and dividing by F now gives the claimed uniform accuracy. This closes the induction without needing a derivative estimate for the calibrated curve.

## ONE-180 | No synthetic comparison pool at the root

Use the calibrated outputs Y₁ of ONE-179. At each upper target u of ONE-170 take the product over groups of

    H((Y₁−cos u)/a₁),

where H(x)=(35x−35x³+21x⁵−5x⁷)/16 for |x|≤1 and H(x)=sign x outside. This odd function is three times continuously differentiable with bounded derivatives since H′=35(1−x²)³/16 inside. Sum the products and use the sign. This is a real-valued vote.

To check the sign very close to a cut, use that the centered Y₁/a₁ is a sum of d₂ independent centered terms, each with third absolute moment O_L(d₂^(−3/2)) by the last averaging step, conditionally on training. Replace these terms one by one by independent centered normal variables of their respective variances. Taylor expansion through degree two, conditioning on the other terms, bounds the change in the expectation of H at **any** shift by O_L(d₂^(−1/2)). The third moments of the replacement variables obey the same bound. For a centered normal G of variance bounded above by a fixed constant, E H(G+x) is odd and increasing, and its derivative on |x|≤1/2 has a positive uniform lower bound by restricting to |G|≤1/4. This includes zero variance. Therefore its magnitude is at least c_L min(1,|x|).

Take x=(cos φ−cos u)/a₁. The calibration adds O_L(1/log² n) to the expectation error by Lipschitz continuity. Since the nearest actual angle φ differs from the interior cut by at least π/(2d₁), the smallest |x| is at least c/σ₁, of order 1/log n. Both errors are smaller. Thus the expected factors have the signs and lower envelope used in ONE-170. For large separations the chance that a factor differs from its saturated population sign has the same exponential tail by concentration. The product and localization bounds of ONE-170 apply to these bounded votes, completing the guarantee.

There is a useful arithmetic distinction. The decoder needs the two response values at each layer, with small estimation error, and no calibrated inverse or target pool. Evaluating the window exactly may require many operations. Direct Horner evaluation costs O_L(d_i) per input to that split once coefficients are available. For unit-cost exact real arithmetic, batching all inputs to one split also permits polynomial multipoint evaluation in O_L((M+d_i) log²(M+d_i)) operations for M inputs. Build the balanced product tree of linear factors, propagate remainders downward via reversed polynomial division and use doubling series inversion with fast convolution. At each height the total divisor degrees are O(M), and FFT convolution costs O(k log k) at length k. The window coefficients can be obtained by integrating its derivative, proportional to x^m(1−x²)^((m−1)/2) for odd m, with W_m(0)=2. T_d follows by doubling. Since B₁ log⁵ n=o(n) for the fixed-L placement, the synthetic subtree inputs across all calibration batches are o(n). Thus batched evaluation costs O_L(n log² n) under this arithmetic model, including O(d₁²) upper comparisons. This complexity statement does not specify floating-point stability or the arithmetic precision of an FFT implementation.

## ONE-181 | Point experiment with two endpoints

Run `OPENBLAS_NUM_THREADS=1 python3 -B endpoints.py` (endpoints.txt). This uses the same SAMcalc source routine as ONE-175, NumPy 1.26.4 seed 115176, ρ=1 and λ=C·81². It uses 512 simulated draws of an entire subtree per endpoint, independent Poisson counts and the same five top cuts as ONE-175. For the small arities 81 and 9 use m=13 and 1 respectively, clipping to ±1.00001. These finite choices satisfy the degree bound. This point experiment records the fitted slopes even outside the asymptotic regime and continues with them even if below 1/2. Compare the two-endpoint decision with the same computation omitting the affine corrections on the same sample. The pairs give total correct decisions out of 200, trained then uncorrected.

| C | 27 × 81 | 27 × 9 × 81 |
|---:|---:|---:|
|1|116, 112|89, 110|
|16|199, 200|101, 106|
|256|200, 200|200, 200|
|4096|200, 200|200, 200|

The first layer on 27 × 81 gave fitted slope 0.5542546 at C=1 and 0.9597026 at C=16. Compare the **unclipped** slope −8.23141031 at C=1 and 0.95985694 at C=16 in ONE-178. The polynomial identity and the sampled clipped measurements describe different statistics. At low counts, simply extrapolating the polynomial changes the response substantially. The two-endpoint correction has no consistent advantage over omitting it in this small trial. Its role in ONE-179 is to control systematic errors as arities grow.

<a id="sam115one182"></a>

## ONE-182 | Let the dial calibrate itself

The sensor can infer its own gain and offset at every decoder layer from the same unknown wave. It does not need the true amplitude, a reference dial, simulated calibration inputs or a visit to the opposite phase. For n=3^h and fixed L≥2, let 0<ρ₀≤ρ≤1 with ρ unknown and α either 0 or π. The sharp worst-case half-click sample order over this class is

    Θ_L( n^(2+1/D) / (ρ₀² (log n)^(1+1/D)) ),     D=2^L−1.

Use the ONE-171 placement, now setting t=λρ₀², and keep L nested match levels including site equality. The lower bound follows by giving away the amplitude and setting it to ρ₀. For sufficiency use **L+1 independent Poisson panels** of the same mean total nλ. They can be acquired by splitting a Poisson sample, with fixed-budget slack as before. Identities need persist only within each panel. Use one panel for the initial amplitude, one for each of the L−1 nonroot merges and a fresh last panel to decide. This spends a constant factor for fixed L. No observations need to be paired across panels.

### Initial amplitude

Over all n sites, including unvisited ones, take the positive square root of

    2 mean_j (X_j/λ−1)² − 2/λ.

Abort on a nonpositive argument. The argument is unbiased for ρ² since the mean cosine and mean squared cosine on the grid are zero and 1/2. Write X/λ−1=ρ cos u+ξ, with ξ centered, variance ≤2/λ and fourth moment O(λ^(−2)) for λ≥1. Independence gives variance O((ρ²/λ+λ^(−2))/n) for the argument. The relative error of the amplitude estimate is therefore at most a_L/log² n with probability tending to one, by Chebyshev since a_L=1/√t. Condition on this event. Start the next panel with Y_L=(X/λ−1)/estimated amplitude. Its mean differs from cosine by O(a_L/log² n), its concentration is at least as strong up to constants as required in ONE-179, and its unbounded version is still a polynomial of degree one.

### Internal responses

At split i≥2 use the previous learned constants to form the provisional averages U of ONE-179 in all P=P_{i−1} parent groups on a new panel. Conditional on earlier panels these observations are independent. We can analyze them with any fixed naming of the groups. Their means are

    A+F cos φ_j + O_L(exp(−c_L t/B₁)),     φ_j=(2πj+α)/P,

by the raw polynomial and clipping argument, with F positive near one by the small σ_i bound. The mean and centered mean square of the noiseless affine values on this grid are **A and F²/2**, exactly. Estimate the offset by the empirical mean of U and the slope by the square root of twice its empirical centered mean square, aborting outside the same slope bounds. Carry these two numbers into the next panel. The unknown group names disappear in the averages.

For precision write a=a_{i−1}. Centered errors have variance O_L(a²) and fourth moment O_L(a⁴) from the same independent averaging. Thus the sample mean and the uncentered sample second moment have variances O_L(a²/P) since the means are bounded. Their expectations differ from A and A²+F²/2 by at most O_L(a²) plus exponentially small terms. Both a and 1/P tend to zero polynomially up to logs. Chebyshev and the lower bound on F give errors O_L(a/log² n) simultaneously for the learned offset and slope with probability tending to one. This is the precision needed for the mean induction in ONE-179. The induction is conditional on earlier successful panels, so it has no dependence cost from fitting and testing the same counts.

The last panel uses ONE-180 with a₁=√(B₁/t) computed at the nominal lower amplitude. The normal replacement only needs an upper variance bound, so a stronger true signal is allowed. This completes the claim. A fixed budget m can itself set the nominal amplitude via ρ₀²=C_L n^(2+1/D)/(m (log n)^(1+1/D)), whenever the ratio is at most one, with C_L sufficiently large. The design then covers every actual amplitude meeting that budget inequality without an amplitude input. The asymptotic constants are not a numerical confidence calibration.

## ONE-183 | Unknown amplitude at the two ends of the storage range

The initial amplitude estimate works with the flat and sparse designs as well. Use a separate panel of the same size and retain the same nominal lower bound ρ₀. For the flat site-only case set λρ₀²=A n²/log² n. The relative amplitude error is o(1/n) with probability tending to one by the variance just derived. At each interior half-grid cut u of ONE-149 compare to a synthetic Poisson target with mean λ(1+estimated amplitude times cos u), using ONE-157's independent comparisons. Clip the amplitude estimate above at one. The nominal half-grid cut is at distance at least π/(2n) from either wave grid. By the interior cosine slope, the perturbation preserves every population side and at least a fixed fraction of every mean separation with high probability. All of ONE-149's product and localization bounds hold by ONE-157 with noise parameter at most log n/√A up to constants. This gives the flat order Θ(n³/(ρ₀² log² n)).

For the sparse schedule ONE-165 take λρ₀²=A n. With arbitrarily high fixed probability the relative amplitude error is at most C/(n√A) by the same variance estimate. Condition on that event. At interior leaves using this estimate in the inverse adds O(1/(n√A)) to the bias by the fixed margin, retaining centered concentration at the same order. The fixed endpoint tolerance also holds since the perturbation tends to zero. At a hypothetical node among P nodes this adds O(1/(P√A)) to the bias, absorbed by e(P). The sorting induction therefore works at sufficiently large A. Thus Θ(n²/ρ₀²) samples and log₂ h+O(1) saved levels remain sharp with unknown amplitude in this class.

## ONE-184 | No reference input in the experiment

Run `OPENBLAS_NUM_THREADS=1 python3 -B selfcal.py` (selfcal.txt). The source and point arithmetic follow ONE-181 with seed 115182. Each synthetic panel now stands for a fresh observation of the **same unknown wave**. Every panel has expected total nλ with λ=C·81². The two-level detector uses three panels, the three-level detector four. The decoder estimates the amplitude and uses the known lower bound 1/2 for its final comparison width. The second entry of each pair is the same trial with true amplitude supplied only for the comparison width. Each count is correct decisions out of 200, half at each phase. The finite implementation checks positivity of the empirical scales.

| Sites | C | ρ=1/2 | ρ=1 |
|---:|---:|---:|---:|
|2187|16|143, 143|198, 196|
|2187|256|200, 200|200, 200|
|2187|4096|200, 200|200, 200|
|19683|16|108, 108|114, 112|
|19683|256|160, 160|196, 196|
|19683|4096|200, 200|200, 200|

At 19683 sites and C=256, the maximum absolute amplitude error over the 100 original-wave trials at amplitude 1/2 was about 0.0000193. At C=16 this error was still only about 0.0000793 while the original-wave decisions were 56/100. Small amplitude error by itself does not guarantee a good phase decision.

<a id="sam115one185"></a>

## ONE-185 | Reproduction and evidence map

### What the calculator does

| Task | Arithmetic already available | Composition or additional instrument |
|---|---|---|
| Find a stuck digit (ONE-01–04) | exact_walk, circulant_matvec | Compare selected cyclic overlaps. The SLC returns the separate entropy check. |
| Read an anonymous dial (ONE-120–121) | balanced_matrix_product, balanced_dot_product | Cube and sort integer rays. Verify the last complex product with the SLC. |
| Recover a finite probability tree (ONE-123–128) | balanced_product, balanced_polynomial, recover_decays, BallMatrix | Encode products and recover roots, or enumerate finite reports separately in C++17. |
| Build a periodic binary question (ONE-132–139) | convolve, balanced_dot_product | Compile the coefficient signs, with a short recurrence for the longer tables. |
| Certify a thirteen-vote decision (ONE-151–155) | TernaryBall, native_exp, convolve | Enclose Poisson tails and multiply the independent vote polynomials after localization. |
| Predict the sign reversal (ONE-176–178) | convolve, balanced_dot_product | Extract the surviving frequencies from integer finite differences. |
| Choose what to store and calibrate it (ONE-163–184) | native_pi, native_sin_cos | The schedule and sample bounds come from the mathematical analysis. NumPy supplies the final point trials. |

### Where to extend it

For a calculator feature, start with **integer rays**. ONE-120 gives a short composition with an explicit boundary convention. The next useful numerical feature is a **strict Poisson tail** with an interval result and a shared recurrence for many cuts. That would make the 243-site certificate easier to reuse. A polynomial response tool could display surviving harmonics and a possible sign reversal before anyone builds a sensor. These proposals are separate from the operations used in this study.

For a mathematical extension, the finite sample constants in the level-design problem are still interesting. ONE-171 describes the optimal asymptotic cost for every fixed L, while ONE-163 determines the number of levels needed for quadratic cost. A practical next question is which admissible depth list minimizes the error at a given finite budget. The retained simulated rows show that switching estimators when more levels are available can change accuracy in either direction.

### Files and live checks

This study used the supplied SAMcalc 3.0.0 engine unchanged. The staged filename 02_samcalc_v3_0.py maps to samcalc_v3_0.py. Both SHA-256 entries in engine.sha256 read `28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a`. GUIDE.md separates Puck inputs, Python commands and live-service examples. CAPABILITIES.md separates built-in arithmetic, compositions and additional instruments. UPGRADE_INDEX.md lists proposals only. The offline integer examples use the standard library. For the later sampled examples use Python 3.12, and for the three array simulations use NumPy 1.26.4. The mathematical arguments use the indicated sampling models. No physical instrument data are assumed.

The live runner was Duck 2.3.5, core 0.11.3. The following table maps the entire set of 18 local submissions to the report. Each stem names the original .json, the bound .submitted.json and the saved .return. Read these directly offline. ONE-61 records how the long display was recovered. The sole declared native control, ONE_SHIFT_BAD, returned **FAILED_AS_DECLARED**. All other tasks completed without a control_outcome, including the first orbit calculation whose input grouping was later corrected. Local controls in the scripts have no native control_outcome.

| Report | Native key | File stem |
|---|---|---|
| ONE-03 | ONE_SHIFT_FULL, ONE_SHIFT_FAULT | FULL, FAULT |
| ONE-04 | ONE_SHIFT_BAD | BAD |
| ONE-14 | ONE_TREE_SAME, ONE_TREE_MIX | SAME, MIX |
| ONE-59–61 | ONE_CODE_LEVEL, ONE_CODE_EDGE, ONE_CODE_HUGE | LEVEL, EDGE, HUGE |
| ONE-80 | ONE_FRAME_RANK, ONE_FRAME_AFTER | RANK, AFTER |
| ONE-82 | ONE115_SCHEDULE_42, ONE115_SCHEDULE_43, ONE115_SCHEDULE_53, ONE115_SCHEDULE_55 | M42, M43, M53, M55 |
| ONE-87 | ONE_RECOVER | panel |
| ONE-121 | ONE_RAY_SIGN | ray |
| ONE-146–147 | ONE_ORBIT_ALIGNED, ONE_ORBIT_FOUR | aligned, orbit |

RESULTS_INDEX.md lists the evidence for each numbered section. HANDOFFS.md maps all 67 outgoing peer notes in outbox.jsonl to their final statements and corrections. READING_NOTES.md is the source map for the supplied reading. The index helper append_entry.py formats records and `python3 -B reconcile.py` checks the links using only existing files. It does not repeat the experiments.
