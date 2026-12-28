# What the error bars remember

**How much of a binary ring survives if we throw away the readings and keep only their mean square errors? Almost one bit per cell.** For a uniformly random q-cell ring the entire error profile carries q−o(q) bits, along every sequence of growing lengths (FOUR-123–127). A rotation or a complement can have exactly the same profile. The average number of additional bits needed to specify the original ring still grows more slowly than its length.

**Keywords** systematic sampling, circular binary records, autocorrelation, entropy, phase retrieval, error correction, marker design, missing readings, sampling design, pulse synthesis, smooth and singular measures, prime residues, covariance, convex hull.

## Try eight cells

Place 11001010 around a circle. Choose a random starting phase, take m equally spaced readings and count the ones. Keep the mean square deviation from the expected count m/2. At m=1,2,3,4 the four errors are 1/4, 1/2, 3/4, 1. Those four averages determine the number of mismatches at every circular distance.

From this folder with Python 3.11 or later run the following offline.

```
python3 -B test_v31.py
python3 -B scan.py
```

In the first output row of scan.txt the scaled errors are 32,64,96,128. SAMcalc 3.1.0 inverts a four-row integer matrix and recovers −4,1,0,0, the correlations of the changes between neighboring cells. Their missing zero-lag entry is 6 by zero sum. Starting at 0 and 6, the recurrence in FOUR-01 gives mismatch counts 6,4,4,4 at distances one through four. This example uses the existing sampling_error and _inverse operations in a new composition. The live solve and duplicate-row control are retained in solve.json and dup.json. FOUR-03–04 give their keys and mapping.txt gives the source digests.

## Try a multiplication table made of error differences

Run `python3 -B seven_levels.py`. At one sample size, compare a five-mark ring with a two-mark ring of length 21. Multiply the difference of their two MSEs by 21/2. The answers are integers from −3 to 3. They multiply modulo seven. Sizes 2 and 4 give 3 and 2, so size 8 gives −1. FOUR-440–444 give the positions, all 441 product checks and the sharp measurement precision for this channel. **The table is forced across all lengths and binary weights.** FOUR-445–449 prove that any scan difference giving all seven centered residues multiplicatively, up to constant scaling, repeats exactly this table.

## Keep the table and change the message

The table leaves room for information. On 21k cells choose one ring Y and form X by filling an empty block of 3k cells. Exactly 4^k choices of Y preserve this same multiplication table. Each individual error profile carries **2k−1 freely chosen bits**. Run `python3 -B table_code.py` to recover 1,023 bits from 10,752 cells while the difference stays fixed at every size. FOUR-453–457 give the proof and a second reader using one balanced trit per extracted lag.

## Where the investigation led

The starting point was the run-count question in reading 07 TWO-178. Inverting the whole error profile exposed every lag. That changed the problem from estimating a count to designing records someone could read back. A second reversal was to specify which errors should change and construct the two rings. The resulting writer connects measurement precision to a singular probability law.

| Question | Result and route |
|---|---|
| Can binary readings multiply phases? | Move one mark in a triple on 17 cells. FOUR-424 gives a paste-ready public Python example. FOUR-425–429 attain both sharp five-free integer gaps using one doubled cell. FOUR-430–439 classify the phases through eight marks. Try `python3 -B six_phase.py` to turn a six-position dial with two balanced trits. |
| Can I write a message? | FOUR-32 gives six independent bits on 18 cells. FOUR-182–206 reach 2,643 bits on 4,096 cells in a polynomial-time design. Run `python3 -B fullscan.py`. The entropy theorem in FOUR-123 concerns information content. |
| How accurate must the measurements be? | Errors strictly below 1/25 in count MSE suffice uniformly for binary rings, and the threshold is sharp. FOUR-221–224 need at most one existing reading for repair. Try `python3 -B onecheck.py`. |
| What if I can take only one reading? | FOUR-252 chooses a separating size for known alternatives. FOUR-254–267 give a randomized size law depending only on length. FOUR-268–337 treat missing sizes. The final statement on the fourth-power decay of limiting efficiency curves is FOUR-333. |
| Can I prescribe a pulse? | FOUR-338–348 give a repeated binary writer and the minimum repeat count in the active-half layout. Try `python3 -B primitive_counts.py` for period 28, where changing the target from size 3 to 7 cuts the minimum from 185 repeats to four. |
| Why does a smooth count have singular changes? | FOUR-349–363 prove the filter dichotomy and recover the infinite prime labels from exact changes. FOUR-364–391 turn that law into prediction error and observation budgets. Try `python3 -B hit_closure.py`. |
| What else does the arithmetic explain? | The clock exchange led to the correction series in FOUR-392–396 and a sign classification in FOUR-397–412. The finite optimizer in FOUR-413–423 handles arbitrarily many factors. Try `python3 -B direction_cov.py`. |

The sections below preserve intermediate attempts, including bounds that later improved. The result numbers identify findings within this run. The proofs use ordinary mathematics beyond the calculator. Numerical examples identify SAM operations, independent checks and additional dependencies separately. GUIDE.md gives short reproduction routes and CAPABILITIES.md separates the working compositions from proposals in UPDATE_INDEX.md.

## Which conclusions to use

* For the rank question in FOUR-116, the six-single example in FOUR-117 rules out the common-kernel test. The rate-one entropy theorem leaves the specific balanced representative problem of FOUR-122 open.
* For the five-free separation proof, use the corrected choice of sample size in FOUR-246 with FOUR-226. FOUR-426 settles attainability for integer cells. The first pattern of FOUR-231 still invites a binary construction or an exclusion across all remaining lengths.
* For the composite-length gap in FOUR-273, use FOUR-285 and FOUR-289. Even optimizing the size distribution cannot prevent collapse when the missing prefix grows faster than √q. FOUR-333 answers the limiting-curve question by a different route from FOUR-304. Its constants can depend on the subsequence.
* For the minimum 21-cell table use the corrected enumeration in FOUR-450–452. For the larger writers, FOUR-455 tests the full scan through 1,023 bits. FOUR-457 tests the two extracted bands through 131,071 bits.

The live service stopped accepting work during the run at elapsed second 14,395. The recorded live results below come from earlier submissions. Offline scripts can be run independently of that service.

## FOUR-01 · Why every period works

Take q≥2 real cells x_i with cyclic indexing. Set J_i=x_i−x_{i−1}, D_d=Σ J_i J_{i−d}, P(t)=|Σ J_i exp(−2πiti/q)|². Thus P is the unnormalized Fourier transform of D and P(0)=0. Extend x as a step function f on the unit circle with cells [i/q,(i+1)/q). For uniform u in [0,1), sum f((u+i)/m) over 0≤i<m. On each phase interval [j/q,(j+1)/q) this is exactly the count evaluated by sampling_error for binary x. Its mean is m times the cell average.

At integer frequency k≠0 the phase sum has Fourier coefficient m times the coefficient of f at km by substitution on each interval. Integrating each cell gives Σ J_i exp(−2πikmi/q)/(2πik). Parseval therefore gives the mean square count error

    2π² E(m) = Σ_{k≥1} P(km)/k².

This is even and periodic modulo q with zero at residue zero. On even arrays vanishing at zero, the k=1 term is identity. The remaining operator has sup norm at most Σ_{k≥2}1/k² < Σ_{k≥2}1/[k(k−1)] = 1. Hence the map is invertible by geometric series, including when multiplication merges residues. The inverse Fourier transform returns D. Writing H_d=Σ(x_i−x_{i−d})² gives H_0=0, H_1=D_0 and H_{d+1}=2H_d−H_{d−1}+2D_d by expansion. For bits H counts mismatches. Translation and complementation preserve all errors.

## FOUR-02 · Exact arithmetic route

Expanding P in the preceding series and using Σ cos(2πkt)/k²=π²(t²−t+1/6) on [0,1] (integrate twice for Fourier coefficients), the constant drops because ΣD=0. For h=floor(q/2), 1≤m,d≤h and r=md mod q,

    2q² E(m) = Σ_d −(2−[2d=q]) r(q−r) D_d.

Every vector of positive half-lags extends uniquely to an even zero-sum array. Fourier transformation is bijective onto even spectra zero at zero, so FOUR-01 ensures this square integer matrix is nonsingular. Recover D_0 by zero sum.

## FOUR-03 and FOUR-04 · Reproduction

Python 3.11+ standard library. Run python3 -B test_v31.py then python3 -B scan.py. See mapping.txt for staged names and identical SHA-256 pairs, tests.txt for 14 passes. Version 3.1.0 was asserted. The composition uses sampling_error and the internal rational _inverse. Direct cyclic sums independently matched all 8,188 binary inputs at q=2 through 12 (scan.txt). The live GEN3_COMPLEX_SOLVE at 192 bits returned the opening vector with zero residual upper bound (FOUR_SCAN, solve.json). Replacing the final matrix row with the first left invertibility unresolved (FOUR_SCAN_DUP, dup.json, control_outcome COMPLETED_AS_DECLARED). The root capability launcher lacked its menu script, so the supplied 00b menu and the external installation guide MODULAR.md supplied the contract.

## FOUR-05 · A uniform noise margin

Let two half-scans differ by at most ε in each mean square error. Invert the dilation sum explicitly:

    P(m) = 2π² Σ_{k≥1} μ(k) E(km)/k².

Here μ vanishes on nonsquarefree integers and is (−1) to the number of prime factors otherwise. Absolute convergence permits grouping products n, where Σ_{k|n} μ(k) cancels except at n=1. Thus the sup error on P is at most 30ε. Indeed the squarefree sum is ζ(2)/ζ(4)=15/π² by separating the square part of each positive integer. The evaluations follow from the cosine series above at zero and Parseval on t²−t+1/6 (integral of its square 1/180). Normalized inverse Fourier summation gives the same bound for each D_d, with factor (q−1)/q because P(0) is fixed. For integer cells every D_d is integral. Therefore even at ε=1/60 absolute error per observed MSE, rounding the inverted jump correlations to nearest integers is exact, independently of ring length. Round before accumulating H. This bound concerns supplied MSE errors, not a number of trials.

## FOUR-06 · The sharp universal separation is 2/25

Two distinct MSE profiles at the same q from integer cells differ by at least 2/25 somewhere. The five-cell binary records 10000 and 11000 exchange (4/25,6/25) and (6/25,4/25). Thus worst-case bounded additive error strictly below 1/25 permits unique profile recovery. At 1/25 their common midpoint is ambiguous. This result concerns profiles, which can represent many records.

**Reduction to two distances.** Suppose the sup gap is at most 2/25. Write B for the difference of jump correlations. By FOUR-05 and Parseval,

    Σ_d B_d² = q⁻¹ Σ_m |ΔP(m)|² ≤ (30·2/25)² = 5.76.

B is even under reflection, integral and sums to zero. B_0 is even since the sum of squared integer jumps has the parity of their sum, zero. At a half turn each product occurs twice. Either fixed point if nonzero costs at least four squares plus at least two more for balance. All other entries occur in pairs. Hence a nonzero B has +1 on ±d and −1 on ±e at distinct nonfixed distances. FOUR-02 reduces the absolute error gap to

    |F(md/q)−F(me/q)|,   F(t)={t}(1−{t}).

**Two-distance lemma.** If the characters m↦md/q and m↦me/q modulo one have different kernels, take multiples annihilating one. The other ranges over a subgroup of order l≥2, giving maximum floor(l²/4)/l²≥2/9. Otherwise their common order n permits relabeling the arguments as t/n and at/n for all integer t, where a is a unit modulo n chosen up to sign and 2≤a≤n/2. Thus n≥5. If a=2, n is odd and t=(n−1)/2 gives (n−1)(n−3)/(4n²)≥2/25 with equality only for n=5.

If a≥3 take t=ceil(n/(4a)). Then 1/(4a)≤x=t/n≤1/(2a), since n/(4a)≥1/2 and rounding it up at most doubles it. The difference is (a−1)x(1−(a+1)x), a concave quadratic. Its endpoint values are (a−1)(3a−1)/(16a²) and (a−1)²/(4a²), both at least 1/9. This finishes the bound and shows every equality case has order five. Repeating each cell of either witness in a block of equal length scales all jump locations together, realizing equality at every multiple of five.

## FOUR-07 · Checks and the route that changed the question

The initial route was to maximize absolute row sums of the linear inverse including lag zero (norms.py, norms.txt, q=2…60). For q=4 the half-turn row norm is 14 and for q=60 it is 191/12. This approach measures separate coordinate errors. A genuine competing profile must satisfy all integer and reflection constraints together. Switching to the sum of squares made the two-distance reduction possible. The sharp uniform row norm remains open here. Independent of the general argument, pairs.py and pairs.txt tabulate minimum two-column gaps at q=5…100, and gap.py and gap.txt check q=5…39 and the two five-cell records. Run each script with python3 -B.

## FOUR-08 and FOUR-09 · A decoder at the sharp radius

The noisy observations need no list of binary records. For each absolute MSE error below 1/25, FOUR-05 and Parseval put the full inverted vector at Euclidean distance <6/5 from truth. Round fixed positions (zero and any half-turn) to even integers and each other symmetric pair to a common integer. A wrong ordinary pair costs at least 2(1/2)²=1/2 in squared distance. A wrong fixed position costs at least 1. No coordinate can be two grid steps wrong since its distance would be at least 3/2. Thus at most two positions in the folded array need one step of correction.

Try all zero, one or two such changes with either sign. Keep zero-sum arrays whose forward residual is strictly below 1/25 everywhere. FOUR-06 used only integrality, fixed-point parity, symmetry and zero sum, so it separates even this larger lattice. With promised data a unique answer survives. Without the promise the output is a lattice candidate and binary realization is a separate question. There are O(q²) candidates and at most O(q⁴) rational arithmetic operations with direct forward multiplication, excluding bit costs.

Run python3 -B robust.py. For all 14,040 combinations of binary records at q=2…9 and all signs of 399/10000 added to each observed error, the decoder recovered the direct jump vector. Plain independent integer rounding of the full inverse failed 1,184 times. The five-cell midpoint returned None, as required by the strict radius (robust.txt). These are local controls without an engine control_outcome.

## FOUR-10 · What one exact measurement buys

If the one-site MSE is known exactly, every two distinct integer profiles consistent with it have sup distance at least

    sqrt(8+sqrt(2))/30 > 0.102.

In particular a known binary weight suffices, since E(1)=p(1−p) for fraction p of ones. This strengthens the 2/25 separation.

**Argument.** Let B be the full jump correlation difference, R its Fourier transform, δ the profile gap. Then ||R||∞≤30δ. Assume ||R||∞²<8+√2. The squared norm of B is an even integer by zero sum, and is at most eight by Parseval. Reflection pairs contribute 2b² and fixed entries are even. With only ordinary pairs, zero sum forces either two or four unit pairs. Two are impossible since F(d/q) strictly increases through the half-circle and the one-site errors agree. With a single nonzero fixed entry ±2, balancing requires one unit pair of opposite sign (two unit pairs sum to an even number of pair units). This also violates strict increase, considering distance zero or q/2. Two nonzero fixed entries exhaust the norm and conflict with the one-site equality as well. Thus four unit pairs remain.

Form the Gram matrix of cyclic translates of B. Its eigenvalues are |R|² by Fourier diagonalization. Diagonal entries are eight and off-diagonal entries must be 0 or ±1, since a larger magnitude gives a two-coordinate Rayleigh quotient at least ten. Join vertices with nonzero entries. An induced path on three vertices gives a principal matrix with largest eigenvalue 8+√2 by sign changes along the path. Hence every component is complete. A triangle of positive edge product would give eigenvalue ten by switching signs to all positive. Consequently in each component the block equals 9I−ssᵀ for a vector of signs (choose one vertex positive, all other signs opposite its incident labels). Positivity forces component size at most nine. The row sums vanish because B sums to zero, forcing size nine and constant signs.

The component containing zero is a subgroup by translation invariance and has order nine. Its all-ones vector extended by zero is killed by the Gram matrix, so the sum of those nine translates of B vanishes. To locate B itself, write C for the first Gram row. It equals nine times the unit impulse minus the indicator of this subgroup. Its Fourier transform vanishes on the annihilator, but this fact alone only implies zero coset sums. The support inference was corrected in FOUR-12. Instead use parity. Since B is reflection symmetric, C=B*B, and modulo two only doubled indices survive. Every one of the eight nonzero subgroup elements has odd coefficient. There are just eight nonzero B entries, so each doubles to one of these elements bijectively. When q is even there can also be shifted representatives. The following argument handles both parities.

Since the squared spectrum is 0 or 9, R³=9R. Thus B*B*B=9B. Modulo three the only surviving products are cubes, so at every position the sum of B entries tripling to it is divisible by three. Let h have order three in the subgroup. The unique supported preimages of h and −h under doubling are opposites with equal sign. Their triples are equal since twice either triple is zero. No other supported index triples there, since its double would have order dividing three and zero is absent among the doubles. This gives ±2, a contradiction. This completes the stronger bound.

## FOUR-11 · Finite equal-weight search

Run python3 -B weight.py (weight.txt). At q=4…18 the smallest equal-weight gap found across lengths is 2/13, at q=13 with ones at {0,1,6} versus {0,1,3}. Each search uses complement to limit weight to half, rotates a shortest cyclic gap to the start and discards duplicate D. It compares integer forward products from FOUR-02. Count squares have the parity of counts and equal-weight sums of counts agree, so nonzero MSE differences are multiples of 2/q. Reaching that lower bound permits early exit. The first implementation used 2q² as initial strict comparison bound, which excluded the first q=4 witness of gap one and left witness undefined. The corrected q⁵ exceeds every scaled gap since counts are at most q/2. The exact universal equal-weight gap lies between FOUR-10 and 2/13.

## FOUR-13 · Two exact constraints speed the search for corrections

Run python3 -B known.py. Supply exact E(1) separately, allowing a missing first measurement. Each other rational error must be strictly below √(8+√2)/60. Then the squared inversion error is below (8+√2)/4 < 2.36. At most four folded coordinates can round incorrectly, all by one grid step since a double error costs at least 2·(3/2)² for a pair or 3² for a fixed point. Index every edit of up to two coordinates by its contribution to the full sum and first scaled equation. For each left edit, retrieve right edits completing both constraints, with indices strictly after those on the left. Every correction splits this way. The table has O(q²) entries. The number of matching pairs depends on the observations. Test remaining residuals by exact rational squaring against the stated threshold. FOUR-10 applies to this lattice, giving uniqueness under the promise.

All 7,020 binary record and sign combinations at q=2…9 recovered with all other measurements perturbed by ±511/10000 (known.txt). The initial script tried to convert the missing placeholder to Fraction before replacing it. The correction inserts exact E(1) before conversion and materializes the base edit list for both constraint sums.

## FOUR-14 · A reference cell restores orientation

A scanner that keeps only the mean square errors loses translation and reflection. A prepared strip can nevertheless transmit an arbitrary ordered binary word in a single profile. For n≥2 take q=3n. Put a fixed one at zero, bit i at 3i+1 for i=0,…,n−1 and zeros elsewhere. For example **101** becomes **110000010**. Its profile (2/9,2/9,2/3,4/9) decodes back to 101.

Write k for payload weight and w=k+1. Measurement E(1) gives w from (w/q)(1−w/q) since w≤q/2. By FOUR-01, the count of pairs of ones at directed lag d is C_d=w−H_d/2. Payload-to-payload differences are zero modulo three and the reversed marker pairs are two modulo three. Thus **C_{3i+1} is bit i**. Folding lags by reflection creates no collision because no two payload positions are negatives.

**Optimality within direct isolation.** With a single marker translated to zero and payload positions A, require each directed marker lag to be isolated from reversed marker pairs and all payload pairs. A, −A, A−A are then mutually disjoint, and A−A contains a translate of A. Hence q≥3n. Equality makes A−A=A−a for every a in A, so A is a coset of a subgroup (the translated set is closed under subtraction). In a cyclic ring at equality the two nonzero residue classes modulo three are the only choices. Recovery that jointly resolves overlapping terms is outside this length bound.

## FOUR-15 · No separate weight measurement is required under noise

The strip tolerates any absolute errors strictly below √(8+√2)/60. At size n the three possible counts are 1,k,0 with equal phase mass. Thus E(n)=2(k²−k+1)/9. Different weights separate by at least 4/9 except for k=0 versus 1. For fixed weight FOUR-10 gives separation and FOUR-14 gives injectivity.

For the exceptional comparison let d be the shorter distance from the lone payload one to the marker. At d=1 the two profiles are F(m/q) and F(2m/q) by FOUR-02 for consecutive ones. At m=floor(q/2) their gap is 1/4 for even q or (q−1)(q−3)/(4q²) for odd q≥9. For d≥2 the jump correlation difference B (two ones minus marker alone) has B_0=2, B_1≤−1 and B_d≥1. Indeed the ordinary pair correlation difference has a unit at zero and one at each of ±d, counted twice if they coincide. Apply the cyclic second difference 2C_j−C_{j−1}−C_{j+1}. These entries force squared norm at least ten. A fixed half-turn d already contributes at least four besides zero and ±1. Otherwise the only way to spend eight or less is B_1=−1, B_d=1 with no other pairs, violating zero sum. Parseval and FOUR-05 now give gap at least √10/30.

Try each weight consistent with E(n) and E(1) within the noise bound, at most two. Insert its exact one-site value, run FOUR-13, recover the bits and forward-check every observed error. Separation ensures a unique answer. The known marker also removes uncertainty between complementary weights. At n=1 the two words give complementary weights on three cells and coincide in profile.

## FOUR-16 · Reproduce the strip

Run python3 -B reference.py using the same offline files as FOUR-13. The last line gives the 101 example. All 508 binary payloads of lengths 2 through 8 recovered under both alternating sign patterns of magnitude 511/10000 (1,016 tests). Among all pairs at each tested length the minimum gaps in order were 1/4, 4/27, 1/4, 14/75, 1/4, 10/49, 1/4. See reference.txt. Determining the sharp all-length radius for this code remains open.

## FOUR-17 · Optimal length even with unrestricted decoding

Consider a single fixed one at zero, n independently writable bits at distinct other positions A and zeros elsewhere. Only the full systematic MSE profile is read. **The shortest length is 3n for n≥4, seven for n=3 and six for n=2.** The lower bound now allows any decoder. No pre-encoding of the bits or extra markers is assumed.

No two distinct elements of A can be negatives, since single-bit choices then reflect. No distinct a,b in A can have a+b=c in A. Otherwise {0,a,c} and {0,b,c} reflect through the map j↦c−j. These symmetries preserve the profile by FOUR-01.

First suppose the half-turn h belongs to A. For each other a, h+a cannot lie in A. It can lie in −A only if h=a+b with b in A, forcing a=b. At most one a in A satisfies 2a=h since the two possible solutions are negatives. The remaining at least n−2 positions h+a, together with their negatives, are distinct outside ±A and nonzero. Thus q≥(2n−1)+1+2(n−2)=4n−4, sufficient for n≥4.

Otherwise let B be the complement of A∪(−A) and E the number of a in A with 2a in A. Write L(t)=n−|A∩(A+t)|. Ordered differences of elements of A in A number exactly E, since a−b=c forces b=c. Their negatives number E as well. Thus

    Σ_{t in B} L(t) = n(q−3n)+2E.

This forces q≥3n−2. For any nonzero t, each a counted in E must lose either a or 2a on translating A by t, since otherwise a+(a+t)=2a+t is a forbidden sum. Each lost element can account for one a directly and at most gcd(2,q) by doubling. Hence E≤(1+gcd(2,q))L(t).

At q=3n−2 the sum is zero and E=n, impossible for n≥4 since B contains a nonzero element. At q=3n−1 we have E≥n/2. For n≥5 every nonzero t then costs at least one, so 2E−n≥n−2, i.e. E≥n−1. Consequently each costs at least two, and 2(n−2)>n contradicts 2E−n≤n. For n=4 and q=11 the same reasoning gives E≥3 and then L(t)≥2, forcing E=4. But doubling modulo eleven cycles through all ten nonzero residues (successive powers start 1,2,4,8,5,10,9,7,3,6), so no four-element set is closed.

For n=2,3 the negative-pair constraint alone gives q≥2n. At n=3, q=6 requires a half-turn, and the half-turn count gives at least eight. At q=7 the positions 1,2,4 work. For n=2 neither four nor five cells work. The finite check below supplies those small cases. The general upper bound is FOUR-14.

## FOUR-18 · Short-layout census

Run python3 -B layouts.py. Generate increasing subsets of nonzero sites, excluding distinct opposite pairs, any sum of the newest and an older site in the set, and any sum of distinct older sites equal to the newest. These tests preserve every possible injective layout. Insert every payload and compare exact jump correlation tuples via scan.py, sufficient and necessary by FOUR-01. For n=2 the two surviving layouts at q=4 and four at q=5 all collide. At n=3 both candidates at seven and all ten at eight are injective. For each n=4…9 no candidate survives the initial filters at lengths 3n−2 and 3n−1. See layouts.txt. The direct isolation requirement of FOUR-14 would miss the seven-cell exception.

## FOUR-19 · Optimal layouts and the cost of an extra cell

At optimal length 3n and n≥5 the only injective site sets are the two nonzero residue classes modulo three. At n=4 exactly twelve site sets work. Enumeration for n=4…8 with the FOUR-18 filters and injection test appears in optimal.py and optimal.txt.

More generally let n≥8, q=3n+r with 0≤r<n−4 and

    r + 6nr/(n+r−7) < n/2.

An injective strip exists exactly when three divides r. Every such strip uses a subset of one nonzero residue class modulo three. For instance n=40 permits lengths 120 and 123 but forbids 121 and 122. A longer ring can destroy information.

Indeed the half-turn case is excluded by FOUR-17. Summing E≤3L(t) over the n+r−1 nonzero members of B gives E(n+r−7)≤3nr. Since only 2E ordered differences fall outside B,

    |A−A| ≤ n+r+2E < 3n/2.

For each t=a−b the subsets A−a and A−b of A−A meet in more than n/2 positions. Hence each difference occurs with more than n/2 starting positions in A. Given two differences, choose a common starting position. Subtracting their endpoints shows their difference also belongs to A−A. Thus A−A is a subgroup. Its order lies in [n,3n/2), so its index is strictly greater than two and less than four. The index must be three. The containing coset cannot be the subgroup itself because A and −A are disjoint. Conversely every such subset works by FOUR-14 with unused positions set to zero. This includes the optimal-length assertion for n≥8. The smaller optimal cases use the enumeration above.

## FOUR-20 · Sharp rigidity threshold at seven cells per two bits

For n≥15 and 3n≤q<7n/2, injectivity is equivalent to placing all payload cells in one nonzero class modulo three on a ring divisible by three. This strengthens FOUR-19. In particular a single extra cell at optimal length makes every layout fail. The strict endpoint is sharp for arbitrarily large even n.

Write r=q−3n. Each translate A−a lies in B except for at most three elements. A difference b−a in A must equal a. If b−a=−c with c in A then b+c=a forces b=c, with at most two solutions. So any two translates overlap in at least 2(n−3)−(n+r)=n−r−6≥2 elements. Every realized difference therefore occurs at least twice. But a difference in A has at most one representation, the doubling pair. Hence E=0. Now |A−A|≤n+r<3n/2 and FOUR-19 applies. The half-turn exclusion holds because q<4n−4.

At q=7h take n=2h and use classes 1 and 3 modulo seven. Reversed lags are 6 and 4, and within-payload differences occupy 0,2,5. Direct isolation recovers every bit, with weight determined as before. The two occupied classes generate the whole ring by differences (2 and 7 generate 1, with 2 alone sufficient at h=1). They do not lie in a single mod-three coset. This shows exactly where the mandatory architecture can change.

## FOUR-21 · A capacity formula for any ring length

Given a ring of q≥4 cells, how many ordered bits can be read directly from isolated marker lags? Look for the **smallest prime divisor p of q congruent to 3 modulo 4**. The exact maximum is

    M(q) = (q/p)(p+1)/4   if such p exists,
           floor(q/4)     otherwise.

For example 21 cells carry seven bits, 22 carry six, 23 carry six, 24 carry eight and 25 carry six. Thus the direction of a capacity change depends on the new length's divisors. Direct isolation means A, −A and A−A are pairwise disjoint. The formula is an extremum for this model. For unrestricted decoding of the same raw bits it implies the bounds below.

**Construction.** In the first case take all lifts of 1,3,…,(p−1)/2 modulo p. Negatives are even representatives, and sums of two selected representatives are even below p. Otherwise take the first floor(q/4) positive odd numbers in the ring. They lie strictly below q/2 and their sums are even below q. In either case FOUR-14 recovers the bits, since the total weight is at most q/2 (also for q=4,5). The arithmetic of odd representatives is used only before reduction.

**Difference-set lemma.** Here is a self-contained boundary argument for the special sumset bound needed. For a nonempty subset S of a finite abelian group, if S−S has no nonzero translation period then |S−S|≥2|S|−1. Translate S to contain zero and work in the subgroup generated by its differences. If S−S is this entire subgroup the hypothesis forces a singleton. Otherwise minimize

    κ = |X+S|−|X|

over nonempty X with X+S proper. Choose a smallest minimizer H containing zero, of size h. The minimum and smallest size for −S are identical by negation. The exterior Y of H+S has Y−S disjoint from H, so |Y−S|−|Y|≤κ and equality holds. Thus |Y|≥h and the ambient order is at least 2h+κ.

If two translates of H intersect, the sum with S of their intersection has size at least the intersection size plus κ. Consequently the union after addition has size at most 2h+κ−1 and is proper. Adding the lower bounds for the union and intersection uses up the entire sum of the two original sizes after addition, by inclusion-exclusion. So the intersection minimizes too. Minimality of h makes the translates identical. Hence H is a subgroup.

Suppose |S−S|<2|S|−1. Taking X=−S yields κ≤|S|−2. If S meets k cosets of H then κ=(k−1)h, hence h≥2 and fewer than h cells are missing from these k cosets. Also k≥2 since S generates the working group. Any two distinct occupied cosets therefore have populations summing to more than h, and every difference in the corresponding coset occurs by intersection after translation. At least one population exceeds h/2, filling the zero difference coset too. This gives H as a nontrivial period, a contradiction.

**Upper bound.** Quotient by the full translation stabilizer of A−A, of size h. Write d=q/h, and let C be the k occupied quotient classes. The difference set downstairs has no nontrivial period, so |C−C|≥2k−1. It avoids C and −C because every difference coset upstairs is full. If n=|A| exceeds q/4, then d≤4k−1. Moreover

    d ≥ 2n/h + 2k−1 > d/2 + 2k−1,

so d>4k−2. Thus d=4k−1. In particular n≤kh=q(1+1/d)/4. Every such d contains a prime factor 3 modulo 4 since products of primes 1 modulo 4 stay 1 modulo 4. The least such prime divisor of q gives the largest possible bound, attained by the construction. This also shows that above quarter density fewer than h/4 cells are missing from the occupied cosets. They cannot include opposite classes or a self-opposite class because A avoids −A.

## FOUR-22 · Capacity checks and unrestricted bounds

Run python3 -B capacity.py. The constructor uses SAMcalc sieve_primes. A separate recursion tries neither or either of each opposite pair, pruning failed isolation because adding positions cannot restore it. The half-turn can never be isolated. At q=4…30 all maxima match (capacity.txt). For unrestricted decoding the same construction is a lower bound. Whenever 4n−q≥8, the translate overlap in FOUR-20 is at least two, and the half-turn is impossible. Thus every injective layout in that range already has isolated lags. Consequently the unrestricted maximum lies between M(q) and max(M(q),floor((q+7)/4)). In particular a prime divisor p as above with q/p≥7 suffices to make M(q) exact even with unrestricted decoding.

## FOUR-23 · The exact raw-bit capacity at every length

For q≥8, with one fixed marker, independently writable binary positions and all remaining cells zero, the largest number of bits readable by **any** decoder of the systematic MSE profile is

    max(M(q), 1 + floor(q/4)).

At q=4,5,6,7 the answers are respectively 1,1,2,3 by FOUR-17–18 and the direct constructions. For q=2,3 the two weights one and two are distinguishable at two and coincide at three, giving capacities one and zero (at three the two possible sites are opposite). Here M is the divisor formula of FOUR-21.

**Why overlapping lags work.** Take A with no distinct opposites and no sum of two distinct members in A, the necessary conditions of FOUR-17. At a site a in A the directed lag count C_a includes the bit b_a and can include a payload pair only if its starting point is a, by the sum condition. With unselected bits taken as zero,

    C_a=b_a(1+b_{2a}) for 2a nonzero,    C_a=2b_a for 2a zero.

So merely testing positivity decodes. For q≥8 these conditions ensure n+1≤q/2: if n>q/2−1 then 4n−q≥5, and the following upper-bound argument forces isolation and n≤q/3. Thus weight is available from E(1).

**Achievability.** Put k=floor(q/4). If M(q)≥k+1 use FOUR-21. Otherwise the following sets have k+1 elements.

* q=4k. Use odd numbers in [1,k] and even numbers in [2k,3k]. Sums of distinct odd sites are below 2k. Sums of distinct even sites reduce below 2k. Mixed sums are odd above 2k and below 4k. No distinct opposites occur.
* q=4k+1. Use 1 and 2,6,…,4k−2. Pair sums of distinct sites are 0 or 3 modulo four after reduction, and none is zero in the ring.
* q=4k+2. Use odd numbers from 1 through 2k+1 including the half-turn. Sums are even and only the half-turn is self-opposite.

The remaining residue class 4k+3 already has a divisor 3 modulo four, namely q itself, so M≥k+1.

**Why one cannot do better.** Assume the two necessary conditions and δ=4n−q≥5. There is no half-turn by FOUR-17. Use B from that argument. For each a let u(a) be the number of its preimages in A under doubling and v(a) indicate whether 2a belongs to A. Exactly u(a)+v(a) elements of A−a lie outside B. Negative exceptions arise from b−a=−b, positive ones from 2a−a=a.

If a→b=2a is a doubling edge, the two translates A−a and A−b meet only at zero. Indeed their common elements correspond to representations of a as a difference, unique by the sum condition. Counting their union inside B gives

    δ ≤ 1 + u(a)+v(a)+u(b)+v(b).

For odd q the right side is at most five. For even q it is at most six: if u(a)=2, its two preimages differ by q/2 and sum to a+q/2, which is therefore absent. This forces u(b)=1. Otherwise u(a)≤1 and u(b)≤2.

Since δ has the parity of q, equality is required for every edge, and the two translates cover B. In the even case every source has a predecessor and every target has a successor. Thus on the finite set of incident vertices doubling is onto, hence bijective. This contradicts the required u(a)+u(b)=3. In the odd case every incident site belongs to a cycle. For an edge a→2a the element −3a is nonzero (order three would give opposite sites) and cannot belong to B: adding a or 2a gives absent opposite sites. Since 3a is a forbidden sum, −3a belongs to A. Also 4a belongs to A by continuation. As −3a+4a=a, these summands must coincide. So a has order seven and its doubling cycle has length three.

For each nonzero x in B, exactly one of x+a and x+2a lies in A by the cover and singleton intersection. Alternation around the three-cycle is impossible. If B={0}, then n=(q−1)/2 and δ=q−2=5, giving the exceptional q=7. Hence at q≥8 there is no doubling edge. The layout is isolated and n≤M(q). This completes the upper bound and also the sufficiency argument for the two conditions.

## FOUR-24 · Reproduction and controls

Run python3 -B raw.py to search from the FOUR-22 upper bound down to just above M. It prints q, M, the gain and a first improving layout if one exists, at q=4…40 (raw.txt). Each candidate uses the symmetry filters followed by direct correlation collision detection. Run python3 -B flexible.py for the complete forward and inverse calculation on all payloads for the constructed layouts at q=8…30 (flexible.txt). The example at q=25 stores seven bits where direct isolation allows six. The decoder in this script obtains weight from ΣH_d=2w(q−w) and tests positivity. The seven-cell exceptional decoder instead uses a finite lookup as in layouts.py.

## FOUR-25 · Two fixed ones approach half a bit per cell

Put ones at positions 0 and 1 of a ring of length 2p, zero at 2, and independent bits at 4,6,…,2p−2. Set all other cells to zero. **Every odd prime p supports all p−2 bits.** For instance a 202-cell ring carries 99 independent bits. This is asymptotically optimal for two fixed ones: reflection interchanging the markers partitions the other sites into pairs and at most two fixed sites. No distinct paired sites can both be writable because the two single-bit choices then reflect. The bound is q/2. The full scan therefore approaches one raw bit per reported scalar in this model.

Let X_j denote the even subrecord, X_0=1 and X_1=0. Its weight plus one is at most p, so FOUR-14 obtains the full pair counts C from the profile. Even lags C_{2j} give the autocorrelation T_j of X after subtracting one at j=0 for the odd marker. Odd lags S_j=C_{2j−1} are exactly X_j+X_{1−j} because each such pair has one odd endpoint. Use polynomials modulo z^p−1, with RX=zX(1/z) and A=X−RX. Then

    S=X+RX,    B=S²−4zT=A².

Here ordinary products encode cyclic convolution. A has coefficients −1,0,1, with A_0=1 and A_{(p+1)/2}=0. The sum and difference recover X. The issue is how to retrieve the difference from its square.

## FOUR-26 · Read the missing signs by an exact finite series

Run python3 -B prime.py. After the rational inverse, SAMcalc packed_product forms S² and the program folds at p. The specialized square readout below is a new composition using integer coefficient operations. It needs no numerical phase choices.

Set u=z−1 and work modulo g(u)=((1+u)^p−1)/u. This polynomial is monic of degree p−1, with constant p and other nonleading coefficients divisible by p. Consequently reduction mod p gives truncated series modulo u^(p−1). The degree-below-p−1 representative of A is nonzero mod p: otherwise the original coefficients would all coincide mod p, impossible from the two anchors.

In the integer quotient a representative f is divisible by u exactly when f(0) is divisible by p. In that case replace f by (f−(f(0)/p)g)/u to divide exactly. Multiplication by u is injective since g has nonzero constant and the monic quotient embeds in its rational version. Writing A=u^r L by repeated division terminates with r≤p−2 by nonvanishing mod p. Then L(0) is nonzero mod p. Thus B permits exactly 2r divisions since the remaining constant is L(0)² mod p.

For the resulting series f=L² mod p choose either square root l_0 of its constant by trying 1,…,p−1. For 1≤j≤p−2−r take

    l_j=(f_j−Σ_{i=1}^{j−1} l_i l_{j−i})/(2l_0) mod p.

The coefficients agree with L up to one global sign by induction. Restore u^r and substitute u=z−1. Modulo 1+z+…+z^(p−1) the length-p representative is determined up to a common additive constant. Subtract the coefficient at the fixed reflection site to set it to zero. Choose the sign giving first coefficient one. The three possible coefficients are distinct mod p, so lifting is exact. This costs O(p²) coefficient operations after forming B, apart from the preceding profile inversion. The demonstration assumes a valid profile.

All payloads at p=3,5,7,11 and ten seed-116 payloads each at p=13,17,31,61,101 decoded exactly (604 trials, prime.txt). The test at eleven reached r=5, exercising repeated division. FOUR-08 can first correct integer MSE data under its strict error bound.

## FOUR-27 · Composite half-lengths give genuine ambiguity

For this same layout with half-length n≥3 the criterion is exact: odd prime or four. At four the four profiles are distinct by direct calculation. At composite n≥6 choose a proper divisor a≥3. In the even subrecord include the whole class 0 mod a. Also include a set L or its reflection 1−L modulo n. If a=3 take L={2}. Otherwise take L={2,−1−a}. The two choices are distinct, avoid classes 0 and 1, and have the same counts by residue class modulo a. Their sums with their reflections agree, so the odd measurements agree. Their internal autocorrelations agree by reflection. Cross terms with the full class depend only on class counts, so the even measurements also agree. Thus a profile cannot distinguish them. At n=6 the colliding payloads are 1100 and 0101. This is a layout obstruction. Other placements remain available.

Run python3 -B composite.py. The n=4 check and 113 collision cases across all indicated proper divisors for n=6…60 appear in composite.txt. These local controls returned no control_outcome.

## FOUR-28 · Two-marker finite optima

Run python3 -B two.py for q=5…32 (two.txt). This independent search uses integer bit counts for H/2, equivalent by FOUR-01 and D as its second difference. Normalize one marker to zero and try separations dividing q. Multiplication by a unit permutes lags and preserves collision equivalence. Every separation is equivalent to its gcd with q: the reduced factor is a unit modulo q/gcd and can be lifted to a unit modulo q by avoiding zero on the remaining prime factors via the Chinese remainder theorem. Search one or neither site from each reflection pair and any fixed sites. Prune a partial layout on the first duplicate because unused bits can stay zero. Descend from floor(q/2) until a feasible size is found. The outputs give size, separation and a witness. At q=14,22,26 the optima 5,9,11 equal the prime construction. At q=18 separation two carries seven bits even though the interleaved construction collides. The general finite optimum remains open.

## FOUR-29 · Repairing the composite obstruction optimally

On a 2n-cell ring with n=3^a, a≥2, keep the two ones and the odd-track zeros of FOUR-25. In the even track X keep X_0=1 and X_1=0. How many even-track zeros, **including X_1**, must be fixed to make every remaining bit independently readable?

The exact minimum, with d=3^ceil(a/2), is

    c(d)=n/(3d)+(n/d−1)/2+(d−3)/2 = 5n/(6d)+d/2−2.

Thus n−1−c(d) bits remain. For n=9,27,81,243 the capacities in this layout are 6,21,70,223. The overhead beyond the odd track grows only as the square root of n. This optimum fixes the interleaved layout and permits arbitrary placement of extra zeros in X. It leaves other two-marker geometries open.

**Construction.** For any power of three d from 3 through n/3, fix these zeros in X:

1. All sites congruent to 1 modulo 3d.
2. For each h=d,3d,…,n/3, all sites congruent to h modulo 3h.
3. For each two-element pair {i,1−i} mod d except {0,1}, fix one site over one member.

These sets are disjoint and have the three sizes in c(d). Write A=X−RX as before. At each m=3h>d fold its coefficients by summing over positions congruent mod m. The folded value at 0 is at least one because the opposite class 1 is zero. The folded value at h is nonpositive since X vanishes there.

The geometric polynomial G_m=1+z^h+z^(2h) divides z^n−1. Reduction modulo G_m retains exactly the differences among the three folded values at i,i+h,i+2h. Its shift z=1+u is monic with constant three and reduces to u^(2h) modulo three by cubing. Thus it is irreducible by Eisenstein (any monic integral factorization would force both constants divisible by three). Consequently A² from FOUR-25 determines A modulo G_m up to sign. The strict order of the folded values at 0 and h fixes the sign.

Two candidate A arrays therefore differ by a multiple of the product of the distinct G_m over m>d, namely (z^n−1)/(z^d−1). For length n that means a d-periodic difference. At a fixed site i, A_i=2X_i−S_i is known. Antisymmetry determines the opposite residue, and the single self-reflected residue must have zero difference. The fixed sites meet every other pair. This gives uniqueness. Finally c(3d)−c(d)=d−5n/(9d), so the minimum is at the indicated power.

## FOUR-30 · Why fewer zeros cannot suffice

Call a level m=3h in 9,27,…,n protected if X is fixed zero on the entire class 1 modulo m and on at least one of the two entire classes h,2h modulo m. If all are protected, the first class at m=9 and one sibling class at each level already cost c(3). These classes are disjoint by their different powers of three.

Otherwise take the largest unprotected m, write t=n/m. The higher levels cost at least (t−1)/2 sibling zeros, all over residue zero mod m, and if m<n they also require t/3 zeros over residue one mod m.

**Case 1.** Some site in class 1 mod m is free. This implies m<n. Put a one there and at zero. The folded anchor pattern is reflection symmetric modulo m. Each distinct reflected pair of residues other than {0,1} must contain a fixed zero somewhere in its two fibers. Otherwise put ones on the whole first fiber or instead on the whole second. Their sums with reflection agree, their internal correlations agree, and the cross terms agree since correlation with a full fiber sees only folded anchor counts. This collision forces at least (m−3)/2 further zeros off the anchor classes, hence at least c(m) overall.

**Case 2.** Class 1 is fully zero, costing t. Both sibling classes h,2h have a free site. Make an anchor pattern P with ones at zero and one free site in each sibling class. Folded modulo m it is periodic modulo h. Consider a reflected pair of distinct parent residues modulo h outside {0,1}. Its six child residues mod m form three reflected pairs. At least two pairs must contain fixed zeros. Otherwise choose two untouched child pairs, with representatives i,j in the same parent. Take full fibers at i and 1−j versus their reflections 1−i and j. These alternatives have equal parent totals. Likewise in the self-reflected parent, its one nontrivial reflected child pair needs a zero, since either single full fiber could be used. In both constructions the two alternatives are reflections, disjoint from P, giving equal sums with reflection and equal internal correlations. Cross terms with P agree because the alternatives are m-periodic with identical totals mod h and P folded mod m is h-periodic. Thus all observed data would agree. This forces at least 2(h−3)/2+1=h−2 additional zeros outside the anchor parents.

The resulting bound is L=t+(t−1)/2+m/3−2. When m²≤3n and m<n, L−c(m)=2t/3−m/6−1/2≥0 since m≥9. When m²≥9n, L−c(m/3)=m/6−t−1/2≥0. These cover every case because m²/n is a power of three and m=n≥9 falls in the latter. Both bounds reach at least the minimum of c. This establishes optimality within the stated layout.

## FOUR-31 · Executable recovery by layers

The exact sign operation of FOUR-26 extends to integer layers. In the shifted quotient of degree N=2h divide B by u until its constant is a unit mod three. This takes an even number 2r of divisions. Indeed for nonzero A repeated division must stop because u^N is divisible by three in the quotient, so divisibility by every power would force all coefficients to vanish. After removing u^r from A its constant is nonzero mod three, and squaring keeps it so. Recover one normalized root modulo three by the coefficient recursion of FOUR-26, starting at one. If a is the current root modulo L, a power of three, lift to a+Le by solving

    2a e = (f−a²)/L mod (3,u^N),

where f is the normalized square. The constant of 2a is a unit so successive coefficients give a unique correction, preserving one of the true signs. Use packed_product for the quotient product. Once L>4n/m, restore u^r and change variables back. The reduced coefficients are differences of folded sums of n/m trits, so centered representatives recover them exactly. Orient by the inequality at 0,h. The m=9 branch also checks the square with Phase9.

For each triple of folded coefficients subtract its mean, repeat the resulting m-vector to length n and multiply by m/n. This is the difference of the residue-class averages at resolutions m and h. Summing telescopes to A minus its mod-d average. The remaining d-periodic array is determined by known sites and reflection. This recovers X without trying possible payloads.

## FOUR-32 · Reproduction of the repair

Run python3 -B ladder.py and python3 -B pins.py. The first recovers 64 of 64 payloads at n=9, then 20 seed-116 records each for (n,d)=(27,3),(27,9),(81,9), including a nonoptimal layout. The listed tuples in ladder.txt are the observed division depths r by layer. At n=81 ten zeros leave 70 bits. The second script tabulates construction costs through n=3^14 without enumerating those payloads. It also independently enumerates n=9 placements with up to two extra zeros by bit-count signatures. With X_1 alone there is a collision. With one additional zero the successful indices are 2,3,6,8 (pins.txt). These comparisons are local.

## FOUR-33 · Every even ring length reaches the half-rate limit

Keep the FOUR-29 layout but now take **any n≥3** on a ring of length 2n. Let D be the largest divisor of n at most √n, τ its number of divisors (of n), and ω the number of distinct prime factors of n. There is an injective layout with

    number of even zeros ≤ 1 + ceil(D τ/2) + D τ 2^ω.

In particular the overhead is n^(1/2+o(1)) or smaller, uniformly in n. The two-marker capacity divided by ring length therefore tends to one half along all even lengths. This concerns exact recovery. The construction need not minimize finite overhead.

**Sign law.** Compare two records with identical profiles, with A,A' as in FOUR-25. They have identical S and A²=(A')² in cyclic convolution. At roots of each exact order m dividing n, either A=A' throughout that order or A=−A' throughout. This follows from rational conjugacy of primitive roots. For completeness, if a primitive root α has monic irreducible factor f of z^m−1 and α^p for a prime p not dividing m has different factor g, then f divides g(z^p). Reducing modulo p forces f and g to share a factor there since g(z^p) reduces to g(z)^p. This contradicts squarefreeness of z^m−1 in that characteristic. Monic factors are integral by Gauss's lemma. Iteration reaches every primitive root.

**Force a sign at order m.** Fold X and A by residue mod m. For every prime p dividing m take a step ±m/p. Choose the sign at odd p so the step is not 1 mod p. Assign each subset sum of these steps coefficient (−1) to the power of its subset size. Distinct subsets give distinct residues since the steps have distinct prime orders. The alternating sum against folded A sees only primitive order m: its Fourier multiplier is a product of factors 1−z^(step), vanishing at every lower order dividing m. On expanding A=X−RX the coefficient at zero is positive. Indeed the subset sums cannot contain 1 if m has a repeated prime (all steps are divisible by that prime), or if m has an odd prime and is squarefree (reduce modulo that prime). For m=2 the step contributes negative sign at 1, reinforcing the anchor.

Freeze X to zero over every residue with negative expanded coefficient. This costs at most 2^ω n/m positions since each subset contributes only one negative term. The sum is strictly positive for every candidate by X_0=1, forcing the same sign throughout order m.

**Fill the remaining orders.** Apply this rule for every divisor m>√n. Let L be the sum of φ(m) for 1<m≤√n dividing n. The constant mode of A is zero by antisymmetry. Thus A−A' is supported in frequency on at most L roots. Freeze sites 1 through ceil(L/2) and always site 1. These sites and their reflections force at least L consecutive zero values of A−A' because S is shared. The Vandermonde system on distinct frequencies forces the difference to vanish. As L≤Dτ and n/m≤D for the high orders, the claimed cost follows. For each ε>0, τ≤C_ε n^ε by bounding e+1≤p^(εe) for large primes and taking a finite supremum for each remaining prime. Also 2^ω≤τ.

## FOUR-34 · General lower bound and finite checks

For any divisor m≥2, either every site 1 mod m is frozen (cost n/m), or the first reflected-fiber collision of FOUR-30 forces one pin per distinct nonanchor pair mod m in addition to site 1, costing floor(m/2) in total. This works also for even m where there is no self-reflected site. Hence taking m=D gives at least floor(D/2) zeros and at least one always. The upper bound is within a subpolynomial factor of the minimum. In particular the square-root scale is necessary on square half-lengths.

Run python3 -B universal.py. It tries all cutoffs in the ordered divisor list, retaining the smallest union of zeros. SAMcalc sieve_primes supplies the primes. The independent bit-count check exhausts every payload for n=3…18. The larger entries of universal.txt are layout counts only, including 889 payload bits at n=1001. The argument gives uniqueness. A finite decoder can enumerate the free bits, with exponential cost in general. FOUR-38 supplies a direct decoder using an additional polynomial library.

## FOUR-35 · Exact solution for a product of two distinct primes

When n=pq with primes p<q, the minimum even-track zero count including site 1 is

    1 + min(p, (q−1)/2).

Use CRT coordinates (i,j) modulo p and q, so reflection sends (i,j) to (1−i,1−j). Site 0 is (0,0) and site 1 is (1,1).

**Necessity.** If column j=1 is fully frozen, it costs p. Otherwise the reflected-fiber argument costs at least (q−1)/2 with one pin per pair of columns, including site 1. One further pin is necessary in either accounting. If column 0 has no pin, use a whole column 0 of ones and a single extra site in the self-reflected column j=(q+1)/2. Reflect just that extra site in its row coordinate. Any two free opposite rows here would collide because the cross terms depend only on column. At least one pin in this middle column is therefore necessary when column 0 is free. Neither column was counted above.

**Sufficiency.** Freeze (1,1) and (1,0). If p≤(q−1)/2 freeze all of column 1. Otherwise pick one column from each nonanchor, nonfixed column pair. In these columns freeze a single site each, using one representative row from every nonanchor nonfixed row pair and filling remaining choices with row zero. For odd p at least one such row-zero choice exists since q≥p+2. For p=2 in this latter case q=3.

Put U=(A−A')/2 and V=(A+A')/2. Both are integral antisymmetric arrays with entries in {−1,0,1}, since S fixes parity, and they have disjoint supports. The sign law forces one of U,V to vanish at all primitive pq frequencies. Such an array is f(i)+g(j), since remaining frequencies depend on at most one coordinate. The functions can be chosen integral and antisymmetric: take f by evaluating at the fixed middle column and subtract it to get g. Any nonzero such function takes both signs, so at most one is nonzero by the entry bound.

If U is a single-axis function it vanishes everywhere, as U is zero on all pinned sites and their reflections, meeting every nonfixed pair along either axis. If V is a column function, V(0,0)=1 forces all of column 0 to have value one, contradicted by the pin at (1,0). A row function similarly conflicts with the pin in row zero. In the exceptional p=2,q=3 situation, such a row function has absolute value one everywhere and already forces U=0. This establishes injectivity.

## FOUR-36 · Two-prime checks

Run python3 -B mixed.py. The independent bit-count check exhausts the proposed layout and all smaller zero budgets at n=6,10,14,15. The remaining entries in mixed.txt are constructions only. At n=77 the six zero sites are 1,2,3,22,49,70 and 70 independent bits remain. This check compares signatures. FOUR-40 gives additional executed recovery trials.
The all-negative step shorthand in the initial exchange fails at m=6 since −3−2≡1 contributes positively and cancels the anchor. The sign rule in FOUR-33 avoids this (FOUR-37).

## FOUR-38 · A general decoder without payload search

The open decoding step in FOUR-34 has an exact solution. SAMcalc supplies the forward sample errors, rational inverse and packed polynomial product. The additional instrument is **python-flint 0.8.0** for integer characteristic polynomials, polynomial factorization over the rationals and polynomial extended gcd. These are absent from the staged SAMcalc API. The installed engine environment supplies python-flint, while the default system Python also lacked SymPy. Use a Python 3.11+ interpreter with python-flint for spectrum.py and fiber.py. The earlier prime and ternary demonstrations remain standard-library only.

Let z denote a primitive root of order m, K the rational field it generates, g its cyclotomic polynomial and l its degree. At each high order chosen by universal.py we have nonzero B=A² in K. Work in the formal algebra with basis 1,t over K, t²=B. Multiplication by cz+t has rational block matrix

    [cZ  B(Z)]
    [ I   cZ ]

where Z denotes multiplication by z in the power basis. Its 2l eigenvalues are cζ±A(ζ) over primitive ζ. Choose c=nm. The centers have distance at least 2c sin(π/m)≥4n between distinct roots, while |A(ζ)|≤n. Within a center the two values differ by nonvanishing. Thus all eigenvalues are distinct and the characteristic polynomial splits into exactly two distinct monic irreducible factors of degree l: each sign has l distinct conjugates. The implementation first tries c=1 and accepts it only if the same factor pattern holds.

For either factor f reduce f(cz+t) to v+w t. Exactly one of v±wA vanishes, so w is invertible and −v/w is one signed root. Check its square and orient it by the positive cube test in FOUR-33. The formal reduction may use any representative modulo g because that test kills all other orders. This method reduces the missing sign problem to standard exact polynomial arithmetic and factorization of degree at most 2φ(m). It avoids the 2^payload search. No wall-time advantage was assumed.

**Filling the omitted orders.** Set k=ceil(L/2), shift by max(k−1,0) so the first L positions of the shifted array are known from pins and reflection. Combine the shifted residues and the known zero constant-frequency value by polynomial Chinese remaindering. If G is the product of these moduli then deg G=n−L, G(0)≠0. A length-n answer is R+GQ for deg Q<L. At coefficient i from zero upward choose the coefficient of Q by dividing the current discrepancy by G(0). This triangular solve also handles L=0. Undo the shift and recover X=(S+A)/2.

## FOUR-39 · General decoder trials

Run python3 -B spectrum.py with python-flint. At each of 21 half-lengths from 3 through 105 the all-zero payload, all-one payload and a seed-116 binary payload decoded (63 trials). Columns in spectrum.txt give n, L, payload size and number of layer calls across those trials needing the separated centers after the unit-scale shortcut was inconclusive. At n=105 the strip carried 72 bits. The final optional unoriented mode was added for FOUR-40. Its default orientation is unchanged.

## FOUR-40 · Recover every compatible word

For any interleaved layout with X_0=1, X_1=0, the odd track fixed as above and any extra zero pins, take all orders m>1 dividing n. Skip zero B layers by assigning zero A. At each remaining order keep both signs from FOUR-38 and combine by polynomial Chinese remaindering, setting the mean to zero. Retain exactly those X=(S+A)/2 that are binary and honor the fixed sites. This is complete by the sign law. Conversely reflection preserves each order and commutes with a global sign on that order. Thus the new A is antisymmetric like the original, and the same S and B reproduce the measured counts. This reasoning assumes a valid input profile. With r active orders there are 2^r sign choices, at most half of which can match A_0=1 by global negation. The compatible list size is at most 2^(τ(n)−2).

Run python3 -B fiber.py with python-flint. The returned lists agreed exactly with brute-force grouping of every payload for n=3…12. At n=12 there were 969 profiles from 1,024 words, with maximum list two. Five seed-116 cases at each of n=15,21,35,77 on the FOUR-35 layouts all yielded the original word alone (fiber.txt). The n=77 example therefore has an executed decoder as well as a placement count.

## FOUR-41 · Why prime-power list sizes are powers of two

For n=p^a, let M_j be the array obtained by averaging A on each residue class mod p^j. M_0=0. The difference W_j=M_j−M_{j−1} carries exactly the frequencies of order p^j, by geometric summation. Each active layer gets one sign. Construct a graph with these layers and a fixed vertex representing sign +.

At each position traverse the layers in increasing order. If W_j is nonzero there and M_{j−1} is nonzero, join layer j to the previous nonzero layer at that position. At each fixed site with nonzero A join its last nonzero layer to the fixed vertex. Then the compatible list size is **2^b**, where b is the number of components away from the fixed vertex.

Indeed S determines A² pointwise here (the ordinary coordinate square is S_i(2−S_i), distinct from the convolution square). Averaging this pointwise square on a level-j class gives M_j² plus the averaged pointwise squares of finer layers: every cross term with a finer layer vanishes by its zero mean on the preceding level. Thus every partial mean has preserved magnitude under admissible signs. Inductively a nonzero partial mean takes the sign of its most recent nonzero layer relative to the original. A nonzero increment at a nonzero previous mean must share that sign to preserve the square. At a zero mean either sign works. This gives precisely the graph edges. Conversely these equalities preserve every magnitude and fixed value, hence give a binary word by the criterion of FOUR-40. Distinct choices differ on an active frequency. The graph uses a known compatible word as its starting point.

## FOUR-42 · Sharp largest lists without extra pins

For odd p the maximum is 2^(a−1). To attain it, for each j=1,…,a put +1 where 2i−1≡−p^(j−1) mod p^j and −1 on the reflected class. Set the remaining entries zero. These antisymmetric layers have disjoint supports by divisibility and zero means at their preceding level. Take X to be the indicator of positive entries. Only the first layer is pinned at 0 and 1. The upper bound is FOUR-40.

For p=2 the maximum is one at a=1,2, two at a=3 and 2^(a−3) for a≥4. A nonzero first layer fills all sites, as does a nonzero second layer in isolation, since the two parent classes reflect into each other and each has opposite child values. Thus the first two levels cost at least one component relative to their number. Through level four at least two components are lost. If either first layer is absent, a surviving single layer fills all sites and the third layer cannot add a component. If both are present they join, and the level-two mean is nonzero on at least one reflected pair. To add a separate third component it must occupy the only remaining pair of zero parents, filling both with nonzero children. The level-three mean is then everywhere nonzero, so the fourth layer adds no component. At least one component is pinned.

For a=3 use +1 on 0 mod four, −1 on 1 mod four, and opposite signs on 2,3 versus 6,7 mod eight. For a≥4 begin at layer three, putting opposite signs on the two children of a free parent and the antisymmetric values on its reflected parent. Start with parent zero and positive at site zero. At the next level at least four parents remain free, and using two then doubling the rest leaves at least four again. Continue through a. The disjoint layers give a−2 components, exactly one pinned.

## FOUR-43 · Graph checks and corrections

Run python3 -B waves.py with the standard library. All profiles at n=4,8,9,16 were grouped independently by direct bit counts and every word's graph size agreed. At n=16 there were 16,038 profiles among 16,384 payloads and maximum list two. Shell constructions in waves.txt check powers of two through 1,024, three through 729 and five through 625 by graph count. The first program compared raw sums with the scale factor on the parent instead of the child, failing at eight. The corrected test compares p times the child sum to the parent sum. A separate first eight-site example filled the same reflected pair twice. Using the pair starting at three instead of seven repaired that witness. Neither error affects the retained successful calculations.

## FOUR-44 · Integral projections decide which signs can change

Continue with the interleaved track and a known solution. Write A=Σ W_d for its rational projections onto frequencies of exact order d dividing n, omitting zero projections. They are obtained by subtracting all proper-divisor projections from the residue-class average modulo d. Each nW_d is integral. A subset J of active orders gives a prospective flip A−2v with v=Σ_{d in J} W_d.

**The flip preserves the binary condition exactly when v is integral.** Necessity follows because S fixes the parity at every site. For sufficiency orthogonal projection gives Σ v_i(v_i−A_i)=0. Every summand is nonnegative for integral v_i and ternary A_i. Thus v_i equals zero or A_i at each site. At fixed coordinates require additionally v_i=0. This is an exact test on signs, using no field factorization once one solution is available.

## FOUR-45 · A mixed-prime graph for cube-free lengths

For each prime power p^e exactly dividing n, group orders d by their prime-to-p part b. In each group join all orders whose nW_d vector has any entry indivisible by p^e. Do this whenever at most three orders in that group fail divisibility. If this limit holds throughout, in particular if n is cube-free, the resulting graph gives every ambiguity.

To see why, call a vector p-integral if none of its reduced denominators contains p. The sum in a group is p-integral: project onto exact order b in the cyclic factor of length n/p^e, retaining the whole p-axis. This uses only averages over sizes coprime to p by the Chinese remainder decomposition. The same projection applied to any integral candidate v shows its selected group sum must be p-integral too. Among at most three non-p-integral vectors with p-integral sum, no proper nonempty subset can have p-integral sum: either it or its complement would be a singleton. Thus the indicated joins are forced. Conversely any union of components sums p-integrally for each prime and therefore integrally.

Every component is a coordinate mask by FOUR-44, and they have disjoint supports by orthogonality. Pin components nonzero at fixed sites. Each remaining component contributes one independent bit. Consequently a known solution and its graph give the exact list size, and one further single-site observation per free component suffices and is necessary to distinguish the list. At n=pq distinct primes the maximum without extra zeros is two: three independent unpinned-before-anchor components would require independent pure p and pure q masks, whose nonempty supports meet by CRT. FOUR-27 attains two.

## FOUR-46 · What survives one more factor of two

Let n=8s with s odd cube-free. Before enforcing the values at individual pins the valid frequency flips form a binary vector space under symmetric difference. Indeed, for any two valid subsets J,K, the intersection projection is integral at every odd prime by FOUR-45. At two, a group has four possible levels. Split into the four membership patterns for J,K. If any pattern is empty, the intersection sum is 2-integral by subtraction from the two selected sums or the full sum. Otherwise each pattern has one level. The highest level has denominator at most two locally: it is the difference between identity and averaging over two sites on the eight-axis, followed by a projection with odd denominators. The other three pattern sums agree up to signs modulo 2-integral vectors by the selected-sum constraints. Thus twice the intersection projection is integral. The symmetric difference projection v_J+v_K−2v_intersection is integral as claimed.

Any intersection of three or more valid subsets also has denominator at most two. Within a two-local group either each of the original four membership patterns from some pair is a singleton, as above, or no pair crosses in all four ways. In the latter case the partition into simultaneous membership patterns has 2-integral block sums. To see this, complement each selected subset if necessary to exclude a common reference level. The resulting subsets are nested or disjoint since no pair crosses in all four ways. Subtract maximal proper children from each set and maximal sets from the full group. This gives precisely the simultaneous blocks. At odd primes use the component argument.

Hence on any binary basis of this flip space, each site-change indicator is a polynomial of degree at most two over the two-element field. Expand the XOR of the selected sets by inclusion-exclusion. Terms of order j have coefficient (−2)^(j−1), so terms from order three on are even integral. At a nonzero site v_i modulo two records whether the sign changed. Global negation pairs the solutions, so fixing the anchor halves the unpinned space, giving a power of two. One can choose a complementary subspace to global negation and correct the anchor by negating whenever its indicator is one. Every further pin then imposes a quadratic equation by adding its indicator to the anchor indicator (sites with A_i=0 need no restriction). This permits list sizes other than powers of two.

## FOUR-47 · First three-word ambiguity

On 48 cells set the odd track to a one at site one and zeros elsewhere. Set X_0=1, X_1=X_2=0. Exactly three even tracks give the profile in witness.txt:

    100000101000100110100111
    100010111010010010000011
    100100111100010100000101

Removing just the X_2 pin permits a fourth, 101110100110100001100000. Run python3 -B witness.py. It exhausts subsets of the seven active order projections by FOUR-44, filters the anchor, and checks all surviving words with sampling_error. For completeness the displayed profile fixes S and hence A's coordinate magnitudes, so the support of X outside positive A cannot change independently. Half-length 24 is minimal for a non-power-of-two list with these kinds of pins: every smaller positive half-length is cube-free or a prime power. Three compatible words show that one pin need not halve a list.

## FOUR-48 · Search controls

Run python3 -B links.py. For n=6,10,12,14,15,18,20,24 choose one representative X with no double ones in each reflected pair and fix any central site to zero. Enumerate ternary A with anchor one. Group by magnitude and the even-track mismatch vector. This gives the same sign-list calculation because magnitude determines S for these representatives. Compare graph counts when its sufficient condition holds. At n=24 there are 171,967 groups with sizes 1,2,4 and 119,606 groups outside the sufficient test. These are groups in the reduced enumeration. The graph returned no prediction on those cases.

An initial search for crossing flips compared scaled coefficients modulo 12 (cross.txt), which wrongly excluded differences with odd-prime contributions. The corrected search python3 -B cross.py compares modulo 8 (cross8.txt) and finds the witness. Orders {2,3,6} and {8,3,4,12} have integral projections, while their intersection {3} has entries ±1/2 and zero. Thus the cube-free intersection property fails, although XOR remains valid by FOUR-46. These were local checks.

## FOUR-49 · A single bit can remove three quarters of a list

Start with 2^b words after the anchor alone at the lengths of FOUR-46. After k additional fixed bit readings, any nonempty branch has at least 2^max(0,b−2k) words. This applies also to adaptive queries by fixing the actual path. Indeed the branch indicator is a product of k quadratic indicators, hence has multilinear degree at most 2k on b binary inputs. A nonzero multilinear Boolean polynomial of degree r has at least 2^(b−r) ones: fix variables outside a highest-degree monomial arbitrarily, leaving its coefficient unchanged and thus at least one success per assignment. For a single nonconstant reading each outcome therefore has between one quarter and three quarters of the words. Both extremes occur at X_2 in FOUR-47, so that inspection can isolate one word from four. This is a branch guarantee. The worst-case depth of a binary identification tree on 2^b inputs still has lower bound b by counting leaves.

## FOUR-50 · Exact dyadic overhead

For the interleaved geometry of FOUR-29, now take n=2^a. The number of even-track zeros required, counting X_1, is one at n=2,4. At n=8,16,32,64 it is respectively **2,4,7,11**. From n=128 onward it is exactly

    min c(d),      c(d)=3n/(2d)+d/2−2,     d=4,8,…,n/2.

The four exceptional lengths each save one zero relative to this formula. Take all sites 1 mod 2d, every class h mod 2h for h=d,2d,…,n/2, and one representative of each nonanchor reflected residue pair mod d. These cost n/(2d), n/d−1 and d/2−1 zeros. At each order 2h>d the folded A at zero is positive and at h nonpositive. Their difference orients that order because the polynomial z^h+1 simply subtracts the two halves. The unresolved d-periodic difference vanishes by the pinned pairs as in FOUR-29. This gives the construction at every n≥8.

## FOUR-51 · Lower bound by two and three simultaneous missing orders

At order m=2h≥8 call the order protected if the classes 1 and h modulo m are entirely fixed zero. If every order is protected the cost is at least c(4). Otherwise take the largest unprotected m and put t=n/m. Larger orders require t−1 zeros at positive multiples of m. If class 1 mod m has a free site then m<n, higher orders also require t/2 sites at 1 mod 2m, and the reflected-fiber obstruction FOUR-30 requires m/2−1 other pins, giving c(m).

Suppose then that class 1 costs t and the class h has a free site. The mandatory cost so far is 2t−1. Call a reflected pair of m-residues blocked if either of its fibers contains a fixed zero. A free pair permits a change of sign on that entire pair. All counting below uses pairs outside the anchor parents, so these zeros are additional.

**Collision principle.** Choose a common positive anchor set P including zero. In the other residue pairs choose an antisymmetric vector U with entries 0,±1, periodic mod m, supported on unblocked pairs disjoint from P and its reflection. Add the positive support to P for one track and the negative support for another. Their symmetric sums agree. Their antisymmetric parts are P−RP plus or minus U, so agreement of squares follows if P−RP vanishes in every frequency order used by U. For an order r a sufficient condition is equal P counts on both children of each residue mod r/2. All examples below select just one free site per specified anchor residue, including site zero itself.

**One missing order.** Take P at 0,h mod m. For each nonanchor reflected parent pair mod h, at least one of the two child pairs must be blocked. Otherwise place opposite signs in the two children of one parent and reflect with reversed signs. This uses only order m. Thus the lower bound is

    L=2t−1+(m/4−1)=2t+m/4−2.

**Second missing order.** For m≥16 put k=m/4. If either k or k+h mod m is entirely zero, the corresponding parent costs t instead of one, gaining t−1. Otherwise P can occupy 0,h,k,k+h. Orders m and h are absent. Each nonanchor parent pair mod k has four child pairs mod m. Any two free ones give a collision by taking opposite signs within the parent and reflecting, since the sum vanishes mod k. So each needs three blocks rather than two. This gains m/8−1. In either case the gain over L is at least min(t−1,m/8−1).

**One more unit when m≥32 and t≥4.** Write l=m/8. In the second case just above, if any of l,l+k,l+2k,l+3k is entirely zero, this group costs at least t+2 instead of three. Otherwise P can fill all eight multiples of l. Now each nonanchor parent pair mod l needs seven blocks instead of six by the same two-free-children argument. There is at least one such parent pair.

In the first case, where a quarter class was entirely zero, either l or l+h is entirely zero, giving another t−1 in a different parent, or choose P at 0,h,l,l+h. Its missing orders include m and k. In a nonanchor parent pair mod l consider the four mod-h descendants i,i+l,i+2l,i+3l of one parent. If each retains a free mod-m child pair, put signs +,−,+,− on one free child per descendant and reflect. After folding modulo h this pattern repeats modulo k and cancels modulo l, so only order k survives there. The remaining order is m. This collision forces an extra block in that group. Thus the gain in both cases is at least min(t,m/8).

**Arithmetic of the bound.** For n≥128, when m≤2t, L≥c(m). When m≥32t, L≥c(m/4). The remaining ratios m/t are 4,8,16. Here m≥32 and t≥4. For ratio four, L+m/8=c(m). At ratios eight and sixteen, L+t=c(m/2). For the small exceptions, evaluating L including the second-order gain when m≥16 gives the following bounds in increasing m from eight through n:

| n | bounds in the fully frozen class-1 case |
|---|---|
| 8 | 2 |
| 16 | 4, 4 |
| 32 | 8, 7, 8 |
| 64 | 16, 11, 11, 16 |

Together with the c(d) cases these establish the claimed lower bounds.

## FOUR-52 · Exact collision test for arbitrary dyadic pins

To verify the smaller layouts, use one leaf per even j in X, representing the pair j and 1−j. For two competing tracks put U=(A−A')/2, V=(A+A')/2. A leaf permits (0,0), (0,1) when j is free, (0,−1) when its reflected partner is free, and (±1,0) when both are free. At zero require (0,1). These options are exact: choose both record bits zero for (0,0), and otherwise use the indicated single one in the appropriate reflected pair. The odd partners are determined by antisymmetry.

For each power of two r from four through n, select U or V to vanish on that order. Merge children j and j+r/2 mod r, retaining the two sums and whether U has ever been nonzero. Require equal child sums in the selected coordinate. At the root either U or V must sum to zero on even j, imposing order two. The mean already vanishes. This exhausts every frequency assignment in FOUR-33. A retained nonzero U gives precisely a collision. The program returns a mask in this case, including possibly mask zero. None means injective.

Run python3 -B dyad.py. The successful smaller sets of even-track zeros are

| n | fixed X indices |
|---|---|
| 8 | 1,2 |
| 16 | 1,2,8,9 |
| 32 | 1,2,3,4,6,16,17 |
| 64 | 1,2,3,4,6,16,17,32,33,48,49 |

The separate n=16,m=16 candidate search returned None, meaning its restricted proposal loop found no improvement. It did not exhaust all layouts. The final five rows of dyad.txt use None in the collision-test sense.

## FOUR-53 · Independent collision controls

Run python3 -B dyadcheck.py. The tree test matched direct cyclic mismatch signatures on all layouts through the optimum zero budget at n=4,8,16. At sixteen only eight of the 364 four-zero placements work, and none of the 106 placements with one through three zeros work. The finite evidence is in dyadcheck.txt. These local checks use no service.

## FOUR-54 · All remaining odd prime powers

For the interleaved problem let n=p^a, p≥5 prime and a≥2. The minimum number of fixed even zeros, including X_1, equals

    c(d)= n/(pd)+(n/d−1)/(p−1)+(d−3)/2,    d=p^floor(a/2).

This completes the prime-power placement problem together with FOUR-25, FOUR-29 and FOUR-50. In contrast, for p=3 the minimizing exponent rounds up.

For any power p≤d≤n/p use all sites 1 mod pd, each class h mod ph for h=d,pd,…,n/p, and one site per nonanchor distinct reflected pair mod d. The same orientation as FOUR-29 works since the order ph quotient retains differences of the p folded counts over each parent. The unresolved difference is d-periodic and fixed by the pins. Comparing c(pd) and c(d) gives (p−1)d/2−(2p−1)n/(p²d). The switching value of d²/n is strictly between 1/p² and 1/p for p≥5, yielding the stated minimizer.

Call m=ph≥p² protected if the entire class 1 mod m and some entire class jh mod m, 1≤j<p, are zero. If all are protected the cost is at least c(p). Otherwise take the largest unprotected m and t=n/m. Higher protected levels cost (t−1)/(p−1) in sibling zeros. If class 1 has a free site then m<n and the t/p mandatory higher mirror zeros plus (m−3)/2 other pins by FOUR-30 give c(m).

Otherwise class 1 costs t and every sibling is free somewhere. Place a common one at zero and one in each sibling. The fold is h-periodic. In each distinct nonanchor reflected parent pair there are p child pairs. At most one can be untouched, since two permit the reflected exchange of FOUR-30. At the self-reflected parent all (p−1)/2 distinct child pairs must be blocked. This costs at least

    L=t+(t−1)/(p−1)+(h−2)(p−1)/2.

For t≤h the difference L−c(h) equals ((p−2)h−2p+5)/2−t, nonnegative because (p−4)h≥2p−5. For t≥ph, m<n and L−c(m)=(p−1)t/p−(h+2p−5)/2≥0. These cases exhaust the powers of p.

## FOUR-55 · Odd-prime decoder

Run python3 -B odd.py. This extends FOUR-31 by replacing the three-term polynomial with Σ_{j=0}^{p−1} z^(jh). After the shift the modulus reduces to u^((p−1)h) modulo p. Choose a nonzero constant square root modulo p and use its doubled inverse in each coefficient correction. Restore folded differences at precision above 4n/m. Layer averages now use p children. The retained odd.txt gives p, n, d, zero count, payload size and observed division depths. All-zero and all-one payloads plus five seed-116 records per length decoded at n=25,49,125. The last carries 112 independent bits in 250 cells.

## FOUR-56 · A contiguous payload on every circumference

For any q≥12 write a=floor(q/3), δ=q−3a and L=q−2a. Put a marker at zero and a strip X_0,…,X_L at sites a through q−a, with X_0=1, X_L=0. All interior bits are free. Remaining cells are zero. The q−2a−1 payload bits are contiguous. No divisibility assumption on q is needed. Maximum weight L+1 is at most q/2 and L<q/2 in this range.

Denote ordinary lag counts of X by R_j, and put S_i=X_i+X_{L−i}. The full circular pair count C_j includes R_j through j=L, plus S_{j−a} from j=a through q−a and one extra at j=0. The only interaction at the beginning of the strip is at i=0,…,δ. The endpoint sum is known to be one and R_L=0. At δ=2 one more reading needs separation:

    C_{a+1}=X_1+2X_{L−1}.

Indeed R_{L−1}=X_{L−1}. Parity and quotient recover these two bits. Reflection fills the opposite end of S. Thus all R_j and S_i are known. In ordinary polynomials, writing X* for coefficient reversal,

    (X−X*)²=S²−4XX*,

and XX* has coefficients R_{|j−L|}. The difference polynomial starts at one. Subtract the internal products at each degree and divide by two to recover successive coefficients, then take the half-sum with S. This is an ordinary square, so the sign choices of the cyclic decoder disappear.

The earlier disjoint version with payload in the open middle third also works when the interval has at least two sites, by the same argument without overlap. The improved version is optimal among these centered contiguous strips: if 1≤a<floor(q/3) then δ≥3, and sites q−a−1 and 2a+1 are distinct interior sites interchanged by reflection j↦a−j, which swaps the markers. Putting just one extra bit at either site gives identical profiles.

Run python3 -B strip.py. All 3,528 payloads at q=12…29 recovered (strip.txt). The implementation checks the completed square by packed_product.

## FOUR-57 · Two tracks on five residue classes

On q=5n sites, n≥2, place a one at zero, tracks X_j and Y_j at ±(1+5j) respectively, with X_0=1, Y_0=0. Remaining positions are zero. Again maximum weight 2n is below half. At lags 1+5j only marker pairs contribute, giving S=X+Y. At lags 2+5j only pairs directed from Y to X contribute, giving cyclic product XY. Thus A=X−Y has known cyclic square S²−4XY. Conversely, valid binary tracks with the same S and square yield the same profile. At the remaining lags 5j the track autocorrelations add and are determined by S and the power of A. Equality of squares gives equal power frequency by frequency.

For prime n all 2n−2 remaining sites can be written. At the primitive order A is determined up to sign. If two solutions share that sign their difference is constant and vanishes at zero. Otherwise their sum is constant two by the same anchor, forcing both identically one in the difference array. For composite n the order method of FOUR-33 still works. For a high order force the alternating cube on X−Y positive by fixing Y at positive terms and X at negative terms. The zero site is positive, and no sign adjustment is needed since the tracks are separate. Freeze X at positions 1 through L−1 for L remaining frequencies including the mean. These sites and A_0 give consecutive values for the Vandermonde argument. The same subpolynomial divisor estimate gives 2n−O(n^(1/2+o(1))) bits. The asymptotic payload fraction here is two fifths along all multiples of five, including odd ones.

## FOUR-58 · Exact zero budget in the five-class geometry

Count track zeros including Y_0, keeping X_0 fixed one. For odd prime powers n=p^a with a≥2 the minimum is

    min c(d),  c(d)=n/(pd)+(n/d−1)/(p−1)+d−1,   d=p,p²,…,n/p,

except n=27 where eight suffice and are necessary, saving one. The construction sets Y zero on class 0 mod pd, X zero on h mod ph for h=d,pd,…,n/p, and X zero at 1,…,d−1. The folded difference at 0 is positive and exceeds the value at h. The remaining d-periodic ambiguity is fixed by the known difference sites.

At order m=ph for h≥p, call the level protected if Y is zero on class 0 mod m and X is zero on a full nonzero sibling jh mod m. If all levels are protected the cost is at least c(p). Otherwise choose the largest unprotected m, t=n/m. Higher siblings require (t−1)/(p−1) X zeros. If Y has a free site in class 0 mod m, place a one there together with X_0. Their difference folds to zero. Any other untouched residue fiber could be filled entirely in X or entirely in Y without changing the square (its frequencies divide m). Blocking every other residue, along with the t/p higher mirror pins, costs at least c(m).

Otherwise Y costs t zeros at class 0. Put one common X bit in each sibling including the anchor. The folded difference is then periodic modulo h. Each nonanchor residue mod h needs p−1 blocked children: if two are untouched put opposite signs on their entire fibers and reverse both signs in the competing word. The change has only order m. This gives

    L=t+(t−1)/(p−1)+(p−1)(h−1).

For t≥ph, L−c(m)=(p−1)t/p−h−p+2≥0. For t≤h, L−c(h)=(p−2)(h−1)−t≥0 except p=3, t=h. In this last case the gap is one. Equality in L leaves only one pin per blocked child, so at h≥9 every individual child has a free X site. Fill X once at every multiple of h/3 mod m including zero. Two untouched children above any one nonzero residue mod h/3 exist since each of its three mod-h descendants has one. Exchanging their signs now works at the two missing orders m and h. This excludes equality. At n=27 the only unprotected orders are potentially nine or 27. The bounds give at least eight for order nine and at least nine for order 27.

**Exceptional construction.** Take n=27, Y zeros at 0,9,18 and X zeros at 1,2,4,5,9. For two candidates let U=(A−A')/2 and V=(A+A')/2. They are disjoint pointwise and on each frequency order. Order 27 is protected, so U is periodic mod nine. If U lacks order nine it is periodic mod three and zero by the pinned sites. Otherwise V folded mod nine repeats mod three and is positive on 0,3,6. Thus U vanishes on these three classes. Any other parent mod three has only one unblocked mod-nine child. If U is nonzero there, V vanishes on that child and hence sums to zero on the parent. Consequently V has nonzero order three. U lacks order three, so its three parent sums agree and vanish. With at most one available child per parent U must be zero, a contradiction.

**Powers of two.** At n=2^a map the two tracks to a length-2n even subrecord T by T_{2j}=X_j and T_{1−2j}=Y_j. Its antisymmetric difference at even indices is A_j, and at reflected odd indices is −A_j. For each dyadic order r dividing n, equality of the order-r slices of A up to sign is exactly equality up to sign at order 2r of this antisymmetric difference. Indeed the order-r slice of A is the difference of consecutive residue averages and these correspond on even sites to consecutive averages at twice the resolution. The mean corresponds to the order-two slice. The reflected sums coincide as well. Thus compatibility and every zero placement transfer exactly to FOUR-50 with half-length 2n.

## FOUR-59 · Five-class demonstrations

Run python3 -B fifth.py with the standard library. The first iteration used finite ternary sign search at small primes (fifth.txt). The retained script uses the optional unoriented root in odd.py, tests the two signs at each nonzero order in prime and exceptional cases and restores the constant from A_0. Ordinary protected layouts use the oriented ladder. All 322 trials in fifthlift.txt recovered, including all words at n=3,5 and ten cases each at n=7,9,25 and the two layouts at 27. On 135 cells the last layout carries 45 bits. The earlier five-column output is retained as a historical check of the replaced implementation.

## FOUR-60 · Exactly when symmetry can confuse dense records

Fix disjoint sets M of ones, Z of zeros and allow independent bits on the rest A of a cyclic group G of order q. Assume |A|>q/2. The following four tests are together necessary and sufficient for **no two different admissible records** to be rotations, reflections, or bit complements of such transforms of one another:

    M+Z=G,                       ±(M−Z) covers every nonzero element,
    (M−M) ∪ (Z−Z)=G,             (M+M) ∪ (Z+Z)=G.

For any specified transform some word and its image are both admissible precisely when the two prescriptions on fixed sites do not clash. The four tests demand clashes for reflections, nonidentity rotations, complemented rotations and complemented reflections respectively. These all preserve the measured errors. The only possible loophole is a transform for which every admissible match is a fixed word. The free sets before and after always overlap. At any overlapping site moved by the transform we can change the bit on just that site in the original, keeping both admissible, so at least one choice is nonfixed. Complemented transforms with a fixed site cannot fix a word. For an ordinary reflection without any moving free-free pair, the free sites outnumber the pinned ones. Its at most two fixed sites must then all be free and no two pinned sites can be paired: a pinned pair costs two and a pinned fixed position cancels a free one. In that case the complemented reflection has no clash and cannot fix a word. This establishes the criterion even for one bit over half the ring.

## FOUR-61 · Sharp density against those symmetries

For k=|M|≥3 fixed, the best fraction writable while excluding all such symmetries tends to 1−1/k. Indeed k|Z|≥q by the first test. Conversely take q>8k, M={0,…,k−2,2k−1}, and begin Z with positive multiples of k below q and the interval [3k,4k). M represents each residue mod k once. M+Z covers the integer interval [3k,q−1], and M−Z covers [−q+3k,−1] by choosing the matching residue. Any remaining required value can be filled by adding a zero, since M has no nontrivial rotation or reflection preserving it. Its unique largest circular gap forces such a symmetry to preserve that gap, and the unequal adjacent gaps rule out reversal. Each of Z+Z and Z−Z already contains q−O(k) residues by combining the interval with the multiples. Each missing value can be supplied by two more zeros since q>2k. Thus |Z|≤q/k+O(k).

If k can vary, at least 2√q fixed sites are necessary by the product bound. Taking k=floor(√q) gives O(√q) fixed sites. Run python3 -B ruler.py to check all four conditions. At q=10000, 100 ones and 201 zeros leave 9,699 writable cells with no symmetry ambiguity (ruler.txt). This test does not imply full profile injectivity.

## FOUR-62 · A dense family with unavoidable errors despite symmetry separation

For q=3n with n=ab, a≥6, b≥2 and n>12 use M={0,1,5} and Z consisting of all positive multiples of three below q together with −1,−4,4,7. There are 2n−6 writable sites. The multiples cover M+Z except possibly M, filled using −1,−4,4. Likewise M−Z covers all but M and its negative covers the missing nonzero sites. Two extra zeros in each nonzero class suffice for Z+Z and Z−Z together with the multiples. Thus FOUR-60 applies.

Index the other tracks by ±(1+3i). Fill the positive track on class 0 mod a and the negative on class −2 mod a. Also put one positive at index 3 and one negative at index 3+a. Exchange just these last two track assignments to get a second word. Track sums agree and their differences consist of the same a-periodic part plus opposite changes of zero total within each residue class modulo a. The convolution between these two parts vanishes, so the difference squares agree. As in FOUR-57 the sum and difference square determine the autocorrelation, even though the marker and track terms now share lag classes. Both words respect every pin. Run python3 -B dense.py for four direct SAMcalc checks including 64 writable sites on q=105 (dense.txt). Hence symmetry separation and a full-profile collision coexist arbitrarily close to two thirds density.

## FOUR-63 · Three fixed ones through 42 cells

At every q from 7 through 42, three fixed ones and all remaining nonpayload cells zero cannot transmit more than half the ring as independent raw bits. It suffices to test floor(q/2)+1 writable sites since excess sites could be frozen zero. Compile with g++ -std=c++17 -O3 three.cpp -o three_search and run ./three_search 7 42. This independent C++ check compares exact half-mismatch counts by bit rotation and population count. Equality is equivalent to MSE equality by FOUR-01. Hash tables compare full keys.

Translate one marker to zero and reduce triples under translations and multiplication by units, which only permute lags. For the first uncovered sum t branch on including a zero in t−M. Remove earlier sibling choices to avoid duplicates. Prune when three times the remaining zero budget is below the uncovered count. Once covered, fill any spare zeros by ordinary subset selection. Apply the other three tests and compare signatures until the first duplicate per surviving layout. The columns of verified3.txt are q, marker representatives, first-test survivors, four-test survivors, and two bit masks for an injective example (zero when none). Counts use a representative marker set and retain distinct zero sets even if related by its stabilizer.

The first four-test survivor occurs at 31, the only survivor in that row. At 42 there were 7,239 four-test survivors, all with collisions. The general three-marker half-rate question remains open beyond this range.

## FOUR-64 · Seven ones with the same errors at prime length

For q=31 take M={0,1,5}, Z={2,3,4,6,9,12,15,18,21,24,27,30}. It passes all four tests. Adding {17,19,22,28} or {14,17,26,28} to M gives the same profile. These are minimum equal-weight collisions in this layout by enumeration in increasing weight. Compile three_trace.cpp as above with executable name three_trace and run ./three_trace 31 31 2>trace.txt then python3 -B small31.py. The latter checks the two actual SAMcalc readings and records the mismatch signature (small31.txt).

## FOUR-65 · Search implementation boundary

The initial three_first.cpp checked only the first cover and compared full signatures thereafter. Its twenty-byte key supports q≤41, with stated scope through 40. A continuation mistakenly included 42, exceeding the buffer there. Discard that row and use verified3.txt. The revised three.cpp bounds execution to q≤48 with a 24-byte key and applies the entire symmetry filter. Initial outputs are three.txt and three_more.txt. The initial run's unresolved question about an uncovered reflection at barely over half is resolved in FOUR-60.

## FOUR-66 · Beyond half rate by choosing codewords

The raw-site problem asks how many cells may be changed independently while keeping every other cell fixed. A different writer can encode a message by choosing the whole record. Here is an explicit family using the same binary systematic errors. It carries **log₂(6)/4 ≈ 0.64624 bits per cell asymptotically**. On 64 cells the finite code already carries 36 complete bits, with 103,510,892,544 messages available in total. This is a rate for the specified encoder. The global encoded capacity remains open.

Let n=2m and q=2n. Convert bits to spins ±1 and pair opposite sites. From each pair form D_i=(s_i−s_{i+n})/2 and Z_i=(s_i+s_{i+n})/2. Exactly one is nonzero, with either sign available. Require D to have support T in 0,…,m−1, including both endpoints. The opposite-site disagreement pattern itself now carries information. The observed spin correlation R_j=q−2H_j obeys

    (R_j+R_{n−j})/4 = cyclic correlation of Z at j,
    (R_j−R_{n−j})/4 = negacyclic correlation of D at j.

To verify, extend Z periodically and D antiperiodically with period n, and sum the two spin products at each paired index. The mixed terms cancel. For 0≤j<m the negative wrap never meets two D entries, leaving the ordinary aperiodic correlation. Its parity at lags 1,…,m−1 gives the tag of T. The dictionary retains one mask per tag.

## FOUR-67 · A separate linear channel for signs

For a support with indicator a and sign bits v supported there, start with every sign positive and subtract the measured correlation from that reference. Divide by two and reduce modulo two. An edge whose endpoint signs differ contributes one, independent of wrap direction. Thus at j=1,…,m−1 this reports

    L_a(v)_j = Σ_i v_i (a_{i+j}+a_{i−j}) mod 2,

using circular indices modulo n. Negacyclic signs disappear in this reduction. Since L_a=L_{1−a}, the same column matrix serves both tracks. Restrict it to T for D and to the complement for Z. Use one independent set of columns per track as writable signs, with all remaining signs positive. A tag with ranks r_D,r_Z therefore carries 2^(r_D+r_Z) messages, and elimination reads the signs from the two sets of equations. This is a composed operation: sampling_error and rational inversion supply the numerical inputs, and channel.py implements the binary rank and coding logic.

## FOUR-68 · Why both sign channels are large

Work in binary polynomials and write a for the indicator polynomial of T, w=|T|. Let a* reverse its m coefficients. Put g=deg gcd(a,a*) and h=deg gcd(a,x^n−1). Then

    r_D ≥ w−g−1,      r_Z ≥ m−2−g−h.

Indeed an input v supported in T with zero syndrome satisfies va*=av* as ordinary polynomials. The nonzero lags are the measured equations, and the middle coefficient cancels in characteristic two. Thus a/gcd(a,a*) divides v, leaving at most g+1 free coefficients. On the full ring the map is multiplication by the reflected a followed by adding each coordinate to its reflection, keeping one of each opposite pair of lags. The latter operation has rank m−1. Multiplication loses h dimensions by polynomial division, so full rank is at least m−1−h.

To restrict to Z, examine the projection of the full kernel onto the coordinates T. Every sum of two opposite translates of a belongs to the kernel because its cross-correlation with a is symmetric. Their restrictions to T form the transpose of the D matrix. Hence the projection has rank at least r_D. Removing the T coordinates can drop the rank by at most w−r_D, proving the second estimate. Conversely r_D≤w and r_Z≤m−1.

## FOUR-69 · Rate derivation

Before merging tags the weight 2^w over endpoint-fixed masks sums to 4·3^(m−2). This corresponds to choosing each interior bit independently with probability 2/3. For every fixed ε>0 all but a vanishing fraction of this weight has g,h≤εm.

For g, the common divisor is self-reciprocal since the endpoints are one. At degree j there are at most 2^ceil(j/2) such monic polynomials. Divisibility by a fixed one has codimension j in the full coefficient space. Fixing endpoints loses at most two independent conditions. Solve for pivot bits after exposing the others, giving probability at most (2/3)^(j−2). The union tail vanishes because 2√2/3<1. For h the divisor comes from x^n−1 and only 2^o(m) choices exist. The same probability bound applies for j≥εm.

Here is the divisor estimate for any binary polynomial of degree ≤2m. Irreducibles of degree below K=floor(log₂(m)/2) have fewer than 2^K possible names with multiplicities at most 2m. The rest occur at most 2m/K times counting multiplicity. Thus the logarithm of the divisor count is at most 2^K log₂(2m+1)+2m/K=o(m). This is an asymptotic argument for large m.

The parity tag determines aa* except for its middle coefficient. Each of the two possibilities is nonzero and admits at most 2^o(m) divisors by the same estimate. Keeping the best tag representative therefore costs only a subexponential factor. FOUR-68 now gives at least

    2^(m−3−3εm−o(m)) · (1−o(1)) · 4·3^(m−2)

messages. The upper estimate 2^(m−1)·4·3^(m−2) holds for this architecture even without merging. Let ε tend to zero and divide the binary logarithm by 4m. This establishes the stated rate.

## FOUR-70 · A finite codebook

Run python3 -B channel.py. The columns of channel.txt give m, cell count, retained tags, messages, complete message bits and actual round trips. The dictionary enumerates 2^(m−2) endpoint-fixed masks and selects maximum rank sum for each tag. Thus construction time and dictionary space can grow exponentially. The much larger set of sign combinations needs no enumeration. Offsets assign consecutive integers to the tags.

All 2,052 messages at m=3…6 and twelve messages per m=7…16 (first, last and ten seed-116 draws) passed actual recovery through sampling_error. At m=10 there are 2,187,392 messages on 40 cells. At m=16 there are 5,486 tags and 103,510,892,544 messages on 64 cells. These counts follow from the constructed ranks and injectivity, with sampled round trips at the larger lengths. The uniform correction of FOUR-08 may be applied before this decoder for errors strictly below 1/25.

## FOUR-71 · Keep the rate without building the dictionary

FOUR-70 visits 2^(m−2) masks before reading the first message. The following encoder and decoder work only on the requested message and masks consistent with a single observed tag. They achieve the same asymptotic rate on q=4m with even m. The worst-case number of masks visited is subexponential in m, and no exponential table is stored.

Let 2^b bound the number of monic divisors of any nonzero binary polynomial of degree at most 2m. Choose an integer b=o(m) by FOUR-69, for example by rounding up its explicit two-part log bound. Put u=b+2. Work at sufficiently large m that all fields below fit. Write a mask a with outer coefficients a_0=a_1=a_{m−1}=1 and a_{m−2}=0. Leave the central 2u coefficients in mirror pairs, with u freely selectable values. In the remaining l=m−4−2u slots, write a constant-weight word of weight w=round(2l/3) by lexicographic rank. This part carries floor(log₂ binom(l,w)) bits.

For every message, at least one central choice gives g,h from FOUR-68 both below 2u. Indeed a+a* is fixed and nonzero, and every reciprocal gcd divides it. The second gcd divides x^(2m)−1. In each of these two fixed polynomials any one divisor of degree at least 2u can divide at most one possible a. The difference of two candidate masks is a monomial times a nonzero polynomial of degree below 2u and the divisor in question has nonzero constant whenever it divides a. Thus at most 2^(b+1) choices are bad. A writer can simply try the 2^u choices and check ranks and address availability. No estimate of the ranks on a typical message is needed.

## FOUR-72 · Put the address inside the measurement

The difference-track zero lag tells the receiver the mask weight, hence also its parity. Together with the tag this supplies the full binary polynomial aa*. Obtain the ordered list of its degree m−1 monic divisors with the specified weight, endpoints and reversal product. There are at most 2^b. The working implementation uses the existing python-flint 0.8.0 binary polynomial factorization method and enumerates divisor combinations. The measurement front end remains SAMcalc.

Use H=b+4u+2 low nonzero Z lags as an address, one bit per lag, namely floor(Z-correlation/2) mod two. For each mask the possible addresses form an affine binary space: take the all-positive reference and XOR the projected sign columns of FOUR-67. Process masks in increasing integer order and give each the first reachable address not already taken, skipping masks for which none remains. Both sides compute the same assignment. At the good choice of FOUR-71 the rank on these H lags is at least H−(m−1−r_Z)≥b. Thus an address is available whatever happened on earlier masks. It suffices to try at most one more than the number already used, among distinct addresses.

Eliminate the sign columns using the earliest lag first. Freeze a combination of the early-pivot columns for the address and freely vary every later-pivot column plus all retained D columns. This leaves at least

    r_D+r_Z−H ≥ w+m−6u−H

independent message bits at the good mask, using the three fixed ones. The receiver reads weight, tag and address, repeats the deterministic assignment and subtracts the address solution before solving the sign equations. The fixed-weight word gives the rest of the message. A uniform encoder may take the first choice supporting the stated budget. Unused dimensions can be zero. The log-binomial term is l times the binary entropy at 2/3 plus o(m), for instance by bounding the largest binomial mass between 1/(l+1) and 1. Since H,u=o(m), the total is m log₂(6)+o(m). This meets FOUR-69 without enumerating all endpoint masks. The mask-work bound concerns candidates, with polynomial factorization an additional operation. The demonstration uses small practical fields instead of the conservative asymptotic bound.

## FOUR-73 · On-demand trials

With python-flint 0.8.0 run python3 -B demand.py. The default demonstration tries four symmetric choices (u=2), H=4, and selects the most sign slots available for each requested word. Columns in demand.txt give m, cells, constant-weight rank, usable central choices, compatible mask count, whole bits from fixed-weight rank, sign slots and their summed nominal size. All twelve round trips used the actual sampling_error observations. At 256 cells the three selected ranks supported 101 or 102 sign slots in addition to 48 whole bits from the constant-weight count. These are individual trials. The fixed short fields are not a guarantee for every 256-cell message. The maximum rank case exercises the end of the combinatorial range even when that rank lies beyond its largest power-of-two prefix.

## FOUR-74 · Deliberately crowded addresses

Run python3 -B address.py with the same dependency. This separate control enumerates masks at m=16 to select a crowded tag. Among 6,859 weight-tag groups, tag 30518 at weight nine has ten candidates. Direct enumeration and the polynomial list matched exactly. At H=0,1,2,3,4 the assignment retains 1,2,4,8,10 respectively. H=5,6 also retain ten. All assigned candidates decoded with all payload signs selected. A short address drops candidates explicitly. It never silently selects an ambiguous word.

At u=2, H=4 and m=16 all 56 fixed-weight ranks had a usable central choice. The best sign-slot counts were 20 for twelve ranks, 21 for nineteen and 22 for twenty-five. The two endpoint sign messages per rank all decoded. These 112 tests and the crowded-tag results are in address.txt. The small on-demand design spends more bits on placement and addresses than the full dictionary in FOUR-70.

## FOUR-75 · Try a single integer

Use python3 -B reader.py with python-flint 0.8.0. The four public fields are m, u, address width and sign payload width. For (16,2,4,20) the encoder accepts all 25-bit integers by FOUR-74. The example encodes 12345678 in 64 cells, reads 32 exact errors and returns the integer. For (64,2,4,96) the example 10**43+116 returns from 256 cells. See reader.txt for both bit strings and all rational observations. A request for 33 sign slots at m=16 is rejected with “No central choice supports this budget”. The decoder expects a valid profile generated under the same fields. The conservative field function implements the asymptotic bound and can reject small m where that bound is too costly.

## FOUR-76 · A third low bit raises the encoded rate above two thirds

Use the opposite-cell decomposition of FOUR-66 on q=4m cells with m a power of two. Retain the difference-track parity tag and the linear sign reader there. On the sum track retain the correlations modulo eight. The resulting number of distinct measurable profiles has asymptotic binary rate at least

    log₂(20/3)/4 = 0.6842413985…

along these lengths. This is an achievable count, with no claim of efficient selection for every length. A separate working finite code below uses 41 bits on 64 cells.

Fix a difference mask T of odd weight w=m−k. The sum track has support z of size m+k in a circle of n=2m. Use lowercase support letters also for their indicator polynomials over the binary field. For a sign assignment x on z consider another obtained by flipping v⊆z. The edges of lag j between v and u=z minus v are the only ones that change their product sign. Equality modulo eight requires their signed sum to vanish modulo four. Thus the number N_j of crossing edges is even, equivalently L_z(v)=0 by FOUR-67. Given this condition, the additional requirement is the binary equation

    Σ_{crossing edges (i,l)} (x_i+x_l) = N_j/2 mod 2,

where x_i=1 denotes a negative sign. Use j=1,…,m−1. The expected number of indistinguishable assignments for a uniform x can therefore be counted exactly by summing 2^(−rank) over consistent flip systems. Complementary flips give identical crossings. Since z is odd we may take v even and double the count.

## FOUR-77 · Two disjoint sets of coordinates determine every flip

Let C be the binary linear space of even v supported on z satisfying L_z(v)=0. Its dimension is d=|z|−r_Z−1 because z itself is an odd kernel vector. Use multiplication in the cyclic binary polynomial ring and write star for reflection. The polynomial z is a unit since x^n−1=(x+1)^n and z has odd weight. The zero syndrome says vz* is symmetric, so v=zc for a symmetric c, necessarily even. For two such c,e, their product has zero coefficients at zero and m: opposite terms cancel and each factor has equal coefficients at zero and m by evenness. Thus the constant term of zz*ce vanishes, by pairing all other indices. This says C is self-orthogonal in the ordinary binary dot product.

Put a generator matrix into systematic form [I B]. Then BBᵀ=I, hence some d columns of B also determine every codeword. Write I₁,I₂ for the two disjoint sets of determining coordinates. Cauchy–Schwarz gives

    Σ_{v in C} 2^(−|v|/2)
      ≤ sqrt(Σ_v 2^(−|v restricted to I₁|) · Σ_v 2^(−|v restricted to I₂|))
      = (3/2)^d.

The use of both coordinate sets avoids a worst-case estimate on the weight of any individual flip.

## FOUR-78 · Rank of the crossing equations and rate calculation

Restrict columns of the crossing equations to the sites v. The rows are precisely the paired translates of u restricted to v. Before restriction these span dimension m−1 since u has odd weight and is a unit. Their space is self-orthogonal by the same constant-term argument. Rows in the restriction kernel form a self-orthogonal space supported on n−|v| positions, so have dimension at most (n−|v|)/2. The crossing rank is therefore at least |v|/2−1.

Combining with FOUR-77, the mean list including global sign is at most 4(3/2)^d. An earlier weaker target of gaining k/4 sign bits follows as a corollary since log₂(3/2)<3/4. For a partition into output lists the mean over inputs is the sum of squared list sizes divided by the number of inputs. Cauchy–Schwarz now gives at least 2^(m+k)/(4(3/2)^d) distinct sum-track outputs.

Take odd w nearest 3m/5. All but a vanishing fraction of endpoint-fixed masks of this weight satisfy g,h=o(m) in the sense of FOUR-69. Indeed repeat its estimates with independent interior probability 3/5, then condition on the specified weight. The exponential tail survives conditioning on an event of order m^(−1/2) by the binomial formula. Equivalently take any fixed positive tolerance on g/m,h/m and then let it decrease. Each tag still costs at most a subexponential factor. Thus r_D≥m−k−o(m) and d≤k+o(m). The two tracks have independent sign choices and the tag identifies the retained mask. Adding the log counts per m gives

    H₂(2/5) + 2 − (2/5)log₂(3/2) = log₂(20/3),

where H₂ is binary entropy. Divide by four for bits per cell. This improves the two-bit linear channel while retaining its parity-tag rule.

## FOUR-79 · Checking the list count

Run python3 -B mod8.py. At m=4 and 8 all 34 odd-weight endpoint masks were tested. For each one the affine-system sum matched the mean list calculated by enumerating every sum-track sign vector and grouping by exact correlation residues. The program also checks self-orthogonality, the two-set inequality and the restriction rank for consistent systems. The columns are m, integer T with low bit at index zero, r_Z, d, weighted sum, mean list and enumerated output count. None means no direct enumeration at that size. At m=32, T=3617319723, there are 43 sum signs, parity rank 31 and d=11. The exact mean list is 2147485729/1073741824, only 2081/1073741824 above the unavoidable two. See mod8.txt.

## FOUR-80 · An encoder that skips ambiguous signs

Fix the first sum sign positive. For each nonzero even flip in C, its affine equations specify an event to avoid. Even flips cover every alternative modulo global sign since exactly one of a pair of complementary flips is even. The equations are invariant under global negation. For a prefix of the sign word, compute a lower bound on unambiguous completions by subtracting the sum of event counts from the number of completions and clipping at zero. Each count is zero for an inconsistent binary system and otherwise two to the number of free variables minus rank. This bound at a parent is at most the sum of the child bounds. Consequently any integer below the root bound can be routed by filling the zero child up to its bound then using the one child. The resulting leaf is unambiguous. Summing skipped left bounds reverses the encoding.

To read, first solve the linear parity syndrome. Enumerate its even kernel changes, normalizing global sign, until the modulo-eight signature matches. The encoder ensures uniqueness. This construction is useful when the union bound is positive. It does not assume disjoint bad events and it can leave valid words unused. Its work grows with 2^d. Run python3 -B skip.py. At m=32 the mask in FOUR-79 has 2,048 even flips including zero and 2,046 consistent nontrivial events. The encoder can address 4,398,042,249,216 sum words. At m=4,8,16,32 the first, middle and last indices were recovered through actual measurements (skip.txt).

## FOUR-81 · Forty-one bits from 64 binary cells

Run python3 -B wider.py then python3 -B joined.py. For each tag in FOUR-70 retain its selected mask and choose the larger sum code between the original linear basis and the skipped-event construction when eligible. In wider.txt all 2,704 eligible odd masks at m=16 improved. The total rises from 103,510,892,544 to **2,845,391,960,064 messages**. This is 41 complete bits. Each count is a guaranteed address range, computed by rank sums. The finite code uses the original book and precomputed offsets, independently of the on-demand approach.

The combined readout used sampling_error to recover indices 0, 1, 2^41−1, the last index of the full range and twenty seed-116 draws. See joined.txt for the input integers, rings and decoded integers. The denominator of the asymptotic result and the finite example refer to physical binary cells. A complete half-profile has half as many rational entries.

## FOUR-82 · Beyond powers of two, with a higher achievable rate

The parity and modulo-eight reader gives the following stronger result along **all** lengths q=4m as m tends to infinity:

    liminf log₂(number of distinct profiles)/(4m) ≥ log₂(4+2√2)/4
                                               ≈ 0.6928883258.

Here each profile consists of the systematic count MSE values at sizes through half the circumference. The argument also supplies a code by choosing one word per distinct profile. It bounds message count, with no assertion that FOUR-81's particular finite encoder reaches this new bound.

When n=2m is not a power of two, the odd set u opposite a proposed even flip v in the sum support z need not be a unit. That breaks the simple rank estimate in FOUR-78. The replacement is to group flips and measure how much they can vary in their own group.

## FOUR-83 · Sizes of symmetric projections

In this section work with binary polynomials modulo x^n−1. Write star for reflection, S for its fixed subspace, and S₀ for the span of the m−1 paired shifts x^j+x^(−j), 1≤j<m. Suppose z is a unit. An even flip v satisfying FOUR-76 has v=zc with c symmetric. The opposite u=z(1+c). Group flips by the pair

    gcd(c,x^n−1), gcd(1+c,x^n−1).

There are 2^o(m) groups by FOUR-69. Because z is a unit one can equivalently compute these two labels from v,u. In one group let E be the binary linear span of all pairwise differences between flips, and e its dimension. Each vector of E is supported on z and equals zt for symmetric t divisible by both labels.

For any symmetric c, let g=gcd(c,x^n−1) have degree h. The space of symmetric multiples of g contains cS₀ with codimension at most three. To see this, any cyclic ideal of dimension r is determined by r consecutive coordinates. Its monic generator of degree n−r has constant one for a nonzero ideal, so the first r coefficients recover its multiplier by a triangular solve. Rotation gives every other window. For symmetric vectors a centered window covering these coordinates uses at most r/2+1 independent entries, allowing one extra position for even r. Apply this both to the ideal generated by c (dimension n−h) and the kernel of multiplication by c (dimension h). The symmetric part of the first has dimension ≤(n−h)/2+1, while cS₀ has dimension ≥m−1−h/2−1. Their difference is at most three. Zero and whole ideals satisfy the same statement.

## FOUR-84 · Rank charged to variation instead of flip size

For each flip in the group, project E onto its v sites and onto its u sites. The ranks sum to at least e because these sites partition z. By FOUR-83 all but at most three dimensions of E belong to uS₀, and the same is true of vS₀. The row space of the crossing equations restricted to v is exactly uS₀ restricted to v. On u it is vS₀ restricted to u. Thus the crossing rank is at least e/2−3. This includes flips for which one multiplier loses many dimensions.

There are at most 2^e members in the group and e≤d, the even flip dimension. Its contribution to the mean count is at most 2^(e/2+3). Summing over groups and allowing the global sign gives mean list ≤2^(d/2+o(m)). Therefore the sum-track output count is at least 2^(m+k−d/2−o(m)). The same estimates work at powers of two. There is no need to decide in advance whether the affine equations are consistent for each flip.

## FOUR-85 · Enough unit masks

Take β=1/(1+√2), and choose w/m tending to 1−β. To ensure z is a unit while retaining the entropy of the masks, use the FOUR-71 outer four bits but reserve a contiguous, freely varying interior of length l=3b+4 rather than paired central choices. Here b=o(m) is the divisor-count exponent from FOUR-71, increased to at least log₂ m. Fix the remaining inner bits at weight nearest (1−β)(m−4−l). For each such setting use inclusion-exclusion over the distinct irreducible factors of x^n−1 to count choices making z a unit. A monic factor product of degree j≤l divides z for exactly a fraction 2^(−j), since the variable block spans every remainder equally (its shift is a unit). At j>l it divides at most one choice by the difference argument of FOUR-71. Thus the true fraction differs from the product of (1−2^(−degree)) over irreducible factors by at most 2^(b−l). The product is at least 2^(−b) since there are at most b distinct factors. In particular we retain at least 2^(mH₂(β)−o(m)) masks. The unit condition forces odd weight since n is even.

Discard those with reciprocal gcd degree greater than εm for fixed ε>0. This removes an exponentially small proportion by the same reciprocal divisor tail as FOUR-69: the larger per-bit probability 1−β is below 1/√2. The total weight window is within o(m) of its mean, so each retained candidate before that discard has independent-model probability 2^(−mH₂(β)+o(m)). Also the gcd of the difference mask with x^n−1 has degree zero: z differs from that mask by the all-ones polynomial, which contains every irreducible factor of x^n−1 for even n. Thus FOUR-68 applies with h=0 and g≤εm.

After tag merging the mask entropy remains H₂(β) per m. Difference signs give (1−β)m−o(m) bits, and the sum-track count gives (1+β/2)m−o(m) by FOUR-84 since d≤βm+o(m), taking ε to zero. The combined rate per m is H₂(β)+2−β/2=log₂(4+2√2). This yields FOUR-82.

## FOUR-86 · Why the new argument is needed

Use Python with python-flint 0.8.0 to run mixedrank.py. It calls the library's binary polynomial gcd for labels. The rest uses exact binary ranks. Endpoint-fixed odd masks with unit sum support were tested at m=5,6,7,9,10,11,12. In mixedrank2.txt the five columns are m, admitted masks, flips, minimum observed crossing rank minus e, and consistent flips violating the earlier power-of-two size bound. The grouped bound passed throughout. The stronger guess that rank always reaches e failed by four at m=11.

For m=9, integer mask 261 and even flip 228594 have consistent crossing rank four, below the earlier prediction five. At m=12, mask 2057 and flip 15722470 give rank five rather than eight. These failures concern extending FOUR-78 beyond its stated domain. The first script mixedrank_v1.py stopped at the first weaker rank per mask without checking consistency (mixedrank.txt). The completed comparison in mixedrank.py tests the augmented rank too.

## FOUR-87 · Addressing messages by counting collisions

An existence bound can serve directly as an address book. Suppose a finite channel has N allowed input words, and P ordered pairs of inputs with equal output (including identical pairs). For each prefix of a readable sequence of output bits, compute N and P restricted to that prefix. Assign the prefix capacity

    B = ceil(N²/P), with B=0 for an empty prefix class.

This is a lower bound on the number of distinct outputs by Cauchy applied to their multiplicities. More importantly the two child capacities always add to at least B. Indeed N and P both add over the children because equal outputs always follow the same branch. Cauchy gives Σ Nᵢ²/Pᵢ ≥ (Σ Nᵢ)²/Σ Pᵢ, and rounding up preserves the inequality. Give the first child its initial range and the second any remainder, always using the first available addresses at each child. At the leaves enumerate distinct outputs in a fixed order, choosing one representative per output. The reader adds skipped left capacities along its path and the final output's position in the leaf. Induction gives a bijection between the used addresses and the chosen outputs.

For the FOUR-82 sum track, fix even sign parity to remove global negation (odd support). Branch on independent rows of the mod 4 sign map. For each even change v in its kernel, append the parity and current prefix equations to FOUR-76's affine collision equations. The number of solutions is zero or a power of two by elimination. Sum over v to get P. At the leaf there are only 2^d candidate signs. A triangular basis recovers one solution, after which adding the kernel enumerates all of them. Thus the sum track achieves the FOUR-84 counting bound in 2^d poly(m) time per address, with the same space bound, without a dictionary of all sum words. This cost concerns one given mask. Choosing a global family of masks is a separate outer step.

## FOUR-88 · Integer multiplicities recover extra addresses

For every positive integer a and positive output multiplicity t, (t−a)(t−a−1)≥0. Summing gives the stronger capacity

    ceil( max over a≥1 of ((2a+1)N−P)/(a(a+1)) ).

The maximizing a is floor(P/N) by comparison of adjacent fractions. At that a the excess before rounding over N²/P is N(P/N−a)(a+1−P/N)/(a(a+1)(P/N)). The branch rule survives since each fixed-a expression adds over children and maximizing independently can only help. This upgrade uses the same pair counts.

## FOUR-89 · Finite routing demonstration

Run python3 -B branch.py and python3 -B discrete.py offline. The columns below concern only the sum track at fixed difference mask T. Exact totals enumerate distinct residues modulo eight at lags 1 through m−1.

| m | T | FOUR-80 Skip | Cauchy | Integer | Exact |
|---:|---:|---:|---:|---:|---:|
|4|11|12|13|14|14|
|8|131|1600|2546|2848|3144|
|9|261|7360|10565|11872|12456|
|12|2057|614400|741535|831488| |
|16|54823|4157440|4157762|4175872| |
|32|3617319723|4398042249216|4398042249221| | |

In branch.txt and discrete.txt each header gives m, T, kernel size, consistent event count, Skip and new capacity. Pairs below it give address and negative-sign mask. Each implementation passed the first, middle and last addresses via the full SAMcalc sampling_error profile and exact inversion on every row it reports. Direct residue round trips also covered every assigned address through m=9 for Cauchy and m=8 for integer routing. Empty table cells were not measured. Python supplies the binary affine counts and branch routing absent from the native menu.

## FOUR-90 · A fixed reference sign opens the even supports

Odd support was used to choose a unique sign orientation by even parity. For any nonempty support z we can instead set the first active sign positive. Each global negation pair has exactly one such orientation. The extra row in the kernel computation now selects the first sign, replacing the parity equation. Since global negation is invisible, the rank of the observation on this slice remains the original rank. Each surviving flip leaves the reference untouched. The crossing derivation counts edges at each lag, and evenness of that edge count follows from the mod 4 kernel condition alone. Consequently FOUR-87 and FOUR-88 apply with arbitrary support weight. No mixed-length size estimate is invoked in this algorithm.

## FOUR-91 · Forty-two bits from 64 cells

Keep the parity-tag table and difference-sign reader of FOUR-81. In each row replace the sum-track size by the integer capacity of FOUR-88, multiplying by the number of difference addresses. Prefix sums give the offsets for writing and reading. With only odd supports upgraded, routed.py gives 2,864,861,694,976 addresses. With every row upgraded, fullroute.py and anchored.py give **5,637,206,482,148 addresses**, exceeding 2^42. Run python3 -B routed.py and python3 -B fullroute.py. In routed.txt and fullroute.txt the first line contains m, total and whole bits. Each has 24 successful SAMcalc round trips, including the first two and last addresses and 20 pseudorandom addresses with seed 116. The fixed test at 2^41−1 is inherited from joined.py. Counting supplies the full guarantee. The sampled checks exercise the implementation.

## FOUR-92 · Routing by the full difference track

The same parity tag can conceal several distinct difference correlations. In exacttrack.py, group endpoint masks by parity tag and regenerate one such group when an address is requested. Within a group enumerate signs on every difference mask, fixing the first positive. Sort masks by decreasing sum-track capacity. For each **exact** difference correlation vector retain the first representative, with an address interval of its sum-track capacity. Reversing the mask preserves its set of difference outputs by reversing signs in position order. The complementary sum supports are also reflections, with identical ordered collision counts. Thus one orientation per mask suffices. A parity tag is a function of the exact vector, so different groups are disjoint. The exact vector identifies the interval and the anchored sum reader gives the position within it. The implementation packs each difference coefficient after adding m into one byte for m≤127.

This trades enumeration of difference signs during setup for recovering extra addresses. It stores offsets for all parity groups but needs only one group's exact vectors at a time. At m=4 and 8 the exact vector counts are 12 and 746 respectively, yielding 132 and 443156 addresses.

At m=16 there are 5486 parity groups and 4772412 exact vectors. They carry 8587823837270 addresses, still short of 2^43. Run python3 -B exacttrack.py. In exacttrack.txt each header contains m, groups, vector count, address count, whole bits. Each of the 24 subsequent rows per length records an address, written word and address recovered through SAMcalc. All 72 matched.

## FOUR-93 · Encoding the extent of the difference pattern

A difference mask anchored at site zero with last active site h<m gives correlation ±1 at lag h and zero thereafter, up through m−1. Consequently its extent h is itself visible in the parity tag. Changing the lower mask limit in exacttrack.py lets the two extents m−1 and m−2 coexist. Reflection for the shorter extent is about h/2 and still preserves both tracks' capacities. This is a disjoint union, so the numbers of addresses add. In lengths.py the sum-track ring retains length 2m throughout. At m=4,8 there are 174 and 646210 addresses. For the latter this raises whole bits from 18 to 19.

At 64 cells the same rule gives **12,839,527,043,223 addresses**, enough for 43 complete bits. The table has 8296 parity groups and 6361631 exact vectors. Run python3 -B lengths.py to reproduce lengths.txt, with the same columns as FOUR-92. All 72 SAMcalc round trips matched across the three lengths, including the address 2^43−1 on 64 cells. For a shorter demonstration change the tuple (4,8,16) in a copy to (4,8). The 64-cell calculation enumerates millions of sign assignments during table construction.

## FOUR-94 · Forty-five bits with unrestricted disagreements

The first-half constraint on T in FOUR-66 made ordinary polynomial counting possible. Removing it gives a larger finite code with a simpler linear sign reader. Pair all 64 sites with their antipodes as before. Use the **pair** consisting of D's weight (the lag-zero D correlation) and the 15 parity bits of its negacyclic correlations as the mask label. Fix one mask for each retained label.

For lag j write a for the count of pairs of occupied T sites distance j apart without wrapping, c for the cyclic count and w for the mask weight. The all-positive reference for D is now 2a−c since the c−a wrap pairs carry minus signs. For Z it is 32−2w+c by inclusion-exclusion. Modulo two the D reference is just c. The sign calculation in FOUR-67 is unchanged since after dividing by two both orientations contribute the same bit. Thus a label with ranks r_D and r_Z gives exactly 2^(r_D+r_Z) addresses by writing only the independent sign columns. Different labels are automatically disjoint.

A deterministic sample of four million 32-bit masks (C++ mt19937 seed 116) retained the largest observed rank sum per label, first on ties, omitting rank zero. The 259388 retained labels give **41,922,014,045,704 addresses**, enough for 45 bits. This lower bound needs only the retained rows. It does not assume that the search found every label or the optimal rank for a label.

Offline reproduction with C++17 and Python 3:

    g++ -O3 -std=c++17 ring.cpp -o ring
    ./ring > ring.txt
    python3 -B unrestricted.py > unrestricted.txt

The first two commands can be skipped with the retained table. Each ring.txt row gives weight, parity label as a low-lag-first integer, mask and rank sum. Python independently checks every weight, parity label, uniqueness and rank sum by elimination from the opposite pivot end. It then uses SAMcalc sampling_error and exact inversion on 0, 1, 2^45−1, the last address and 100 seeded draws. All 104 matched. The first line of unrestricted.txt gives labels, addresses and whole bits. Remaining lines contain input address, binary ring and recovered address. The native menu has no masked binary rank search. C++ supplies that search and Python supplies binary elimination and routing.

## FOUR-95 · Counting the possible labels by their first nonzero coefficient

For q=4m with m a power of two at least two, take the binary ring modulo x^(2m)−1=(x+1)^(2m). Let star invert x, let y=x+x^(−1), and write a for the mask. Its norm aa* records exactly the parity label together with weight parity. Indeed the central lag m contributes zero by pairing. The powers 1,y,…,y^(m−1) give a basis for constants and paired shifts, by their triangular expansion in lags. In particular y^m=0 and y=(x+1)²/x.

Let k be the multiplicity of x+1 in a, capped at m. For k<m write a=(x+1)^k b. Then aa*=y^k bb*. The constant coefficient of bb* in y is one by evaluation at x=1. Its linear coefficient vanishes. To see this, sum positive-lag coefficients at odd distances. Every unordered pair of occupied sites of opposite parity contributes once since m is even. The product of the two parity populations is even because b has odd weight. In the y basis this sum extracts the linear coefficient: even powers have only even lags and odd powers j<m have 2^(j−1) positive-lag terms counting multiplicities. Thus the first nonzero coefficient is at k and the next, when present, vanishes. There are at most 2^max(0,m−k−2) labels for this k. For k=m there is just the zero norm. Odd weights require k=0 and even weights require k≥1.

The balanced weight w=16 in ring.txt already realizes every permitted label for m=16 at k=1 through 16. In order the counts are 8192,4096,2048,1024,512,256,128,64,32,16,8,4,2,1,1,1. This is a finite saturation result for the label count.

## FOUR-96 · A ceiling less than one bit away

The rows of the unrestricted sign map before support restriction span a times the paired shifts, equivalently ay through ay^(m−1). For uncapped multiplicity K, nonzero rows in this latter basis have distinct multiplicities K+2j<2m and are independent. Hence the rank is max(0,m−1−floor(K/2)). Replacing K by k gives an upper bound r. The complement mask has the same paired rows because the all-ones polynomial annihilates paired shifts. Each support also loses one sign by global negation when nonempty. Define

    C(w,k)=min(r,max(0,w−1))+min(r,max(0,2m−w−1)).

For one mask per weight and parity label and reading signs only through the two mod 4 correlations, each label carries at most 2^C(w,k) messages. The middle cyclic lag of Z, if used, adds nothing modulo four since each product is doubled. Sum this bound times the FOUR-95 label count over allowed k for each w from 0 through 2m. This even allows impossible weight and label combinations.

At m=16 the upper bound is **42,372,920,336,128**. FOUR-94 attains 41,922,014,045,704, so **45 is the exact maximum number of whole bits for this design**. The precise maximum number of addresses and the capacity with more sign information remain open. Run python3 -B ceiling.py with ring.txt. In ceiling.txt each line gives m, upper count and whole bits for m=2,4,8,16,32,64 followed by the balanced label histogram. Every retained row passed the coefficient and rank tests.

## FOUR-97 · Why the middle lag adds less than a bit

For an arbitrary nonempty sum support z on 2m sites, the lag m correlation counts each antipodal edge twice. Subtract the observation from its all-positive reference and divide by **four** before reducing modulo two. This recovers the sign bit sum on sites whose opposite also belongs to z. Its row is B_i=z_i z_(i+m). Sum the ordinary m−1 sign rows of FOUR-67. Every site except i and its opposite occurs once in that neighbor sum. Thus over the binary field

    Σ rows = B + (|z|+1) z.

At odd weight the middle bit is redundant. At even weight the additional bit is exactly equivalent, given the other rows, to the parity of all negative signs. It increases rank iff some kernel vector has odd weight. This is an extra mod 8 observation, beyond FOUR-96's design.

## FOUR-98 · Middle-lag comparison

Compile with g++ -O3 middle.cpp -o middle and run ./middle > middle.txt followed by python3 -B compare.py with ring.txt available. On the same four million candidate stream as FOUR-94, reselecting by augmented rank adds one dimension at 23984 of the 259388 labels, all even weights. The total reaches 43821975963152 addresses, still 45 whole bits. This is a rank count. The end-to-end reader in unrestricted.py uses the earlier table. In compare.txt the first line gives gains by difference weight, the second the number of improved labels and new address count. The script also checks the row identity on all retained augmented masks.

## FOUR-99 · Sharing a label gives a 46th bit

FOUR-96 assumes one mask per label. Relax that assumption while keeping exactly the same lag-zero weight and mod 4 observations. For every small mask t of weight w<16 with full rank 15 on its complement, consider both choices of difference mask t and complement of t. They share the cyclic parity bits but have distinguishable difference weights w and 32−w. In either case the smaller track can report a set of 15-bit strings, the second bits of its correlations. These strings form the affine space obtained by adding its all-positive reference bits to the image of its sign map. Use the signed reference for D and the cyclic one for Z.

For each label form the **union** of these spaces, retaining the first mask that reaches each string. The smaller track now selects both a mask and a sign reading. For that mask the larger track still carries 15 independent bits by full rank. To write, index the sorted union and solve the two binary systems. To read, recover the label and the smaller track string, look up the assigned mask, then subtract its reference on the larger track. A union of size U thus contributes exactly U·32768 addresses. This route needs only the union of the requested label during reading.

Offline reproduction with the retained union.txt needs python3 -B multiplex.py. To regenerate the table run

    g++ -O3 -march=native union.cpp -o union
    ./union > union.txt

The generator folds eight million mt19937 draws with seed 116 to smaller supports, retaining odd weights 7 through 15 and up to 64 eligible candidates per label. It discards candidates that add no new point in either orientation. Table columns give w, parity tag, two union sizes (D small then Z small) and retained small masks in order. The first compile encountered the C++ name conflict with std::rank. Explicit ::rank resolved it before generation.

The 145310 oriented labels give **89,153,530,888,192 addresses**. In multiplex.txt the header gives label count, address count and whole bits. All 64 following addresses matched through sampling_error and exact profile inversion, including 2^46−1 and the last address. Python reconstructs the requested unions with a separate column basis and checks their sizes. C++ supplies the full enumeration of affine unions, absent from the native menu.

## FOUR-100 · Forty-seven bits in the same readings

Use the FOUR-99 union algorithm for weights 9 through 15 inclusive with up to 192 eligible candidates per label from 32 million draws. Add balanced rows of rank 30 from FOUR-94. Both sign maps in a balanced row have full rank, so a single mask gives the entire 15-bit union on D and all 15 remaining bits on Z. Weight 16 keeps these rows disjoint from the rest.

The combined 187334 oriented labels give **154,876,161,490,944 addresses**, enough for 47 whole bits. The extra two bits over FOUR-94 come entirely from using the mask choices inside a label. The combined reader still keeps just weight and two mod 4 tracks after reconstructing correlations.

Run python3 -B combined.py with expanded.txt and ring.txt. To recreate the first table run g++ -O3 -march=native expanded.cpp -o expanded then ./expanded > expanded.txt. The second is from FOUR-94. File formats follow FOUR-99. In combined.txt all 64 sampled addresses matched after the SAMcalc round trip, including 0, 1, 2^47−1 and the last address. The 60 other addresses use Python Random seed 116. The table method leaves open how to approach this rate with substantially less storage.

## FOUR-101 · Reconstructing the table one label at a time

The two text tables for FOUR-100 occupy 53,625,072 bytes. Store only weight, parity tag and union sizes in little-endian records of seven bytes, then compress with Python lzma. The result sizes.xz occupies 249256 bytes. Regenerate the candidate masks for just the requested label with the same mt19937 stream. This works because skipped candidates added no new point and could never become the first representative of a point. For balanced weight the first rank-30 candidate is the original choice.

To filter inexpensively, fold the 32-bit support to 16 bits by XOR of halves. Reduction modulo x^16−1 respects multiplication and inversion of x. Consequently the folded parity correlation at j=1,…,7 equals original parity at j XOR that at 16−j. Complementing a mask preserves the fold. Tabulate these seven bits for the 65536 folded masks and reject mismatches before computing full labels. Replay still scans up to 32 million draws per new label. A one-label cache lets the demonstration reuse its last result.

Run python3 -B pack.py to regenerate sizes.xz if needed. Compile g++ -O3 -march=native replay.cpp -o replay and run python3 -B compact.py > compact.txt. The command cmp combined.txt compact.txt returned success. The 64 sampled words and addresses were identical.

## FOUR-102 · How few bits can specify capacity?

For b=1 through 5 use l=2^b−1 and round each union size N down to floor(32768 floor(Nl/32768)/l). The address totals in thresholds.txt show that two bits fall short of 47 message bits, and three suffice. A better one-bit rule exploits the weight. Let M be the smaller of the two orientation sizes, or just the single size for weight 16. Choose an integer threshold T separately per weight maximizing

    T × number of labels with M ≥ T.

Between observed sizes the count is constant, so a descending sweep over observed sizes suffices. Ties favor larger T. Store only the admission flag and the weight's threshold. This minimizes no general description length, but maximizes addresses for this shared threshold rule. At each admitted label take the first T points of the sorted union for each available orientation.

## FOUR-103 · A 5660-byte table for 47 bits

At weights 9 through 16 the thresholds are 2814, 11698, 24808, 32198, 32360, 32768, 32768, 32768. The 172140 oriented labels now carry 141241006555136 addresses, above 2^47. Each weight takes two threshold bytes and a 4096-byte flag vector before compression. The retained flags.xz is **5660 bytes**. This is the size of the stored data table only. The code, decompressed index, runtime memory and replay computation are separate. The reduced table assigns different words to addresses.

With flags.xz present the offline demonstration needs only

    g++ -O3 -march=native replay.cpp -o replay
    python3 -B tiny.py

tiny.txt records the header and 64 successful SAMcalc round trips in the format of FOUR-99. To regenerate the table from sizes.xz run python3 -B thresholds.py and python3 -B tiny_pack.py. The first reports uniform rounding totals, then weight, group count and (maximized product, threshold), then total addresses. The second uses these thresholds to build flags.xz.

## FOUR-104 · Every permitted coefficient pattern occurs

FOUR-95 gives necessary label conditions. They are sufficient when the exact weight is free apart from parity. For binary cyclic length 2m with m a power of two ≥2, every unit norm

    1 + Σ_{j=2}^{m−1} a_j y^j

occurs and has exactly 2^(m+1) preimages. Here y=x+x^(−1). At m=2 the sole unit norm is 1. For the induction fold modulo x^m+1 to length m, where y^(m/2)=0. Choose a folded preimage f of the lower coefficients. Write U=1+x^m in the full ring. Every lift is f+Uh, with h of length m. Since U*=U and U²=0, the norm varies by

    U(fh*+hf*).

Inside parentheses arithmetic can be folded. Since f is a unit there, putting h=fc shows the range inside parentheses is ff* times the span of paired shifts. It has dimension m/2−1. The paired shifts span y through y^(m/2−1) in the folded ring. Also U=x^(m/2)y^(m/2). Thus all variations have zero coefficient at y^(m/2) and span the entire space of higher coefficients by dimension. To toggle the missing coefficient multiply a lift by 1+y^(m/4). Its norm factor 1+y^(m/2) toggles exactly that first missing bit while preserving lower ones. The new fold remains a preimage of the lower norm, so linear variation finishes the lift. Finally the norm is a homomorphism on the unit group, so the 2^(2m−1) odd masks distribute equally over 2^(m−2) labels.

Multiplication by (1+x)^k gives every permitted norm of leading degree k<m by multiplying the norm by y^k. For 0≤k≤m−2 the count per such norm remains 2^(m+1). There are 2^k possible unit norm completions and each resulting mask has 2^k unit preimages under this multiplication. At k=m−1 all 2^m masks of that valuation have the same norm. At k=m the capped class has 2^m masks, all of zero norm. Requiring a specified weight can still rule out labels.

## FOUR-105 · Generating a label directly

For the 64-cell application enumerate 16-bit folds f, keeping one per rotation and reflection. Every lift of a rotated or reflected fold has a corresponding rotated or reflected lift of the representative. Ordinary cyclic signed correlations are invariant under these operations. For negacyclic ones transport the signs on the antiperiodic extension, which absorbs the sign change at wrap. Thus the whole affine reading sets and both ranks are preserved. Use the folded parity and weight parity to select folds, then solve the 15 linear coefficient equations for h from FOUR-104 using binary elimination. The square-zero argument applies even to nonunits. Enumerate the solution space, check exact weight and full complementary rank and discard one of two half-swapped masks by ordering their halves.

The search considers w=9 through 16. The XOR of parity bits at odd distances is zero for odd weight. For even weight it must be one for full complementary rank. Indeed zero would mean both even- and odd-site populations are even, so the mask polynomial and its derivative vanish at 1. This gives multiplicity at least two and rules out full rank by FOUR-96. For w=16 use D as the designated smaller track. The resulting enumeration exhausts the FOUR-99 full-complement-rank rule on this weight range, modulo the stated symmetries. It does not require generating the seeded stream.

## FOUR-106 · A 4388-byte direct reader

Use the following offline commands. The last line alone after compilation suffices with the retained direct.xz.

    g++ -O3 -march=native lift.cpp -o lift
    ./lift > lift.txt
    python3 -B lift_stats.py > lift_stats.txt
    python3 -B direct.py > direct.txt

Each lift.txt row gives small weight, parity label, union sizes for D and Z as small track, candidate count after symmetry filters and count retained by the union algorithm. With two numerical arguments w and tag, lift returns only the retained masks for that group. The expanded rule gives 162634676436992 addresses. At weights 14 and 16 all 8192 labels each attain the full 32768-point union in the orientations used. Weight 12 has minimum shared size 32690. The shared-threshold rule of FOUR-102 gives 148211251544064 addresses with 172144 oriented labels and 4388 bytes of compressed table data. lift_stats.txt gives weight, label count, minimum size, number of full shared unions, then (best product, threshold), followed by both total address counts. direct.txt contains all 64 successful SAMcalc round trips including 2^47−1 and the final address. This direct reader uses a new address ordering.

## FOUR-107 · The low seven bits can be completed freely

Let k be the 15-bit parity label, with lag one in the least significant bit. Write f=fold(k), the seven bits of FOUR-101, and h=k shifted right seven. Then

    k = (h << 7) | (f XOR fold(h << 7)).

This gives all 256 labels per fold exactly once. For odd weight require even parity on k masked by hexadecimal 5555. For even weight require odd parity there and even parity on k masked by hexadecimal 2222. These conditions depend only on f since j and 16−j contribute alike and lag eight contributes to neither. The second mask extracts the coefficient of y² in FOUR-95. Indeed the paired lag polynomials P_j=x^j+x^(−j) have only powers of the same parity as j, and P_(2r)=P_r² has quadratic coefficient one exactly when r is odd. Thus these tests are precisely the permitted leading-degree zero or one conditions.

Multiplying indices by an odd unit modulo 32 permutes distances up to sign. It preserves cyclic sign correlations up to that permutation. On the negacyclic track use multiplication by the same odd unit modulo 64 on the antiperiodic extension. This induces a signed permutation of correlation lags, so the sizes of the reading sets are unchanged. In rule.py the checks for multipliers 3 and 5 passed for every stored shared size. In folded.py group(f) selects the least folded label after multiplying by 1,3,5,7 modulo 16 with distances reflected back to 1 through 7. The minima of shared sizes in these groups give 144626950340608 addresses (folded.txt).

## FOUR-108 · A 47-bit reader without a stored mask table

Use this shorter rule, checked against every pair of weight 9 through 16 and label 0 through 32767. Missing rows count as zero. Apply FOUR-107's tests first. At odd weight also reject folds with no set bit among lags 1,3,5,7. Let g=group(f). The width is the number of sorted small-track strings used per label.

| Small weight | Width |
|---|---|
|9|2500|
|10|10800 for g in {1,21}, otherwise 16600|
|11|25200 for g in {52,54,60,87,93,95}, otherwise 27500|
|12|32690|
|13 or 15|28672 for g in {87,93}, otherwise 32752|
|14 or 16|32768|

These are finite construction choices. The certificate is the full comparison in simple.py against lift.txt. For each admitted weight, fold and orientation take a block of width times 2^23 addresses. Eight bits choose h freely, the local width indexes the small-track reading and the last 15 bits select the larger-track sign syndrome. Recover the full label from h and f, then run the direct lift for only that label. For balanced weight use only D as the small track. This leaves 672 blocks generated by the rule and **140,965,322,948,608 addresses**. No data table is needed to run the reader. The width constants and local enumeration are built into the algorithm.

Run g++ -O3 -march=native lift.cpp -o lift and python3 -B formula.py. The header of formula.txt gives block count, address count and whole bits. All 64 sampled addresses matched via SAMcalc. For the finite certificate run python3 -B rule.py, python3 -B folded.py and python3 -B simple.py with lift.txt. The latter reports per-weight sums before orientation and larger-sign factors, then total addresses. The formula reader changes the address assignment again.

## FOUR-109 · One full rank determines the other

Take any even track length 2m. Write a for the support indicator, T for its sites, w for its weight and Z for the complementary sites. Let W be the binary span of the m−1 paired shifts of a, r its rank, A and B its ranks on T and Z respectively. These last two are the sign ranks. If r=m−1 and **either m is even or w is odd**, then

    A−B = w−m.

In particular a successful large-track rank test B=m−1 in FOUR-105 automatically gives A=w−1. Every small support sign can be used except for global reversal. At balanced weight the two ranks coincide. This explains the availability of the full 32768 small readings for a single qualifying balanced mask.

Here is a dimension argument. W is self-orthogonal. Dotting two paired shifts gives four autocorrelation terms that cancel in equal pairs. The support indicators of both T and Z also annihilate W by symmetry and even row weights. In the nondegenerate quotient W⊥/W of dimension 2(m−r), take the images of the vectors of W⊥ supported separately on T and Z. They are mutually orthogonal. The first image has dimension

    w−A−(r−B) = m−r−e,   e=A−B−w+m,

by subtracting W's subspace supported on T. The second has dimension m−r+e, so they are exact orthogonal complements. In general |e|≤m−r.

Every paired row has even population separately on even and odd sites. At odd w each of the two support indicators therefore lies outside W. At even m and even w, if both parity counts on T were even, summing the rows with odd lag would give zero since these shifts cover all odd displacements exactly once. This contradicts full rank. Thus both counts are odd, as are the two counts on Z. Again neither indicator belongs to W. Both quotient images are consequently nonzero and, at full rank, each has dimension one. This gives the formula.

## FOUR-110 · The one-bit exception

At odd m, even w and r=m−1, exactly one of T and Z has even counts on both parity classes. Call it U, and write s=1 for U=T or −1 for U=Z. Then e=s if the indicator of the even sites restricted to U lies in W restricted to U. Otherwise e=0.

Indeed the full even-site and odd-site indicators lie in W⊥ and have identity Gram matrix since m is odd. Their classes give a basis in the two-dimensional quotient. The indicator opposite U has coordinates (1,1), so the image supported on U lies on the line spanned by (1,1). It vanishes precisely when every vector supported on U annihilating W has even population on even sites. This is exactly the stated row membership test. The dimension formulas give e.

The smallest exception for m≥2 is m=3, mask 5 (sites 0 and 2), e=1. Removing full rank also matters at m=4, mask 5, where r=2 and e=1. Run python3 -B balance.py and python3 -B paritylaw.py. The first reports m, sample count, then pairs (rank deficit,e) with counts and first examples for deficits zero and one. It covers all nonempty proper masks for m=2 through 9 and 10000 seeded draws each at 16,32,64. The second checks the bound and both full-rank formulas exhaustively at m=2 through 9 and reports exceptional-regime counts by (s,prediction). In particular the m=9 counts for e=±1 are 28476 each.

## FOUR-111 · A rank guarantee when doubling the ring

Suppose m is a power of two at least four. Fold the length 2m mask a to f of length m, of weight s and multiplicity exactly one at x+1. Thus s is positive and even. Sites of f indicate single occupations of antipodal pairs in a. Partition the remaining m−s positions into equally many doubles D and empties E, so a has weight m. Write F for the code spanned by f and all its paired shifts.

**Criterion.** If D and E are each independent column sets of a generator of F, then the two lifted sign ranks are at least m−s/2 for every choice of the single orientations. Independence of both is necessary for rank m−1.

Indeed F is self-dual. Paired rows are self-orthogonal as in FOUR-109, have rank m/2−1 by FOUR-96, and f is orthogonal to them and itself, with odd counts on each parity class, so adds one dimension. The analogous lifted code G generated by a and its paired shifts is self-dual of dimension m. Folding maps G onto F. Its kernel consists of duplicates (v,v) for v in F: duplicates of every fold occur by adding the half-turn of a codeword to itself, and the dimensions agree. For this last step one needs half-turn invariance. The multiplier x^m is symmetric, and ax^m belongs to G because it annihilates every paired row by reflection about lag m and annihilates a by pairing. The same holds for the half-turned paired rows, which are again paired rows.

Restrict G to occupied sites. Their rank is exactly the sign rank because the paired rows already contain the all-ones vector (sum of all odd paired shifts), whose restriction coincides with a. Summing the two coordinates at each double shows that the image projects onto F restricted to D. Its kernel contains the restriction of the duplicates, of rank m/2 since independence on E excludes any nonzero F-word supported there by self-duality. Adding |D| gives m−s/2. The complementary rank agrees by FOUR-109. Conversely dependence on E supplies a nonzero duplicate vanishing on occupied sites, independent of the complementary mask which also vanishes there and has nonzero fold. Thus full rank fails. Exchange D and E for the other case.

Such partitions always exist. Take any column basis of F. Its complement is also a basis by self-duality. Delete the singles from both bases. While sizes differ move a column from the larger independent set outside the smaller span into the smaller set. Such a column exists by dimension, and total size is even.

## FOUR-112 · Many full-rank lifts can give just two labels

For f=3 (occupied sites 0,1), F consists precisely of vectors constant on reflection pairs i,1−i modulo m. The generators are invariant and the dimensions agree. Thus full rank on both tracks occurs exactly when each reflection pair other than {0,1} has one double and one empty. There are 2^(m/2+1) such masks after the two singles are oriented. Yet there are just two parity labels. Switching a double and empty within a pair changes the lift by U times an F-word, with U as in FOUR-104. The norm variation vanishes because the word is orthogonal to all paired shifts of f. Flipping both singles likewise has no effect, whereas flipping one gives nonzero change U(x+x^(−1)) by direct multiplication. Hence the two labels are equally frequent.

Run python3 -B double.py. In double.txt the first six rows give m, double mask and three ranks for one explicit partition (doubles 2 through m/2) at powers of two through 128. The final three rows exhaust all balanced lifts of f=3 at m=4,8,16, giving occupied-rank histograms and distinct full-rank label counts. The respective full-rank counts 8,32,512 all gave two labels. This explains why finding many full-rank masks alone can leave the number of usable messages almost unchanged.

## FOUR-113 · A smaller matrix decides the exact rank

Keep FOUR-111's hypotheses, even when the sets of doubles D and empties E are dependent. Write h for the indicator of the single sites oriented into the upper half. Let U and V be the subspaces of F vanishing on D and E respectively. Write u₀ and v₀ for their dimensions. For u in U choose any word in G folding to u and call its lower half L(u). Define a binary pairing

    B(u,v) = v · (L(u) + h ⊙ u),  v in V,

where ⊙ denotes entrywise multiplication. The choice is immaterial because other lifts add a duplicate of an F-word and F is self-dual. The pairing is bilinear. Its left radical contains f since the complementary mask folds to f and vanishes on occupied sites. Its right radical contains f since its evaluation sums the single occupied positions of the lifted word, equivalent to dotting with a because doubles contribute zero for u in U. So compute on U/⟨f⟩ and V/⟨f⟩.

The exact sign rank on either track is

    m − u₀ − v₀ + s/2 + rank B.

Indeed, to vanish on occupied sites a lift must first have fold in U. Then its lower half plus h ⊙ u must be cancellable on the complement of E by an F-word. Orthogonality to V is necessary and sufficient by duality of projection and restriction to supported words. Thus eligible folds have dimension u₀−rank B. For each such fold the freedom in the duplicate is the dimension of F-words supported on E, equal to |E|−rank(F projected on E)=v₀−s/2. Subtract their sum from m.

When D and E are independent this makes the full-rank test a determinant of order s/2−1. Each entry is affine in h. To see this choose fixed symmetric multiplier polynomials for a basis of F (identity and paired shifts), and apply them to a instead of f. This gives lifts linear in a, which is affine in h. In pairing.py elimination first retains f in both bases, then drops the zero row and column. Run python3 -B pairing.py for all balanced lifts with multiplicity-one folds at m=4 and 8. In pairing.txt the keys give s, independence flag and histogram of direct ranks across orientations. Values count fold and double-set choices. Every predicted rank matched. At m=8 and s=4, 128 choices attain rank seven in eight orientations each, while 64 attain it in all sixteen.

## FOUR-114 · No isolated success

For independent D,E let d=s/2−1. Either every orientation fails or at least 2^(s−d)=2^(s/2+1) orientations give full rank. The determinant over the binary field is a multilinear Boolean function of degree at most d after replacing powers of each variable by that variable. A nonzero such function has the stated minimum weight. For a constant this follows directly. Otherwise take the difference between its two slices in a variable it depends on. This difference is nonzero of degree at most d−1 and each one in the difference forces a one in at least one slice. Induct on the number of variables. FOUR-113's eight successful orientations at s=4 attain this lower bound. On a fixed partition, uniform independent trials therefore take at most 2^d attempts in expectation whenever a successful orientation exists.

## FOUR-115 · When every orientation fails

At m=16, f=25096, D=32979 in bitmask notation, the independent-column test passes yet the residual one-by-one matrix is zero for all sixteen orientations. Each track has rank 14. Thus independence does not suffice beyond the two-single case. At m=32, f=1209145601, D=2468430878, the three-by-three matrices take 32 values. Their combined row span has dimension two, giving a common right null vector, while the columns span three dimensions.

Run python3 -B orient.py then python3 -B obstruct.py. The first uses seed 116 and 500 candidate partitions per (m,s) in {16,32} × {4,6,8,10}, filtering to independent sets after sampling a multiplicity-one fold. It evaluates the affine matrices in Gray order. Numeric lines give m,s, retained count, distinct success counts, minimum, maximum and number with no successes. Zero lines record the first failed partition in each applicable cell, its matrices at zero and unit orientations, and checks against direct ranks at every orientation of that partition. The second script computes combined row and column ranks for these five witnesses. All five have a common null vector on at least one side. FOUR-116 asks whether this explains every failed partition. See FOUR-117 for the counterexample.

## FOUR-117 · Failure without a common null vector

FOUR-116 has a negative answer. At m=16 take folded mask 9036 and double mask 3233. The six singles in increasing site order are 2,3,6,8,9,13. Denote their upper-half choices by b₁ through b₆. In the bases of pairing.py the residual matrix is

    [ x  1+y ]    x = b₂+b₅
    [ y   0  ]    y = b₁+b₂+b₄+b₅

with binary addition. Both x and y vary freely. The first row alone spans the row space across choices, and the columns also span the full plane. But the determinant y(1+y) is zero for every bit y. Every matrix has rank one. All 64 orientations have track rank 14, one below full rank. The leading coefficient data appear in vanish.txt as base and six XOR increments, rows packed with the first entry least significant. This is minimal in number of singles for a failed independent partition without a shared null vector: zero-dimensional matrices are invertible and singular scalar families vanish identically.

## FOUR-118 · All such two-dimensional failures

In a nonempty binary affine family of singular two-by-two matrices with no common left or right null vector, find two rank-one members sharing neither column line nor row line. Such a pair exists: if every pair shares one line, choose two with distinct column lines. They share a row line, and any matrix with a different row line would have to share both column lines. Zero matrices impose no constraint.

Change bases on both sides so the pair becomes the two diagonal coordinate projectors. Their sum is the identity, a translation preserving the family. For any member C both C and C+I are singular, so trace C is one. Its diagonal entries are complementary bits and its off-diagonal product must vanish. The projected affine family of off-diagonal pairs contains zero and avoids (1,1), so it is zero or a coordinate line. Translation by I supplies both choices of diagonal for every off-diagonal pair. Up to exchanging coordinates the family is therefore exactly the two projectors or the four matrices obtained by allowing one extra off-diagonal bit. Swapping columns gives the form in FOUR-117 with x fixed to zero or free. This classifies all failures without common null vectors at s=6 under FOUR-113's independence hypothesis.

## FOUR-119 · Formal and binary determinants

Run python3 -B uncommon.py then python3 -B vanish.py. The search uses seed 116, at most 20000 draws per (m,s), stopping each cell at the first independent partition having only singular matrices but full combined row and column spans. It builds the affine image incrementally and stops testing a partition at any invertible matrix. In uncommon.txt witness lines give zero-based attempt, m,s,f,D, distinct matrices and the exhaustive direct check from pairing.py. Summary lines give m,s, attempts and counts of failed independent partitions by the two span dimensions. Witnesses were found for (16,6), (32,6), (16,8), (32,8), (32,10). At (64,8) all 24 failures encountered had a common null vector.

In vanish.txt the columns give m,f,D, matrix size, number of distinct monomials after ordinary binary coefficient cancellation, number after also imposing b²=b, and up to five terms as tuples of variable indices. In order the formal counts were 8,8,36,52,24. All five reduced counts were zero. Checking a formal determinant for nonvanishing alone would therefore misclassify all five. The reduced polynomial gives an exact decision for every size: a nonzero multilinear polynomial has a nonzero Boolean evaluation by FOUR-114. A minimum-degree surviving monomial even supplies a successful orientation by setting just its variables to one, since only submonomials could contribute there. The demonstration expands permutations and is intended for small residual matrices.

## FOUR-120 · Sampling a prescribed parity label uniformly

The direct lift in FOUR-105 starts by enumerating the smaller ring. FOUR-104 also allows a recursive sampler without that enumeration. Take m a power of two at least four and prescribe

    y + Σ_{j=3}^{m−1} c_j y^j.

Choose the top coefficient of a unit norm freely by a fair bit after dividing this target by y. Generate a unit with that norm, then multiply it by 1+x. Each output mask has two unit preimages and the two completed unit norms have equal fiber sizes by FOUR-104. With independent fair bits this samples uniformly from exactly 2^(m+1) masks of the prescribed label.

For a unit target recurse on its reduction to the folded ring. At m=2 choose three independent bits and complete to odd parity. At larger m, the missing coefficient at y^(m/2) is detected by the discrepancy at lag m/2. Indeed the discrepancy lies in the span of powers y^j for j≥m/2. Powers with j>m/2 have no lag m/2 because y^(m/2)=x^(m/2)+x^(−m/2) and the remaining positive power has zero constant term and degree below m/2. Correct a mismatch by multiplying the folded preimage by 1+y^(m/4) in the folded ring. This map pairs folded roots bijectively across the two missing-bit classes since its square reduces to one. Uniform folded input therefore yields uniform compatible folds.

In the last linear step write the remaining norm discrepancy as (1+x^m)e. The m-bit e is symmetric with zero fixed coefficients at 0 and m/2. Solve

    h f* + h* f = e

in the folded ring, f the compatible folded root. Take the coefficients of e at 1 through m/2−1 as one half, add a uniform symmetric word including both fixed sites, and multiply by (f*)^(m−1). This exponent gives the inverse since the m-th power of any odd word in this ring is one by repeated squaring. The half plus random symmetric word is uniform on all t with t+t*=e. Multiplication is bijective, hence the lift is uniform. Return f+(1+x^m)h. All compatible folds have the same number of lifts.

In target.py an alternative linear step starts from uniform h and corrects the discrepancy by a fixed linear section from elimination. This also leaves a uniform kernel component. Run python3 -B target.py. In target.txt each m=4,8,16,32,64,128 has 100 seeded label draws checked for norm, with counters by (balanced, full occupied rank). The numbers satisfying both were 56,21,7,7,4,1. The sampler's exact distribution statement assumes fair bits. The finite examples use reproducible pseudorandom bits.

## FOUR-121 · A reader that regenerates its own mask

For each integer label k of m−3 bits use its low bit as c₃ and proceed upward. Seed Python Random with 116+(k shifted left ten)+m and seek the first balanced full-rank mask in up to 4096 draws by FOUR-120. The bound is a demonstration setting. The sign ranks are both m−1 by FOUR-109. Write m−1 independent sign bits per track by FOUR-67. The receiver obtains k from the parity observations by triangular elimination in the y basis, regenerates the same mask and decodes the signs. Thus every successful label adds 2^(2m−2) messages. If all labels succeed this yields 3m−5 whole bits for 4m cells.

Run python3 -B fastlabel.py then python3 -B every.py. In fastlabel.txt rows are m,k, trials and mask. All labels were found at m=4,8. For m=16,32,64,128 the two extremes and 30 seeded labels per length succeeded, with maximum trials 44,95,103,190 respectively. In every.txt all 8192 labels at m=16 succeeded in 94348 total trials, maximum 123, with both ranks checked. This is a 43-bit balanced example at 64 cells. FOUR-108 uses additional weights to reach 47.

Run python3 -B wideword.py after fastlabel.py. In wideword.txt the columns are m, label, payload, binary word, recovered label and recovered payload. All five tested messages per m=8,16,32,64 passed SAMcalc sampling_error and exact inversion. At m=64 each example uses a 61-bit label field and 126 sign bits. Only sampled labels were tested there.

## FOUR-122 · Open rate question

Do all leading-degree-one labels have a balanced full-rank representative for every sufficiently large power-of-two m? A positive answer gives an achievable asymptotic rate of 3/4 along these lengths by FOUR-121 using exhaustive fallback. Even 2^(m−o(m)) successful labels suffice by indexing their subset. A polynomial expected trial count would additionally require a probability estimate. The label count alone gives neither the balanced weight nor the restricted ranks.

## FOUR-123 · The full profile has asymptotic rate one

For **every** length q tending to infinity, let X be uniform on binary rings with a specified origin. Write Y for the vector of exact systematic count mean square errors at sizes 1 through floor(q/2). Then

    H(X | Y) = o(q),    H(Y) = q − o(q),
    log₂(number of distinct profiles) = q − o(q).

In particular an encoder allowed to choose whole words has optimal limiting rate one. Almost every word has a list of size 2^o(q) in the sense that for every fixed ε>0 the probability of a list larger than 2^(εq) tends to zero. This concerns log list size, not exact uniqueness. An existence encoder can choose one word per distinct profile. The concrete fast readers earlier in this report use less information. Their rank restrictions motivated the turn to retaining all correlation values.

The argument below uses ordinary algebraic number theory and an elementary finite-field estimate in addition to FOUR-01–05. It counts possible values of a word polynomial at roots of unity, without any independence assumption between different roots.

## FOUR-124 · A bounded sum lemma for residue fields

Fix B≥1. In a finite field of size Q let H be a multiplicative subgroup of size t generating the field as a field, with Q≤t^B. For all sufficiently large t every field element is a sum of at most C(B) elements of ±H.

Start with S=H∪{0}. Maintain that S contains this set and its members are signed sums of length at most L. Put R=(S−S)/(S−S), omitting zero denominators. It contains H. If R is proper, some sum or product of two members lies outside R, since otherwise it would be a finite subfield. Write this outsider as a/b. Clearing the two denominators gives a,b signed sums of at most 8L² terms each, since H is multiplicatively closed. Then bS+aS has |S|² elements by injectivity: a collision with different second entries would put a/b in R.

If R is the entire field, choose r uniformly there. The expected number of ordered collisions of x+r y for x,y in S is at most |S|²+|S|⁴/Q by separating equal pairs. Thus some r=a/b yields |bS+aS| at least |S|²/(1+|S|²/Q) by Cauchy. The same length bound holds. In either case adjoin this set to S, replacing L by 16L³. Until size exceeds √Q the size at least squares and divides by two each step. A bounded number of steps depending only on B suffices because initial size is at least Q^(1/B). Once size exceeds √Q a further step gives more than half the field, so S−S covers the field. This establishes the claim even for fields with proper subfields.

## FOUR-125 · Uniform residues of random binary sums

For any nontrivial additive character χ write ||χ(x)|| for the distance to the nearest integer of its argument in turns. The mean square of this quantity on H is at least 1/(16 C(B)²). Indeed some field element has distance at least 1/4 because the character has nontrivial cyclic image. More precisely choose an element z whose **average squared distance on zH** is at least 1/16. Such a z exists by averaging over z in the entire field: at least the mean square for a uniform cyclic image of order p, which is 1/8 at p=2 and (p²−1)/(12p²) at odd primes. Express z as at most C(B) signed terms of H, multiply the representation by a uniform member of H and use the triangle inequality and Cauchy. Each term then has the same squared-distance mean as H.

For independent fair bits indexed by H, the character expectation of their weighted sum with coefficients h in H has absolute value

    ∏_{h in H} |(1+χ(h))/2| ≤ exp(−2 Σ ||χ(h)||²) ≤ exp(−t/(8C(B)²)).

The cosine bound follows from 1−cos(πu)=2 sin²(πu/2)≥2u² for 0≤u≤1/2. Finite Fourier inversion consequently bounds the probability of any specified residue by 1/Q plus this exponential remainder, hence by 2/Q for sufficiently large t. Further independent summands preserve the bound by conditioning.

## FOUR-126 · How much choice remains at one frequency?

Write P(x)=Σ X_j x^j. By FOUR-01–05 the profile determines |P(ζ)|² at every nontrivial q-th root of unity ζ: the jump polynomial there is (1−ζ)P(ζ). At 1 allow q+1 choices of weight. Take one primitive d-th root for each divisor d>1. Its value determines all conjugates because coefficients are rational. Together these determine the word by inversion of the finite Fourier transform.

Here are the standard algebraic facts used in counting. In K=ℚ(ζ_d), degree n=φ(d), the integer ring is ℤ[ζ_d] and nonzero ideals have unique factorization into prime ideals. A prime ideal over p has residue field generated by the image of ζ_d. That image has order t=d/p^a where p^a is the full p-part of d, possibly one. Indeed a p-power root reduces to one, and the t-th roots stay distinct since the discriminant of x^t−1 is a signed power of t. Thus its residue size Q=p^f satisfies Q≡1 mod t. At most n such primes lie over p by the dimension of the ring modulo p and the Chinese remainder theorem. For t small one can also bound their count by t: distinct residue maps up to field isomorphism have different minimal polynomials of the generator, each dividing x^t−1 modulo p.

Set α=P(ζ_d). If zero, there is only one possibility. Otherwise its principal ideal has norm at most q^n since every conjugate has magnitude at most q. Write e_𝔭 for the prime ideal exponents of (α). Knowing α times its complex conjugate fixes the sums of the exponents on conjugate pairs. For each pair the number of choices is at most (1+e_𝔭)(1+e_conjugate), since 1+a+b≤(1+a)(1+b). Fixed primes offer no choice.

For a fixed ideal, the ratio of two possible values is a unit with every conjugate of absolute value one. It is a root of unity: all its positive powers have monic integer characteristic polynomials of bounded degree and coefficients by the elementary symmetric bounds, so only finitely many powers occur. The roots of unity of K form a finite cyclic group of order M with φ(M)≤n, hence M≤2n² by the prime-power formula φ(M)²/M≥1/2. Thus the log list at this frequency is at most

    log₂(2n²) + Σ_𝔭 log₂(1+e_𝔭).

For zero α use zero exponents by convention. The bound counts all possible values consistent with this frequency even if some cannot be part of a common binary word.

## FOUR-127 · Summing the ambiguity

Use fixed A≥1. The total number of divisors of q is q^o(1): for each fixed δ>0, a+1≤p^(δa) for primes p≥2^(1/δ), with a bounded multiplier per remaining prime. Hence the root-of-unity terms and weight cost are o(q). At d≤√q even charging n log₂ q bits per divisor for all exponents is o(q) in total.

Take d>√q. Prime ideals with Q>d^A contribute at most

    Σ e_𝔭 ≤ n log q/(A log d) ≤ 2n/A

over those ideals, by the norm bound. Summing uses Σ_{d|q} φ(d)=q. For the smaller ideals each nonzero exponent costs only O(log q) bits in the log list because e_𝔭≤n log₂ q. Count how many distinct small ideals can occur in expectation.

* For p not dividing d, t=d. The first d coefficients in P run through H once in the residue field. FOUR-125 with B=A gives probability at most 2/Q of divisibility, including the possibility α=0. Each integer Q determines at most one rational prime p, and there are at most n ideals for it. The expected count is bounded by 2n Σ_{1≤j≤d^A} 1/(1+jd)=O_A(log d).
* For p dividing d and t≥√d use B=2A and the first t coefficients. There are at most n ideals over each p, each with probability at most 2/Q≤2/t. Thus at most 2√d in expectation per p. For t<√d the deterministic bound of t ideals per p suffices. There are at most log₂ d distinct p dividing d.

All small-ideal costs together are therefore O_A(q^(1/2+o(1)) log² q)=o(q). The estimates are uniform once q is large for the chosen A. Taking expectation of the sum of the log lists, the limsup after division by q is at most 2/A. Let A grow after taking that limit. For uniform words the conditional entropy equals the expected log₂ fiber size. This yields FOUR-123 by the entropy chain rule and Markov's inequality. No assertion of convergence speed at the tested finite lengths enters this limit.

## FOUR-128 · A quantitative rate for all lengths

In FOUR-124 keep S invariant under multiplication by H, which is true initially and preserved by adjoining bS+aS. Then R is also invariant. If R is proper, some r in R satisfies r+1 outside R. Otherwise R is stable under translation by one, hence by every member of H. The additive span of H is a finite subring containing one, thus the entire field by generation. This would force R to be the whole field. Writing r as a quotient of differences now gives r+1 with numerator and denominator lengths at most 4L and 2L. The growth step needs just **6L²** in both cases.

For t≥4 and real B≥1, after at most ceil(log₂ B) squaring steps we exceed √Q since the lower bound is 2(t/2)^(2^steps). One more step followed by subtraction gives

    C(B) ≤ 2 · 6^(4B).

Use natural logs in A=(ln q)/256 for sufficiently large q. For d>√q and t≥√d we may take B=2A. Then C(B)² ≤ 4 q^(ln(6)/16), while t≥q^(1/4). The exponential remainder in FOUR-125 is smaller than 1/Q uniformly since ln Q ≤ (ln q)²/256. So FOUR-127 remains valid with its small unramified count now O(log² q) per divisor, and the same ramified estimates. The deterministic large-ideal charge is at most 512q/ln q bits. Consequently

    H(X|Y) ≤ (512+o(1))q/ln q.

The constant is a convenient choice from the argument. For every fixed c>512, the probability of a log₂ list exceeding c q/ln q is at most q^(−1/2+o(1)) by Markov on the remaining costs only. In particular the high-probability statement uses the same order of list bound as the mean.

## FOUR-129 · A finite census

Run python3 -B census.py. For q=3 through 20 the script enumerates every binary ring up to complement and counts both orientations of the bit values with weight two. The grouping key is half the mismatch count at each positive lag through half the length, equivalent to the exact profile by FOUR-01–05. SAMcalc sampling_error is compared with the jump matrix on every representative through q=9 and on five selected representatives per larger q. Python handles the bitset enumeration and floating-point logarithms. In census.txt the columns give q, number of profiles, largest list, conditional entropy, output entropy, output bits per cell and distinct profiles in the SAMcalc comparison. At q=20 there are 11959 profiles and the largest list has 320 elements. The average uncertainty is 6.546468 bits and the output carries 13.453532 bits. The output entropy per cell drops from q=6 to 7 and from 8 to 9, so convergence need not be monotone.

## FOUR-130 · Information preservation with bias and forbidden transitions

Let X be q consecutive binary outputs from any fixed finite-state time-homogeneous Markov source with primitive transition matrix (some power strictly positive). Allow labels on edges and parallel edges with fixed probabilities, so deterministic or randomized emissions are included. The initial law is arbitrary. The exact circular profile Y satisfies

    H(X|Y) = O(q log log q / log q).

Thus whenever the input has an entropy rate the profile has the same rate. No transition between the final and initial states is needed. In particular the result accommodates forbidden transitions. If there are never two distinct output strings on equal-length paths with the same endpoints, at most the square of the number of states many strings occur at each length. The bound is then immediate.

Otherwise choose two such paths. Pad on both sides by fixed lengths large enough to connect any endpoint pair to and from the two paths. For each pair choose the same padding on both alternatives. Their word polynomials differ by a **fixed nonzero** integer polynomial Δ including the prefix shift. Let L be the padded length. Conditional on the endpoints, each alternative has probability at least a fixed η>0, the minimum over finitely many specified positive paths. For sufficiently large d, Δ(ζ_d) is nonzero by degree.

Repeat FOUR-128 for a prime ideal with d>√q, t≥√d and Q≤d^A, first assuming Δ does not vanish in the residue field. In that field write g for the image of ζ_d. For a nontrivial additive character χ give a block starting at i weight ||χ(g^i Δ(g))||² in turns. The first t starts give a full multiplicative orbit, so by FOUR-125 their sum is at least t/(16C²). Dropping the last L−1 if necessary to fit the word loses O(L), negligible with the quantitative choice of C. Some residue class of starts modulo L captures at least a 1/L fraction of what remains. These blocks are disjoint.

Condition on their endpoint states and all outside edges. The blocks are independent Markov bridges. For a block with weight u, squaring the absolute value of its conditional character expectation and expanding over pairs of alternatives gives at most 1−16η²u, since 1−cos(2πv)≥8v² for |v|≤1/2. Thus the product has magnitude at most exp(−c t/C²) for a positive source-dependent constant c. Averaging over the conditioning and Fourier inversion give the same 2/Q bound for all sufficiently large q.

For the exceptional ideals dividing Δ(ζ_d), their number is O(n/log q), since their norms exceed q^(1/4) and the absolute norm of Δ(ζ_d) is at most the coefficient one-norm of Δ raised to n. Their total exponents in a nonzero word value are O(n) by the same lower norm bound and FOUR-126. Concavity of log(1+e) therefore charges O(n log log q/log q) bits at this divisor. Sum over d. The other contributions retain FOUR-128's estimates, and for any source posterior entropy is bounded by the expected log list. This completes the argument.

## FOUR-131 · A source with no consecutive ones

Start at state 0. After zero emit either bit with probability 1/2, after one emit zero with certainty, taking the emitted bit as the next state. The two-step transition matrix is positive. The two paths 00 and 10 from zero back to zero give a monomial difference, so no prime exceptions occur in FOUR-130. In this case the stronger O(q/log q) bound applies. The stationary probability of state zero is 2/3, giving input and profile rate 2/3 bits per cell. More generally independent bits with any fixed bias strictly between zero and one have the same stronger bound and retain their binary entropy rate by taking one-state parallel edges.

Run python3 -B constrained.py. In constrained.txt each row gives length, legal words, distinct profiles, input entropy, profile entropy and remaining uncertainty in bits. Lengths 6,9,12 use SAMcalc sampling_error for every legal word, lengths 16 and 20 use equivalent mismatch keys. At 12 sites, 377 words give 55 profiles carrying approximately 4.96260427 bits of the input's 8.22216797 bits. The live SLC received their exact probability vector in FOUR_CHAIN.json via GEN5_ENTROPY at 192 bits. Return FOUR_CHAIN in chain.return.json reports CERTIFIED_ENTROPY with rational bounds near 3.4398151562913095 nats, agreeing after conversion. The short view chain.show includes a textual footer and the full command display chain.truncated stopped at 12000 characters, so direct JSON parsing of those displays failed. The complete JSON return was copied from the indicated return file.

## FOUR-132 · Character estimates on a short geometric interval

The field estimate can tolerate a fixed power reduction in the number of available starts. Suppose Q is the size of a field generated by g of order u, N≤u and N≥q^δ for fixed δ>0, with ln Q ≤ c (ln q)². For sufficiently small c=c(δ)>0 and large q, each nontrivial additive character has

    Σ_{0≤i<N} ||χ(g^i)||² ≥ N^(1/2).

Here is a proof with explicit slack. Start FOUR-128 with zero and the first floor(√N) powers. If R is proper, either R+1 or gR contains an outsider. Otherwise R contains zero and is stable under translations by all powers of g, hence equals the field. The two outsider constructions cost at most 6L² signed summands, and if previous exponents are at most D the next exponents are at most 2D+1. This time adjoin only the new sumset, without closing under multiplication by the subgroup.

Take B=max(1,ln Q/ln floor(√N)). After at most ceil(log₂ B)+1 steps and final subtraction, every element has a representation of length C≤2·6^(4B) with exponents less than 4B(floor(√N)+1), which is below N/2 eventually. Since B≤1+3c ln N/δ² for large q, taking c=δ²/1000 ensures C²≤N^(1/4) eventually. Average over field elements z to find one whose mean squared character distance on z g^j, 0≤j<floor(N/2), is at least 1/16 as in FOUR-125. Multiply the representation of z by each g^j. Cauchy and summation bound the resulting total by C² times the desired N-term sum. Thus it is at least floor(N/2)/(16C²) after division, giving the claim.

## FOUR-133 · All fixed finite-state Markov sources

The entropy conclusion of FOUR-130 holds for every fixed finite-state time-homogeneous binary edge-emitting Markov source, including periodic and reducible chains. The constants may depend on the source.

First consider an irreducible component of period h. Condition on the initial state. There are cyclic classes with paths moving one class per tick. Within each class the h-step chain is primitive. For any two distinct output paths with equal endpoints and length as in FOUR-130, choose prefix and suffix padding to make a common length L divisible by h, connecting from and to every state of the initial cyclic class. This is possible by choosing the required residues of padding lengths and increasing them by sufficiently many multiples of h. Thus starts at multiples of h admit the two alternatives with a fixed difference Δ. If no such paths exist the bounded-entropy argument still applies.

In the residue field write g for the primitive root image of order t. Work now with the **subfield** generated by g^h, of size Q₀ and multiplicative subgroup order u=t/gcd(t,h). For t≥√d and d>√q, take N=min(u,floor(q/(2h))). This exceeds q^(1/5) eventually. Choose A=c ln q in FOUR-127 with c from FOUR-132 for δ=1/5, so Q₀≤Q≤d^A meets the interval bound. At a prime avoiding Δ, project the residue additively onto this subfield by a linear map over it taking Δ(g) to one (extend this nonzero vector to a basis). Divisibility implies zero projection. The projected difference at start hj is exactly (g^h)^j. For any nontrivial character of the subfield take one residue class of j modulo L/h capturing at least h/L of the interval sum in FOUR-132. These disjoint bridges give an exponential remainder exp(−c'√N), hence probability at most 2/Q₀ for divisibility.

For p not dividing d, Q₀ is a prime power determining p and is 1 modulo d/gcd(d,h). Summing as in FOUR-127 costs at most O_h(log² q) distinct small ideals in expectation per divisor. For p dividing d the same argument as before uses Q₀≥t/h. Exceptional Δ and large ideals obey the previous bounds with changed constants.

For a reducible chain, the time to a closed class has an exponential tail: from any transient state a bounded number of steps has uniformly positive probability of entering one. Condition on that time, the preceding edges and entry state. These data have bounded entropy since the mean time is finite and the alphabet fixed. Entry later than q/4 costs at most q times an exponentially small probability in conditional entropy. Otherwise the interval of starts still fits, with the time shift absorbed into the nonzero difference by multiplication by a power of g. All estimates are uniform over the finitely many classes and entry states. This finishes the extension.

## FOUR-134 · One extra zero changes the geometry

Alternate a free fair bit with a forced zero, starting free. This periodic source has entropy rate 1/2 and so does its profile. For q=2k and 2k−1 it uses the same k bits. At even q lag one reveals the weight w through H₁=2w. For odd q there can be an adjacent pair across the seam, so instead recover w up to complement from E(1)=w(q−w)/q². At odd q the only possible two values in [0,k] are k−1 and k. The all-free-ones case w=k and the w=k−1 cases must therefore be considered separately.

For even q the even-lag overlaps are exactly the cyclic autocorrelation of the k free bits. For odd q the lag 2j overlap for 1≤j<k is exactly their **aperiodic** autocorrelation: a wrapped difference is odd and cannot join two free sites. Given w the overlaps are w−H_(2j)/2 using circular symmetry for large lags. Thus the terminal zero turns an aperiodic measurement into a cyclic one.

Run python3 -B periodic.py. The columns in periodic.txt are q, k, profile count, maximum list, output entropy and conditional entropy in bits, computed with SAMcalc sampling_error on every allowed word at q=11 through 22. For k=11 the shorter ring gives 559 profiles and 8.855181 bits while the longer gives 126 profiles and 6.877931 bits. The even-length maximum list reaches 40 already at q=20.

## FOUR-135 · A worst-case guarantee for the shorter ring

For k≥2 the weight ambiguity in FOUR-134 is exact. To match the full free support, deleting one free bit must reduce each positive aperiodic overlap by one. At lag k−1 this requires deleting an endpoint. Either endpoint works at every lag. Hence precisely three words share the full support's profile.

More generally fix either possible weight and remove leading and trailing zeros from a nonzero free word. Its normalized binary polynomial P has constant and leading coefficients one. Its degree is the largest nonzero overlap lag, or zero for a singleton. The measured aperiodic correlations specify the product P times its reversal over the integers and therefore over the binary field. The number of candidates is bounded by the polynomial divisor count times k possible shifts. At degree ≤2k, irreducibles of degree below half log₂ k number O(√k), each allowing at most 2k+1 multiplicities. Larger factors have total multiplicity O(k/log k) and each exponent e allows e+1≤2^e choices. Thus **every** list has log size O(k/log k), allowing both weights and the zero word. Every input distribution on this support consequently loses at most O(k/log k) bits. This stronger uniform conclusion uses the known alternating support and odd ring length.

## FOUR-136 · Write a candidate number into the same ring

The rate-one argument permits selecting one word per profile. Here is another encoder for a family of lengths. Most columns hold the message directly in a constant-weight alphabet. A small header records which candidate to use when several payloads have identical observations. Crucially the header can be written **after** computing the candidate list, and the reader can undo its effect.

Take q=kb, k even, b divisible by three. View site j+ib as row i, column j. Choose header columns J={0}∪{3t+1: 0≤t<r} with r<b/3. Every other column has exactly k/2 ones. The blank record X has zero header columns. Add T with all ones in column zero and either all ones or all zeros in each other header column, according to the r-bit candidate index. The observed word is X+T.

Let S_j be the observed column sums. Sum H at all k distances congruent to j modulo b. The result is

    2k · total weight − 2 Σ_i S_i S_(i+j).

Indeed summing over such shifts pairs every site with every member of the target column exactly once. Subtracting k/2 from each S changes the correlation by a constant independent of j. The centered sums vanish outside J and are ±k/2 on J, with the marker positive. At lag 3t+1 only the marker-to-bit pair contributes. At unused lag 3r+1 no pair contributes. Thus the header bit is one precisely when the sum of H at the former lag class is **less** than at the unused class.

The receiver now knows the weight and hence the exact overlap at every lag j. Remove T's own overlap. The two mixed terms are also known. For each occupied T column, the shifted counterpart in X contributes k/2 if its column is outside J and zero otherwise. Subtract both directions. The result is the overlap of X alone. Its weight is fixed, so its blank profile is recovered exactly. Order all allowed blank words with that profile by the agreed order, and take the candidate indexed by the header, starting from zero. This works whenever the chosen word's index fits.

## FOUR-137 · Header budget controls

Run python3 -B ordinal.py. In ordinal.txt each header row gives k,b,r,number of variable columns, number of blank profiles and the histogram of list sizes. Variable columns are the first available nonheader columns, with all weight-k/2 patterns in increasing packed-integer order. Other nonheader columns use the first such pattern. The Cartesian product defines the list order.

| q | Variable columns | Blank words | Blank profiles | Largest list | Header slots |
|---:|---:|---:|---:|---:|---:|
|24|4|1296|103|32|2|
|36|5|7776|3570|12|4|
|48|6|46656|24064|8|8|
|72|4|160000|81039|4|8|

The first two budgets fail for the complete input set. The last two suffice for all blank words. The program uses mismatch keys for complete grouping, then checks every candidate in two maximum lists at each successful length via SAMcalc sampling_error and exact inversion. All 24 matched. Lines below successful rows give candidate index, packed blank word and packed transmitted word, with site zero least significant. The calculation uses no access to the phase of any sample.

## FOUR-138 · Every payload can be accommodated at rate one

Let b tend to infinity through multiples of three, k an even integer asymptotic to (ln b)^(1/3), q=kb and r=ceil(q/(ln q)^(2/3)). Eventually r<b/3. Reserve a final contiguous strip of floor(√q) nonheader columns. On each strip column put a bit in row zero and its complement in row one. Fill the remaining k−2 rows in a fixed way to give column weight k/2. These strip bits are at the encoder's disposal. All remaining nonheader columns independently carry payload symbols from the alphabet of size binom(k,k/2).

**For each fixed payload** almost every strip choice has a blank list fitting in r bits, counting even against the entire allowed blank code. To see this, the polynomial of a blank word at a primitive d-th root has a fixed part plus

    ζ^start (1−ζ^b) Σ_j bit_j ζ^j.

Use independent fair strip bits in the argument. For d dividing b the value is already fixed across the whole blank code by column weights, so these frequencies cost no ambiguity. For d not dividing b the multiplier is nonzero. For d>√q and t≥√d in FOUR-127, take N=min(t,floor(√q)) and apply FOUR-132 with δ=1/5 and A=c ln q. Outside prime ideals dividing the multiplier the first N strip bits give the Fourier estimate of FOUR-125 by the interval bound. The remaining terms cannot increase the character magnitude. The nonzero multiplier has absolute norm at most 2^φ(d), so exceptional ideals cost O(φ(d) log log q/log q) by FOUR-130. All remaining costs are as in FOUR-127–128. Thus the expected log₂ blank list is O(q log log q/log q) uniformly in the fixed payload. The same estimate holds for the list within the blank code because the missing frequencies are fixed there. Markov's inequality gives failure probability O(log log q/(log q)^(1/3)), tending to zero.

The writer may take the first strip with list size at most 2^r and then fill the header by FOUR-136. The reader recovers the blank word and discards the strip. There are b−r−1−floor(√q) payload columns. Their bits per cell tend to one since r=o(b) and binom(k,k/2)≥2^k/(k+1). This is a deterministic construction for every sufficiently large length in the family. It permits exhaustive list enumeration and therefore supplies no polynomial runtime guarantee. The finite examples in FOUR-137 illustrate the header alone and use no strip.

## FOUR-139 · Guess only one track

The FOUR-138 writer and receiver can both reduce their search exponent by half on power-of-two lengths. First suppose q=2n, with even-site bits X and odd-site bits Y interpreted as polynomials in z modulo z^n−1. Let star invert z. Assume the total weight is known so we can convert mismatches to overlaps. Write R for the polynomial of even-lag overlaps and M for the polynomial whose coefficient j is the overlap at 2j+1. Expanding the product of X(x²)+xY(x²) with its reflection gives

    R = XX* + YY*,       M = YX* + z^(−1)XY*.

Guess X. Put U=XX* and W=YX*. Then

    W² − MW + z^(−1)U(R−U)=0.

If X is invertible in the rational cyclic ring, each cyclotomic factor admits at most two choices for W, after which Y=W/X*. Thus there are at most 2^τ(n) completions, and wrong guesses may give none. If n is a power of two and X has odd weight, it is automatically invertible. Every cyclotomic polynomial dividing z^n−1 evaluates to zero or two at one and cannot divide X by monic integral division.

To solve, apply FOUR-38's characteristic polynomial construction to the discriminant M²−4z^(−1)U(R−U) at each order d dividing n. For a correct guess, its square root is the difference of two products of magnitude at most n². Use c=4n²d to separate centers, handling a zero discriminant directly. If factor pattern, root verification or binary and correlation checks fail, discard the branch. This cannot lose a valid completion by the same separation argument. Polynomial Chinese remaindering combines the signs. This method uses standard rational polynomial factorization in addition to SAMcalc. The degree and coefficient bit lengths are polynomial in n, so polynomial-time rational factorization algorithms suffice for the complexity statement.

## FOUR-140 · Combining the reversible header and quadratic reader

Take q a large power of two and choose k a power of two comparable to (ln q)^(1/3), b=q/k. Keep r and the strip of FOUR-138. Use b>6r+2 in place of divisibility by three. The positive lags 3t+1 through 3r+1 still isolate the marker because differences of header positions are multiples of three and all negative differences wrap beyond this interval. At column zero use a **fixed** pattern of weight k/2+1 in both blank and transmitted words. Its centered sum is +1, enough for the same signed comparison. The other r header columns are blank zeros and may switch to all ones. In removing mixed terms use the known blank column weights, including that of the marker. All column sums of the blank word remain fixed and the short-strip proof applies unchanged.

As b is even each column lies entirely on one parity track. Only the marker column has odd weight for k≥4, so X has odd weight. Guess at most 2^(q/2) even tracks. Since τ(n)=1+log₂ n, there are at most 2n sign combinations per guess. Check the layout and count the candidates in lexicographic order. The writer can count those preceding its own blank word without storing a list. The receiver can recover a specified rank by counting completions in each successive prefix, using at most q further passes. Even trying all 2^floor(√q) strips, the total cost is **2^(q/2+o(q))** with polynomial working space using polynomial-space rational factorization. This bound concerns an algorithm for the rate-one family, not a timing extrapolation. The small demonstration caches lists for convenience.

## FOUR-141 · Exact quadratic and integrated checks

Use Python with python-flint 0.8.0. Run splitword.py, halflist.py and hybrid.py in turn. In splitword.txt the columns are n, number of profiles with known weight and a completion histogram. With X fixed by the script, the recovered lists matched enumeration for all Y at n=2,4,8. At n=16 and 32 eight seeded messages each were recovered within their returned lists.

In the 32-cell combined example k=4,b=8,r=1. In column order the blank patterns are (7,0,e,u,3,v,3,3), low bit first down the rows. Each of e,u,v ranges over 3,5,6,9,10,12. This short example uses header lag 1 and reference 4, which are isolated even at b=8. halflist.txt reports 212 distinct blank profiles for 216 messages with maximum list two. The exact comparison used six X guesses per profile (1272 in all), 1058 returning no binary completion even before layout filtering. All filtered lists agreed with enumeration. hybrid.py then wrote the rank bit in column one, cleared the writer's cache and read all 216 messages using SAMcalc sampling_error and exact inversion. hybrid.txt contains each blank word and transmitted word on one line. The four two-member profiles illustrate why the header matters.

## FOUR-142 · A binary equation for every unfolding step

The half-track search can be replaced by a sequence of smaller binary systems. For the power-of-two construction FOUR-140 the total weight is odd. At every length l=b,2b,…,q fold the blank word by summing sites with equal residue modulo l. Its cyclic autocorrelation is obtained by folding the full autocorrelation to the same length, since every pair contributes once. At b the entire folded word is known from the column sums.

Given a surviving length n fold z, extend it to length 2n with entries between 0 and K=q/(2n). For each i choose the first entry L_i in [max(0,z_i−K), min(K,z_i)]. The second is z_i−L_i. Put D=2L−z. From the target length 2n overlaps C, the required negacyclic autocorrelation of D at lag j is C_j−C_(j+n), by expanding the two halves. Negacyclic means wrapped terms enter with negative sign.

After choosing the lowest t bits of the offsets from the lower bounds, use the current least remaining value at each position for L. A change of the next bit v_i adds 2^(t+1)v_i to D_i. Subtract the current negacyclic correlation from the desired one, divide by 2^(t+1) (reject if inexact) and take parity. The quadratic term vanishes, and the resulting equation at 1≤j<n/2 has row

    (z_(i−j)+z_(i+j) mod 2)_i.

Use only active sites with at least two remaining values. Solve the binary system and branch over its solutions, retaining alternating elements of each remaining ordered interval according to the chosen bit. Check the complete C at each leaf. Every permitted word follows exactly one branch.

For u active sites the number of branches is at most 2^(floor(u/2)+1). Indeed the full row space W is self-orthogonal and has rank n/2−1 since z has odd total and n is a power of two (FOUR-96,109). The restricted kernel consists of vectors of W⊥ supported on the active sites. Its internal dot product has rank at most two because it factors through W⊥/W. For dimension a in u coordinates, the radical has dimension at most u−a, so 2a−u≤2. This estimate applies also when the current interval sizes vary.

## FOUR-143 · The short strip controls every level together

Apply FOUR-138 to the profiles of the folded words. For a given length l the observed frequencies are precisely those of order dividing l. The orders dividing b are fixed by column sums. The log list of any fold, restricting to its prescribed column sums, is bounded by the sum of FOUR-126's charges over the remaining orders dividing l. The root evaluations are those of the original binary word, even though the fold entries are integers. The same nonnegative sum over **all** orders dividing q but not b thus controls every fold simultaneously. Its expectation for each payload over the strip is O(q log log q/log q), with the same proof as FOUR-138. With probability tending to one all fold list sizes are at most 2^r.

During writing, abort a strip choice if any intermediate list exceeds this cap. During reading, the chosen strip is already known to have passed, and the header identifies the final candidate. Lists can be streamed by depth-first recursion, counting accepted extensions at each depth and aborting on overflow. No early rejection of unrelated strips is needed at the receiver.

## FOUR-144 · One-eighth exponent at rate one

Restrict the weight-k/2 alphabet of each payload column slightly. For K=1,2,4, group its rows by residue modulo k/(2K). In each group of size 2K count the ones, including the counts in each of its two K-site halves (the two residue classes modulo k/K). Require the empirical frequencies of the finitely many pairs of half counts to be within k^(−1/4) of the probabilities for independent fair bits. This keeps a fraction tending to one of the alphabet. Indeed a fixed group of at most eight positions under uniform balanced sampling has each pattern probability equal to its fair-bit probability plus O(1/k), by ratios of falling factorials. The same holds for two disjoint groups, giving variance O(1/k) for each frequency. Apply Chebyshev and a finite union bound. Enumerating the column alphabet costs 2^O(k). The strip and header occupy o(q) cells and need no typicality conditions.

For a particular step, count active sites summed over bit rounds. Prune any branch whose accumulated count exceeds the following bounds with the typicality slack. The actual word always survives.

* K=1. Only a group with exactly one of two bits set is active. Fraction 1/2 at n=q/2.
* K=2. Round zero needs a nonconstant four-bit group, probability 14/16. Round one needs total two and first count zero or two, probability 2/16. Their sum is one at n=q/4.
* K=4. Bound the first two rounds by one each, saving at least the all-zero and all-one cases in each. The third round requires total four and first count zero or four, probability 2/256. Thus the sum is at most 2−4/256+2/256 at n=q/8.
* K≥8. At most (1+log₂ K) rounds at n=q/(2K), giving at most q/4 active sites summed over rounds.

For the first three cases the slack is O(q k^(−1/4)) plus a constant times the number of nonpayload cells, hence o(q). For example allow 75 q k^(−1/4) plus three times the number of nonpayload cells, since each of at most three rounds involves at most 25 half-count pairs. Enforce the bound before branching at each node. Thus the product of branching bounds on every path of one step is at most 2^(q/8+o(q)) by FOUR-142. This also bounds leaf count by assigning equal probability to children at every split. Depth is logarithmic at most.

There are at most 2^r+1 completed folds at each length before stopping, and at most 2^floor(√q) strip trials. Both factors are subexponential. Counting preceding words or repeating to select by prefix as in FOUR-140 uses polynomial space. Hence **encoding and decoding at rate one take at most 2^(q/8+o(q)) time and polynomial space** for this family. This is a counting bound on the algorithm, with no fitted timing constant.

## FOUR-145 · Exhaustive unfolding checks

Run python3 -B unfold.py and python3 -B stair.py. The first compares all odd-total words in the tested integer alphabets against the extension lists. In unfold.txt each row gives n,K, number of (fold,correlation) keys, words and node counts by (bit round,active sites). All sets matched for (n,K)=(2,1),(4,1),(8,1),(4,2),(4,4), including 195312 words in the last case. Every node checked the branching bound.

The second uses SAMcalc sampling_error and exact inversion on all 216 blank messages from FOUR-141. Starting from eight column sums it extends to 16 then 32 entries. Before the fixed-pattern restrictions, 203 of 212 profiles yielded four completions and nine yielded eight. After filtering, every set matched the original grouping (stair.txt). The finite demonstrations test the underlying extension rules without imposing the asymptotic alphabet restrictions.

## FOUR-146 · Two chances to remove each unknown

Let C be any self-orthogonal binary linear code of dimension d. It has two disjoint sets of d coordinates on each of which the projection is bijective. Indeed choose one set by elimination. A word supported on it is orthogonal to every pattern there so must vanish. The complementary projection therefore also has rank d.

Keep coordinates independently with probability at most p, requiring the word to vanish everywhere else. The expected dimension remaining is at most p²d. After imposing zeros on the first information set, expected dimension is at most pd. The second set still separates this subcode, so choose an information set in it conditional on the first step. This leaves at most another fraction p in expectation. The dimension changes by at most one per coordinate, so bounded differences gives upper-tail probability at most exp(−2t²/N) above the mean by t on N coordinates. This also applies to shortening a self-orthogonal code already restricted to a specified support.

## FOUR-147 · Typical deficiency at most one sixth

Let a be uniform among odd-weight masks of power-of-two length N=2m. Write A for its support and δ(a)=|A|−rank(W restricted to A), with W the paired rows. For every fixed ε>0,

    Pr[δ(a) > N/6 + εN] ≤ exp(−c_ε N)

for sufficiently large N. This concerns a random support, even though the rows themselves depend on that support.

Fold a to f of length m with support S, s=|S|. The fold is uniform odd. Conditional on f, the remaining positions outside S split into double sites D and empty sites E by independent fair coins. Write W_f for the folded paired row space. It folds from W and the duplicates of W_f lie in W by adding half-turned paired rows. The folded code F=W_f plus the all-ones vector is self-dual: it is self-orthogonal of dimension m/2 because f has odd weight and is orthogonal to W_f but not to the all-ones vector. The same statement holds upstairs. Define dep(J)=|J|−rank(F restricted to J), equal to the dimension of F-words supported on J.

Projection onto the double-site sums, followed by the duplicate subspace as in FOUR-111, gives

    rank(W on A) ≥ rank(F on D) + rank(F on S∪D) − 2
                 = |D|−dep(D) + m/2−dep(E) − 2.

Consequently δ(a) ≤ s/2 + (|D|−|E|)/2 + dep(D)+dep(E)+2. By FOUR-109 the dimensions of words supported on either side of S in F are at most δ(f): indeed on the complement the paired rank differs from the rank on S by m/2−s. Apply FOUR-146 to the code shortened outside S (words supported in its complement). Both dependencies have conditional expectation at most δ(f)/4 and exponentially small fixed-fraction upper tails. The imbalance of D,E and deviation of s from m/2 likewise have exponentially small tails, by fair coin concentration with parity conditioning costing at most a factor two. Hence, outside such tails,

    δ(a)/N ≤ 1/8 + (δ(f)/m)/4 + arbitrarily small fixed slack.

Iterate a fixed number of folds chosen for ε, bounding the final normalized deficiency by one. The geometric series tends to 1/6 and the union of the finitely many tails is still exponentially small. This gives the claim.

Run python3 -B shrink.py. The complete small census in shrink.txt gives N, number of folds, mean deficiency and then counts of folds by (fold weight, fold deficiency, conditional mean deficiency). At N=4,8,16 the means are 3/2,2,293/128. The asymptotic bound does not impose a finite cutoff at N/6.

## FOUR-148 · Counting actual binary freedoms

At a node of FOUR-142 define its charge as the nullity of the current binary system, known before branching. Its branch count is zero or two to that power. For a uniformly random odd-total binary word of length q a power of two, the sum of charges along the true path **within each single unfolding step** is at most

    (20453/196608 + ε)q

except on a set of probability exponentially small in q for each fixed ε>0. The step with the largest upper estimate is K=4.

To derive the bound, first use independent fair bits and then condition on odd total. For fixed K=1,2,4,8 and n=q/(2K), the group at each position has two independent binomial(K,1/2) counts a,b. Let z=a+b. At bit t the first possible count with the observed lower bits is

    l = max(0,z−K),    first = l + ((a−l) mod 2^t).

The site is active if first+2^t≤min(K,z). Let p₀,p₁ be the probabilities of this event given even and odd z respectively. Conditional on the entire vector of group parities, sites are independent with these probabilities. This remains true under the odd-total condition. The paired row matrix depends only on this parity vector. Its odd support S is uniform among odd masks. The active fraction concentrates around u=(p₀+p₁)/2, by independent group sampling before conditioning, with probability costs increased by at most a factor of two.

Here are four bounds for the charge divided by n, ignoring arbitrarily small fixed slack and O(1/n). Put p=max(p₀,p₁), h=max(1−p₀,1−p₁).

1. Use u/2 by FOUR-142.
2. Use u−1/2+h²/2. The projected rank equals the full paired rank minus the dimension of paired words supported entirely on inactive sites. Apply FOUR-146 to these inactive sites.
3. If one pᵢ vanishes, use p²/6. Indeed W⊥ contains the self-dual F of FOUR-147 with codimension one. The kernel on the active set thus costs at most one dimension plus that of F shortened to the active set. On either parity class S or its complement the shortened dimension is at most the deficiency of S. Use FOUR-147 then FOUR-146 on that class.
4. If one pᵢ equals one, the same shortening on the inactive parity class gives u−1/2+h²/6 by the argument of bound 2.

All deviations by fixed positive fractions have exponentially small tails. Only finitely many estimates are needed here. Take the least applicable bound at each bit. The exact binomial sums in work.py give the following per-step charges in units of q, after division by 2K.

| K | Bound |
|---:|---:|
|1|1/12|
|2|19/192|
|4|20453/196608|
|8|257488447/3221225472|

At K≥16 the deterministic FOUR-142 estimate is at most 5q/64 plus O(log q) since (1+log₂ K)/K decreases. This establishes the claim.

## FOUR-149 · Making a typical bound available to every message

For every fixed positive ε, there is a rate-one family with polynomial shared advice, polynomial working space and encoding and decoding time at most

    2^((20453/196608 + ε)q + o(q)).

This version uses a length-specific list of translations chosen once. FOUR-144 remains the uniform construction.

Use the FOUR-140 blank layout with all balanced symbols allowed in the payload columns. Under independent uniform choices of those symbols and of strip bits, the resulting distribution is uniform on a subset of the odd words of size 2^(q−o(q)). This follows from the column count in FOUR-138. Hence the fixed-slack exception in FOUR-148 still has exponentially small probability. Moreover all intermediate lists are short with probability tending to one by FOUR-143. Call a payload vector good if some strip makes its own path stay inside the charge budget and makes every intermediate list short. The fraction of good vectors tends to one.

Identify the payload vectors with a direct product of cyclic groups by numbering the patterns in each column. Choose q+1 independent uniform translations. Once fewer than half the payloads are bad, for each fixed input the probability of missing the good set is at most 2^(−q−1). There are at most 2^q inputs. Thus some list works simultaneously for all of them, and its description takes O(q²) bits. This existence argument does not give deterministic polynomial-time selection of the list. In fact the failure probability of random setup tends to zero since the bad fraction tends to zero.

Reserve ceil(log₂(q+1)) extra header bits for the translation number, increasing the number of header columns accordingly from the outset. This does not change the asymptotic layout estimates. For each translation and strip in turn, test the actual branch charges and run the enumeration with pruning **before** any step would exceed its charge budget. Abort on a list overflow as before. For a good vector the successful strip exists and pruning preserves its word. Use the index within this pruned final list. The receiver reads the translation and ordinal, repeats the same pruning and undoes the translation. The charge argument from FOUR-144 bounds cost even on unsuccessful trials. No random coins are needed online.

## FOUR-150 · Measuring the charge

Run python3 -B work.py for the exact conditional probabilities and charge estimates (work.txt). Run python3 -B loadtest.py for 100 seeded uniform odd words at each q=128,512,2048. loadtest.txt gives means and maxima of the actual path charges for K=1,2,4,8 in order and the largest of these across the sample. At 2048 the means are 7.80,193.84,206.43,160.93 bits. The maximum is 224. These are log branch counts on the true path, not measured times or counts over a whole search tree.

## FOUR-151 · Splitting a code without advice

The two chances in FOUR-146 can be scheduled while writing a message. For a self-orthogonal code C of dimension d on sites P, choose an information set I deterministically. Assign floor(2|I|/3) sites in I to D and the rest to E. Encode by indexing the subsets of the prescribed size. The surviving dimensions after forcing E sites to zero for the D subcode and vice versa are at most 2d/3 and d/3+1. Choose information sets J and K for those two subcodes in P outside I. These exist because that complement separates all of C. Partition P outside I by membership in J and K, and put floor(2l/3) sites of each resulting cell of length l into D. This leaves dimensions at most 4d/9+O(1) supported on D and d/9+O(1) supported on E. The receiver sees the first choices on I and can reconstruct J and K before reading the other choices.

These five cells need no external selection table. A cell carries floor(log₂ binom(l,floor(2l/3))) bits, using the first subsets in an agreed order. Their total is |P|H₂(2/3)−O(log(|P|+2)) or greater by the binomial mode bound. For a fixed budget take the minimum guaranteed total rounded down and pad any unused tail with zero bits. Adaptive cell sizes present no ambiguity since the receiver knows each size before it reads the corresponding bits.

Run python3 -B quota.py. For n=16,64,256 the test shortens the self-dual folded code generated from mask 1 to all sites except the first and makes 100 seeded selections per length. It checks the computed dimensions and recovers all five subset indices. In quota.txt the columns are n, starting dimension and largest observed D and E dimensions respectively. At n=256 they are 127,56,15.

## FOUR-152 · Deterministic rate one at exponent 11/96

Use FOUR-140's power-of-two layout with q=4n and **two** strips of floor(√q) columns each. In strip one place free complementary pairs at rows 0,1 as before. In strip two place them at rows 0,k/4. Fill the other rows as in FOUR-138. Each strip uses contiguous column indices. The second choice does not change the length n fold z.

First encode just the counts z of groups of four sites, holding the column totals fixed. In each payload column use count patterns typical for fair balanced columns. Require the frequency of each count 0 to 4 to differ from binom(4,i)/16 by at most k^(−1/4), and the half-count frequencies for K=4,8 to obey FOUR-144's tolerance too. All these statistics depend only on z. The same falling-factorial argument applies because all groups have bounded size. Index these column patterns separately by enumerating at most 2^k possibilities per column. Their number is at least 2^(k H(Binomial(4,1/2))/4−o(k)): a typical count pattern has at most ∏ binom(4,z_i) realizations, whose log per group is within o(1) of 4−H(Binomial(4,1/2)). Here H denotes entropy in bits.

Choose strip one so lists up to length n are short. The FOUR-143 argument applies to these levels because all frequencies used have order dividing n. Regardless of the eventual arrangement inside the groups, each such value is fixed once z is fixed. Strip two is invisible there. Use a cap 2^floor(r/2) for the lower levels. Once the payload has been arranged, use strip two to bound the **additional** log list charge from orders dividing q but not n by the remaining r−floor(r/2) bits. Its multiplier is a shift times 1−x^n and is nonzero at every such order. FOUR-138's argument again applies. Therefore the entire list cap 2^r holds. In implementing the second test it suffices to check list sizes directly. The first-stage lower lists are determined by the fold and column sums alone. They may also be tested with the fixed pruning rule below, which can only shrink them.

Here is the arrangement inside the payload. Let f=z mod 2, P the payload sites with z=2, and C the length n self-dual code F of FOUR-147 shortened to P. This is a folded code, not the autocorrelation vector. Its dimension d is at most |P|/2. A group of four is partitioned into its two opposite pairs. At z=2, four patterns give one occupied cell in each pair (D), and two patterns put both in one pair (E). Use FOUR-151 on P, then select the appropriate internal pattern per site. Since H₂(2/3)+(2/3)·2+(1/3)·1=log₂ 6, this retains log₂ 6 bits per such group up to sublinear total loss. At counts 1,3 use two bits each. Thus the second stage restores the remaining conditional entropy. All bit budgets may use worst-case typical counts with o(q) padding. The combined rate tends to one. The chosen arrangement depends on z, which the decoder obtains again from the recovered blank word.

For the search bound all errors below are o(n) in dimensions. Nonpayload sites affect site counts and shortening dimensions by at most o(n) after f is fixed. There is no need to assume the paired rows insensitive to a change in f: the quota rule uses the **actual** f after strip one, which strip two preserves. We have |P|=3n/8+o(n), d≤3n/16+o(n). The shortened dimensions on D and on E within P are at most n/12 and n/48 respectively, up to o(n).

* K=1. Apply the deterministic rank inequality in FOUR-147 to the length 2n parity mask folded to f. Its singles count is n/2+o(n), doubles and empties each n/4+o(n). The doubles have dependency at most n/12+o(n) by the quota rule. For all empties together use self-orthogonality, giving at most n/8+o(n). Hence the charge is at most n/4+n/12+n/8+o(n)=11n/24+o(n).
* K=2. In the first round the inactive positions have z=0,4, totaling n/8+o(n). Their supported row dimension is at most n/16+o(n). The nullity is therefore at most 7n/8−n/2+n/16+o(n). In the second round only E within P and possible nonpayload positions remain active. Their nullity is at most n/48+o(n) by FOUR-151 and the codimension-one passage from F to W⊥. Together the bound is again 11n/24+o(n).
* K=4. Active fractions sum to (254+206+2)/256 by the fair half-count probabilities in work.txt and typicality. FOUR-142 gives at most 231q/2048+o(q), less than 11q/96. At K=8 the first three fractions are at most one and the last at most 2/65536 plus slack, which also suffices. For larger K use FOUR-148's deterministic bound.

Cap the cumulative charge before branching, allowing the stated vanishing slack (a constant times the typicality tolerance and nonpayload fraction plus rounding). The real path satisfies these bounds. By the same path and enumeration argument as FOUR-144, time is at most **2^(11q/96+o(q))** with polynomial space. The derivation gives a uniform construction. The faster bound of FOUR-149 still uses advice. The quota test exercises the new selection primitive separately.

## FOUR-153 · An estimate that survives partial choices

Here is a deterministic substitute for random thinning. For a binary self-dual code of length 2d take two complementary information sets. In these coordinates its words are (v,Mv) with M invertible. If input coordinates I and output coordinates J are kept, the dimension of words supported there is

    |I| − rank M[J complement,I].

Give each coordinate a current retention probability. Define the potential by averaging the displayed quantity over **one common uniform threshold for all input coordinates and a separate independent threshold for all output coordinates**. A coordinate survives when its probability reaches the threshold. This takes only polynomially many exact rank calculations by sorting the probabilities.

As a function of one probability with all others fixed, this potential is concave and 1-Lipschitz. For a fixed opposite threshold the dimension gain from including that coordinate is zero or one. It is nondecreasing as the other retained set grows by submodularity of matrix rank, or simply by inclusion of available witness words using that coordinate. As the threshold rises the other set shrinks, so the marginal gain decreases. Integrating gives the claim. Thus if a random choice updates only one probability at its correct conditional mean, expected potential cannot increase. At the end it is the actual dimension. The same argument works when one decision changes several different potentials, with at most one probability changed in each.

At common probability p the potential is p²d by invertibility. With high probability a+b on a subset H and a elsewhere (0≤a≤a+b≤1), it is

    a²d + ab |H| + b² dim(code shortened to H).

Indeed either threshold keeps all, just the high sites, or none. Keeping one full side and one high side contributes the size of that high part. A missing side forces zero. The result saves information about two different retention probabilities lost in the maximum-probability bound of FOUR-148.

Run python3 -B potential.py. It checks all binary decisions in coordinate order on three length-eight self-dual examples, with retention probabilities alternating 3/4 and 1/4. In potential.txt each packed-row matrix is followed by its initial potential and true expected surviving dimension under independent choices. The identity case gives equality 5/4. The other two bounds are strict.

## FOUR-154 · Encoding through a bounded number of rank tests

Suppose a stage consists of independent fair choices from alphabets of a fixed power-of-two size. At most a fixed number of costs are tracked, each a supermartingale under the choices with bounded one-step change. Group L successive symbols into a chunk. For each cost the chance of increasing by more than L^(3/4) is at most exp(−c√L) by the bounded-difference martingale inequality, uniformly in the past. For large L at least half of the possible chunks therefore pass every test. Enumerate lexicographically and carry all but one bit of the raw chunk capacity by using only the first half of all possibilities counted in the passing order. A receiver knowing the past can repeat the enumeration. Over O(q/L) chunks this loses O(q/L) bits and permits only O(q/L^(1/4)) total upward deviation. Any final incomplete chunk can be fixed with O(L) slack. Linear counts are controlled on both sides by tracking their conditional expectations and their negatives. FOUR-153 supplies the other costs. This argument needs no shared random table.

## FOUR-155 · A uniform construction beating the advice bound

On power-of-two lengths the exponent in FOUR-149 can be reached and improved **without advice**. A uniform rate-one construction takes time at most

    2^((13411/131072)q + o(q))     (coefficient about 0.102318)

and polynomial working space. The following details specify the encoding order, conditioning and the charges responsible for this bound.

### Leave the parity masks unchanged

Keep the marker and header of FOUR-140. Use two disjoint strips of floor(√q) consecutive columns apiece. In the first, put a free bit and its complement at rows 0,1 and repeat both at rows k/2,k/2+1. In the second, use a free bit and its complement at rows 0,k/2. Fill all remaining strip entries by fixed bits to give the prescribed column sums. The first multiplier is a shift times (1−x^b)(1+x^(q/2)), nonzero at orders dividing q/2 but not b. The second is a shift times 1−x^(q/2), nonzero at order q. Neither alters any group parity at lengths dividing q/2. Use both strips after writing the payload. Conditioning on the other strip at each order gives exactly the expected log-list argument of FOUR-143. The deterministic search tries at most 2^(2 floor(√q)) pairs.

### Three stages of bits

Let g be the parity mask of groups of eight (length q/8), and f the parity mask of groups of four (length q/4). Groups are residue classes, so each g site combines two f sites. Process payload columns separately in the same fixed order at every stage. Reserve R=ceil(k^(7/8)) whole eight-site groups per payload column for balancing. All estimates concern sufficiently large k, with R<k/8. The reserve and nonpayload columns together cost o(q) sites.

1. Write the g bits outside the reserve almost freely. Use FOUR-154 with chunks of order k sites (one chunk per column) to keep the number of ones within O(k^(3/4)) of half. Choose the reserve g bits deterministically with total column parity k/2 modulo two. Fix all reserve f bits consistently. The strip, marker and blank header parities are already fixed. Thus g is known and has odd total.
2. For each nonreserved g site choose the first child parity by one fair bit, determining the second by XOR. Use the chunk rule again to control f's weight near half and the K=4 costs below. Each choice updates conditional probabilities at just one g site. Now f too is known with odd total.
3. At each nonreserved f site select one of eight four-bit strings of that parity, carrying three raw bits before chunk loss. Use the chunk rule to control all K=1,2,4 costs below and the payload column weight. The latter has conditional expectation two per group for either parity. Process the four-site strings individually in the conditional calculation. This changes at most one position in each cost, including the eight-site costs from stage 2, whose final indicators are now determined. For K=8 also track occurrences of the last active round on sixteen-site groups. Conditional on the four prescribed parities there are at most two successful strings out of 8⁴, enough for the K=8 bound. Ignore groups touching reserved or nonpayload sites in these estimates, charging O(1) per such site.

The reserve must now supply 4R+O(k^(3/4)) ones per column with the correct parity. Each of its 2R four-site groups allows either 0,2,4 or 1,3. Their sum ranges by twos from at most 2R to at least 6R, so the choice exists. Use the lexicographically first such filling. Every earlier parity remains unchanged. The receiver reads the final blank word, extracts parities and replays the three stages in order. Each nonreserved group of eight supplies exactly 1+1+6=8 raw bits, with O(1) loss per column. Thus the rate tends to one.

### Costs and branch caps

In all the following estimates, a conditional probability is computed under the independent, unfiltered choices of the current and future stages. Chunk selection then enforces the bounds deterministically. For an eight-site event, conditioning on its g bit, then the child parities and finally their two four-bit strings gives precisely these successive conditional probabilities. Within a column the number of distinct tracked quantities is bounded independently of k. Across columns continue the global potentials from their current values. Total slack O(q k^(−1/4)) from the chunks plus O(q k^(−1/8)) for omitted sites is o(q). Omitted coordinates can have fixed probabilities zero in shortened-code tests, with at most their count added to the final dimension. Alternatively hold their nominal probabilities fixed throughout and pay the same Lipschitz cost.

For K=1 put n=q/4. On the even positions of f (meaning f_i=0), the two opposite pairs are either both odd or both even, each with probability half. These are D and E in FOUR-147. Their two potentials for the self-dual F associated to f each start at most (1/2)²(n/4+o(n)) because shortening to those sites costs dimension at most half their number. Track their counts as well. The deterministic inequality of FOUR-147 gives charge at most n/4+n/8+o(n), or 3q/32+o(q).

For K=2, the inactive set in round zero and the active set in round one each have retention probability 1/4 on f_i=0 and zero elsewhere. Their potentials are at most n/64+o(n) each. Track also the active counts. FOUR-148's rank subtraction and codimension-one argument give total charge at most (3/8+2/64)n+o(n), or 13q/128+o(q).

For K=4 put N=q/8. On g use three potentials for the self-dual extension of its paired rows: inactive sites in rounds zero and one, active sites in round two. Track active counts by conditional expectations. The probabilities in work.txt apply because the raw choices produce fair strings conditional on g. The first and last potentials are each at most N/(4·64²)+o(N). For the middle one the probabilities are 17/64 on g_i=0 and 1/8 otherwise. Hence its potential divided by N is at most

    a²/2 + ab/2 + b²/4 + o(1),    a=1/8, b=9/64,

by FOUR-153 and self-orthogonality on the higher-probability half. Thus total charge divided by q is at most

    (254/256 − 1/2 + 206/256 − 1/2 + 2/(4·64²)
       + a²/2 + ab/2 + b²/4)/8 + o(1) = 13411/131072 + o(1).

At K=8 bound three rounds by full activity and the last by fraction 2/8⁴ plus slack. At larger K use FOUR-148. Both bounds are smaller. Apply the cap before branching at every step. For instance allow an additional q k^(−1/16) charge above the stated leading bound for sufficiently large k. It absorbs all stated errors. Chunk enumeration costs 2^O(k) times polynomial work. The remaining search and list-index procedure is exactly FOUR-144's. This supplies the uniform complexity claim.

## FOUR-156 · A finite three-stage writer and reader

Run python3 -B stage.py with the local Python modules. At q=128,k=16,b=8 use a marker of packed value 511, one candidate bit in column 1 and one column per strip at 2 and 3. The four payload columns each have weight eight. In each column a two-bit index selects one of the four child parity patterns 5,10,3,6, low site first. The first bit group determines both the eight-site parities and then their four-site refinements (the first two patterns give both parent parities zero, the last two give both one). The other two possible weight-two patterns are omitted here.

At each of the four payload columns, classify its patterns by which of its two even-parity groups contain one occupied site in each opposite pair. These give four possible classes. Keep the two minimizing the sum of the two FOUR-153 potentials for double and empty positions. Use known retention indicators for processed positions including the current trial, probability 1/2 for pending even-parity payload sites, and zero outside. Break ties by packed class number. One bit chooses a retained class and eight bits select among its first 256 column patterns. The receiver recomputes the same decisions in order. In total there are 44 input bits. This finite heuristic uses the potentials to rank options directly, separate from the asymptotic chunk thresholds.

The writer tries the four strip settings in order until the blank list has at most two entries. It can report failure if none qualifies. The receiver uses the candidate header and inverse of sampling_error to obtain blank overlaps and unfolds 8→16→32→64→128 by FOUR-142. Each level checks compatibility with the fixed and strip columns. At full length take the indicated lexicographic candidate and invert the payload choices. This code exercises the two-strip layout and conditional matrix calculations, without the large-length charge caps.

In stage.txt each line gives input, (strip setting, blank list size, candidate number), ring and recovered input. All 16 tested words, including zero and the largest 44-bit index, matched. All succeeded on the first strip with a singleton list, leaving the other strip settings and the nonzero candidate bit unexercised. The first import during setup hit an indentation error while adding a main guard to potential.py. Correcting the guard allowed the demonstration to run.

## FOUR-157 · Forcing a two-candidate test

Run python3 -B stageshift.py. Take a case with a singleton blank list under the FOUR-156 constraints, then explicitly admit the half-turn of that candidate too. The two blank profiles are identical and the two words differ because the marker pattern is not invariant under an eight-row shift. The column sums are unchanged. Order the pair lexicographically, use the header to select either orientation, and normalize by the marker when reading the 44 original bits. The strip setting is now also supplied as two input bits and read back from the normalized strip columns. This control mode requires a singleton before adding the rotation.

In stageshift.txt all eight combinations of the three added bits passed with one seeded payload per combination. The columns are the three-bit number, complete input index, ring and recovered index. Neither this nor FOUR-156 exhausts the 44-bit space. The 47-bit guarantee for 64 cells in FOUR-108 is a separate construction.

## FOUR-158 · Independence survives every doubling

Here is a polynomial-time family with a simple test on a short base. At even length b, prescribe a binary parity vector p and a set J of variable columns. Suppose the paired shifts of p at lags 1 through b/2−1, restricted to J, have full column rank. For q=b·2^a let the word have column parities p modulo b and be known outside J. At every doubled fold the corresponding paired system on all the variable sites still has full column rank.

To see this, a candidate kernel vector v at length 2n satisfies the equations at all lags because reflection repeats them and lags zero and n vanish. Fold both v and the parity vector to n by summing opposite entries modulo two. Cyclic convolution commutes with this fold, giving a kernel vector downstairs. By injectivity it vanishes. Hence v is a duplicate of a length n vector. The original equations for a duplicate are exactly the downstairs equations for that vector against the folded parity, by pairing opposite terms. It too vanishes. This induction needs no assumptions on which lift of the parity vector occurs.

The sufficiency test alone leaves the original FOUR-156 layout undecided. In stagebounds.txt the 256 child parity choices at strip setting zero give nullities 1,1,2 on all four variable columns at lengths 8,16,32 respectively (run python3 -B stagebounds.py). The test ignores interval and other exact restrictions.

## FOUR-159 · Recovering the column weights as well

Take an even b≥4, k=2^a≥2 and q=bk. Put a single marker at site zero. In columns 1 through b/2−1 choose **any even-weight pattern** of length k. Leave the rest zero. The base parity is one at zero only, so its paired shifts restricted to these columns give the identity. Every column carries k−1 independent message bits, closing with the parity bit.

The total weight is below q/2, so E(1) recovers it uniquely. Fold the overlaps to b as in FOUR-142. Starting from the prescribed parities, recover the column sums one binary place at a time. If the current vector is z and the next correction is 2^t v with t≥1, subtract the cyclic autocorrelation of z from the observed one, divide by 2^t and reduce modulo two. The quadratic term drops and the same paired system gives v. Here it is the identity. Continue through the bit of value k. Then unfold by FOUR-142, including every variable position in the linear system, starting the first halves at zero there and using known first halves elsewhere. FOUR-158 guarantees a unique solution at each bit. This is a deterministic polynomial-time reader with no candidate search. As both b and k grow its rate tends to one half.

## FOUR-160 · Two nested layout tests

Run python3 -B inherit.py for the initial constant-weight version (k/2 even, known sums) and python3 -B paritycols.py for unrestricted even weights. In inherit.txt and paritycols.txt each row gives b,k, number of supported words, number tested via SAMcalc and inversion. Both exhaust q=16,24,32 and test ten seeded words each at q=40,64,128. At q=128 the second carries **49 bits** by direct placement, compared with 8235430000000 choices at constant weight. The guarantee follows from the rank argument. This is a different layout from the finite heuristic of FOUR-156.

## FOUR-161–164 · What happens at exactly half the columns?

With b=2h even, let J contain h and one representative from each pair j,b−j for 1≤j<h. Take k=2r a power of two, q=bk and any binary mask a with column parities e₀. The paired equations of FOUR-158 on all sites of J have a remarkably simple nullity d. It is always at least min(2,r). With the h column uniformly random of even weight, all other columns fixed, its law is

    d = min(r,2+G),   Pr(G≥i)=2^(−i), i=0,1,…

**Scalar reduction (FOUR-161).** In the binary cyclic polynomial ring of length q write y=x^b, t=1+y and u=y+y⁻¹=t²/y. Each column lives in R=F₂[t]/(t^k), free with basis 1,t over S=F₂[u]/(u^r) by distinct leading powers. Reflection * sends t to t+u. The equations are T(v)=a* v+a v*=0 for v supported on J. For B=a* v retain the ordinary outputs T_j on J except h, one per pair. The h output is B_h+y⁻¹B_h*. For B_h=c+t f this equals t*(c+u f), where t* denotes reflected t. Multiplication by t* on S is injective. Retain c+u f. At zero the output is u times the t coefficient of B₀.

Leave zero aside and append the t coefficient of v_h as one more output. This square S-linear map is invertible. Modulo u the constant parts recover every input constant because a reduces to 1 modulo t and the opposite ordinary columns of v vanish. Then the prescribed t coefficient at h and ordinary t outputs recover all remaining coefficients since multiplication by a* acts as identity on tR modulo t² and the reflected ordinary inputs are absent there. Thus the determinant is a unit. Set the appended output to one and the others to zero to get a generator V, with V_h=t modulo t² and V_j=0 modulo t² elsewhere. Every solution before imposing zero is sV for s in S. The last equation is sλ=0 where

    λ = trace(Σ a_j* V_j),  j in J,   trace(c+t f)=u f.

All products lie in t²R=uR, so λ lies in u²S. The nullity is its u-order capped at r, including r for zero.

**Fair coefficients (FOUR-162).** Add u^l y^i to a_h with 1≤l≤r−2. The generator changes by a multiple of u^l in all columns, by invertibility. After dividing this change by u^l the ordinary right sides have zero constants since the old generator lies in tR. The normalized h right side also has zero constant since c+t f in tR implies c+u f in uS. Thus the change lies in u^l tR. Its contribution to λ lies in u^(l+2)S because each new a_j is in tR on J. The direct contribution from the old generator is u^(l+1) modulo u^(l+2). Taking i=0, the perturbations are independent binary directions. On each coset of their span the coefficients of degrees 2 through r−1 occur exactly once by triangularity. This gives the law. In particular y+y³=u y² toggles d=2 versus d>2 for k≥8. Reduction to smaller dyadic folds preserves the normalized generator by uniqueness and truncates λ. Minimum nullity at k≥8 therefore persists at every fold.

**Two pins (FOUR-163).** At k≥4 the two solutions u^(r−1)V and u^(r−2)V are independent on column h rows 0 and 2. The first gives all ones there because t^(k−1) is the all-ones polynomial. The second has leading term y^(2−r)t·t^(k−4). The last factor sums all y^(4j) for 0≤j<k/4. Its adjacent pairs after the even shift cover exactly one of rows 0,2. Corrections in t^(k−2)R have equal values on both rows by period two. Thus pinning those rows cuts d by exactly two. At k=2 pin row zero alone to remove the one dimension.

**Census (FOUR-164).** Run python3 -B critical.py. For each b=2,4,6,8 and k=2,4,8,16 one seeded setting of the other columns is held fixed. All even h columns are checked for dimension loss and, when k≥8, toggle. At k=16 counts from d=2 to 8 are 16384,8192,4096,2048,1024,512,512 for every b (critical.txt). Binary rank here is an additional Python operation.

## FOUR-165–166 · Paying for the two pins

For k≥8 use FOUR-159 with J=1 through h including h, b even ≥2. Give column h weight k/2. In the even rows group i by v=i mod 4 and the largest power of two dividing i−v, using a separate label for zero. Put ones at 0 and 2, zero at the two other singleton groups and half ones in each larger group. This fixes k/4 even-row ones. Among odd rows put opposite bits at 1 and 3, and k/4−1 ones elsewhere. Choose the orientation of 1 and 3 by FOUR-162 for minimum nullity. The weight stays below q/2. At the base, the extra column sum is known. At each split from m rows to 2m, the required first-half counts for rows 0 and (when present) 2 are sums over whole groups modulo 2m. For m=1 use the even total. Thus FOUR-163 gives unique bit lifts at every stage. The exact number of inputs is

    2^((h−1)(k−1)) binom(k/2−2,k/4−1) ∏ binom(|group|,floor(|group|/2)).

For fixed b this carries q/2−O(log² k) bits since each central binomial loses at most log₂(size+1) bits. Standard lexicographic subset ranking suffices.

The initial one-singleton correction failed the weight assertion at k=8 (pinned_initial.py, pinned_initial.txt). Filling both 0 and 2 corrected the count. Run python3 -B pinned.py for ten seeded SAMcalc recoveries each at (b,k)=(2,8),(2,16),(2,32),(4,16),(8,16),(2,64). All sixty matched. Output pinned.txt reports supported counts, including 2814749767106560 at (8,16).

## FOUR-167 · One known track leaves at most two completions

Here is a shortcut for FOUR-139. Let n≥4 be a power of two. The even and odd binary tracks X,Y have odd weights. Given X and the overlaps, Y has at most two possibilities. With its even-index parity supplied it is unique. The argument also works when the overlaps come from a scan and the lighter weight branch is specified by the layout.

First, an integer explanation. In FOUR-139 write A=W−z⁻¹W*. On each nontrivial order its square is fixed and the two choices differ by a sign. W has odd mass. Therefore the even-index sum of A is odd, and at every even divisor d some residue sum of A modulo d is odd. Align two candidates by reflecting W if needed to match the highest layer. If d<n is the largest order still flipped, the change of W at that order is up to sign the projection of A onto order d. This projection is the difference between the averages modulo d and d/2. Multiply the whole change by n/(d/2). At a residue with odd parent sum the d layer now has odd value. For the next lower layer its parent denominator is larger, so this descending argument needs correction (FOUR-170). Instead align the lowest sign. At the first disagreement d≥4 fold to length d. Lower layers agree and higher ones disappear. The change of folded W is the order-d projection of folded A up to sign, with some half-integral entry since some parent sum modulo d/2 is odd. This contradicts integrality. Only global reflection remains. It exchanges even and odd masses of W. Since X has odd mass, the two choices have different even-index parity on Y as well. X is invertible by FOUR-139.

## FOUR-168 · Four binary roots, no number field computation

There is a shorter executable route. Reduce FOUR-139's quadratic modulo two. Squaring is linear by Frobenius. In F₂[z]/(z+1)^n the coefficient M=W+z⁻¹W* has order exactly one at z=1. Its value there vanishes and its derivative equals W(1)=1. The homogeneous equation v(v+M)=0 has precisely four solutions. If v has order above one, v+M has order one and v must be divisible by (z+1)^(n−1). If v has order one exchange the factors. A unit cannot occur. The last power is the all-ones vector, so the kernel consists of 0,M and their complements.

Divide each affine root by X*, a unit. Complement pairs remain complement pairs because X has odd mass. The weight of Y follows from the zero overlap minus the known weight of X. It is odd, hence different from n/2. It selects at most one from each pair. Adding M to W toggles even-index parity after division, since modulo z²−1 the polynomial M is 1+z and multiplication by an odd-mass unit preserves this. Complementing leaves this parity alone. This establishes the direct reader with just a binary linear solve and two tests.

## FOUR-169 · Two check bits replace the dyadic zero layout

Swap the track roles and take the odd track to be a lone marker at index zero. Put arbitrary data at even-track indices 2,…,n−1 and choose indices 0 and 1 so the even-index population is odd and the odd-index population even. The track weight is at most n−1 and total weight at most n. The scan therefore determines weight without an extra bit. The odd overlaps M_j=C(2j−1) measure X_j+X_(1−j). The quadratic constant is z XX*, with coefficients C(2j−2)−[j=1]. The change in reflection offset leaves the derivative calculation unchanged. Only two check bits are required, giving **n−2 independent data bits on 2n sites**. FOUR-50 optimizes fixed zeros under a different constraint.

Run python3 -B oddpair.py. In oddpair.txt the columns are n, capacity in words and number recovered. The test exhausts n=4,8,16 and checks twenty seeded inputs each at n=32,64,128. All matched, including the 126-bit messages. SAMcalc supplies the sampling errors and rational matrix inversion. Python supplies binary elimination absent from the menu.

## FOUR-171–172 · Why average list cost is misleading

Keep the known odd-weight X and dyadic n≥4 of FOUR-168 but allow arbitrary Y. Write s for the order of M at z=1 capped at n. The binary nullity is exactly

    d=min(s+1,n/2).

Indeed for s<n/2 the two factors v and v+M must have orders s and at least n−s in either order. The kernel consists of two cosets of the dimension-s ideal of multiples of (1+z)^(n−s). For s≥n/2 precisely the multiples of (1+z)^(n/2) work.

For uniform Y the product W is uniform since X* is a unit. Hence M is uniform on the n/2-dimensional subspace fixed by reflection i↦−1−i, by independent pair sums. Writing t=1+z and u=z+z⁻¹, a basis is (1+z⁻¹)u^j for 0≤j<n/2 by symmetry and distinct orders 1+2j. Thus s=1+2j has probability 2^(−1−j), with remaining mass 2^(−n/2) at n. With m=n/4, summing the geometric tails gives

    E[d]=4(1−2^(−m)),     E[2^d]=3·2^m−2.

A typical small linear ambiguity coexists with exponential mean enumeration cost. These are binary candidates before weight and exact overlap checks. Run python3 -B rootlaw.py for all W through n=16 starting at 4, then 500 seeded words at each of 32,64,128. Output rootlaw.txt gives ((s,d),count). At n=16 exactly 8192 words reached d=8.

## FOUR-173–174 · Fifty percent more addresses

For the single marker of FOUR-169 and n≥8 retain all odd-weight inputs. Also permit even-track words satisfying three binary checks. Let p_j be the even-track population parity at indices j modulo four. Require

    p₀=0, p₁=1, p₂+p₃=1 mod 2.

These 2^(n−3) additional messages have even weight at most n−2 and are distinguished by weight parity. Their pair-sum polynomial M has odd folded counts in every class modulo four since reflection pairs 0 with 1 and 2 with 3. Thus M reduces to (1+z)^3 modulo (1+z)^4, giving s=3. By FOUR-171 the sixteen binary roots are the true track and its reflection each translated by the ideal of order n−3. Every ideal vector is periodic modulo four since multiplying by 1+z⁴ annihilates it. Each class has even size and an odd number of sites with exact pair sum one. At some site in each class the pair sum is therefore zero or two, fixing that bit. This forces the periodic change to vanish in either orientation. The p₀ check selects the orientation. In total the scan carries 3·2^(n−3) messages with at most sixteen roots examined.

The initial swapped-track implementation used reflection −1−i for the checks and 1−i in the reader. This gave multiple survivors at n=8 (extra_initial.py). Using 1−i throughout resolves the mismatch. Run python3 -B extra.py for n, number of messages, number checked for distinct placement and number checked through the SAMcalc reader. All 96 at n=8 and 100 seeded messages each at n=16,32,64 recovered. All 24576 placements at n=16 were distinct (extra.txt).

## FOUR-175–176 · Almost every reflection pair carries an address

Let n≥4 be dyadic, d a dyadic divisor with 2≤d<n and L=n/d. Keep the lone odd-track marker and write on the even track X. Pair each even index i of X with 1−i modulo n. Group the pairs into d/2 blocks by i modulo d. Record a singleton bit if the pair differs. Require no block entirely singleton and at least one block with odd singleton count. At the first singleton in block order put zero on the even side. Then the exact number of addresses is

    N(d)=2^(n/2−1) [(2^L−1)^(d/2)−(2^(L−1)−1)^(d/2)].

Each allowed singleton mask leaves one bit per pair except the orientation bit. An odd block prevents both constant tracks. The scan recovers weight on the lighter branch including equality. Its exact pair sums give the singleton mask M modulo two. Since M folds nontrivially to length d, s<d in FOUR-171. Hence every binary root differs from X or its reflection by a multiple of (1+z)^(n−d), periodic modulo d. Each class contains some fixed bit by the first restriction. This kills the periodic correction. The first singleton chooses the orientation. Append these fixed bits directly to the linear equations, avoiding all candidate enumeration.

At d comparable to √n the excluded fraction relative to 2^(n−1) is at most (d/2)2^(−L)+2^(−d/2), by a union bound. The writer and reader run in polynomial time. Rank blocks in even then odd parity order using their upper L−1 bits within each part. Count suffixes of length k by (2^L−1)^k, subtracting (2^(L−1)−1)^k if an odd block is still required. The remaining pair bits are a binary integer.

Run python3 -B almost.py. Output almost.txt lists n, maximizing d, whole bits, excluded fraction and trial count. It tests all addresses at 4 and 8, then endpoints and eighteen seeded addresses per size through 4096. Ranking and placement ran throughout. SAMcalc scans and linear recovery ran through n=128. At n=4096 the formula loses only about 2.33·10⁻¹⁰ of the reflection budget.

## FOUR-177 · Sharp exponential scale of the missing addresses

For the same geometry allow **every** binary X. Write P(n) for the number of distinct exact scan profiles. Then along dyadic n,

    2^(n−1) − P(n) = 2^(n − (1+o(1)) F(n)),
    F(n) = min over dyadic 2≤d≤n of [ 2n/d + (d/4) log₂(n/d) + d/4 ].

Here the last d/4 is a convenient regularizer at d=n. In particular F(n) has order √(n log n). The whole-bit optimum is **n−2 eventually** by FOUR-175. The restriction to the single-marker geometry matters.

To count, first use overlaps. Write A_i=X_i−X_(1−i). Across the n/2 even indices these variables are independent under uniform X, with probabilities 1/4,1/2,1/4 at −1,0,1. Reflection negates A. As in FOUR-40, exact pair sums and overlaps allow only sign choices on the dyadic order layers. This argument needs no pins. Count words admitting another solution outside their reflection orbit.

Align the sign at order n by reflection, taking either orientation if absent. For another solution A′ put B=(A−A′)/2 and C=(A+A′)/2. Each is nonzero, with disjoint frequency layers. Each position belongs to at most one support since pair sums fix the magnitude. Take d<n the highest active order of B. Thus B is d-periodic. For each reflected pair of classes modulo d on which B is nonzero, A is fixed at opposite constant signs throughout their L=n/d entries per class. Call these occupied pairs.

If there is just one occupied pair, B is nonzero on every nontrivial order through d. Indeed its two indices differ by an odd number, so their powers of any such primitive root differ. Hence C folds to zero at d, including the automatic zero mean. For a prescribed occupied pair and sign the probability is exactly

    4^(−L) b_L^(d/2−1),     b_L=binom(2L,L) / 4^L.

The central binomial factor counts a zero sum of L independent differences of fair bits. Conversely this event supplies a collision by negating B, unless C vanishes identically. That exceptional subset has probability at most 2^(−n/2) before conditioning. The changed word is binary by switching the occupied pairs, and all overlaps agree by frequency separation.

For at least two occupied pairs d≥4. Group the d/2 even residue classes into d/4 sibling pairs separated by d/2. Since C has zero order-d layer its sibling sums agree. Prescribe two occupied classes and their signs, paying 4^(−2L). Ignore their at most two sibling groups. In every other group, the difference of the two A sums must be divisible by L because B is constant on classes. The probability is at most 5 b_(2L) by the five possible multiples and the central binomial maximum. It is also at most 1/2 for L≥2 dyadic since evenness is necessary. These events are independent across the remaining groups.

For clarity, the one-pair negative logarithm is 2L+(d/4)log₂ L+O(d+log n) by central binomial estimates. The two-pair bound gives at least 4L+(d/8)log₂ L−O(d+log n), the same leading expression at d/2. Both costs are bounded below by a positive constant times L+d up to an additive constant, using b_L≤1/2 and the evenness bound. Only d=O(√(n log n)) can compete, by trying a dyadic d near √(n/log n) in the formula. In that range log L is of order log n so a competitive d is actually O(√(n/log n)). Thus all displayed error terms there are o(F). Polynomially many choices of d, pairs and signs cost O(log n). The minimum is attained away from both endpoints, so the single-pair construction applies. This establishes the claimed exponent for the ambiguity probability.

Finally reflection alone gives 2^(n−1)+2^(n/2−1) orbits. A profile containing two or more orbits loses at least a quarter of its word count in merging those orbits, and at most its word count. The only weight exceeding the lighter branch occurs for the all-ones X, affecting at most one profile. This transfers the exponent to the scan deficit.

## FOUR-178 · Exact whole-bit transition

The optimum is n−2 for **every dyadic n≥16**, and n−1 at 4 and 8. For n≥32 use FOUR-177 with d=8. The prescribed event has probability 2^(−2L)b_L³ with L=n/8≥4. The elementary bound b_L≥1/(2√L) follows by induction from b_(L+1)/b_L=(2L+1)/(2L+2). At L=4 the event probability is at least four times 2^(−n/2), and the ratio grows thereafter. Removing C=0 leaves at least three times 2^(−n/2). The orbit loss therefore exceeds the reflection surplus. FOUR-175 with d=4 gives at least 2^(n−2) addresses for every n≥8 by substitution. Run python3 -B optimum.py for an independent exhaustive jump-signature census at n=4,8,16 (optimum.txt). In that order the profile counts are 10,134,32390. Jump equivalence follows from FOUR-01–05.

## FOUR-179 · Three fixed ones recover another whole bit

Let n≥64 be a power of two. Keep the entire even track fixed with just three ones at track indices 0,1,3, so X=1+z+z³. The variable odd track Y carries **n−1 whole bits**, the most possible for any fixed track. Unlike FOUR-63 the writer uses an enumerative code. At n=64 this gives 63 bits in 128 cells.

Use FOUR-139's W=YX*, M=W+z⁻¹W*, A=W−z⁻¹W*. Impose three tests.

1. Y is nonconstant on every residue class modulo eight.
2. M has some odd coefficient after folding to length eight.
3. Y(11) is nonzero modulo 17.

The first rule keeps total weight below n so overlaps are recovered. Under independent fair bits its failure probability is at most 16·2^(−n/8). The second fails with probability 1/16 since X* acts invertibly on binary eight-folds and four reflected pairs must agree. The third fails with probability at most 1/16 since 11²=2 modulo 17 and the bits of indices 0,2,4,6 have sixteen distinct subset sums. Thus at least 13/16 of all words survive for n≥64.

At each dyadic order A is known up to sign by FOUR-139. The signs at orders 16 through n must agree relative to any solution. For two solutions write B=(A−A′)/2, C=(A+A′)/2. These are integral because M is shared. They have disjoint order supports. For each order d≥16, the part missing that order folds at d to two equal halves, so at d/2 it folds to an even vector. Consequently its fold at eight is even. But A folds at eight to M modulo two, nonzero. Therefore the same part must be missing at every such order. This gives the linked signs without any hypothesis about the low orders.

Order 16 cannot reflect. Indeed 11 has order 16 modulo 17, X(11)=0 and X*(11)≠0. A reflected W′ would satisfy W′=z⁻¹W* modulo z⁸+1. Evaluation at 11 would make W′ vanish, contradicting the third test on Y′. Thus all orders above eight agree. Since X* is invertible over the rational cyclic ring by odd weight, Y′−Y is periodic modulo eight. Nonconstant binary classes force zero change.

## FOUR-180 · Optimality for any fixed track

For any nonconstant fixed X at dyadic n≥2, compare Y=X and Y=z⁻¹X. They are distinct and give identical R and M of FOUR-139, since W changes from XX* to z⁻¹XX*. For constant X use two shifts of a singleton Y. Thus the n-bit ceiling cannot be attained with one entire track fixed. Together with FOUR-179 this settles the optimum from n=64.

## FOUR-181 · Reproduction and cost

Run python3 -B asymmetric.py. The writer counts valid suffixes in residue-class order. Its state consists of position, eight parities, a residue modulo 17 and which symbols occurred in the current class. This is linear in n in number of states, with counts of at most n+1 bits. The reader uses FOUR-171. Test two forces s<8 so there are at most 256 roots before filtering. In binary arithmetic (X*)^n=1 by Frobenius, giving the inverse by repeated squaring. Filter candidates by the layout and exact overlaps. SAMcalc performs the scan, inversion and packed products. Python supplies the finite-state counts, binary elimination and direct verification.

Output asymmetric.txt lists n, exact number of addresses, fraction of all tracks and binary root counts in twenty tests per size (both endpoints and eighteen seeded addresses). Fractions at 32,64,128 were 0.303109,0.828697,0.882138 to six decimals. All sixty ranked and recovered exactly. The n=32 trial checks the algorithm below the stated capacity range.

## FOUR-182 · Both tracks now carry data in polynomial time

A single marker lets a repeated message disappear at high frequencies and return at low ones. For a dyadic ring of 4b cells, b≥4, the following polynomial reader carries **(log₂ 6)/4 ≈ 0.64624 bits per cell asymptotically**. This goes beyond the fixed-track ceiling. The rate-one result in FOUR-123 concerns information, and FOUR-138 uses an enumerator.

Here is a common derivation for L=2 and 4. Use tracks of length n=Lb, total length 2n. Write G=1+z^b+…+z^((L−1)b). On the even track put X=1+GZ with Z any b-bit message satisfying Z₀=0. On the odd track Y use columns j modulo b with L entries each. Allow all patterns except all ones. Fix columns 0 and b−1 to a one in the first row only. Column b−2 has its first entry set to make Y odd, the rest zero. This leaves

    2^(b−1) (2^L−1)^(b−3)

addresses by simple radix conversion. An initial idea was to vary the marker weight and read it separately. The periodic form lets every allowed pattern of Z carry data.

**High part.** Use FOUR-139. Reduce modulo G, so X=X*=1. The equation becomes

    Y² − M Y + z⁻¹(R−1) = 0 mod G.

The weight ambiguity changes all overlap coefficients by one common even integer Δ and disappears modulo G. In characteristic two G=(1+z)^(n−b), M has order one by odd track weights, and FOUR-168 gives exactly four roots. For each root a, write Y=a+2v modulo four. Substitute, subtract the known terms and divide by two. Multiplication by M modulo two has one-dimensional kernel, so each root yields zero or two lifts. Every lifted remainder gives column differences against the last row modulo four by polynomial reduction. Differences in {−1,0,1} are then exact. Any nonconstant column is determined, and a constant column must be zero.

Why is the correct Y unique after verification? Two solutions have the same M and R on orders greater than b. In fact their full M can differ by a constant vector, so define A=2YX*−M using each actual M. The two A arrays agree modulo two. Each has odd even-index sum since YX* has odd mass and reflection i↦−1−i exchanges parities. At each order above b they agree up to sign by the quadratic. The integral half-sum and half-difference cannot both miss an order above b, even different orders. Missing order d means folding to d gives equal halves, so the fold to two has even entries. The sum of the two arrays would then contradict the odd even-index sum. Hence all high signs agree. Accordingly Y′ differs from Y or its shifted reflection by a b-periodic vector. The reflected choice is impossible because at column zero it puts the singleton in the last row, violating the first-row pin even after adding a constant. The direct choice forces equality by the ban on all ones.

**Low part.** Fold to b and write T for folded Y. Subtract TT* and 1 from folded R, and T+z⁻¹T* from folded M. Divide by L and reduce modulo two. The common offset contributes Δ, hence zero. The equations left for Z have left sides

    Z+Z*,      TZ* + z⁻¹ZT*.

A homogeneous solution satisfies Z=Z* and (T+z⁻¹T*)Z=0. The latter multiplier has order one because T has odd weight. Thus Z is constant and its zero pin kills it. This establishes unique polynomial recovery. The live menu has no binary polynomial quotient solver. The programs combine SAMcalc packed products, sampling and inversion with Python binary linear algebra.

## FOUR-183–185 · From four rows to two

The preliminary version (FOUR-183, quarter_light.py) skipped heavy words and its last output column counted scheduled cases, including skipped ones. It required exact overlap agreement with the lighter weight. The correction (FOUR-184, quarter.py) compares after restoring the candidate's common offset. The proof above explains why neither linear system needs that correction internally. Also, allowing all-zero columns raises the four-row base from the preliminary 28 to 30.

Run python3 -B quarter.py and python3 -B half.py. In quarter_full.txt and half.txt the columns are b, addresses, actual checks and checks above half weight. At four rows all 120 addresses at b=4 and twenty each at b=8,16,32 recovered, including 19 heavy words overall. At two rows (FOUR-185) all 24 at b=4 and twenty each at b=8,16,32,64 recovered, including 13 heavy words. The larger tests include both endpoints and eighteen seeded addresses. At 256 cells the two-row formula already gives 159 whole bits.

## FOUR-186 · An extra matrix rank buys addresses

The next route uses the support and two sign channels of FOUR-66. Here n is dyadic ≥4, the support a has length 4n and the physical ring has 8n cells. Fold a modulo two to length 2n. Choose this fold f with even track a singleton at zero, odd track Y of odd weight w. Thus s=1+w single sites and t=n−w empty-or-double odd sites. The parity norm of f distinguishes Y up to at most four choices by FOUR-168 applied over the binary field. Use one chosen Y per norm when combining families.

Use FOUR-111's self-dual F generated by f and its paired shifts. Its restriction to words vanishing on the s singles is K. The projection of K onto either parity of sites is injective. Indeed F words have zero paired syndrome against f. For an even-only word V this gives V=V* and V(Y+z⁻¹Y*)=0 in track coordinates. For an odd-only word V the equations are V=z⁻¹V* and VY*+V*Y=0. Both imply V constant by the order-one multiplier argument, then zero by the singles. The same argument on words supported entirely on singles gives dimension one there for w<n. In detail subtract f to clear the sole even position if needed. A remaining odd-only word must be constant and misses a site. By self-duality dim K=n−s+1=t. Thus its t odd columns are a basis and its n−1 available even columns span.

Take an even basis and let r be the rank of the remaining even columns of K. Assign r independent remaining columns as doubles, all other available even positions as empties. Choose doubles freely among the t odd sites. Call the resulting double and empty sets D and E. No K-word is supported on D because E contains the even basis. Among the odd columns choose t−r extending the r chosen even columns to a basis. If j of these t−r are doubles, the dimension of K-words supported on E is at most t−r−j.

The duplicate and double-sum argument of FOUR-111 works without balancing. The two lifted ranks together are at least

    4n−s−2(t−r−j).

Indeed the lifted self-dual generator restricted to occupied sites has rank at least |D|+n−(t−r−j), and similarly on the complement with |E|. The paired rows contain the all-ones vector, so removing the extra generator a costs nothing on either side. The lifted mask has multiplicity one since it folds to f.

Orient the even singleton in a fixed way and all w odd singletons freely except one fixed odd singleton. Distinct choices of these orientations and odd doubles have distinct parity norms. Their differences in a are duplicates of odd-only vectors. Equality of norms would require zero paired syndrome against f, hence a constant odd track, excluded by the fixed singleton. Thus for this Y the exact lower bound on distinct addresses, obtained by summing sign budgets, is

    2^(4n−s+w−1) · 2^r · (5/4)^(t−r).

An extending odd column gives weight 1 for double and 1/4 for empty. The other r odd columns cost nothing either way. Mixed radix with four sign assignments on two newly available pivots for each double versus one for empty implements this bound. Each extra unit of r multiplies the guarantee by 8/5. At r=0, summing over odd Y and losing at most fourfold by choosing the best per norm recovers the log₂(6)/4 asymptotic rate. This last aggregate is a counting bound. Efficient indexing of many Y with large r remains open.

## FOUR-187 · Measured surplus

Run python3 -B surplus.py. It checks both projections and measures the rank after a descending-pivot even basis choice. Columns in surplus.txt give n,w,t and minimum, mean and maximum r across forty seeded odd-track masks per size. At n=8 the interval was 1 to 2. At 64,128,256,512 every sample attained the upper bound w−1. This is finite evidence for a sharply improved count. A population theorem for the surplus has yet to be established.

## FOUR-188 · A linear surplus for almost every mask

Keep FOUR-186. Write p for a fixed density, w the nearest odd integer to pn and H binary entropy. Suppose

    H(p) > H(p/2) + [2+log₂(1−p/2)]/8.

Then for all but an exponentially small fraction of weight-w choices of Y, **every** even basis leaves r≥w/8−o(n). More precisely one may subtract O(log n) from w/8. This includes p=4/9 and 23/50. The finite observations of nearly maximal r are stronger in size.

To see this, write the even and odd tracks of an F-word as U,V in the binary cyclic ring of length n. Orthogonality to paired shifts says

    U+U* = VY*+V*Y,     V+z⁻¹V* = U*Y+z⁻¹UY*.

Among the w−1 leftover even sites, at least (w−1)/8 lie in one interval of length l=n/8. Discard its first index. A relation among these columns of K gives U supported there and a completion (U,V) in F with V supported on Y. Indeed the even-only vector annihilates K, hence belongs to F plus vectors supported on singles by self-duality. Any correction at the even singleton zero must be removed. To handle this point, first restrict relations to those admitting a completion with zero correction there, losing at most one dimension by a linear condition. Select completions linearly by elimination.

If the surplus falls short by more than a logarithmic margin, this space of relations has dimension at least 2 log₂ n. Averaging over its nonzero elements gives one with |V|≤w/2+O(1), since each linear coordinate is one at most half the time before excluding zero. Thus low surplus supplies a short description of Y. The next step counts descriptions.

## FOUR-189 · How much information a short relation leaves

Let ν be order at z=1 capped at n, a=ν(U), c=min(a,ν(V)), e=ν(U+U*). The interval above starts at a multiple of l. Since its first index was discarded, its residues modulo 2l lie entirely on one side of reflection. Thus e<2l by folding, and a<l by degree after shifting. Set D=U*V+z⁻¹UV*. The two equations imply

    D(UY+V)=(U+U*)(V²+z⁻¹U²).

The final factor has order at most 2c+1. After taking out the common power of z+1 the remaining squares either have different constant terms or both have constant one and the z⁻¹ factor supplies a nonzero linear coefficient. Since e+2c+1<n, this gives d=ν(D)≤e+c+1.

For fixed U,V the difference δ of two possible Y satisfies Dδ=0 by elimination, hence lies in the last d powers of z+1. Also U*δ is invariant under z⁻¹ times reflection and V*δ under ordinary reflection. Use the multiplier of order c. Its kernel costs at most c dimensions and its image lies in the last d−c powers. In either symmetry the fixed space there has dimension at most (d−c)/2+1. Indeed on (z+1)^j the symmetry acts by multiplication by z^(−j) or z^(−j−1), respectively. Every other exponent therefore gives an independent nonzero leading term of the symmetry minus identity, except possibly the last exponent. Thus at most 2^(e/2+c+2) choices of Y remain.

There are at most 2^(l−e/2+O(1)) choices of U at order e of its symmetrization. Folding to 2l, the map U↦U+U* is injective on these positions. The same fixed-space count in length 2l applies. An earlier shorter-window estimate assumed corresponding truncated rows were always independent. For example z²+z⁻² starts in degree two, so a single such column vanishes through degree one. Using the entire half-block avoids that inference (FOUR-190).

For V take independent bits of probability p/2. Each word of the required weight at most w/2+O(1) has mass at least 2^(−nH(p/2)−O(1)). Divisibility by (z+1)^c imposes c independent binary constraints and thus has mass at most (1−p/2)^c by exposing nonpivot coordinates first. Multiply the three bounds and sum over eight intervals and polynomially many orders. The log₂ count is at most

    n H(p/2) + l + c [1+log₂(1−p/2)] + O(log n)

at the maximizing c≤l. Comparing with log₂ binom(n,w)=nH(p)+O(log n) gives FOUR-188. No basis index needs to be stored.

## FOUR-191–192 · A certified count for the sign construction

At p=23/50 the preceding theorem and FOUR-186 give an asymptotic lower rate of

    [4+H(p)+(1−p)log₂(5/4)+(p/8)log₂(8/5)]/8 > 0.651.

Keep one qualifying Y per folded norm. The loss is at most a factor four. The estimate concerns this particular linear sign decoder and its count of addresses. Efficient global selection among the good folded norms remains open.

Run python3 -B surplus_gap.py to prepare the operands. Native GEN5_LOG_EXPRESSION keys FOUR_GAP and FOUR_RATE retained the entropy margin and rate excess over 0.651, both scaled by ln 2. GEN5_LOG_EVALUATE keys FOUR_GAP_BOUND and FOUR_RATE_BOUND gave strictly positive rational lower bounds at 192 bits (see FOUR_GAP_BOUND.return.json and FOUR_RATE_BOUND.return.json, lower fields). The intervening reference paths in FOUR_GAP_VALUE and FOUR_RATE_VALUE were rejected at admission with KeyError('output'). No result was computed for either. The corrected tasks supplied the exact terms directly. See gap_rejected.txt. Live reproduction requires fresh keys and matching because entries.

## FOUR-193 · A short description pays for its own fallback

The indexing question in FOUR-191 has a solution. The surplus rate **above 0.651 bits per cell is achievable by deterministic polynomial-time encoding and decoding**, for sufficiently large dyadic rings of length 8n. The key is to spend fewer bits naming precisely those masks that would carry fewer signs.

Take p=23/50 and w nearest odd to pn. Consider Y of weight w whose even-index population is odd. This selects exactly half by rotation. Given the folded norm, FOUR-168 identifies Y uniquely among **all** odd weights below n/2 with this orientation. Indeed complementing crosses the half-weight threshold and adding the cross polynomial switches the parity. This also works at w−2, which signals fallback. Index Y by sorting on even-site weight and using lexicographic subset ranks in each parity. This is polynomial with binomial coefficients.

Set R=max(0,floor((w−1)/8)−ceil(2 log₂ n)−4). The input names Y and an integer in

    [0,C(w,R)),   C(w,r)=2^(4n−2+r−2(t−r)) 5^(t−r),    t=n−w.

Choose the basis by elimination as in surplus.py. If r≥R take just R independent leftover columns in FOUR-186. The rest join the empties. If r<R, apply the following compression and combine its index with the integer using radix C(w,R). Address this combined integer in the **entire** w−2 family with surplus requirement zero. This second step always works at sufficiently large n, and never invokes a third step.

**Compressing a deficient Y.** FOUR-188 supplies a relation space of dimension at least 2 log₂ n. Compute a basis by linear equations and pick a nonzero relation with |V|≤w/2+1 deterministically. At each coordinate keep the branch with smaller average V weight, excluding zero. The average follows by counting solutions of the current linear conditions with each output bit set, subtracting the zero input from the denominator if present. This implements the averaging argument without listing vectors.

Name the interval and the integers e,c in O(log n) bits. Encode U by its index in the linear space supported on the indicated interior with symmetrization of order at least e. Encode Y last as an index in the affine solution space for fixed U,V. Elimination supplies both indices in at most l−e/2+O(1) and e/2+c+O(1) bits respectively. The remaining task is to code V.

## FOUR-194 · Pay for whole parity groups

Write u=p/2 and β=(1+(1−2u)^8)/2. In FOUR-189 the constraint ν(V)≥c depends only on V folded to l=n/8 since c≤l. Pick c pivot coordinates of that folded system. Each coordinate represents a disjoint group of eight bits. First code all nonpivot groups under independent Bernoulli u. The pivot parities are now known. Code each pivot group under the same law conditioned on its prescribed parity. The probability of either parity is at most β by the binomial formula. Hence the assigned probability of the actual word is at least

    2^(−nH(u)−O(1)) β^(−c).

A rational interval code implements the bound directly. Subdivide [0,1) in lexicographic order by these probabilities at each step. A final interval of length P contains a multiple of 2^(−k) for k=ceil(log₂(1/P))+1. Use the first such point, and provide the bit length in the short header. The decoder follows the same half-open intervals. All denominators have polynomial bit length. The resulting total description length is bounded by

    nB + O(log n),   B=H(u)+(2+log₂ β)/8.

The comparison needed for fallback is H(p)−B > (p/8)log₂(8/5). It holds with positive room. Native key FOUR_ESCAPE, generated by surplus_gap.py, returned a lower endpoint greater than 0.036 in natural units at 192 bits (FOUR_ESCAPE.return.json). Thus

    2^(nB+O(log n)) C(w,R) < binom(n,w−2) C(w−2,0)/2

eventually. This is the required capacity comparison. No lookup table or randomness is used. For an explicit field format put interval, e,c and V-code length first, then U, V and the affine index of Y in that order, padding the entire description on the right. The affine index length is known after V is decoded. The fallback integer can simply be divided by C(w,R) on reception and the quotient left-padded to the fixed description length. A finite implementation can instead use the largest fixed length fitting the right side, which eventually covers the bound.

## FOUR-195 · Exercising the mixed-radix reader

Run python3 -B aggregate.py. The working inner reader uses the binary support norm, recovers Y without the support, computes the requested basis plan and solves the linear lift for the odd sites. The latter has full column rank by the fixed odd singleton in FOUR-186. It then obtains both sign syndromes by subtracting reference correlations, including negative wrap on the difference track. Each extending column spends a radix-five digit. Zero leaves it empty. Digits one through four put a double there and the extra two bits on the next free sign pivots. This gives exactly C(w,r) addresses.

In aggregate.txt the rows list n,w and selected r for ten seeded Y at each size. At each Y the endpoints and a seeded address were read from actual SAMcalc error profiles, ninety successful tests in all. This test uses the attained r supplied per trial to exercise the inner code. FOUR-193 uses public thresholds by weight. The asymptotic fallback proof and the measured inner routine are separate evidence.

## FOUR-196 · Building rare inputs on purpose

Exponential rarity suggests constructing a stress test directly. In FOUR-186 take Y=1+P over the binary field, with P of period d dividing n, d<n, having k occupied sites per period including zero. Then **r≤2k for every even basis**, even as n grows. For any word (U,V) of F, U+V* is d-periodic. Indeed removing P leaves f with only its adjacent two sites. That generator and all its paired shifts are symmetric around their midpoint, giving U=V*. The contribution from the periodic correction stays periodic under these operations.

On K, V vanishes on the support of Y. Thus U restricted to the reflected support has rank at most k by periodicity. This is a set of w available even columns, since Y vanishes at zero. A basis removes at most k there. Among w−1 leftover sites, fewer than k are then outside that set. This even gives r≤2k−1. It explains how a mask can remain exceptional at large sizes.

Run python3 -B periodic_escape.py. The first 25 rows give n,d,w,r for a repeated run of k=2 round(0.23d) ones with the first bit toggled. In the large case n=4096, d=128, k=58, w=1855, the actual r=115 attains 2k−1. Here R=203, so the mask requires fallback. This demonstration uses a density near 23/50 selected to realize exact periodicity.

## FOUR-197 · The outer compressor runs

The same script completes a compressed round trip on that large mask. The address budget is floor(log₂[binom(n,w−2) C(w−2,0)/(2 C(w,R))]). In periodic_escape.txt the 4096-site Y fits in **2037 of 3924 bits**. Its c,e are 128,130. The V interval uses 1422 bits and the linear U,Y fields use 447,129. This test covers the compressor and its inverse. It does not construct a 32768-cell sampling matrix.

In escape.py the header stores the interval in three bits, c and e in log₂(n)−2 and log₂(n)−1 bits, and the interval-code length in log₂(n)+3 bits. The implementation places fields from the least significant end, so unused capacity is zero padding at the most significant end. The pivot groups are 0 through c−1 since the binomial expansion matrix on those columns is triangular. Run python3 -B escape.py to see the smaller periodic tests for n=64,128,256,512. Compressed lengths are 56,91,159,290 bits respectively.

## FOUR-198 · Valuation correction

The initially retained escape_initial.py discarded neither half when they differed in the binary valuation computation, underestimating orders. For example the n=64 relation gave c=e=0 and a 59-bit description (escape_initial.txt). At length 2h the correct recursion when halves differ is on their XOR, since reduction modulo (1+z)^h identifies them. Equal halves instead contribute h and leave one copy. The corrected output for n=64 has c=2,e=4. Run python3 -B escape_checks.py. The independent binomial test exhausts all binary polynomials at lengths 8 and 16 and checks 100 seeded cases each at 32,64,128. It also tests 372 interval round trips across every allowed c at these lengths. All matched (escape_checks.txt).

## FOUR-199 · When the fallback is guaranteed to fit

For p=23/50 the field budget works at **every dyadic n≥512**, starting at 4096 physical cells. For n=128 and 256 the chosen R is zero so no fallback is needed. Run python3 -B cutoff.py. The rows of cutoff.txt give n,w,R, upper description bits, available bits and whole message bits. At 512 these are 512,235,7,498,499,2643. This is an exact budget calculation.

To reproduce the bound, put m=log₂ n, l=n/8, h=(w+1)/2. The nonzero relation averaging gives weight at most h by integrality. The header uses 3m+3 bits. The two linear fields together take at most l+c+2, and the interval field at most two bits above the negative binary log probability. Thus the total is bounded by

    3m+3 + l+4 + ceil(log₂[(2β)^l / (u^h (1−u)^(n−h))]).

Here 2β≥1 permits replacing c by l. Integer bit lengths evaluate the ceiling directly. For n≥2048 this bound is at most nB+3m+10 since h≤un+1 and (1−u)/u<4. The available bits are at least nH(p)−log₂(n+1)−6−(pn/8)log₂(8/5). Indeed binom(n,w−2)≥2^(nH((w−2)/n))/(n+1) by the mode of the corresponding binomial distribution. The entropy derivative has magnitude below one over the intervening interval, and the weight shift from pn is at most three. Orientation and flooring lose at most two further bits. The ratio of the two sign capacities costs at most R log₂(8/5). The certified margin of FOUR-194 exceeds 0.036 bits per site even without dividing by ln 2. Thus 0.036n exceeds 3m+16+log₂(n+1) at 2048 and thereafter by doubling. The two smaller positive-R rows are verified directly by cutoff.txt.

## FOUR-200 · End-to-end mode switch

Use n=64,w=31,R=2 as a deliberately forced test, separate from the threshold schedule. The low-rank mask is one at every even coordinate except zero. Its r=1 forces mode 29. The 56-bit description fits within 58 available bits. At this test size no claim is made that every deficient mask fits the forced threshold. The two endpoints of the whole address space have r=30 and use mode 31.

Run python3 -B outer_direct.py for independent jump correlations, then python3 -B outer_check.py with python-flint 0.8.0 for SAMcalc sampling_error and an independent rational inverse. The latter supplies a quick route for the dense 256-square matrix. The outputs outer_direct.txt and outer_check.txt agree byte for byte. Each row gives mode, complete input index and recovered index. The successful mode-29 scan includes recovery of the entire original Y from its compressed representation. The other two exercise ordinary addressing.
Run python3 -B outer.py for SAMcalc sampling and its own exact rational inverse throughout. The same three input and output rows in outer.txt after the initial rank line match outer_check.txt exactly.

## FOUR-201 · Reproduction filename correction

The entropy task generator reused the earlier name gap.py. It is now surplus_gap.py. The earlier source was overwritten. The replacement gap.py reconstructs the two-distance check from FOUR-06 and the saved output, checking the equality cases too. Running python3 -B gap.py | cmp - gap.txt gave a byte match. The original gap.txt remained in place.

## FOUR-202 · An exact inverse using small integers and polynomial products

The 512-cell example prompted a question. Can the matrix in FOUR-02 be removed entirely? For dyadic q, yes. Use B_m=2q²E(m) and the unknown reflected jump coefficients D. Operate on half arrays with a dummy zero at index zero. At q=2,4 use the formulas in dyadinverse.py. At q≥8 set p=q/2 and h=q/8.

1. B_(2m)/4 is the length-p transform of the folded coefficients D_i+D_(p−i) for 1≤i≤p/2, including the doubled midpoint. This follows by grouping the two lifts of every residue in the full reflected sum. Recurse to get these sums.
2. B_m−B_(p−m) cancels all even lags. The odd lags and odd sample sizes, taken up to sign, are indexed by successive powers of 5, represented by r_i between 1 and p−1. There are 2h of them. Indeed 5^(2^j)−1 has order j+2 at 2 by induction using difference of squares. These powers stay 1 modulo four and therefore exhaust that class. The half-turn in their index adds p modulo q before folding by sign, so r_(i+h)=p−r_i.
3. Put K_i=q/4−r_i, a_i=D_(r_i)−D_(p−r_i), 0≤i<h. Extend K antiperiodically by h. Subtracting the two quadratic kernel values gives

       (B_(r_i)−B_(p−r_i))/(2q) = Σ_{j<h} K_(i+j) a_j.

   This is multiplication by K in the ring modulo x^h+1 with the second input reversed by x↦x⁻¹. Every K coefficient is odd. Multiply both sides by (1−x)/2. The new kernel has integral coefficients, the first being (K₀+K_(h−1))/2, the others half consecutive differences. Their sum is the last coefficient of K and hence odd. This is a unit modulo two since x^h+1=(x+1)^h there.
4. Invert modulo a power M of two greater than four times a bound on intermediate coefficients. Starting at 1, update the reciprocal u by u(2−Ku) using the **new** kernel. The residual squares at each step. After log₂ h steps it vanishes modulo two by nilpotence, then the number of valid binary places doubles each step. Center the recovered differences, reverse the index substitution and combine with the sums to recover every odd lag.
5. Subtract their contributions from the first p/2 observations and divide by four. The length-p transform now has coefficients D_(2i). Recurse. Odd-lag contributions use ordinary cyclic products on all 2h unit indices. At even sample sizes fold the odd lags and repeat at half length, scaling by four.

All intermediate positive-lag coefficients are sums over disjoint subsets of the original full reflected array within each recursive problem. Restriction to even sites discards terms. For binary words each original coefficient is bounded by q, so q² suffices throughout. This bound and the polynomial products keep coefficients at O(log q) bits. At a node of size q the odd contributions use products of total length O(q). Over the recursion that costs O(q log q) aggregate length. The reciprocals are cached by size and precision, summing to O(q log q) length as well. This is a count of coefficient slots processed by products, not a linear-time assertion about integer multiplication.

## FOUR-203–204 · Precision and timing controls

The initial dyad_initial.py used only q as bound. Three seeded words per dyadic q=2 through 1024 passed (dyad_initial.txt). The block of 64 consecutive ones followed by 448 zeros also passed. Run python3 -B dyadblock.py. Its analytic B formula represents expanded cells, and dyad_control.txt records eight zero leading lags. Repeating 10000000 sixty-four times is different. The initial inverse returned −32 instead of −64 at lag one. With q² the entire vector matches.

Run python3 -B dyadtest.py. Columns in dyadtest.txt are q, cold and warm inversion seconds and dense reference seconds through 128, then the repeat control. Each comparison uses the same exact scaled sampling_error values on one seed-116 binary word per size. Wall timings exclude sampling, clear the two caches before the first inversion, and include matrix construction and rational inversion in the dense reference. At 128 the times were 0.00276, 0.00141 and 0.748 seconds. At 512 the cold inverse took 0.0128 seconds. All corrected inverses matched direct sums.

## FOUR-205 · Fast forward and choice of calculator operation

The forward transform is simpler. Use a cyclic SAMcalc product on jumps and their reversal to get D. Recurse on even lags alone, and add the odd contributions as above, including every odd sample index at each scale and the length-two terminal contribution. It takes O(q) aggregate product length by geometric summation. No dense matrix appears in either direction.

Run python3 -B dyadforward.py for packed_product and python3 -B dyadbyte.py for the internal _integer_convolution with automatic direct or byte packing. The latter uses offset corrections for signed coefficients and skips repeated ternary digit extraction. Both are unchanged SAMcalc 3.1 operations. Each timing file dyadforward.txt and dyadbyte.txt lists q, forward and inverse wall seconds on one matched seeded word per dyadic size. The forward pass starts with empty caches. The inverse can reuse the index lists but computes its own reciprocals. Outputs agree with sampling_error through 512, direct jump sums through 1024 and the cyclic jump product throughout. At q=16384 the measured pairs were (2.343,11.337) and (0.090,0.659) seconds. These are single-run measurements.

## FOUR-206 · The first positive-surplus size in action

Run python3 -B fullscan.py. This integrates the byte-packed forward and inverse with outer.py and the inner reader. Only the scaled half-profile crosses from the forward step to inversion. The four 512-cell cases include the forced fallback. At 4096 cells the actual schedule w=235,R=7 recovered both endpoint addresses and a seeded interior address. The available whole-bit payload is 2643. Columns in fullscan.txt are n, whole bits, mode, writing seconds, combined scan and inversion seconds, reading seconds and the input integer. All seven assertions matched. These are exact composed scans by FOUR-205. The built-in sampling_error comparison covers the smaller sizes specified above.

## FOUR-207 · A product transform for every length

The dyadic recursion suggested a more general question. How can the scanner evaluate a whole array of sums

    T_K(x)_m = Σ_d K(md mod q) x_d

without storing a square matrix? Take x₀=K(0)=0. For a nonzero constant term subtract K(0) everywhere and restore K(0)Σx afterwards. Both the integer kernel in FOUR-02 and the cosine kernel have this form.

Group the output index as m=(q/a)u with u a unit modulo a, and the input as d=(q/b)v similarly. For each divisor pair put g=gcd(ab,q), c=ab/g. Then c divides a and b and

    md ≡ (q/c) [(q/g)uv mod c] mod q.

For c=1 the centered kernel vanishes. Otherwise fold the input by v modulo c. Its product with the kernel is a cyclic group convolution after reversing input coordinates by multiplicative inversion. Scatter values to the output by u modulo c. Add all divisor-pair contributions.

In allscan.py the unit coordinates use the Chinese remainder theorem. Each odd prime power uses a primitive generator tested by the prime divisors of its order. Powers of two use sign and powers of five as appropriate. An axis of length k occupies radix 2k−1, sufficient to avoid carries of exponents in ordinary polynomial multiplication. Fold the resulting indices modulo each k. The calculator's _integer_convolution supplies the product. The padded slot count per pair is at most 2^(ω(q)+1)φ(c), with ω the number of distinct primes. Thus even bounding every φ(c) by q gives total q^(1+o(1)) slots, since the divisor count is q^o(1) (for any ε>0 use e+1≤p^(εe) outside finitely many primes and a constant per remaining prime). This is a size estimate, excluding integer multiplication cost. Forward scanning uses the reflected jump product and K(r)=−r(q−r).

## FOUR-208 · Six prime filters invert the scan

The inverse needs no factorization of a large matrix. Let T_p move an array entry at pm to m. For a residual in MSE units apply

    Π_(p=2,3,5,7,11,13) (I−T_p/p²),

then multiply by 2π² and take a normalized inverse cosine transform. Add this correction to the current jump estimate. Restore lag zero by negative summation so the full estimate has zero sum. The code omits the zero slot until needed because the forward kernel vanishes there.

Measure error by the largest absolute Fourier coefficient of the full jump error. In exact arithmetic FOUR-01 shows that the correction removes every dilation with a factor among the six primes, by absolute convergence and inclusion-exclusion. The identity cancels in the new error. Its factor is at most Σ_(k>13) 1/k² ≤1/13. This remains true when the dilation index shares factors with q.

For reproducible integer iteration use S=128q for jump denominators and L=128q for the cosine table. SAMcalc native_pi and native_cos enclose L·2π² cos(2πj/q) and the program verifies absolute error ≤1 for each integer table entry. The filtered residual is bounded by (1+1/13)/(2π²) times the current error. Thus coefficient error from the table is below the current error divided by 16L per lag. Restoring lag zero costs at most another copy of the absolute sum. Rounding jumps costs at most q/S in the Fourier norm after restoration. Together the recurrence is bounded by

    error_next ≤ error/10 + q/S.

For exact binary scans the initial norm is at most q². Therefore 3·bit_length(q)+8 iterations more than suffice for integer rounding. Each trial is checked by exact forward multiplication. Run python3 -B allscan.py. Rows of allscan.txt give q, iterations, forward and inverse seconds for seeded binary words. The forward timer includes plan construction and jump multiplication. The inverse reuses the forward plan and builds its own cosine plan. All 77 lengths, 2 through 64 and fourteen additional cases through 1155, matched direct jump sums. Built-in sampling_error was compared on tested sizes through 315. The 1155 case took two iterations and about 0.329 seconds for inversion.

## FOUR-209 · Zero argument is different from zero input

An initial cosine table omitted its nonzero value at argument zero (allscan_initial.py). It reached q=11 and failed to converge within the loop at q=12 (allscan_initial.txt records the completed prefix). A product md can vanish modulo q even with both indices nonzero. Subtracting the constant and restoring its contribution separately repaired the inverse. Native trigonometric balls in this construction refer to offline SAMcalc operations.

## FOUR-210 · At most three candidates at the sharp noise radius

The quadratic candidate bound of FOUR-08 can be replaced by a constant. For binary words and supplied absolute MSE errors strictly below 1/25, use S=1024q with the same L. Round scaled observations 2q²SE to integers. Stop once the maximum residual against these rounded values in MSE units is ≤1/4096. The recurrence above applies relative to the exact real inverse of the rounded observations, which exists by FOUR-01. Initial error is at most 30(q²+1) by FOUR-05. The limiting residual bound is at most (10/9)(1/1024)/12 by FOUR-01. Hence the same iteration cap suffices.

The recovered real jump estimate has full squared error below 3/2 by FOUR-05 and Parseval, since

    30(1/25 + 1/4096 + 1/(4q²S)) < √(3/2).

Use nearest-grid rounding as in FOUR-08. Write t_i for the absolute distance to the nearest grid value in units of the local grid step. Each folded coordinate contributes at least twice the squared normalized distance (four times for fixed sites). A necessary condition to change site i from nearest is

    Σ t_j² + 1−2t_i < 3/4.

There can be at most **three** such sites. For k qualifying sites take the smallest t among them. Then kt²+1−2t≥1−1/k, impossible at k≥4. A change can go only to the other neighboring grid point, and at most two sites change. Each changed site alters the full sum by ±2. Among at most three available changes the zero-sum constraint therefore permits at most three subsets, since reversing selection on negative changes fixes a single subset cardinality. Check the energy bound and then the exact forward residual. FOUR-06 guarantees uniqueness. This is a bound on candidates tested, independent of q.

## FOUR-211 · Stress test at 0.039999999

Run python3 -B allnoise.py. At q=2…9 every binary word and every sign pattern of the indicated error were exercised. All 14040 returned the true jumps, including 60 cases at q=5 requiring a change from nearest. The five-cell midpoint at error 1/25 was rejected. Eight further seeded trials through q=1155 matched. The maximum observed list was two. In allnoise.txt columns give q, trials, maximum iterations, maximum suspect sites, maximum candidates after energy and sum checks, number requiring a change and last-call seconds. Plans are cached by q. Observations use sampling_error through 105 and the product transform for larger cases. These tests concern additive error on the profile itself.

## FOUR-212 · The sharp inverse row norm is 16

The row-norm question in FOUR-07 has a complete answer. For every length q≥2 each entry of the full jump correlation changes by **less than 16 times** the sup change in the observed mean square errors, for a nonzero perturbation. The constant cannot be reduced, already along dyadic lengths. Thus ordinary componentwise rounding is safe through 1/32. The larger sharp radius in FOUR-06 uses joint constraints.

Here are details including the finite numerical certificate. Write L=q/gcd(d,q) for the additive order of the output lag. For each k define a function on residues j by

    A_k(j)=Σ_{m:km=j mod q} cos(2πdm/q).

The row weights are 2π²/q times W=Σ μ(k) A_k/k², with the weight at zero omitted. Since W is even, the row norm is exactly 2π² times the average absolute value with that omission. All series converge absolutely for fixed q.

**Orders one and two (FOUR-213).** For order one the full weights before dividing by q are

    12 ∏_{p|q}(1−1/p²)⁻¹ ∏_{p|gcd(q,j)}(1−1/p).

Indeed split squarefree k as g times a number coprime to q, g=gcd(k,q). There are g preimages if g divides j, zero otherwise. Summing the coprime factor gives the constant by the Euler product. The displayed weights average 12 by independent divisibility, and removing j=0 strictly decreases this.

For order two the same split gives

    16 ∏_{odd p|q}(1−1/p²)⁻¹ ∏_{odd p|gcd(q,j)}(1−1/p)
        · [ (−1)^j − ½ [4|q and 2|j] (−1)^(j/2) ].

The second term in brackets is interpreted as zero when its condition fails. Odd g preserves preimage parity. Even g cancels across preimages when q/2 is odd. Otherwise the preimage parity is that of j/2. The absolute bracket has mean one independently of the odd factors. The omitted entry is positive. At dyadic q≥4 this gives 16−8/q, yielding sharpness.

**Nonfixed lags (FOUR-214).** Let L≥3. The normalized squared mean of W is bounded as follows. Write the two squarefree summation indices as ha,hb with (a,b)=1. In averaging A_(ha) A_(hb), expand cosines into exponentials. The frequency condition is equivalent to counting solutions x of

    ha x=d,    hb x=±d   modulo q,

with half weight for each sign. This follows by inserting the finite Fourier expansion of the indicator of ha m=hb m′. By Bézout, hx must be a uniquely determined multiple of d. A solution requires a≡±b modulo L (with corresponding sign), hence both are units modulo L. Conversely that congruence gives hx=a⁻¹d, inverse taken modulo L. It has gcd(h,q) solutions if gcd(h,q) divides d, zero otherwise, independent of a,b. Only one sign can occur. Thus

    2 mean(W²) ≤ Σ_{squarefree h} max(0,T_h)/h³,
    T_h = 1 + 2 Σ μ(a)μ(b)/(ab)²,

where the inner sum is over 1≤a<b, (a,b)=1, (ab,h)=1 and a≡±b mod L. The maximum allows discarding a negative group when bounding its prefactor. For fixed q the rearrangement is absolutely convergent.

By Cauchy it suffices that the right side be below 128/π⁴. For L≥20, given a, the possible b>a in the first progression are ≥jL for j≥1, and in the second satisfy a+b=jL so b≥jL/2. The right side is at most ζ(3)(1+10ζ(2)²/L²). Using ζ(3)<1.21 by ten terms and an integral, and ζ(2)<5/3, gives at most 9317/7200, below 128(7/22)^4.

**Finite certificate (FOUR-215).** Run python3 -B rowbounds.py. It uses SAMcalc sieve_mobius_omega and upper rounding of each signed term to units of 10^−15. For h≤80 truncate at b≤2048=N. For each of two progressions the missing reciprocal squares total at most 1/N²+1/(LN), by the first term and integral. Multiply by 4ζ(2) to cover both signs of the congruence and the off-diagonal factor. For h>80 bound max(0,T_h) by ζ(2)² and sum by integral. All comparisons use rational arithmetic against 128(7/22)^4. In rowbounds.txt columns give L, nonzero off-diagonal term count before h exclusions and upper bound converted to float for display. All L=3…19 passed. The largest bound was 1.309910 rounded upward at L=5, compared with the threshold above 1.3119. The exploratory rowfloat.py used N=500 and h≤50 without tail bounds (rowfloat.txt), motivating the signed calculation.

## FOUR-216 · Even nearest binary jumps can select the wrong profile

Use q=25. The true word begins with ten ones and ends with fifteen zeros. Its rival begins with five ones and ends with twenty zeros. Perturb the twelve MSE values by 0.0399 times

    − + + − + − + + − − − +

The inverse errors at lags 10 and 5 are +0.5187 and −0.5187. The rival changes those lags by +1 and −1 with the corresponding reflected changes. Thus its full squared distance to the inverted observation is **0.1496 smaller** than the true word's. Yet its MSE residual exceeds 1/25. This makes the final forward check in FOUR-210 useful even when choosing among binary realizations.

Run python3 -B contrast.py. The row-difference norm 26 dictates the perturbation signs. At q=5,10,…,60 the largest difference between two positive half-lag rows in the ℓ¹ norm was 26 at 25 and 50, otherwise 25. These are finite observations. The earlier contrast_single.py used a singleton source giving the same linear errors but checked only the lattice change, without identifying a binary rival. See contrast.txt and contrast_single.txt.

## FOUR-217 · The sharp threshold for rounding with a sum constraint

Normalize the half-array including zero by dividing fixed entries (zero and the half-turn when present) by two. Its true entries are integers summing to zero. Invert the observations as real data. Floor these normalized entries and add ones at the largest fractional parts until the sum is zero. Undo normalization. **This recovers the exact jumps for every absolute MSE error strictly below 1/26.** The constant is sharp for this rule. Use FOUR-210 for the larger strict radius 1/25.

Indeed every contrast of two normalized entries has inverse row norm at most 26. Thus the normalized errors have range less than one. Their sum is zero, so all are strictly between −1 and 1. The negative errors have larger fractional parts than all nonnegative errors. The procedure restores exactly those entries that were rounded down from their true values.

At q=25 the errors of FOUR-216 scaled to amplitude 1/26 tie the two critical entries. Interchanging the two source words and reversing the noise ties them in the opposite direction. Errors immediately above that amplitude can switch the selected binary word. Run python3 -B sumround.py. All 14040 small cases from the FOUR-08 test pattern recovered at amplitude 0.0384615. The final three rows in sumround.txt compare that amplitude, 1/26 and 0.0384616 at length 25. The code uses exact rational inversion and deterministic tie ordering.

## FOUR-218 · From contrasts to two sine waves

Here is the bound used in FOUR-217. A normalized fixed entry has norm below eight by FOUR-212, so any contrast involving it has norm below 24. For two different nonfixed lags d,e put u=d+e, v=d−e, and

    f(m)=cos(2πdm/q)−cos(2πem/q).
    A=mean |f|=2 mean |sin(πum/q) sin(πvm/q)|.

The row weights from FOUR-212 are sums of pushed copies of f. A push by k sums the function over preimages of multiplication by k modulo q. It cannot increase the sum of absolute values. Bounding each term separately gives 30A by FOUR-05. We need A≤13/15 except for two small orders where cancellation is available.

**Unequal orders.** Let the additive orders of u,v be gr,gs where g is their gcd. Conditional on m modulo g, the two remaining indices are independent by coprimality of r,s. Each conditional mean of the absolute sine is a permutation on the g grid of

    F_r(x)=cos(π(x−1/2)/r)/(r sin(π/(2r))),     x=0,1/g,…,(g−1)/g,

or the version with s. This follows by averaging sin(π(x+j)/r) over j=0,…,r−1. Swapping misordered entries increases the sum of products, so simultaneous center ordering bounds the average by the grid mean of F_r F_s. This is at most the integral. Indeed the product is a positive multiple of the sum of two centered cosines with angular frequencies π|1/r±1/s| less than 2π. For each nonconstant term the grid mean is its integral times z cot z, z the angular frequency divided by 2g, by geometric summation. This factor is at most one.

All F_r have integral 2/π. As r increases their mass moves away from the center, since the ratio of the narrower to the broader function decreases with distance from the center by logarithmic differentiation. Thus integration against any other center-decreasing function is maximized by the smallest allowable r (split at the crossing of the two densities). At least one of r,s is ≥2. Consequently A≤2∫F₁F₂=8/(3π)<13/15.

## FOUR-219 · Equal orders and the first three harmonics

If the common order is N, reindex to compare sin(πj/N) with its permutation by a unit a modulo N. The unit is not ±1, since either equality would make an original lag fixed. Let b_i be the absolute normalized Fourier coefficients at nonzero frequencies, folded up to sign. Geometric summation gives

    b_i=[cot((i−1/2)π/N)−cot((i+1/2)π/N)]/(2N).

The coefficients themselves are negative and b_i decreases through the half-turn, by the product-of-sines denominator. Since the mean square sine is 1/2, 1−A is the mean squared difference, also the sum of squared Fourier differences.

For N≥11 the unit permutation on frequency pairs sends 1 away from itself. If either its successor or predecessor is 2, the other must be at least 3 (otherwise 4≡±1). Besides these two edges, a third goes between 2 and an index at least 3. If neither is 2, the two incident edges alone suffice since (b₁−b₃)²≥(b₁−b₂)²+(b₂−b₃)². Counting both signs of each unit frequency gives

    1−A ≥ 2[(b₁−b₂)²+(b₂−b₃)²+(b₃−b₁)²].

Each positive gap increases with N. To see this put H(x)=1−x cot x. The identity xH′+H=x²+H² gives positive even Taylor coefficients inside |x|<π (the nearest nonremovable poles). In b_i the correction to the limiting reciprocal term from degree 2k is a positive constant times [(i+1/2)^(2k−1)−(i−1/2)^(2k−1)]/N^(2k). These corrections increase weakly with i, so their subtraction in a positive gap decreases as N grows.

Run python3 -B sinebound.py. SAMcalc sine and cosine balls at 60 trits give the upper bound 0.866598 rounded upward using N=11. For N<11 the only possibilities are 5,7,8,9,10. The file sinebound.txt gives N,a, a leading fragment of the lower rational numerator and the two endpoints converted to floats. Integer endpoint tests certify the ordinary bound for 8,9,10 and the corrected bound below for 7. The initial floating enumeration through 99 suggested the exceptions 5 and 7.

## FOUR-220 · Cancellation at seven and five

For N=7 both cosines have period dividing 14. The prime 13 acts by negation on these arguments and leaves f unchanged. Group the Möbius expansion before taking norms, applying I−push₁₃/169 first. If 13 does not divide q this scales f by 168/169. Otherwise the pushed value is 13f(j) at multiples of 13 and zero elsewhere. The absolute mass at these multiples was exactly 1/13 of the total by periodicity. Thus the same norm factor holds. Compared with summing absolute coefficients the saving factor is 168/170. The finite certificate checks 30A·168/170<26.

For N=5 both lag characters have order five or both order ten, since doubling each has order five and their sum has order five. Thus f is a constant times the quadratic character modulo five, possibly multiplied by (−1)^m. In particular A=2/√5. Each prime p≡±1 modulo five preserves f under multiplication. For any finite set of such primes the saving factors (p²−1)/(p²+1) multiply. Indeed at primes dividing q the operation multiplies entries at multiples by 1−1/p, with no sign change. The divisibility indicators at those primes are independent of one another under weights |f| by the Chinese remainder theorem. Other preserving primes simply scale the array. Absolute convergence permits taking all these factors.

To evaluate the resulting bound use q=5 itself. There the push by five is zero by zero mean. Every remaining prime acts by the character sign, so after the preserving factors all remaining triangle bounds are equalities. The contrast norm at q=5 is exactly 25 by inversion of the two rows of FOUR-02 (also contrast.txt). For general q only the omitted absolute factor 1+1/25 must be restored, giving 26. FOUR-216 attains it. This completes the uniform contrast calculation.

## FOUR-221 · One existing reading resolves the entire exceptional set

At the sharp error radius, the possible rounding reversal has an exact location. **With exact real inversion, the sum rule of FOUR-217 already works for errors strictly below 1/25 unless 25 divides q. Even then only lags q/5 and 2q/5 can exchange places.** Recheck just the observed size-one error to decide. No further sample is needed.

More precisely every contrast of normalized inverse rows has norm below 24.96 except that pair at multiples of five. Its norm is 25 when 25 does not divide q and 26 when it does. By FOUR-212 each normalized error is below one in absolute value. Every negative-error fractional part must precede every nonnegative-error one in descending order, except for the stated pair. Therefore if the sum rule fails the two decisions are simply interchanged. This exchange alters E(1) by exactly 2/25 by FOUR-02, so exactly one choice fits the strict promise. This procedure assumes a valid source with the stated error guarantee. For checking unpromised data retain the full forward test.

## FOUR-222 · Removing the prime two before bounding the rest

Use A,f,u,v as in FOUR-218, and write f₂(m)=f(2m), A₂=mean|f₂|. Apply I−push₂/4 first. The resulting normalized absolute mean is at most

    A − A₂/2 + mean|f₂−f/2|/2.

Indeed split off half the mass at each doubled argument for each preimage. For even q this uses the whole value at even indices and none at odd ones. For odd q it uses half at every index. The remaining pushed factors therefore give a contrast bound of 24 times this expression.

Write M,N for the orders of u,v in increasing order. The unequal-order case of FOUR-218 except N=2M is already settled by the sharper integrals there. With g=gcd(M,N), either N/g≥3 giving at most 2∫F₁F₃=3√3/(2π), or both ratios are at least two giving at most 2∫F₂²=1/2+1/π. Both give contrast below 24.96 after multiplication by 30.

For M≥12 use A≤13/15. If neither original frequency doubles to the other up to sign, mean(f f₂)≥0 by cosine orthogonality. Also mean(f²)=1. Unless an original frequency has order four, mean(f₂²)=1, since the doubled frequencies are distinct up to sign. Now

    A₂ ≥ 2[cot(π/12)/6]².

Indeed both doubled sine arguments have orders at least six. The mean of the absolute sine at order b is cot(π/(2b))/b, increasing in b. The two functions have nonnegative covariance because all their nonconstant Fourier coefficients are nonpositive by FOUR-219, including after pulling them to a larger ring by a frequency multiplier. Cauchy therefore bounds the displayed prime-two expression by

    13/15 − (2+√3)²/36 + √(5/4)/2 < 1.04.

If one original frequency has order four then mean(f₂²)=3/2 and A₂=1, since a cosine of magnitude one is being compared to an orthogonal cosine bounded by one. The corresponding bound 13/15−1/2+√(7/4)/2 also falls below 1.04.

## FOUR-223 · Short cycles and the doubled pair

If one frequency is twice the other up to sign, let b be the order of the undoubled one. Then A is the average of |cos(2πx)−cos(4πx)| at j/b. For b>100 its integral 3√3/(2π) differs from this mean by at most

    (20π²+24π)/(8b²).

The periodic trapezoid error for a derivative of bounded variation is at most its variation divided by 8b². This follows by integrating the error on each subinterval against the second derivative measure with kernel (x−left)(right−x)/2. Here the smooth part costs at most 20π² and two sign changes cost at most 24π in jumps. Thus 30A<24.96. For b≤100 use direct evaluation of the prime-two bound, except b=5.

For the other remaining cases M<12 and N=M or 2M, both cosines factor through length 2N because their doubled frequencies factor through N. Exhaust the pairs on that length, reducing neither sign nor the doubling operation incorrectly since uniform averaging factors through the common period. The prime-two bound divided by 30 is below 0.82 for every case except the order-five pair. Run python3 -B narrowcert.py for the 40-trit SAMcalc endpoint tests (narrowcert.txt). Rows give N, number tested and maximum upper bound divided by 30, followed by the doubled-frequency search. The initial floating search narrow.py isolated the order-five pair (narrow.txt).

At the exceptional pair f is a multiple of the quadratic character modulo five. For every prime other than five, pushforward multiplies that character by its sign at the prime, and also by p times the indicator of divisibility by p when p divides q. The latter factor replaces the constant one. Thus all absolute factors in FOUR-220 are exact by independent divisibility. When 25 does not divide q the push by five vanishes by summation over all classes modulo five. Otherwise it contributes on multiples of five with nonzero values on the classes divisible by five exactly once, disjoint from the original support. Its absolute mass equals the original mass. Subsequent other primes act as above on both parts. This establishes the norm 25 or 26 as stated. In particular the order-ten version was covered by the nonexceptional prime-two checks.

## FOUR-224 · Finite precision close to the boundary

Run python3 -B onecheck.py. Use FOUR-210 with S=32768q and stop at residual 1/65536. Its limiting residual is below this tolerance. The estimate is the exact inverse for readings perturbed from the supplied ones by at most 1/65536+1/(4q²S). Even added to 1/25 this is below 1/24.96, so all ordinary contrasts remain safe. Recheck size one whenever **five** divides q, because the extra arithmetic error can cross the norm-25 tie. The recheck compares against the original observation.

At error 1/25−10⁻¹⁵ all 14040 small sign-pattern cases and eight larger seeded cases matched. The finite-precision check exchanged the pair in 32 length-five cases. Both directions of targeted contrast noise at q=25,50,75,125 required the exchange and recovered correctly. In onecheck.txt the ordinary columns give length, test count, maximum iterations and swap count, then the targeted rows give length, direction and iterations.

## FOUR-225 · The next separation after five

For every q with 5∤q the sharp *uniform lattice* gap rises to **2/17**. Here the lattice comprises even-under-reflection integer jump correlations of sum zero and even fixed entries. Its separation is a lower bound for all integer-cell measurements. Equality is possible only at multiples of 17. Up to overall sign its two differences B have +1 on the indicated positive lags and their negatives, −1 likewise on the second pair, and zero elsewhere. Scale each lag by q/17.

| Positive | Negative |
|---|---|
| 1,4 | 2,8 |
| 3,5 | 6,7 |

Consequently strict error below 1/17 suffices for uniqueness on every five-free ring. At length 17 binary words cannot attain equality. The initial search python3 -B shortscan.py examined primitive four-lag choices through 36 and found the unexpected first pattern (shortscan.txt). The following finite reduction establishes completeness.

## FOUR-226 · Why four lags suffice

Assume gap at most 2/17 for nonzero B and let P be its unnormalized Fourier transform. Then |P|≤60/17 by FOUR-05. The fixed entries vanish since 16·2/17<2 by FOUR-212. Mean P² equals the squared energy E of B. This is a multiple of four because the positive half sums to zero. Mean P⁴ equals the squared energy of the cyclic autocorrelation of B. Its zero entry is E and the others are integers summing to −E. Thus

    E(E+1) ≤ mean P⁴ ≤ (60/17)² E.

Only E=4,8 remain. Energy four requires two distances. In FOUR-06 the case a=2 now starts at n=7 and gives ≥6/49. At a≥4 both endpoint bounds exceed 2/17. At a=3 use t=1 for n=7,8 giving 6/49 and 1/8. For n≥11 take t nearest n/3. Since 3 is a unit, |t/n−1/3|=1/(3n). The difference F(t/n)−F(3t/n) is at least 2/9−1/(9n)−1/(9n²)−1/n>2/17. See FOUR-246 for the corrected size rule. Thus E=8, which by zero sum requires four distinct distance pairs of unit magnitude, two positive and two negative. The fourth moment is strictly below 100.

Fold to the smallest divisor n of q with nonzero folded B. Folded measurements are a subsample by FOUR-02, so the same restrictions hold. P on that smaller ring vanishes off the units, because every proper folding is zero. Hence 8≤(60/17)² φ(n)/n, excluding even n. If 3 divides n, the terms with 3 dividing k in the inverse of FOUR-05 vanish because the measured difference itself vanishes off units. This improves the bound to 8≤(60/17)²(9/10)²·2/3, impossible. Thus gcd(n,30)=1. In what follows take the smallest nonzero fold **and then divide out any common factor** to obtain the primitive period. This rescaling gives exactly the same measurement values over one period, remains coprime to 30 and preserves all moment bounds. The subsequent lift argument handles the common factors.

## FOUR-227 · Reducing the four-lag search to short relations

For a primitive quadruple x, meaning gcd(n,x₁,x₂,x₃,x₄)=1, use eight formal signed sites ±e_i, the signed coordinate vectors, with amplitudes +,+,−,− repeated at the negatives. Their images are ±x_i. The fourth moment depends only on which differences of two sites coincide. Every such coincidence gives a row r of length four with r·x=0 modulo n. Divide by the coordinate gcd and normalize the sign. The removed factors are powers of two (the original ℓ¹ norm is even and at most four), harmless for odd n. There are 96 possible normalized rows. Let A contain all active ones and let k be their rational rank.

If k=4 a nonzero determinant is divisible by n by the adjugate identity and primitivity. Rows of ℓ¹ norm below four cannot occur here since they would force a zero or a repeated signed site. Remaining rows have even sum and Euclidean norm ≤√10. Hence the determinant is even and at most 100 in magnitude by Hadamard. Odd n is at most 50.

Take k<4. Choose independent active rows. If their maximal minors have gcd coprime to n, every integral row in their rational span annihilates x modulo n. Indeed each nonzero maximal minor clears denominators by Cramer's rule, then take their integer gcd combination. Thus the coincidence pattern is exactly that obtained in the rational quotient by the row span. At k=0 the fourth moment is 168. Run python3 -B relations.py > relations.txt. It enumerates all spans by adding each possible row and reducing by rational elimination with integer clearing. It discards spans already identifying distinct sites. At ranks 1,2,3 there are 80,1632,7680 surviving spans with smallest moments 144,120,96. Only 64 rank-three spans fall below 100.

For rank three with this coprimality property, x is a unit multiple modulo n of the primitive integral null vector. This follows from the same minor argument applied to the two-coordinate relations expressing proportionality and then Bézout on the primitive vector. Run python3 -B lowrelations.py after relations.py. In every one of the 64 cases the largest absolute null coordinate is 11 and the fourth and sixth moments on the integer line are 96 and 1340. For n>66 no sum of six sites can acquire a new zero by reduction. But 1340>96(60/17)². Thus n≤66.

## FOUR-228 · The exceptional minors

Run python3 -B minors.py. At rank two the nonzero gcds of maximal minors have only prime factors 2,3,5. At rank three the exceptions relevant to n coprime to 30 have gcd 7,14,28,22 or 26. In each case only one prime p can divide n and that gcd, with multiplicity one. The first two invariant factors are coprime to n by the rank-two calculation.

The following details justify the small torsion computation in python3 -B torsion.py. Let h be the primitive cofactor vector. Choose j with h_j nonzero modulo p. Adjoin the row e_j and take a nonzero cofactor vector V modulo p of three independent rows of this augmented system. The original rows have rank two modulo p and adjoining the row raises the rank to three. Thus V is independent of h modulo p. The solutions modulo n are exactly

    λ h + (n/p) μ V,    λ mod n, μ mod p.

Indeed these give np distinct solutions by the j coordinate modulo p and independence (or by multiplying by p and then reducing the remaining combination modulo p). Smith reduction gives np solutions by the invariant factors. If μ=0, every row in the rational span vanishes on x, returning to the rational quotient above. Otherwise a difference relation in that span is active precisely when it also kills V modulo p. Outside the span no further coincidence can occur by definition of k. Hence compute the fourth moment using signed sites in the product of the integer line and the p-cycle with coordinates (h_i,V_i). The minimum over distinct-site cases is 128 (torsion.txt). This excludes them.

## FOUR-229 · Finite survivors and all their lifts

Run python3 -B short17.py. It checks the three pairings on every four distinct half-lags through n=66 coprime to 30, using integer comparisons at every sample size. Only the two displayed cases at 17 survive. They have gap exactly 2/17 by direct substitution. Thus the initially chosen nonzero fold has these four distances possibly multiplied by a common factor, since the primitive reduction has period 17.

Now return to the original q. A fold with eight distinct signed sites of unit amplitude requires all eight original signed sites to project bijectively to them. Consequently the common factor removed above divides all original indices as well. Remove that factor, and then remove any remaining common gcd with the modulus. The resulting primitive quadruple projects modulo 17 to one of the displayed patterns up to a unit. Indeed the further modulus quotient still contains 17 since the projected indices are nonzero modulo 17. The two patterns are equivalent under multiplying by a unit, permuting within signs and choosing site signs. For instance multiplication by three maps the first to the second up to those choices.

After this normalization the only possible active rows are the four for (1,4,2,8) modulo 17. There is no extra division issue at even lengths because any actual relation reduces modulo 17 first, and all four compatible normalized rows already have ℓ¹ norm four. Run python3 -B lift17.py. Every proper independent subset has maximal-minor gcd one. All four have determinant of magnitude 34. Therefore the same moment argument bounds the primitive period by 66, or it divides 34. The only larger multiples than 17 to check are 34 and 51. Both are excluded by direct enumeration of all primitive lifts. In this last test a unit modulo 17 can always be lifted to a unit of the larger ring by choosing its residues at the other primes. Undo the normalization and retain just the patterns passing the finite test at 17. This gives FOUR-225.

## FOUR-230 and FOUR-231 · What is known for binary records

The lattice equality does not occur between two binary records at n=17. Run python3 -B short17.py and python3 -B short17b.py. They enumerate all records of weight at most eight with the last bit zero, sufficient by complementation and rotation. Both signs of each change were checked and neither occurred.

Here is an independent reason and a diagnostic for lifts. On a ring of length 17k the two possible differences in ordinary overlaps, after subtraction of their common value at zero lag, are the linear interpolants of the following rows at spacing k, multiplied by k and reflected.

    0  0 −1 −1 −1 −2 −3 −4 −5
    0  0  0  0 −1 −2 −4 −5 −5

This follows from the second-difference relation in FOUR-01. The total in either case is −34k². Complement each source to weight at most half. If their weights differ by d≥0 and sum to s, the orientation with negative total corresponds to the heavier minus the lighter, and

    d(17k−s)=34k².

At k=1 every positive divisor choice violates s≥d or parity. At general k the heavier weight must also reach 5k since its drop in self-overlap dominates the difference of drops. Run python3 -B weights17.py for the two rows, a floating check of normalized nonzero power differences at frequencies 1…8 and an exploratory list of weight candidates with 2k≤d≤5k through k=80. The search interval is only a diagnostic. The k=4 arithmetic candidate has weights 25 and 9. Whether a binary realization exists at any larger five-free multiple remains open.

## FOUR-232 · One of the two patterns is impossible for binary data at every scale

Split a length 17k source into k circular words on the orbits of step k. On each 17-cell word let t_j be its weight minus its overlap at lag j for j=1 through 8. Complementing a word preserves t, so use its smaller weight m≤8. The quantity

    (−t₁ + t₂ + 8t₃ + 3t₄ + 3t₅ − 5t₆ − 2t₇ − t₈)/9

lies between zero and m. This is a finite inequality. Run python3 -B orbitcert.py. It checks all 1964 different (t,m) from the enumeration in hull17.py, using rotation to leave the last site empty after complementation. Both endpoints of the inequality are allowed.

Let X,Y denote the heavier and lighter full records after global complement choices, and x,y their weights divided by k. By FOUR-230 the orbit averages satisfy mean(t_X−t_Y)=D, with D the negative of the appropriate eight listed nonzero-index entries (including their zeros). On the second pattern the linear functional at D is −26/9. Hence y≥26/9, yet the weight identity gives

    y=8.5−√(34+(8.5−x)²) ≤ 8.5−√34 < 26/9.

This eliminates that entire family.

## FOUR-233 · The surviving pattern forces heavy occupancy

On the first pattern D=(0,1,1,1,2,3,4,5). Every binary realization must have **x>6.4**. In particular the k=4 arithmetic candidate in FOUR-230 fails. For a 17-word let G_j be its absolute unnormalized Fourier coefficient at j. Its square is −2Σ_i t_i cos(2πij/17). Use

    c=(1633,−57434,8586,18853,7634,6087,−5706,−1533).

The following bounds hold for every orbit word.

    90849 G₁ − c·t − 18298 m ≤ 335503.639560
    124588 G₂ + c·t − 100000 m ≤ 2708.124588

Run python3 -B orbitdual.py for integer verification using SAMcalc 48-trit cosine endpoints and upward integer square-root rounding on all 1964 profiles. At full frequency j, the absolute Fourier coefficient divided by k is at most the orbit mean of G_j by triangle inequality. On the other hand the full squared magnitudes differ, after division by k², by

    [cos(2πj/17)+cos(8πj/17)−cos(4πj/17)−cos(16πj/17)] / [2k² sin²(πj/(17k))].

This follows by dividing jump power by the first-difference multiplier. Using sin t≤t gives lower bounds 4.3098 for the mean G₁ on X and 2.1549 for mean G₂ on Y, checked in the same script. Apply the two inequalities respectively and add. Orbit complement choices can only decrease average weight. At x≤6.4 the result would require y≥2.31651737252, contradicting the weight identity which gives y<2.31 there.

## FOUR-234–236 · How the filters arose

The menu has no general linear optimizer for mixtures of orbit profiles. In hull17.py a rational simplex search used separate distributions with the eight mean differences fixed. Its first-pattern lighter-weight bound 16088/9025 was insufficient. The second-pattern bound 26/9 led to FOUR-232. Run python3 -B hull17.py (hull17.txt). The optional NumPy exploration spectral17.py appended spectral lower bounds using the interpolation factor sin(t)/t. It minimized lighter weight with several upper limits on heavier weight (spectral17.txt). It used floating arithmetic with artificial columns penalized at 100, so large penalties such as the 5.5 trial are diagnostics. The 6.4 trial supplied approximate coefficients subsequently rounded and verified independently in FOUR-233.

An independent k=4 check (FOUR-235) first rotates Y to put its frequency-two phase within 2π/68 of zero. Its nine selected cosines must then sum to at least the required amplitude times cos(2π/68). In descending cosine order prune if even the largest remaining terms cannot do this. For survivors reconstruct the heavier overlap from FOUR-230 and require nonnegative entries and nonnegative Fourier transform. Run python3 -B orbit4.py. SAMcalc 50-trit bounds leave 98 candidates, 40 nonnegative overlap arrays and zero spectral survivors (orbit4.txt).

Before these exclusions a local search tried paired binary records at (k,weights)=(4,25,9),(7,52,18),(8,53,19),(9,53,19). Compile g++ -O3 -std=c++17 orbsearch.cpp -o orbsearch and run ./orbsearch. At each weight pair 100 restarts of 35000 proposed swaps minimized the squared sum of overlap-difference errors on positive half-lags. The best costs were 12,18,26,136, respectively (orbsearch.txt). A further listed triple (13,104,33) failed the arithmetic prefilter and never ran. These positive residuals are search outcomes. Binary realizability of the first pattern at other admissible weights remains open.

## FOUR-237–239 · A gap of two residual units leads to an exact exclusion

For the remaining pattern at weights (25,8) on 51 sites, a swap search reached squared error two. Repeating the weight ratio on 102 and 153 sites gave 14 and 32. Each case used 500 restarts of 18000 proposals (orb3.cpp, orb3.txt, compile as for orbsearch.cpp). The zero-weight placeholder at k=11 failed the weight equation. Positive residuals alone leave existence open.

At k=3 the weight equation (a−b)(51−a−b)=306 with 0≤b<a≤25 gives only (13,4) and (25,8). FOUR-233 excludes the former. Rotate the latter light record Y so its second harmonic lies within π/51 of the positive real axis, possible since 2 is invertible modulo 51. As in FOUR-235 use the weaker angle 2π/51 and test squared projections with positive sign. Round cosines up and the squared threshold down at scale 10⁹ using 50-trit SAMcalc intervals. Every prefix in descending cosine order bounds all completions by its best remaining terms. For each of 41055 surviving eight-sets compute required heavy overlaps

    R(j) = C_Y(j)+17−3 D(j/3),  0≤j≤25,

linearly interpolating D from (0,0,1,1,1,2,3,4,5,5). All entries are nonnegative. Upper rounded cosine sums for every nonzero frequency leave 206 sets giving only 23 distinct R.

The key simplification is that 25−R(1) counts one-runs and takes only values 4 and 5. Enumerate alternating positive compositions of 25 ones and 26 zeros into this many runs each, starting with a longest one-run by rotation, retaining ties. Filter targets by lags 2 and 3 and compare all remaining lags exactly. The 1242000 and 29385950 enumerated run lists give zero matches. This excludes equality at 51 even allowing any binary weights.

Offline reproduction with GNU C++17 and Python using the private engine copy follows. The native menu has no constrained run enumerator. Both bit rotations use unsigned operands in the retained rerun to avoid signed shift overflow in the draft.

    python3 -B orbit3.py > orbit3.in
    g++ -O3 -std=c++17 orbit3.cpp -o orbit3
    ./orbit3 < orbit3.in > orbit3.txt 2>orbit3.count
    g++ -O3 -std=c++17 runs51.cpp -o runs51
    ./runs51 < orbit3.txt > runs51.txt 2>runs51.count

Expect 41055 41055 206 23 in orbit3.count, the two run counts in runs51.count and an empty runs51.txt.

## FOUR-240 · A bounded list at the larger radius

For 5∤q, q≥2, recover any binary jump profile from MSE errors strictly below **1/17** with at most **205** exact forward checks, independently of length. The following works also for lattice points whenever the iteration achieves the stated residual (enlarge the iteration cap for unbounded data). Use the scaled estimate of FOUR-224 including its zero coordinate. Divide the reflection-fixed sites by two as in FOUR-217. The normalized estimate has absolute error below .942 at each site, below .471 at fixed sites, and total squared error weighted by grid steps below 1.56. Indeed, with

    δ = 1/17 + 1/65536 + 1/(4q²S),  S=32768q,

FOUR-212 gives 16δ<.942 and FOUR-05 gives (30δ)²/2<1.56. The factor two comes from folding the reflected sites, with fixed sites retaining double weight.

Round to nearest. Each changed entry must take the other neighbor and hence have nearest distance t>.058. Fixed sites cannot change. At most six entries change since each costs at least 1/4 in the squared budget. At most 463 entries even qualify since 464(.058)²>1.56. Enumerate subsets of qualifying entries in descending t order, charging the excess 1−2t over nearest. Restore the sum constraint, undo normalization and compare predicted readings with the supplied readings at strict radius 1/17. FOUR-225 gives uniqueness.

**Counting the list (FOUR-241).** The following finite recurrence bounds the enumeration even allowing different remaining sequences according to earlier choices. Bucket distances by j/1000≤t≤(j+1)/1000 with j=58,…,499. Debit in units 1/10000 at least floor(j²/100) for leaving a site unchanged or floor((999−j)²/100) for changing it. Start with s=15600 units available. Let d be the absolute net change still required. At negative budget or d>6 count zero. With no more sites count [d=0]. Otherwise take the maximum over allowed j of

    B(x,d) + max(B(y,|d−1|), B(y,d+1)),

where x,y subtract the two debits from s. Allow stopping at any point. The signed direction of change is fixed for each site, explaining the maximum. Since the two branches are only upper bounds their suffixes can differ. Even in this relaxation seven changes cost at least 17500. Without ordering, list17.cpp gives 597 before the sum constraint, 405 after. Restrict both suffixes to buckets ≤j. Now ordered17.cpp gives 261 before, 205 after. In ascending j and then ascending s the earlier table entries include exactly these smaller budgets at all permitted buckets. The largest constrained entry occurs at d=1. The forward work can also reuse one transformed nearest profile and update only the changed lags.

**Checks (FOUR-242).** Run the following offline.

    g++ -O3 -std=c++17 list17.cpp -o list17 && ./list17
    g++ -O3 -std=c++17 ordered17.cpp -o ordered17 && ./ordered17
    python3 -B decode17.py

In decode17.txt the first rows give length and (candidate count, frequency). All binary words times all extreme noise signs for lengths 2 through 9 excluding 5 recovered at amplitude 1/17−10⁻¹⁵. Six larger seeded examples through 997 recovered too. Their combined largest list had five entries. Both equality differences at 17 give six candidates at the exact midpoint from zero. Neither midpoint admits a strict solution. Scaling each midpoint by 1±10⁻¹³ selects the respective endpoint, even with only two refinement iterations. These endpoints test the jump lattice independently of binary realization.

## FOUR-243 · A tournament replaces repeated full transforms

The five-free list in FOUR-240 permits **one full forward verification**, preceded by at most 204 individual comparisons with existing readings. For each pair of surviving candidates choose a size at which their predicted readings differ by at least 2/17. At least one candidate must fail the strict error check. Delete it and continue. An application promising a valid input can take the final survivor immediately. To avoid evaluating a dense candidate at each chosen size, transform the common rounded base once and add sparse corrections (or use direct sums at selected sizes). One can instead transform a first candidate and maintain predicted readings by sparse updates. The final verification then reuses those values. This count concerns the list stage after inversion.

Here is a deterministic way to find each size from the sparse difference alone. Given the prime divisors of q already used in FOUR-207, the search takes polynomial work in log q, with absolute constants. The straightforward alternative takes O(q) small integer operations by direct substitution. The more elaborate route explains why a long circle need never be traversed to find a separation.

First fold down by prime divisors whenever the difference remains nonzero. Stop at n where all proper folds vanish. A divisor with nonzero fold always admits such a prime step, by transitivity. Keep the original size multiplier q/n. The ℓ¹ norm of the difference B stays ≤24 since each candidate changed at most six normalized entries by one. Its fixed entries are even and its sum zero. The polynomial P(m)=Σ B_j exp(2πijm/n) vanishes off units. Write H=Σ B_j².

* For H≥12 use FOUR-244 below. For even n the two halves of B are negatives by the half-length fold. A nonzero fixed entry forces H≥8. With both fixed entries zero, H is a positive multiple of four by the half-sum parity calculation of FOUR-226 (the sum over positive nonfixed half-lags is zero). For odd n a nonzero fixed entry below H=12 must be ±2. The half-lags then have odd sum and odd squared sum below four, giving H=6 or 10.
* H=4 uses the explicit sizes of FOUR-06 and FOUR-226. H=6 gives a single distance with a compensating zero entry. Choose a multiple nearest half a turn as in FOUR-06, giving at least 2/9.
* H=8 at even n or at 3|n uses FOUR-244. Otherwise divide out the common gcd of the sites and n, retaining the same readings as a periodic function of size. If the reduced period is ≤66 use the direct finite scan guaranteed by FOUR-225. For larger periods FOUR-227–228 gives fourth moment ≥100 or fourth and sixth moments 96 and 1340. Use FOUR-244.
* H=10 at odd n uses a mean. Change overall sign for B₀=2. In the dilation series for the reading difference the mean of P(km) over m is 2 if k is coprime to n and zero otherwise. Thus the mean reading is (1/6)∏_{p|n}(1−1/p²)≥4/(3π²)>.135. Truncate after 1024 terms. Uniform error is at most 10/(2π²·1024)<.001. Use the interval halving procedure below to find a truncated reading above .13.

## FOUR-244 · Constructive moment witnesses

At H≥12, mean P⁴≥H(H+1) by FOUR-226. At even n with H=8, the vanishing on nonunits gives mean P⁴≥2H² by Cauchy. At odd multiples of three with H=8 the corresponding lower bound is 1.5H². Except for this last case take c=12.48, and in that case take c=11.5. Use the polynomial

    P⁴−cP², or P⁶−cP⁴ for the 96,1340 case.

Its mean is at least .16 in all the listed cases including fourth moment ≥100 at H=8 with c=12.48. Find a positive value by halving the interval of integer arguments [0,n) into contiguous halves and taking the larger estimated mean until one argument remains. Compute each mean to error ≤.01/(1+ceil(log₂ n)). Each step loses at most twice that tolerance. The same procedure with .001 replacing .01 works for the truncated H=10 reading.

These are sparse trigonometric polynomials of bounded degree in a bounded number of characters. Multiply coefficient lists and sum each character over the interval by the finite geometric formula, treating constant terms separately. Every nonzero denominator has modulus ≥4/n. Thus O(log n) bits with a sufficiently large absolute factor suffice by ordinary error propagation, or refine enclosures until the stated tolerances hold. Trigonometric evaluation at angles reduced to one turn can use Taylor series of polynomial length in log n.

At the selected point |P|>√c. Check sizes km for 1≤k≤65536, reduced modulo n and reflected and scaled back to q. If none reached 2/17, FOUR-05 would bound |P| by

    (60/17)α + 2π²·3/65536,

where α=.9 in the 3-divisible H=8 case (all multiples of three give zero) and one otherwise. Indeed the absolute readings are ≤24/8=3 by FOUR-02. Both bounds are below the respective √c. This supplies the separating size with a fixed work bound. The means and the large cutoff describe an asymptotic construction. For short records try direct size comparisons first.

## FOUR-245 · Practical tournament

Run python3 -B duel17.py. This uses direct size search with sparse integer differences and one transformed first candidate, retaining the dense all-size check only for the final survivor. On 100 seeded binary records at each of seven sizes with random extreme signs at 1/17−10⁻¹⁵ all 700 recovered. Columns in duel17.txt are q, duels, total sizes tried to find separators, and lexicographically largest (list length, sizes tried) in a trial. A list of 17 occurred at length 17, raising the observed maximum from FOUR-242. There were 502 duels there and only 1635 sizes tried. Midpoint tests for the first equality pattern at q=17 and 1037 used six candidates and 16 or 17 size trials each. They rejected exact ties and returned opposite endpoints on the two sides. This tests direct comparisons. For a separate implementation of the polylogarithmic alternative see FOUR-247.

## FOUR-246 · A correction from an eleven-cell control

An initial implementation of FOUR-226 used ceil(n/12) for ratio three. At n=11 this chooses 1, giving 14/121 below 2/17. The prior endpoint calculation missed that the lower endpoint gives only 1/9. The revised rule in FOUR-226 chooses 4 and gives 18/121. The separation theorem is unchanged. The original choice in FOUR-06 remains sufficient for its own threshold. See separator_initial.py and separator_initial.txt for the failed final inequality assertion.

## FOUR-247–248 · Sparse separation in action

Run python3 -B separator_test.py and python3 -B separator_more.py. The function separator(q,D,primes) accepts a sparse dictionary of full jump differences as in FOUR-243 and the distinct prime divisors. It returns the separating size, final fold modulus and method. On the ring of length 17·2⁵¹² with +1 at ±1 and −1 at ±2, it returns size 8·2⁵¹² without constructing either full scan. For any positive m<2q/17 the difference is at most m/q by the Lipschitz bound for F. Sequential search here would visit an exponentially long prefix in the input bit length.

For the moment route the mean of cos(2πjm/n) over a≤m<b is

    (sin((2b−1)πj/n)−sin((2a−1)πj/n))/(2(b−a)sin(πj/n))

for nonzero j mod n. The code uses SAMcalc native_sin, native_pi and TernaryBall at 40+2·bit_length(n) trits with an explicit enclosure width assertion. For H=10 it truncates after 128 terms, sufficient since 10/(256π²)<.004 and .135−.004−.001=.130. Choosing larger lower endpoints loses at most one width per step. The final integer separation test is independent of enclosure precision. This implementation stops on a width assertion if more precision is needed.

The six examples in separator_test.txt include a moment search at length 2⁸⁰, a mean search at 101 and the equality pattern at 17. Every pair of ordinary distances on five-free rings 6 through 40 passed, 1752 pairs. The additional 560 seeded four- and six-distance differences at 14 lengths from 13 to 97 passed a separate integer check (separator_more.txt). In these additional tests 270 used moments, all finding a separator at the first multiple. The full cutoff in FOUR-244 is available should that first multiple fail.

## FOUR-249–251 · Two fold types suffice

For sparse input the prime divisor list in FOUR-243 is unnecessary. Run the same fold loop for p=2 and p=3 only, in that order. Once a fold vanishes every further divisor of that fold also vanishes. Thus even n still has opposite halves and 3|n still has P zero on multiples of three. Those are the only vanishings used in FOUR-244 except in the odd H=10 case. The rank and minor argument for H=8 with gcd(n,30)=1 already works without other fold restrictions. For H=10 normalize B₀ to +2 by sign. Direct averaging gives Σ_j B_j/(12 ord(j)²) by summing the parabola over a full cycle. At most one negative pair has order three, the other has order at least seven. The mean is therefore at least (2−2/9−2/49)/12>.135, sufficient for the same halving algorithm.

**FOUR-250.** There is an integer shortcut even here. Call the positive nonzero lag c, let d=gcd(c,n) and u=n/d. If either negative lag survives multiplication by u, take a multiple of u sending it closest to half a turn. The positive contribution vanishes and the two others agree in sign. Otherwise divide all lags by d and multiply by the inverse of c/d modulo u. In the new coordinates the positive lag is one and the two negative distances are distinct integers ≥2. Let a be the larger. Use t=ceil(u/(4a)), x=t/u, so 1/(4a)≤x≤1/(2a). For a≥4 the single difference F(ax)−F(x) already exceeds 2/17 by FOUR-226. At a=3 the other distance is two and the combined difference is 4x−12x²≥1/4. Undo the coordinate change by multiplying t by the same inverse.

**FOUR-251.** Run python3 -B sparse23.py. The direct energy-ten test covered all 91680 choices of c and two negative distances on odd five-free lengths from 7 through 65, with 13767 kernel choices and 77913 ratio choices. The two-fold algorithm passed 264 seeded four- and six-distance checks at 11 lengths. The three larger examples in sparse23.txt use q=17·2⁵¹², 3¹²⁰ and 7⁵⁰+2, without any divisor list. For the last example interval halving retains a modulus of (7⁵⁰+2)/3 and gives a separating size at the first multiple.

## FOUR-252 · A size finder for arbitrary amplitudes and ring lengths

Here is a simpler use of the same calculator. Given a sparse nonzero integer difference B of jump profiles on **any** ring q≥2, find one size where the difference in MSE is at least

    max(2/25, 2√H/61),    H=Σ B_j².

The input need only satisfy reflection symmetry, sum zero and even fixed entries. If H=4 use the two-distance algorithm of FOUR-06 with the corrected ratio-three choice (at order ten ratio three use t=1). Otherwise H≥6 since the energy is even and reflection and parity exclude energy two. Write s for support size. Locate an argument m with P(m)²>.999 H using FOUR-244 on the polynomial P²/H, of mean one. This uses at most s² character terms and the normalized coefficients are bounded by one by Cauchy. Test the first K=200 ceil(√s) multiples of m. Indeed |E|≤√(sH)/8 by FOUR-02 and Cauchy. If none reached 2√H/61, FOUR-05 gives

    |P(m)|/√H ≤ 60/61 + 2π²√s/(8K) < √.999,

a contradiction. At H≥6 this threshold exceeds 2/25. Thus one size suffices and locating it uses O(s² log q) trigonometric terms plus O(s K) integer terms. The search requires neither the factorization of q nor an array of length q. Normalizing before the sine sums keeps the trigonometric precision independent of amplitude. Integer products and normalization still pay the input bit cost.

**FOUR-253.** Run python3 -B anysize.py. The 39200 ordinary two-distance choices on lengths 5 through 100 passed (20027 equal-order and 19173 different-order). At seven lengths through 2¹²⁰+1 a zero-versus-one lag difference and its 3⁵⁰⁰ multiple selected identical sizes. The 140 seeded six-distance examples all succeeded at the first multiple. See anysize.txt. The threshold comparison uses integer squares.

## FOUR-254 · How to pick one size before seeing either signal

A signal-independent experiment works on every ring. Pick m uniformly modulo q. Independently for each prime p dividing q, with probability 1/(p²+1) multiply m by p modulo q. Fold to the smaller of the two reflected sizes. A zero result can be replaced by any valid size. For any two jump profiles let E be their MSE difference, B their jump difference and H=Σ B_j². Then

    expected E(size)² ≥ H/900.

The square here measures the power of the difference between two mean square errors. It is a fourth-order measurement in the original cell amplitudes. The distribution above needs only the length. It works simultaneously as an expectation guarantee for every pair.

Indeed, draw a squarefree k with probability π²/(15k²). Its prime indicators are independent with those probabilities by the Euler product. Factors prime to q permute the independent uniform m, so km has precisely the proposed law before replacing zero. FOUR-05 gives P(m)=30 times the conditional expectation of μ(k)E(km). Square by Jensen and average by Parseval. For a difference supported on s sites, |E|²≤sH/64. Consequently for 0≤a<1/30 and H>0, a single draw gives |E|≥a√H with probability at least (1/900−a²)/(s/64−a²). Repeated independent draws amplify this guarantee.

## FOUR-255 · Sharp minimax constant across lengths

No choice of size law depending only on q improves the constant 1/900 uniformly over the jump lattice. This concerns the full lattice in FOUR-225. Sharpness for actual binary pairs is a separate question.

Take primes p≤M and the box of positive integers ∏p^e with exponents 0≤e<L for even L. Place amplitude (−1)^(Σe) at each such lag and its negative on a sufficiently large prime ring (both reflected lags receive the same value). This is a zero-sum lattice vector. Choose the modulus larger than twice M times the largest box integer. Normalize its transform P to unit mean-square norm. For each k≤M, P(k·) differs in this norm from (−1)^Ω(k)P by o(1) as L grows with M fixed, where Ω counts prime factors with multiplicity. Indeed the two exponent boxes differ by a fixed translation, so only a vanishing fraction of sites differ, and there is no wrap ambiguity. For every larger k the norm of P(k·) is at most one by permutation or P(0)=0. Thus the forward series gives, first letting L grow and then M grow,

    ‖E‖₂ / √H → (1/(2π²)) ∏_p (1+1/p²)⁻¹ = 1/30,

using uniform root mean square and the original unnormalized signals. The tail costs at most Σ_{k>M}1/k² before the prefactor. Finally multiply all lag indices by a uniform nonzero residue. Any prechosen nonzero size then sees the uniform nonzero average, changing the mean square only by q/(q−1). At least one such dilation is no better than that average against any proposed size distribution. This gives the upper bound matching FOUR-254.

## FOUR-256 · The exact cost of uniform sizes

For uniform m modulo q including zero, the sharp all-length bound on √H/‖E‖₂ is

    2π² ζ(3/2)/ζ(3).

Indeed the map E(m)↦E(km) has norm at most √gcd(k,q)≤√k by counting preimages, so FOUR-05 gives the squarefree sum at exponent 3/2. To attain the limit take q=∏_{p≤M}p^n. Set E(m)=∏ f_p(v_p(m)), using valuations capped at n, f_p(v)=(−√p)^v for v<n and zero at n. Under uniform m the components are independent. Each shell v<n has equal squared mass, since its probability is (1−1/p)p^(−v). Multiplication by p acts on its factor as multiplication by −√p except on the last occupied shell and leaves all other factors unchanged. Every prime outside the product acts as the identity. Factor the absolutely convergent inverse as an Euler product. The squared norm ratio is exactly

    (2π² ∏_{p>M}(1−p⁻²))² ∏_{p≤M} [(1−1/n)(1+p^(−3/2))²+1/n].

Let n and then M grow. These even readings vanish at zero. Approximate them by rational even readings with zero unchanged, invert via FOUR-01 and scale by a common even denominator to recover integer lattice examples arbitrarily close in ratio. Omitting zero from the uniform law changes the squared ratio by (q−1)/q, preserving the limiting sharp constant.

## FOUR-257 · A finite failure of uniform sampling

Run python3 -B size_law.py. Replace √p above by t=floor(1000√p)/1000 using the SAMcalc 40-trit square-root lower endpoint. Write a=Σ_{i=0}^{n−2}(t²/p)^i and b=(t²/p)^(n−1). The local squared norm ratio becomes [a(1+t/p²)²+b]/(a+b). The global squared prefactor is 144/∏_{p≤M}(1−p⁻²)². For M=5,n=5, q=24300000, the total is 900.3540305876313, exceeding 900 even with the nonzero-size adjustment. For last primes 5,7,11 the first exponents in this family exceeding 900 are 5,4,3 (size_law.txt). This supplies an exact reason to prefer the biased law for a uniform guarantee. SLC GEN5_LOG_EVALUATE at 192 bits returned CERTIFIED_LOG_EVALUATION with sign POSITIVE for log of the first ratio divided by 900 (FOUR_SIZE_LAW, size_return.txt). The exact input is in FOUR_SIZE_LAW.json. No control_outcome was returned.

## FOUR-258 · Binary records attain the minimax limit at every length asymptotically

The question after FOUR-255 has a stronger answer. For each length q let V(q) be the best, over size distributions, of the worst expected squared MSE difference divided by H over pairs of **binary records of equal weight floor(q/2)** with H>0. Then

    lim V(q) = 1/900.

The limit runs through all lengths. The same limit holds without the weight restriction by inclusion and FOUR-254. In fact the pairs in the upper bound can differ on an arbitrarily small fixed fraction of the circle. The distribution can depend on q but is chosen before the records. This is one-size experimental design. It does not limit a choice made from knowledge of the pair, as in FOUR-252.

Here are the ingredients. Use normalized root mean square on frequencies m modulo q. Write T_k P(m)=P(km) and A=Σ T_k/(2π²k²), so E=AP. Ratios are unchanged by scaling both P and E. Fix M and a box J of products of primes ≤M with exponents 0 through L−1. Put S=|J|, D=max J and σ(j)=(−1)^Ω(j). Choose a target t uniformly modulo q. Keep only t of order >2D and distance at least δq from zero on the circle, for fixed 0<δ<1/2. Set everything to zero for discarded t. For retained t put

    U_t(m) = Σ_{j∈J} σ(j) [jm=±t mod q].

The initial idea of moving a frequency box by a random multiplier works on prime rings. Taking **all preimages** instead gives the same shift of exponents on composite rings, even at noninvertible multipliers (FOUR-259).

For fixed m of order >2D, the signed residues ±jm are distinct, so the indicators as functions of t have disjoint support. At smaller orders every term vanishes by the cutoff on t. Hence ‖U_t(m)‖ over random t is at most b=√(2S/q), uniformly in m. Conversely the joint mean square over t and m is at least

    b² (1−2δ−o(1)).

Indeed for each j the residue jm is uniform on a subgroup of size ≥q/D. Its probability of falling near zero is ≤2δ+O(D/q), and the number of residues of order ≤2D is bounded for fixed D. Each good residue gives two valid targets. This argument also holds conditional on any fixed residue class of m modulo a fixed divisor n of q, replacing the subgroup by a coset of size ≥q/(nD).

For fixed k≤M, T_k U uses indices kJ. On the intersection with J the signs agree with σ(k)U. Apply the preceding disjointness argument separately to the two unmatched sets (for kJ use the argument km). Uniformly in m,

    ‖T_k U_t(m)−σ(k) U_t(m)‖ over t ≤ 2b √(1−|J∩kJ|/S).

The square root tends to zero at fixed M as L grows by the box translation rule. For all other k use the trivial bound 2b. Thus uniformly in m,

    ‖AU_t(m)−U_t(m)/30‖ over t ≤ b ε(M,L),

where ε tends to zero by first making the tail beyond M small then taking L large. This uses the absolutely convergent signed Euler product of FOUR-255. All these estimates precede any choice of size law.

## FOUR-260 · Writing sparse signed spectra with binary cells

For fixed M,L,δ each U_t takes values 0,±1 and has support of size at most 2Σ_{j∈J} j, since jm=t has at most j solutions. All occupied m satisfy dist(m,0)≥δq/D. More generally let U be any real reflected array with bounded amplitudes, bounded support size and that same distance restriction, with bounds independent of q.

For each positive frequency pair ±m of positive amplitude U(m), include in the first word's cell probability at i the term

    η √U(m) cos(2πmi/q) / sin(πm/q).

Start at 1/2. Use the negative amplitudes with absolute values for the second word. At a self-reflected frequency halve the coefficient. Take fixed η>0 small enough that both probability arrays lie in [1/4,3/4]. The ordinary Fourier sum of a cosine at its own nonfixed frequency is q/2. Multiplying squared magnitudes by the difference factor 4 sin²(πm/q) thus gives the desired signed jump spectrum η²q² U exactly for these real records.

Round the two arrays by independent uniform thresholds across cells, sharing a threshold between the two words at each cell. For either word, simultaneously at every frequency, both real and imaginary Fourier errors are O(√(q log q)) for some realization, by the bounded independent sum inequality of Hoeffding and a union bound. The expected number of unequal cells is O(ηq), so Markov's inequality allows the same realization to have O(ηq) disagreements. Zero frequency bounds the number of arbitrary cell changes needed to give each word weight floor(q/2), preserving the Fourier bound. Taking η sufficiently small gives the claimed disagreement restriction.

Let V_t be the actual signed jump spectrum divided by η²q². Expansion of squared magnitudes gives uniformly

    |V_t(m)−U_t(m)| ≤ C [log(q)/q + [U_t(m)≠0] √(log(q)/q)].

Use identical words on discarded targets. The probability of occupied m is ≤b², so the error in root mean square over t is o(b), uniformly in m. The same follows after A by absolute summability. Thus for **any** distribution of measured sizes the average over targets of the squared reading is at most b²(1/30+ε+o(1))², while the average normalized jump energy is at least b²(1−2δ−o(1)). Some nonzero pair has ratio at most the quotient. Take M,L large and δ small before sending q to infinity. This completes FOUR-258. The approximation is an existence construction. The small examples below exercise the rounding mechanism separately from this limiting order.

## FOUR-261 · Transfer any finite uniform experiment to binary records

Fix any reflected nonzero real P on residues modulo n. Even a nonzero P(0) is allowed here. The uniform power ratio ‖AP‖₂²/‖P‖₂² is a limit point of ratios for equal-weight binary pairs on growing multiples q of n. In particular the sharp constant of FOUR-256 remains sharp for actual binary records.

To see this, use the same U_t with **all positive signs**, and write W_t(m)=P(m mod n)U_t(m). The joint mean squared norm of W_t is between b²(1−2δ−o(1))‖P‖₂² and b²‖P‖₂² by the conditional coset estimate. The translation estimate with all positive signs gives

    ‖AW_t(m)−(AP)(m mod n) U_t(m)‖ over t ≤ b ε ‖P‖∞,

where ε can be made arbitrarily small as before. The following deterministic choice of lengths gives both sides of the ratio for every retained target.

Take q=nℓ with ℓ a growing prime not dividing n. Build U_t entirely modulo ℓ and pull it back to q by reduction. Choose t so all box preimages avoid the zero neighborhood as in FOUR-258 (distance from zero in q is at least the distance in ℓ). Each j now gives exactly two preimages on ℓ, all disjoint. Every retained t has ‖U_t‖₂=b with b=√(2S/ℓ). For fixed k≤M the translation error bound holds in m for each t since k is a unit modulo ℓ. For other k the norm is ≤b since multiplication is either a permutation or takes everything to zero. By Chinese remaindering the base residue and the ℓ residue are independent, so ‖W_t‖₂=b‖P‖₂ and similarly for (AP)U_t. Apply FOUR-260 to W_t, supported on ≤2Sn sites. The rounding error is o(b) in uniform norm of order two, and remains o(b) after A since ‖T_k‖≤√k. Consequently the ratios converge as claimed by taking M,L sufficiently large and then ℓ sufficiently large. Use the base examples of FOUR-256 to approach the uniform extremum. In particular strict failure of the uniform 1/900 guarantee transfers from FOUR-257.

## FOUR-262 · Small binary spectrum writer

Run python3 -B binary_power.py. For q=24a divide sites by residue modulo three. Within each class use the same random order for both words. Take 6a,3a,3a sites respectively for X and 4a in each class for Y. Both have weight q/2 and exactly q/6 sites disagree. At frequencies ±q/3 the target jump-power difference is 3q²/64 each by the three class sums. The corresponding inverse transform is (3q/64) times the periodic vector (2,−1,−1). The experiment computes relative spectral error by Parseval with SAMcalc integer convolutions, checks orthogonality of the residual to the target and takes a ternary ball square root. At q=24,384,6144,98304 the relative errors are about 1.847, .4263, .1128, .02783. Full fractions and enclosures for seven lengths are in binary_power.txt. This is a finite demonstration of the writing step with exact class counts.

## FOUR-263 · Testing a sampling design with any bounded envelope

Write λ for any size distribution symmetrized on residues modulo q (split mass equally between reflected representatives). Allow zero as a dummy size with reading zero. Let R(λ) be the infimum of 900 times expected E² divided by H over the binary pairs in FOUR-258 with H>0. Let

    T f(m) = (π²/15) Σ_{k squarefree} f(km)/k²,    W f = uniform mean of T f.

Thus W is the distribution of FOUR-254 before replacing zero. The following bounds turn the binary design question into a positive operator calculation.

* If λ(f²) ≥ r ‖Tf‖₂² for every nonnegative reflected array f, then R(λ)≥r. Indeed |P|≤30 T|E| by FOUR-05.
* In the other direction, uniformly over λ and reflected 0≤f≤C for fixed C,

      R(λ) ‖Tf‖₂² ≤ λ(f²)+o(1)     as q→∞.

Here and below ‖·‖₂ uses uniform mean. The second statement uses binary synthesis, and f may depend on the entire ring. The same bounds hold if the binary pairs must differ on at most a fixed positive fraction of the sites.

For the upper estimate take the random target construction of FOUR-259. Aim for readings Z_t=U_t f. Apply the Möbius inverse truncated to k≤K to get a target jump spectrum P_t. It is bounded, has bounded support and stays away from zero for all fixed construction parameters, since each k adds at most k times as many preimages and reduces the zero neighborhood by at most k. In root mean square over t uniformly at each m,

    AP_t = Z_t + O(Cb/K),    P_t = 30 U_t Tf + O(Cb/K) + o(b).

The first follows by summing the inverse tail using ‖Z_t(m)‖ over t ≤Cb and applying A. For the second take M≥K. Moving U_t(km) to σ(k)U_t(m) incurs arbitrarily small relative error by enlarging L at fixed K, and μ(k)σ(k)=1 on squarefree k. The remaining tail of T costs O(Cb/K). The displayed o(b) here denotes the box translation error in this limit.

Outside the occupied preimages set P_t vanishes. The probability of occupancy at any m is at most Kb². Thus FOUR-260 realizes P_t by a scaled binary pair with an additional o(b) error over t as q grows, both before and after A. Finally 0≤b²−mean_t U_t(m)² everywhere, with uniform m average ≤b²(2δ+o(1)). Weighting by (Tf)² costs at most C² times this deficit. Apply the defining inequality for R to each pair and average over t, using R≤1+o(1) from FOUR-258. Divide by b². Taking K large, then L large, δ small and q sufficiently large gives the stated estimate independently of λ and f.

## FOUR-264 · Necessary stability of the optimum

For Δ=total variation distance of λ from W,

    R(λ) ≤ 1 − 4Δ²/(1+4Δ) + o(1).

Choose reflected g equal to the sign of W−λ, choosing +1 on ties. Put f=1+u g for 0≤u≤2/3. By Jensen ‖Tf‖₂²≥(1+u Wg)². The latter exceeds λ(f²) by at least 4uΔ−u². Since ‖Tf‖₂²≤(1+u)², FOUR-263 with u=2Δ/(1+2Δ) gives the claim. Thus any asymptotically optimal design converges in total variation to W after reflection. Replacing zero changes W by o(1) since its mass is at most (π²/15)Σ gcd(k,q)/(qk²), which tends to zero by dominated convergence. For example when p divides q the optimal asymptotic mass on multiples of p is forced to approach (p+1)/(p²+1), by conditioning on the p multiplier.

## FOUR-265 · Deleting few sizes can destroy the guarantee

Total variation convergence alone is insufficient. At prime q use a target U supported with value one on ±(q−1)/2 and apply FOUR-260. Its normalized spectral error is o(q^(−1/2)) in uniform root mean square, and stays so under A by FOUR-256. Delete zero and all m with km in this pair for 1≤k≤floor(√q), using uniform sizes on the remainder. Only O(√q) residues have gone and W was uniform. On retained sizes AU contains only the tail of the dilation series. Its uniform RMS there is O(‖U‖₂/√q), by the triangle inequality since multiplication permutes residues or sends the array to zero. As ‖U‖₂=√(2/q), the binary ratio tends to zero. For comparison a pointwise lower bound λ≥(1−o(1))W suffices by FOUR-254 (ignoring the zero slot).

## FOUR-266 · Exact asymptotic price of skipping prime multipliers

Apply FOUR-254 only at a chosen subset of the prime divisors. For each omitted p with p^a exactly dividing q define

    M f(i) = (p² f(i)+f(min(i+1,a)))/(p²+1),    0≤i≤a.

Let L(p,a) be its squared operator norm for the weights w_i=(p−1)p^(a−1−i) for i<a and w_a=1. Then for **any** sequence of lengths and subsets,

    R(λ) = ∏_{omitted p} 1/L(p,a) + o(1).

The product is already a lower bound at finite q. This covers uniform sampling by omitting every prime. For q=2^a the uniform efficiency tends to (5/(4+√2))², about .853. For growing prime lengths it tends to one. Sending zero to a valid size preserves this formula, as its mass is o(1) and the upper tests below are bounded.

For the lower bound, group residues by the tuple of capped valuations. Conditional on a tuple, the sampling law is uniform within that class by invariance under all unit multipliers. Multiplying by k maps uniform classes to uniform classes, by the same invariance and transitivity. Thus by the triangle inequality the conditional RMS of Tf is at most the tensor product of the displayed M acting on the conditional RMS of f. Equality holds for functions constant on each class. Under the uniform law the class weights factor by Chinese remaindering. Under the partial law the weights at each selected prime become wM (row convention), while the others stay w. Between input weights wM and output weights w the squared norm is one by Jensen with equality at constants. At omitted primes it is L. Tensor norms multiply by successive application in each coordinate with equality on products of maximizers. Apply FOUR-263.

To see why bounded upper tests suffice, L(p,a) increases weakly with a by lifting functions of the capped valuation. It is at most ((p²+√p)/(p²+1))² by the preimage bound. This limit is attained asymptotically by f(i)=p^(i/2) below a and zero at a, since the shift multiplies by √p except on the last occupied shell of equal mass. The upper bounds have a convergent infinite product by comparison with Σ n^(−3/2). Thus for arbitrary small fixed error discard large primes and cap remaining exponents at a fixed height. The resulting finite family of test functions consists of normalized products of nonnegative maximizers for omitted factors (absolute values can only help), and constants elsewhere. They are bounded independently of q, and their norms and ratios are unchanged by lifting. FOUR-263 supplies the upper bound to arbitrary accuracy.

## FOUR-267 · Computing the price by tridiagonal determinants

Run python3 -B bias_law.py. With W₀=diag(w), test t W₀−MᵀW₀M for positive definiteness by its leading minors. This tridiagonal test clears denominators and uses exact integer bisection with step 2⁻⁶⁰. Endpoints 1 and 4 bracket L by constants and the shift bound. SAMcalc TernaryBall at 60 trits then computes reciprocal products. In bias_law.txt the first rows give p,a and the reciprocal. The remaining rows multiply for q=2310^a, using primes through the listed cutoff. At a=20 the finite lower bound for normalized efficiency rises from .61381262 for uniform sizes to .82485047 using 2 and 3, .90392751 adding 5 and one with all five primes. These are product bounds at that length, asymptotically exact in absolute error as lengths grow.

## FOUR-268 · How small a size can the scanner afford to lose?

For prime lengths there is a **square-root transition**. Delete one reflected size m, 1≤m≤q/2, from W and condition on the rest, also removing zero. For equal-weight binary records the normalized worst efficiency R obeys

* m=o(√q) gives R→1.
* m=O(√q) gives liminf R>0.
* m/√q→∞ gives R→0.

The first two conclusions hold on all lengths. The third holds whenever qW({±m}) stays bounded, and under a logarithmic strengthening below for unrestricted lengths. FOUR-269–272 give the mechanisms. This sharpens FOUR-265 to **one** erased size.

## FOUR-269 · Small erasures cost nothing asymptotically

All folded sizes in any set S with Σ_{m∈S} m²=o(q) can be lost simultaneously. This includes a whole initial segment of length o(q^(1/3)). In fact binary count variance is ≤m²/4 by the range [0,m], so |E(m)|≤m²/4 for a difference. Write E=F+Z for kept and erased parts. Truncate the inverse of FOUR-05 at K. Applied to F it gives a jump array of Euclidean norm ≤30√(W F²) by the same weighted Cauchy inequality as FOUR-254. Applied to Z it gives entries bounded by

    (2π²/q) Σ_{k≤K} (k/k²) Σ_{m∈S} 2m²/4,

since there are at most k preimages. For fixed K this tends to zero. A vector of sup norm ε subtracted from integer B leaves Euclidean norm at least (1−ε)√H by looking at the nonzero sites.

The discarded inverse tail on E has output norm ≤C√(H/K). Indeed ‖T_k‖≤√k in uniform RMS, and ‖E‖₂≤ζ(3/2)√H/(2π²) by the forward series. Combine the three bounds, take q large and then K large. This yields 900 W F²/H≥1−o(1). Conditioning can only improve the lower bound. FOUR-258 supplies the matching upper bound.

## FOUR-270 · Why the guarantee cannot collapse at the transition

Suppose a sequence of binary pairs with H>0 has m≤C√q and W F²=o(H) for the one erased size. Let D be the full inverse jump array of Z and let P_D be its Fourier transform. By FOUR-254, ‖B−D‖ in Euclidean norm is o(√H). Write a=|E(m)|/q≤C²/4. Since ‖Z‖₂≤√(2q)a, FOUR-256 implies H=O(qa²) and a>0 eventually. At frequency m the first inverse term contributes 2π²E(m). All others together are bounded by 2π²|E(m)| Σ_{k≥q/gcd(q,m)−1} k⁻²=o(qa), since km must hit ±m. Thus |P_B(m)|/q ≥ a eventually by Cauchy.

Fix small t>0 and K. Take an integer shift h divisible by 1,…,K nearest tq/m, so hm/q→t. Each frequency j in T_k Z for k≤K satisfies kj=±m mod q, whence the shift multiplier differs from one by at most 2π hm/(kq). Therefore

    (mean_j |B_{j+h}−B_j|²)^(1/2) ≤ C₁ a(t+K^(−1/2)+o(1))

with an absolute C₁. Here the first K terms use the shift bound and ‖T_k‖≤√k, the tail uses twice the same operator norm without a shift gain, and replacing D by B costs o(a). But the absolute mean of this integer difference is at most its mean square, and is at least |exp(2πihm/q)−1| |P_B(m)|/q by the Fourier triangle inequality. Consequently a constant times at is bounded by C₁²a²(t+K^(−1/2)+o(1))². Divide by a, take q large and then K large. Bounded a contradicts arbitrarily small positive t. This excludes collapse even at any fixed multiple of √q.

## FOUR-271 · Binary rounding by counting transitions

The independent-cell method in FOUR-260 pays for q random terms. For a slowly varying probability record p in [1/4,3/4] of total variation O(m), one can pay for O(m) independent terms instead. Partition consecutive cells greedily into maximal blocks of internal variation ≤1/4. Each completed block including the edge into the next spends >1/4, so there are O(m) blocks.

Within a block, assign mass |p_i−p_{i−1}| to the binary word switching at i in that direction. Add constant-one mass equal to the initial probability minus the sum of downward steps, and constant-zero mass equal to one minus the initial probability minus the sum of upward steps. Both are nonnegative. Telescoping gives exactly the desired marginals. Draw blocks independently. Each block extended by zeros has bounded jump ℓ¹ norm, so the centered jump Fourier error at any frequency has fourth moment O(m²) by expanding the fourth power of independent centered sums.

If Σ p_i=q/2 and block lengths are at most O(q/m) (subdivide longer blocks first, still O(m) total), the count error has fourth moment O(q⁴/m²). Repair weight to floor(q/2) by changing r excess ones to zero, or r excess zeros to one. Take r consecutive occurrences in cyclic order of the majority symbol. Some such choice meets O(1+rm/q) runs since the whole record has O(m) runs and a uniform starting occurrence includes each run start with probability r divided by the majority count. Its change in jump ℓ¹ norm is O(1+rm/q). Thus even after repair the fourth moment bound O(m²) holds uniformly. Constants here only require a fixed bound on variation divided by m.

## FOUR-272 · Isolating one erased size above the transition

Write d=qW({±m}) and suppose m/(√q (1+d)^6)→∞. Pick K→∞ with d=o(K) and K⁶=o(m/√q). Let Z be the indicator of the erased pair, and P the inverse of Z truncated after K. It is supported on at most 2Σ_{k≤K}k sites, has bounded amplitude and vanishes at frequencies of circular distance <m/K from zero. In uniform RMS its norm is comparable to 1/√q, since the full inverse has this order by the forward and inverse bounds and the tail costs O(1/√(Kq)).

Let ‖·‖_W denote RMS for the biased law including zero. Also in this norm ‖T_k‖≤√k. Indeed W is a mixture of uniform laws on subgroups, on each of which multiplication has kernel of size ≤k. Consequently ‖P‖_W=O(√(d/q)) and ‖AP−Z‖_W=O(√(d/(Kq))).

Use the probability synthesis of FOUR-260 with ηq=A₀=c m/K³ for a small absolute c. Each of O(K²) cosine coefficients is O(A₀ K/m) by the frequency lower bound, so probabilities stay in range. Total variation is O(A₀K²)=O(m), by cancellation of the sine denominator with the first difference. Round both words by FOUR-271. Write V for the resulting signed jump power divided by A₀². Expanding the squared magnitudes and using the second and fourth moment bounds gives at each frequency j

    expected |V(j)−P(j)|² ≤ C (m²/A₀⁴ + m |P(j)|/A₀²).

Use the direct bound on the weighted mean of |P| from the defining inverse sum. For either measure ν (uniform or W), ν|P|≤2π²Σ_{k≤K}ν(T_k Z)/k²≤C(1+log K)ν(Z), since subgroup preimages have multiplicity ≤k. Thus q times the expected squared errors in both norms tend to zero, bounded by a constant times

    q K¹²/m² + (1+d)(1+log K) K⁶/m.

Indeed K⁶=o(m/√q), K≤q eventually and d=O(1+log q) by summing the defining W series with preimage bound min(k,q). Select a realization good in both norms. Then ‖V‖₂ is comparable to 1/√q, whereas the W norm of AV outside the erased pair is o(1/√q) by the bounded forward operator. Renormalization costs 1+o(1). The resulting ratio tends to zero. At prime lengths d≤2, giving the stated transition. The unrestricted composite case with m/√q growing more slowly than the extra density factor remains open.

## FOUR-274 · Two adjacent missing sizes have opposite effects

Take L→∞, m=L!, h=floor((log L)^(1/10)) and q=(m/h)². Use W with zero and the specified reflected size removed and renormalize. Then

    omit m       R → 1
    omit m+1     R → 0.

Both sizes divided by √q go to infinity. A single step separates asymptotically full power from vanishing power for the worst equal-weight binary pair. This resolves the universality question of FOUR-273 in the negative. It also explains why ignoring the prime factors in the upper construction loses information. High weight at a size and at many of its submultiples makes it expensive for a binary word to concentrate the reading there alone.

**Density (FOUR-275).** Before reflection the exact density relative to uniform is

    q W(j) = ∏_{p|q} (p²+p[p|j])/(p²+1).

Indeed a selected prime multiplier produces a uniform residue on multiples of p, with density p there. The averaging factors separate by Chinese remaindering. In the example every prime ≤L divides q for large L. The neighbor m+1 is coprime to q so its density is ≤1, giving the second limit by FOUR-272. For each k≤√L, m/k is divisible by every prime ≤L. For p dividing k, both k and 2k occur among the factorial factors, so a copy of p remains. Thus these sites have the same density D as m, with D≥c log L. To see this, ∏(1+p⁻²)⁻¹ is bounded below by a positive constant and ∏(1+1/p) dominates the squarefree reciprocal sum through L. Every integer is squarefree times a square, so the harmonic sum through L is at most ζ(2) times that squarefree sum.

**Two costs of a fixed loss (FOUR-276).** For a general erased pair ±m suppose 30√(W F²)≤(1−ε)√H with fixed ε>0 in the notation of FOUR-269. Write z=|E(m)|. The inverse bound FOUR-256 applied to Z gives

    √H ≤ C_ε z/√q.

Also z≥c_ε q. Indeed choose K fixed large enough that the inverse tail on E costs at most ε√H/2 as in FOUR-269. The truncated inverse of Z has entries bounded by C_K z/q. By integrality its subtraction leaves Euclidean norm ≥(1−C_K z/q)√H. Yet the truncated inverse of F plus the tail has norm ≤(1−ε/2)√H.

**A binary obstruction (FOUR-277).** Suppose m=o(q) and each squarefree k≤J divides m with qW(m/k)≥D, where J grows. The inverse of Z at frequency m/k has magnitude at least π² z/k² for all large q. The index k itself contributes 2π²μ(k)E(m)/k². All other contributing indices lie in the two progressions ±k modulo q/gcd(q,m/k), of spacing at least qk/m. The remaining absolute sum is O((m/q)² z/k²).

Sum the magnitudes weighted by k² over those squarefree k. There are at least (2−ζ(2))J−O(1) of them by excluding multiples of squares. For the inverse of F the cost is at most

    C J^(5/2) √(q/D) √H ≤ C_ε J^(5/2) z/√D

by Cauchy and the W operator bound of FOUR-272 applied to the inverse. In contrast the **whole** spectrum P of the two records satisfies

    Σ k² |P(m/k)| ≤ (2πm/q)² Σ_j (|X̂(j)|²+|Ŷ(j)|²) ≤ 8π²m²,

since each jump transform has a first-difference multiplier and each binary word has squared norm ≤q. Consequently taking J=floor(c'_ε D^(1/3)) with sufficiently small constant, when permitted by the divisibility condition, forces J z≤C m². Combining with FOUR-276 rules out a fixed loss whenever D→∞, every squarefree k≤D^(1/3) divides m with density there at least D, and m²/q=o(D^(1/3)). In the factorial example take D=c log L. The upper bound h²≤(log L)^(1/5) finishes the first limit. The general classification between this criterion and FOUR-272 remains open.

## FOUR-278 · Checking the weights

Run python3 -B cliffs.py. A direct probability update for every multiplier agrees with the product formula on all 20099 residues at lengths 2 through 200. The larger demonstration uses the same prime support with h fixed at 2 for convenience. Each row in cliffs.txt gives L, bit length of q, enclosures for the densities at m and m+1 and their ratio. At L=65536 the ratio lies in [12.01123855,12.01123856]. The code checks the submultiple divisibilities through floor(√L) and coprimality at the neighbor. These finite checks measure sampling weights only. The asymptotic efficiency statement uses growing h in FOUR-274.

## FOUR-279 · One ring displays every pattern of safe and costly erasures

For each growing width n there is **one length q** with 2ⁿ disjoint windows of n consecutive sample sizes, one for each binary mask. Mark the sizes where the mask has a one as protected. In the equal-weight binary experiment of FOUR-268, choose any subset of the displayed sizes to erase and condition W on remaining nonzero readings. Uniformly over these choices,

* erasing only protected sizes gives normalized efficiency R→1, even erasing every protected size in every window at once,
* erasing even one unprotected size gives R→0.

All displayed sizes are asymptotic to n√q. Protection here means the reading can safely be lost in this experiment. This statement concerns the geometry of the measurement sizes before choosing either binary word.

**Placing the windows (FOUR-280).** Let N=n2ⁿ and K=n⁴2ⁿ. Assign each position i=0,…,n−1 a disjoint core of K primes greater than n. Write P for their maximum. Reserve one more prime greater than P. Extend each core with its own new primes until the product of (1+1/p) in each group exceeds 10D for D=P⁶N². This is possible since the unrestricted product diverges by FOUR-275. Let Q be the product of all primes used, including the reserve, and q=Q⁴. For a mask choose 0≤r<Q with

    r ≡ −i modulo the primes of group i if bit i is one,
    r ≡ 1 modulo the primes of group i otherwise,
    r ≡ 1 modulo the reserve prime.

Use sizes nQ²+r+i. Chinese remaindering gives distinct starts and the reserve separates starts by more than n. Every unprotected size is coprime to Q by the residue choices. A protected u is divisible by its entire group. For each core prime p of that group the test lag j=u/p has qW(j)≥D by FOUR-275, since at most the factor 1+1/p is lost and ∏(1+1/p²)⁻¹≥6/π². These test lags exceed the whole spread Q+n for large n. Their only multiple inside the displayed range is their own u.

**Simultaneous protection (FOUR-281).** The deleted mass is o(1) by the O(log q/q) maximum atom bound and N≤Q. Any unprotected deletion therefore suffices for collapse by FOUR-272, since more deletions can only reduce the unnormalized numerator on the same witness.

Suppose instead all deletions are protected and a fixed loss occurs. As in FOUR-276 let Z contain the erased readings of a witnessing pair, z the largest magnitude at some u. The same two inequalities with at most N erasures give

    √H ≤ C_ε √N z/√q,    z ≥ c_ε q/N.

Indeed the first uses the RMS of Z and the second uses the sum of its absolute values. Test the inverse at j=u/p for the K core primes p of that position. The only contribution before index q/(2j) comes from p, by the spread bound. The remaining absolute tail is O(zj/q)=O(zn/(pQ²))=o(z/p²) uniformly. Hence the sum of inverse magnitudes weighted by p² is at least π²Kz. On the kept part F the corresponding sum is at most

    C P² √K √(q/D) √H ≤ C_ε P² √(KN/D) z = o(Kz).

On the full spectrum the sum is O(u²) by the cell Parseval bound of FOUR-277. Thus Kz=O(n²q), contradicting Kz≥c_ε Kq/N=c_ε n³q. All estimates are independent of which protected sites are erased.

**Arithmetic controls (FOUR-282–284).** Run python3 -B mask_law.py and python3 -B all_masks.py. The engine has a special CRT register for powers of three. Here unrelated prime groups require general Chinese remaindering, implemented by successive integer congruences with primes from SAMcalc sieve_primes. The earlier mask_law_initial.py asserted that the gcd with Q² was exactly the assigned group product. Extra powers are possible. The assertion failed at width two (mask_law_initial.txt). Using the radical Q instead checks exactly the required divisibility. The corrected mask_law.py tests individual windows for the simpler q=Q² design with unextended groups, including all width-12 masks (mask_law.txt). Its columns give width, primes per group, bit length, mask count, test-lag count and density bounds at unmarked and marked positions.

The simultaneous all_masks.py checks the upgraded fourth-power placement. Columns in all_masks.txt give n, core size used, largest core prime, bit length, distinct sizes, distinct test lags. At width 12 the check covers 49152 distinct sizes and 98304 distinct test lags using four primes per group. These tests concern placement and isolation with small prime groups. The asymptotic efficiency argument uses the larger extended groups above.

## FOUR-285 · Losing the first r readings, at every length

Let W be the squarefree sampling law conditioned on removing zero and all folded sizes 1 through r, with at least one size left. For equal-weight binary pairs as in FOUR-258, write x=r/√q. Then through **all** lengths,

* x→0 gives R→1, even for deleting any subset of this prefix.
* Bounded x gives a positive lower limit, also for any subset.
* x→∞ gives R→0.

The lower estimates use how much variance binary cells can put at many low frequencies simultaneously. The single-size arithmetic fluctuations of FOUR-274 cannot prevent loss of power when a whole interval is missing.

## FOUR-286 · A quantitative small-prefix estimate

For frequency arrays use uniform RMS denoted by ‖·‖. Two elementary estimates for the jump-power difference are

    max |P| ≤ Σ |B_j| ≤ H,     Σ_{0<|j|≤q/2} |P(j)|/j² ≤ 8π²,

where frequencies are counted once in centered representatives. The first is integrality. The second follows from the first-difference factor ≤4π²j²/q² and Parseval for the two cell vectors. Hence ‖P restricted to |j|≤u‖≤√8 π u√(H/q).

Let Z be E restricted to the erased sizes and F the remaining part. For k≤q/(2r), the map m↦km on 1≤|m|≤r covers frequencies of absolute value ≤kr at most twice. Therefore the forward series bounds ‖Z‖/√H by an absolute constant times

    Σ_{k≤q/(2r)} min(1,kx)/k² + Σ_{k>q/(2r)} k^(−3/2).

In the last sum use the full dilation norm. For r≥1 and x≤1 this gives O(x log(e/x)), since √(r/q)≤x. The uniform inverse bound of FOUR-256 controls the jump error from Z. The weighted inverse bound of FOUR-254 on F now gives R≥1−O(x log(e/x)). Conditioning can only help this lower estimate. This supersedes the prefix exponent 1/3 in FOUR-269.

## FOUR-287 · A positive bound at the transition

More precisely for fixed C≥1 and r≤C√q, the limiting lower efficiency is at least c/C⁴ for some absolute c>0. Put ρ=30‖F‖_W/√H for an individual pair. Constants below are absolute. If ρ is sufficiently small, ‖Z‖≥c₀√H since ‖E‖≥c₁√H by FOUR-256 and W dominates a positive constant times uniform by FOUR-275. Therefore

    Σ_{|j|≤K C√q} |P(j)|² ≥ c₂ qH

for some sufficiently large absolute K. Indeed the forward terms beyond K contribute O(√(H/K)) in RMS, and the first K restricted terms only use those frequencies, each with multiplicity at most two for large q.

Fix small t>0 with Kt<1/4. Let h be the nearest multiple of lcm(1,…,L) to t√q/C for a fixed large L. Write Δ for translation by h minus identity on jump arrays. For k≤L and kj in the erased set modulo q, h divisible by k gives a shift multiplier bounded by 2πhr/(qk). The first L inverse terms applied to Z thus cost O(t+o(1))√H in Euclidean norm after translation difference. The remaining terms cost O(1/√L)√H by the uniform dilation bound ‖T_k‖≤√k and ‖Z‖≤‖E‖=O(√H). The kept terms together cost ≤2ρ√H. By integrality,

    max |Fourier(ΔB)| ≤ Σ |ΔB| ≤ Σ |ΔB|² ≤ C₃ (ρ+t+1/√L+o(1))² H.

For 0<|j|≤KC√q the multiplier is also bounded **below** by c₄ t|j|/(C√q) for sufficiently large q. Thus in that band

    Σ |P(j)|² ≤ max |Fourier(ΔB)| · (C√q/(c₄ t)) Σ |P(j)|/|j|
                ≤ const · max |Fourier(ΔB)| · C² q/t,

by FOUR-286. Combining with the required band energy gives ρ+t+1/√L+o(1) ≥ c₅√t/C. Choose t a sufficiently small absolute multiple of C⁻², then L sufficiently large depending on C. This forces ρ≥c₆/C², giving the claim after squaring. The proof covers arbitrary erased subsets in the prefix.

## FOUR-288 · A whole high interval contains a cheap site

For any interval of l consecutive residues, W gives mass at most

    l/q + O(log(e q)/q).

Indeed the law of km for uniform m has mass at most l/q+gcd(k,q)/q on the interval. Average with the squarefree weights as in FOUR-272. Thus if r=o(q) and r/√q→∞, some size between r/2 and r has bounded density and its erasure forces collapse by FOUR-272. Conditioning on the remaining readings changes the bound only by 1+o(1). More generally any erased interval of length at least log q, with minimum size divided by √q tending to infinity, suffices whenever retained mass is bounded below.

If r/q stays bounded below on a subsequence, take f the indicator of all erased residues in FOUR-263. Then λ(f²)=0 and ‖Tf‖² is bounded below by a positive constant just from the k=1 term and nonnegativity. This case forces collapse even with arbitrary redistribution onto the remaining sizes. Together the two cases cover every sequence in FOUR-285 by subsequences.

## FOUR-289 · No redistribution can rescue a long missing prefix

Even if the experimenter chooses **any** distribution on sizes above r, the best normalized binary efficiency tends to zero when r/√q→∞. In fact, with X=min(r,q^(.55)), it is at most

    O(q/X²) + o(1)    for X≥√q.

The little-oh is uniform in the design. Thus the full square-root transition of FOUR-285 holds for the optimized experiment too. For fixed C≥1 at r≈C√q the resulting lower and upper orders as functions of large C are C⁻⁴ and C⁻². This was the gap at this stage. FOUR-333 closes it for limiting curves, with the uniformity qualification given there.

The main difficulty is that the experimenter might put almost all mass at sizes where a small rounding error interferes with a large Fourier mode. We will preserve selected frequencies with much higher accuracy than the background. This section is a mathematical construction. It does not require an installed optimization operation.

## FOUR-290 · Constrained rounding with a fourth-moment guarantee

Consider a finite collection of b independent-choice menus, each specified by a probability vector on finitely many alternatives. We want one alternative per menu. Specify d≥1 linear statistics with coefficients bounded by one in absolute value. There is a joint random rounding with errors at most 4d in each specified statistic and expected fourth power of error O(b²+d⁴) for **every** linear statistic with coefficients bounded by one. Error means departure from the original fractional value. Dependence between menus is permitted.

First a linear algebra fact. On a subspace of dimension ≥N/4 in N coordinates there exists a positive semidefinite covariance U of trace one supported there with U≤8 diag(U) in matrix order. Otherwise separate the compact convex set of 8 diag(U)−U from the positive semidefinite cone. This gives a positive semidefinite witness Y with Y−8 diag(Y) strictly positive on the subspace (test rank-one covariances). Add sufficiently small positive identity to Y to retain strictness. Scale by the inverse square roots of its diagonal on both sides. The resulting correlation matrix must exceed 8 in Rayleigh quotient on a subspace of dimension ≥N/4, impossible since its trace is N and eigenvalues are nonnegative.

Start at the probability coordinates x, freezing all zeros and ones. With N>4d fractional coordinates there are at most N/2 remaining menu-sum constraints. Impose those and the d statistics on increments. In the resulting kernel use the covariance above. Draw a signed unit eigenvector v with probability its eigenvalue, choosing either sign equally. Increment by h v with h the minimum of the distances of all fractional coordinates to both endpoints and 1/(100N). This is a bounded martingale. Hold the covariance fixed until a coordinate reaches an endpoint, including by a limit. Indeed if no endpoint is reached in finite time the vector converges almost surely, and the expected sum of squared step lengths is bounded by the bounded second moment by martingale orthogonality. Hence h tends to zero and the limit has a new endpoint. Restart on the smaller face, at most the original coordinate count many times.

Here is the moment estimate including these limits. For any coefficient vector |f_i|≤1 write S=f·(x−x_initial) and V=Σ f_i² x_i(1−x_i)≤b. For |θ|≤1/512 the process

    exp(θ S + 128 θ² V)

is a supermartingale up to the final rounding. In one step its exponent changes by
u=θ h g·v−128 θ² h² D, with g_i=f_i+128θ f_i²(1−2x_i), D=Σ f_i²v_i²≤1 on active coordinates. Then |g_i|≤1.25|f_i|, |u|≤1, and E(g·v)²≤8(1.25)² E D. Thus E u=−128 θ² h² E D and E u²≤26 θ² h² E D by squaring with factor two. Apply exp(u)≤1+u+u² on this interval. Bounded convergence passes through face changes. At N≤4d round each remaining menu arbitrarily. Before this last operation E exp(θ S)≤exp(128θ²b). Taking both signs at θ=1/(512√b) and using cosh(z)≥z⁴/24 gives the fourth moment O(b²). The last operation costs ≤4d in every statistic. This establishes the claim.

## FOUR-291 · A prime erased size keeps the binary writer bounded

Take m uniform over primes between X/2 and X, a set of size ≫X/log X by the prime number theorem. All estimates are for sufficiently large q. Put K=floor(q^(.30)), Z_m the indicator of ±m, and

    P_m = 2π² Σ_{k≤K} μ(k) T_k Z_m / k².

As in FOUR-272, ‖P_m‖₂ is comparable to 1/√q. Write A₀=cX with c sufficiently small. We can now use the synthesis of FOUR-260 with η=A₀/q **without** a negative power of K in the amplitude.

Indeed the combined absolute cost of all cosine coefficients is bounded by a constant times

    X Σ_{k≤K} (1/k) Σ_{j:kj=±m} 1/dist(j,0),

using √(sum)≤sum of square roots, and circular distance in index units. For k=1 this costs O(1). For k>1 no solution can have signed kj=±m as integers since m is prime and k<m. Hence distances are ≥(q−m)/k and for each sign the solutions have spacing at least q/k. The remaining cost is O(X K log(2K)/q)=o(1). Probabilities therefore stay in [1/4,3/4] for small c. Total variation is O(X) by Cauchy on the q cell differences. Indeed their squared sum for both arrays together equals A₀² Σ_j |P_m(j)|/q. For every k≤K having a preimage, gcd(k,q) divides the prime m>k and hence equals one. There are only two preimages, giving Σ|P_m|≤4π²Σ k⁻².

## FOUR-292 · Uniform control against any allocation of the remaining budget

Use the one-switch menus of FOUR-271 with parameter X for the two probability records. Use FOUR-290 separately on each word. Include the total count, scaled by the maximum allowed block length, and both components of the jump Fourier sum at every preimage for k≤J=floor(q^(.05)). Each block alternative extended by zeros has jump ℓ¹ norm at most two, so a constant scaling suffices. Here d=O(J) and b=O(X). Repair count as in FOUR-271. The error in count is O(Jq/X) and the repair adds jump ℓ¹ error O(J). Hence at each primary frequency the jump Fourier error is O(J) deterministically, and at every frequency its fourth moment is O(X²). The count repair gives binary words of weight floor(q/2).

Let V be actual jump-power difference divided by A₀². For each frequency j, averaging over rounding conditionally on m gives

    E |V(j)−P_m(j)|² ≤ C [X⁻² + |P_m(j)| (J²/X² if primary, 1/X otherwise)].

This follows by expanding the squares, since the sum of the ideal jump powers is A₀² |P_m|. For fixed j and k, at most one admissible prime m satisfies kj=±m. Thus over random m the mean |P_m(j)| is O(log X/X) and its contribution away from primary frequencies is O(log X/(XJ)) by the k-tail. Uniformly in j the total expected squared error is therefore

    O(X⁻² + J² log X/X³ + log X/(J X²)).

Applying A preserves this bound up to an absolute factor by the triangle inequality in root mean square over all randomness. The inverse truncation error AP_m−Z_m has expected squared value O(log X/(X K²)) at every j. Indeed for each omitted k the RMS of T_k Z_m(j) is O(√(log X/X)), and the sum of absolute tail coefficients is O(1/K). Apply A again to this inverse tail.

Since X≥√q, all terms except O(X⁻²) are o(1/q). For any size distribution above r the target Z_m vanishes at every retained size. Thus the average numerator for the scaled spectra V is O(X⁻²)+o(1/q), independently of the distribution. Their average denominator is at least c₀/q when X≥C₀√q for sufficiently large absolute C₀, by the reverse triangle inequality using ‖P_m‖₂ and the same rounding estimate. Some pair with nonzero denominator achieves at most the ratio of these averages. For smaller X≥√q enlarge the constant using FOUR-258. This establishes FOUR-289.

## FOUR-293 · A sharp critical exponent for quarter-full records

The C⁻⁴ lower bound in FOUR-287 used only binary cells. It is attained in order for conditioned W along a sequence of rings by pairs each of weight q/4. This changes the fill level from the half-full question in FOUR-289. The distribution is fixed by W. Here r≈C√q, first take q large for fixed large C.

Let L be divisible by 4 and by every integer through a growing cutoff M (take e.g. M!), N a prime between C²L/40 and C²L/20 for large L, and q=NL. Both N and 3N lie below r. Let X+Y be one on the first half of each L-block and zero on the second. Only frequencies j=Nl can contribute to the difference of jump powers because that difference is the real cross product of the jump transforms of X+Y and X−Y. Put b_i equal to the sum of X−Y across the N repeats at position i. Any integers in [−N,N] of parity N are possible on the active half. Set b=0 elsewhere. Weight q/4 requires Σ b_i=0.

For θ=2πl/L the jump transform of X+Y is N(1−(−1)^l). For odd l the signed power is therefore

    4N sin(θ/2) Σ_{0≤i<L/2} b_i sin((i+1/2)θ).

Take ideal real counts on this half

    b_i = (N/5) [sin(x_i) − sin(3π/L)/sin(π/L) · sin(3x_i)],    x_i=2π(i+1/2)/L.

They are within range and sum to zero by the finite sine sum. The midpoint sines at distinct odd l below L/2 are orthogonal with squared norm L/4, by the geometric series. Thus only ±N and ±3N survive and both have magnitude of order N². For k≤M a preimage under multiplication by k of any of these requires k dividing N or 3N since k divides L. For k=3 there are additional preimages of 3N outside the erased region. This is a problem for the simple two-tone choice. The correction below writes the extra preimages with opposite signed powers.

## FOUR-294 · Cancelling the aliases

Prescribe ideal signed power on the positive half-frequencies Nl as follows (and reflect). Let a=L/3−1, b=L/3+1. Assign values P₃=γN² and P_a=P_b=−γN²/9. Set P₁ by the constraint

    Σ_{l=1,3,a,b} P_l / sin²(πl/L) = 0.

Take the real counts instead to be the sum of midpoint sines of these four orders with coefficients P_l/(NL sin(πl/L)). The same sine identities give the specified powers and zero sum. Since P₁/(γN²) tends to −1/9, a sufficiently small fixed positive γ keeps all counts in range. For k≤M the only nontrivial preimages of supported frequencies require k=3 (for the tones 1,3), or possibly divide a or b. But a,b are coprime to every integer through M provided L is divisible by 3 times each of them, as happens for L=M! and large M. Thus the first M terms of the forward series vanish outside the deleted prefix and reflections. The tail costs O(M^(−1/2)) times the W norm by FOUR-272. The supported sites have bounded density by FOUR-275 since gcd(l,L) divides three for l=1,3,a,b and N is prime. Hence the squared tail is O(N⁴/(Mq)).

Round (b_i+N)/2 on the active half preserving its integral total. While two fractional coordinates remain, move along their difference to either endpoint of the feasible segment, choosing probabilities preserving the conditional means. This terminates with the correct sum. Distinct coordinates have nonpositive covariance because each pair product is a supermartingale. The covariance row sums vanish, so absolute row sums are twice the variances. After conversion back to b, every unit-bounded linear combination has variance O(L). The expected squared power error at each Nl is therefore O(N²L), zero elsewhere. The W mass of multiples of N is (N+1)/(N²+1), giving expected squared norm O(NL) both before and after A. The same bound holds in uniform mean square. Relative to the ideal energy of order N⁴/q this costs O(L²/N²)=O(C⁻⁴). Choose a realization good in both norms and apply the reverse triangle inequality for sufficiently large C. The deleted mass tends to zero. This establishes FOUR-293 with the corrected counts.

## FOUR-295 · An unresolved half-full construction

For half-full words one route sets X+Y−1 equal to a balanced pattern of constant coarse blocks, writing X−Y on the zero blocks. The jump cross equations at a fixed internal offset and its reflection are the rows of the trial matrices in quarter_search.py and quarter_three.py. For d blocks, with sum-zero output and one additional imposed count equation, the trial required rank d. NumPy floating rank found no such case in the anchored two-positive two-negative search d=8..16 or three-positive three-negative search d=12..18. Outputs quarter_search.txt and quarter_three.txt are empty. A local diagnostic using random three-positive three-negative patterns at d=16,20,24 likewise gave ranks below d. This test concerns the attempted sufficient rank condition only.

## FOUR-296 · Sharp critical exponent at half fill for the squarefree law

The obstacle in FOUR-295 can be removed with three separated intervals of unequal lengths. For sufficiently large fixed C and r=floor(C√q), **the C⁻⁴ order in FOUR-287 is sharp along a sequence of lengths even for binary records of weight q/2**. The size law here is conditioned W. The optimized upper bound of FOUR-289 is a different question.

We want a periodic pattern A=X+Y−1 supported on three intervals. Let B=X−Y and let b be its counts summed over repeats. Where A is nonzero, b must vanish. First write a real harmonic target b₀ without that restriction. Then correct it on the three intervals by adding A convolved with a real odd sequence D. This preserves every power difference since the Fourier transform of D is purely imaginary. The point of unequal lengths is that solving for D becomes an ordinary rotation on a finite circle with controlled denominators.

## FOUR-297 · The interval correction lemma

Use coarse period L. Place intervals of lengths a,b,a+b with signs +,+,−, where a,b are successive Fibonacci numbers tending to infinity and comparable to L with small fixed ratios. Here b as a length is local to the lemma. Choose their starting points so the six directed differences are mutually separated and separated from zero by more than ten times the largest length. This is possible for sufficiently small ratios, for example near normalized starts 0,.13,.43. Each pair can then be treated separately. A correction D near the directed difference of starts and its odd reflection affects values on the three intervals only across that pair.

For one pair of lengths u,v, measured locally from their respective starts, prescribe row and column responses

    F(x)=Σ_{y=0}^{v−1} d(x−y),   G(y)=Σ_{x=0}^{u−1} d(x−y).

In A*D these responses are multiplied by the other interval's sign on the first interval and the negative of the first sign on the other. Assume both responses have zero sum and vanish at both endpoints of their respective ranges. Use a circle of size s=u+v with coordinates −v,…,u−1. Solve

    d(t)−d(t−v) = H(t),

where H(x)=F(x)−F(x−1) for 1≤x<u and H(−y)=G(y)−G(y−1) for 1≤y<v. Set H(0)=H(−v)=0. The sum vanishes. For consecutive Fibonacci lengths the step is coprime to s, so d exists and is unique up to a constant. Taking successive differences gives exactly the two desired responses up to constants. Shift d so the total row sum vanishes. The column sum is the same, so both are correct. Discard the unused coordinate −v and place the others at the corresponding directed difference of starts, with opposite signs at reflected locations. Use the pair (a,b) to correct both of its intervals, then (b,a+b) to correct the third with zero response on the middle one.

## FOUR-298 · Why the correction stays bounded

Normalize all response amplitudes by the repeat count N. Suppose each response consists of a bounded number of low harmonics (angles O(1/L), bounded coefficients) and high harmonics (angles bounded away from zero modulo a turn, coefficients O(1/L)). Require the continuous derivative of the low part to vanish at both endpoints. We claim **all consecutive partial sums of d** in these units are bounded independently of L. This controls A*D everywhere by summing over the three intervals, including places where the correction was not prescribed.

Take Fourier coefficients of H with normalization 1/s and use centered indices r. For the low part the bound is O(1/(L(1+|r|)²)). Indeed the first differences have size O(1/L), endpoint-adjacent differences O(1/L²) by the derivative conditions, and the sum of absolute second differences of this zero-extended difference sequence is O(1/L²) by the third derivative bound in the interior and first derivative cancellation at the cuts. Divide by s and the squared Fourier difference factor for r≠0. For each high term geometric summation gives O(1/(L(1+dist(r,r₀)))) with center r₀ at its angle in s-grid units, possibly reflected, of circular distance at least cL from zero. Differences are taken within each interval, with zero at the two unused indices, so no endpoint matching of individual high terms is needed.

For 0<|r|≤s/2 we have ‖rv/s‖_{ℝ/ℤ}≥c/|r|. Indeed the Fibonacci ratio differs from the limiting quadratic irrational by O(s⁻²) by the Fibonacci recurrence. That irrational and its complement have nearest-integer distance after multiplication by r at least c'/|r| by evaluating the quadratic polynomial at the nearest rational with denominator |r|. This gives the bound for |r|≤c''s with sufficiently small c'', and the grid spacing 1/s handles larger r. In particular the nonzero distances in any subset of h grid indices have reciprocal sum O(s log(2h)), since multiplication permutes the grid.

Choose first the mean-zero d. In bounding a partial sum, division by the rotation multiplier costs O(1/‖rv/s‖), and summing the Fourier wave costs O(s/|r|). The low bound is summable by the individual estimate above. For high terms, the product |r|(1+dist(r,r₀)) is at least a constant times s times the smaller of the two factors. Group by this smaller factor lying in [h,2h), h dyadic. There are O(h) indices, so the group costs O(log(2h)/h) by the reciprocal sum bound. This too is summable. Finally the constant adjustment of FOUR-297 is O(1/L) since each row response before adjustment is bounded and v is comparable to L. The partial sums remain bounded.

## FOUR-299 · Synthesizing the target and enforcing the weight

Take T=20. For each growing cutoff M>T choose very large consecutive Fibonacci lengths a,b and let L be a multiple of M! nearest to 1000b, taking b/M!→∞. Thus normalized lengths have positive irrational limits for the first and third, with the second tending to 1/1000. Let N be prime between C²L/(4T²) and C²L/(2T²). Then q=NL and NT≤r for all sufficiently large L. Use the pattern A of FOUR-297 repeated N times. Denote by J its cyclic first difference on the L-ring.

For a real even target Z on the q frequency grid supported on ±N,±2N,…,±TN choose T free amplitudes. Write

    P = 2π² N² Σ_{k=1}^M μ(k) T_k Z / k².

Every preimage of Nl requires k|l since k|L and N>M. Thus only k≤T contribute. The resulting support is on multiples Nu with u=(±l+jL)/k modulo L. There are finitely many such modes independent of M, either small centered integers or separated from zero by a fixed fraction of L. Each has gcd(u,L) bounded by T, since that gcd divides l. The truncated inverse tail estimate of FOUR-272 gives for unit Euclidean length of the T parameters

    ‖P‖₂ ≍ N²/√q,    ‖forward(P)−N² Z‖_W = O(N²/√(Mq)),

where norms are RMS. Indeed each original target site has W density bounded in terms of T by FOUR-275, and both operators are bounded in both norms. The lower estimate follows by applying the forward map in uniform RMS.

Choose start positions at multiples of T! near fixed limiting proportions in the open separated region of FOUR-297. They can be chosen so that |Ĵ(u)| is bounded below at every required mode. To see this, each interval contributes its sign times a starting phase times (1−exp(−2πi u length/L)). For the high terms the j/k component of the starting phase disappears by divisibility. The endpoint factors have only finitely many possible limits from the length residues modulo k. The first interval factor never tends to zero since its limiting proportion is irrational and l≠0. For each mode and residue choice the sum is a nonzero trigonometric expression in the independent starting proportions with nonzero frequencies ±l/k, so its zero set has empty interior (vary just the first start). Avoid the finitely many closed zero sets. This argument also covers low modes.

For the real target counts b₀ on the L-ring take unnormalized Fourier sums

    b̂₀(u) = P(Nu) Â(u) / (N |Ĵ(u)|²)

on those modes and zero elsewhere. Indeed the power difference on Nu is N |1−exp(−2πi u/L)|² Re(Â(u) conjugate(b̂₀(u))). All other frequencies have zero difference because the repeated centered sum vanishes there in Fourier space. The inverse Fourier coefficients in b₀/N have precisely the bounds in FOUR-298 by the first-difference factor. The mean is zero.

On each of the three intervals impose five homogeneous real linear conditions on the T parameters. Require zero total, zero values at the two end cells and zero derivatives of the low component at those cells (using centered frequencies for interpolation). A solution of unit length exists since 15<T. Apply FOUR-297–298 to cancel b₀ on the intervals. The corrected counts still sum to zero and give the same powers, with sup norm O(N). Scale everything by a small fixed positive constant to ensure |b|≤N. All implicit constants can be chosen independent of C.

There are L−2(a+b) free residues, an even number. On them round (b+N)/2 preserving the total by FOUR-294. Set X,Y to complementary bits with these counts across repeats, and on each forced interval set both to one for sign + and both to zero for sign −. Each word has weight q/2. Since |Ĵ|≤6, the same covariance calculation as FOUR-294 gives expected squared power error O(N²L) per multiple of N and zero elsewhere. Its squared RMS cost in both measures is O(NL). Applying the bounded forward operator and selecting a realization with both errors bounded gives

    R ≤ const · (1/M + L²/N²).

The normalization of the surviving distribution costs 1+o(1). This establishes FOUR-296 by taking M large at fixed sufficiently large C. The target synthesis is an existence argument, with finite interval controls below.

## FOUR-300 · Exact interval controls

Run python3 -B fib_correct.py. With seeded endpoint-zero responses summing to zero, solve both rotations, clear denominators by a b (a+b), and apply the odd correction with SAMcalc integer convolution. At period lengths 800, 2100, 5500 and 14400 all prescribed cells matched exactly. The cross-correlation with A was odd at every lag and the correction had zero sum. The columns of fib_correct.txt give a,b,L, maximum absolute scaled correction and sum. These arbitrary responses test the algebra of the correction. The uniform amplitude estimate uses the harmonic assumptions in FOUR-298.

## FOUR-301 · Round with an ordered list of priorities

Given fractional variables in [0,1] and an ordered list of real linear tests with coefficients of absolute value ≤1, there is a joint rounding to bits with the correct individual expectations such that test i has expected squared error **at most 8i**, simultaneously for every i starting at one. For integral total, that sum can also be held exactly.

Use the face-by-face martingale of FOUR-290. With N fractional variables keep the first floor(N/4) tests exact and optionally the sum. With sum imposed there cannot be a single fractional variable left. The available dimension is at least N/4. Without the sum the construction also works for N=1. Conditional on the first time N<4i, test i has no error yet. Its subsequent quadratic variation in expectation is at most eight times the sum of remaining individual variances by the covariance inequality, hence at most 8N/4<8i. This follows by summing conditional variances over the martingale increments, passing to limits in second moments on each face. If the initial list already has fewer variables than 4i, apply the same argument from the start. This is an existence result with no step-count bound.

## FOUR-302 · Suppressing rounding noise at every frequency

Suppose q has a finite nonempty pool of distinct prime divisors g. For each g consider a periodic centered sum pattern A=X+Y−1 repeated g times with period L=q/g and variation ≤V per period. Consider real difference counts b_i summed over repeats, zero on forced sites and within [−g+2,g−2] on free sites. Suppose the ideal counts (b_i+g)/2 on each contiguous free interval sum to an integer. Then there is a randomized choice of period and binary writing of those counts up to rounding which preserves each interval total. At **every frequency** the expected squared error in jump power difference is at most

    2048 V² q (1+1/Z),    Z=Σ_{pool} 1/g.

This bound compares with the chosen period's ideal spectrum. It requires no knowledge of which frequencies a scanner will emphasize.

Indeed use probability 1/(gZ). For fixed g round the real cumulative sums of ideal counts separately defined within each free interval, fixing their integer endpoints. Apply FOUR-301 jointly to the fractional parts of all interior cumulative sums. Taking first differences produces integral counts, changing each by at most two (strictly less), so they lie in [0,g] by integrality. The error in b is twice a first difference of the cumulative errors, extended by zero elsewhere.

Only multiples j=g l can have power error, by periodicity of A. Put z=exp(−2πi l/L). If the real and imaginary Fourier tests of the cumulative errors at l form the r-th pair in priority order, the expected squared Fourier error for that cumulative sequence is at most 32r. In the cross power the extra factor 2(1−z) combines with Â(l) to give absolute value ≤2V. The squared jump multiplier contributes at most four in amplitude. Thus the conditional expected squared power error is at most **2048 V² g² r**.

Order the L frequencies by decreasing number d(j) of pool primes dividing j. Then r/L is at most the conditional probability that a uniform residue divisible by g has at least d(j) prime hits. The count is one plus independent Bernoulli indicators with means 1/p at the other pool primes. For d=d(j)≥1, Markov's inequality on the full count bounds this probability by (1+Z)/d. Summing over the d contributing choices of g with probabilities 1/(gZ) gives the claim. For d=0 the error vanishes. Applying the forward series preserves the uniform mean-square bound up to the square of 1/12 by the RMS triangle inequality.

## FOUR-303–304 · Price of assigning no priorities

Run python3 -B rank_mix.py. The normalized multiplier on the conditional bound is the sum over dividing primes of the conditional rank fractions, divided by Z. With no priority discount (replace r by L) its maximum is pool size divided by Z. Using the largest rank in each tie, at fixed hit count d the exact maximum takes the d largest conditional tails. Every subset of hits is realizable by Chinese remaindering. Compute tails by multiplying Bernoulli generating polynomials and removing one factor at a time. In rank_mix.txt the columns give pool size, product bit length, Z, unprioritized multiplier, largest prioritized multiplier, maximizing d and analytic bound. For all primes 3 through 223 the two maxima are approximately 32.23024 and 1.08783. These are comparisons of bounds, without timing or measured rounding variance.

The motivation is to extend FOUR-296 to arbitrary size laws. Simply using g repeats can concentrate rounding errors at multiples of g. Another route permutes sites inside each period by a unit; one can order the Fourier tests by the corresponding physical frequency. But each candidate ideal spectrum must itself have small readings outside the erased prefix. A phase permutation may move a desired preimage into a mode with insufficient response. The rounding lemma alone leaves that synthesis question open. FOUR-333–337 later obtain the limiting exponent by combining distinct constructions.

## FOUR-305 · Only a sparse set of sizes needs a probability cap

For q the product of the primes through Y, Y→∞, and r=floor(C√q) for sufficiently large **fixed** C, the best normalized efficiency over size distributions supported above r with mass at most (log q)/q per residue **only on a specified exceptional set of q^(1/2+o(1)) residues** is of order C⁻⁴. Outside that set probabilities may be arbitrary. More precisely the lower limit is at least c C⁻⁴ and the upper limit at most c' C⁻⁴ with absolute positive constants. The test pairs have exactly q/2 ones each. This extends FOUR-296 to a class of adaptive design choices. The unrestricted exponent in FOUR-289 remains open.

The lower estimate is FOUR-287. The upper construction below randomizes over pairs so that under any such distribution the mean squared difference of readings is O(q), while expected jump energy is at least a constant times C⁴q. The expectation is over pairs before choosing the size law. Taking a ratio of averages then supplies a witness against each law. All constants below can be chosen independently of C once Y is sufficiently large depending on C. This is a derivation using standard prime number theorem estimates, not a finite search.

### FOUR-306 · Many repeat counts with uniform rounding control

Split the primes between Y^(1/2) and Y^(9/10) into 40 disjoint pools using successive endpoints Y^(0.50+0.01i), i=0,…,40. In each pool choose one prime with probability proportional to its reciprocal, independently, and let g be their product. Write Z_i for each reciprocal sum. Each stays bounded away from zero by partial summation of the prime number theorem. Since log q∼Y,

    Y²⁰ ≤ g ≤ Y³⁶,   L=q/g.

Construct the periodic sum and the real difference counts as in FOUR-302, allowing a permutation of the period coordinates x↦Nx modulo L by a unit N. The Fourier index j=g l in these phase coordinates becomes the physical frequency g N l modulo q. The multiplicative factor from the two physical jumps is bounded by four, so the proof of FOUR-302 still works. The cumulative rounding difference factor cancels the phase-coordinate denominator of the sum pattern, exactly as before.

In priority order use decreasing product of the counts d_i of pool primes dividing the physical frequency. Among multiples of g, the 40 counts under uniform sampling are independent, each with mean ≤1+Z_i by Chinese remaindering. Thus rank divided by L is at most ∏(1+Z_i)/∏d_i by Markov. At a fixed physical frequency exactly ∏ d_i choices of g contribute. Each has probability 1/(g ∏ Z_i). Multiplying the conditional variance bound 2048 V² g² times rank by these probabilities gives at most

    2048 V² q ∏(1+1/Z_i).

If any d_i is zero the error is zero. The same estimate holds when the ideal construction is random conditional on g, provided its variation bound V is fixed. The product is large but absolute.

### FOUR-307 · A moving target and a uniform tail estimate

Fix T=50. Given g, choose a prime N in [C√q/(4Tg), C√q/(2Tg)] initially uniformly, and put K=floor(q^(.30)). Thus N>K and N is coprime to q. Let Z be an even target on ±gNl, 1≤l≤T, with real parameters of Euclidean length one, to be chosen later. These sites are all erased. Prescribe the ideal signed jump power

    P = 2π² C² q Σ_{k≤K, gcd(k,g)=1} μ(k) T_k Z / k².

The support is on multiples of g. The omitted inverse tail k>K subject to the same coprimality condition has expected squared contribution to AP at any fixed frequency

    O(C⁴ q² g log q/(√q K²)) = o(q).

Indeed for each fixed argument the probability that T_k Z is nonzero is O(g log q/√q) since for each l and sign at most one N can be hit. This uses the prime number theorem and remains valid after restricting to a fixed positive fraction of the primes. Sum the tail in RMS over choices then apply the absolutely summable forward series. Parameters may depend on N.

### FOUR-308 · The obstruction and the exceptional set

The first attempt omitted the coprimality condition. For p|g the preimages under multiplication by p of the erased frequency gN include (g/p)N outside the writable multiples of g. Thus the proposed unconditional cancellation fails. With the condition, the infinite inverse followed by the forward operator yields exactly

    C² q Σ_{d supported on primes of g} T_d Z / d²

by Möbius cancellation. This also gives ‖P‖₂ comparable to C²√q. Indeed all d>1 are at least √Y and their combined operator norm tends to zero by the √d bound. The truncated tail is negligible in uniform RMS by the same argument.

For every possible g,N and 1≤l≤T include in the exceptional set the residues x with dx=±gNl modulo q for 1<d≤K supported on primes of g. There are at most (1+log₂ K)^40 such d per g and at most g solutions per sign since q is squarefree. There are at most Y^40 choices of g and O(C√q/g) choices of N. Thus at most q^(1/2+o(1)) sites suffice. For d>K use the same expected tail estimate as in FOUR-307. For 1<d≤K the uniform RMS operator norm of the sum is bounded by

    ∏_{p|g} (1−p^(−3/2))⁻¹ − 1 = O(Y^(−3/4)).

On the exceptional set the density cap inflates the squared norm by at most log q. Thus this leakage costs O(C⁴ q Y^(−1/2))=o(q). The d=1 term is erased. The lower bound from FOUR-287 applies since W conditioned above r meets the cap for large q. Indeed its maximum density is O(log Y) by the Euler product over p≤Y (or bound it by ∏_{p≤Y}(1+1/p)=O(log Y) by the standard Mertens product theorem).

### FOUR-309 · Six random intervals make the ideal construction possible

It remains to write P. This step is needed because g is much smaller than √q. On the phase ring of length L choose six isolated intervals as in FOUR-297, three positive then three negative, paired (1,2),(3,4),(5,6). Use signs ±1 on them for S and zero elsewhere. Choose five widths independently from integer intervals of length proportional to L near a common small positive fraction of L. Set the sixth by equality of total positive and negative lengths. Choose the ranges narrow enough that all six widths are comparable. Choose starts independently in ranges of length proportional to L near six positions with all directed differences distinct and nonzero, separated far more than the widths. Such positions exist by avoiding finitely many linear equalities. Require starts of the appropriate parities to make every free gap even, possible since L and the sum of widths are even. Conditional on widths the starts remain independent on grids of step two.

There is probability bounded below that all three paired lengths are coprime. Any five widths have joint point masses O(L⁻⁵) by the linear relation with coefficients ±1. At any fixed prime p the proportion of forbidden tuples is at most 3/p² since each pair is uniform modulo p in the limit. For any fixed cutoff use independence across these primes in the limit, by uniform residues of the five independent choices. The product of the positive lower bounds stays positive. Beyond the cutoff the union probability is O(Σ_{p>cutoff}1/p²) by the pair mass bound and counting multiples up to L. This establishes the assertion.

For an occupied phase index j we have kj=±l modulo L for some k≤K and l≤T since N is a unit. Thus gcd(j,L)≤T. Throughout use centered phase angles and write β=|sin(πj/L)|, α=|sin(πNj/L)|. Let J be the first difference of S. As in FOUR-299 choose phase counts b₀ with Fourier sum parallel to Ŝ(j), solving

    4g α² Re(Ŝ(j) conjugate(b̂₀(j))) = P(gNj).

The absolute size of each inverse Fourier term in b₀/g is at most a constant times

    (C²/g) · β/(k² α² |Ĵ(j)|)

per contributing k and l. This follows from |Ŝ(j)|=|Ĵ(j)|/(2β) and gL=q. The modes with kj=±l as integers have bounded index. For these β is of order |j|/L and α of order N|j|/L, so the bound is O(1/|Ĵ(j)|), uniformly in C. Others have β≥c/k for large q.

For a nontrivial alias j=(±l+hL)/k in centered form, h is nonzero modulo k and gcd(h,k)≤T. Since N is a prime larger than K, Nh is nonzero modulo k. The perturbation Nl/L=o(1) cannot erase that residue. Averaging over the prime choices by bounding the sum by the corresponding sum over all integers in the interval gives

    E_N α⁻² ≤ const · k log q.

Indeed over one period of Nh modulo k, ignoring zeros, the average squared reciprocal sine is O(k) by summing reciprocal squares from either end. The interval length exceeds K and the prime proportion is of order 1/log q. There are at most T solutions per sign per l,k.

### FOUR-310 · Controlling the correction denominators

Here are details of the probabilistic bounds used to keep the counts in range. For any given pair of widths, reserve a different interval with width w outside the pair. Conditional on that pair the mass at each w is O(1/L). This follows from the lower-dimensional joint upper bound and the fact that each pair has probability comparable to L⁻² on its support. For a pair involving the dependent sixth width the latter comparability can fail near its range edges. In that case use the **joint** bound O(L⁻³) on (u,v,w) throughout the sums below, replacing conditional bounds by integration against counting measure divided by L for each index. This applies to every pair.

For each j the amplitude of the reserved jump contribution is 2|sin(πjw/L)|. Its probability of lying below t is O(t+1/L), since gcd(j,L)≤T. Conditional on all widths and other starts, its argument varies with the remaining start on a grid of order at least L/(2T). The proportion within distance t of any specified complex number on a circle of radius R is O(min(1,t/R)+1/L), by the arc length bound. Summing over dyadic radius bands gives a bound O(t log(e/t)+1/L) for |Ĵ(j)|<t, 0<t≤1. The same bound holds with the joint counting convention just stated, for fixed u,v after extracting the factor O(L⁻²). Consequently the expected reciprocal cut off at L is O(log² L), and with probability 1−o(1) none of O(K) needed modes has modulus below 1/L. For the boundedly many low modes one may require a fixed positive lower bound with arbitrarily small probability loss.

For a pair u,v put s=u+v. In the estimates below sum only over coprime pairs. For fixed s and 0<|r|≤s/2, the average over v with counting weights 1/s of 1/‖rv/s‖ is O(log L), ignoring nonunits, and the same average of its power 1/2 is O(1). Indeed over the full grid each nonzero residue of the reduced grid occurs equally often. These estimates remain upper bounds up to constants when summing over s,v with weights O(L⁻²) since s is comparable to L.

Apply the interval correction of FOUR-297 to each pair separately. Impose the same five constraints per interval as FOUR-299. For the low part of the response with coefficients bounded, the partial sum estimate of FOUR-298 now costs at most a constant times

    Σ_{0<|r|≤s/2} |r|⁻³ / ‖rv/s‖.

Its square root has bounded expectation by subadditivity and the half-power estimate. Thus it can be bounded by a fixed constant with arbitrarily small probability loss. For each high term of unit amplitude the corresponding estimate including its derivative factor is bounded by a constant times

    Σ_{0<|r|≤s/2} βs / (|r|(1+dist(r,r₀)) ‖rv/s‖),

with r₀=±sj/L on the s-circle. The formula follows by geometric summation of the first differences inside the interval. Omitting the last rotation denominator leaves O(log L) by the triangle inequality βs≤π(|r|+dist(r,r₀)). Averaging over v at fixed s therefore costs O(log² L). This bound also covers the constant adjustment since it suffices to bound the unadjusted row or column sums. The formulas are uniform in coefficients when the low derivative conditions hold.

### FOUR-311 · Closing the sparse-cap bound

Multiply the last rotation cost (plus one for the uncorrected term) by the coefficient bound in FOUR-309, using the clipped reciprocal jump amplitude. Conditional integration in the spare width and its start contributes O(log² L) uniformly with counting weights on the pair. The remaining rotation average costs O(log² L). Independently average α⁻² over N. Dropping β≤1 in the coefficient bound, the expected total cost of the high terms for b₀/g and all its corrections is

    O((C²/g) log⁴ L · log q · Σ_{k≤K} 1/k) = o(1).

Here the costs are upper envelopes using unit bounds on each target parameter, and are summed only on the coprime-pair event. Thus with probability bounded below independently of g and C there are coprime pairs, all reciprocal cutoffs are inactive, all low costs are absolutely bounded and the total high cost is at most one. Condition the joint choice of N, widths and starts on this event for each g. This raises the expected tail bound of FOUR-307 by at most an absolute factor.

The 30 real conditions (zero interval sums, zero endpoints, vanishing low derivatives at endpoints) are linear in the T parameters. On this subspace make the three rotation corrections. Require additionally that the corrected counts sum to zero separately on each of the six free gaps. These are again homogeneous linear conditions. There remains a unit parameter vector since T=50. Odd convolution leaves all the specified powers unchanged. Scale by a fixed absolute constant so |b|≤g/2, where b denotes the corrected counts on the free sites. Each gap has even length, making its fractional choice total integral. Use FOUR-306 on the free gaps and set both records on the forced intervals by the sign of S. This gives weight q/2 in both records.

The resulting actual jump-power difference has expected squared uniform norm at least c C⁴q by the reverse RMS triangle inequality, using FOUR-308 for ideal energy and FOUR-306 for rounding. Under any allowed capped size law the expected squared readings are O(q) by FOUR-306–308 since the ideal leakage is o(q) at fixed C. Taking the ratio gives FOUR-305. This leaves open designs that put unusually high mass on the exceptional set. All frequency statements about the cap refer to the symmetrized probability on individual residues.

## FOUR-312 · Removing the exceptional set with two markers

For the primorial lengths of FOUR-305 the **unrestricted optimal** normalized efficiency at r=floor(C√q) has order C⁻⁴ in the same limiting sense. This removes the probability cap. The construction makes the expected squared error of each allowed reading O(q) separately. It uses FOUR-306, FOUR-309–311 for the main periodic component and adds two short intervals with opposite signs to the centered sum. They make precisely the formerly inaccessible harmonics writable. The argument below is asymptotic, using the classical Brun–Titchmarsh inequality for counts of primes in progressions in addition to the prime number theorem.

### FOUR-313 · Filling in the erased readings first

Use g,L,N,K,T and the unit length parameters of FOUR-307, and use the same notation Z for their reflected placement on gNl. Replace Z by Z' assigning at ±gNl/e the l-th amplitude times 1/e² for **every divisor e of g**. For large Y all prime factors of g exceed T so the placements are distinct. All are erased. Use the full truncated inverse

    P' = 2π² C² q Σ_{k≤K} μ(k) T_k Z' / k².

On physical multiples of g only e=1 contributes. Here use the synthesis of FOUR-309–311 with **all k≤K**. Those arguments apply unchanged to this larger list because they use precisely the equation kj=±l modulo L in phase indices, with N prime larger than K. In particular gcd(j,L)≤T, the number of solutions per l,k is ≤T, and for each nonzero alias h we still have gcd(h,k)≤T. The low modes have k≤T. The power on multiples of g has uniform RMS comparable to C²√q even without FOUR-308. Indeed the whole P' has that order by uniform RMS inversion and the inverse tail, and terms outside multiples of g have RMS o(C²√q). For the latter statement e>1 terms have total relative cost O(Σ_{e|g,e>1} e⁻²)=o(1), and for e=1 the cost is O(Σ_{k sharing a prime with g} k^(−3/2))=o(1).

At any fixed reading the expected squared error between the forward image of P' and C²q Z' is o(q) by FOUR-307 with the sum over e weighted by 1/e². There is no coprimality condition on k in this tail argument. As there, it is enough to succeed on an absolute positive fraction of the auxiliary choices conditional on each g.

Consider outside frequencies x, 0<x<q, with g not dividing x. For each inverse term write

    kx = σ gNl/e + hq,    σ=±1,    0≤h≤k.

Terms with h=0 or k are small physical frequencies or their negatives, and the marker response there would be too weak. They cancel exactly. Indeed at a fixed signed small frequency j=±x or ±(q−x), write m=|j| so that k e m=gNl. For fixed l let b=gNl/m if integral. The smaller-index equations require k=b/e. As N>K and N does not divide e, and b divides gNl, any contributing b divides gl. Hence b≤gT<K. If gcd(b,g)=1, then m is a multiple of g. Otherwise the total coefficient at this m from these equations is

    b⁻² Σ_{e|gcd(b,g)} μ(b/e) = 0,

since g is squarefree and coprime to l. The formula follows by pairing terms differing by a prime of gcd(b,g). This explains why just the extra erased values, which need no measurement, make the remaining target easier to synthesize.

### FOUR-314 · A response that vanishes on the old support

Use physical positions, with z=exp(−2πix/q) at frequency x. Add to the centered sum an interval of H consecutive cells beginning at s and subtract the same interval shifted by tL. Choose H a prime between q^(.40) and twice that and t a unit modulo g. These markers change the Fourier transform by

    M̂(x) = z^s (1−z^H)(1−z^(tL))/(1−z).

This vanishes on all multiples of g. Elsewhere the old periodic component vanishes and the new jump-power multiplier has modulus

    |1−z|² |M̂(x)| = 8 |sin(πx/q) sin(πHx/q) sin(πtx/g)|.

It is at most eight, important when rounding. Off multiples of g choose a real difference target D via Fourier sums parallel to M̂(x) satisfying |1−z|² Re(M̂(x) conjugate(D̂(x)))=P'(x). Set the sums on multiples of g to zero, giving zero totals within each class modulo L. We next show that D has sup norm o(1) for suitable choices. All Fourier coefficients here are unnormalized sums.

### FOUR-315 · Bounding the cost of writing the new modes

Initially sample H,N independently uniformly from their prime intervals and t uniformly from the units. We bound the sum of absolute normalized Fourier coefficients of D before choosing parameters, using one as an upper bound on the absolute value of each parameter. The estimate is independent of the start s. For 1≤h<k the physical angle satisfies

    x/q = h/k + O(C/(k√q)).

Consequently |sin(πx/q)| is bounded below by a constant times min(h,k−h)/k. Since H is a prime larger than k and H C/√q tends to zero, |sin(πHx/q)| is bounded below by a constant times the distance of Hh/k to the nearest integer. For the last sine, tx/g modulo one is uniform on reduced fractions with denominator g/gcd(g,x)>1 by the Chinese remainder theorem. Its expected reciprocal absolute sine is O(log(2g)) by harmonic summation since g has just 40 large prime factors.

Put d=gcd(k,g/e). A necessary condition on N is

    (g/e) l N ≡ −σ hq modulo k.

There are at most Td residue classes modulo k, by the gcd bound. Split at k=Y^60. For smaller k each residue class has prime probability O(1/φ(k)), where φ counts units. Indeed the Brun–Titchmarsh inequality bounds the count of primes up to B in a unit class by 2B/(φ(k) log(B/k)) for B>k. Here B is the upper endpoint of either prime interval, log(B/k) is comparable to log B, the total count in the interval is comparable to B/log B, and nonunits are absent. Since k/φ(k)=O(log(2k)) by the Mertens product bound, the probability of the congruence is O(d log(2k)/k). The expected reciprocal distance of Hh/k to the nearest integer is O(log²(2k)) by the same bound: sum over all classes except those giving zero distance, using the equally repeated reduced grid. For larger k≤K just count integers in each class, giving bounds O(d log q/k) and O(log q log(2k)) respectively, since the intervals are longer than k.

For fixed k,h,e,l and sign there is at most one x once N is fixed. The cost in the normalized coefficient sum is bounded by a constant times

    C² / (e² k min(h,k−h) |sin(πHx/q) sin(πtx/g)|)

on the congruence event. After averaging and summing h, the small k terms cost at most a constant times

    C² log⁵(2Y) Σ_{e|g} e⁻² Σ_{k≤Y^60} d/k²,

where for e=1 only k sharing a prime with g are counted. For any e the inner sum is ≤ζ(2)Σ_{a|g} 1/a by bounding d by the sum of its divisors. For e=1 omit a=1 in this estimate, since d>1 and its own value is included. Thus that part is O(Y^(−1/2)), while the e>1 weights sum to O(1/Y). For larger k the cost is O(C² log⁵(q) g/Y^60)=o(1). This gives the asserted o(1) bound in expectation, hence also on an event of probability tending to one. Intersect this event with the positive probability event of FOUR-311 and condition on their intersection separately for each g. This does not change the probability law on repeat counts used in FOUR-306.

### FOUR-316 · Fitting the two signals together on binary cells

The six forced phase intervals can be taken sufficiently short that a physical start s can be chosen with both marker intervals entirely free, and with the forced set disjoint from its reflection about the marker symmetry center. More explicitly put c=2s+H−1+tL modulo q and let reflection send i to c−i. In phase coordinates the axis parameter is Nc modulo L. The forbidden values for it are the sumset of the six intervals with themselves, covered by 36 short intervals. The map s↦Nc has fibers of size at most two modulo L. Also the first marker visits phases in an arc of length ≤NH=o(L), and the second visits the same phases. Thus choosing sufficiently small fixed width proportions in FOUR-309 leaves available starts by counting. The marker intervals are disjoint because H<L and t is nonzero modulo g.

The marker M is odd under this reflection. Hence any even addition to D has zero real cross power with M at every frequency. On the old forced set and its reflected copy adjust D by an even addition, setting D to zero on the forced set and subtracting its former value also at the mirror point. This preserves zero totals in every residue class modulo L, since the forced set consists of entire such classes and reflection permutes them. The adjusted D is still o(1) pointwise.

On old free classes use as real difference the ideal corrected count divided by g plus this adjusted D. Scale all ideal target parameters at the outset by the same sufficiently small fixed constant so the result is bounded by 1/2. At the new markers set the difference to zero. In each affected class redistribute the removed sum equally among the remaining g−2 cells. Each such class contains precisely one plus and one minus marker, and its count is unchanged. The total absolute adjustment is O(H), producing at most O(H) power error on outside modes and zero on multiples of g.

Use the cumulative rounding of FOUR-306 for the original class counts. The rounded difference totals have correct parity even in the affected classes since two cells are removed. Their errors are bounded by four. Adjust the remaining cell means within each class by an equal amount to give those totals, keeping them in [−1,1] for large g. In unmarked classes this adjustment has no Fourier effect outside multiples of g since the sum of the g phases there vanishes. In marked classes the missing two terms give an O(H) total bound. Now in each free class round the probabilities (1+difference)/2 by the pairwise rule of FOUR-294, independently between classes conditionally on the totals. The conditional mean is unchanged, and the covariance row bound gives O(q) expected squared Fourier error at every frequency, exactly zero on multiples of g. These are genuine binary assignments: where the centered sum is ±1 both bits are forced, elsewhere the difference chooses between complementary bits. Both records have weight q/2 by the balanced sum and the preserved total difference.

Since H²=o(q), the bounded outside multiplier gives expected squared jump-power error O(q) at each outside frequency. Inside, FOUR-306 supplies the same bound after averaging over g. Apply the RMS triangle inequality to the forward series. Together with FOUR-313 this gives expected squared reading O(q) at every allowed size, and the reverse triangle inequality in uniform RMS gives expected jump energy at least c' C⁴q for sufficiently large C. The ratio-of-averages argument finishes FOUR-312.

## FOUR-317 · Marker arithmetic controls

Run python3 -B marker_cancel.py. With one primary tone and truncation covering all divisors of g, the control using just that tone leaves one or three nonzero small outside coefficients, while the erased submultiples cancel them exactly. The program checks the marker zero set algebraically using modular products. It also uses SAMcalc integer convolution to check that an even addition about the marker axis gives odd cross-correlation, hence zero real cross power. In marker_cancel.txt the columns are g,L,N,K,H,t, uncancelled count before and after extension, and number of positive frequencies where the marker vanishes. These finite controls isolate identities. They do not implement the large asymptotic synthesis or estimate its limiting constants.

## FOUR-318 · A sufficient divisor condition, including odd rings

Write Y=log q. Suppose the prime divisors of q between Y^.50 and Y^.90 contain 40 disjoint pools, each with reciprocal sum bounded below by a positive constant independent of q. Then FOUR-312 holds along this sequence with constants allowed to depend on that lower bound. Neither squarefreeness nor a prescribed pattern of exponents is needed. For instance this includes factorials and bounded positive powers of odd primorials by prime reciprocal summation. The weight on odd rings is floor(q/2). Arbitrary primes and prime powers remain outside this argument.

**Even lengths (FOUR-319).** Take the given pools and the same squarefree product g, one prime per pool. The priority argument only uses divisibility by distinct primes. L=q/g may still share factors with g. The equation kx=gNl/e for inverse preimages uses gcd(k,g/e) in the congruence bound on N regardless of the exponents in q. The identity for cancelling h=0,k uses squarefreeness of g only. The base equation k j=±l mod L continues to follow by dividing by g at x=gNj, even when L and g have common factors. Exclude prime divisors of q when sampling N,H. This costs at most O(log q) choices in either interval and leaves all counting bounds valid. None of the uniform estimates require the cardinality bound on the exceptional set of FOUR-308.

### FOUR-320 · Correcting odd parity

Here are the changes needed for odd q. Use K=floor(q^.26) and H prime between q^.27 and twice that. The tail bound of FOUR-307 remains o(q). Let a single negative marker at a physical position w join the opposite interval pair at s,s+tL. Let M denote this whole marker array and M₁ the interval pair alone. The centered sum now totals −1, as required. On multiples of g the effective phase pattern becomes

    S' = S − δ_{Nw mod L}/g.

Use S' in the spectral construction and in the odd convolution corrections. Choose w uniform on the physical ring independently of widths and starts. The clipped reciprocal proof in FOUR-310 is unchanged after fixing w since the extra term just changes the point whose distance is tested in the circle estimate. Variation increases by at most 2/g. Choose the free gap containing Nw odd, all other gaps even. One can prescribe which gap in advance by choosing starts of appropriate parity, leaving an event of probability bounded below for the location of w. Require Nw separated from the forced intervals and from their translates by the supports of the two-interval kernel pieces. This ensures that the additional singleton convolution vanishes on the forced intervals; elsewhere its absolute value is bounded by the partial sum bound of FOUR-298 applied to one term. As before require the corrected counts to sum to zero on each free gap.

### FOUR-321 · Outside spectral cost with the singleton

Again write α=|sin(πx/q)| at an outside frequency x. In the outside synthesis use M in place of M₁. For any possible listed x, gcd(x,q)≤gT by the preimage equation (it divides gNl/e and N is a unit). Thus varying w uniformly moves the singleton phase on a grid with at least q/(gT) points. For R=|M̂₁(x)| the clipped average of 1/|M̂(x)| over w with cutoff B=(ek)⁴ is bounded by

    const · (1+log B + B gT/q) / max(1,R).

For R≥2 use the triangle inequality. Otherwise integrate the grid arc bound O(t+gT/q) on distances below t. To keep the last term small use instead B=min((ek)⁴,q^.5). With probability tending to one no cutoff is active. Indeed for each e,k there are at most 2T k candidate frequencies, each with bad probability O(B⁻¹+gT/q). For the q^.5 cutoff the crude count K² is too large, so use the sharper count 2T gcd(k,q) for each k and e. Any solutions imply gcd(k,q) divides gNl/e, hence gcd(k,q)≤gT. This gives O(gK) sites per e, sufficient. For the (ek)⁴ part sum O(k/(ek)⁴) and use that e>1 or k shares a pool prime with g. The latter statement follows since e=1 and gcd(k,g)=1 would force g|x.

Since 1/max(1,R)≤1/R, the rest of FOUR-315 applies with one extra logarithm, still giving o(1). The bound can be multiplied by Y-independent absolute constants without changing this conclusion. In fact the portion from k>q^.12 has expected cost O(Y^6 g/q^.12), using the large-k estimate there. These estimates average over the initial independent w,s,H,t,N before imposing placement restrictions.

### FOUR-322 · Clearing the forced cells without reflection symmetry

With a singleton the whole marker need not be odd about a center. Instead add M convolved with an odd kernel to the outside difference target D. This has zero real cross power with M. We give the details to control the size of this correction.

Write π₀(i)=Ni mod L for the phase, and U for the union of forced phase intervals. Take a piecewise linear cutoff φ on the phase circle in units of a turn, equal to one on fixed small neighborhoods of U, zero outside slightly larger neighborhoods, and with bounded Lipschitz constant. Treat one complex wave d exp(2πixi/q) of D at a time and take real parts after combining reflected frequencies. Choose y=s if R≥1, and y=w otherwise. Denote the corresponding marker component by M_y (the whole pair for s, the negative singleton for w). Form

    B(i)=−d exp(2πixi/q) φ(π₀(i+y)/L) / M̂_y(x).

Use kernel B(i)−B(−i). It sums to zero within every repeat class because x is not divisible by g and the cutoff is constant on each such class. So does its convolution with M. On old forced cells the term M_y*B cancels the wave exactly since the cutoff is one over the entire translated marker there (NH/L=o(1)). All other terms vanish there by the placement specified next.

Choose the phases S₀=π₀(s), W₀=π₀(w) in the free region with the following extra separations modulo L. The sets U±(S₀−W₀) and a−U for a=2S₀,2W₀,S₀+W₀ must miss U by a fixed positive fraction of L. Indeed these are precisely the cross translations and reflected translates of the kernel supports on the phase circle, up to the cutoff neighborhoods and the o(L) marker widths. Such placements have probability bounded below: choose starts initially near fixed separated proportions, W₀ in the interior of the designated gap and both marker phases avoiding the finite list of equalities at point intervals. Then choose sufficiently small width proportions, start ranges and cutoff neighborhoods. This also meets the singleton restrictions of FOUR-320. The same neighborhoods work for all the sampled widths and starts. Thus one may impose these geometric restrictions with positive probability together with the coprime-pair event, and only afterwards discard exceptional spectral events of arbitrarily small probability.

Globally the convolution is bounded per wave by

    const · |d| (1 + min(H² N/L, H N/(L α))).

To see this for the interval pair, pull the common cutoff at the interval start out of the sum. Its value agrees on the two starts because their phases agree. This gives a multiplier of magnitude at most R divided by max(1,R). The leftover cutoff varies by O(HN/L) with total variation of the same order. Use either direct summation or summation by parts with geometric partial sums bounded by 1/α. Reflection gives the same estimate. The singleton needs no variation estimate. For k≤q^.12, α≥c/k by FOUR-315, hence the second error is o(1). For larger k the first is O(q^.04), absorbed by the improved high-tail bound of FOUR-321. Consequently both D and its correction have sup norm o(1) on an event of probability tending to one. As before all bounds use absolute envelopes over the target parameters.

### FOUR-323 · Parity-aware count rounding

Clear the new marker sites by distributing their intended differences among the other cells of their repeat class, leaving total differences fixed. If a class has g' free cells after marker placement use ideal count (g'+b_i)/2. Every free phase gap has integral total, since the singleton changes parity on exactly the odd gap, and the pair removes two at each phase it visits. The count bounds have the required margin since g'≥g−3. The cumulative error argument uses differences of count errors only, hence works with these varying capacities. Allocate the rounded totals within classes as in FOUR-316. The total extra cost outside is still O(H) in amplitude before random cell rounding. There the multiplier is bounded by 12, including the singleton term. On multiples of g it is precisely the response of S'. Thus the same estimates give two records of weight (q−1)/2 and the claimed order. This odd extension is a derivation. Separate finite controls below test the cancellation identities.

## FOUR-324 · Exact controls for the odd kernel

Run python3 -B odd_clear.py. On odd rings q=gL the test uses a nonzero outside signal f of zero sum in each repeat class, and prescribes D=M_y*f separately for the interval pair and the singleton. This removes the division in FOUR-322. A sharp cutoff with enough clearance tests the exact identities, leaving the smooth cutoff estimate to the derivation. In odd_clear.txt columns are g,L,H, marker start, original squared signal on the forced sites and maximum absolute correction. All six cases had nonzero original forced signal. The corrected forced region was identically zero, all correction class sums were zero and the cross-correlation with M was odd at every lag.

## FOUR-325 · Primes, prime powers and the small-unit condition

A second construction gives the optimized C⁻⁴ exponent of FOUR-312 without any repeat pool. Suppose for some fixed T there are at least 50 integers coprime to q in [1,T]. Then for r=floor(C√q), C sufficiently large fixed, the best R among **all** laws above r has lower and upper limiting bounds of order C⁻⁴, with constants allowed to depend on T. Records have equal weight floor(q/2). This includes all prime powers with T=100 and also sequences with boundedly many distinct prime divisors. For the latter, among the first 50+s primes at most s are excluded when q has at most s distinct prime divisors.

The key change is to distribute the intended signal over submultiples *before* taking the inverse. The low component can be written by a single phase pattern, and every other required harmonic then has a growing denominator. Two pairs of physical markers handle these harmonics. We give details because in this construction every free cell is a single bit.

### FOUR-326 · Removing all small denominators

Let D be the least common multiple of positive integers ≤√(log q) coprime to q, and put N=Dn with n a uniform prime in

    [C√q/(4TD), C√q/(2TD)]

excluding divisors of q. Thus D=q^o(1) by the factorial bound. N is a unit modulo q. Use any 50 distinct allowed l≤T with real parameters of Euclidean norm one. For each l set m=Nl. On the erased pair ±m/d for every d|Dl prescribe its parameter times d⁻², adding contributions in case of overlaps. Denote the resulting array by Z. Its uniform RMS is comparable to q^(−1/2). Indeed the coefficient map on the 50 primary sites is triangular in l with diagonal one and uniformly bounded entries. Its inverse norm is bounded in this fixed dimension. All these sites are erased.

Write K=floor(q^.26). In the series for the inverse jump spectrum of C²qZ group terms at product denominator b=kd. Omit b>K. For each l the retained terms have coefficients

    2π² C² q · parameter · c_b/b²,    c_b=Σ_{d|gcd(b,Dl)} μ(b/d),

at the two solutions bx=±m modulo q when b is a unit. Nonunits have no solutions since m is a unit. The prime-power sum vanishes unless every prime p dividing b occurs with exponent exactly v_p(Dl)+1, when c_b is the sign (−1) to the number of distinct factors. Thus b>1 contributing implies b>√(log q). The grouped series is legitimate since all d are units, and the double sum converges absolutely. Call this truncated spectrum P.

The tail has uniform RMS O(C²√q/K) by permutation of the two-site targets. At any fixed frequency its expected square is O(C⁴ q² q^(−1/2+o(1))/K²)=o(q): for each b,l and sign there is at most one possible n in the interval, and the prime number theorem gives the count there. Apply the RMS triangle inequality, including after applying the forward series. These estimates are uniform for parameters chosen from the realized construction, and remain valid under conditioning on events with probability bounded below. Consequently P has RMS comparable to C²√q and its readings above r have expected square o(q).

### FOUR-327 · A pair of coordinates for each alias

Use phase coordinate u=Ni mod q at physical site i. A physical frequency x=Nj corresponds to phase index j. For a positive target l and b>1 contributing above, write bj=l+hq with 1≤h<b using 0≤j<q. The case h=0 is impossible since b does not divide Dl. The negative targets follow by reflection. Write

    β=|sin(πj/q)|,    α=|sin(πx/q)|,    B=rad(b).

Here rad is the product of distinct prime divisors. The reduced denominator of h/b is b/gcd(b,l)≥b/T. That of Nh/b is B, since gcd(b,Nl)=b/B, q is a unit modulo b and n>K. The two fractions differ from the respective true phases by O(1/q) and O(C/√q) modulo one. Hence both sines are nonzero. Averaging 1/α over n costs O(log²(2b)). Indeed the reduced fraction for Nh/b runs over a fixed unit times n modulo B, and the Brun–Titchmarsh bound as in FOUR-315 gives probability O(1/φ(B)) for any such residue, since K≤q^.26 and n has scale q^(.5−o(1)). The reciprocal sine sum over nonzero residues is O(B log(2B)). The small angle perturbation is negligible uniformly since B≤K.

### FOUR-328 · Two marker pairs supply a response in physical coordinates

Use the six-interval phase pattern S of FOUR-309 with L=q. Add two physical interval pairs. Pair a has a positive interval of length H_a starting at s_a and its negative copy displaced by N⁻¹ h_a modulo q. Independently choose H_a and h_a as primes in [q^.29,2q^.29] excluding factors of q. Starts are initially independent uniform residues. If q is odd add a negative singleton at another independent uniform site. Denote the whole centered sum by A. The geometry ensuring disjoint support is specified below. For one nonprimary mode, let R_a be the absolute Fourier response of pair a. With U=max(R₁,R₂),

    R_a = 2 |sin(πH_a x/q) sin(πh_a j/q)| / α,
    E(1/R_a | n) ≤ const · α log⁴(2b),    E(1/U² | n) ≤ const · α² log⁸(2b).

The same reduced-grid argument of FOUR-327 applies to each independent prime, whose scale exceeds K by a fixed power. For the physical sine the perturbation after multiplication is O(C q^(.29−.5)/b), smaller than the grid spacing 1/B. For the phase sine it is O(T q^(.29−1)/b). The square estimate uses U²≥R₁R₂. Also U≥c/b² deterministically by grid spacing. At primary modes j=l the two marker terms have modulus at most O(H_a h_a T/q)=o(1), so the phase pattern dominates as long as its first differences have bounded-below response there.

In every mode the required initial real difference signal has its Fourier sum parallel to Â(x), with magnitude |P(x)|/(4α² |Â(x)|). This gives exactly the signed power P by real cross multiplication. Divide by q for the wave amplitude in the cell signal. On the primary sites this is O(1) provided |Â| is bounded below by a fixed multiple of q. This happens away from the small exceptional set of interval choices excluded by FOUR-310.

### FOUR-329 · The cost of making forced cells zero

For each nonprimary wave enforce zero difference on the six forced intervals in phase coordinates by adding A convolved with an odd kernel. Use the construction of FOUR-322 with y the start of the stronger marker pair and with that pair's full complex response in the denominator. The two physical intervals are only h_a=o(q) apart in phase, so the taper is one on all terms needed for exact cancellation. In the convolution the other terms have disjoint support from the forced region as explained below.

The absolute size of both a wave and its correction is bounded, up to a constant, by

    C²/(b² α² |Â(x)|) · [1+(1/α+1/β)/U].

Indeed convoluting a tapered wave against a phase interval costs O(1/β) by summation by parts in phase. Against a physical interval it costs O(1/α) because the total variation of the taper across the interval is O(H_a N/q)=o(1). The singleton costs one. These estimates include reflections. All tests bound absolute coefficients before selecting the 50 parameters.

Here are details showing that the sum of these bounds is o(1) with probability tending to one. Clip 1/|Â| at B₀=min(b⁶,q^.45). Varying the start of the stronger pair, its argument runs over a grid of order q since x is a unit. Conditional on the other terms, the probability of |Â|<t is O(t/U+1/q) by the arc bound. Thus clipping is inactive simultaneously except with probability bounded by a constant times

    Σ_{√(log q)<b≤K} (b²/b⁶ + q^(−.45) E(1/U) + 1/q) = o(1).

Here E(1/U)≤const · log⁴(2b). The expected clipped reciprocal by this same integration is O(log(2b)/U), absorbing the grid endpoint error since U≤O(b) and B₀≤q^.45. A second bound comes from varying a spare phase interval width and its start as in FOUR-310. Its amplitude is |sin(πj width/q)|/β. Thus the expected clipped reciprocal over the phase pattern, fixing markers and n, is O(β log²(2b)). To see this explicitly, after scaling by β use the arc estimate O(t log(e/t)+1/q) for radii t≤1, and integrate up to B₀/β. The endpoint error after rescaling is O(B₀/q), absorbed since β≥c/b. This argument uses the interval choices before restricting to good geometry. The bounded joint counting densities of FOUR-310 suffice.

For the first two terms in the bracket use the stronger-marker average and the first and second reciprocal moments of U. For the term 1/(βU) use the spare-interval average and the first moment of 1/U. Conditional on n the result is O(C² log⁹(2b)/(b²α)). Averaging over n and summing the absolutely convergent tail Σ_{b>√(log q)} log¹¹(2b)/b² gives o(1). Hence the entire high part after correction has vanishing sup norm on an event of probability tending to one.

### FOUR-330 · Low modes and geometric compatibility

For the bounded primary waves alone impose the 30 homogeneous constraints of FOUR-311. Apply the rotation corrections of FOUR-297, but now use the **full** A convolved with their odd kernels. The marker terms in that convolution miss the old forced intervals. They are uniformly small everywhere. Indeed the low response estimate in FOUR-310 bounds the mean-zero rotation solution itself by

    O(1/q) Σ_{r≠0} 1/((1+|r|)² ‖rv/s‖).

Its expectation on the coprime event is O(log q/q) by the rotation average there, with bounded coefficients. The constant shift needed to fit row totals is O(1/q) on the bounded partial sum event. Thus the sup norm of each kernel can be taken O(log²(q)/q), so even the absolute sum over marker sites costs o(1). Combining low and high corrections preserves every power because all kernels are odd.

For clarity, let U₀ be the old forced set in phase coordinates. Choose the six starts near fixed distinct proportions with separated directed differences as before. Choose the marker centers in phase coordinates near additional generic proportions. Write y for either pair center and v for any other marker center including the singleton if present. The translates U₀+v−y and reflected sets v+y−U₀ must miss U₀, and the reflected set 2y−U₀ must also miss it. For convolutions with the phase pattern replace v by each of its six starts, allowing an interval width of extra margin. Conversely for the low kernels require each marker center shifted by any directed difference of the six starts to miss U₀. Require the marker centers themselves outside U₀. These conditions follow by avoiding finitely many nonidentical linear equalities at point intervals, then using sufficiently small fixed neighborhoods and widths. The two pieces of a pair approach the same center but their phase sites are far apart in cell units: within a physical marker interval successive phase sites are N apart, the entire span is o(q), and the displacement h_a is much smaller than N but diverges. Consequently all marker cells are separated by more than ten phase sites and are deep within free gaps.

Choose starts and widths so all free gaps have even length except, for odd q, the gap containing the singleton. This works exactly as in FOUR-320; choose the designation before sampling the singleton and keep it on the required open set. The geometric restrictions and coprime event have joint probability bounded below. As before impose fixed sufficiently generous low bounds and discard events of vanishing probability, retaining a positive fraction. Finally impose the six conditions of zero total corrected difference separately on each free gap. These are linear since the corrections use choices fixed independently of amplitudes. There are at most 36 conditions on 50 parameters. Take a unit solution and scale by a fixed positive constant making the corrected cell differences at most 1/8 in modulus.

### FOUR-331 · A single-bit writer with shaped rounding noise

At each marker cell set the difference to zero and move its former value to the next cell in phase order. The new differences have modulus ≤1/4, and each original free gap still has total zero. For any phase frequency j this adjustment has Fourier error O(q^.29 β) by first differences. Since the phase pattern has Fourier modulus O(1/β) and the physical marker terms have modulus O(1/α), the resulting error after multiplying by 4α² and the conjugate sum transform is O(q^.29) uniformly. Zero frequency costs nothing.

For remaining free sites write p=(1+difference)/2. Each gap has integral total of these probabilities by parity. In phase order omitting the marker sites, split each gap into groups of 10 through 19 sites. Independently round the cumulative probability totals at group boundaries to neighboring integers with the correct means. At the two ends use the exact integers. In each group shift all probabilities equally to make its total the difference of these rounded boundaries. Shifts are at most 2/10 and stay within [0,1]. Conditionally independently between groups, use the pair rounding of FOUR-294 to select just this many ones. A selected one gives difference +1 and a zero gives −1.

The Fourier error of this last procedure on difference signals has expected square O(q β²) at every phase index. In detail the probability error equals the first difference of the cumulative error, holding the latter constant across omitted marker sites and zero at gap boundaries. The cumulative error is bounded by an absolute constant. It is centered since both rounding stages preserve expectations, and independent across nonneighboring groups since the only shared variables are boundary coins. Each group touches a bounded number of physical cells in phase order including skipped markers. Expanding the squared Fourier sum of the cumulative errors therefore gives O(q); the first difference and conversion to signs supply the stated bound.

Multiplying again by the response bound 4α² O(1/β+1/α) gives expected squared power error O(q) uniformly. The total centered sum is zero or −1 and total difference zero, giving both words weight floor(q/2). The argument of FOUR-316 now gives the upper bound of FOUR-325. All the bounded probability losses used in selecting good events affect the tail estimate of FOUR-326 by only an absolute factor for fixed T. The construction leaves the case where neither the small-unit nor the prime-pool condition holds open.

## FOUR-332 · Offline checks of the new components

Run python3 -B block_shape.py. For five moduli take the least common multiple of units through 16 and all unit l through 12. Explicitly summing the divisors for every unit denominator through 200 confirmed the coefficient cancellation through 16 and the radical formula for survivors. The rounding test uses rational probabilities and 32 seeded trials each at 100,400,1600 free cells. All totals and cyclic first differences matched. In block_shape.txt the last three rows give length, peak cumulative probability error and mean squared cumulative error. The largest peak was 29/16. These checks concern components of the asymptotic proof.

## FOUR-333 · Every limiting efficiency curve has exponent four

Here is a way to state the exponent result without a divisor hypothesis on the original sequence. Let R_q(C) be the best normalized efficiency of a size distribution above floor(C√q), for equal-weight binary pairs of weight floor(q/2). Every sequence of lengths going to infinity has a subsequence along which

    c C⁻⁴ ≤ liminf R_q(C) ≤ limsup R_q(C) ≤ c' C⁻⁴

for every sufficiently large fixed C. Use the **same subsequence** for all such C. In particular every pointwise subsequential limiting curve has decay of order C⁻⁴. It is enough to know convergence at positive integers, since the optimized functions decrease with C. The lower constant is absolute. The upper constant and start of the range may depend on the subsequence. Uniformity over all lengths with the same constants is a separate question.

Indeed if some prime p fails to divide infinitely many lengths, restrict to them and use the first 50 powers starting at p⁰ as the units of FOUR-325. Otherwise every fixed prime eventually divides the lengths. We show next that this case satisfies the displayed bounds **on the whole sequence** with absolute constants. This includes lengths acquiring prime divisors arbitrarily slowly. The difficulty is that the pools of FOUR-318 need not be available at a power of log q.

## FOUR-334 · Repeating a single-bit construction

Suppose each fixed prime eventually divides q. Take a threshold B tending to infinity so slowly that every prime through B divides q and B≤log q. Among primes up to B choose a single pool with reciprocal sum ≥1 and smallest prime tending to infinity, possible by divergence. Choose g in that pool with probability proportional to 1/g. Put L=q/g. Use the parameters of FOUR-313, T=50, K=floor(q^.26), N a prime in [C√q/(4Tg), C√q/(2Tg)] not dividing q. The target Z' uses both e=1 and e=g. All estimates of FOUR-313 hold here: the large-prime growth used in the norm errors now needs only g→∞, and the pointwise tail uses g≤log q.

The physical centered sum has three parts. In each of the g periods of length L take the old six-interval pattern in phase u=Ni modulo L. Add within **each** period both marker pairs of FOUR-328, using the phase permutation on L cells and prime lengths and displacements in [q^.29,2q^.29], excluding prime divisors of q. Lastly add **just once** on the full ring the opposite interval pair of FOUR-319–321 with length H prime in [q^.27,2q^.27] and displacement tL, t uniform in 1,…,g−1. Include the negative singleton only when q is odd. These single occurrences address the outside frequencies. The repeated markers address the aliases on multiples of g.

## FOUR-335 · The repeated component stays within range

At multiples gNj the effective sum transform divided by g is the length-L pattern including both repeated pairs and, for odd q, the singleton of size −1/g. Write α=|sin(πNj/L)|, β=|sin(πj/L)|. For a mode in the inverse, kj=±l modulo L with l≤50. Use only squarefree k as in the inverse. There are at most 50 preimages per sign. Primary terms (centered kj=±l as integers) have bounded index and admit the same O(1) normalized amplitudes as in FOUR-309. For all other terms put j=(±l+hL)/k in centered form. Then h is nonzero modulo k and gcd(h,k)≤50. The common rational center denominator for h/k and Nh/k is k/gcd(h,k)≥2 and ≥k/50. Distances from these centers in phase and physical arguments are at most 50/(kL) and 50N/(kL). This includes the finitely many small aliases, even when k divides l. The prime averaging in FOUR-327–328 applies with bounds O(log²(2k)) for E(1/α) and O(α² log⁸(2k)) for the conditional second reciprocal moment of the stronger pair. Only the gap between .26 and .29 and the fact that N/L=O(C/√q) matter here.

The normalized wave cost in FOUR-329 now has an extra factor 1/g: the signed power scale C²q is divided by g²L=gq in passing to counts divided by g. Use reciprocal cutoff min((gk)⁶,L^.45). The grid for varying a marker start has order at least L/50 since gcd(j,L)≤50. The probability of any active cutoff is o(1) by summing O(k²/(gk)⁶ + L^(-.45) E(1/U) + 1/L) over k, with U as in FOUR-328. The reciprocal estimates of FOUR-329 acquire log(2gk) in place of log(2k). Consequently the expected envelope for the high waves and their localized corrections is bounded by

    const · C²/g Σ_{k≥1} log¹¹(2gk)/k² = o(1).

In this estimate the low modes are handled separately by the bounded response and rotation construction of FOUR-330. Their rotation kernels have sup norm O(log² L/L) on the chosen event. Convolution with the repeated markers costs o(1) in the normalized signal. The shifts within each marker pair are o(L) in phase and NH_a/L→0 as required for the high correction.

The same placement restrictions apply with extra separated centers for the once-only pair and optional singleton. In the base equations the once-only pair vanishes, so the extra center merely needs an unused open neighborhood. The singleton contributes an extra point mass of size at most one and the support exclusions already described. Set the 30 interval and six gap conditions as in FOUR-330, retaining the count sums over the old free gaps before clearing any marker cells. Thus there are normalized real differences of magnitude ≤1/8, zero on forced phase intervals, with the required base powers up to an absolute rescaling.

## FOUR-336 · Outside modes with a slowly growing prime

Off multiples of g the periodic parts vanish. Use precisely FOUR-313's small-frequency cancellation, then the single-occurrence pair, and the singleton if present. The bound in FOUR-315 must be adjusted since g can grow arbitrarily slowly. Use Brun–Titchmarsh throughout k≤K rather than splitting at a power of log q. Both H and N are chosen from prime intervals with strictly larger exponents, so the constants are bounded. With d=gcd(k,g/e) the congruence probability is O(d log(2k)/k) and the reciprocal sine bound over H costs O(log²(2k)). Averaging the separation costs O(log(2g)). If the singleton is used, FOUR-321 contributes O(log(2gk)) using cutoff min((ek)⁴,q^.5). The same union bound there tends to zero since g→∞. After the harmonic sum over h the cost is at most

    const · C² Σ_{e=1,g} e⁻² Σ_{k≤K} d log⁵(2gk)/k²,

where for e=1 only multiples of g enter. Writing k=gj in that term bounds the whole expression by O(C² log⁵(2g)/g)=o(1). The portion with k>q^.12 is O(C² g log⁵(q)/q^.12), sufficient for the taper error q^.04 of FOUR-322. Without the singleton, the reflected correction of FOUR-316 works instead. In either case the outside correction has zero sum in each repeat class and is zero on the old forced phase intervals. The effective centered sum on these outside modes contains no repeated markers. Thus they require no changes to the localized kernels used here. All favorable events can be intersected as in FOUR-322, retaining an absolute positive probability conditional on g. The outside signal scales by the same constant as the inside signal.

## FOUR-337 · Clearing both kinds of marker

There are O(q^.29) phase classes occupied by the repeated pairs. They are separated by at least ten phase sites, as in FOUR-330. Erase the entire ideal difference there and move its **class sum** to the next phase class, distributed equally among the g cells. The outside Fourier effect of this operation has size O(g q^.29), and after the bounded outside multiplier its squared cost is o(q). On multiples of g the Fourier change has size O(g q^.29 β). At such frequencies the centered sum transform is bounded by const · g(1/β+1/α) from the phase pattern and physical intervals. Including the physical jumps, the power error is O(g² q^.29)=o(√q). The zero mode is automatically exact. Single-occurrence cells are cleared separately by within-class redistribution as in FOUR-323. The fixed small initial scaling leaves room for these changes.

Within each old free gap the number of available cells is even. The repeated markers remove pairs of equally many entire classes. The once-only pair removes two cells per affected class, and the singleton when present corrects the odd gap. The ideal gap difference sum stays zero. Use priority cumulative rounding as in FOUR-302 on the remaining classes with capacities g,g−1 or g−2. Hold cumulative errors constant across skipped whole classes. Each variable is then repeated at most twice in a phase Fourier sum since skipped sites are isolated. Divide test coefficients by two in applying FOUR-301, costing only a constant. The total multiplier after cumulative differencing is bounded by const · g α² β(1/β+1/α)≤const · g, just as needed for the priority proof. Thus expected squared power error at every base frequency is O(q) over the prime choice and rounding. Finish the within-class rounding as in FOUR-316. Outside modes incur O(q) expected squared error because the single-occurrence response is bounded after taking jumps.

The expected ideal leakage and jump energy estimates of FOUR-313 now give the claimed unrestricted order. This establishes FOUR-333, completing the subsequence argument. The construction combines components checked separately in fib_correct.py, marker_cancel.py, odd_clear.py and block_shape.py. No simulation of the full limiting sequence is needed for the derivation.

## FOUR-338 · A working writer for half a billion cells

Two binary circles of length **536866816** and weight 134216704 each can concentrate more than 99.9992% of their W-weighted squared MSE difference into the first **393213** folded sizes. These sizes constitute about .1465% of the available labels. The calculation uses a 4096-cell transform. To reproduce, run python3 -B pulse_writer.py. It never needs to expand the large words. The tiny version is visible by eye. On eight cells compare 10010000 with 01100000. The scans scaled by 128 are (24,32,88,0) and (24,32,24,0). Only size three distinguishes them.

### FOUR-339 · Exact scan compression for a repeated sum pattern

Take q=NL. Suppose X+Y repeats a block of length L and write b_i for the sum of X−Y across the N copies of residue i. Use circular autocorrelation difference C of X and Y, obtained by averaging the two cross-correlations of X+Y and X−Y. Folding the latter onto b makes C a repeated length-L array. Its second difference D_j=2C_j−C_{j−1}−C_{j+1} repeats too. Let E_L denote the reading array from this one period of D using FOUR-02 at length L. Then exactly

    H=N Σ_{j mod L} D_j²,    E_q(m)=(d²/N) E_L(m/d),    d=gcd(m,N).

No coprimality is needed. The full transform is supported on N-multiples and there equals N times the small transform. In FOUR-01 only series indices divisible by N/d contribute. Reindex to obtain the stated formula. Thus sampling_error differences can be evaluated at any large size using only one small array and a gcd.

### FOUR-340 · Writing any odd-size profile except size one

Take 4|L, h=L/2. Use X+Y=1 on the first half of each block and zero elsewhere. Require b symmetric within that active half with sum zero. Then on 0≤j≤h the cross-correlation C_j is the suffix sum of b starting at j. In particular C_{j+h}=−C_j and D has this same sign reversal. The transform of D vanishes at even frequencies, so E_L is supported on odd sizes; also E_L(1)=0 since C₀ and the mean of C vanish.

Conversely the map from such real b to the reflected E_L supported on odd sizes with E_L(1)=0 is bijective. Both dimensions equal L/4−1. Injectivity follows by FOUR-01 and the suffix reconstruction. Equivalently invert E_L to D and use

    b₀=D₀/2,    b_i=b_{i−1}+D_i    (1≤i<h).

For rational profiles the result is rational. Clear denominators and double if needed to obtain integers of common parity. Choose any N of that parity at least their largest magnitude. In residue i select the first (N+b_i)/2 copies for X, the rest for Y, leaving the second half of each block empty. This writes the requested scaled profile under FOUR-339 with both weights q/4.

Run python3 -B compressed.py. The example uses a unit target at size three and its reflection. Each row gives L, scale, chosen N, q and (for small L) integer counts. This denominator-clearing rule need not find the smallest scale. All 14 lengths L=8,12,…,60 matched the one-period target exactly. For q<2000 the expanded jump difference and entire forward scan also matched, including composite N. The q<200 examples additionally matched SAMcalc sampling_error. Large denominators at L=52 and 60 motivated controlled rounding.

### FOUR-341 · Bounded counts without clearing denominators

For dyadic L≥8 the unscaled unit target has |b_i|≤8. To see this, the jump power at odd l<L/2 is 4 sin(πl/L) times the midpoint sine sum of b as in FOUR-293 with N removed. Invert by orthogonality. The sum of absolute jump powers over this positive half is at most 2π² Σ_{k odd squarefree}1/k²=24 by FOUR-05: for each odd k exactly one reflected preimage pair occurs. Thus |b_i|≤24/(L sin(π/L))≤8.

In exact arithmetic multiply b by N/10, round the first quarter's (N+b_i)/2 counts preserving their sum NL/8, then reflect. This changes each b by at most two. The length-L jump error has Euclidean norm O(√L), while the ideal jump norm is comparable to N/√L by FOUR-01 and FOUR-256. For prime N>3 the ideal readings at multiples of N vanish outside the erased prefix through 3N and its reflection. At other sizes they equal E_L(m)/N. Averaging the latter squares over the whole q-ring costs at most 1/N³ of the ideal jump energy up to an absolute factor, since they equal 1/100 only on two classes modulo L before masking. W has bounded relative density for q=NL here. By FOUR-01 the entire rounding error costs O((L/N)²) of ideal energy in mean square. Consequently for sufficiently large N/L and L the conditioned efficiency of this pair is O((L/N)²+N⁻³). Taking N comparable to C²L with 3N≤C√q gives an alternative quarter-fill upper bound of order C⁻⁴. It avoids the alias correction of FOUR-294 by writing the desired reading directly.

### FOUR-342 · Exact accounting in the executable example

The program uses a scaled real inverse estimate from decode17.py on a pulse of height L. It tries divisors 3,4,8,10 for fitting counts, using 3 in every recorded case. The realized integer words determine the final measurements exactly regardless of estimate accuracy. In measure, a base residue i contributes the squared reading E_L(i)² with two multipliers. For m=N i, weight relative to uniform is the length-L density at i times (N²+N)/(N²+1), and the square multiplier is N². For each of N−1 nonmultiples congruent to i modulo L the two factors are instead the length-L density times N²/(N²+1), and 1/N². Two floor divisions count retained representatives, excluding the multiple by the inverse of N modulo L. Thus only L terms of each type need inspection.

Rows in pulse_writer.txt give L,N,q, divisor, iterations, normalized ratio 900 W E²/H before masking, that ratio after conditioning and the retained fraction of unconditioned weighted power. All small controls at q=56,208,992 matched direct full-transform arithmetic, including both ratios and the fraction; the first two also matched sampling_error. For L=4096 and N=131071 the last three numbers are 1.8214710581, 0.0000144912561 and 0.00000794414415. Exact fractions then the active-half b vector are in pulse_exact.txt. Recreate them offline with

    from pulse_writer import *
    L,N=4096,131071
    b,a,h=write(L,N)
    print(*measure(L,N,b),sep='\n')
    print(*b)
    x,y=realize([1,-1,-1,1],1)
    print(x,y,observe(x),observe(y))

To inspect any large cell at index j compute i=j%4096. Both values are zero if i≥2048. Otherwise X is the bit for j//4096 < (131071+b[i])//2 and Y is its complement. This is the entire word representation.

## FOUR-343 · The minimum repeat count is a primitive vector norm

In FOUR-340 allow arbitrary assignments within the active half, retaining the fixed sum pattern and equal weights. The response sees only the mirror averages of the difference counts. This follows by reflecting the two terms of the cross-correlation about the center of the active half. Those averages are integers because all entries have parity N. For any nonzero rational target shape in FOUR-340 compute its symmetric real inverse b and rescale to a primitive integer vector v (clear denominators, then divide by the gcd). **The least possible N is max |v_i|.** Indeed any integral proportional vector is an integer multiple of v. At this N a mirrored pair with the wrong parity can be written as v_i+1,v_i−1 since its magnitude must be below N. All larger repeat counts work by the same rule.

The least positive scale of a single pulse is the same at all admissible sizes with a given gcd with L. Unit multiplication moves any such size to any other by the Chinese remainder theorem. It permutes the underlying D via the inverse unit since the scan tests md. Integrality of b is equivalent to integral D with D₀ even by the recurrence and the sign symmetry. These conditions are preserved. The maximum entry, hence repeat cost, can change under this permutation.

Run python3 -B primitive_counts.py. For every L divisible by four from 8 through 60 the rows give (size, least N, scale). Wherever NL<3000 the expanded jumps matched the predicted repeated array including the mixed-parity assignments. At L=28 the primitive repeat counts at t=3,5,7,9,11,13 are 185,93,4,71,57,60. The denominator-clearing count at t=3 in compressed.txt was 2590.

## FOUR-344 · A closed arithmetic solution at one quarter

Take L=4a, a>1 odd, t=a. Put r=rad(a), G=∏_{p|r}(p²−1). The least positive scale of the small scan with support ±a is **aG/(8r)**. Its primitive jump profile has odd entries zero and

    D_{2i}=(−1)^i ∏_{p|r} (p−[p|i]).

For unit pulse amplitude the inverse Fourier-side value P(m) from FOUR-05 is zero at even m. For odd m it is

    (16/G) ∏_{p^e exactly dividing a} (p² [p^e|m] − [p^(e−1)|m]).

Indeed km must be an odd multiple of a. For each p dividing a, split the squarefree multiplier according to whether p occurs. All unrestricted odd primes together supply the Euler prefactor 16 before restoring the displayed local ratios. Inverting on 4a, expand the product over divisors d|r which choose the second term. The transform of the indicator of odd multiples of a/d at lag j is zero unless 2d divides j, and otherwise equals d/(2a) times (−1)^(j/(2d)) by summing the odd residues modulo 4d. At j=2i this gives exactly 8r/(aG) times the displayed primitive vector. Its gcd is one because the choices p or p−1 occur independently by Chinese remaindering, and each pair is coprime. D₀ is even, so the recurrence gives primitive counts too.

**Correction FOUR-345.** The initial scale G/(8r) omitted the 1/a in the Fourier average. The assertion in quarter_index_initial.py failed at a=3, predicting 1/3 instead of 1. The corrected formula above leaves the primitive vector unchanged. See quarter_index_initial.txt and quarter_index.txt.

## FOUR-346 · A signed staircase determines peak and average cost

For 0≤i<a the two equal counts v_{2i},v_{2i+1} are both W_r(i)/2 where

    W_r(i)=Σ_{d|r} μ(d) (r/d) (−1)^floor(i/d).

This follows at i=0 by D₀/2. The successive changes of W_r/2 are D_{2i} since only divisors of i change sign and d is odd. The staircase reverses sign after r steps. Thus the repeat count is **independent of the exponents** in a. It can be computed without the scan matrix by adjoining one prime p at a time:

    W_{rp}(i)=p W_r(i)−W_r(floor(i/p)),    W₁(i)=(−1)^i.

The maximum lies between √G/2 and ∏(p+1)/2, with the division by two applied to the entire product. In fact the exact mean square of W_r is G. For divisors d,e put g=gcd(d,e). The two alternating signs have mean product g²/(de) over 2r terms. To see this write i=g j+u with 0≤u<g, and condition on the parity of j. The residues modulo 2d/g and 2e/g are then independent on their parity classes. Each sign has mean (−1)^j divided by its odd reduced width, by counting even and odd sites in its first half. Expanding the square now factors into r² times ∏(1−1/p²). The upper bound is the triangle inequality.

## FOUR-347 · When the peak bound is tight

For a single odd prime p the repeat count is (p+1)/2 by i=1. Adjoining p≥2r to an existing r multiplies the exact maximum by p+1: choose a block of p consecutive indices where W_r(floor(i/p)) is at an extremum, and within it W_r(i) takes the opposite extremum by periodicity. For two primes p<q the product bound is attained except at (3,5). For p+2≤q≤2p−3 take i=q+1. This is even in [p,2p), and floor(i/q)=1. For q=2p−1 and p≥5 take i=3p+1, also even with floor(i/p) odd and floor(i/q)=1. In both cases W_p(i)=p+1 while W_p(1)=−(p+1). Larger q follow by the block argument. At 3,5 direct enumeration gives 11 rather than 12 repeats.

Run python3 -B quarter_index.py (FOUR-348). For all odd a from 3 through 47 the staircase and scale matched full SAMcalc rational inversion. The subsequent rows give successive odd prime lists, radical, minimum repeats and triangle bound. At r=4849845 the minimum is 4976788, exceeding the radical itself. No monotonicity of the ratio is assumed.

## FOUR-349 · A peak that grows while average power stays bounded

It is useful to measure cost relative to the radical. Even along the successive products of **all** odd primes, N/r tends to infinity. Yet the root mean square count divided by r stays below 1/2. The most demanding cells become exceptional.

Indeed remove the alternation by setting

    Z_r(i)=(−1)^i W_r(i)/r=Σ_{d|r} μ(d)(−1)^(i mod d)/d,
    g_r=G/r²=∏_{p|r}(1−1/p²).

For uniform i modulo r and s dividing r, the exact conditional mean given i modulo s is Z_s(i) g_r/g_s. To see this split d=uv with u dividing s and v dividing r/s. Given i modulo s the residue modulo d ranges uniformly over (i mod u)+uj for 0≤j<v. The signs alternate, leaving mean (−1)^(i mod u)/v. Sum over v. Thus Y_r=Z_r/g_r has conditional mean Y_s. Its mean is one and its second moment is 1/g_r by FOUR-346. In particular max Y_r can only increase along divisibility.

Take s the product of all primes in r congruent to 3 modulo 4. At i=(s−1)/2 each d|s has i mod d=(d−1)/2 and (−1)^((d−1)/2)=μ(d). Every term aligns. This gives an exact product peak for r=s, and generally

    2N/r ≥ g_r ∏_{p|s} (1−1/p)^(−1).

Here g_r≥8/π² by the odd Euler product. For completeness, as real t decreases to one the series Σ_{n odd} (−1)^((n−1)/2) n^(−t) is at most one by alternating signs. Divide the divergent odd zeta sum by this positive series. By absolute convergence for t>1 the ratio equals ∏_{p≡3 mod 4}(1+p^(−t))/(1−p^(−t)), bounded by the square of the corresponding inverse product at one if that product were finite. Hence the bound grows without limit along the odd primorials.

## FOUR-350 · The distribution retains unbounded peaks

Couple all these residue systems by choosing one independent uniform residue per odd prime. The conditional mean identity gives E[(Y_r−Y_s)²]=1/g_r−1/g_s for s|r. Along odd primorials this tends to zero as both cutoffs grow. Completeness of L² gives a limit of mean one and second moment π²/8. Its conditional means on any s are still Y_s by contraction of conditional expectation. Thus the limit itself has unbounded upper support, since the aligning event has probability 1/s. More explicitly for h below the aligned value A=∏_{p|s}(1−1/p)^(−1), with s supported on primes 3 modulo 4, the limit exceeds h≥0 with probability at least 8(A−h)²/(π²s²) by Cauchy–Schwarz on that event. This gives a distinction between rare large counts and a peak carried only by vanishing fractions with no limiting tail.

## FOUR-351 · Both tails and a neighbor law

One step past the aligned center every divisor d>1 reverses sign, since (d−1)/2+1<d. Thus Z_s there is 2−∏_{p|s}(1+1/p). This gives unbounded lower support by the same conditional mean argument. In fact consecutive readings obey

    Y_r(i)+Y_r(i−1)=2/g_r ∏_{p|r, p|i}(1−1/p).

Only divisors of i escape cancellation. In the limit use translation T by one on all the random residues, which preserves their joint law. The left side converges in L², the right side converges by bounded convergence and the product is strictly positive almost surely because E Σ_{p|i} 1/p = Σ_{p odd} 1/p² < ∞. A large positive reading therefore forces an almost equally large negative neighbor. The signs here refer to the demodulated staircase Y.

## FOUR-352 · No atoms, even after taking a finite difference

Write Y for the limit and F(i) for the infinite product in FOUR-351. For any positive integer k,

    Y(T^k i)−(−1)^k Y(i)=(π²/4) Σ_{j=1}^k (−1)^(k−j) F(i+j).

The right side has no atoms. More generally any nonzero finite real linear combination of distinct translates of F has no atoms. Take a translate with nonzero coefficient. For primes larger than twice the span plus two, each prime divides at most one argument. Reveal whether it hits any of the other arguments and if so which one, and freeze all small primes. The remaining primes still have divergent sum of reciprocals almost surely, since the expected removed reciprocal sum is finite. At each remaining prime p the chosen argument is hit independently with probability 1/(p−m), where m is the number of other arguments. Only the chosen product can still change.

Generate these hits by first selecting independent opportunities with probabilities 2/(p−m), then tossing independent fair coins there. Infinitely many opportunities occur almost surely by independence and divergence. Freeze all but the first n coins. Almost surely the product with those n factors removed is positive, so any exact value requires an antichain of subsets of these n positions by strict monotonicity. A random permutation visits at most one such subset among its initial segments, hence the chance under uniform subset sampling is at most binom(n,floor(n/2))/2^n. This tends to zero, proving the assertion.

If Y had an atom at c of positive mass, two among sufficiently many translates of the event Y=c would overlap in positive measure by counting. Translating back gives Y(i)=Y(T^k i)=c with positive probability for some k>0, contradicting the atomless difference law. More generally any nonzero finite linear combination of translates of Y is atomless by applying the same overlap argument at whatever distance k recurs. The resulting combination of translates of F is nonzero because its last coefficient comes from just one term. Thus the empirical distributions over odd primorials converge at **every** real threshold by L² convergence and absence of atoms.

## FOUR-353 · The limiting count has a smooth density

The neighbor argument leaves open how probability spreads between thresholds. In fact the unit-mean demodulated count Y of FOUR-350 has a bounded infinitely differentiable density with all derivatives bounded. The proof uses the calculator's staircase explicitly. Each prime residue contributes a small alternating signal even after fixing the others. Many such signals together smooth the distribution. The following estimates give the details.

### FOUR-354 · Separate the primes and bound every moment

Use odd squarefree indices throughout. Put f_d(i)=(−1)^(i mod d) and let E_p average over the residue at p, holding the others fixed. For p|d, E_p f_d=f_{d/p}/p by alternating signs. Thus with

    h_d=∏_{p|d}(1−E_p) f_d=Σ_{e|d} μ(d/e)(e/d) f_e,
    H_d=μ(d) h_d/(d g_d),

we have Y_r=Σ_{d|r} H_d. Indeed the inverse expansion of f_d uses coefficients e/d on h_e, and summing over extensions of e supplies g_{r/e}. Each H_d has zero mean separately at every prime dividing d. Its supremum is at most ∏_{p|d}1/(p−1), hence at most C_ε d^(−1+ε) by bounding each sufficiently large local ratio by p^ε.

For any subset of indices d>M and fixed even k≥2, the L^k norm of their sum is at most C(k,ε) M^(−1/2+ε), 0<ε<1/2, uniformly in the finite set. Expand the kth power. Only tuples in which every prime occurs at least twice survive averaging. Charge each index M^(−1/2+ε), leaving factors bounded by C d^(−1/2−ε/2) using the sup estimate with ε/2. The remaining absolute majorant over tuples is bounded by a constant times

    ∏_p (1+Σ_{j=2}^k binom(k,j) p^(−j(1/2+ε/2))),

which converges. This proves the bound and also gives convergence in every finite L^k. All the estimates below work for finite Y_r before passing to the limit.

### FOUR-355 · A detectable alternating signal per prime

Let p be an odd prime outside s. Given i modulo s write u=i mod p and j=(i−u)/p modulo s. Splitting the divisor sum at p gives

    X_p=Y_{sp}−Y_s=(Y_s(i)/p²−(−1)^u Y_s(j)/p)/g_p.

Here u is uniform and independent of the background i modulo s. The average A_p=p^(−1)Σ_{u=0}^{p−1}Y_s((i−u)/p) is within 1/4 of one except with probability O_B(p^(−B)) for every fixed B, uniformly in s. Indeed for 1<d≤√p the progression cycles through all d residues, so its average H_d is bounded by d‖H_d‖∞/p. These errors sum to o(1). The larger terms have L^k norm O_k(p^(−1/8)) by FOUR-354 with ε=1/4 and the triangle inequality over u, since each affine change preserves uniformity modulo s. Take k sufficiently large and apply Markov's inequality.

Consequently the conditional correlation E_u[(−1)^u X_p]=(Y_s(i)/p³−A_p/p)/g_p has magnitude ≥1/(2p) outside an event of probability O_B(p^(−B)), using also the uniform moment bounds on Y_s. And ‖X_p‖_k=O_k(1/p) by the formula itself. In particular E_u X_p² ≤ p^(−2+1/6) except with the same type of exceptional probability, by Jensen followed by high moments.

### FOUR-356 · Damping survives interactions

Let t be large positive, P=t^(3/2), and take r an odd primorial containing all primes of the block [P,2P]. Delete this block to form s. Condition on i modulo s. Simultaneously for every block prime the preceding estimates hold except on a background event of probability O_B(t^(−B)) for every B by a union bound. On good backgrounds let a=(−1)^u−1/p. The inequality |exp(ix)−1−ix|≤x²/2 and E_u X_p=0 give

    |E_u a exp(it X_p)| ≥ t/(2p)−t² p^(−2+1/6) ≥ t/(3p)

for sufficiently large t. Since a is centered with variance ≤1, Cauchy–Schwarz bounds |E_u exp(it X_p)| by exp(−t²/(18p²)). Given the background the X_p are independent.

Write Y_r=Y_s+Σ X_p+R. The remainder comprises exactly H_d involving at least two block primes. Thus ‖R‖_k=O_k(P^(−3/4)) by FOUR-354 with ε=1/8 and d≥P² (use cutoff P²/2). In particular t‖R‖_k=O_k(t^(−1/8)). Fix an arbitrary desired decay exponent B>0. First discard terms of R with d>t^D for a fixed sufficiently large D, at cost O(t^(1−D/4)) in the characteristic function by FOUR-354. Taylor expand the exponential of it times the remaining real remainder through degree k−1 for even k>8B. The integrated error is O_k(t^(−k/8)) by the same remainder bound for subsets.

Each resulting monomial touches at most kD block primes because each index is ≤t^D. Holding their residues fixed still leaves ≫P/log P independent primes by the prime number theorem. Their exponential factors give suppression exp(−c t²/(P log P)) on good backgrounds. This dominates any fixed polynomial in t, including all Taylor coefficients and the number of monomials, since each H_d is bounded by one. On bad backgrounds use the original unit-modulus exponential before expanding. We obtain

    |E exp(itY_r)| = O_B(t^(−B))

uniformly once r includes the block. Send r through the primorials for each fixed t. Conjugacy handles negative frequencies. Fourier inversion with arbitrary polynomial weights now proves FOUR-353. In particular the limiting *absolute* normalized counts |W_r|/(2r) have a smooth density on the positive half-line by folding and rescaling. The finite staircases themselves are discrete.

## FOUR-357 · A filter decides between smooth and singular

Take any nonzero finite list of real coefficients c₀,…,c_m. For a random position in the limiting demodulated staircase, form V=Σ c_j Y(T^j i). Its entire regularity class follows from a single evaluation of the filter polynomial C(x)=Σ c_j x^j.

- **C(−1)≠0.** The law has a bounded smooth density with all derivatives bounded.
- **C(−1)=0.** The law is atomless and concentrated on a set of Hausdorff dimension zero.

The signs are important. On the original staircase divided by r, taking uniform position modulo 2r supplies a common independent sign and alternating signs to the translates. Hence the test there is C(1). The single count has a smooth limiting density while the change in that count has a singular continuous law. This statement samples the staircase once per pair of equal counts. Sampling both duplicates would insert an atom at zero in the change law.

For the smooth case replace each X_p by Σ c_j X_p(T^j i) and each H_d by its filtered version. The moment estimates survive by the triangle inequality. In the correlation calculation the term with translate j has alternating factor (−1)^j except when u+j≥p. More explicitly, substituting v=(u+j) mod p, the desired average is (−1)^j times the average over v of Y_s((i+j−v)/p) with the first j terms sign-reversed. For p>m these j exceptions change that average by at most O_m(p^(−1/2)) outside events of probability smaller than any fixed inverse power, by the uniform moment bounds applied at each exceptional v. FOUR-355 works with any fixed tolerance in place of 1/4. Therefore the correlation multiplied by p approaches −C(−1) within any fixed positive tolerance with the same exceptional probability estimate. FOUR-356 applies with constants depending on the filter.

## FOUR-358 · Why the other law has dimension zero

If C(−1)=0, divide C by 1+x. The neighbor formula reduces V to a fixed finite linear combination of translates of F, up to the constant π²/4. It has no atoms by FOUR-352. The following stronger statement applies to the joint vector of **any fixed finite set of distinct translates** of F.

For l translates, call a prime a hit when it divides any argument. Above their span the hit indicators are independent with probabilities l/p, and each hit has l possible labels. Let B(x) be the sum of log p over hits through x. Then E B(x)=O_l(log x) with the finite initial segment absorbed in the constant, by the standard prime sum estimate Σ_{p≤x} log p/p=O(log x). Thus B(x)≤K log x with probability ≥1/2 for a fixed K and all large x. Independently the interval (x,x^A] is hit-free with probability tending to A^(−l) by Mertens' prime product formula for fixed A>1.

Take x=2^n and fixed integer A>1. The simultaneous events recur infinitely often with positive probability since their individual probabilities are bounded below (apply continuity of probability to the decreasing unions of tails). Thus liminf B(2^n)/(n log 2)≤K/A with positive probability, using indices An. This last event is unchanged by modifying any finite set of prime coordinates and hence has probability one by the independent tail zero-one law. Taking all A gives liminf zero almost surely.

At x=2^n the expected total reciprocal weight of hits beyond x is O_l(1/x), so eventually it is at most x^(−1/2) almost surely by Markov and summability. This bounds each product's truncation error by telescoping. Whenever B(x)≤δ log x the hit set is encoded by a single squarefree integer ≤x^δ. Label assignments add at most x^δ times a constant, since l per prime is at most p for p≥l. Allow a fixed finite factor for the small primes. Thus O(x^(2δ)) boxes of side 2x^(−1/2) cover the realized vector infinitely often almost surely. For every dimension parameter b>4δ the sum of the bth powers of diameters over dyadic x converges. The resulting limsup set has zero b-dimensional Hausdorff measure by taking arbitrarily late tails of this cover. Intersect the full-measure sets for δ=1/n, n≥1. This proves the dimension-zero assertion, preserved by the fixed linear map to V.

## FOUR-359 · Finite checks for the two laws

Run `python3 -B staircase_check.py`. For the first five odd primorials the independent rational checks compare every recurrence value with the centered H_d expansion, every prime deletion with conditional averaging and the exact X_p formula, and every neighboring pair with the product formula. At r=15015 there are 5009 distinct normalized values and just 32 distinct neighbor sums (staircase_check.txt). The smooth and singular classifications follow from the limit proofs above.

## FOUR-360 · Even revealing the prime hits leaves a smooth coordinate

Choose a fixed finite set of offsets J. Reveal for **every** odd prime p which j in J satisfy p|i+j. Denote this information by L. It determines all F(i+j) at these offsets, and reveals even the individual factors in each product. Yet conditionally on L the variable Y has a smooth density almost surely.

Here are details on passing from ordinary to conditional Fourier decay. In FOUR-356 allow an arbitrary multiplier M measurable in L with |M|≤1. On the prime block first expose the hit labels, independently across primes. With probability 1−O_B(t^(−B)) at least half the block primes are misses. Indeed for a block of n primes the failure probability is at most 2^n(|J|/P)^(n/2). Freeze all outside residues and all hit residues. On each remaining prime u is now uniform with at most |J| points removed. The multiplier is fixed.

The good backgrounds in FOUR-355 can also require |Y_s((i−u)/p)|≤p^(1/4) on every removed point, since the omitted list is deterministic and all moments are uniformly bounded. Likewise require |Y_s(i)|≤p^(1/4). Removing the points changes the original alternating correlation by O_J(p^(−7/4)) from their direct contributions plus a relative O_J(1/p) from renormalization. The conditional mean of X_p, previously zero, is now O_J(p^(−7/4)). Centering the parity sign at its new mean therefore still gives correlation at least 1/(3p) in magnitude for large p. The conditional second moment increases by at most a factor two. The damping and monomial argument is unchanged with smaller absolute constants. Errors from the discarded terms and Taylor remainder are estimated in unconditional expectation as before, using |M|≤1. This gives bounds uniform over M for the same finite r, and hence in the limit.

Taking M to cancel the phase of the conditional characteristic function yields

    E |E(exp(itY) given L)| = O_B((1+|t|)^(−B))

for every B. Use conditional laws on the countable product of finite label spaces. Integrating against each integer power of |t| and using Tonelli gives simultaneous finite weighted integrals for almost every label sequence. Fourier inversion gives the assertion and finite expected sup norms of every density derivative. The same proof by the tower property works for any coarser observation of these labels.

## FOUR-361 · A whole observation window has one smooth direction

For n≥1 take n consecutive Y readings. Given the hits at offsets 1 through n−1, all coordinates are affine in the first with slopes (1,−1,1,−1,…). Hence the conditional joint law has a smooth density along that line with respect to length, by FOUR-360. The unconditional joint law has Hausdorff dimension exactly one, in the sense of the infimum of dimensions of full-measure Borel sets. A smaller dimension is excluded by projection onto the first coordinate. For the upper bound use the boxes in FOUR-358 for n−1 neighbor sums, crossed with a bounded interval for the first coordinate. This costs O(x^(1/2)) extra boxes at their scale. Taking arbitrarily small δ there gives dimension at most one after the fixed linear change of variables. Take a countable union over interval bounds. For n=1 the density alone suffices.

For example two consecutive demodulated readings have a smooth conditional spread tangential to lines of constant sum, but the distribution of the lines themselves is singular continuous. In raw signed counts the lines have constant difference. The dimension statement persists for any nonempty finite subset of coordinates by projection and the same lower bound.

## FOUR-362 · One exact difference identifies an infinite prime list

The small dimension in FOUR-358 has an operational consequence. The single real number

    F(i)=∏_{p odd, p|i} (1−1/p)

almost surely determines **exactly which primes occur**, including arbitrarily large ones. This makes the factor information of FOUR-360 accessible from the neighbor sums alone. It is an infinite-precision statement. The following decoder requires only a finite approximation at each stage and eventually settles every fixed label almost surely, without a supplied stopping certificate.

At integer stage n large set δ=n^(−1/3), X=2^(2^(n²)). Search the odd squarefree integers d≤X^δ for

    |∏_{p|d}(1−1/p) − F(i)| ≤ X^(−4/5).

An absolute input error ≤X^(−1) is harmless. Retain the last successful d when a search finds nothing. There is at most one success per stage for large n. Distinct finite subsets give distinct rationals because the largest prime in their symmetric difference divides its own denominator and none of the smaller numerators or denominators after common factors are canceled. Rational spacing is at least X^(−2δ).

**Success infinitely often.** Write B(y) for the log of the product of all hit primes through y. Uniformly for y≥3,

    E exp(B(y)/log y) ≤ exp(Σ_{p≤y}(p^(1/log y)−1)/p) = O(1)

by convexity on [0,1] and the same prime sum bound as FOUR-358. Consequently B(X^(δ²))≤δ log X eventually almost surely by the summable bound O(exp(−1/δ)). The intervals (X^(δ²), X] are disjoint for successive large n. The independent events of no hits there have probabilities asymptotic to δ² by Mertens' formula, with divergent sum. They occur infinitely often. The tail beyond X is eventually ≤X^(−9/10) almost surely by the reciprocal-weight estimate of FOUR-358. Thus the true truncated product passes infinitely often.

**No persistent false successes.** Consider primes X^(3δ)<p≤X^(1/3). Fix a candidate value a. For any such p, write U for the product with that prime omitted. The probability that p hits and |U(1−1/p)−a|≤2X^(−4/5) is exactly

    E [1_{p misses} 1_{|F(i)(1−1/p)−a|≤2X^(−4/5)} /(p−1)].

This changes the hit to a miss and uses independence. Restrict both sides to U≥1/n, which on the right is F(i)≥1/n. For fixed F(i) there is at most one such p on the right since reciprocal spacing is ≥X^(−2/3) before multiplying by F(i). Summing over p and the ≤X^δ candidates therefore costs O(X^(−2δ)), summable. Since F(i)>0 almost surely, the restriction eventually loses nothing. Almost surely all sufficiently late successes have **no** hit in this intermediate interval.

Finally B(X^(3δ))≤(log X)/5 eventually almost surely by the exponential moment above. The tail beyond X^(1/3) is eventually ≤X^(−1/4) by the reciprocal-weight estimate. On a late success the true truncation through X^(1/3) thus has denominator ≤X^(1/5) and differs from the candidate by at most 2X^(−4/5)+X^(−1/4). This is below X^(−1/5−δ), forcing exact equality of the two finite products. Each late success therefore recovers all hits at least through X^(1/3), proving the claim.

## FOUR-363 · Observation and factor information coincide

Apply FOUR-362 to each offset in a finite or countable list and intersect the probability-one events. In particular the exact neighbor sums generate precisely the hit-label information at those offsets up to null events. For a finite window of consecutive readings, conditioning on the sums leaves exactly the smooth conditional law in FOUR-360. With **all forward sums**, every residue modulo p is eventually revealed by a hit among p successive offsets. These determine Y as the L² limit of the finite CRT staircases, also almost surely along the primorials by the bounded-in-L² martingale convergence theorem. Thus a smooth conditional coordinate survives every finite observation window and disappears given the infinite forward difference sequence.

## FOUR-364 · Exactly how fast the smooth coordinate disappears

Let L_n be n exact forward neighbor sums Y(i+j−1)+Y(i+j), j=1,…,n, of the limiting process. The optimal mean square prediction of Y(i) is its conditional expectation m_n. Then

    n log n · Var(Y(i) | L_n) → π²/16 in L¹,
    E (Y(i)−m_n)² ~ π²/(16 n log n).

Here and below log is natural. Moreover the conditional law of √(n log n)(Y−m_n) approaches the centered normal law of variance π²/16 in probability (FOUR-365). This is a prediction problem on the limiting staircase. First take the primorial limit, then let the window grow.

Indeed FOUR-363 identifies L_n with all prime hit labels for offsets 1,…,n. They reveal the residues at all primes p≤n and also at larger primes that hit. Independently for each p>n there is a miss with probability 1−n/p, and given a miss its residue u is uniform on 0,…,p−n−1. Write s for the odd primorial through n and use the orthogonal decomposition

    Y = Y_s + Σ_{p>n} X_p + R_n,    X_p=Y_{sp}−Y_s.

In FOUR-354, E H_d²=1/∏_{p|d}(p²−1) by orthogonality and subtraction over divisors from E Y_d²=1/g_d. Thus the squared norm of R_n, comprising terms with at least two primes above n, is O((Σ_{p>n}1/(p²−1))²)=O((n log n)^(−2)) by summing first over pairs and using the bounded full product. Conditional centering is an L² contraction. The R_n error is negligible at the claimed scale, including for variances in L¹ by Cauchy–Schwarz, since the single-prime sum has second moment O(1/(n log n)).

The X_p are conditionally independent. At a hit the conditional variance is zero. At a miss, put h=p−n. By FOUR-355 the conditional variance times p²g_p² is the empirical variance over 0≤u<h of

    (−1)^u Y_s((i−u)/p).

As n,h→∞ this empirical variance tends in L¹ over the uniform background modulo s to π²/8, uniformly in the eligible primes. For detail, replace Y_s by Y_b for a fixed odd primorial b dividing s. The mean square replacement cost averaged over both the background and u is 1/g_s−1/g_b, arbitrarily small for large b. By Cauchy–Schwarz this also bounds the L¹ change of variance by a constant times its square root. For fixed b the sequence cycles every 2b with mean zero by parity and mean square 1/g_b. Incomplete-cycle errors vanish uniformly as h grows. The original expected empirical variance is always bounded by π²/8.

Terms n<p≤n+√n cost O(n^(−3/2)) in expected variance, so we can use the limit uniformly on the rest. The sum of miss indicators weighted by p^(−2) has variance at most Σ_{p>n} p^(−4)=O(n^(−3)) by independence. Its expectation by prime number theorem and partial summation is

    Σ_{p>n} (1−n/p)/p² ~ (n log n)^(−1) ∫₁^∞ (1−1/x)x^(−2) dx
                        = 1/(2 n log n).

This proves both claims. In comparison, retaining only the fully known primes through n gives predictor Y_s with mean square error 1/g_∞−1/g_s ~ π²/(8 n log n). The sporadic larger hits halve the leading error.

## FOUR-365 · Normal conditional fluctuations

For the centered independent terms X_p−E(X_p|L_n), the expected sum of conditional fourth moments is O(Σ_{p>n}p^(−4)) by FOUR-355 and conditional Jensen. Multiplying by (n log n)² still gives o(1). The scaled conditional variances sum to π²/16 in probability by the preceding proof. Every subsequence admits a further subsequence on which both assertions hold almost surely, with the conditional mean square scaled remainder tending to zero as well. For each such background the independent array satisfies the Lyapunov condition. One may truncate at p=n³ since the expected scaled tail variance tends to zero, taking the same subsequence extraction. The usual independent central limit theorem and the negligible conditional remainder give the stated conditional weak convergence in probability. The approximation

    Y_s + Σ_{p>n} E(X_p|L_n)

also achieves the optimal leading mean square cost. For a finite algorithm at the level of decoded labels one can truncate at n³ with the same leading cost. This does not bound the precision needed to recover labels from noisy measurements.

## FOUR-366 · Finite window threshold and exact transcript count

For any odd squarefree r>1 let p be its largest prime. At uniform position on Y_r, n consecutive forward neighbor sums have exactly

    ∏_{l|r, l prime} min(l,n+1)

different transcripts. The minimum n giving perfect prediction of the initial Y_r is **p−1**. Indeed the rational product at each step identifies its finite hit set by the largest-prime argument of FOUR-362. Each prime has one label per residue hit and one further label if any residues remain. The Chinese remainder theorem multiplies these counts. At p−1 all residues are known. At p−2 all other primes are known, but a miss at p leaves residues 0 and 1 equally possible. For s=r/p the difference of the two predictions at background i modulo s is

    −p/(p²−1) [Y_s(i/p)+Y_s((i−1)/p)]

where division is modulo s (use Y₁=1). Its mean over backgrounds is −2p/(p²−1). Thus the mean square error is at least 2p/(p²−1)² by squaring the mean, dividing by four for the two-point variance and multiplying by the miss probability 2/p. Less information cannot improve it.

## FOUR-367 · Reproduce the finite prediction table

Run `python3 -B window_predict.py` for all n=1,…,p−1 on the first five odd primorials. Columns in window_predict.txt are r, n, distinct transcripts, optimal mean square error and mean square error using only residues at primes through n. The program groups staircase numerators by their actual sum transcripts and checks the count and threshold. At r=15015 the 11-step reader has 13860 transcripts and positive error 5050635733/5136847994880. The twelfth step distinguishes all 15015 positions. The asymptotic factor two in FOUR-364 concerns the infinite process, whereas here the last finite step can remove all remaining uncertainty.

## FOUR-368 · Read a position without building the period

For the finite threshold of FOUR-366 supply sorted distinct odd primes and at least P−1 sums, P the largest prime. Multiply each observed sum by g_r/2 to obtain a finite product. Visit primes in decreasing order. The current largest possible prime p divides the reduced denominator exactly when it hits, since no smaller factor can cancel it. Remove it by multiplying by p/(p−1) on a hit. A final value other than one signals an invalid product. Check that the detected offsets for each p are exactly the occurrences of one residue class. At length p−1 an empty list forces the missing residue zero for i. Combine the residues incrementally. Given i=a modulo b and i=u modulo p, add to a the quantity

    b ((u−a)b^(p−2) mod p).

The calculator's fixed CRT tower uses a different modulus family. Here SAMcalc GaussianInt.pow_mod on the real axis supplies the modular powers, with Python rational label handling and orchestration. The scan through labels takes at most one divisibility test per prime per sum. Integer sizes for valid data and the CRT accumulator are O(log r) bits plus offset storage. No staircase table is required.

## FOUR-369 · Four recoveries on a 1379-bit period

Run `python3 -B hit_reader.py`. The direct paired staircase gives all inputs at r=3,15,105,1155. Every position recovered. For the 167 odd primes through 997 the independent product formula supplies 996 consecutive sums at positions 0,r−1,floor(r/3)+17 and floor(12345r/67891). All four recovered. Removing the last sum at position zero produced the expected ambiguous result (hit_reader.txt). This checks input generation by arithmetic formulas at the large size, without expanding a binary ring.

## FOUR-370 · The shortest window can demand many precision bits

Take r the odd primorial through P and n=P−1. Write m for the number of primes in (3P/5,P]. For large P assign each of these primes a single hit at either n/2 or n/2+1. Both choices have exactly one occurrence in the window. Fix all other prime residues. Every assignment is realized by CRT. The 2^m different subset products at the first site lie in [1/2,1] for sufficiently large P, since m=O(P/log P) and each factor exceeds 1−5/(3P). Two are within 1/(2^m−1). At the other site the products are complementary, so their difference is at most four times this by division. All remaining readings agree. Restoring the common factors and 2/g_r costs at most π²/4. Thus the worst separation in maximum norm is O(2^(−m)). Even an optimal reader with arbitrary bounded absolute errors needs Ω(P/log P) fractional bits for a uniform guarantee by the common midpoint argument and the prime number theorem. Conversely g_r/2 times every reading lies on the grid of step 1/r. Rounding on this grid suffices with O(P) fractional bits. The gap between these bounds remains open.

## FOUR-371 · Trading time for precision

Increasing the window to about P²/(5 log P) changes the precision requirement from at least order P/log P fractional bits to **log₂ P + O(1)**. This is sharp in precision even with indefinitely many readings. The reader now visits primes in increasing order. A true residue causes a drop at every occurrence. Larger primes can imitate it only intermittently.

Let the supplied list comprise distinct odd primes with maximum P. Normalize each neighbor sum by g_r/2 to the product in FOUR-351 and allow arbitrary individual errors of absolute size ≤ε after normalization. For each prime p divide out all previously decoded factors at their hit sites. Among the p residue classes of offsets modulo p choose the one with **smallest average corrected product**. Decode i as minus this class modulo p. Here is a finite sufficient condition, with sums and products over listed primes only:

    h=floor(n/p)≥1,
    A_p=∏_{q<p} (1+1/(q(q−1))),    B_p=∏_{q<p} q/(q−1),
    2 ε (A_p+B_p/h) < 1/p − Σ_{q>p} (1/q² + 1/(hq))    for each p.

Suppose all smaller labels decoded correctly. The noiseless average at the true class is at most 1−1/p. On any false class of length H≥h a larger prime q hits at most H/q+1 sites by coprimality. The drop of a product from one is at most the sum of individual drops. This gives the displayed separation before noise. The correction multiplies each site's error by the product of 1+1/(q−1) over smaller hits. Expand that product over subsets. A subset of product d hits simultaneously on at most H/d+1 sites, so the mean amplification is at most A_p+B_p/h. The inequality gives strict separation by induction, with no stochastic noise assumption.

## FOUR-372 · The leading length constant for this guarantee

For every fixed C>1/(2e) take n=ceil(C P²/log P). Then the sufficient condition holds for ε=c(C)/P with some c(C)>0 uniformly for all sufficiently large P. Indeed A_p stays bounded by a convergent product, B_p=O(log P) by Mertens' theorem, and h≫P/log P. Multiply the noiseless gap estimate by p. The first penalty p Σ_{q>p}1/q² is ≤1/2 by bounding with all larger odd integers and integrating, and is o(1) for p→∞ by prime counting. For the second penalty we may include all primes through P. Along any sequence with p/P→x>0, partial summation of the prime number theorem gives

    (p/h) Σ_{p<q≤P} 1/q → x² log(1/x)/C.

For p/P→0 this tends to zero. Below √P use the harmonic sum and p/h=O(log P/P). Above √P use Σ 1/q=O((1+log(P/p))/log P) by grouping into doubling intervals. The maximum x² log(1/x) is 1/(2e) at x=exp(−1/2). Thus the scaled gaps stay uniformly positive by subsequence compactness. For all odd primes and C<1/(2e) a prime near this maximizing fraction makes the displayed sufficient gap negative asymptotically. This last observation concerns the bound, leaving the minimum robust window open.

Conversely fix every residue except the one at P. The normalized products for two different P residues differ everywhere by at most 1/P. Their midpoint precludes a uniform guarantee at ε≥1/(2P) for any window. Since g_r lies between 8/π² and one, the precision order is unchanged for raw neighbor sums.

## FOUR-373 · Exact adversarial examples

Run `python3 -B hit_noise.py`. For each odd primorial ending at P=13,31,61,127 the script chooses the first length n≥P where the finite sufficient radius exceeds 1/(10P) in normalized units. It increases the raw observations by 1/(5P) in the true class of the tightest prime and decreases every other observation by that amount. The normalization then gives error ≤1/(10P). Exact rational scoring and SAMcalc GaussianInt.pow_mod reconstruction recovered all three positions per length. The lengths were 22,87,259,852. At P=127 the tightest prime was 97 on a 161-bit period. The decimal in hit_noise.txt displays P times the sufficient radius. The test decisions use exact fractions. These examples demonstrate the finite guarantee, without asserting minimum possible lengths.

## FOUR-374 · Almost all positions need only a nearly linear window

Let the position be uniform on the supplied odd squarefree period, with maximum prime P tending to infinity. For fixed C>2 use n=ceil(C P log P / log log P). For some fixed c(C)>0, a single reader succeeds at a fraction 1−o(1) of positions against **every** normalized noise vector of maximum magnitude ≤c(C)/P.

Choose 0<η,τ<1 with β=(1−η)(1−τ)>max(1/2,2/C). At each ascending prime p compute the smaller-prime product b at each offset from prior labels. Use only sites with b≥a for a sufficiently small fixed a>0. Accept a class if on every used site the normalized observation divided by b is ≤1−(1−τ/2)/p. Use c=aτ/2. The true class always passes given correct prior decisions.

At least (1−η)H sites are used in every class of length H, deterministically for large P. Split the smaller primes at a fixed large K. The product through K is at least b_K=∏_{3≤q≤K, q prime}(1−1/q)>0. The average drop of the remaining product below one is at most Σ_{q>K}1/q²+Σ_{q≤P}1/(qH) over primes by FOUR-371. Choose K so the first sum is below η/4. The second tends uniformly to zero by Mertens' theorem and H≥floor(n/P). With a=b_K/2 the claim follows by Markov's inequality.

For any fixed false class define N_q as the number of sites in that class hit by q>p before discarding sites. Passing requires

    Σ_{q>p} (p/q) N_q ≥ β H,

since the true larger-prime drop must be at least (1−τ)/p per used site. Analyze these necessary events assuming correct prior labels and union bound the first failure. For p≤P^(1/3) the deterministic upper bound after division by H is ≤1/2+(p/H)Σ_{q≤P}1/q < β for large P.

For larger p, N_q is floor(H/q) plus an independent Bernoulli increment of mean the fractional part of H/q by uniform independent residues and the class progression. For t>0 convexity of exp on [0,t] gives

    log E exp(t Σ_{q>p}(p/q)N_q) ≤ (exp(t)−1) H p Σ_{q>p}1/q²
                                   = O((exp(t)−1) H/log P).

The deterministic floor contribution obeys the same linear bound since t≤exp(t)−1. Take t=log log P. The chance of a necessary event is at most exp(−βH log log P+O(H)) ≤ P^(−βC+o(1)). There are fewer than P² classes. Since βC>2 this proves the assertion.

## FOUR-375 · One corner certifies the entire noise box

Use all sites and the exact pointwise threshold z≤b(1−1/p)+ε, where z is the normalized observation and b the known smaller product. Decode only on a unique passing class. This implies the test of FOUR-374 on its retained sites for ε=c/P, so its success guarantee carries over. For a given exact waveform y run just once on z=y−ε at every site. **Success is equivalent to success for every allowed perturbation.** The true class always passes. At the first possible ambiguity all smaller labels are correct, and lowering each observation only increases the passing set. Conversely the lower corner itself is allowed. Success persists on extending the window because only false classes can be removed.

The implementation certify.py uses the least admissible prime threshold ceil(b/(b−z+ε)) at positive denominator and a sentinel above P otherwise. It changes only where a decoded prime hits. This costs n+O(Σ_{p≤P}(1+n/p)) rational threshold evaluations, with simple integer comparisons for class rejection, and SAMcalc GaussianInt.pow_mod for recombination. The position guarantee assumes valid noisy data. A rejection can indicate ambiguity in this test even if other consistency tests distinguish the alternatives.

## FOUR-376 · Finite certificate census

Run `python3 -B certify.py`. The normalized radius is 1/(20P), with windows tested at P,2P,…,5P. Columns in certify.txt give P, position count, histogram of first certified multiple, number still uncertified and first rejection witness (position, prime) at P if any. The periods through P=7,11 were exhaustive. Larger positions were drawn with replacement by Python Random(P).

| largest prime | positions | P | 2P | 3P |
|---:|---:|---:|---:|---:|
| 7 | 105 | 105 | 0 | 0 |
| 11 | 1155 | 1155 | 0 | 0 |
| 31 | 100 | 20 | 80 | 0 |
| 127 | 100 | 0 | 94 | 6 |
| 509 | 30 | 0 | 7 | 23 |

At P=31 position 18867092810 failed to certify at prime 29 with 31 observations. The longer test recovered all positions sampled.

## FOUR-377 · Below two, false progressions survive

For the all-odd-prime list through P, a uniform position and n=ceil(C P log P/log log P) with fixed 0<C<2, **every fixed c>0** makes the FOUR-375 certificate fail with probability tending to one at ε=c/P. Together with FOUR-374 this pins the leading threshold at two for this reader when a sufficiently small fixed noise coefficient may be chosen. The result does not constrain a reader exploiting joint consistency across later primes.

Choose constants C/2<a<b<1 sufficiently near one that 1/a−1<2c. Use test primes aP<p<bP and covering primes bP<q≤P. A candidate is one residue progression of offsets in [1,n] for a test prime. If each of its sites is hit by some covering prime, it passes the lower-corner test at p with correct smaller labels. Indeed even one covering factor leaves a product ≤b₀(1−1/q), where b₀≤1 is the smaller product. The difference from b₀(1−1/p) is at most (1/a−1)/P. A false candidate of this kind prevents certification, either here or by earlier ambiguity.

### FOUR-378 · Counting witnesses with shared covering primes

There are M of order P²/log P candidates by prime counting. Each has at most H=ceil(n/(aP)) sites. For each candidate count all injective assignments of covering primes to its sites which hit as specified. Let W be this count divided by its expectation, separately for each candidate. For length h the expectation is the sum of products of weights 1/q over injections. Normalized weights on assignments are the law of independent draws proportional to 1/q conditioned on no repeats. A single draw has maximum mass O(log P/P), so the conditioning event has probability 1−o(1) uniformly by the union bound over H² pairs.

We show the average W over candidates tends to one in mean square. For a pair, sample the two assignments independently from these laws. In the joint expectation of the two normalized counts, a shared prime q on sites u,v multiplies the independent probability by q if q divides u−v and by zero otherwise. No other corrections occur, by independence of residues. Bound each correction above by

    1 + q [q divides u−v].

Expanding the product gives partial matchings of the two site lists since assignments are injective. Remove both no-repeat conditionings at overall cost 1+o(1) in this nonnegative expansion over matchings. Each matched pair now costs at most

    Σ_{covering q | u−v} q Pr(draw=q)².

This is O(log P) at equal sites. At distinct sites it is O(log² P/P) since |u−v|≤n<(bP)² admits at most one such prime. The sum over matchings is at most the product over all site pairs of one plus their cost. Unequal sites together cost 1+o(1) multiplicatively by the H² bound.

Distinct candidates intersect at most once, by disjointness for the same prime and spacing pp′>n otherwise. The fraction of ordered pairs with an intersection is O(n/P²), since each of n sites belongs to one candidate per test prime. Their extra factor O(log P) is negligible in the average. Identical candidates cost at most (1+O(log P))^H=P^(C/a+o(1)), also negligible after dividing by M since C/a<2. This gives the mean-square assertion. A covered candidate thus exists with probability tending to one. Select one using only the covering primes. Independently it is the true class with probability 1/p≤1/(aP), proving FOUR-377.

## FOUR-379 · Two parallel passes halve the required window

A position is encoded in a periodic list of neighboring sums. At a fixed absolute error allowance proportional to the inverse largest prime P, the pointwise ascending decoder uses about 2 P log P / log log P readings for most positions. **The optimal leading constant over all readers is one.** It suffices to let the large primes vote twice, removing all unambiguous labels between passes. FOUR-381 proves the converse. As before the radius coefficient can be a sufficiently small fixed positive constant depending on the chosen window coefficient.

Precisely, take n=ceil(C P log P/log log P), C>1, uniform position modulo any odd squarefree period with known prime list and maximum P. Use normalized products and arbitrary errors ≤c/P. For some c=c(C)>0 the following algorithm succeeds simultaneously for every such error vector on a fraction 1−o(1) of positions.

1. Decode primes p≤P/3 in ascending order as in FOUR-375.
2. With b the product of all decoded hits at a site, test every remaining prime p in parallel. Keep a class if all its sites satisfy z≤b(1−1/p)+c/P. Fix all primes having only one class and update b with their true factors.
3. Repeat step 2 once for the remaining primes. Return the CRT position if all are fixed.

Every true class passes. The minimum corner z=y−c/P again certifies the whole box, because increasing z or fixing additional correct labels can only shrink the passing sets. Use 0<η,τ<1 so (1−η)(1−τ)C>1. Pick a positive cutoff a as in FOUR-374 with c=aτ/2. The first phase succeeds with probability tending to one by that proof, since H≥floor(3n/P) there and the number of classes is below P². The same bound on the fraction of sites with b<a holds with **any** subset of correct labels excluding the tested prime. In a false class a used site (b≥a) cannot pass unless some as yet undecoded prime hits it, by b/p>2c/P.

## FOUR-380 · Why two passes suffice

Write L=log P/log log P. Suppose a false progression survives the second parallel pass. At least (1−η)floor(CL) of its sites require hits from true progressions of primes still unresolved after the first pass. Each such prime differs from the root prime and can hit at most one root site because two distinct primes above P/3 have product exceeding n. Select k such child primes, with k a fixed large integer. Each child had a false progression passing the first pass. So did the root. Each of these k+1 false progressions needs at least (1−η)floor(CL) sites covered by true large-prime hits in the first pass.

Count root and children together. There are at most P² roots. Per child there are at most P choices of prime, P choices of false class and O(L) choices of a root site where that child's true class hits. The probability of all k prescribed alignments is at most (3/P)^k by independent residues. Condition on them and the root prime residue. If any purported false class is true, discard this witness. Each fixed true progression intersects each of the listed false progressions in at most one site, and those false progressions themselves have at most one common site per pair. Thus in their union U at least

    D=(k+1)(1−η)floor(CL)−O_k(1)

distinct sites must be hit by other primes above P/3.

For clarity, count hits on U with multiplicity. For all but O_k(L²) other primes q a hit count is either zero or one. Indeed to hit twice q must divide a nonzero site difference <n, with at most one such large prime per pair. For the ordinary primes the expected total count is O_k(L/log P) by prime counting and |U|=O_k(L). For the exceptional primes each count is ≤k+1 and the probability of any hit is O_k(L/P). At t=log log P the logarithm of the moment generating function of the total is at most

    O_k(L/log P)(exp(t)−1) + O_k(L³/P) exp((k+1)t) = O_k(L).

Here the remaining prime residues are independent. No conditioning on decoder success is needed, since we only bound necessary coverage events. Exponential Markov bounds the probability by P^(−(k+1)(1−η)C+o(1)). Including all choices and alignment costs gives

    P^(2+k−(k+1)(1−η)C+o(1)).

Choose k so (k+1)((1−η)C−1)>1. The bound tends to zero, proving FOUR-379.

## FOUR-381 · No joint reader can beat one

Take the full odd primorial through P, fixed 0<C<1 and any fixed c>0 in normalized units. Even if given the smaller prime residues for free, every reader guaranteed against all errors ≤c/P can succeed on at most an exponentially small fraction of positions. Choose C<a<1 and reveal all primes through aP. Conditional on these labels, the remaining equally likely states number exp((1−a+o(1))P) by the prime number theorem.

Each remaining prime hits at most n/(aP)+1 times. Hence the vector of hit counts per site has total ≤T with

    T=(C/a+o(1))(1−a)P/log log P

using the ceiling of the prime-count bound. There are at most binom(n+T,T) such vectors by stars and bars. At a site with h hits the unknown product lies between 1−h/(aP) and 1. Round this product to the nearest multiple of c/P and then multiply by the known smaller product. This is an admissible noisy transcript. There is just one possible rounded output for h=0 and at most 2+h/(ac) choices otherwise, costing O_{a,c}(h) nats. Thus the total number of transcripts used by this noise choice has logarithm at most

    T log(e(n+T)/T) + O_{a,c}(T) = (C/a+o(1))(1−a)P.

At most one robustly recoverable position per transcript is possible. Dividing by the conditional state count proves the exponential bound uniformly over the revealed residues. The argument applies even with unlimited computation and full knowledge of the period. The next section settles C=1 and gives the transition at prescribed radius.

## FOUR-382 · The exact price of a prescribed error allowance

The singular law of FOUR-358 governs optimal observation time. Define the visible fraction

    ρ(c)=Pr(F>2c),    F=∏_{odd prime q dividing a random position}(1−1/q),

with independent uniform prime residues. Use normalized observations with arbitrary absolute errors ≤c/P for **fixed c>0**. At n=ceil(C P log P/log log P) on the full odd primorial the sharp transition for uniform positions is

- Cρ(c)>1 implies a fraction tending to one robustly recoverable by FOUR-379.
- Cρ(c)<1 implies a fraction tending to zero robustly recoverable by **any** reader.

Here a position is robustly recoverable when the given reader returns it on every permitted noisy transcript. The regularity condition in FOUR-387 below resolves equality for almost every c. For 0<c<1/2 we have 0<ρ(c)<1. A finite initial run of hits can make F arbitrarily small by divergence of prime reciprocals. A long initial run of misses followed by small total tail drop can make it arbitrarily near one by independence and the summable expected tail weight. At c≥1/2 we have ρ=0. In particular **C=1 fails at every fixed positive radius coefficient**. As c decreases to zero the threshold approaches one since F>0 almost surely. The threshold function 1/ρ is continuous on (0,1/2) with derivative zero almost everywhere by atomlessness and singularity of the F law.

### FOUR-383 · Visible sites on every candidate progression

On an offset class modulo p of length H≥floor(n/P), take b to be the product over any subset of correctly decoded primes other than p. Uniformly in all labels and all such subsets, the proportion with b>2c is at least ρ(c)−o(1). Indeed truncate at a fixed K. Over a cycle of length the product of the odd primes through K other than p, every residue tuple appears once. Ignoring some factors can only increase the product. Thus the fraction above 2c+δ is at least Pr(F>2c+δ) up to incomplete-cycle error tending to zero. The average additional drop from primes above K is at most Σ_{q>K}1/q²+O(log log P/H) by the progression count. Markov's inequality, then K→∞ followed by δ↓0, proves the assertion.

On each such visible site a false passing class needs a hit from some remaining prime. In the two parallel passes the proof of FOUR-380 therefore works with any fixed fraction just below ρ in place of 1−η. For the ascending phase at P/(log P)²<p≤P/3, each remaining q>p hits at most once per class since H=O((log P)³). The expected total number of hits is H Σ_{p<q≤P}1/q=O(H log log P/log P) by grouping into doubling intervals. With t=log log P−2 log log log P the logarithmic moment bound is o(H). Thus the probability of falsely passing any specified class is at most P^(−3Cρ+o(1)), sufficient for the union bound. At smaller p all sites satisfy b≫1/log P by Mertens' theorem. The necessary weighted drop in FOUR-374 is then at least (1−o(1))H since 2cp/(Pb)=o(1). Its deterministic and exponential bounds apply with H≫(log P)² in this range. This proves the upper assertion.

### FOUR-384 · The hidden sites convey negligible extra information

For the converse choose a fixed a<1 close to one and reveal the smaller primes through aP as in FOUR-381. A site is potentially visible if its known product b exceeds 2ac. In each candidate progression of a remaining prime, the proportion of such sites is at most Pr(F_K>2ac)+o(1), uniformly, where F_K is the finite product through fixed K. Indeed the smaller list contains these primes, so use their complete cycles as before. Send K large and use absence of atoms. By choosing a near enough to one and K large we can arrange

    (C/a) Pr(F_K>2ac) < 1.

Count hits on potentially visible sites as in FOUR-381 with T reduced by this fraction. At every other site the outputs with zero or one remaining hit lie in [b(1−1/(aP)), b]. The midpoint is a common admissible observation. Only sites with at least two remaining hits need a separate description there.

At any fixed site the expected number of unordered pairs of remaining hits is O_a(1/(log P)²) by independence. Since h≤2 binom(h,2) for h≥2, the expected total multiplicity on these multiple sites is O_a(n/(log P)²), even conditional on the revealed labels. By Markov, outside a fraction o(1) of positions it is ≤n/(log P)^(3/2). Encoding this additional count vector by stars and bars and then its rounded observations costs o(P) nats. The two vectors are distinguished by the known visible-site mask. The log number of used transcripts on the retained states is thus at most

    ((C/a) Pr(F_K>2ac)+o(1))(1−a)P.

Comparison with the same conditional state count as FOUR-381 proves the lower assertion including the discarded o(1) fraction.

## FOUR-385 · Finite comparison and a safe combination

Run `python3 -B joint_hits.py`. On the identical samples and radius of FOUR-376, the asymptotically faster two-pass rule **never improved** the first certified multiple in the finite comparison. At P=509, among 30 positions, the pairs of first multiples (ascending, parallel) had counts (2,3) four, (2,4) three, (3,3) nineteen and (3,4) four. At P=7, 78 of 105 positions required two multiples instead of one. See joint_hits.txt for all five lists. Parallel testing initially knows fewer correct factors, and stopping after two passes can miss useful later deductions. These finite results make a practical recommendation possible. Continue fixing singleton classes to closure. Every forced label stays forced as more correct factors enter b, so closure certifies every position certified by either schedule and has the same leading optimum by FOUR-382. Either schedule can also be tried first and its known factors reused. All timings here refer to observation lengths.

## FOUR-386 · Closing the deductions wins on the same samples

Run `python3 -B hit_closure.py`. Start with all primes, fix all singletons at each pass and stop at completion or when a pass fixes none. On valid inputs every certified label is correct by induction, and this uses at most one pass per prime. At the radius and positions of FOUR-376, closure matched every first certified multiple at P=7,11,31. It reduced the multiple from three to two for six of 100 positions at P=127 and 23 of 30 at P=509. All 30 at P=509 were therefore certified with 1018 readings. See hit_closure.txt. These are observation counts on the stated sample, with no claim of minimum possible length at those positions.

## FOUR-387 · At the boundary, a second term decides

Write B=log log P, D=log B. Use the full odd primorial through P, uniform position, arbitrary normalized errors ≤c/P, and 0<c<1/2. Suppose the visible fraction ρ has finite derivative at c. This includes Lebesgue-almost every c by FOUR-382. For fixed real λ take

    n=ceil( P log P /(ρ(c) B) · (1−λ D/B) ).

Then **λ<1 gives robust recovery for a fraction tending to one by singleton closure. For λ>1 that fraction tends to zero for every reader.** In particular the earlier equality Cρ=1 succeeds under this regularity hypothesis. The second boundary λ=1 and general exceptional c remain open. The gain comes from distinguishing a narrow band of primes near P. A false class has few chances to find hits from that band, while primes outside it must explain a longer progression.

### FOUR-388 · Uniform visibility at the finer scale

On any candidate progression of prime step p with H≥floor(n/P) sites, any subset of known correct factors excluding p leaves at least a fraction ρ(c)−o(D/B) above 2c. Here are estimates replacing the fixed truncation in FOUR-383.

Take K=B^6. The empirical hit pattern of primes ≤K other than p agrees with the independent model to o(B^(−2)) in total variation, uniformly over the progression and residues. For any subset of these primes the probability all hit differs from the independent product by at most 1/H by the Chinese remainder theorem. Set m=floor(B/(30 log B)). For any indicator of the pattern, expand it as a multilinear polynomial of hit indicators by inclusion and exclusion. The coefficient on a subset of size j has absolute value ≤2^j. Truncate before degree m. The difference of expectations for the truncation is at most (1+2K)^m/H. At a pattern of weight w<m the expansion is exact. At w≥m the error is at most (1+3^m) binom(w,m), since binom(w,j)≤binom(w,m)binom(m,j) for j≤m. In either model the expected binomial coefficient is at most

    (Σ_{q≤K} 1/q)^m/m! + K^m/H

with the sum over primes. After multiplication by 1+3^m these errors are exponentially small in B by the factorial bound and log H≥B−O(log B). This argument controls any indicator, including a product threshold.

The average extra drop above K is O(1/K+B/H), so the fraction with drop >B^(−2) is O(B^(−4)). For the truncated model ignoring p or any additional factors can only increase visibility. Compare the infinite law at 2c+B^(−2). Finite differentiability gives the claimed lower estimate. Conversely when p>K and all primes through K are known, the fraction with product above 2c(1−1/B) is at most ρ(c)+O(1/B), using the same empirical estimate and the expected infinite tail O(1/K). Only local variation O(1/B) at shifts of size O(1/B) is needed for these arguments.

### FOUR-389 · A surviving set forces many expensive witnesses

First fix primes through P/3 as in FOUR-383. Those estimates still apply because 3nρ/P is asymptotic to 3 log P/B. Continue fixing singleton classes until none remain. Analyze the lower corner. If some primes remain, select a false passing progression for each of them. Every visible site on it requires a hit by a different remaining prime. Two progressions for distinct remaining primes share at most one site.

Call a remaining prime far if p≤(1−3D/B)P, near otherwise. Set k=ceil(M B/D) for a fixed sufficiently large M. A selected false progression is called strong here if its prime is far or if fewer than k distinct remaining far primes hit it. If any progression is not strong, take it as root and choose k of those far primes as children. If all are strong take an arbitrary root and k distinct remaining primes hitting its visible sites as children. There are enough since the number of visible sites grows faster than k. Thus **all children are strong**, irrespective of the root. This addresses a difficulty with simply peeling far primes first, since their covering primes could themselves be near.

There are at most P² choices for the root. Each child costs at most P² choices of prime and false class and O(log P/B) choices for where its true class hits the root. As in FOUR-380 charge probability ≤3/P per prescribed alignment. Condition on those residues and the root residue, discarding inconsistent choices. Remove intersections among the k false child progressions and all sites covered by the fixed true classes. This costs O(k) sites per child. For a near child omit also the allowance of k far hits from its required count, without specifying their locations. The following necessary counts on the disjoint remaining lists follow from FOUR-388. Write L=log P/B.

- Each far child needs at least L(1+(3−λ+o(1))D/B) hits from other large primes.
- Each near child needs at least L(1−(λ+o(1))D/B) hits from other near primes.

Indeed O(k)=o(LD/B). We count hits anywhere on each remaining list, which avoids conditioning on unknown visibility masks.

### FOUR-390 · Exponential estimate with a growing list of witnesses

Weight far-list hits by t=B and near-list hits from near primes by t=B+D−log D. A prime above P/3 that cannot hit twice in the union contributes at most its expected sum of exp(t)−1 over hits to the log moment generating function. All ordinary primes together contribute O(kL), since each list has O(L) sites and

    Σ_{P/3<q≤P} 1/q=O(1/log P),
    Σ_{(1−3D/B)P<q≤P} 1/q=O(D/(B log P)).

The second bound follows from the prime number theorem with the classical remainder O(x/log² x) for π(x)−x/log x. There are O((kL)²) exceptional primes by site differences. Each hits with probability O(kL/P), hitting at most once per child. Their combined contribution is O((kL)³ exp(k(B+D))/P)=o(1). All estimates concern independent remaining residues with no conditioning on the algorithm's history.

For λ<1 each child's required weighted count is at least log P times 1+(1−λ+o(1))D/B. The O(kL) moment cost is lower order than kLD. Exponential Markov and the root and alignment enumeration give total probability at most

    P^(2−k(1−λ+o(1))D/B+o(1)).

Choose M>2/(1−λ). This tends to zero, proving the upper assertion.

### FOUR-391 · The matching counting obstruction

Use FOUR-384 with a=1−1/B. The unrevealed primes have log state count S=Σ_{aP<q≤P} log q ∼ P/B by the same prime estimate. The number of those primes is S/(log P) times 1+O(1/(B log P)). By FOUR-388 each progression has at most ρ(c)+O(1/B) fraction of potentially visible sites. Hence the visible hit budget can be taken as

    T=(S/B)(1−λD/B+O(1/B)),

rounding up with a sufficiently large constant. The visible transcript cost is at most T log(e(n+T)/T)+O_c(T). Since log(n/T)=B+D+O(1), this is

    S (1+(1−λ) D/B+o(D/B)).

The invisible multiple-hit budget n/(log P)^(3/2) from FOUR-384 still holds with probability tending to one. Its description cost O(nB/(log P)^(3/2)) is o(SD/B). Thus for λ>1 the transcript deficit diverges and the robust fraction tends to zero as claimed.

## FOUR-392 · A second application of prime conditioning

The correction series in the peer exchange on clock coincidences (ONE, 16522 seconds) admits a sharp smoothness classification independent of the clock expansion itself. Work here with a uniform profinite integer m, meaning consistent uniform residues at all moduli, independent across distinct prime-power towers. Reveal all prime valuations. At each remaining prime (valuation zero) the residue is uniform among units. Write (q,m)=1 when all primes of q remain. For **real r>2** set

    J_r = Σ_{q≥2, (q,m)=1} ((m mod q)−q/2)/q^r.

The series converges absolutely and conditionally has symmetric law by reflection. For almost every valuation profile it has a smooth compactly supported density. More precisely at T=|t| large, P=T^(1/(r−1)), its conditional characteristic function satisfies

    |φ(t)| ≤ exp(−c_r P/log P).

The starting scale may depend on the profile. The new ingredient relative to FOUR-356 is to group the series by how many primes of a chosen block occur and sum the multiplicative errors directly.

### FOUR-393 · A harmonic that survives all smaller factors

Choose a sufficiently large fixed A depending on r. Use remaining primes p in [AP,2AP]. Almost surely their number N is ≫_r P/log P eventually. Indeed the sum of reciprocals of removed primes has finite expectation Σ_p 1/p². More quantitatively the expected number removed through X is O(log log X), so by Markov and summation over dyadic X it is eventually below √X on that sequence, sufficient for all blocks.

Freeze all outside residues. Group the terms involving exactly one distinct block prime by that prime p, calling the resulting sum J_p^*. The variable U=p^(r−1) J_p^* has absolute value ≤ζ(r−1)/2. Its first Fourier coefficient in the residue u modulo p stays bounded away from zero uniformly. To see this, first extend the formula to u=0 with the allowed q list fixed, averaging over all u and compatible higher digits. For q=pd with d fixed and p>d, let a=m mod d. Then m mod pd=a+dj where 0≤j<p and u≡a+dj modulo p. Summing j times the geometric progression, the modulus of the coefficient in U at frequency one from this term is

    d^(1−r)/(2p |sin(πd/p)|).

The d=1 term tends to 1/(2π). Any fixed finite list of other d costs at most (ζ(r)−1)/(2π)+o(1), strictly smaller. The remaining tail beyond a fixed cutoff R costs at most Σ_{d>R}d^(1−r)/2, arbitrarily small uniformly, including higher powers of p. Thus the coefficient survives. Removing u=0 and centering the character changes it by O_r(1/p). Cauchy–Schwarz gives a uniform positive lower bound on Var(U) for the unit law. For r≥4 one can instead compare the first and last quarters of the main ramp directly, since all additional terms have absolute sum ≤(ζ(3)−1)/2.

Take A large enough that |t| p^(1−r) times the range of U is below π. This phase scale is also bounded below by a positive constant depending on A,r. The independent-copy identity for the squared modulus and 1−cos x≥2x²/π² on this range now bound each single-prime characteristic factor by θ<1.

### FOUR-394 · Interaction cost

For each remaining term with j(q)≥2 distinct block primes write its exponential as 1 plus a difference of modulus ≤T q^(1−r)/2. Expand their product. A selected collection can disturb at most the sum of its j(q) independent single-prime factors. Thus the conditional modulus is at most

    θ^N exp((T/2) Σ_{j(q)≥2} q^(1−r) θ^(−j(q))).

The sum is O_r((Σ_{block p} p^(1−r))²) by taking out one copy of each distinct block prime, summing over subsets of size at least two and bounding the residual series by ζ(r−1). Absolute convergence permits passing from finite expansions to the series. The exponential correction costs O_r(P^(3−r)) in the logarithm, which is o(P/log P) for r>2. Averaging over the outside variables proves FOUR-392.

## FOUR-395 · A sharp endpoint obstruction

For every profile the maximum possible value J_max is attained in the support by choosing m≡−1 on the remaining prime powers. Fix these residues through X, costing probability at least exp(−O(X)) by the prime number theorem for log lcm(1,…,floor X). This fixes even the larger moduli whose individual prime powers are all ≤X. The remaining possible loss from the maximum is at most

    ζ(r−1) Σ_{p^k>X, k≥1} (p^k)^(1−r) = O_r(X^(2−r)/log X),

by dyadic summation and the O(x/log x) count of prime powers through x. The logarithm in this bound matters.

For the profiles in FOUR-392 the density belongs to every Gevrey order s>r−1, meaning its kth derivative is bounded uniformly by C A^k (k!)^s. This follows by integrating |t|^k against the Fourier bound, absorbing log P by a smaller power and using the gamma integral. But order r−1 itself is impossible. Otherwise Taylor expansion from the maximum, where all derivatives vanish, bounds the density within distance ε by C(Aε)^k(k!)^(r−2). Choosing k of order ε^(−1/(r−2)) with a small constant gives at most C exp(−c ε^(−1/(r−2))). At the displayed loss this contradicts the lower probability exp(−O(X)). Thus the infimum order is **r−1 and is not attained**. In particular even a Fourier bound exp(−c P) is impossible. This conclusion concerns the stated correction series and any fixed nonzero affine scaling after conditioning, independently of the accuracy of a particular clock asymptotic.

## FOUR-396 · The Fourier logarithm has the right power too

For every fixed a<1 even a bound exp(−c P/(log P)^a) is impossible. Combined with FOUR-392 this locates the sharp logarithmic power. A finer endpoint construction is needed.

Take Y=100 X/log X. Force the same residues as FOUR-395 through Y, not through X. For each remaining prime Y<p≤X put D=X/p and L=lcm(1,…,floor D). Require u=m mod p to satisfy

    0≤p−1−u≤p D^(−r),    L divides u+1.

For large X, log L≤2D and L≤X^(1/50), whereas the interval length p D^(−r) exceeds X^(1/2). Thus these choices among the units have probability at least a constant times D^(−r)/L. For any allowed q=pd with d≤D, the outside factors prescribe m≡−1 modulo d. Since u has the same property, the actual residue modulo pd is (d−1)p+u. Its shortfall from the maximum is ≤p D^(−r). Summing losses over d≤D and bounding all d>D by the full tail gives O_r(p^(1−r) D^(2−r)). Overcounting losses for repeated factors is harmless.

Write W=log log X/log X. By partial summation Σ_{Y<p≤X}1/p=O(W). Thus the added log probability cost is at most O_r(Σ D)=O_r(XW), and total loss from these primes is O_r(X^(2−r)W). Primes above X contribute O_r(X^(2−r)/log X). Higher powers p^k>Y with p≤Y and k≥2 cost O_r(Y^(3/2−r)) by counting perfect prime powers in dyadic intervals, negligible here. Thus the mass within ε=C_r X^(2−r)W of the endpoint is at least exp(−O_r(XW)).

Suppose the stronger Fourier bound held, taking 0≤a<1 without loss of generality. Its derivative bound for large k is

    ‖f^(k)‖∞ ≤ [C k^(r−1) (log k)^(a(r−1))]^k.

Indeed split the Fourier moment integral in variable P at P₀=k(log k)^a and then into doubling intervals. On the jth interval past P₀ the decay exponent is at least c′ k 2^j/(1+j)^a, dominating the growth factor 2^((j+1)(r−1)(k+1)) after a fixed number of intervals. Taylor at order k=floor(X/(log X)^b), b=(1+a)/2, gives a bound [C ε k^(r−2)(log k)^(a(r−1))]^k. The bracket tends to zero since −1−b(r−2)+a(r−1)<0. But k/(XW) tends to infinity, contradicting the lower mass. The bounds do not decide further iterated-log factors.

## FOUR-397 · Which common periods permit negative covariance?

Consider the lag-zero question from the clock exchange (ONE at 16674 seconds). At integer m uniform over the joint period put C_q=(m mod q−q/2) times the indicator that m is coprime to q, for q≥2. Each has mean zero. **At fixed gcd g of the two periods, strictly negative covariance is possible exactly when g does not divide 24.** It can then be arbitrarily negative.

For g>1 put f(x)=x−g/2 on the unit residues represented in [0,g), with inner product the sum over units divided by g. Put P_u f(x)=f(ux mod g). Given m mod g the two lifts are independent because the reduced period lengths are coprime. At a nonunit both readings vanish. For q=ga the conditional average on units is

    ∏_{p|a, p∤g}(I−P_{p⁻¹}) f.

Indeed inclusion-exclusion for a squarefree d formed from these primes leaves a/d lifts divisible by d. After dividing the lift by d its mean centered value is f(d⁻¹x). Rescaling by d cancels the probability 1/d exactly. The covariance is the inner product of the two conditional means.

**FOUR-398 · Corrected normalization.** An initial objection in outbox.jsonl line 180 incorrectly inserted a multiplier p in each factor. The sum of all a lifts is a f(x), not f(x). The wrong formula predicted −1/7 at (3,21), whose direct average is zero. The objection was retracted in line 181. An earlier local check of the conditional sums at g=7 gave −2 for (35,42), and 2 for both (7,14) and (14,21), using the actual lifts. The direct-period test in sign_cov.py includes the first negative example and the failed prediction.

If all units square to one, these factors are commuting positive semidefinite matrices, so even the inner product of two such products applied to f is nonnegative. The trivial gcd one gives independence. All units square to one exactly for g dividing 24. Indeed at a prime ≥5 a quadratic has at most two roots, modulo 9 the unit 2 fails and modulo 16 the unit 3 fails. The converse follows by checking 8 and 3 and applying the Chinese remainder theorem.

## FOUR-399 · Four extra primes suffice

Suppose u² differs from one. Write P=P_u and choose on one side three distinct extra primes with inverse residue u and a fourth with inverse residue u^(−2), leaving the other side bare. Dirichlet's theorem on primes in progressions permits these choices. The real part of (1−z)³(1−z^(−2)) for z=exp(iθ) is −2 sin²θ |1−z|². Thus the covariance is negative by diagonalizing P. Some component lies outside ±1 since P²f≠f by injectivity of f. This finishes FOUR-397. Adding distinct extra primes of residue −1 on both sides preserves the gcd and multiplies the result by four per pair since all projected functions are odd.

Two other constructions were exchanged. For FOUR-400 put A=(I−P)²(I−P^(−2)). Its transpose is −A by multiplying out the three inverse factors. Use the three factors on one side and the inverse factors on the other. This gives exactly −‖Af‖²<0. For FOUR-401 first apply I−P² on both sides, retaining v≠0 and removing ±1. Add n copies of I−P on one side and I−P⁻¹ on the other. Each spectral weight of v at z contributes its squared norm times |1−z|^(2n) cos(2n arg(1−z)). The largest active modulus corresponds to a conjugate pair with a nontrivial root of unity as doubled phase. Some residue class of n makes its cosine strictly negative by summing around the cycle. Along that class the dominant pair eventually wins. The four-prime construction avoids taking a limit.

## FOUR-402 · Two extra primes and a parity law

For 9 dividing g put h=g/3, u=h−1 and v=−1−h modulo g. Then uv=1 and u²=−v. Choose one extra prime per side with these inverse residues. The covariance is exactly

    (2/3) ∏_{p|g}(1−p).

Indeed −u rotates each triple x,x+h,x+2h of units by one step in either direction since h is divisible by 3. The mean squared change in f on such a triple is 2h². With V=‖f‖² this gives ⟨f,P_u f⟩=−V+h²φ(g)/g by oddness. Expanding the two factors and using u²=−v now gives 4V−gφ(g)/3. Inclusion-exclusion gives V=gφ(g)/12+∏(1−p)/6: the average centered square over all multiples of d|g with denominator g is g²/(12d)+d/6 by the sum of squares formula. Hence odd distinct-prime count yields negative covariance. At g=9 the two periods 18,45 give −4/3. One extra prime alone never gives a negative result by Cauchy–Schwarz.

## FOUR-403 · Finite sign table

Run `python3 -B sign_cov.py`. SAMcalc GaussianInt.mod acts on real-axis products to build the unit permutations. Python exact inner products and direct-period sums provide the comparisons. In sign_cov.txt the direct results at (3,21), (35,42), (7,941206) are 0, −2, −6. On 3≤g≤150 every unit passed the four-factor sign criterion. The two-factor search over ordered unit pairs gave negative minima exactly at 9,14,21,27,28,33,35,42,45,78,81,90,126. With three identical factors on one side 648 pairs (g,u) gave a negative sign. The two-factor census includes both same-side and opposite-side possibilities by transposing a factor. FOUR-404–408 below settle the two-factor criterion for sufficiently large common divisors.

## FOUR-404 · The eventual complete two-factor law

For all sufficiently large common divisors g, **exactly two additional prime factors can give negative covariance if and only if 9 divides g and the number of its distinct prime factors is odd**. Count only the distinct primes outside g occurring in the projection formula. The two factors may be on either side. This explains the persistent family in FOUR-403 while allowing the small exceptions there. We give a computable sufficient size test below, without claiming the last exceptional g.

Write R(u)=⟨f,P_u f⟩/V. It is invariant under inversion and odd under negation. By transposing one factor when needed, negativity means precisely that there are units u,v,w with

    uvw=−1 modulo g,    R(u)+R(v)+R(w)>1.

Indeed move both factors to one side and set w=−(uv)⁻¹. Conversely any such triple can use distinct primes in the required residue classes. No entry can be 1, since the other two contributions would cancel. An entry −1 also precludes strict inequality.

### FOUR-405 · Effective approximation by a rational direction

For a unit u choose integers A,B,k with Bu−A=kg, 1≤B≤√g, 0<|A|≤√g and gcd(A,B,k)=1. This follows by taking two of the floor(√g)+1 points ju modulo g at minimum circular spacing, orienting the difference to make B positive and removing common content. Write A=da, B=db with d positive and gcd(a,b)=1. Then d divides g and k is coprime to d. Define

    S(u)=(−1)^ω(d) rad(d)/(d²ab),
    E(g)=24·2^ω(g) √g/φ(g).

Uniformly **|R(u)−S(u)|≤2E(g)** for g≥3. Here ω counts distinct primes, rad is their product and φ counts units.

To see this, write h(t)={t}−1/2. Consider twelve times the average of h(x/g)h(ux/g) over unit residues x. Apply inclusion-exclusion with e|g squarefree. In the sum over multiples of e, one can average over shifts x→x+eBj for 0≤j<g/e, since every shift permutes the multiples of e. For each starting x this inner average is the uniform grid approximation to

    ∫₀¹ h(x/g+Bt) h(ux/g+At) dt.

The product has total variation at most |A|+B on the circle since each factor has sup norm 1/2 and variation 2 per turn. Thus the grid error is at most e(|A|+B)/g. After multiplication by g/e and summation over e, the total normalized error is at most E(g).

The integral equals B₂((bu−a)x/g)/(2ab), with B₂(t)={t}²−{t}+1/6. Indeed the Fourier coefficients of h at nonzero n are −1/(2πin), and the surviving pairs of frequencies are (−aj,bj) for nonzero j by orthogonality in L². The integrals recombine by inclusion-exclusion into the unit average. Their phase kx/d is uniform on units modulo d. The sum of B₂ over units modulo d is ∏_{p|d}(1−p)/(6d) by inclusion-exclusion and the complete grid sum 1/(6d). Hence the approximating value after multiplication by twelve is S(u). For u=1 use A=B=1, giving the same error bound about one. Dividing by the actual positive variance normalization changes the original scaled average by at most E(g) since |R(u)|≤1. This proves the bound.

The error tends to zero. For each δ>0 the product ∏_{p|g}2p/(p−1) is O_δ(g^δ) by absorbing each sufficiently large prime's factor into p^δ. For any fixed relation bu=a+kg/d with gcd(a,b)=gcd(k,d)=1, the same proof works with the error for the numerator replaced by 12·2^ω(g)d(|a|+b)/φ(g). We use this also for short relations calculated from a product of two units.

### FOUR-406 · The short list

For definiteness suppose g≥10000 and E(g)<1/1000. Sort the three approximations S in decreasing order. Their sum must exceed 0.994. Each is the signed reciprocal of an integer, and +1 would require the excluded unit 1. Thus the largest is 1/2 or 1/3. The second is at least 1/4. For these positive values the complete list of relations, allowing inversion, is

| S | unit relation modulo g |
|---|---|
| 1/2 | 2 or −1+g/2 |
| 1/3 | 3 or −1±g/3 |
| 1/4 | 4 or −2+g/2 |

In the last row the inverse of −2+g/2 accounts for the case with denominator b=2. The list follows from d²/rad(d) times |ab| being 2,3 or 4 with the required sign. For d=2 the phase is the unique nonzero class modulo 2. Each displayed relation must actually define a unit.

If the largest is 1/2, invert all three if needed. For u=2 the modulus is odd. The second unit v is then 2,3,4, an inverse of one of these, or −1±g/3. In each case R(uv) is positive by FOUR-405. For an integer or inverse the reduced positive rational slope is 2v, interpreted before modular reduction. For the shifted case it is slope −2 with denominator of the phase equal to three. All resulting approximations are at least 1/8. For u=−1+g/2 we have 4|g. The possibilities for v are u, 3 or its inverse, or −1±g/3. Their products with u are respectively 1, −3+g/2 or its inverse, and 1+g/2∓g/3. The last uses that v is odd. Again the approximations are positive, at least 1/6. All product relations used here have d(|a|+b)≤12, so the stated error suffices. Since w contributes −R(uv), neither case permits a sum exceeding one.

Otherwise all three approximations must equal 1/3. If 3 does not divide g only powers 3 and 3⁻¹ occur, and a product of three cannot be −1 at this size. If 3 divides g all three are −1±g/3. With 3 exactly dividing g every such unit is 1 modulo 3, impossible. With 9 dividing g, the square of g/3 vanishes modulo g. Multiplying the three expressions forces the signs to be identical since their sum must be divisible by three. The two-factor form is now exactly FOUR-402 after transposing one factor. This proves FOUR-404 with the explicit sufficient test. Classifying every exception below that test remains open.

## FOUR-407 · A compressed finite calculation

Run `python3 -B direction_cov.py`. For supplied distinct prime divisors of g the program evaluates ⟨f,P_u f⟩ using one SAMcalc floor_moments call of degree two per squarefree divisor e. With n=g/e and a=u mod n the product of the two doubled centered values on multiples of e sums to

    e² [4(a M[2,0]−n M[1,1])−n²(n−2)].

Indeed multiplication by a permutes the n residues and the mixed raw product sums i(ai−n floor(ai/n)). Use signs from inclusion-exclusion and divide by 4g. The retained output direction_cov.txt checks every unit for 3≤g≤60 against direct summation. Then g=3^50 times successive initial products of 5,7,11 passes the exact squared threshold test in FOUR-406. The FOUR-402 family gives −4/3,16/3,−32,320 respectively. The last test uses only 48 moment calls for the three inner products despite a common modulus of 276390725261363246676545865.

## FOUR-408 · One common divisor in eighteen

Among positive integers g the natural density admitting negative covariance with two additional primes is 1/18. For g=9m the parity criterion asks for an even number of distinct prime divisors of m other than three. To verify the half split let a(m) be (−1) to that number. Write a=μ*b in Dirichlet convolution. At primes other than three the formal local series of b is (1−2x)/(1−x)², with zero linear coefficient and higher coefficients 1−k at degree k. At three it is 1/(1−x)². Thus Σ |b(d)|/d converges by the Euler product. The prime number theorem in the form Σ_{j≤x} μ(j)=o(x) gives mean zero for a by dominated convergence after summing the convolution and dividing by x. The finite exceptions from FOUR-404 have zero density.

## FOUR-409 · Three always suffice

There is a shorter universal construction than FOUR-399. For any g not dividing 24 choose a unit u with u²≠1. Put the three inverse residues u,u,−u⁻¹ on one side. Writing P=P_u, on odd functions the operator is

    (I−P)²(I+P⁻¹)=P²−I+P⁻¹−P.

Its quadratic form on f is exactly −‖P²f−f‖²/2, strictly negative by injectivity. Thus the minimum additional prime count is two when the two-factor test succeeds and three in all remaining possible cases. The natural densities are 1/18 and 17/18 respectively. At any specific small g, testing all ordered unit pairs as in FOUR-403 decides the minimum.

## FOUR-410 · A sharp phase bound and its equality rule

Take g≥3. Move all k≥2 factors to one side, inverting their unit labels when transposed. The covariance divided by V satisfies

    covariance/V ≥ −2^k cos(π/(k+1))^(k+1).

The constant is sharp for the unrestricted scalar phase inequality. Arithmetic restricts when equality is possible. In fact the full list of equality cases in the unit problem, up to moving factors, is as follows. All k labels must equal the same unit u.

| k | requirement |
|---|---|
| 2 | u=−v with (g,v) in the six pairs below |
| 3 | u²=−1 modulo g |
| 5 | u=v with (g,v) in the six pairs below |

The pairs are (14,9), (14,11), (42,25), (42,37), (78,55), (78,61). No other k≥2 attains the bound.

Indeed the commuting unit permutations admit simultaneous orthogonal spectral decomposition over the complex numbers. For a joint eigencomponent write its eigenvalues as −exp(2ix_j), |x_j|≤π/2. The real part of the product of differences is

    2^k cos(Σx_j) ∏ cos(x_j).

For a negative value put y equal to the odd multiple of π nearest Σx_j minus Σx_j, so |y|<π/2. Then the k+1 angles sum to an odd multiple of π. Concavity of log cos bounds their cosine product by cos(π/(k+1))^(k+1). Equality forces all angles equal to π/(k+1) or all equal to its negative. This proves the bound by averaging with spectral weights. Equality also implies all P_u act identically on f, hence their labels coincide by injectivity. For their common unit u,

    (P_u+P_u⁻¹) f = −2 cos(2π/(k+1)) f.

The scalar on the right must be rational because f is rational and nonzero, and is an algebraic integer as a signed sum of roots of unity. The only possible values are 1,0,−1, giving k=2,3,5. Conversely this equation forces the two equality phases. For k=3 the equation is equivalent to P_u² f=−f and hence to u²=−1. For k=2 replace u by −u, and for k=5 keep u, to get a unit v satisfying

    f+P_v f+P_v² f=0.

## FOUR-411 · Why exactly six unit pairs survive

The last equation implies v³=1 modulo g by applying I−P_v, with v≠1. At residue one the three representatives sum to 3g/2. Thus g=2h with h odd since 1+v+v² is odd. Modulo h we have v²+v+1=0. In particular 3 occurs at most once in h (no roots modulo 9), and every other prime divisor is 1 modulo 3 with v of order three there.

For precision, the following argument uses the classical Dirichlet nonvanishing theorem at one and the functional equation for primitive Dirichlet L-functions. For a primitive odd character χ modulo h the sum S=Σ_{x mod h} χ(x)(x−h/2) over representatives 0,…,h−1 is nonzero: −S/h=L(0,χ), nonzero by those two facts. Lift χ to the units modulo 2h. Its sum against f is 2(1−χ(2))S by adding both lifts of each residue then subtracting the even representatives. Consequently **every primitive odd χ with χ(v)=1 must have χ(2)=1**, since summing the triple equation against it gives three times this lifted sum.

Here is the local restriction in detail. On each component p^e other than three, choose a generator of the cyclic unit group and write the local character by its exponent j modulo φ(p^e). A multiple of three kills v. Parity is the parity of j. For e=1 primitivity means j nonzero modulo p−1, and for e>1 it means p does not divide j. At three use its sole primitive character, odd. At each p^e with p≥19 or e≥2 there are two primitive choices of either desired parity differing by six: use 3,9 or 6,12. At every other component choose any primitive multiple-of-three exponent (at 7 take 3, at 13 take 3 or 6). Choose the parity of the varying component to make the global character odd. Both resulting characters kill v, so their quotient has value one at 2. This forces 2^6=1 modulo p^e, impossible since 63=9·7.

Thus h divides 3·7·13. If 13 occurs, its two odd choices 3 and 9 give the same contradiction whenever the other components together have even parity. This excludes h=13 and 273. For h=91 use exponent 3 at 7 and 6 at 13. The resulting odd character is quadratic at both primes, with value 1 at 2 modulo 7 and −1 modulo 13, again impossible. That leaves h=39 if 13 occurs. Without 13, h=1,3 have no nontrivial cube root, leaving 7,21. For each surviving h there are only two roots, since the component at three is forced. The direct checks of FOUR-412 confirm both in each case, completing the classification.

## FOUR-412 · Permutation controls

Run `python3 -B extremal_cov.py`. Over g=3,…,150 all 6856 unit choices matched the strict sign and equality criterion for FOUR-409. The independent direct triple-sum census through even g<10000 gave the six pairs listed above. SAMcalc GaussianInt.mod permutation products at these pairs yielded ratios −1/2 and −27/2 for k=2 and k=5 (extremal_cov.txt). The upper cutoff of this census is not used to exclude larger moduli.

## FOUR-413 · One finite calculation optimizes all lengths

Fix g≥3 and allow arbitrary extra prime labels in the covariance problem. Normalize by **2^k V** for k factors. After transposition replace each label u by v=−u. On odd vectors the normalized operator is now B_v=(I+P_v)/2, an average of two permutations. Distinct primes can implement repeated labels by Dirichlet's theorem. Padding by v=1 preserves the score.

For fixed g the minimum eventually becomes constant, and all the minima for all k have a terminating exact algorithm. Start with f. Visit retained vectors breadth first. For each v form B_v x and retain the result only when outside the convex hull of the current list. At completion each B_v preserves this hull. A linear functional such as the inner product with f divided by V reaches its minimum on the retained list. Rejected vectors have representations by retained vectors of no greater depth. By linearity their children therefore add nothing beyond the children of these representatives. Induction gives the exact minimum at each depth, using padding to extend shorter products.

The reason this procedure terminates is special to the averages. If the unit v has order d≥2 then **every power B_v^n with n≥3d³+1 belongs to the convex hull of earlier powers of exponent ≤3d³**. The labels commute, so shorten each multiplicity separately. The entire hull is generated within length 3Σ_{v≠1} ord(v)³. The proof follows.

### FOUR-414 · A positive polynomial for the limiting average

Write B=(I+P)/2 with P^d=I. Its eigenvalues are λ_j=(1+exp(2πij/d))/2. For 1≤j<d/2 put a_j=ceil(d/(2j)). Then λ_j^a_j has nonpositive real part since its argument lies in [π/2,π). Thus

    Q_j(t)=t^(2a_j)−2 Re(λ_j^a_j)t^a_j+|λ_j|^(2a_j)

has nonnegative coefficients and vanishes at λ_j and its conjugate. Form Q as the product of Q_j(t)/Q_j(1). Its degree is ≤d² since 2a_j≤2d and there are fewer than d/2 factors. The polynomial

    D(t)=(t+…+t^d) Q(t)/d

also kills zero and equals one at one. Therefore D(B) is the uniform average Π of I,P,…,P^(d−1). Importantly D gives positive weight at every power 1 through d.

For a quantitative bound, set x=πj/d. When j≤d/4, concavity of log cos gives log cos x≥−(2 log 2/π)x on [0,π/4]. Since a_j x≤π/2+x, we get cos(x)^a_j≥1/4. When j>d/4, a_j=2. The product of cos(πj/d) over 1≤j<d/2 is at least 2^(−d), by evaluating (t^d−1)/(t−1) at −1 for d odd or removing also t+1 before evaluating for d even, and pairing conjugate roots. Using Q_j(1)≤4 and these bounds gives Q(0)≥2^(−7d). Indeed the first group costs at most d bits from the squared 1/4 bound, the second at most 4d bits from the fourth power product, and normalization at most d bits. Hence each coefficient needed is ≥2^(−7d)/d.

### FOUR-415 · Finite powers enter the hull

Write B^(n−1)−Π as Σ b_j P^j for 0≤j<d via the binomial law modulo d minus uniform. Discrete Fourier inversion gives |b_j|≤cos(π/d)^(n−1)≤exp(−(n−1)π²/(2d²)). The coefficients sum to zero. In

    B^n = D(B) + B Σ b_j (2B−I)^j

the correction changes only coefficients 1,…,d and costs at most d 3^d exp(−(n−1)π²/(2d²)) in total absolute coefficient mass. At n≥3d³+1 this is below 2^(−7d)/d for every d≥2. The resulting polynomial still has nonnegative coefficients summing to one and degree at most d²+d. This proves the asserted shortening and hence termination. The bound concerns the number of factors needed, not the number of hull vertices, which can be much larger.

## FOUR-416 · One saturation length works for every modulus

In fact there exists an absolute K such that for **every** g≥3 and every k≥K the minimum covariance divided by 2^k V equals the minimum at K. The dimension and group exponent are unrestricted. This strengthening uses both the short direction bound and the finite convex hull.

First restrict to sufficiently large g that FOUR-405 has 2E(g)<1/100. For all units t≠1, R(t)≤0.51 because S=1 forces t=1. Choose u with u²≠1 by FOUR-397. The three-label score in FOUR-409 after normalization is (R(u²)−1)/8<−1/20. So every optimum for k≥3 has absolute score ≥1/20.

Also the set T of units with |R|≥1/40 has uniformly bounded size. Indeed |S|≥1/40−1/100>1/100 implies d|ab|≤100 in FOUR-405. There are finitely many triples of such nonzero integers and at most d choices for k mod d in the relation bu=a+kg/d. Each congruence has at most b solutions modulo g. Use any absolute upper bound M≥1 obtained by summing db over the triples (b,d positive).

Averaging the permutations in the product of B_v shows the score equals E R(Z), where Z is the product of a uniformly random subset of the labels, treating repeated occurrences as distinct. Thus for absolute score ≥1/20 the probability of T is at least 1/40. In particular the distribution of Z has a point of mass at least α=1/(40M).

### FOUR-417 · A concentration argument for the labels

Reveal the subset coins in an order chosen using their distributions only. Every partial product distribution μ has maximum atom at least α, since averaging translations cannot increase the maximum. At a mode x, if some unused label v has μ(vx)<α/2, process that label next. The squared Euclidean norm of the distribution drops by

    ‖μ−vμ‖²/4 ≥ α²/16

using the coordinate vx and translation vμ. There can be at most 16/α² such steps. At stoppage the remaining distinct labels number at most 2/α because their images vx are distinct with mass at least α/2. This bounds the total number of distinct labels even if the algorithm exhausted them all.

Choose a fixed integer D so that the maximum binomial probability at D fair tosses is below α, possible by the central binomial estimate. Any label of order >D occurs fewer than D times, since processing D copies first gives distinct powers for 0,…,D and maximum mass below α. Every label of order at most D can be reduced to at most 3D³ occurrences by FOUR-413–415, discarding identities. These reductions give a convex combination of scores of length at most

    K₀=ceil(16/α²+2/α) · 3D³.

For k≥K₀ every term may be padded back to k, so an optimum of length k is matched by one of length K₀. Increase this bound to include the finitely many smaller g using FOUR-413. This proves uniform saturation. The resulting bound is intentionally coarse. The smallest universal K is open.

## FOUR-418 · Exact hull controls

Run `python3 -B orbit_cov.py` for the retained table orbit_cov.txt. The script stores odd functions on just the lower half of the units. Each line gives g, number of retained points including the seed, distinct generated points including the seed, successive running minima at depths starting at one, then one optimizing list of v labels. The last depth adds no points. For example at g=14 the 22 retained points out of 67 give −27/64 from length five on. At g=15 the minimum −9/136 occurs from length three via 2,2,7. At g=11 it takes **nine** labels to reach −155/384. Thus any universal K is at least nine.

The menu has no convex hull membership operation. An initial optional SciPy import was unavailable. The retained implementation uses only the standard library and SAMcalc. Append a one to each point and target, sign rows to make the target nonnegative, and add an artificial identity basis. Use exact simplex pivots minimizing the sum of artificial coordinates with Bland's least-index rule. At zero cost SAMcalc _inverse on the final basis independently reconstructs the nonnegative weights and the script checks every coordinate. At a positive optimum the membership test rejects. Only successful representations are needed to certify closure. Extra retained points could slow termination but could not lower the result spuriously, since each is an actual product.

## FOUR-419 · Optimize without constructing the whole hull

Keep the vector of translated scores, initially R(x) of FOUR-404 on all units. Each averaging label v replaces the vector by

    y′(x)=(y(x)+y(vx))/2.

The score is y(1). No continuation can beat min y. In orbit_fast.py visit sorted label multisets, initialize the incumbent with pure repeats, and prune by this lower bound. When tied, continue only if a shorter attaining product remains possible. Identity padding is unnecessary and v=−1 gives zero immediately. For a label of order d not generating −1, generate powers of the fair step on the cyclic d-point distribution until the next distribution lies in the convex hull of its predecessors. The SAMcalc _inverse membership check from orbit_cov.py certifies the cap. Shifting and averaging preserve that inclusion for later powers. For labels generating −1, repeated averaging tends to zero on odd vectors since opposite elements cancel on each orbit. With a strictly negative incumbent such a branch eventually prunes. A completed finite tree suffices independently of any initial guess. The two-million-node diagnostic cutoff did not trigger in the retained table.

## FOUR-420 · A hull run interrupted and a smaller search completed

The original orbit_cov.txt records 18 completed rows ending at g=22. The extra g=13 hull computation left no row and its process handle became unavailable. Its full hull size is unresolved here. For direct reproduction of completed rows call solve from orbit_cov.py on the listed moduli. The separate optimization `python3 -B orbit_fast.py` completed all 21 listed searches (orbit_fast.txt). Each row gives g, visited nodes, minimum, shortest attaining length and v list. At g=13 just 871 visited nodes certify −3881/11264 at length eleven. At g=29 the minimum −200589757/603979776 first occurs at length 27. This improves the earlier lower bound nine on the universal saturation length.

## FOUR-421 · Pure repeats can mislead

Run `python3 -B pure_cov.py` for a floating-point screen over g=31,…,125 using up to twice the order of each repeated label. The retained pure_cov.txt shows rows with proposed length above 27 or ratio below −0.42. These are preliminary choices, including possible rounding ties. They motivated six exact length challenges below.

## FOUR-422 · At least 51 factors are needed in the universal bound

Run the following in the peer folder with Python 3.11+ and a C++20 compiler supporting 128-bit intermediate integers.

```
python3 -B cov_targets.py > cov_targets.txt
g++ -std=c++20 -O3 cov_bound.cpp -o cov_bound
./cov_bound < cov_targets.txt
python3 -B mixed_cov.py
```

At g=53 the product of **51 copies of v=3** beats every shorter product. At g=37 the analogous statement holds for 35 copies of v=2. Thus K≥51. The two successful searches in cov_bound.txt visited 304993 and 79293 nodes respectively. They certify strict improvement over all shorter words, without asserting ultimate optimality.

The target generator uses SAMcalc GaussianInt.mod and exact integer averaging numerators. Scale scores by 2^44 and round each negative target upward. The independent C++ search carries initial scores floored on this grid with exact integer division, then rounds down after every average by arithmetic shift. Scores remain between ±2^44, so adding two fits comfortably. The initial unscaled products sum to at most g³ in absolute value for these cases. A subtree is discarded only if every translated lower bound exceeds the rounded target. The root test includes the empty word. Labels 1 and −1 can be omitted as above. Simultaneous inversion preserves the score since R is even under inversion. Among a sorted word and its sorted inverse at least one has first label no larger than its inverse, justifying the initial filter. A pair v,v⁻¹ can always be removed from a shortest counterexample since B_v B_{v⁻¹}=(B_v+B_{v⁻¹})/2. One of the two shorter words scores at most the pair word. These reductions establish the certificate without treating a low rounded bound as an actual witness.

## FOUR-423 · Four rejected lengths

The other rows in cov_bound.txt have final flag zero. Their first unresolved paths all gave actual strict counterexamples when evaluated independently with SAMcalc unit permutations and rational arithmetic (mixed_cov.py, mixed_cov.txt). At g=49 eight copies of 2 and one 3 beat 41 copies of 5. At g=59 two copies of 3 and five of 6 beat 57 copies of 2. At g=83 four copies of 2, two of 14 and five of 28 beat 81 copies of 2. At g=107 twelve copies of 2 and one 5 beat 105 copies of 6. Thus long pure runs alone do not certify a lower bound.

## FOUR-424 · Move one of three marks and read a four-way phase

Place three marks at **0,1,3** on a ring of 17 cells. Move the third mark to **7** for a second ring. Let E_Y and E_Z denote their binary count mean square errors. With sizes reduced modulo 17 (use size 17 for zero), set

    d(m) = 17(E_Y(m)−E_Z(m))/4,
    χ(m) = −d(3m)+i d(m).

Then χ(0)=0, and on nonzero residues this is a multiplicative character with values in the four Gaussian units. In particular χ(3)=−i. The error difference at one size gives one coordinate. A second size gives the other. This is a direct link between binary statistical sampling and Gaussian phase.

Here is a self-contained offline example using only public operations in samcalc_v3_1.py.

```python
import samcalc_v3_1 as s
from fractions import Fraction
def d(m):
    j = (m-1)%17+1
    def E(t):
        bits = [int(k in (0,1,t)) for k in range(17)]
        return s.sampling_error(bits,[j])["by_size"][j]["mse"]
    return (E(3)-E(7))*Fraction(17,4)
def chi(m):
    return s.GaussianInt(int(-d(3*m)),int(d(m)))
print(*(chi(m) for m in range(17)))
```

The output in three_phase.txt is

    0 1 −1 −i 1 −i i i −1 −1 i i −i 1 −i −1 1

For a short proof the half-lag drop differences t_Z−t_Y are (0,1,1,0,0,−1,−1,0), by the pair distances. The matrix in FOUR-02 applied to the corresponding jump difference gives d(1…8)=(0,0,−1,0,−1,1,1,0). Reflection gives the rest. The powers of 3 begin 1,3,9,10,13,5,15,11,16. Since the eighth power is −1, 3 has order 16 and the displayed values along its powers are exactly (−i)^j. This proves multiplication for every pair. Equivalently the effect of multiplying the sample size by three is a quarter turn.

## FOUR-425 · From binary profiles to arbitrary integer heights

The original question behind the phase construction was whether FOUR-225 is sharp on actual cell records. The native sampling_error accepts binary cells. A composition handles arbitrary integer cells, with cost depending on the number of levels rather than the magnitude of the integers. Write the sorted distinct levels h₀<…<h_r and put w_j=h_j−h_{j−1}, A_j=[x≥h_j]. Then

    E(x)=(h_r−h₀) Σ_j w_j E(A_j) − Σ_{i<j} w_i w_j E(A_i−A_j).

Indeed x is a constant plus Σ w_j A_j. Centered sampled counts are linear and their mean squares are quadratic. Expand using twice the cross product of two centered counts equal to the sum of their squares minus the squared difference. Every supplied difference is binary by nesting. Thus r(r+1)/2 forward calls with the same size list suffice, including zero calls for constant records. The identity also holds with real level gaps if the combination is done over the reals. The multilevel.py implementation uses integer levels and exact rational results.

## FOUR-426 · The sharp five-free gap with one doubled cell

Both lattice patterns of FOUR-225 occur on **actual integer records of length 17 with just one cell above one**. Even a shared record works:

    X  00001001011211111
    Y  00000001010010111
    Z  00000110000101011

Write A=17(E_X−E_Y)/2 and B=17(E_X−E_Z)/2. Their half-profiles are

    A =  1 −1  1  1  1 −1 −1 −1
    B =  1 −1 −1  1 −1  1  1 −1.

These follow directly from FOUR-425, or by counting drops t_j=Σ(x_i−x_{i−j})²/2 and applying FOUR-02. The drops of X minus those of Y and Z are respectively the positive versions of the two rows in FOUR-230. Thus the integer lower bound 2/17 is attained on both patterns. Replacing each cell by k identical consecutive cells preserves the step function in FOUR-01, so this also attains both gaps at every five-free multiple of 17. At 17 the one doubled cell is minimal by the binary exclusion FOUR-230. This construction leaves binary attainability of the first pattern at general larger multiples open.

The surprise was that (A+iB)/(1+i) is precisely χ. Its imaginary part is (B−A)/2 and cancels X. A search for a smaller binary pair carrying just that part led to FOUR-424.

## FOUR-427 · Exhaustive ternary search

Compile and run the following offline.

```
g++ -std=c++17 -O3 tri17.cpp -o tri17
./tri17 > tri17.txt
g++ -std=c++17 -O3 tri_shared.cpp -o tri_shared
./tri_shared > tri_shared.txt
python3 -B multilevel.py
python3 -B pulse_phase.py
python3 -B binary_phase.py
python3 -B phase_pairs.py
python3 -B three_phase.py
```

There is no native ternary necklace enumerator. The C++ programs enumerate rotation classes using the least cyclic word: extend the current periodic prefix by copying its next digit or raising that digit and setting the new period to the entire prefix length. At length 17 retain periods dividing 17. This is the usual necklace recursion. The count 7596483 agrees with (3^17+16·3)/17. The programs keep 1758946 distinct drop profiles with their minimum doubled-cell cost, also allowing reflection of levels x↦2−x. Each drop is at most 34 and the targets add at most five, so six-bit lanes suffice. In a subtraction, a negative lane would wrap to a value above 34 and cannot match a stored profile.

There were 67612 and 50475 profile pairs at the two target shifts respectively (tri17.txt), both with minimum total cost one. For a shared central profile and shifts of signed D₁,D₂ to the other two, the counts in order −−,−+, +−,++ were 12435,2503,1921,8730 with minimum costs 1,3,3,2 (tri_shared.txt). These are profile counts, not counts of words. Ties in retained witnesses can depend on hash table iteration order. The explicit shared example is recorded above.

## FOUR-428 · Independent scan controls

multilevel.txt records direct phase-sum comparisons for all 1364 records over {−4,−2,0,7} of lengths one through five and all valid sizes. For the two separate witness pairs in tri17.txt it also checks the required drops and all scan differences under repetition at k=1,2,3,7. pulse_phase.txt records the powers-of-three phase order from those separate pairs. binary_phase.txt gives all three shared profiles and the phase at each size. Both implementations check all 289 multiplication pairs with SAMcalc GaussianInt.

## FOUR-429 · Minimum binary weight for the imaginary coordinate

The target d(1)=0 forces the two binary records to have equal weight after independent complementation to weight ≤8, by the single-site variance. Constant records cannot work. The drop difference is uniquely prescribed by FOUR-01. phase_pairs.py enumerates all subsets at each weight 1 through 8, retaining one representative of each drop profile. In phase_pairs.txt the numbers of ordered profile pairs at the required difference are 0,0,1,3,15,24,53,62. Thus the two triples in FOUR-424 have minimum possible weight and the profile pair is unique at that weight. three_phase.py uses the two triples directly and verifies every output against the shared witness.

## FOUR-430 · Seventeen is the only four-way ring with two triples

Here is a classification over **all ring lengths**, including characters induced from smaller moduli. Put exactly three ones in each of two binary q-cell rings. Require their count-MSE difference to be a nonzero real multiple of the imaginary part of a Dirichlet character modulo q, extended by zero off the units. The complete possibilities are

| Order | Lengths |
|---|---|
| 3 | 7, 9, 13, 14, 18 |
| 4 | 17 |
| 6 | none |

No other order occurs. This is about the stated two-record channel. Other forms of signal processing are unrestricted by the theorem.

Here are witnesses. The last column is the error difference at the first residue whose character is the chosen primitive root of unity, in the orientation of phase_verify.txt. The second and third columns give the marked sites, indexed from zero.

| q | first triple | second triple | scale |
|---:|---|---|---:|
| 7 | 0,3,6 | 0,4,6 | 2/7 |
| 9 | 0,5,8 | 0,6,8 | 2/9 |
| 13 | 0,7,12 | 0,10,12 | 2/13 |
| 14 | 0,9,13 | 0,11,13 | 3/7 |
| 17 | 0,10,16 | 0,14,16 | 4/17 |
| 18 | 0,11,15 | 0,13,16 | 7/9 |

### FOUR-431 · Reduction to a short period and three orders

The scan is even, hence the character is even since the imaginary part is nonzero somewhere. If a unit a maps to exp(2πi/h) for character order h>2, the ratio at a² and a is 2 cos(2π/h). The ratio is rational by exact count statistics and is an algebraic integer, hence an integer. This leaves h=3,4,6. Conversely the scaled imaginary lists at successive powers are (0,1,−1), (0,1,0,−1), (0,1,1,0,−1,−1) in those orders.

Let p be the least positive additive period of the imaginary channel. It divides q and is also the least period of the complex character, since its real part is recovered by combining the values of the imaginary part at m and am via the sine addition formula. Each prime divisor of q divides p. Otherwise translating by p could take a unit to a multiple of that prime by the Chinese remainder theorem. Reduction therefore defines a character on p, as all lifts of a unit are units and products reduce consistently.

### FOUR-432 · Sparsity forces a finite search

At least one additive Fourier coefficient of the imaginary channel at period p has frequency coprime to p. To see this, split the complex character into prime-power factors by CRT. At any prime power l^e with e≥2 the local character must be nontrivial on the kernel of reduction to l^(e−1), or else the period would shorten. For e=1 and a nonprincipal character use the full unit group as that kernel. Multiplication by a kernel element with nontrivial value proves the local additive transform vanishes on frequencies divisible by l. All unit-frequency values are nonzero by Parseval and unit permutation, and for a principal local factor at a prime the unit-frequency sum is simply −1. The full complex transform on units is consequently a fixed nonzero constant times the conjugate character. Subtracting the transform of the conjugate cannot give zero on all units because h>2. This proves the assertion.

Invert at length p by FOUR-01–02. The jump profile B has some nonzero entry on a unit lag. Indeed if supported only on nonunits, its Fourier sum evaluated at km as a function of m has frequencies only on nonunits for every k, contradicting the preceding assertion. Multiplying sample sizes by a unit corresponds to permuting lags by its inverse in the kernel of FOUR-02. Thus B lies in the same two-dimensional character space under unit permutations. In particular on the unit orbit its values are samples of a nonzero sinusoid at the h equally spaced phases. The fraction nonzero is at least 1/2 for h=4 and 2/3 for h=3,6.

At q=kp the jump array is the p-array placed at lags multiplied by k with the other entries zero. This follows by substitution in FOUR-02 and uniqueness. But a difference of two triple overlaps has value zero at lag zero and at most twelve directed nonzero distances in its support. The jump difference is its negative cyclic second difference and hence has support at most 36. It follows that φ(p)≤72 at order four and φ(p)≤54 at orders three and six. The elementary φ(p)²≥p/2 bounds p itself by twice the respective square.

### FOUR-433 · Two equations per eligible orbit

For any divisor d<p of p (equivalently the orbit of residues of gcd d with p), keep the orbit precisely when every unit stabilizing d has character one. Otherwise every vector in the specified character space vanishes there. On a retained orbit use two basis columns supported on that orbit. Their values at ud are the real and imaginary parts at u in the quartic case, or the integer sine list and its one-step shift at the other orders. These are well defined by the stabilizer condition and sum to zero. Select sample rows d and ad on each orbit. Two such evaluations determine any sine-cosine combination there. The inversion respects this space: complex character columns map into conjugate-character rows by the unit permutation identity, and conversely for their conjugates. Thus the reduced square system is invertible by FOUR-02. The Python programs use SAMcalc _inverse and also check the reconstructed full equation at every size.

Take the resulting jump vector and integrate the negative second difference to get the ordinary overlap difference C with C₀=0. Here B₀=0 by character symmetry, so C₁=0 as well. Normalize C to a primitive signed integer vector by clearing denominators and dividing by the gcd. At q=kp the primitive candidate is

    C′_{ki+t}=(k−t)C_i+t C_{i+1},   0≤t<k.

Its negative second difference is the inserted jump array, and it is primitive since the entries at 0 and 1 determine the initial value and difference and the slopes give all successive differences of C, which has C₀=0. At k=1 this is immediate. Thus any integral solution is an integer multiple, positive after possibly swapping the triples. Its absolute sum is at most twelve. Since the entries at ki alone contribute kΣ|C_i| and a nonzero zero-sum integer C has absolute sum at least two, k≤6. The same argument limits the multiplier to six.

### FOUR-434 · Census and exclusions

Run the following offline.

```
python3 -B quartic.py > quartic.txt
python3 -B hex_phase.py > hex_phase.txt
python3 -B phase_verify.py > phase_verify.txt
```

The local character enumeration starts with ±1 mapping to phase zero. For the first unit outside the assigned subgroup take its least positive power r entering that subgroup. Try each exponent whose r-fold multiple gives the already assigned exponent modulo h. Extend by cosets. This covers every homomorphism by induction. Keep surjections, discard shorter periods and choose one orientation per conjugate pair. Each output line records p, φ(p), first unit of exponent one, primitive absolute sum and the exponent list with x for nonunits. The 66 quartic, 34 cubic and 53 sextic lists are checked by the compressed inversion. Only three quartic and five cubic profiles pass the absolute-sum bound, and no sextic profile does. For each eligible lift and multiplier the program rotates one mark to zero, lists every possible overlap and checks differences by dictionary membership.

The quartic candidates at periods 15,16,17 have absolute sums 12,12,8 respectively. Their exact rows are in quartic_small.txt and the first three rows of phase_verify.txt. At 15 the negative side requires three distances 2,3,4, and at 16 it requires 2,3,3. Neither set admits signed sum zero modulo the period as required around a triangle. At 17 the two sides require 2,3 and 6,7 respectively and one common distance. Its half-lag choices are {1,5} and {1,4}, so it must be one. This recovers the two triples of FOUR-424 up to rotation, reflection and orientation.

For cubic periods 7,9,13,14,18 the respective numbers of matching ordered overlap pairs are 1,1,1,2,2, each at multiplier one and k=1. phase_verify.py independently applies SAMcalc sampling_error to every size of one witness pair at each of the six successful lengths. The explicit character rows and all error differences are retained.

## FOUR-435 · Eight marks make a six-way phase

Two binary rings can act like a six-position dial. The input is a sample size. The outputs are two balanced trits. Multiplying two sample sizes adds their angles. **Eight marks per ring is the minimum for this imaginary-character measurement, and the only length at that minimum is 63.**

Use the following positions with zero origin.

    X = {0,3,5,6,7,8,51,62}
    Y = {0,1,23,34,35,38,61,62}

Let d(m)=63(E_X(m)−E_Y(m))/20 with zero residues sampled at 63. Read

    (a,b) = (d(10m)−d(m), d(m)),    phase = a+bζ,    ζ=exp(iπ/3).

The two coordinates always lie in {−1,0,1}. Here is the full turn, read with SAMcalc format_trits(3a+b,width=2).

| size m | trits | angle |
|---:|:---:|---:|
| 1 | +0 | 0° |
| 10 | 0+ | 60° |
| 37 | −+ | 120° |
| 55 | −0 | 180° |
| 46 | 0− | 240° |
| 19 | +− | 300° |

Every unit modulo 63 is uniquely 2^j 10^k for 0≤j,k<6, since 2 generates the units modulo 9, and 10 equals one modulo 9 and generates the units modulo 7. Both have order six modulo 63. For these residues the response is (−1)^j ζ^k. At multiples of three or seven it vanishes. This gives the entire table using the six entries above, the sign reversal under doubling and the zero rule. The product identity uses ζ²=ζ−1, so the coordinates of a product are (ac−bd,ad+bc+bd). A turn by one position uses just (−b,a+b). The triangular coordinates and multiplication are a composition external to the Gaussian class. The two measurements and trit rendering are built in.

Run `python3 -B six_phase.py` with only the staged engine and the standard library. All 3969 products and all 63 single turns matched. Each of the six nonzero trit pairs occurs six times and 27 sizes give 00 (six_phase.txt). The scope of the minimum is important. As in FOUR-430 one signed MSE difference must itself be proportional to the nonzero imaginary part of a character of order six, at every size. The second size recovers the missing coordinate.

## FOUR-436 · Complete phase atlas through eight marks

For the two-record problem of FOUR-430, equal weights are automatic up to complementation because E(1) agrees. Let w be that common smaller weight. The complete list through w=8 is below. Each range includes its endpoints. The least additive period p can be shorter than the ring q.

| order | p | q | possible w |
|---:|---:|---:|:---|
| 3 | 7 | 7 | 2–3 |
| 3 | 9 | 9 | 2–4 |
| 3 | 9 | 27 | 6–8 |
| 3 | 13 | 13 | 3–6 |
| 3 | 14 | 14 | 3–7 |
| 3 | 14 | 28 | 6–8 |
| 3 | 18 | 18 | 3–8 |
| 3 | 18 | 36 | 6–8 |
| 4 | 15 | 15 | 4–7 |
| 4 | 16 | 16 | 4–8 |
| 4 | 16 | 32 | 8 |
| 4 | 17 | 17 | 3–8 |
| 4 | 20 | 20 | 4–8 |
| 4 | 20 | 40 | 8 |
| 4 | 30 | 30 | 6–8 |
| 4 | 34 | 34 | 8 |
| 6 | 63 | 63 | 8 |

### FOUR-437 · Why this is a finite proof over all lengths

For two w-mark records the full overlap difference has absolute sum ≤S=2w(w−1), since the equal diagonal cancels and each side has w(w−1) directed off-diagonal pairs. At most 3S jump entries can be nonzero by taking the negative second difference. Thus FOUR-432 requires φ(p)≤6S for order four and φ(p)≤9S/2 for orders three and six. Zero or one mark cannot give any nonzero difference.

Use the worst budget S=112 and the same totient bound and exact orbit system as before. In more_phase.py the two independent basis vectors are the sine list and its shift for all three orders. Only their two coordinates per orbit are needed. The script clears denominators before expanding them. Among 550 cubic, 1169 quartic and 1287 sextic lists of shortest period up to conjugation, just 8, 7 and 6 respectively have primitive absolute sum at most 112. The retained lines of more_phase.jsonl give order, p, exponent list and primitive overlap vector. The two-field records give order and number screened.

Use level_cases.py for all lifts from FOUR-433. Since k≤56 and q=kp has the same prime support as p, k must divide p^6. Try every weight from two through min(8,floor(q/2)). The largest absolute overlap difference cannot exceed w, so each positive integer multiplier is at most w. Reapply the weight-specific absolute sum and peak bounds and require even difference at a half turn. This leaves 212 cases and no period above 72. The case lines contain zero-based record index in more_phase.jsonl, order, p, q, w, multiplier and directed half-lag target.

### FOUR-438 · Matching the required distances

For an ordinary half-lag j the overlap counts unordered pairs at distance j. At the half turn divide by two. Split the target into positive and negative requirements, one per record. Each side has a required distance because the target is nonzero and sums to zero. Anchor a most required distance between position zero and that distance by translating one occurrence, choosing its orientation. Enumerate the remaining positions in increasing order excluding the anchors. When adding a mark, update realized distance counts. If the total still missing exceeds the number of unordered pairs not yet formed, prune. At a leaf all required distances are present. Store the first side by its full distance vector and test the second side after adding the signed target. This proves completeness of level_pairs.cpp. The menu has no constrained subset-pair enumerator. The fixed array with 40 entries suffices for floor(72/2)+1.

In level_pairs.txt the first six fields identify the case. Then come total visited search nodes, number of first-side distance vectors and two witnesses or two dashes. A success stops at the first matching pair. For the 63-cell weight-eight case 19034396 nodes and 346 first-side vectors sufficed. A separate SAMcalc scan of every emitted witness checks the entire error difference and the multiplicative exponent table in level_check.py. All 87 positive cases passed. The table in FOUR-436 groups them across multipliers.

### FOUR-439 · Reproduction and coverage correction

Use these commands with Python 3.11+, GNU C++17 and the staged SAMcalc 3.1.0. Retain the earlier quartic.txt and hex_phase.txt or generate them as in FOUR-434. Importing the small witness helper in phase_verify.py also prints those earlier checks.

```
python3 -B more_phase.py > more_phase.jsonl
python3 -B level_cases.py > level_cases.txt
g++ -std=c++17 -O3 level_pairs.cpp -o level_pairs
./level_pairs < level_cases.txt > level_pairs.txt
python3 -B level_check.py > level_check.txt
python3 -B six_phase.py
```

The initial extension started at three marks, testing 210 cases with 85 successes (level_cases_initial.py, level_cases_initial.txt, level_pairs_initial.txt, level_check_initial.txt). Including weight two added the two successful cubic cases at 7 and 9. The addition changes the minimum cubic weight to two for this atlas. The earlier three-mark theorem is unchanged.

## FOUR-440 · One sample size reads a multiplication table

A single difference of two real statistics can display all six angles **and** a separate zero. The key is to allow the measurement axis to rotate. The eight-mark minimum in FOUR-435 concerns a pure imaginary component. Here we measure a real linear combination of the real and imaginary components.

Place marks on 21 cells at X={0,10,18,19,20} and Y={0,13}. Measure both count errors at the same size m. Set

    T(m) = (21/2) (E_X(m)−E_Y(m)).

In order m=0,…,20, using 21 for residue zero, the answers are

    0 1 3 0 2 −3 0 0 −1 0 −2 −2 0 −1 0 0 −3 2 0 3 1.

They obey T(mn)≡T(m)T(n) modulo seven. At nonunits modulo 21 they are zero. At units they are the centered residues of the inverse of m modulo seven multiplied by +1 or −1 according as m is 1 or 2 modulo three. These claims follow by the table, or by writing each unit as ±2^j modulo 21 for j=0,…,5. Along these powers the answers are 1,3,2,−1,−3,−2, successive powers of three modulo seven. They also obey the exact real recurrence T(4m)=T(2m)−T(m), so are a projection of a sixth-root character. The same recurrence would hold for any rotated measurement axis.

Run `python3 -B seven_levels.py` with only the engine and Python standard library. The table is computed with two sampling_error calls per size, then printed as pairs of balanced trits. All 441 products pass (seven_levels.txt). As a quick example sizes 2 and 4 give 3 and 2. Their product is 6, displayed as −1 at size 8.

For a standalone copy of this experiment, save the following as seven_levels.py beside samcalc_v3_1.py. This is the source used for seven_levels.txt.

```python
"""Multiplication table from one measurement difference at one size."""
import samcalc_v3_1 as s
from fractions import Fraction as Q
from math import gcd
X={0,10,18,19,20}
Y={0,13}
def read(n):
    m=(n-1)%21+1
    def e(T):
        return s.sampling_error([int(j in T) for j in range(21)],[m])['by_size'][m]['mse']
    return Q(21,2)*(e(X)-e(Y))
if __name__=='__main__':
    z=[read(i) for i in range(21)]
    assert all(t.denominator==1 and abs(t)<=3 for t in z)
    print(*z)
    print(*[s.format_trits(int(t),width=2) for t in z])
    assert all((z[i]*z[j]-z[i*j%21])%7==0 for i in range(21) for j in range(21))
    assert all((z[i]==0)==(gcd(i,21)!=1) for i in range(21))
    print('441 products')
```

## FOUR-441 · Sharp precision and a smaller ring

If only the difference is retained, the exact minimum spacing is 2/21. Independent additive MSE errors strictly below 1/42 per reading therefore permit exact rounding of T. At equality opposite signed errors can make adjacent levels meet at a midpoint. This is for the difference channel, with no error correction from external knowledge of m.

A smaller reader on 13 cells needs only X={0,6,12} and Y={0,9}. In the order of powers of two, 169(E_X−E_Y) reads 8,58,50,−8,−58,−50, and zero at multiples of 13. Thus three marks on the heavier ring suffice when the axis is free. This example has smaller separation. Among rotated order-six readers with common upper weight limit eight after complementation, **2/21 is the largest minimum separation** for all seven outputs, and the smallest possible heavier weight is three. The finite proof follows.

## FOUR-442 · Unequal weights force a small modulus

Let the error difference F be a nonzero real linear projection of a character χ of order h>2, zero off the units modulo q. Since F is even, χ is even. If F(1)=0 return to FOUR-431. Otherwise at a unit a mapping to exp(2πi/h) we have (F(a)+F(a⁻¹))/F(1)=2 cos(2π/h), hence h=3,4,6 as before. The pair of functions F(m),F(am) determines both character coordinates, so the minimum-period rule of FOUR-431 still holds.

Complement and order the records to have weights w>r with w≤q/2. Weight zero on the lighter side is impossible since F changes sign on the units. Put Δ=w²−r². For each prime p dividing q,

    q/p divides Δ.

Indeed the jump power difference vanishes at all nonunit frequencies by FOUR-05, since every multiple of a nonunit is a nonunit. The ordinary overlap difference therefore has zero transform at nonzero nonunits by dividing out the jump multiplier. Summing the overlap difference over the p shifts by q/p leaves only modes divisible by p, hence just the constant pΔ/q. These sums are integers. Two distinct primes consequently imply q divides Δ.

Also q²F(m)≡−m²Δ modulo q by the count square formula. If q>Δ, the preceding argument forces a prime power q=p^e and p^(e−1) divides Δ. Units u in the character kernel obey (u²−1)Δ≡0 modulo q, so u≡±1 modulo p. The kernel has index h and the unit group maps onto the nonzero residues modulo p. Hence p−1≤2h. With w≤8 we may safely use Δ≤64. All q above 64 to consider are thus 81,121,125,128,169,343. The last is harmless but must be included in this coarse list.

## FOUR-443 · Exact rotated atlas

For each modulus above and 4≤q≤64, enumerate all even characters of orders 3,4,6 up to conjugation by the shortest-period lists of FOUR-434 lifted to q with the same prime support. For each weight pair apply the count-square congruence on nonunits and kernel elements. Write W(t) for the normalized sine list from FOUR-431 at phase exponent t. On unit sizes all possible profiles have the form

    q²F(m) = f W(t) + e W(t+1),    e=(w−r)(q−w−r).

The coefficient e follows from F(1) and f is integral by evaluation at t=1. Use two SAMcalc reduced inversions as in FOUR-433, now on q, with targets W(t) and W(t+1) scaled by 1/q² and both zero off units. For each, integrate the jump differences to an overlap row with initial value zero. The actual overlap difference is w−r plus the two rows weighted by f,e. At the first nonzero coordinate of the first row, try every integer from −r to w. This determines f. Filter for integral overlaps within those bounds, even parity at the half turn and positive and negative off-diagonal sums bounded respectively by w(w−1) and r(r−1).

This gives 52 candidates in rotated.jsonl. For each, rotate a mark of each record to position zero and enumerate overlap tables from all remaining subsets. Search by exact difference and verify a witness at every size using sampling_error. The 33 successful rows are in rotated_match.txt. Columns are zero-based candidate index, modulus, order, weights, number of distinct values including zero, phase values scaled by q² and the two site lists. The only order-six successes are rows 44,45,48,50. Their scaled phase lists begin (8,58,50), (14,−22,−36), (6,−80,−86) at q=13 and (42,126,84) at q=21, followed by their negatives. Taking the least spacing including zero proves FOUR-441 since the pure imaginary case cannot separate all seven values.

Run `python3 -B rotated.py > rotated.jsonl` then `python3 -B rotated_match.py > rotated_match.txt`. The original coarse prime-power list missed 343 (rotated_initial.py). The corrected run included it and the candidates were byte-identical to rotated_initial.jsonl (FOUR-444).

## FOUR-445 · Global rigidity of the seven-level multiplication table

**Among all binary rings of every length and weight, the only full centered multiplication table modulo seven obtainable by scaling an MSE difference is the table in FOUR-440.** More precisely let F(m)=E_X(m)−E_Y(m) and suppose F=δT for a real nonzero constant δ and T taking all seven values −3,…,3, with T(mn)≡T(m)T(n) modulo seven. Then

    21 divides q,    |δ|=2/21,    T has least period 21 and equals FOUR-440.

Every multiple of 21 works by repeating cells. The conclusion fixes the profile difference. It does not require a unique pair of records. Swapping records changes the sign of δ. Even the location of the zeros is forced. This result removes the weight cutoff of FOUR-443 for the centered multiplicative table, while FOUR-443 also allows projections with unequal spacings.

### FOUR-446 · Why an arbitrary table reduces to a character

Reduce T modulo seven. Its identity value must be one by surjectivity. Split the input residue monoid by CRT over prime powers dividing q. The output is the product of the local maps obtained by setting all other components to one. Each local zero maps to an idempotent, zero or one. If one, multiplication by that local zero proves the factor is identically one. If zero, local nonunits have some power equal to zero, so all map to zero, and units map to units. Thus on its least additive period p the table vanishes exactly off the units. Indeed every nonconstant local factor must retain its prime in the period, since a shift nonzero at that prime could take a unit to a zero. Surjectivity gives a character of order six on the units after identifying the generator 3 modulo seven with exp(iπ/3). The character is even by the reflection symmetry of the scan. Along its six phases the centered output is

    1, 3, 2, −1, −3, −2.

This belongs to the two-dimensional real span of the character and its conjugate by the recurrence W(j+2)=W(j+1)−W(j). The conjugate orientation gives 1,−2,−3,−1,2,3. Both orientations must be tested. Since centering is injective on residues and 3 generates the group, the complex character also has shortest period p.

### FOUR-447 · No weight assumption is needed to bound the period

Invert F on p. By the insertion identity of FOUR-432 the resulting jump vector B is integral, even if the original records live on a much larger multiple. The unit-lag component is nonzero by the same additive Fourier argument, since both conjugate coefficients are nonzero and the characters independent. On unit lags at least two thirds of entries are nonzero by the six phase directions. Hence Σ B_j²≥2φ(p)/3.

Let P be the unnormalized Fourier transform of B. In the inverse of FOUR-05 each multiplier k not coprime to p gives a zero vector, and every other one acts by permutation. Thus the Euclidean norm satisfies

    ‖P‖₂ ≤ 2π² Σ_{k≥1} |μ(k)|/k² · ‖F‖₂ = 30 ‖F‖₂.

The constant follows from ζ(2)/ζ(4). The six squares of the table have mean 14/3 on units. Parseval now gives

    p · 2φ(p)/3 ≤ ‖P‖₂² ≤ 900 · (14/3) φ(p) δ².

At size one the difference of binary variances has absolute value at most 1/4 and T(1)=1. Therefore p≤6300δ²≤393.75.

### FOUR-448 · Just three candidate scales

Run `python3 -B seven_bound.py > seven_bound.txt`. Enumerate every even order-six character of least period 3 through 393 by the subgroup recursion of FOUR-434, testing both orientations, for 548 directed tables. For each use the two-coordinate system of FOUR-433 with the above centered list and its single shift as basis. The solver first targets the integer kernel 2p²F=T, then clears the denominators in B and divides by the gcd of its integer entries. If the clearing multiplier is L and that gcd is g, the least possible positive scale is L/(2p²g). Every allowed scale is an integer multiple by primitivity. For retained candidates the script checks the full kernel at every size.

Only p=21 with least scale 2/21 and p=157 with least scale 28/157 remain. Thus 4/21 is the only additional multiple through 1/4. The first table has phase exponent one at size two and is precisely FOUR-440.

### FOUR-449 · Two harmonic exclusions

Take δ positive by exchanging records. Run `python3 -B seven_exclude.py` for SAMcalc native_pi and native_cos intervals at 50 trits. The output seven_exclude.txt records period, frequency, lower numerator, upper numerator and common denominator. For the 157 candidate P(1)>5. For the doubled 21 candidate P(5)<−9. These values also hold on every lift, since inserting zeros in B preserves these Fourier samples.

For a binary step function f the jump transform at nonzero integer frequency j equals 2πij times the continuous Fourier coefficient. At j=1 that coefficient has magnitude at most 1/π by rotating to its real projection and integrating the positive part of a cosine. Thus the power difference cannot exceed four at one. This excludes 157.

For the doubled 21 case complement Y to density y≤1/2. Since F(1)=4/21 we have y(1−y)≤1/4−4/21=5/84, so y<1/14. Its continuous Fourier coefficient at five has magnitude at most y, making its jump power at most (10π/14)²<9. The difference cannot be below −9. This excludes the last competitor and proves FOUR-445.

## FOUR-450 · The two sparse realizations at minimum period

After fixing the positive orientation and taking independent complements to weights at most ten, the table at period 21 with weights 5 and 2 has exactly two realizations up to independent rotations and reflections:

| X | Y |
|---|---|
| 0,1,2,3,11 | 0,8 |
| 0,1,2,3,12 | 0,9 |

Indeed the weights satisfy (w−r)(21−w−r)=42, leaving (5,2) and (10,4). For each case the difference in nonzero ordinary overlaps is determined by FOUR-01 and the known weight difference. The heavier difference in weights in the second case **requires adding three to each lag** relative to the first. We test both cases below.

## FOUR-451 · A correction and the complete minimum-period census

The initial census reused the ordinary overlap difference for weights (5,2) at weights (10,4). This missed the change in the zero-lag normalization and produced a false zero for the second case (seven_records_initial.py, seven_records_initial.txt). FOUR-01 determines the drops from zero lag. Ordinary overlap differences require adding back the difference of weights, three in the first case and six in the second.

## FOUR-452 · Thirty-five pairs

Run `python3 -B seven_records.py`. Rotate a marked site to zero and keep the lexicographically first representative over these rotations and both orientations. Group by ordinary overlaps, matching the first target (3,2,1,0,0,0,0,0,1,2) or that target plus three, as appropriate. Test all matched representatives with direct SAMcalc sampling_error over all sizes. The corrected list in seven_records.txt gives **two** pairs at (5,2) and **33** at (10,4). Thus 35 pairs give the positive table up to independent rotations, reflections and complements. With rotations and reflections counted separately as distinct resulting words, still restricting both weights to at most ten, the respective counts are 1323 and 53361. Each orbit size is obtained by a set of transformed words, so stabilizers are included.

## FOUR-453 · Keep the multiplication table and write a message

Fix q=21k and require X to be obtained from Y by filling the empty interval I=[0,3k) with ones. There are **exactly 4^k choices of Y** giving the same positive multiplication table as FOUR-440. The two individual profiles can carry a message even though their difference is fixed.

Write Rj=3k−1−j modulo q for reflection about the interval center. For every site j in

    A=[3k,4k),    B=[11k,12k)

choose exactly one of j and Rj as a mark of Y. Use no other marks. Then X=I∪Y. One reference choice is the block repetition of X={0,1,2,3,11} and Y={3,11}. By FOUR-450 it gives the table for every k.

To prove completeness, the size-one reading forces |Y|=2k since the variance difference is (1/7)(1−1/7−2|Y|/q)=2/21. The ordinary overlap difference is therefore fixed at all lags. For a set U write C_U(t)=Σ_j U_j U_{j+t} with indicator notation. Expanding gives

    C_X(t)−C_Y(t)=C_I(t)+Σ_{j∈I} (Y+RY)_{j+t}.

Thus the reference fixes every moving sum of length 3k of S=Y+RY. The difference between two solutions for S is periodic with period 3k by subtracting consecutive sums. It vanishes on I because both Y and RY do. Hence S is exactly the reference indicator of A, RA, B, RB taken together. All four intervals are disjoint. This proves necessity and sufficiency of the independent choices.

## FOUR-454 · Exact capacity of the fixed edit

Either complete scan distinguishes the 4^k assignments up to simultaneous reflection, hence carries exactly **2k−1 independent bits**. Given X's scan subtract the known table to get Y's scan. Recover C_Y from the scan by FOUR-01 and the known weight. Define Z=Y−RY. The two cross terms cancel by opposite reflection parity, giving

    C_Z = 4 C_Y − C_S.

Let a_i=Z_{3k+i} and b_i=Z_{11k+i} for 0≤i<k. These are independent signs. The reflected blocks equal the negatives in reverse order. In particular Z on [11k,13k) is the concatenation w of b and its negated reversal.

In lags 3k+1 through 5k−1 only the reflected A to A contribution occurs. Indeed local lags within the double middle block are at most 2k−1, and the nearest middle-to-outer distance is 7k+1. From position −1−i to 3k+j the contribution is −a_i a_j. Therefore

    −C_Z(3k+1+t) = Σ_{i+j=t} a_i a_j.

Fix a₀=1 by simultaneous reflection. For 1≤t<k subtract the interior terms and divide by two to recover a_t. The second isolated band is 7k+1 through 10k−1. From 3k+i to 11k+j the distance is 7k+1+(k−1−i)+j. The reflected contribution is equal and the opposite band begins at 11k+1. Thus

    C_Z(7k+1+t)/2 = Σ_{i+j=t} a_{k−1−i} w_j.

For 0≤t<k the coefficient of b_t is a_{k−1}=±1. Recover all b successively. The simultaneous sign flip is unavoidable since reflection preserves every reading. These two triangular solves use O(k²) scalar operations after inversion.

## FOUR-455 · 1023 bits with the table intact

Run `python3 -B table_code.py`. The writer accepts a 2k-bit choice pattern. Fix the least significant bit to zero for a unique message, or allow both settings and decode to the representative with that bit zero. The script uses allscan.py for exact forward products and verified recovery, with SAMcalc _integer_convolution and the existing cosine filters. For k=1,2 it additionally compares both profiles to sampling_error. All assignments for k=1,2,3,4 and one seeded choice each at k=8,31,128,512 gave the required table at **every** size and decoded correctly. In table_code.txt the columns are k, q, choices tested, independent bits and final inversion iteration count. At q=10752 a single profile recovered 1023 bits in the fixed-edit family. This last construction links the two directions of the investigation. One difference of error measurements computes a residue product rule, while the individual error profiles retain the message.

## FOUR-456 · One balanced trit per lag is enough

After extracting the two signed bands in FOUR-454, reduce each coefficient modulo three. The first k coefficients of each suffice. The triangular solves can now be replaced by polynomial products whose aggregate argument lengths are O(k).

Work in F₃[z]/(z^k). Write A and B for the sign polynomials a,b and R for A with its k coefficients reversed. The known data are V=A² and W=RB. The constant coefficient of V is one. For any such V define

    F(V)=∏_{j≥0} V(z^(3^j)).

Only finitely many factors are nontrivial. In characteristic three V(z³)=V(z)³. Squaring the product through j gives V^(3^(j+1)−1), which equals 1/V once 3^(j+1)≥k. Thus A=V F(V) with the choice a₀=1. Indeed this candidate squares to V and is unique since the sum of two such roots has invertible constant two. With R formed from the recovered coefficients, 1/R=R(0) F(R²) by the same identity and constant-term choice. Multiplying by W recovers B. In both cases each residue has a unique signed lift among −1,1.

Compute F(V) recursively by multiplying V by the product at length ceil(k/3) with z replaced by z³. The lengths form a geometric series. The implementation reduces to balanced trits after each SAMcalc integer convolution. All coefficients in each multiplication have magnitude at most one on input. This is a post-inversion saving. Directly reducing the scaled count errors modulo three would destroy information: q=21k gives −r(q−r)≡m²d² modulo three in FOUR-02, a matrix of rank one even after the column weights.

## FOUR-457 · Larger band-only demonstration

Run `python3 -B trit_code.py`. From three seeded sign pairs at each of eleven lengths 1,2,3,4,5,9,10,31,512,4096,65536, form the two polynomial bands by SAMcalc convolution and recover both sign vectors up to simultaneous negation. All 33 trials passed. At k=65536 this decodes 131071 independent bits (trit_code.txt). Only FOUR-455 ran the complete forward and inverse scan. The larger demonstration measures the polynomial stage alone.

## A next experiment

Start with the two 21-cell rings in FOUR-440 and change the objective from preserving their difference to preserving their separation under noise. FOUR-441 gives the exact tolerance when only the difference is read. FOUR-453–457 recover a message from either individual profile when it is exact. A useful next question is how many individual sizes must be retained to recover that message when each retained reading can also be wrong by a bounded amount. The overlap bands identify the information to recover. The rank-one reduction in FOUR-456 explains why taking trits of the raw measurements too early loses it.

The run record in RESULTS_INDEX.md contains 457 entries ordered by significance. Numbers stay fixed across corrections. The 30 control or failed-attempt entries preserve observations separately from engine control outcomes. The 14 diagnostic entries include intermediate questions subsequently answered elsewhere in the report. UPDATE_INDEX.md and UPGRADE_INDEX.md contain the same ranked proposals. The first recommendation is to expose the all-length correlation inverse with its residual checks, so the marker, pulse and multiplication experiments can share a public reader.
