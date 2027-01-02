# TWO · Three cells per unknown for exact recovery, four for stable recovery

A device adds equally spaced readings around a ring. It saves only the variance of that sum over starting phases. Can we recover an entire unknown stretch **in order**, using a fixed pattern in the remaining cells?

**Yes. For n≥3 consecutive arbitrary real values the shortest ring has exactly 3n cells. With any positive allowance for measurement error, every length below 4n gives unbounded worst-case error. At 4n a linear decoder works, even with a binary reference pattern.** At the exact threshold 3n, just nine fixed ones among the 2n reference cells suffice for every n≥26. Every remaining reference cell is zero.

Throughout DRX-000122 TWO, the payload is the unknown stretch and the pilot is the known reference pattern. A collision means two different payloads give the same observations with that pilot. All evidence paths are relative to peers/TWO unless indicated otherwise.

For a q-cell ring x and sample sizes m=1,…,⌊q/2⌋, our observations are

    N_j(m) = Σ_{i=0}^{m−1} x_{⌊(j+iq)/m⌋},   0≤j<q,
    V(m) = (1/q) Σ_j (N_j(m)−(m/q)Σ_i x_i)².

Write C(d)=Σᵢ xᵢ x₍ᵢ₋d₎ with indices taken modulo q and D(d)=C(0)−C(d). TWO-002 derives the conversion from V to D.

We minimize total length q for one fixed known contiguous reference, chosen before observing any data. Reference values are unrestricted unless specified. Uniform stability means worst-case sup norm error bounded by a finite multiple of the sup norm measurement error.

| Unknown cells and information | Shortest q | Derivation |
|---|---:|---|
| Integers 0,…,B−1, B≥2, exact | n+2 | TWO-034–035 |
| Reals in a known box [−R,R], R>0, exact or stable | 2n | TWO-048 |
| Arbitrary reals, exact | 3n | TWO-024–029 |
| Arbitrary reals, exact, binary reference | 3n at n=12,14 and n≥16, otherwise 3n+1 | TWO-060–062 |
| Arbitrary reals, stable | 4n | TWO-041–044 |
| Stable with e erased and f arbitrarily false sizes | 4n+2e+4f | TWO-052–053 |

There is a separate optimum if readings are expensive. Stable recovery with those errors needs at least s=n+2+e+2f individual sizes and first achieves that count at q=ns (TWO-055). A supplied exact mean changes the error-free length to 3n−2 and the stable length to 4n−4. A noisy total gives 4n−2 for stability (TWO-058–059).

SAMcalc jump inversion turns V into autocorrelation differences (TWO-002). For exact recovery a reference can reveal one reflection component at high lags. A difference filter then isolates a polynomial square with a boundary condition fixing its sign. Below 3n a dimension argument constructs indistinguishable pairs even for unrestricted reference values. For stability, nearly indistinguishable pairs also matter. Their low-lag terms can approximate independent nuisance variables, which costs another n cells. TWO-039 shows why exact injective designs can have polynomial inverses even where no uniformly stable decoder exists.

**Replay from peers/TWO** with `source env.sh` then `python3 -B framing.py`. Compare with framing.log for 25 exact examples. Use marker(n) for the minimum integer span at 3n and reconstruct(n,V) for consistent exact inputs. optimum.py and optimum.log give a separate quadratic-time decoder after inversion and 168 round trips. TWO-050 records the scope of nine Lean declarations. The sections below retain the discovery sequence, beginning with binary data and restricted references. The table points to the final general results.

## TWO · How many fixed bits make averaged observations directional?

The order of a binary string survives averaging over every starting phase when the ring includes a suitably chosen fixed pattern. For n≥5, **two fixed ones need exactly 3n−2 total cells**. This is also optimal among all fixed patterns symmetric between their outermost ones along the fixed arc. In contrast, asymmetric patterns reach the universal lower bound 2n+2 at n=18,19,20. The decoder below uses a coefficient recurrence in place of an exponential dictionary.

| Fixed pattern | Minimum total length | Range |
|---|---:|---|
| One one | 4n−4 | n≥3 |
| Two ones, or optimized over symmetric marker patterns | 3n−2 | n≥5 |
| Arbitrary | 2n+3 | 4≤n≤17 |
| Arbitrary | 2n+2 | n=3,18,19,20 |

The binary results in this table concern one fixed frame, n consecutive unknown bits with every assignment possible, and exact uniform-phase systematic count mean-square errors at sizes 1 through floor(q/2). Cost counts cells. TWO-002 explains how SAMcalc jump inversion supplies D(j)=C(0)−C(j), where C is circular autocorrelation.

## TWO-016 · Sharp lower bound for symmetric markers

Place the fixed ones on a subset M of [−d,0] containing its endpoints, invariant under i↦−d−i. All other fixed cells are zero. The n data cells occupy a+1,…,a+n in the complementary arc. Reverse coordinates as needed to put their midpoint in the first half of that arc. If they straddle (q−d)/2 strictly, two singleton payloads are interchanged by this reflection and cannot be distinguished. Consequently a+n≤(q−d)/2.

If q≤3n−3, this forces d+2a≤n−3. Put a copy of the markers reflected by i↦2a+3−i inside the data. It fits in [2a+3,2a+3+d]⊆[a+1,a+n]. Add one more bit at a+1 in one word and at a+2 in the other. Reflection swaps these two words, giving identical measurements. This establishes the length bound by an explicit ambiguity. Examples in collisions.py and collisions.log at n=10,13 motivated this construction.

## TWO-017 · Two markers attain the bound

Take q=3n−2, d=n−2, markers at 0,d and data x₁,…,xₙ at d+1,…,d+n. All remaining bits are zero. For n≥6 the weight w≤n+2≤q/2 follows uniquely from ΣD=w(q−w). Thus C=w−D. Form the polynomial B with coefficients (1,x₁,…,xₙ,0,0) in ascending order through L=n+2 and its reversal R=z^L B(1/z). The marker at zero reads mirror sums S=B+R since q=2d+L. The other contributions at positive lags are the internal correlations of B, supported at distances ≤n and their negatives.

At lag n the internal contribution is xₙ and the marker reads x₂+xₙ. Thus C(n)=x₂+2xₙ decodes both bits. Set S₂=S_{L−2}=x₂+xₙ. At i=3,…,L−3 both directed distances d+i and q−d−i exceed n, so Sᵢ=C(d+i), including the doubled central bit when applicable. The endpoints are S₀=S_L=1. The two missing equal entries S₁=S_{L−1} follow from ΣS=2(w−1).

The product H=BR now follows by subtraction. H_L=w−1 and for j=1,…,n, H_{L−j}=C(j)−S_{j−d}, taking negative indices as zero. H₀=H₁=0. Since B₀=1 and R₀=0, recover in increasing order

    Rᵢ = Hᵢ − Σ_{j=1}^{i−1} Bⱼ R_{i−j},      Bᵢ = Sᵢ − Rᵢ.

This costs O(n²) integer operations and O(n) space after inversion. For n=5 use the 32-entry profile dictionary, whose injectivity is checked by twofixed.py (line n=5 in twofixed.log). The same search at n=4 finds q=11, d=1, a=1, optimal by TWO-005.

twodecode.py and twodecode.log check all 65,472 payloads at n=6…15. At each length payload integer 43 also goes through sampling_error and jump_correlations, with jumps checked against D and the exact vectors retained. Run source env.sh then python3 -B twodecode.py. badmirror.py and badmirror.log retain an initial indexing failure when reflecting the half profile. The corrected code reverses the first floor((q−1)/2) positive lags, omitting the even antipode.

## TWO-018 · How the construction shortened

The initial q=3n+5 version uses B=(1,x₁,…,xₙ,0) of degree bound L=n+1 at d=n+2 and q=2d+L. All mirror sums are clean. At d=n−1, q=3n−1, C(n)=x₁+2xₙ and interior sums remain clean. Both follow by the same recurrence for n≥5. double.py and double.log test d=n−k, k=1…6 through n=15, retaining small-length collisions including n=3 at k=1. At k=2 the frame length with that original reversal convention is 3n−3 and fails. TWO-017 changes the reversal length by one to restore orientation and attain the bound.

## Asymmetric frames

One binary ring can report the order of an unknown bit string even when every measurement averages over starting phase. Append a known binary suffix and measure only systematic count mean-square errors. **For 18 unknown bits, 20 fixed bits suffice and are necessary.** The suffix 00010010010101110010 distinguishes all 262,144 inputs. The minimum total length for 4 through 17 unknown bits is 2n+3. At 18 it drops to 2n+2, attaining the general lower bound. The smaller case n=3 also attains that bound. A single fixed one instead costs 4n−4 total cells and gives a simple direct decoder.

The task fixes the suffix before seeing any answers, permits every n-bit payload in order and minimizes cells for exact identification from a single profile. The arbitrary-suffix decoder may precompute a dictionary of 2^n profiles, O(q 2^n) stored integers and O(q² 2^n) elementary bit inspections by direct counting. Lookup follows the common jump inversion. No minimum decoding-time claim is made. The finite optimum uses the derivations in TWO-002,006–008 and the searches in TWO-005,008–010.

## Single-marker result

A single extra one, with enough zeros around it, converts phase-averaged count errors into a directional readout. For every n≥3 the shortest circular frame with one fixed one, one contiguous n-bit payload and all remaining entries zero has **q=4n−4** cells. Use marker 0 and payload positions n−1 through 2n−2. The observations are the exact uniform-phase systematic count mean-square errors V(m) for m=1 through q/2. Even allowing all positive integer sample sizes cannot shorten this frame within the stated class. Cost here counts cells, with one fixed frame and arbitrary binary input, requiring unique oriented recovery.

## TWO-001 · Why the length is sharp

Write C(d)=Σᵢ xᵢ xᵢ₊d with indices modulo q. The reconstruction below supplies C(0)−C(d). Weight w=C(0) follows from V(1)=w(q−w)/q² since w≤n+1≤q/2. At distances n through 2n−2 no two payload cells meet, so C(d)=x_d except at q/2 where C(d)=2x_d. Subtract these bits and the marker from w to obtain x_{n−1}.

Conversely orient the ring so the shorter gap from the marker to a payload endpoint has distance g. The payload occupies g through g+n−1. If it crosses the antipode strictly, two positions are negatives of one another and singleton payloads there are reflections. Otherwise g+n−1≤q/2. A shorter ring forces g≤n−2. The distinct supports {0,g,2g+1} and {0,g+1,2g+1} are both allowed and are reflections about (2g+1)/2. Reflection preserves every count MSE by uniform phase. This lower bound uses genuine binary collisions.

## TWO-002 · Why the measurement inversion works at every length

View x as a periodic step function on cells [i/q,(i+1)/q). Count at phases t+j/m for j=0,…,m−1, t uniform on the circle. Period 1/m and breakpoints on the 1/(mq) grid give exactly the q phase counts of SAMcalc 4.0.0 sampling_error (samcalc_v4_0.py lines 5009–5022). Write yᵢ=xᵢ−xᵢ₋₁ and A(r)=|Σᵢ yᵢ exp(−2πiri/q)|². Integration over cells gives Fourier coefficients of x at k≠0 equal to the jump transform divided by 2πik. The count keeps multiples of m with multiplier m. Parseval therefore gives

    2π² V(m) = Σ_{a≥1} A(am)/a²,
    A(m) = 2π² Σ_{a≥1} μ(a) V(am)/a².

The second line follows by absolute convergence and the divisor sum of Möbius μ. Both arrays are even and q-periodic with value zero at residue zero. Hence floor(q/2) samples suffice. Inverse discrete Fourier transform gives J(d)=Σᵢ yᵢ yᵢ₊d. Expanding the first line with ΣJ=0 and Σ cos(2πat)/a²=π²(t²−t+1/6) on [0,1] gives precisely the jump_correlations matrix (lines 5429–5439), coefficient −r(q−r)/(2q²) per oriented lag with r=md mod q. The inversion applies linearly to any even zero-sum J, giving nonsingularity. Recover C via J=2C−C(previous)−C(next), C(1)=w−J(0)/2.

## Evidence

Run 122 TWO, version.txt, menu.txt, env.sh. Run `source env.sh && python3 -B verify.py` to reproduce verify.log. The direct SAMcalc API supplied all phase MSEs and the exact jump inverse. The script memoizes only repeated identical inverse matrices. Custom framing, recurrence and collision generation fill the missing oriented single-marker decoder. All 1,016 inputs at n=3…9 recovered with every C entry independently checked. All 763 shorter placements in those lengths yielded an explicit equal-MSE pair. At n=5, observations (3,4,5,8,15,4,13,16)/16 returned jumps (−3,0,0,1,−2,1,1,−2) and payload 10110. No controller control_outcome attaches to direct API calls.

## TWO-003 · Correct noisy measurements before inversion

For any binary ring let N_j denote the q phase counts for size m. Their sum is mw. Since each square agrees with its base modulo two,

    q² V(m) = q Σ N_j² − m²w² ≡ qmw − m²w² (mod 2q).

Thus known weight gives lattice spacing 2/q and independent absolute errors strictly below 1/q can be corrected by nearest rounding before any matrix inversion. For the optimal frame, V(1) spacing is at least (2n−5)/q² between admissible weights. Error below (2n−5)/(2q²) therefore suffices without a weight channel.

A stronger decoder scores each candidate weight using its exact V(1) and the nearest allowed residue at every other size. With R(w,m)=qmw−m²w² and ||·|| the distance to 2qℤ, define

    B=min_{1≤u<v≤n+1} max{(v−u)(q−u−v), max_m ||R(u,m)−R(v,m)||}.

Errors below B/(2q²) isolate the true weight by minimizing the largest discrepancy. Here B≤q using u=1,v=2, so subsequent lattice rounding is safe. This preprocessing is O(n³) integer operations once per frame length and O(n²) comparisons per read. No residue decoder appears in the supplied menu. Run `python3 separation.py` for separation.log (n=3…40). At n=5 the guarantee rises from 5/512 to 16/512. This is a lower bound on separation, since residue choices need not be jointly realizable.

## TWO-004 · Initial questions followed up in TWO-005–018

Determine the sharp worst-case error radius using the jointly attainable profiles. Compare B against the actual closest pair in the sup norm, and test how much shorter a frame can be with several fixed binary ones.

## TWO-005 · Shorter frames with an arbitrary fixed binary suffix

Keep n free consecutive bits and allow any fixed binary pattern on the remaining k cells. Independent exact enumeration in frames.py (run python3 frames.py, output frames.log) finds minimum q=8 at n=3 and **q=2n+3 for every n=4…10**. Examples in order of n are 00010, 0000110, 00001001, 000110010, 0000101001, 00001010110, 000010001001 and 0000100010110. The last uses 23 cells instead of 36.

The search compares tuples C(0)−C(d), equivalent by TWO-002 to all the MSEs. Bit rotations and popcounts implement the comparison independently. Complementing all bits and reversing all bits preserve collision existence, so test only suffixes starting with zero in the smaller orientation. Palindromes always collide under reversal of payload. Increase k from 1 until the first success, testing all payloads or stopping a candidate on its first duplicate. No native arbitrary suffix optimizer appears in the menu.

## TWO-006 · Correction and lower bound

A preliminary board argument counted two palindrome overlaps as independently adjustable. They share one reflection axis. When both ends overlap around distinct axes of the same reflection the two fixed intervals cover the circle, leaving no free cells. The general 2n+3 claim is withdrawn.

A valid sufficient collision criterion uses one palindromic prefix of length a≤k with n−k+a≥2. Put fixed bits at 0,…,k−1 and reflect by i↦a−1−i. The reflected fixed interval overlaps exactly on the prefix. Copy fixed values into its reflected part. The remaining n−k+a consecutive cells reverse onto themselves, so unequal endpoints give distinct admissible reflected words. Reversing the frame gives the suffix criterion too. In particular k≤n−1 fails by a=1. At k=n, some end admits length ≥2. If the first two bits differ, the first return of the first bit yields a palindrome, or the opposite end is constant for n−1 cells. Thus q≥2n+1 for n≥3. Whether 2n+3 persists beyond the enumerated range is open.

## TWO-007 · Improve the bound to 2n+2 by a shifted complement

At k=n+1, either an end has a palindrome of length ≥3, or both end pairs are constant. Indeed an unequal pair gives a first return of length ≥3 or a constant opposite run of length n. In the remaining case rotate the word by n−1 places and, if the two constant pairs differ, complement every bit. The fixed interval and its translate overlap in exactly two cells, where the pairs match after that operation. Assign the original free cells that translate into fixed cells accordingly. One original free cell remains unconstrained because n−1 fixed cells receive free bits. Changing just this cell cannot leave both words invariant under the shifted operation, since a singleton difference moves. Thus some allowed word has a distinct allowed image, and complementation preserves count variance. This leaves a one-cell gap to the observed formula.

## TWO-008 · Filtering at the remaining length

For q=2n+2, k=n+2, a rotation by n has a two-bit overlap. If the two end pairs match up to complement, the permitted assignment is unique for this shifted equality on fixed sites. If its image differs we have a collision. Invariance would make the word periodic with period dividing gcd(2n,2n+2)=2 by applying the operation twice. Such a fixed block admits a reflection collision for k≥6 by a palindromic prefix of length 5. Thus for n≥4 only mixed end pairs need consideration.

Normalize the constant pair to 00 on the left by reversal and complement. Reject any end palindrome or reverse-complement palindrome of size ≥4 by TWO-006 (for reverse-complement use reflection with complement and equal free endpoints). Reject matching or complementary initial and terminal blocks of length j≥3, j<k, by shifting k−j places as in TWO-007. The overlap is exactly j and j−2 free sites remain. This filter leaves 1,0,11,20 candidates at n=11,12,13,14 respectively. Every survivor collides. For example 0001100110010 at n=11 collides on payloads 00100011001 and 00110010001. Thus q≥2n+3 throughout 4≤n≤14. TWO-009 supplies attainment.

See survivors.py and survivors.log (counts through k=20), check.py and check.log (exact collisions through k=16, using the same profile as frames.py). At n=3 the filter is exploratory only. Exhaustive TWO-005 establishes that case.

## TWO-009 · Attainment through n=17

upper.py and upper.log supply suffixes of length n+3 at n=11…17. The search uses preliminary filters for speed, claims only positive witnesses, and checks 2^n distinct profiles directly per accepted suffix. Combined with TWO-005 and TWO-008 the exact minimum is 2n+3 at n=4…14. For n=15…17 the minimum lies in {2n+2,2n+3}. At n=17 suffix 00001000100011111001 succeeds on 131072 oriented inputs.

## TWO-010 · The exceptional length 18

The conjectured continuation of 2n+3 fails. At n=15,16,17 the TWO-008 filters leave 53,108,247 candidates. All collide. At n=18 they leave 504 candidates, 486 with explicit collisions and 18 injective in the normalized search. This settles the one-cell gap in TWO-009 and supplies a counterexample to extrapolation. The two-bit-overlap and palindrome filters apply to all binary suffixes after complement and reversal. A fixed suffix of length zero trivially fails by rotation.

Repeat in this directory with

    python3 candidates.py > candidates.txt
    g++ -O3 -march=native test.cpp -o testframes
    ./testframes < candidates.txt > test.log
    source env.sh
    python3 -B certify.py > certify.log

candidates.py implements the TWO-008 exclusions. test.cpp enumerates every payload in Gray order until a duplicate, comparing full byte strings of directed one-to-zero pair counts at each distance. Hash collisions are resolved by string equality. test.log records decimal payload pairs or SUCCESS. certify.py checks the 894 collision pairs via frames_local.py and rechecks the lead suffix independently by counting all ordered pairs of ones, with no bit rotations. It returns 262144 unique profiles. For payloads 0,1,12345,262143 it additionally computes all 19 SAMcalc MSEs and recovers the jump vector exactly, checking against second differences. See certify.log for the actual vectors. The exhaustive search is a custom discrete optimizer using the TWO-002 equivalence, outside the supplied API. The engine cross-check covers four payloads at this length.

TWO-011 tests extension by insertion. Reflection pruning alone cannot decide injectivity, as the 486 surviving collisions show.

## TWO-011 · One-bit extensions

At n=19 the minimum is again 2n+2. Of the 388 distinct suffixes generated by inserting one bit anywhere in the 18 normalized successes, exactly 000110100000110011101 and 000110101100111111101 distinguish all 524288 inputs apiece. All 46 one-bit extensions of these two collide at n=20. This excludes only that extension family. Reproduce with python3 extend.py > extend.txt and ./testframes < extend.txt > extend.log, then repeat with extend20.py, extend20.txt and extend20.log. TWO-012 resolves n=20.

## TWO-012 · A second break in the pattern

The n=20 minimum is 42. Suffix 0001010010000011001101 succeeds on all 1048576 payloads. Expanding beyond the failed insertion family was decisive. full20.py generates 2176 survivors under TWO-008, and first.cpp stops at the first success (line 440 of full20.log). Rebuild with python3 full20.py > full20.txt, g++ -O3 -march=native first.cpp -o first and ./first < full20.txt > full20.log. No count of all successes is inferred.

## TWO-013 · A cancellation law for count variance

The lattice guarantee TWO-003 leaves room. For the single-marker frame an exact pair calculation supplies an upper bound for the worst-case separation. Let t=m/q, a=m/4, f(x)={x}(1−{x}) with braces denoting fractional part. Compare all payload bits one to the same payload with the first two bits cleared. Their variance difference is exactly

    ΔV(m) = f(a+2t) − f(a).

To see this, rescale the phase circle to unit grid spacing. The count on [u,v) is the number of shifted integers therein, of variance f(v−u) since the two possible counts are consecutive integers of mean v−u. Counts on [0,t) and [s,e) have twice covariance f(t−s)+f(e)−f(t−e)−f(s) by polarization of interval increments. Here the marker is [0,t), e=2a+t, and the payload starts at a or a+2t. Subtracting the two total variances cancels every term except the displayed difference.

Hence the sup distance is 1/4 for odd n and 1/4−1/[4(n−1)²] for even n. For m divisible by four the magnitude is 1/4−(2t−1/2)². For m congruent to two modulo four it is min(2t,1−2t)², bounded above by the same parabola. For odd n take m=n−1. For even n take the nearest multiple of four to n−1, at distance one. Odd m gives at most 3/16 since f(a)=3/16. This upper bound on minimum separation is checked for n=3…50 in pair.py and pair.log.

## TWO-014 · The explicit pair ceases to be closest

mindist.py and mindist.log exhaustively compare exact SAMcalc MSEs using integer q² scaling, rejecting a pair as soon as one coordinate reaches the incumbent. The exact minimum sup distances at n=3…10 are 1/4, 2/9, 1/4, 6/25, 1/4, 12/49, **31/128**, 20/81. At n=9 payload integers 30 and 510 beat TWO-013. Half these distances are the sharp open error radii for arbitrary uniform absolute errors by nearest-profile decoding and midpoint ambiguity. The lattice bound B/q² is strictly below the true minimum throughout these lengths. Run both scripts under env.sh with python3 -B. The all-length minimum remains open.

## TWO-015 · Exact noise distances extended

distances.cpp and distances.log repeat TWO-014 using the exact integer matrix of TWO-002 for q²V and bit rotations. The algorithm visits every unordered pair, ending comparison once any coordinate reaches the current best, promoting that coordinate for later comparisons. For n=11…17 the respective minimum numerators over q² are 400,464,576,672,784,864,1024. The values for n=3…10 agree with direct SAMcalc. Payloads here are least significant bit first. jsparse.py and jsparse.log give the explicit pairs and every changed jump coefficient. At n=12 and 16, filling the first four positions changes the positive half of J by +1 at 3,n+2 and −1 at 6,n+3. These cases also beat TWO-013. Rebuild with g++ -O3 -march=native distances.cpp -o distances and ./distances > distances.log, then python3 jsparse.py. This is a finite search, with the general sharp radius open.

## TWO-019 · Two unit markers for signed analog frames require exactly 3n+3 cells for n≥12

Replace the n bits by arbitrary real cell values. Count means the sum sampled, with variance over uniform phase. Use two fixed unit cells and zeros elsewhere. This changes the sharp total length from 3n−2 to **3n+3**. The same analog threshold holds over the rationals.

For sufficiency use the marker at zero and B=(1,x₁,…,xₙ,0) starting at d=n+1, with q=3n+3 and L=n+1. Since C(d)=1 there is no missing offset, C(0)=1+D(d). The marker reads Sᵢ=C(d+i) for i=0,…,L. The product H has H_L=C(0)−1 and H_{L−j}=C(j) for 1≤j≤n, H₀=0. Apply the recurrence in TWO-017. This requires no amplitude bound or mean observation.

### TWO-020 · Collision criterion on a short block

For necessity TWO-016 already excludes q≤3n−3. In its coordinates shift data to 1,…,n with markers at −a and −b, b=d+a, 0≤a<b, a+b≤q−2n. First, if b≤n−3, TWO-016 need not apply directly, but the following stronger argument handles all b<n−1.

Use two payloads v+h/2 and v−h/2. Their autocorrelation difference equals the symmetric cross correlation of h with the marker vector plus that of h with v. A constant difference over all lags is invisible by TWO-002. Call lags n through q−n high. Only marker terms occur there. We seek h making these terms constant λ. Low lags 0 through n−1 then require n linear equations in v.

Write P(z)=Σ hᵢ z^{i−1}, V analogously, and use * for reversal through n−1. The low map is the middle and upper coefficients of PV*+VP*, a palindrome through 2n−2. When P has degree n−1 and gcd(P,P*)=1 this map is bijective. A kernel element requires P dividing V, then V=cP and c=0. If the gcd is z+1 the image is exactly the palindromes vanishing at −1. Indeed V=(P/(z+1))(c+dz) in the kernel forces c+d=0. Thus the kernel has dimension one. At even q this one compatibility condition holds automatically. The desired constant on the circle has zero alternating sum, and so does the marker cross term since P(−1)=0. After high cancellation the low residual therefore has zero alternating sum, exactly the polynomial condition up to sign.

For b<n−1 choose h supported just at position 1 with value one. All marker distances are below n so λ=0. The low map reads twice v₁ and each remaining vᵢ once, hence is bijective.

### TWO-021 · Construct a high-lag solution in every remaining geometry

Set q=3n+e, b=n+B. Then −1≤B≤e≤2 and 0≤a≤e−B. If e=B≥0 then a=0. Reflection fixing −b sends zero to q−2b=n−e. Include a data one there and use singleton 1 versus n−e−1 as the remaining data ones. These reflected words collide.

In the remaining cases set λ=1, put h outside 1,…,n equal to zero, and impose for t=0,…,floor((n+e)/2)

    h_{t−B} + h_{n+e−B−t} + h_{n+t−a} = 1.

These are precisely the marker terms at lag n+t. The fourth index 2n+e−a−t exceeds n. Opposite lags agree. Put N=n+e−2B. For t≤B the first index is absent. The following tail choices satisfy those rows.

- B=−1 has no initial rows. Set hₙ=1.
- B=0 has e=1 or 2. Set hₙ=1 and h_{n−a}=1, assigning the same value when a=0.
- B=1 has e=2. For a=0 set hₙ=1. For a=1 set hₙ=1/2 and h_{n−1}=1.

For t>B write i=t−B, increasing from 1 to floor(N/2). Set unspecified entries above floor(N/2) to zero. Solve hᵢ from the displayed equation, dividing by two when i=N−i. The near-marker index n+t−a, whenever present, lies in the tail. The sum P(1) is positive because the first floor(N/2) positions start with one apiece except for a possible central half, and each prescribed tail value reduces that sum at most twice while itself contributing once. There are at most two units of prescribed tail mass.

Now vary h_p by u and h_{N−p} by −u, p=floor((N−1)/2). Neither position is in the prescribed or near-marker tail for n≥12. This preserves every high equation. The polynomial variation A=z^{p−1}−z^{N−p−1} has A*=−z^{n+1−N}A as Laurent polynomials. Thus all common nonzero roots of P+uA and its reversal lie among the finitely many roots of P*+z^{n+1−N}P, nonzero as a polynomial after clearing powers since its value at one is positive. Each such root with A nonzero rules out at most one u. The only nonzero roots of A are 1 and, for N even, −1. One is excluded by the sum. A root at −1 can be made simple by avoiding at most one more u since A has a simple root there, and N even implies q even. Zero cannot be a common root since hₙ≠0. Choose any rational u outside this finite set. TWO-020 now supplies rational v and a collision. This completes the lower bound including the even-length compatibility case.

## TWO-022 · Exact signed witnesses and engine checks

Run source env.sh, then python3 -B on each named script. The menu has no two-marker frame search or signed version of sampling_error (it rejects nonbinary inputs). Signed phase sums are formed explicitly over exact fractions. SAMcalc 4.0.0 supplies the native rational matrix inverse _inverse (line 2691) and jump_correlations. signeddecode.py and signeddecode.log check all 20 signed round trips from random seed 122 at n=5,12,13,20. wrongsign.py and wrongsign.log record the initial sign mistake for D(1). The corrected expression is D(1)=J(0)/2, including the antipode only once in the zero-sum reconstruction.

analog.py and analog.log explored candidate tails for TWO-021 at n=16…19. A dash in this preliminary screen meant the limited integer tails and nonvanishing tests missed that case. TWO-021 uses the reflection branch, half units and the compatible singular case instead. signed.py and signed.log solve all 153 nonreflection branches of TWO-021 for n=12…20, checking every correlation difference equals one. There were 148 full solves and five minor solves, with 38 singular trial matrices including retries. The first full and first minor examples retain exact paired inputs, identical directly computed phase variances and native jump returns. Singular trials were internal solver attempts with no declared native controls.

## TWO-023 · Complete signed minimum including the short exceptions

| Unknown signed cells | Minimum total length with two fixed unit cells |
|---|---:|
| 3,4 | 3n+1 |
| 5,6 | 3n+2 |
| n≥7 | 3n+3 |

For the finite lower bounds, TWO-016 and the b<n−1 construction reduce the check to the small triples (e,B,a) from TWO-021, additionally requiring a<b. For n=3,4 use tiny.py and tiny.log at e=−1,0. Each row gives two signed rational inputs with identical D. At n=5…11 the e=B≥0 reflection still applies. For the remaining 119 geometries small.py and small.log find 101 collisions directly, with 18 outside this first search. fill.py and fill.log supply 16 further exact pairs using free coordinates in the high system, seed 122, and independent checks of all autocorrelation differences. The two remaining cases attain the smaller lengths below. For n=3,4 tiny.log also retains exploratory trials above the lower-bound range. An unresolved trial on a longer frame gives no classification of that particular frame. The search uses exact SAMcalc inverses of independent minors. Reproduction needs small.log before fill.py.

For short-width sufficiency the table uses coordinates of TWO-020. W is the full midpoint plus its reflection about (n+1)/2. Its fixed arc is listed in order n+1 through q (residue zero last).

| n | q | a | b | W on fixed arc | period p |
|---:|---:|---:|---:|---|---:|
|3|10|1|2|0110110|3|
|4|13|1|3|010101010|2|
|5|17|1|4|010010010010|3|
|6|20|2|5|00100100100100|3|

If two inputs collided the high marker cross terms would be constant. In each row the following expressions would all be equal.

- n=3 gives h₁+h₂, h₂+h₃, 2h₃.
- n=4 gives h₁+h₃, h₂+h₄, h₃+h₄.
- n=5 gives h₁+h₄, h₂+h₅, h₃, h₄+h₅.
- n=6 gives h₁+h₄, h₂+h₅, h₃+h₆, h₄+h₆, 2h₅.

Each system forces a palindrome h. Reflection of the second cross term then makes the full autocorrelation difference at lag j equal to Σ hᵢ W_{i+j}. Thus Zⱼ=W_{j+p}−Wⱼ satisfies Σ hᵢ Z_{i+j}=0. The fixed arc provides at least n−1 consecutive zeros of Z. A nonzero h would propagate them around the whole ring using its last nonzero coefficient. Since p and q are coprime, W would be constant, contradicting the table. This supplies injectivity without assuming rational inputs. Together with TWO-019–021 and the finite witnesses it gives the exact table. The short-case argument certifies uniqueness, with no runtime claim for solving those inverse systems.

## TWO-024 · Universal signed lower bound, arbitrary fixed pilot

Even allowing **any real pattern** in the fixed arc, one needs at least 3n cells to distinguish every real n-vector by a single variance profile. TWO-027 attains the bound, and TWO-060 determines when fixed zeros and ones suffice. This strengthens the geometric reflection argument, which used symmetry of the markers.

Here are the details. For q<2n the single-end reflection in TWO-006 applies to arbitrary fixed values (or use rotation for an empty fixed arc). Assume 2n≤q≤3n−1. Index data from 0 to n−1, write M for the fixed arc of length q−n and put R=q−2n. Use the midpoint criterion TWO-020. Let K be the space of differences h for which

    L_t(h)=Σ_{i=0}^{n−1} h_i (M_{t+i}+M_{R−t+i})

is constant λ on 0≤t≤R. These are the high lags n+t. Symmetry gives dim K≥k=2n−floor(q/2). At low lags let T(h) be the palindrome of length 2n−1 representing λ minus the marker cross terms, indexed by lags −(n−1)…n−1. Extend M by zero outside the fixed arc when using this formula at those lags. We need a nonzero h with T(h) in the image of PV*+VP*, P the polynomial of h.

### TWO-025 · Common factors and rank

Use homogeneous binary forms of the specified degree so that reversal swaps the two variables and leading or trailing zeros retain their multiplicities. For nonzero P of degree n−1 put G=gcd(P,P*) of degree g with G*=εG, ε=±1. The low image consists **exactly** of palindromes divisible by G. Indeed the kernel consists of V=(P/G)U with U of degree g and U*=−εU by coprimality. Counting symmetric and antisymmetric coefficient pairs shows the codimension within the n-dimensional palindrome space is

    c(G)=ceil(g/2) for odd g,
    c(G)=g/2+[ε=−1] for even g.

This equals the codimension of palindromes divisible by G, giving equality by inclusion. For q even and G divisible by the factor at −1, one compatibility constraint is automatic by alternating summation as in TWO-020.

Start with W=K and take G the common gcd of all P,P* for P in W. Impose G dividing T(P) linearly on W. If its common gcd grows, repeat. Conditions nest by divisibility, so total dimension loss is at most c(G) for the latest G, with the one automatic saving when applicable. For that saving even across several steps, before the first introduction of the root −1 the earlier palindrome subspace contains forms nonvanishing there (use a complementary form of reversal sign ε without that root). Thus the first introduction saves one independent evaluation. For l=n−g one obtains

    dim W ≥ k−c(G)+[q even and G(−1)=0] ≥ ceil(l/2).

For even n use k≥n/2+1. For odd n and odd q use k≥(n+3)/2. For odd n and even q use k≥(n+1)/2 and note that an antisymmetric even-degree G vanishes at −1. These bounds also ensure the procedure never empties W. Strict gcd increases terminate.

### TWO-026 · Why equality in the dimension count still gives a collision

At termination divide W by G, yielding degree l−1 forms U with no common factor shared by all U and U*. If some U is coprime to U*, the preceding image test finishes. If a pair U,V has UV*−VU* nonzero, every common projective root of U+tV and its reversal lies among the finitely many roots of this determinant. More precisely choose U nonzero, then a generic V avoiding simultaneous zeros at the finitely many common roots of U,U*, while keeping the determinant nonzero. This is possible by finite avoidance over the reals. Each determinant root excludes at most one t. Hence a coprime choice exists.

The remaining case has one fixed reversal ratio for the whole space. Factor one U as A times its reciprocal gcd, so A,A* are coprime. The ratio forces every member to be A times a form of one fixed reversal sign, by cross multiplication. Antisymmetric factors would give a common root at 1, and symmetric factors of odd degree a common root at −1. Thus the factors are palindromes of odd length m. Their dimension is at most (m+1)/2. Since dim W≥ceil(l/2) and m≤l, equality holds, with m=l for odd l and m=l−1 for even l. **Every** palindrome S of length m occurs, and P=FS with F=GA.

Set f=n−m+1, the length of F, and define

    Y_t=Σ_{i=0}^{f−1} F_i (M_{t+i}+M_{R+m−1−t+i}).

Then L_t(FS)=Σ S_j Y_{t+j} by reversal of S. The central singleton S forces Y constant on the central R+1 positions of 0…R+m−1. Each successively wider symmetric pair forces the same value one position farther at both ends, since the other term is already fixed (R≥1). For R=0 this exceptional step is unnecessary. k=n at R=0, and the full K has G=1 and contains a monomial coprime to its reversal.

Write y for the constant. Then λ(FS)=yΣ S_j. The residual y−Y_t vanishes on that entire interval. On negative indices −(n−1)…−1 and the corresponding opposite lags only, it represents a centered shorter array. To see this, take its circular length-q vector with t indexing lag n+t. Its support is confined to lags −(n−m)…n−1. Convolving with the reflected S moves the left endpoint back by m−1 without wrapping beyond the low range. Hence in increasing lag order T(FS)=S T₀ for a single homogeneous form T₀ of degree 2n−m−1. Since G divides T(FS) for every S and the full palindrome space of odd length has no common factor, G divides T₀. Therefore GS=gcd(FS,(FS)*) divides T(FS). The image criterion again supplies a collision. All arguments are algebraic and work over the rationals for rational markers.

## TWO-027 · Exact optimum 3n with designed fixed values

For any n≥3 there is an explicit integer pilot pattern on 2n fixed cells recovering n arbitrary real cells from variance alone. Here pilot means fixed values on the rest of the ring. They never modify the input cells. Together with TWO-024–026 this gives the exact minimum q=3n even among arbitrary real pilots.

Use reflection about the center of the data block. For any proposed collision, write h for the difference, X for the midpoint of the full words, and h⁺,h⁻ for its symmetric and antisymmetric components (half sum and half difference with the reflected vector). Define X⁺,X⁻ in the same way. The difference of autocorrelations at lag j is

    2 Σ_i (h⁺_i X⁺_{i+j} + h⁻_i X⁻_{i+j}).

It must equal one constant λ. At high lags only the known X values occur.

**Even n.** Index data by 0,…,n−1. At position n+i, 0≤i<2n, put

    M_i = 2i−(2n−1) + [i=n−1 or i=n].

The ramp is antisymmetric and its contribution at every high lag n+t is constant since Σh⁻=0. For the symmetric spike pair, constancy implies h⁺_{n−1−t}+h⁺_{n−t}=c for t=0,…,n, taking out-of-range entries zero. From the right this gives c,0,c,0,… and from the left boundary h⁺₀=c. Even length forces c=0. Thus h is antisymmetric. The convolution with X⁻ is constant. Apply a second forward difference in j. The resulting second differences of X⁻ vanish at 2n−2 consecutive positions on the fixed ramp. By the propagation lemma in TWO-023, if h were nonzero these differences vanish everywhere. A periodic affine sequence is constant, contradicting the ramp.

**Odd n=2r+1.** Use data positions −r through r, and at fixed positions r+1≤x≤q−r−1 put

    (2x−q)² + (−1)^x + [r≥2 and x≡±(2r−1) mod q].

The alternating term is antisymmetric since q is odd. It contributes zero at high lags by antisymmetry of h⁻ about zero. The symmetric quadratic contributes a constant plus (2j−q)²Σh⁺ᵢ before the leading factor two. At j=n+t with t=r−1,r neither spike is reached. These two equations force Σh=0. The full circular sum of autocorrelation differences is 2Σh ΣX, so λ=0. The same two equations now force Σ i² h⁺ᵢ=0. For 0≤t≤r−2 only the positive spike contributes an extra h⁺_{−2−t}. These entries vanish, leaving at most the symmetric triple at −1,0,1, killed by the two moments. Hence h is antisymmetric. Now apply the two-step difference X⁻_{i+2}−X⁻_i, zero throughout 2n−2 consecutive fixed positions. Propagation forces global period two if h≠0, contradicting the alternating segment on an odd circle. This argument covers r=1 with no spikes.

## TWO-028 · Near-optimal binary pilots for real signals

If fixed values must be binary, take p=2 for even n and p=3 for odd n, q=3n+p−1. With data 0,…,n−1, set M_i=1 precisely for 0≤i≤n−1 with i congruent to n−1 modulo p, and zero on the rest of the fixed arc. Compare the high equations at t and t+p for t=0,…,n−1. The forward pilot loses h_{n−1−t} and the reversed pilot gains h_t. Thus h is symmetric. The fixed arc of X plus its reflection is the period-p comb continued across the center. By the same recurrence it would be globally p-periodic. Since gcd(q,p)=1 this is impossible. Thus binary pilots suffice within one or two cells of the real optimum. TWO-032 improves the odd case and TWO-060 settles the gap.

alt.py, alt.log, odd.py and odd.log retain preliminary rational rank checks using SAMcalc _inverse for symmetric/antisymmetric high constraints. The p=3 mode 1 and even alternating patterns led to the difference argument above. The irregular mode 0 lists in odd.log are finite tests of a different sign layout. The direct period argument supersedes the rank scans.

## TWO-029 · Quadratic-time exact decoder after jump inversion

A constructive advantage of the optimal pilots is that the inverse needs no enumeration. For exact consistent observations, after TWO-002 recovers D, use O(n²) field operations, O(n) working scalars and one positive square root. These counts treat field operations as unit cost and exclude the common measurement inversion. Precompute the fixed autocorrelation once or include its O(n²) cost in each read. The algorithm returns the unique payload. No optimal runtime claim is needed.

Let b_t=−D(n+t)−C_fixed(n+t), with the data zeroed for C_fixed. This equals the high marker cross contribution minus C(0). In TWO-028, (b_{t+p}−b_t)/2 gives the antisymmetric part of the data. In the even TWO-027 design the reversed symmetric part z satisfies z_t+z_{t−1}=u+(b_t−b₀)/2 with z_{−1}=z_n=0. The unknown u has coefficient one in the final row after recurrence, so solve it from z_n=0. In the odd design the sum of data is (b_{r−1}−b_r)/16. The total weight w therefore supplies C(0)=(w²+ΣD)/q. The symmetric second moment is (b_r+C(0)−2Σdata)/8. Subtract the known quadratic contribution from each remaining high equation and divide by two to read the symmetric outer entries at offsets ±(2+t). The total and second moment supply the central triple.

The known component extends over the pilots by symmetry projection. Subtract its autocorrelation from −D. Cross terms of opposite parity cancel. What remains is the autocorrelation of the other component U up to a constant. Filter U by a forward stencil a equal to (1,−2,1) for the ramp, (1,0,−1) for the alternating design, or the p-step difference for the binary comb. For p equal to stencil span the filtered sequence Y is supported at starts −p through n−1. Its autocorrelation at d is the sum over j,k of aⱼaₖ times the residual at d+k−j. The unknown constant cancels. With L=n+p we have q≥2L−1, so these give ordinary aperiodic correlations. Reversing the stencil and U shows Y is symmetric for the odd quadratic design and antisymmetric in the other two designs.

In increasing start order encode Y as a polynomial. Its product with the reversal is thus its square times that known sign. Recover its coefficients up to simultaneous sign by the first nonzero square coefficient and then triangular convolution (each new coefficient has multiplier twice the leading nonzero value). Leading zeros are allowed. Starting from the known fixed portion of U, propagate each sign through the stencil and check the final p outputs. Both signs cannot pass because the sum of two solutions would be annihilated by the stencil on the circle, hence constant for the ramp or periodic for the other designs, incompatible with twice the fixed pattern. The same reasoning excludes Y=0. Add back the known projection.

Run source env.sh and python3 -B optimum.py. optimum.log records 168 exact round trips (two designs × 14 widths × six inputs, n=3…13,18,19,20). It includes zeros, constants, ramps, alternating signs, seeded rationals and isolated negative inputs. SAMcalc 4.0.0 jump_correlations and isqrt_floor perform the inverse and square-root steps. The direct phase-sum loop covers signed input unsupported by binary sampling_error. Full inputs, MSEs, reconstructed D and outputs are in each row. Only the native matrix inverse is memoized by its full operands.

## TWO-030 · Three-marker question and initial binary gap

Three fixed ones for binary inputs give a distinct optimization problem. sparseframes.py and sparseframes.log search n=5…14 by full D comparison with reversal and border pruning from TWO-006–008. The candidate q lengths were 13,15,17,20,21,24,26,29,31,34. An attempted family n=2h+3, q=5h+6, marker offsets 0,h,2h+1 in the fixed arc succeeds for 9 and 13 but fails at 7,11,15,17,19 (three.py, three.log include witnesses). No general formula follows. For arbitrary signed inputs and fixed binary pilots, the initial gap between TWO-024 and TWO-028 was one cell for even n and two for odd n. TWO-060 resolves it for every width.

## TWO-031 · Decide any rational pilot exactly

Given n, q≥3n and rational fixed values, one can decide injectivity for **all real payloads** by linear algebra. The same answer applies over the rationals, with an explicit rational collision when one exists. The method makes the dimension argument executable. Start with K in TWO-024. For a difference h let L(h) denote the low midpoint matrix of TWO-020. Repeat

    W ← {h∈W : T(h) lies in the sum of im L(u) over u∈W}.

Only basis vectors are needed for the sum. Every collision survives, and each strict iteration lowers the dimension. Empty nonzero space certifies injectivity.

At stabilization the sum is precisely the space of palindromes divisible by the common G. To see this, the products of a basis form or its reversal with any form of degree n−1 span the full degree 2n−2 ideal component of G. After dividing by G choose two coprime forms in the resulting span by avoiding the finitely many roots of the first. Two coprime homogeneous forms of degree d span, by multiplication, all degrees ≥2d−1 (the kernel of multiplication and addition consists of multiples of the coprime syzygy). Constants are immediate. Symmetrizing returns exactly the low image sum. Thus the varying-ratio case of TWO-026 gives a collision. For an explicit witness one may try small linear combinations, then a grid of 0,…,n per basis coefficient. A nonzero maximal minor of L(h) has degree at most n, so the grid cannot miss every success.

If the ratio is fixed, **one nonzero trial suffices**, even when only a subspace of palindromes occurs. Write P=FS as in TWO-026 with S symmetric of length m. If a collision exists let X be its midpoint and form the circular array Y from F as in TWO-026, replacing M_j by the full X_{n+j} with cyclic indices. Then Σ S_i Y_{t+i} is constant for every t. Hence Y obeys a nonzero shift recurrence of span at most m by taking a first difference. For any other trial palindrome S′ the residual Σ S′_i Y_{t+i}−λ′ obeys that same recurrence, since it kills constants. This residual vanishes for at least R+1 high positions where all entries are fixed, and R+1≥m. Propagation forces zero everywhere. The same midpoint works for that trial. Thus inconsistency of a single low solve excludes every collision. No requirement of full support on S is needed.

decide.py implements the missing exact pilot classifier using rational row operations and verifies returned pairs at every lag. Run source env.sh then python3 -B decide.py. decide.log shows the profiles of surviving dimensions for both pilot families at n=3…16 and retains actual single-marker signed collisions at every such width. This is a finite decision algorithm. Grid enumeration is a fallback for obtaining a witness, not a polynomial runtime guarantee.

## TWO-032 · Binary reference length at most 3n+1 at every width

Keep the even design of TWO-028. For odd n put q=3n+1 and M_i=1 at 0≤i<n except i congruent to n modulo three, with zeros elsewhere. Then M plus its reversal on the 2n+1 fixed cells repeats a binary pattern of period three. Comparing t and t+3 in the high equations for 0≤t≤n−2 shows that successive entries of h minus its reversal sum to zero. This alternating antisymmetric vector of odd length is zero. The same propagation as TWO-028 finishes, since 3 does not divide q.

For decoding, solve these successive sums starting at the zero middle component. For n≥5, q≥2(n+3)−1, so the TWO-029 filter and square recovery apply unchanged. improved.py and improved.log check 72 round trips at widths 5…13 and 18…20. odd_improve.py produced the initial old_improved.py, whose old_improved.log shows an off-by-one read from applying the old formula before the new branch. improved.py skips the obsolete computation. At n=3 the uniqueness argument still applies independently of the filter support requirement.

## TWO-033 · Binary pilots reach their exact signed minimum for n=3…11

The answer for all nine widths is **3n+1**. TWO-032 supplies attainment. At q=3n normalize by reversal and complement, both allowed since translating and negating the whole signal preserves variance and the unknowns range over all reals. A palindromic fixed block fails by reversal. It suffices to consider binary blocks starting at zero and smaller than their reversal. fast.py and fast.log exhaust this list at n=3…7 with TWO-031.

For a faster second test, screen.cpp discards a design only when the high homogeneous difference matrix has full row rank modulo 1009 and a vector in its modular kernel gives an invertible low matrix modulo 1009. Lift the free coordinates unchanged and solve the same pivot columns over rationals. Denominators are units modulo 1009, so the lifted low matrix remains nonsingular. This guarantees a rational collision. The three deterministic choices merely accelerate the screen. All survivors undergo exact TWO-031 analysis. Compile g++ -O3 screen.cpp -o screen then ./screen 3 11 > screen.txt 2> screen.log and python3 -B checkscreen.py > checkscreen.log. At width 11 the screen reduces 1,572,352 candidates to 5,451, each of which returned a verified collision. Across all widths 12,703 survivors were checked. TWO-037–038 give infinite families attaining 3n, and TWO-060 finishes the classification.

## TWO-034 · Finite alphabets change the answer to n+2

For integer data in 0,…,B−1, B≥2 and n≥3, two adjacent fractional pilots suffice. This connects to DRX-000122 ONE's residue technique for an additive pilot on data cells. Reserving two blank slots permits a simpler sequential inversion. With q=n+2, put a=1/p and b=B/p at positions 0,1 and p=B². Let x be the unknown word zeroed at those positions, P the pilot word, D_Z the variogram of Z. Then

    p(D_P(d)−D_{P+x}(d)) = x_{−d}+B x_{1+d}+x_d+B x_{1−d}−p D_x(d).

For d=1,…,ceil(n/2) remove the already known x_d+B x_{1−d}. Modulo p the next two digits are read directly in base B. The last pair may be the same cell. This needs O(n) operations after inversion. No pattern of length n or n+1 can work because rotation or reflection fixes the available pilot cells while moving some payload. For binary data, denominator four is minimal among two pilots in [0,1] with a common denominator. Equal pilots fail by reflection. With a binary endpoint, reflect about the other pilot and match the endpoint on its opposite neighbor, leaving a movable pair. With neither endpoint and denominator at most three the only distinct choice sums to one, and reflection exchanging pilots followed by complement gives a collision.

Noise protection follows before reading any digits. Subtract the pilot jump correlations and round each remaining jump coefficient to the 1/p lattice, then restore the known contributions. By TWO-002 the inverse sup norm is at most 2π²Σ |μ(a)|/a²=30 via the squarefree Euler product and normalized inverse Fourier transform. Thus errors strictly below 1/(60p) work uniformly in n. Clip negative variance estimates at zero. radix.py and radix.log test all 1,724 words in the indicated B=2,3,5,10 batches at alternating perturbations of 1/(61p) before clipping. Direct native jump_correlations supplied the inverses.

## TWO-035 · Two sweeps remove a radix ambiguity

For B≥3 set L=B−1 and **p=B²−1**. The same first sweep now conflates only pairs (0,0) and (L,L). They remain equal modulo p after swapping the digits, so every later residue is still readable. They also agree digitwise modulo L. Let z be the result with each ambiguous pair set to zero. Compute D_z, which equals D_x modulo L. In the second sweep add p D_z to the left-hand observation, subtract the now exact previously decoded digits and reduce modulo pL. The remaining digit code is between zero and p inclusive, strictly below pL, giving exact recovery. Direct recorrelation takes O(n²) operations. The same strict noise radius 1/(60p) applies. two_pass.py and two_pass.log check 4,174 words at B=3,4,5,10 and the same alternating error schedule. No denominator minimum for general B is inferred.

## TWO-036 · Small pilot searches and failed extrapolations

markers.py and markers.log retain binary finite tests with rational and integer pilots, including out-of-range choices. digits.py and digits.log restrict to distinct pilots strictly between zero and one and test integer alphabets B=2…5. The tempting p=2B examples at B=3…5 that survived n=3…6 include failures at n=7 (diglong.py and diglong.log). For example at B=3 pilots 2/6 and 3/6 the strings 1021001 and 1200101 collide. digits8.py and digits8.log extend the finite screen to n=8 at B=2…4. carry.py and carry.log search a sufficient congruence criterion with numerators 1,B, finding first accepted p=B²−1 at B=3…21. This criterion asks whether every reachable difference is a multiple of a common g>1 and every nonzero initial carry fails divisibility by g. Failure of that criterion alone does not decide injectivity. TWO-035 gives a direct proof and algorithm.

## TWO-037 · Binary pilots reach 3n for every even n≥12

The last cell can be removed. A binary pilot for arbitrary real payloads attains the universal lower bound as soon as n is even and at least 12. It is symmetric except for the first and last entries of its fixed arc, which are 0 and 1 respectively. The inner symmetry recovers the symmetric data component through a triangular system. The edge defect then rules out a remaining antisymmetric difference.

Use q=3n, data 0,…,n−1 and fixed array M indexed 0,…,2n−1. Take M₀=0, M_{2n−1}=1 and M_i=M_{2n−1−i} elsewhere. Write s_i=(h_i+h_{n−1−i})/2. At high lags n+t with 1≤t≤floor(n/2) the edge defect is absent, giving

    Σ_i M_{t+i} s_i = c = λ/2.

Whenever these equations force Σs=0, the sum of the full autocorrelation difference forces λ=0. If s is then zero the difference h is antisymmetric. As in TWO-027 the antisymmetric projection of the full midpoint would have a constant convolution with h. Its fixed arc contains 2n−2 consecutive zeros and two nonzero endpoints. The first difference therefore has at least n−1 consecutive zeros, so propagation gives a contradiction.

For n=2r put M_j=U_{r−j} for j=1,…,r and fill the remainder of the first half with zeros. Let U₀=1. At t=r−k, 0≤k<r, the equations are the coefficients of

    U(z) S(z) = c/(1−z) − s₀  (mod z^r),    S(z)=Σ_{i=0}^{r−1}s_i z^i.

The extra s₀ on the left of the original first equation comes from the reflected support. Hence s₀=c/2 and

    2 Σ_{i<r}s_i = c [z^{r−1}] (1+z)/((1−z)² U(z)).

For r=2v≥8 choose the three distinct numbers v,v−1,2. For r=2v+1≥11 choose v,v−1,3. In either case they sum to r+1 and are ≤floor(r/2). Use U=1+Σ z^{r−j} over the three numbers j. Modulo z^r the inverse changes the three plus signs to minus signs. The displayed coefficient is (2r−1)−Σ(2j−1)=0. Thus c=0 by the weight argument and the triangular system gives s=0. At r=6 and 9 use the ascending coefficient strings 101111 and 100010111, giving zero by direct multiplication (comb.py and comb.log). At r=7 use 0011111000100000010001111101 as the fixed block, verified by TWO-031.

The search before the formula used almost.cpp, almost.txt and almost.log. With inner matrix A mapping the r independent symmetric entries to the r high equations, it screens for nonsingular A and zero sum of A⁻¹1 via a double difference determinant modulo 1009. almost.py and almost_results.log check candidates over the rationals. This was a discovery filter, not an exhaustive classification of successes.

## TWO-038 · Binary pilots reach 3n for every odd n≥17

Write n=2r+1. Keep the same edge defect and put M_j=U_{r+1−j}, 1≤j≤r+1, with zeros to the end of the first half. Write S=Σ_{i=0}^r s_i z^i. At t=r+1−k for k=1,…,r the symmetric high equations give

    S = ((1−z)s₀ + c z/(1−z)) V  (mod z^{r+1}),     V=1/U.

Indeed the mirrored support adds s₀ at k=1, and the middle data site occurs just once at k=r. For odd r≥9 let b=r−4, and for even r≥12 let b=r−5. Take V=(1−z²)(1−z^b) and U its reciprocal through degree r. Since b is odd and 2b>r, these U coefficients are binary. We have deg V≤r−2. Both terms on the right are polynomials of degree at most r−1 vanishing at ±1. Consequently s_r=0, and both the ordinary and alternating sums of the full h vanish. Thus λ=c=0 and S=s₀(1−z)V.

One more condition is supplied by the alternating sum of the low residual. Take the cross difference at lags d=1,…,n with alternating signs. The internal data term including both orientations and lag zero has alternating sum zero because h(−1)=0 as a polynomial. Since it vanishes at d=n and the full difference is zero, the one-sided alternating sum of the marker terms must vanish. At positive lag d the marker term is

    Σ_{i=0}^{d−1} (h_{n−1−i} M_{d−1−i} + h_i M_{2n−1−(d−1−i)}).

The edge j=0 contribution sums to zero by h(−1)=0. For j≥1 interchange the sums, using Σ_{i=0}^{n−1−j}(−1)^i s_i=−Σ_{i=0}^{j−1}(−1)^i s_i by reflection and zero alternating sum. Up to a nonzero sign and factor two the result is

    [z^r] U S/(1+z) = 2(−1)^r s₀.

Thus s₀=0. The same edge argument as TWO-037 finishes. The remaining widths n=17,21 use the explicit rows in family.log with exact TWO-031 classifications.

**Correction.** An initial b=r−3 for even r placed a term at degree r in S. Counting the center twice instead of once led to an incorrect zero-sum inference. family_first.py and family_first.log detect collisions at 17,21,25. The stated smaller b and two finite rows replace this attempt. family.py and family.log check the final designs at n=12,14,16…28. oddnear.cpp, oddnear.txt and oddnear.log generated candidates by modular tests of the mass and alternating functionals on the high kernel. oddnear.py and oddnear_results.log supply exact classifications. Both near-palindrome searches use the matrix routine in screen.cpp. Compile with g++ -O3 and run in this folder, keeping stdout as .txt and stderr as .log. family.py reads oddnear.txt for the two short odd rows.

## TWO-039 · Every injective pilot has a polynomial inverse

The decision rule in TWO-031 simplifies further. For q≥3n, injectivity is equivalent to the iterated linear spaces **reaching zero**. This makes every injective design decodable by finitely many additions and multiplications with fixed constants, including over the real numbers. In particular the classifier need not enumerate candidate payloads.

Only the fixed-ratio terminal case of TWO-031 needs attention. Write P=FS with palindromic S of length m as in TWO-026. Their common gcd is one after removing G and A. The first differences Y_{i+1}−Y_i on the fixed segment obey all annihilating filters S with starts t=0,…,R−1. Two coprime S exist by finite root avoidance (or m=1). Their R shifts span the full coefficient space of length R+m−1, since R≥m−1 and the two-form multiplication lemma of TWO-031 applies at degree R+m−2. Thus Y is constant on the segment. The factorization T(FS)=S T₀ from TWO-026 holds again, and G divides T₀ because the S have no common factor. Every nonzero surviving direction gives a collision. This removes the need for the one-trial test for classification.

For decoding, high equations first give an affine space x₀+W. Express the remaining low equations for x₀+h. The terms quadratic in h and the bilinear cross terms with x₀ all lie in the sum of the low midpoint images for W. Project onto the annihilator of that sum. This leaves linear equations in h with the new direction space exactly as in TWO-031. Compute each right-hand side by subtracting the prediction at x₀. All projections and right inverses are fixed by the pilot, so the affine representatives are polynomial functions of the observed profile. Each step at most doubles their degree and strictly reduces the dimension until zero on an injective design. This yields a general polynomial left inverse with degree at most 2^(dim K) on consistent profiles. Here polynomial refers to algebraic dependence on the measurements.

## TWO-040 · A direct polynomial inverse without sign trials

For the explicit TWO-027 and TWO-032 designs the faster O(n²) method TWO-029 can also avoid square roots. The data contribution to the filtered polynomial Y is divisible by the reversed filter polynomial. Its value at any root of that filter, and its first derivative at a double root, can therefore be computed by replacing the unknown component on the data by zero.

For the ramp filter, Y(1)=0 and Y′(1)=2q by telescoping the boundary differences of the fixed ramp. Expand Y² at 1 starting with this known derivative. For the alternating or binary comb filters expand at a primitive p-th root ζ, using ζ=−1 for p=2. The fixed cells repeat a nonconstant length-p sequence a, and Y(ζ)=(ζ^{−q}−1) times the end-block Fourier sum Σ_{i=n}^{n+p−1} a_i ζ^{i+p}, up to the stencil sign (equivalently evaluate the two nonzero boundary blocks directly). This is nonzero: q is coprime to p, and a real nonconstant period two or three pattern has a nonzero first harmonic. In every case the leading nonzero Taylor coefficient is known. Divide subsequent convolution equations by twice this fixed scalar, translate the polynomial back and propagate through the stencil. The p=3 calculation uses pairs of rationals with ζ²+ζ+1=0. This uses only fixed divisions. The field operation count is quadratic by direct translation and triangular recovery.

polynomial_patch.py builds polynomial.py from improved.py. Run source env.sh then python3 -B polynomial.py. polynomial.log records 156 exact round trips at the same widths as optimum.py for integer pilots and improved.py for binary ones. No sign choice or root extraction occurs in this version.

The general inverse in TWO-039 is also implemented in generic.py. generic.log records ten full signed round trips with the shortest binary pilots at widths 12,14,16,17,18,19,20,21,23,25, including the measured variances and elimination dimensions. Run source env.sh then python3 -B generic.py. This implementation redoes the projections at each call for clarity.

## TWO-041 · Stable recovery requires four cells per unknown

On **unbounded real payloads** and uniform absolute measurement error, exact recovery and stable recovery have different optimal lengths. For every positive error allowance, q<4n has infinite worst-case recovery error for every choice of fixed values and estimator. At q=4n a binary design has a global linear inverse. TWO-044 below gives binary designs whose noise gain stays bounded even as n grows.

Here is a minimax statement. Let V be the vector of floor(q/2) phase variances, with sup norm on both errors and data. For fixed pilots define A from a free payload difference h and a free vector u of n internal low autocorrelation differences to the variance difference. Use the symmetric marker cross terms of h at every lag, add u at lags 0 through n−1 and their reflections, then apply the linear map TWO-002. Assume q≥2n. Actual differences of measurement pairs, jointly with the data difference, are dense in

    {(A(h,u), h) : h∈ℝⁿ, u∈ℝⁿ}.

Indeed the internal midpoint matrix L(h) is nonsingular on a dense set. Its determinant is nonzero at the first unit vector. Approximate any h by such h′, solve L(h′)v=u and use v±h′/2. No bound on the midpoint is assumed.

The exact minimax sup error at allowance η>0 is η times

    Γ = sup { ||h||∞ : ||A(h,u)||∞ ≤ 1 }.

For the lower bound scale slightly inside the allowed difference ball of radius 2η and approximate by realizable pairs. The midpoint of the two variance vectors is a common possible reading. For the upper bound when finite, each output coordinate is a well-defined linear functional on the range of A. Extend it with the same norm to the full measurement space by finite-dimensional Hahn–Banach. Subtract the fixed pilot-only measurement before applying those functionals. This also explains why arbitrary nonlinear estimators cannot improve the constant.

For 2n≤q<4n there are fewer than 2n measurements and the n low columns are independent since there is a high lag fixed at zero for those columns and the sole autocorrelation ambiguity is a constant. A nonzero invisible direction with h≠0 therefore exists. For q<2n reflection already yields arbitrarily far equal-profile pairs. The instability below 4n concerns unbounded data. A bounded domain changes this argument.

## TWO-042 · Direct designs at the stability threshold

Place the data at n,…,2n−1 on q=4n. With a single one at 0 and other fixed cells zero, C(2n)=0 and C(n+i)=x_i, 0≤i<n. Thus x_i=D(2n)−D(n+i). At q=4n A is square and nonsingular, so the largest absolute row sum of this linear inverse is the exact minimax multiplier.

Put k=n−i and h=2n. The row applied to jumps is −kJ(h)/2−Σ_{j=1}^{k−1}(k−j)J(h−j). Its symmetric Fourier multiplier has absolute value half the squared modulus of a length-k geometric sum. The zero frequency vanishes for jump errors. Parseval and the 30η bound from TWO-034 give row gain ≤15(k−k²/q). For a sharp individual row, uniform sampling at m=1,2,4 gives

    C(n)−C(2n) = (q/8)(8V(1)−6V(2)+V(4)).

This follows by expanding the variance at each divisor m of q as m/q times Σ_{j<m} C(jq/m) minus (mw/q)². Thus the first row gain is exactly 15n/2 for n≥2. For arbitrary fixed pilots of range at most one, that contrast has marker cross coefficients M_{i+n}+M_{i−n}−2M_{i+2n} bounded by two. Any finite-gain design at q=4n has invertible A, so applying the contrast to its full range gives **Γ≥15/4** independently of width. This is a uniform lower bound, with no claim of an optimal constant.

Replacing the single marker by 1,2,…,n on the first n cells yields C(n+i)−C_fixed(n+i)=Σ_{j≥i}(j−i+1)x_j. Thus second differences recover the data (the last entry uses the antipode as zero). Interior rows are negative jumps, the last entry −J(2n)/2. This gives bounded gain at the expense of growing marker amplitude. DRX-000122 ONE-029 gives the unit block design with logarithmic bound, and ONE-030 gives bounded real markers with uniform gain.

## TWO-043 · Numerical checks of the sharp operator norm

gain.py and gain.log use the exact SAMcalc _inverse on the matrix of TWO-002 and the triangular reads of TWO-042 for n=1…24. At n=1 the size-four sample is unavailable and the gain is 7. For 2≤n≤8 the first payload cell attains the largest row norm. For 9≤n≤24 the second does. At n=9 the exact maximum is 43945/651, exceeding 135/2. stability.py and stability.log use the row signs as target perturbations for n=3,8,9,12. They compute perturbed payload directions and actual rational midpoint pairs by the density argument. At n=3, step 1/1000 gives measurement mismatch 1/2000 from the target sign vector for both point and ramp pilots. Run all scripts with source env.sh and python3 -B.

## TWO-044 · Binary pilots with uniformly bounded gain at 4n

The sharp stable length q=4n is attainable with **binary fixed cells**, with worst-case error at most an absolute constant times the measurement error, independently of n and the real payload. The construction uses a randomized design step. Once chosen, a single pilot serves every payload and every perturbation. No stochastic noise assumption is used.

This combines the sine representation and window estimate of DRX-000122 ONE-030 (../ONE/analog.md) with independent binary rounding and a small-interval probability bound. Put data at 0,…,n−1. Use independent signs ε_j for 0≤j<n. The pilot starting at n consists of (1+ε_j)/2, then its reversed complement, then a repeat of the first n cells. Put θ_{kj}=πk(j+1/2)/n and S_k=Σ ε_j sin θ_{kj}, 1≤k≤n. The nonconstant normalized DFT coefficients g_k of the 2n high correlations with the fixed contribution removed satisfy

    g_k = S_k X_k/n,    X_k = Σ x_j sin θ_{kj}.

This follows by sine expansion of the pilot and addition of opposite shifts. The different normalization of k=n cancels between analysis and synthesis. The recovered data use inverse sine weights 2/n except 1/n at k=n. ONE-030 gives |Δg_k|≤45η n (1+log(2k))/k², so a sufficient gain bound is 90 times the score

    H = n Σ_{k=1}^n (1+log(2k))/(k² |S_k|).

For clarity, the window step uses the DFT of the jump errors bounded by 30η. Local second differences on 2n high lags differ only at the seam, giving the window e^{−2πiki/(2n)}−1 there. Its zero-extended transform has normalized absolute sum ≤12(1+log(2k)). Indeed the even frequencies cost at most one. On odd frequencies subtract the two cotangent kernels at shift 2k. For circular distances r,s to their poles the normalized summand is ≤π(2k)/(4rs). Within k of either pole sum harmonically, elsewhere use 2/(rs)≤r⁻²+s⁻². Divide by 2n·4sin²(πk/(2n)) and use sin≥k/n. This is the cancellation in ONE-030.

Choose independent signs with means Σ c_k sin θ_{kj}/64 using the signed dyadic coefficients of ONE-030. To reproduce them, P₀=Q₀=1, P_{a+1}=P_a+z^{2^a}Q_a and Q_{a+1}=P_a−z^{2^a}Q_a. On 2^a≤k<2^{a+1} use coefficients of P_a times 2^{−3a/4}. Unit-circle squared norms sum to 2^{a+1}. A prefix splits into complete signed blocks of distinct dyadic lengths, so the full weighted sum is bounded by √2/((1−2^{−1/2})(1−2^{−1/4}))<32. Hence all probabilities lie between 1/4 and 3/4. Orthogonality gives |E S_k|≥n k^{−3/4}/128.

For k≤K=floor(n^{3/5}), with probability tending to one all |S_k| exceed half their expected magnitudes. Indeed the bounded-variable exponential bound gives failure ≤2K exp(−c n K^{−3/2}) for an absolute c>0. The low part of H is then at most 256 Σ_{k≥1}(1+log(2k))/k^{5/4}, a convergent series.

### TWO-045 · A rounding estimate controls every higher mode

Write m=2n/gcd(2n,k). Uniformly over centers u and radii ρ>0,

    Pr(|S_k−u|≤ρ) ≤ C(ρ+1/m)/√n.

To derive this, independence and the probability bounds give |φ(t)|≤exp(−c Σ_j sin²(t sin θ_{kj})) for the characteristic function. For |t|≤1 the sum is ≥c′ n t² by sine orthogonality. For 1≤|t|≤c₀m the normalized sum is bounded below by an absolute positive constant: double the sample to 2n using the squared sine symmetry. The angles now traverse a rotated uniform m-grid. The integral average is ≥π⁻¹∫_{−1}^1 sin²(tu)du≥1/(2π). The grid error is ≤2π|t|/m by the derivative bound. Choose c₀=1/(8π²). For T=min(1/ρ,c₀m) the kernel (sin(Tx/2)/(Tx/2))² is bounded below on |x|≤ρ and equals the transform of the triangular density (1−|t|/T)/T on [−T,T]. Taking expectations gives the claim by integrating the characteristic bound (T≤2n).

The probability of any |S_k|≤1/m is O(τ(2n)/√n)=o(1), because each order m contributes at most m indices. Here τ(N)=O(N^{1/4}) follows by bounding a+1 by p^{a/4} for primes p≥16 and absorbing the finite smaller-prime constants. On the remaining event the dyadic intervals from 1/m up to n give

    E[1_{|S_k|>1/m}/|S_k|] ≤ C log(2n)/√n.

Consequently the expected truncated high part of H is O(√n log²(2n)/K)=o(1). Markov's inequality gives simultaneous success with probability tending to one. For the finitely many smaller n a single binary marker from TWO-042 supplies finite gain. Thus a uniform constant exists. Together with the range lower bound 15/4 at n≥2 this gives optimal order Θ(1). The asymptotic probability argument concerns pilot selection. A finite design can be checked by its score or by exact row norms.

## TWO-046 · Finite binary stability evidence

The full score selection binary.py uses 128 trials below 4096 and 32 thereafter, selecting the smallest H and skipping modes numerically closer to zero than 10⁻⁷. In binary.log the n=8 binary pilot seed 01111100 has exact multiplier 1138/85 and independent FFT estimate 13.38823529411765. At n=2048 the measured maximum absolute row sum is 293.1814. Tests of larger dimensions retain recovery error and score, not a row-norm estimate.

A second practical search, tuned.py, scales the biases separately per trial, uses exponents from .65 to .95, clips probabilities to [.01,.99], minimizes a surrogate score without the log weight, then tries greedy bit flips through width 4096. Its n=2048 numerical multiplier is 40.0968. Its n=8 multiplier is 26497/970, worse than the original search. Thus tuning is a feasible heuristic with width-dependent outcomes. At n=262144 (q=1048576) the tuned binary64 round trip has maximum absolute error 2.7431×10⁻¹⁰ on the seeded payload. This calculation compares synthetic forward variances with the recovered entries and does not measure a worst-case noise gain at that width.

Reproduce with source env.sh and OPENBLAS_NUM_THREADS=1 python3 -B binary.py or tuned.py. Logs binary.log and tuned.log retain trial counts or surrogate scores, measurements, selected small words and checks. Exact small-design row norms invert the high coefficient matrix with SAMcalc _inverse and combine it with gain.py. The FFT route uses NumPy 1.26.4 binary64, for the specific missing operations of batch sine design and full inverse noise-row synthesis. analog_peer.py and stable.py are inspected local copies of DRX-000122 ONE's analog.py and stable.py, hashes in peer_hashes.txt. The trial generators use seeds 122000+n, 122010+n respectively, payload seed 122+n. The bounded-gain proof concerns TWO-044's stated randomization, not extrapolation of the tuning experiments.

## TWO-047 · Width 13

The signed binary-pilot minimum is 40 at n=13. The same modular screen as TWO-033, ./screen 13 13 > width13.txt 2> width13.log, examined 25,163,776 normalized candidates. python3 -B checkwide.py 13 > check13.log verifies collisions in all 28,009 survivors by TWO-031. The matching binary construction is TWO-032.

## TWO-048 · Bounded continuous inputs require exactly 2n cells

The 3n and 4n thresholds assume arbitrary unbounded inputs and a fixed pilot. Suppose instead x lies in [−R,R]^n for R>0 and fixed pilot values are unrestricted. The exact and uniformly stable shortest length is **2n**. Below 2n fewer than n quadratic measurements have a common nonzero linearized kernel at any interior midpoint. Small opposite steps in that kernel give exactly equal readings because the even terms cancel.

At q=2n take data at 0,…,n−1, one marker A at n and zeros elsewhere. For v extended by zero beyond the data define

    L(v)_{0,j} = v_j,
    L(v)_{i,j} = 2v_j−v_{j−d}−v_{j+d}   (i>0, d=n−i).

Write r₀=(A²−D(n))/2 and r_i=A²−D(n−i) for i>0. Then

    r = A x − L(x)x/2.

The quadratic term has derivative L(x). Each column of L(v) has absolute sum at most (3n−2)R by counting one diagonal contribution, 2(n−1) copies of the same entry bound and n−1 possible other entries. Thus for |A|>(3n−2)R, iterate (r+L(x)x/2)/A with coordinate clipping to the box. This is a contraction in the sum norm. For two consistent readings the reconstruction distance in that norm is at most ||Δr||₁/(|A|−(3n−2)R), and clipping gives the same bound for perturbed fixed points. TWO-002 is a finite linear conversion at fixed width.

For a single marker at that position, |A|≥nR is necessary. If |A|<nR, take v_j=A/n. Every column of L(v) sums to A. The derivative has a null vector at this interior point. Opposite steps give a collision. bounded.py and bounded.log check explicit pairs for A=n/2 and n=3,4,7,12, then 48 clipped iterations at A=4n with unit radius. The phase data and SAMcalc inverses are rational. The iterations use floating point. At n=3 and A=3/2 the colliding inputs are (2/3,3/4,7/12) and (1/3,1/4,5/12).

## TWO-049 · An amplitude floor at the shortest bounded length

For **any** fixed pattern on the other n cells at q=2n its peak absolute value must be at least R√((n+1)/4). Otherwise there is an exact collision. To see this, the observations are equivalent to all n nonconstant Fourier powers by TWO-002 (jump multiplication is nonzero off DC). If any one such coefficient can be made zero at an interior point, its power has zero derivative there. The remaining n−1 rows cannot span the input space.

For 1≤k<n the attainable payload Fourier coefficients include the open complex disk of radius nR/2. For a desired z in the disk, choose x_j=(2/n)Re(z exp(2πikj/(2n))). The sum of the squared phase factors vanishes over n consecutive sites. At k=n every real value of magnitude below nR is attainable. Therefore the pilot-only transform must have magnitudes at least nR/2 at the 2(n−1) paired frequencies and nR at the last. Parseval gives 2n² peak²≥(n+1)n²R²/2. This leaves a gap to the linear-scale single-marker construction. These amplitude bounds assume the centered box as stated.

## TWO-050 · Lean checks

LM-10 accepted Propagate.lean (Frame122.propagate, periodShift, comb), Radix.lean (zeroPair, carryPair, decode, twoSweep) and RadixFull.lean (congruence, calibrated). Each theorem's axiom output in the corresponding .log lists only propext, Classical.choice and Quot.sound. Reproduce separately with $PROJECT/LeanMachine/LM10/lean-check followed by the source filename. The first group verifies propagation and the coprime period case q=mp+1 from a supplied convolution equation. The second and third groups verify the digit sweeps and the variogram divisibility lift given equality in the calibrated cross expansion for positive lags. Periodic extension allows using those hypotheses at every lag. These checks do not include the Fourier conversion or the full dimension lower bound. Propagate_draft and Radix_draft sources and logs retain initial tactic and identifier failures.

## TWO-051 · Every size matters at 4n, and one extra pair of cells protects against one erasure

The midpoint jump J(q/2) is a linear combination of **all** measured sizes when q is even, with no zero coefficients. More explicitly, let b_m=2 except b_{q/2}=1. The coefficient of V(m) is

    (12 b_m/q) ∏_{p|q}(1−p⁻²)⁻¹ ∏_{odd p|gcd(q,m)}(1−1/p)
        · ((−1)^m − [4|q and 2|m](−1)^{m/2}/2).

This uses the parity mechanism in DRX-000122 ONE-013. Insert TWO-002 into the inverse DFT and group by squarefree d=gcd(a,q). For ar≡m there are d preimages if d divides m. For odd d all have parity m. For even d and 4|q their parity is m/2, and for even d with q/2 odd the signs cancel. Summing μ(a)/a² for fixed d gives μ(d)/d² times the Euler product over primes outside q. Pairing opposite residues gives the formula.

At q=4n this row annihilates all low columns because the midpoint and its neighbors are high. Erasing any single size removes an indispensable coordinate for a stable design because perturbing only that size changes the midpoint jump, hence forces a nonzero payload direction in the square inverse TWO-041. At q=4n+2 place the marker at zero and data at n,…,2n−1. Then C(2n)=C(2n+1)=0, so the midpoint jump is known zero. Recover any one missing value linearly, then read the data. missing.py and missing.log check the coefficients at all even q=4…64. erasures.py and erasures.log check every deleted size for n=2…9. displaced.py and displaced.log preserve an initial coordinate error that put the marker immediately after the data instead of at separation n from its start.

## TWO-052 · A criterion for any fixed set of sample sizes

For unbounded real inputs take q≥2n and retain a set S of s distinct sizes among 1,…,floor(q/2). Let B_S be the s by n matrix of the low columns of TWO-041. Each column represents an arbitrary symmetric internal autocorrelation perturbation at one distance 0≤d<n. Then some fixed real pilot permits uniform stable recovery **if and only if**

    s − rank(B_S) ≥ n.

One pilot can work simultaneously for all passing subsets at this q. Necessity follows by quotienting out the low columns in the density argument. For sufficiency the full variance rows are linearly independent on even autocorrelations modulo constants by TWO-002. Annihilate B_S by row combinations. The resulting independent rows live on the high lags, are orthogonal to constants and have dimension s−rank(B_S). Choose n independent ones and put them in row echelon form with increasing high-lag offsets t=0,…,floor((q−2n)/2) as columns. The fixed marker contributes to payload entry i in that column by

    M_{t+i}+M_{q−2n−t+i}.

Choose M_j=z^{j²}. In a row with first nonzero coefficient at t, the leading power for payload index i has exponent (q−2n−t+i)². Its coefficient is nonzero, doubled at the middle. In the n by n determinant the greatest exponent occurs for just one permutation: pair greatest i with smallest t. Swapping any inversion improves the exponent by twice the product of the two positive gaps. Thus the determinant polynomial is nonzero. Avoid the finitely many roots over all chosen subsets with one rational z, for example by testing integers. Rescale the whole pilot into [0,1] if needed. This construction certifies existence, with no small-condition-number claim. The s readings then provide an ordinary linear inverse after subtracting pilot-only values.

## TWO-053 · Exact length with erasures and arbitrary false replies

Suppose at most e individual variance readings can be erased at known locations and up to f other readings may be arbitrarily corrupted at unknown locations. Every other reading has absolute error at most η. The payload is unbounded and the fixed nonadaptive set consists of all distinct sizes. For a finite worst-case bound proportional to η, the shortest ring is

    q_min = 4n + 2e + 4f.

Indeed put t=e+2f. At that length every 2n-row subset passes TWO-052, so use a common pilot. Choose any payload consistent to tolerance on all but f available rows. Such a choice exists. Any two consistent payloads agree to within 2η on at least 2n common rows, giving a finite uniform bound by the maximum linear inverse gain of those subsets. A constructive alternative is to enumerate f-deletion subsets and solve linear interval feasibility in the relaxed payload-plus-low-variables model. All pairwise differences in this model obey the same bound. In the noiseless case the payload is exact. Complexity of choosing the subset is separate from the length optimum.

Below this length, q<4n is already excluded by TWO-041. Otherwise retain fewer than 2n rows including as many as possible of n independent low rows, erasing up to t. This set fails TWO-052. Its arbitrarily distant pairs with overlapping noise boxes can be extended to one common transcript by marking up to e removed rows as erasures and splitting the other removed rows between the two possible f-error sets. This proves necessity for every pilot. Stability here requires a finite bound for positive noise. Exact algebraic recovery at zero noise alone is a different task.

## TWO-054 · Failed rank inference and two-erasure checks

A preliminary inference required full rank of all n low columns. This is unnecessary. Losing a low column removes an unknown from the linear problem. At q=18 retain sizes 1…6. The two low columns at lags one and two agree because those sites cannot be sampled together, as noted in DRX-000122 ONE's board correction. The kernel in nuisance.log is (0,−1,1,0,0,0). Its last three entries vanish, which is exactly what payload recovery needs.

nuisance.py and nuisance.log check all retained 2n-subsets for n=2,3,4 and t=1…4 with M_j=2^(j²). Three tested subsets have a one-dimensional kernel with zero payload component. All others are nonsingular. erasures.py and erasures.log additionally cover n=5 with t=2. These are exact rational computations with SAMcalc _inverse for square solves and custom rectangular elimination for the kernel tests. For a single marker missing.log shows repeated ratios for the two central jump rows, and onehole.py with onehole.log shows repeated ratios using the central jump and C(n)−C(q/2) instead. For example at q=36 the latter cannot distinguish erased-coordinate perturbations at sizes 8 and 9. The generic pilot resolves these failures.

For completeness a sufficient test that led to the general criterion also works for two erasures at q=4n+4. If a variance vector supported only on those sizes arose from low columns alone, its jump transform A would have trigonometric degree at most n. The low polynomial has degree at most n−1 and the jump multiplier adds one. This corrects the preliminary strict bound. The even grid has 2n+2 points, still more than 2n. Two odd erasures give zero on the even grid by TWO-002. With one even and one odd erasure, the even grid of length q/2 has just one possible missing variance and zero midpoint jump, so TWO-051 again gives zero. Either case forces the polynomial to vanish. With two even erasures, odd-dilation Möbius inversion gives Σ_{j≥0}4^{−j}A(2^j r)=0 on odd r. The norm of A on odd residues is its full Euclidean norm divided by √2 by frequency orthogonality. The remaining terms have combined norm at most Σ_{j≥1}2^{−3j/2} times the full norm by counting preimages, strictly smaller. This separately establishes full low rank at two erasures. TWO-052 does not need that stronger property.

## TWO-055 · Minimum number of variance measurements

If extra cells are available, how few individual sample sizes suffice? The answer for n≥3 unbounded real cells with uniform stability is **n+2 sizes**, first possible at **q=n(n+2)**. With e erasures and f unknown false replies, the minimum number becomes s=n+2+e+2f, first possible at q=ns. These counts concern fixed distinct individual sizes, not arbitrary linear combinations.

Scale the low columns by q². For 1≤m≤q/2 the first two entries are m(q−m) and −2m², independent on any two distinct positive sizes. Thus TWO-052 requires at least n+2 retained good sizes in a pairwise comparison. At that minimum all low columns must lie in the span of m,m². Write F_d=r(q−r), r=md mod q. Column d≥1 is F_{d−1}+F_{d+1}−2F_d by TWO-002. Suppose m≤q/d for all selected sizes, initially d=2. Column d is then

    −2m² + 2q max(0,(d+1)m−q).

For this hinge to agree with a combination of m,m² on n+2≥5 distinct sizes, all selected sizes must be at most q/(d+1). Indeed two points below or at the knot force the combination for the hinge to vanish identically. Otherwise at least three points above the knot force a quadratic through the origin to equal an affine polynomial with nonzero intercept. Induction through d=n−1 gives m≤q/n. Conversely that restriction makes every positive low column −2m². The criterion now gives both directions and a construction with the first n+2 sizes. For errors and erasures apply the same argument to every n+2 common rows. The union of these subsets must fit under q/n, and selecting the first s sizes attains the bound.

shortread.py and shortread.log exhibit binary examples at q=n(n+2) for every n=3…16, including the exact inverse row norms, with seed 122. For these examples the first two low columns and n pilot columns suffice. At one cell shorter all 21, 462 and 19,448 choices of n+2 sizes at widths 3,4,5 respectively failed the low-rank requirement. The program also checks the first n+2 rows at one cell shorter through 16.

## TWO-056 · At most n binary markers for any one admissible sampling schedule

For a *specified* set S passing TWO-052 there is a deterministic binary design with at most n ones. In the echelon matrix used there, the greatest fixed index R−t+i (R=q−2n) occurs only in the first row and last column, with nonzero coefficient: t is the earliest pivot and i is the largest data index. Delete that row and column and recursively make the minor nonsingular. None of its entries involves the deleted variable. Restoring the variable gives an affine determinant with nonzero slope, so either zero or one works. All other fixed cells can remain zero. This is a single-schedule guarantee. The earlier common-pilot argument handles multiple schedules with rational values.

sparsebuild.py and sparsebuild.log implement the construction and check the resulting exact inverse at minimum sample count for every n=3…21. Each row retains n,q, marker count, offsets in the fixed arc and inverse gain. At n=21 only 9 ones among 462 fixed cells suffice. shortmatrix.py provides the independent matrix expansion from shortread.py. The first shifted.py and shifted.log record an extra subtraction of n from the offset and omission of the dependent final column. The corrected implementation restores the zero-sum column and uses the fixed-arc index directly. Direct determinant tests via SAMcalc _inverse cost O(n⁴) field operations after coefficient assembly, with extra O(q n³) work for the simple repeated dense submatrix assembly. A single precomputed array of pilot coefficients can also be updated incrementally.

## TWO-057 · A necessary marker count at the minimum read budget

For q=n(n+2), n≥3, unbounded real payloads and stable recovery from just n+2 sizes, let L be largest with L(L−1)≤n. **At least L−2 nonzero fixed cells are necessary**. More precisely they must supply every reduced denominator in 2,…,L with at most one exception.

Only sizes 1,…,n+2 can be used by TWO-055. Their matrix with n data columns and two nuisance columns must be nonsingular. For a fixed cell at position j≥n and data position i=0,…,n−1 the joint sampling probability for m≤L is the sum over integer k of

    max(0,m−|m(j−i)−kq|)/q.

This follows by overlapping two arcs of phase length m/q on the unit grid. The product-of-means contribution already lies in the m² column. A positive overlap requires k/m strictly between (j−n)/q and (j+1)/q, of length (n+1)/q. There is at most one such reduced fraction with denominator ≤L since distinct ones have spacing at least 1/(L(L−1)). The endpoints zero and one are excluded. With this fraction fixed the overlap divided by m is constant whenever its denominator divides m and zero otherwise.

On the first L rows divide through by m. The nuisance columns span 1 and m. Each marker contributes at most one divisibility column. The columns [d divides m] for d=1…L are triangular with unit diagonal, and m is their sum with positive Euler-totient weights. Thus two absent denominators would force row dependence. This lower bound uses exact support, irrespective of the nonzero marker amplitudes. The gap to the at-most-n construction is open.

## TWO-058 · A known mean reduces the exact threshold by two cells

Use the same unbounded real payload model as TWO-024. Suppose the total w (equivalently the exact mean) is supplied for each record. The shortest length for exact recovery becomes **3n−2**, n≥3. The statement is uniform over totals.

For the lower bound, equal totals impose Σh=0 and give λ=0 since the total autocorrelation sum is w². For q<2n the existing reflection collision has equal totals. At 2n≤q≤3n−3 start TWO-024 with both additional scalar conditions. The initial dimension is at least k−2. All differences have a root at 1 and evaluation of T at 1 vanishes automatically by the sum condition. This saves one constraint in TWO-025. If the alternating saving also occurs, the two evaluations are independent on the full palindrome space (use a central singleton and its neighboring pair). The dimension argument now uses k−1 instead of k, exactly compensating for reducing the length by two. TWO-026 still applies. When R=0, vanishing against all S forces Y zero directly since Y itself is symmetric on 0,…,m−1. Thus a same-total collision exists.

For sufficiency put data at 0,…,n−1. On the remaining 2n−2 cells indexed by i put a symmetric pair of unit spikes at n−2,n−1 plus the antisymmetric sequence 2i−(2n−3) for even n, or (−1)^i for odd n. For a collision the high lags give s_i+s_{i+1} constant, 0≤i<n−1, for the symmetric part s of h. For even n symmetry forces s constant, then zero by its sum. For odd n the antisymmetric contribution vanishes by alternating parity, so the constant is zero and the alternating s vanishes by its sum. The remaining antisymmetric component is excluded by the second-difference or two-step recurrence of TWO-027. The fixed arc supplies 2n−4≥n−1 initial zeros.

## TWO-059 · Exact and noisy side information differ for stability

With exact total, stable recovery uniformly in the unbounded payload requires and suffices at **4n−4**. With a total having arbitrary error bounded by η, the corresponding minimum is **4n−2**. The variance errors are each bounded by η in both models and the desired bound is a finite multiple of η.

For exact totals take h of zero sum. The low image for generic such h is the full zero-sum internal palindrome space of dimension n−1 because the difference polynomial 1−z padded to length n has gcd exactly the factor at 1, so a nonzero rank minor persists on a dense set of the hyperplane. If q≥2n but q<4n−4 there are fewer than n−1 distinct high lags. Thus some nonzero zero-sum h kills every high cross term. The remaining low response has sum zero and can be approximated with opposite internal terms by the same density argument as TWO-041. Each pair has an identical total. The earlier reflection collision handles q<2n.

For noisy totals, the closure in TWO-041 permits perturbations off the hyperplane. With equal limiting totals, h still has n−1 degrees of freedom but the low component is free again. Fewer than 2n−1 variance sizes cannot suffice. Approximants to a zero-sum invisible direction can have arbitrarily close totals. The common noisy reading then gives the minimax obstruction.

Both upper bounds use a single marker at zero and data at n−1,…,2n−2. For exact totals get C(0)=(w²+ΣD)/q and read high entries as in TWO-001. The error contribution of w is zero. For noisy totals the two additional cells give C(q/2)=0, so C(0)=D(q/2). The high entries now read single bits or real values with no doubling. In each case the final unknown at n−1 is obtained by subtraction from w. These maps have finite uniform gain. mean.py and mean.log check signed rational round trips at each width 3…15 in all three geometries (39 cases), using SAMcalc jump inversion. The signed exact decoder uses the affine elimination of TWO-039 with the extra total constraint.

## TWO-060 · Binary reference length is settled for every n≥3

For **arbitrary real payloads** and fixed reference values in {0,1}, the exact minimum is

    3n+1  for n=3,…,11 and n=13,15,
    3n    for n=12,14 and every n≥16.

The final n=15 exclusion uses ./screen 15 15 > width15.txt 2> width15.log followed by python3 -B exactfast.py width15.txt > exact15.log. The modular exclusion of TWO-033 leaves 138,299 of 402,644,992 normalized candidates. Of these, 115,028 have excess initial dimension, 14,760 have fixed reversal ratio at nonzero stabilization and 8,511 have varying ratio there. Every case therefore admits a collision.

exactfast.py performs fraction-free row elimination with primitive integer rows. Its dimension shortcut uses TWO-025–026. At q=3n, if dim K exceeds ceil(n/2), the lower-bound argument still applies (k replaced by dim K). Fixed and varying terminal cases are resolved by TWO-039. sample13.txt, preview15.txt and preview15.log retain early checks, superseded by full width runs. verify_screen.py and verify_screen.log compare samples against rational elimination with explicit collisions, including all records for the four-level n=3 screen and explicit success rows from two other small screens. The binary conclusion joins TWO-033,047,037,038 and this exclusion. It supersedes the open binary gap in TWO-030.

## TWO-061 · Nine fixed ones suffice for every n≥26

At the optimal length 3n only nine reference cells need be nonzero, with all other reference cells zero. This holds for arbitrary real data. At every shorter width where a binary pilot attains 3n, at most eleven ones suffice. This is a support upper bound.

Even n≥26 already follow from TWO-037. For odd n=2r+1 with r≥13 set a=floor(r/2)+1, b=2r−2−2a. Use TWO-038 with

    U=1+z^a+z^{a+1}+z^b,    V=1−z^a−z^{a+1}−z^b.

The positive exponents are distinct, exceed r/2 and are ≤r−2, so UV=1 modulo z^{r+1}. As before the first term s₀(1−z)V contributes zero to the central entry and to both sums because b is even and V(−1)=0. For the c term let T be zV/(1−z) truncated through r. Its coefficients are T_i=Σ_{j<i}V_j. Counting the middle once gives

    2Σ_{i=0}^r T_i−T_r = Σ_{j<r}(2(r−j)−1)V_j = 0

by 2a+1+b=2r−1. The corresponding alternating expression is −Σ_{j<r}(−1)^j V_j=0. Thus λ=c=0. The same low alternating test in TWO-038 finishes. Four mirrored ones and one edge defect suffice.

sparseodd.py and sparseodd.log retain the truncated coefficient search. compact.py specifies all bit patterns, including a shorter-support width-14 row from almost_results.log. compact.log verifies the designs through n=56 by integer elimination with independent rational checks through 27. The finite odd rows n=17,19,21,25 use five mirrored terms with positive exponent lists (4,5,6,8), (4,6,7,8), (5,6,8,10), (6,7,10,12) respectively. At n=23 the four-term rule works as well. No optimality in the number of ones is assumed.

## TWO-062 · Exact integer reference span at the shortest length

For the unbounded real problem with n≥3, fix q=3n and require all reference entries to be integers in [0,b−1]. The smallest b is

| n | b |
|---|---|
| 3 | 5 |
| 4,5,7,9 | 4 |
| 6,8,10,11,13,15 | 3 |
| 12,14 and all n≥16 | 2 |

The cost here is integer span plus one. A sparse subset of a larger grid and an alphabet of freely chosen reals are different cost models.

A constant reference permits reflection. TWO-060 settles b=2. For each larger span, translate the entire signal to put the reference minimum at zero. This preserves every variance and maps the allowed data bijectively to themselves. Thus it suffices to test words containing both endpoints. A palindrome always fails by reflection, and each other word has the same verdict as its reversal. For b=3 at n=3,4,5, few.py and few.log give exhaustive failures by TWO-039 and a success at n=6. The n=7 sequential search was stopped when the faster screen completed.

The remaining screens use TWO-033 followed by exactfast.py as in TWO-060. The table gives the full counts after symmetry and endpoint normalization, then the counts requiring exact resolution, then successes.

| prefix | n | b | normalized | residual | successful |
|---|---:|---:|---:|---:|---:|
| four3 | 3 | 4 | 1342 | 38 | 0 |
| levels5 | 3 | 5 | 4069 | 95 | 2 |
| four5 | 5 | 4 | 465466 | 1366 | 2 |
| ternary | 7 | 3 | 2374135 | 3989 | 0 |
| ternary9 | 9 | 3 | 193438771 | 50180 | 0 |

For example the last row splits into 29173 dimension failures, 10961 varying-ratio failures and 10046 fixed-ratio failures. For each prefix P see P.log, P.txt and P_results.log. Compile with g++ -O3 levels.cpp -o levels and run ./levels n b > P.txt 2> P.log then python3 -B exactfast.py P.txt > P_results.log. For the prefix ternary alone compile ternary.cpp and call ./ternary with no arguments. The renamed entry point in included screen.cpp is unused. The screens are sized for the stated rows.

smalllevels.py and smalllevels.log give the remaining positive designs. spaces.py and spaces.log retain exploratory kernel chains. framing.py collects the patterns and supplies marker(n) and reconstruct(n,variances) for consistent exact data. framing.log records 25 signed rational round trips for all n=3,…,27 using SAMcalc inversion. The infinite statement uses the constructions and the elimination criterion, independently of the test payloads.

### Cross-check of TWO-060 and TWO-062

Run `source env.sh` and `python3 -B reconcile.py` to reproduce reconcile.log. This checks every decoder pattern through n=27 by both elimination methods and reconciles candidate totals with the lists on disk. For b>2 put E(k)=b^k−2(b−1)^k+(b−2)^k. The normalized count is (E(2n)−E(n))/2 by endpoint inclusion-exclusion and palindrome removal. For the binary screen starting at zero the count is 2^(2n−2)+(2^(2n−2)−2^(n−1))/2 by separating the last bit.

Run `python3 -B witnesses.py i` for i=0,1,2 to reproduce witnesses0.log, witnesses1.log and witnesses2.log. The rational solver in decide.py reconstructed a distinct pair and checked constant autocorrelation difference at every lag for all 55,664 rejected residual words across the five rows. It confirmed the four successful residual words by elimination. It also checked 3,000 width-15 binary survivors selected with seed 122, all collisions. Logs retain the counts and example pairs. The complete width-15 conclusion uses the exhaustive exact15.log.

### Replay records

SHA256SUMS covers 215 original source, data and log files in this directory. The additional replay/ directory contains byte-for-byte matching framing.log, reconcile.log, exact15.log and all five grid classification logs. A fresh compile of levels.cpp also reproduced ternary9.txt and ternary9.log exactly. The compiler warning about the unused screen_main in this translation unit concerns the renamed original main, which is never called. The original complete binary screen files are width15.txt and width15.log in the peer root. The additional compiled binary rerun matched the original through 114,291 complete candidates (3,543,040 matching bytes including the partial line) at the closeout check. This repeat was still running. The original run and the repeated exact resolution of its entire candidate list are complete.

## TWO-063 · A single marker above nR can still fail

The constant-midpoint obstruction in TWO-048 does not exhaust the failure range. At n=4 and R=1, set v=(1,1,1,0). The matrix L(v) has rows (1,1,1,0), (2,2,2,−1), (1,2,1,−1), (1,0,1,−1). Its characteristic polynomial is t(t+1)(t²−4t−1) by expansion (amplitude.py, amplitude.log). Thus for any 0<A<2+√5, the interior midpoint Av/(2+√5) gives L an eigenvalue A. Opposite small steps along that eigenvector collide by TWO-048. This includes A>4. Scaling gives the same obstruction for 0<A<(2+√5)R. Exploratory floating eigenvalue searches motivated this exact example. The sharp amplitude threshold remains open.
